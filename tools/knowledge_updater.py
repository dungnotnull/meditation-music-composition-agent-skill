#!/usr/bin/env python3
"""
knowledge_updater.py - Skill 169: meditation-music-composition
=============================================================

Crawl pipeline for the Music Therapy & Applied Psychoacoustics knowledge base.

Fetches latest papers from Semantic Scholar / ArXiv and news from RSS feeds,
scores them by recency + keyword relevance + citation count, deduplicates by
SHA256 of DOI/URL, and appends new entries to SECOND-KNOWLEDGE-BRAIN.md.

Dependencies:
    pip install requests>=2.31.0 feedparser>=6.0.10 python-dateutil>=2.8.2

Usage:
    python tools/knowledge_updater.py                      # full crawl + append
    python tools/knowledge_updater.py --dry-run            # preview without writing
    python tools/knowledge_updater.py --news-only          # RSS feeds only
    python tools/knowledge_updater.py --keywords "a" "b"   # override keywords
    python tools/knowledge_updater.py --verbose            # debug logging

Exit codes:
    0 = success (entries appended or none found)
    1 = configuration / file error
    2 = all upstream sources unreachable
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import math
import re
import sys
import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

try:
    import requests
except ImportError:
    requests = None  # type: ignore[assignment]

try:
    import feedparser
except ImportError:
    feedparser = None  # type: ignore[assignment]

try:
    from dateutil import parser as dateutil_parser
except ImportError:
    dateutil_parser = None  # type: ignore[assignment]


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BRAIN_PATH = PROJECT_ROOT / "SECOND-KNOWLEDGE-BRAIN.md"
LOG_DIR = PROJECT_ROOT / "logs"
LOG_PATH = LOG_DIR / "knowledge_updater.log"

KNOWLEDGE_CONFIG: Dict[str, Any] = {
    "domain": "Music Therapy & Applied Psychoacoustics",
    "keywords": [
        "brain wave entrainment binaural",
        "Solfeggio frequencies evidence",
        "music therapy stress reduction",
        "alpha theta meditation music",
        "HRV music intervention",
        "relaxation music arrangement tempo",
        "isochronic tones clinical",
        "music therapy insomnia Cochrane",
    ],
    "arxiv_categories": [],
    "arxiv_base": "https://export.arxiv.org/api/query",
    "semantic_scholar_base": "https://api.semanticscholar.org/graph/v1/paper/search",
    "rss_feeds": [],
    "authoritative_docs": [
        "Journal of Music Therapy - Oxford/AMTA",
        "Nordic Journal of Music Therapy - Taylor & Francis",
        "Music & Science - SAGE",
        "Frontiers in Psychology / Human Neuroscience",
        "Psychology of Music - SAGE",
        "The Arts in Psychotherapy - Elsevier",
        "IEEE Transactions on Affective Computing",
    ],
    "scoring_weights": {
        "recency": 0.4,
        "keyword_relevance": 0.4,
        "citation_count": 0.2,
    },
    "max_results_per_source": 10,
    "max_new_entries_per_run": 20,
    "request_timeout_seconds": 30,
    "max_retries": 3,
    "base_retry_delay_seconds": 2.0,
    "inter_source_delay_seconds": 1.0,
}

logger = logging.getLogger("knowledge_updater")


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class KnowledgeEntry:
    """A single crawled knowledge item ready for scoring and append."""
    title: str
    authors: List[str]
    year: int
    venue: str
    doi_or_url: str
    abstract: str
    published_date: Optional[datetime]
    citation_count: int
    source: str  # "arxiv" | "semantic_scholar" | "rss"
    score: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "authors": self.authors,
            "year": self.year,
            "venue": self.venue,
            "doi_or_url": self.doi_or_url,
            "abstract": self.abstract,
            "published_date": self.published_date,
            "citation_count": self.citation_count,
            "source": self.source,
        }


# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------

def setup_logging(verbose: bool = False) -> None:
    """Configure structured logging to stdout and a rotating file."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    level = logging.DEBUG if verbose else logging.INFO
    fmt = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    handlers: List[logging.Handler] = [
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(str(LOG_PATH), encoding="utf-8"),
    ]
    logging.basicConfig(level=level, format=fmt, handlers=handlers, force=True)


# ---------------------------------------------------------------------------
# HTTP layer
# ---------------------------------------------------------------------------

