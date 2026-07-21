#!/usr/bin/env python3
"""
test_knowledge_updater.py - Skill 169: meditation-music-composition
===================================================================

Unit tests for the knowledge crawl pipeline: hash dedup, scoring, entry
formatting, config integrity, and append logic.

Run:
    python tools/test_knowledge_updater.py
    python -m pytest tools/test_knowledge_updater.py  (if pytest installed)

Exit 0 = all pass, exit 1 = failure.
"""

from __future__ import annotations

import datetime
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import knowledge_updater as ku


# ---------------------------------------------------------------------------
# Test helpers
# ---------------------------------------------------------------------------

PASS_COUNT = 0
FAIL_COUNT = 0


def assert_true(condition: bool, label: str) -> None:
    global PASS_COUNT, FAIL_COUNT
    if condition:
        PASS_COUNT += 1
        print(f"  [PASS] {label}")
    else:
        FAIL_COUNT += 1
        print(f"  [FAIL] {label}")


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

def test_hash_deterministic() -> None:
    """Same identifier produces same hash; different identifiers differ."""
    a = ku.compute_hash("https://example.com/paper/1")
    b = ku.compute_hash("https://example.com/paper/1")
    c = ku.compute_hash("https://example.com/paper/2")
    assert_true(a == b, "hash: identical inputs match")
    assert_true(a != c, "hash: different inputs differ")


def test_hash_normalisation() -> None:
    """Hash is case-insensitive and whitespace-insensitive."""
    a = ku.compute_hash("  HTTPS://Example.COM/1  ")
    b = ku.compute_hash("https://example.com/1")
    assert_true(a == b, "hash: case + whitespace normalisation")


def test_score_range() -> None:
    """Score is always in [0, 10]."""
    e = {
        "title": ku.KNOWLEDGE_CONFIG["domain"],
        "abstract": ku.KNOWLEDGE_CONFIG["domain"],
        "published_date": datetime.datetime.now(),
        "citation_count": 10,
    }
    s = ku.score_entry(e, ku.KNOWLEDGE_CONFIG["keywords"], datetime.datetime.now())
    assert_true(0 <= s <= 10, f"score in [0,10]: got {s}")


def test_score_recency_decay() -> None:
    """Older entries score lower on recency."""
    now = datetime.datetime.now()
    fresh = {
        "title": "test",
        "abstract": "",
        "published_date": now,
        "citation_count": 0,
    }
    old = {
        "title": "test",
        "abstract": "",
        "published_date": datetime.datetime(2000, 1, 1),
        "citation_count": 0,
    }
    s_fresh = ku.score_entry(fresh, [""], now)
    s_old = ku.score_entry(old, [""], now)
    assert_true(s_fresh > s_old, f"recency: fresh({s_fresh}) > old({s_old})")


def test_score_keyword_relevance() -> None:
    """Entries matching more keywords score higher."""
    now = datetime.datetime.now()
    base = {"published_date": now, "citation_count": 0}
    high_match = {
        "title": "brain wave entrainment binaural alpha theta",
        "abstract": "music therapy stress reduction",
        **base,
    }
    no_match = {"title": "quantum computing", "abstract": "cryptography", **base}
    s_high = ku.score_entry(high_match, ku.KNOWLEDGE_CONFIG["keywords"], now)
    s_low = ku.score_entry(no_match, ku.KNOWLEDGE_CONFIG["keywords"], now)
    assert_true(s_high > s_low, f"relevance: matching({s_high}) > non-matching({s_low})")


def test_score_citation_count() -> None:
    """Higher citation count increases score."""
    now = datetime.datetime.now()
    base = {"title": "x", "abstract": "", "published_date": now}
    high_cit = {**base, "citation_count": 500}
    low_cit = {**base, "citation_count": 1}
    s_high = ku.score_entry(high_cit, [""], now)
    s_low = ku.score_entry(low_cit, [""], now)
    assert_true(s_high > s_low, f"citations: high({s_high}) > low({s_low})")