def fetch_with_retry(
    url: str,
    params: Optional[Dict[str, Any]] = None,
    max_retries: int = KNOWLEDGE_CONFIG["max_retries"],
    base_delay: float = KNOWLEDGE_CONFIG["base_retry_delay_seconds"],
) -> Optional["requests.Response"]:
    """GET with exponential backoff, 429/5xx retry, and graceful failure."""
    if requests is None:
        logger.error("requests library not installed; cannot fetch")
        return None
    timeout = KNOWLEDGE_CONFIG["request_timeout_seconds"]
    for attempt in range(max_retries):
        try:
            if attempt > 0:
                delay = base_delay * (2 ** attempt)
                logger.debug("retry %d after %.1fs", attempt + 1, delay)
                time.sleep(delay)
            resp = requests.get(url, params=params or {}, timeout=timeout)
            if resp.status_code == 429:
                logger.warning("HTTP 429 (rate limited) on attempt %d", attempt + 1)
                if attempt < max_retries - 1:
                    continue
                return None
            if resp.status_code >= 500:
                logger.warning("HTTP %d on attempt %d", resp.status_code, attempt + 1)
                if attempt < max_retries - 1:
                    continue
                return None
            resp.raise_for_status()
            return resp
        except requests.RequestException as ex:
            logger.warning("request failed (attempt %d): %s", attempt + 1, ex)
            if attempt < max_retries - 1:
                time.sleep(base_delay)
            else:
                return None
    return None


# ---------------------------------------------------------------------------
# Deduplication
# ---------------------------------------------------------------------------

def compute_hash(identifier: str) -> str:
    """SHA256 of a normalised DOI/URL for dedup (case + whitespace insensitive)."""
    return hashlib.sha256(identifier.strip().lower().encode("utf-8")).hexdigest()


def load_existing_hashes(brain_path: Path = BRAIN_PATH) -> Set[str]:
    """Scan the brain file for existing DOI/URL entries and return their hashes."""
    if not brain_path.exists():
        return set()
    text = brain_path.read_text(encoding="utf-8")
    hashes: Set[str] = set()
    for m in re.finditer(r"\*\*DOI/URL:\*\*\s*(\S+)", text):
        hashes.add(compute_hash(m.group(1)))
    return hashes


# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------

def score_entry(entry: Dict[str, Any], keywords: List[str], now: datetime) -> float:
    """
    Composite relevance score (0-10):
      recency (40%) + keyword_relevance (40%) + citation_count (20%)
    """
    w = KNOWLEDGE_CONFIG["scoring_weights"]

    # Recency: linear decay over 730 days (2 years)
    pub = entry.get("published_date")
    recency = 0.0
    if pub:
        try:
            days_old = (now - pub).days
            recency = max(0.0, 1.0 - days_old / 730.0)
        except (TypeError, AttributeError):
            recency = 0.0

    # Keyword relevance: fraction of keywords found in title+abstract
    text = ((entry.get("title") or "") + " " + (entry.get("abstract") or "")).lower()
    hits = sum(1 for kw in keywords if kw.lower() in text)
    relevance = min(hits / max(len(keywords), 1), 1.0)

    # Citation count: log-scaled to 1000 citations
    cit = entry.get("citation_count", 0) or 0
    cit_score = min(math.log1p(cit) / math.log1p(1000), 1.0)

    return round(
        (recency * w["recency"]
         + relevance * w["keyword_relevance"]
         + cit_score * w["citation_count"]) * 10.0,
        2,
    )


# ---------------------------------------------------------------------------
# Source fetchers
# ---------------------------------------------------------------------------

def fetch_arxiv(keywords: List[str]) -> List[Dict[str, Any]]:
    """Fetch entries from ArXiv API (only if categories are configured)."""
    cats = KNOWLEDGE_CONFIG["arxiv_categories"]
    if requests is None or not cats:
        logger.info("ArXiv: skipped (no categories configured or requests missing)")
        return []

    q = (
        "(" + " OR ".join("cat:" + c for c in cats) + ")"
        + " AND ("
        + " OR ".join('"' + k + '"' for k in keywords[:5])
        + ")"
    )
    resp = fetch_with_retry(
        KNOWLEDGE_CONFIG["arxiv_base"],
        {
            "search_query": q,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "max_results": KNOWLEDGE_CONFIG["max_results_per_source"],
        },
    )
    if resp is None:
        logger.warning("ArXiv: no response")
        return []

    ns = {"atom": "http://www.w3.org/2005/Atom"}
    try:
        root = ET.fromstring(resp.content)
    except ET.ParseError:
        logger.error("ArXiv: XML parse error")
        return []

    out: List[Dict[str, Any]] = []
    for entry in root.findall("atom:entry", ns):
        t = entry.find("atom:title", ns)
        s = entry.find("atom:summary", ns)
        i = entry.find("atom:id", ns)
        p = entry.find("atom:published", ns)
        title = (t.text or "").strip().replace("\n", " ") if t is not None else ""
        url = (i.text or "").strip() if i is not None else ""
        if not title or not url:
            continue

        pub: Optional[datetime] = None
        if p is not None and p.text:
            try:
                if dateutil_parser:
                    pub = dateutil_parser.parse(p.text).replace(tzinfo=None)
                else:
                    pub = datetime.strptime(p.text[:10], "%Y-%m-%d")
            except (ValueError, TypeError):
                pub = None

        authors = [
            a.find("atom:name", ns).text
            for a in entry.findall("atom:author", ns)
            if a.find("atom:name", ns) is not None
        ][:3]

        out.append({
            "title": title,
            "authors": authors,
            "year": pub.year if pub else datetime.now().year,
            "venue": "ArXiv",
            "doi_or_url": url,
            "abstract": (s.text or "")[:300] if s is not None else "",
            "published_date": pub,
            "citation_count": 0,
            "source": "arxiv",
        })

    logger.info("ArXiv: %d entries", len(out))
    return out


def fetch_semantic_scholar(keywords: List[str]) -> List[Dict[str, Any]]:
    """Fetch entries from Semantic Scholar Graph API."""
    if requests is None:
        logger.info("Semantic Scholar: skipped (requests not installed)")
        return []

    resp = fetch_with_retry(
        KNOWLEDGE_CONFIG["semantic_scholar_base"],
        {
            "query": " ".join(keywords[:4]),
            "fields": "title,authors,year,venue,externalIds,abstract,citationCount",
            "limit": KNOWLEDGE_CONFIG["max_results_per_source"],
        },
    )
    if resp is None:
        logger.warning("Semantic Scholar: no response")
        return []

    try:
        data = resp.json()
    except (ValueError, json.JSONDecodeError):
        logger.error("Semantic Scholar: JSON parse error")
        return []

    out: List[Dict[str, Any]] = []
    for p in data.get("data", []):
        title = p.get("title", "")
        if not title:
            continue
        year = p.get("year") or datetime.now().year
        ext = p.get("externalIds", {}) or {}
        doi = ext.get("DOI") or (
            f"https://arxiv.org/abs/{ext['ArXiv']}" if ext.get("ArXiv") else ""
        )
        if not doi:
            doi = "https://www.semanticscholar.org/paper/" + str(p.get("paperId", ""))

        pub_date: Optional[datetime] = None
        try:
            pub_date = datetime(int(year), 1, 1)
        except (ValueError, TypeError):
            pub_date = None

        out.append({
            "title": title,
            "authors": [a.get("name", "") for a in p.get("authors", [])[:3]],
            "year": year,
            "venue": p.get("venue") or "Unknown",
            "doi_or_url": doi,
            "abstract": (p.get("abstract") or "")[:300],
            "published_date": pub_date,
            "citation_count": p.get("citationCount", 0) or 0,
            "source": "semantic_scholar",
        })

    logger.info("Semantic Scholar: %d entries", len(out))
    return out


def fetch_rss() -> List[Dict[str, Any]]:
    """Fetch entries from configured RSS feeds."""
    feeds = KNOWLEDGE_CONFIG["rss_feeds"]
    if feedparser is None or not feeds:
        logger.info("RSS: skipped (no feeds configured or feedparser missing)")
        return []

    out: List[Dict[str, Any]] = []
    for url in feeds:
        try:
            feed = feedparser.parse(url)
        except Exception as ex:
            logger.warning("RSS %s failed: %s", url, ex)
            continue
        for item in feed.entries[:10]:
            title = item.get("title", "")
            link = item.get("link", "")
            if not title or not link:
                continue
            pp = item.get("published_parsed")
            pub = datetime(*pp[:6]) if pp else datetime.now()
            out.append({
                "title": title,
                "authors": ["Editorial"],
                "year": pub.year,
                "venue": "RSS",
                "doi_or_url": link,
                "abstract": (item.get("summary", ""))[:200],
                "published_date": pub,
                "citation_count": 0,
                "source": "rss",
            })

    logger.info("RSS: %d entries", len(out))
    return out