def test_format_entry() -> None:
    """format_entry produces the expected Markdown fields."""
    txt = ku.format_entry(
        {
            "title": "Test Paper",
            "authors": ["Author A", "Author B"],
            "year": 2026,
            "venue": "Test Venue",
            "doi_or_url": "https://example.com/1",
            "abstract": "Abstract text.",
        },
        7.5,
    )
    assert_true("DOI/URL:" in txt, "format: DOI/URL field")
    assert_true("Relevance Score:" in txt, "format: Relevance Score field")
    assert_true("Authors:" in txt, "format: Authors field")
    assert_true("7.5/10" in txt, "format: score value")
    assert_true("Test Paper" in txt, "format: title in output")


def test_append_dedup() -> None:
    """append_to_brain skips entries already present (by hash)."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write("## 7. Knowledge Update Log\n\n### 2026-01-01 - Existing\n")
        f.write("- **DOI/URL:** https://example.com/existing\n")
        tmp_path = Path(f.name)
    try:
        existing = ku.load_existing_hashes(brain_path=tmp_path)
        assert_true(len(existing) == 1, "dedup: loaded 1 existing hash")
        entries = [{"doi_or_url": "https://example.com/existing", "title": "dup"}]
        n = ku.append_to_brain(entries, dry_run=True, brain_path=tmp_path)
        assert_true(n == 0, "dedup: duplicate not appended")
        entries_new = [{"doi_or_url": "https://example.com/new", "title": "new",
                        "authors": ["A"], "year": 2026, "venue": "V",
                        "abstract": "ab", "published_date": datetime.datetime.now(),
                        "citation_count": 0}]
        n2 = ku.append_to_brain(entries_new, dry_run=True, brain_path=tmp_path)
        assert_true(n2 == 1, "dedup: new entry would be appended")
    finally:
        os.unlink(str(tmp_path))


def test_config_integrity() -> None:
    """KNOWLEDGE_CONFIG has all required keys."""
    cfg = ku.KNOWLEDGE_CONFIG
    required_keys = {"domain", "keywords", "scoring_weights", "max_results_per_source",
                     "max_new_entries_per_run", "arxiv_base", "semantic_scholar_base",
                     "rss_feeds", "authoritative_docs"}
    for key in required_keys:
        assert_true(key in cfg, f"config: key '{key}' present")
    weights = cfg["scoring_weights"]
    total_w = weights["recency"] + weights["keyword_relevance"] + weights["citation_count"]
    assert_true(abs(total_w - 1.0) < 0.01, f"config: weights sum to 1.0 (got {total_w})")
    assert_true(len(cfg["keywords"]) >= 5, f"config: >=5 keywords (got {len(cfg['keywords'])})")


def test_entry_dataclass() -> None:
    """KnowledgeEntry dataclass converts to dict correctly."""
    e = ku.KnowledgeEntry(
        title="T", authors=["A"], year=2026, venue="V",
        doi_or_url="https://x", abstract="ab",
        published_date=None, citation_count=0, source="rss",
    )
    d = e.to_dict()
    assert_true(d["title"] == "T", "dataclass: title")
    assert_true(d["doi_or_url"] == "https://x", "dataclass: doi_or_url")
    assert_true(d["source"] == "rss", "dataclass: source")


# ---------------------------------------------------------------------------
# Runner
# ---------------------------------------------------------------------------

def run_all() -> int:
    tests = [
        test_hash_deterministic,
        test_hash_normalisation,
        test_score_range,
        test_score_recency_decay,
        test_score_keyword_relevance,
        test_score_citation_count,
        test_format_entry,
        test_append_dedup,
        test_config_integrity,
        test_entry_dataclass,
    ]
    for t in tests:
        print(f"\n[{t.__name__}]")
        t()
    print(f"\n{'='*50}")
    print(f"Results: {PASS_COUNT} passed, {FAIL_COUNT} failed")
    if FAIL_COUNT == 0:
        print("ALL knowledge_updater tests PASSED")
    return 0 if FAIL_COUNT == 0 else 1


if __name__ == "__main__":
    sys.exit(run_all())