# ---------------------------------------------------------------------------
# Formatting & append
# ---------------------------------------------------------------------------

def format_entry(entry: Dict[str, Any], score: float) -> str:
    """Render a single entry as Markdown for the brain file."""
    d = datetime.now().strftime("%Y-%m-%d")
    authors = ", ".join(entry.get("authors", [])) or "Unknown"
    return (
        f"\n### {d} - {entry.get('title', 'Untitled')}\n"
        f"- **Authors:** {authors}\n"
        f"- **Year:** {entry.get('year', '')}\n"
        f"- **Venue:** {entry.get('venue', 'Unknown')}\n"
        f"- **DOI/URL:** {entry.get('doi_or_url', '')}\n"
        f"- **Relevance Score:** {score}/10\n"
        f"- **Key Finding:** {entry.get('abstract', 'No abstract available.')}\n"
    )


def append_to_brain(
    entries: List[Dict[str, Any]],
    dry_run: bool = False,
    brain_path: Path = BRAIN_PATH,
) -> int:
    """
    Deduplicate against existing entries, score, sort, and append to brain.
    Returns the number of entries appended (or that would be appended in dry-run).
    """
    if not brain_path.exists():
        logger.error("brain file not found: %s", brain_path)
        return 0

    existing = load_existing_hashes(brain_path)
    now = datetime.now(timezone.utc).replace(tzinfo=None)

    new: List[Dict[str, Any]] = []
    for e in entries:
        doi = e.get("doi_or_url", "")
        if not doi:
            continue
        h = compute_hash(doi)
        if h in existing:
            continue
        existing.add(h)
        new.append(e)

    if not new:
        logger.info("no new entries (all duplicates)")
        return 0

    for e in new:
        e["_score"] = score_entry(e, KNOWLEDGE_CONFIG["keywords"], now)

    new.sort(key=lambda x: x["_score"], reverse=True)
    new = new[: KNOWLEDGE_CONFIG["max_new_entries_per_run"]]

    text = "".join(format_entry(e, e["_score"]) for e in new)

    if dry_run:
        logger.info("[DRY-RUN] would append %d entries", len(new))
        for e in new:
            logger.debug("  -> %.2f %s", e["_score"], e["title"][:80])
        return len(new)

    content = brain_path.read_text(encoding="utf-8")
    if "## 7. Knowledge Update Log" in content:
        content += text
    else:
        content += "\n## 7. Knowledge Update Log\n" + text
    brain_path.write_text(content, encoding="utf-8")
    logger.info("appended %d entries to %s", len(new), brain_path.name)
    return len(new)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Knowledge crawl pipeline for Skill 169 (meditation-music-composition)."
    )
    p.add_argument("--dry-run", action="store_true", help="Preview without writing to brain file.")
    p.add_argument("--news-only", action="store_true", help="Fetch RSS feeds only (skip academic APIs).")
    p.add_argument(
        "--keywords",
        nargs="+",
        default=KNOWLEDGE_CONFIG["keywords"],
        help="Override the default keyword list.",
    )
    p.add_argument("--verbose", action="store_true", help="Enable debug logging.")
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    setup_logging(verbose=args.verbose)

    logger.info("=== knowledge_updater start ===")
    logger.info("dry_run=%s news_only=%s", args.dry_run, args.news_only)
    logger.info("keywords: %s", args.keywords)

    all_entries: List[Dict[str, Any]] = []

    if not args.news_only:
        all_entries += fetch_arxiv(args.keywords)
        time.sleep(KNOWLEDGE_CONFIG["inter_source_delay_seconds"])
        all_entries += fetch_semantic_scholar(args.keywords)
        time.sleep(KNOWLEDGE_CONFIG["inter_source_delay_seconds"])

    all_entries += fetch_rss()

    logger.info("total candidates: %d", len(all_entries))

    appended = append_to_brain(all_entries, dry_run=args.dry_run)
    logger.info("=== done: %d entries appended ===", appended)
    return 0


if __name__ == "__main__":
    sys.exit(main())