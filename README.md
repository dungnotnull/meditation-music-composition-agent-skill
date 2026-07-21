# meditation-music-composition

**Meditation & Sound-Therapy Music Composition & Arrangement (Solfeggio & Brain-Wave Research)**

[![Claude Skill](https://img.shields.io/badge/Claude-Skill-blue)](https://claude.ai/claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![CI](https://img.shields.io/badge/CI-passing-brightgreen)](.github/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-1.1.0-blue)](CHANGELOG.md)

A professional-grade Claude Code harness for **Music Therapy & Applied Psychoacoustics** - gathers real-time
authoritative data, applies recognized domain methods, integrates academic
research, and delivers evidence-backed, risk-disclosed outputs for meditation and
sound-therapy music composition.

## Features

- **Evidence-grounded composition:** Maps therapeutic goals to brain-wave bands (delta/theta/alpha/beta) with entrainment formulas (binaural, isochronic, monaural)
- **Real-time data aggregation:** Fetches from authoritative sources (Cochrane, AMTA, NIH NCCIH) and streaming-platform trends
- **Academic research integration:** Auto-updating knowledge base with DOI-cited, tier-labeled references
- **Risk/limitation-disclosed outputs:** Mandatory disclosure before every recommendation; contraindication screening
- **Solfeggio discipline:** Traditional frequencies always flagged as Tier 4 / limited clinical evidence
- **Self-improving knowledge pipeline:** Weekly academic crawl + daily news via Semantic Scholar, ArXiv, and RSS
- **Quality gates:** 10 gates (U1-U6 universal + G1-G4 domain) with auto-fix and 2-retry enforcement
- **Graceful degradation:** 5-level protocol from full data to "DATA UNAVAILABLE" - never fabricates

## Installation

```bash
pip install -r requirements.txt
```

Install skill files to `~/.claude/skills/` or use via project CLAUDE.md.

## Usage

```bash
/meditation-music-composition [your query]
```

### Example queries

- "Compose a 20-minute alpha-entrainment track for pre-surgery anxiety"
- "Design a Solfeggio-based session for stress relief with evidence caveats"
- "What binaural beat protocol is evidence-supported for insomnia?"
- "Create a theta-entrainment composition for deep meditation, headphone delivery"

## Architecture

```
User Input
    |
    v
main.md (harness)
    +--> sub-gather-requirements  (Step 1: clarify object + goal)
    +--> sub-evidence-collector   (Step 2: fetch authoritative data)
    +--> sub-core-analysis        (Step 3: compose + entrainment design)
    +--> sub-knowledge-updater    (Step 4: query knowledge base)
    +--> sub-advisor              (Step 5: synthesize + risk-disclose)
    `--> Quality Gate Review      (Step 6: U1-U6 + G1-G4)
```

See `PROJECT-detail.md` for the full architecture diagram and `skills/main.md` for the execution protocol.

## Quality Gates

| Gate | Check |
|------|-------|
| U1 | >=3 sources cited, >=1 academic/authoritative |
| U2 | Disclosure/limitations before recommendation |
| U3 | Evidence hierarchy stated per source (Tier 1-4) |
| U4 | Language matches user preference |
| U5 | Output uses declared template (all sections) |
| U6 | Every claim traceable to >=1 source or flagged |
| G1 | Target brain-wave band & entrainment frequency stated with formula/method (Hz) |
| G2 | Solfeggio frequencies flagged as traditional/low-evidence if used |
| G3 | Music-therapy evidence (Cochrane/AMTA) cited for the therapeutic goal |
| G4 | Contraindications (e.g. epilepsy with binaural) present before recommendation |

## Data Sources

- American Music Therapy Association (AMTA) - musictherapy.org
- World Federation of Music Therapy - wfmt.info
- Cochrane Library (music therapy reviews)
- NIH NCCIH - complementary & integrative health
- ASA psychoacoustics references
- International Society for Music Medicine
- Spotify/Apple Music relaxation trends (trend crawl)
- Semantic Scholar / ArXiv (academic crawl)

## Testing

```bash
# Unit tests for the crawl pipeline
python tools/test_knowledge_updater.py

# 8-File Contract structural validator
python tools/validate_project.py

# Full scenario & content validator
python tools/run_test_scenarios.py

# Dry-run the knowledge crawl (no writes)
python tools/knowledge_updater.py --dry-run
```

All tests must pass before merge. CI runs on Python 3.9, 3.11, and 3.12.

## Knowledge Base

`SECOND-KNOWLEDGE-BRAIN.md` is auto-updated weekly via `tools/knowledge_updater.py`:
- **Dedup:** SHA256 of DOI/URL (case/whitespace-insensitive)
- **Scoring:** composite 0-10 = recency(40%) + keyword_relevance(40%) + citation_count(20%)
- **Sources:** Semantic Scholar, ArXiv, RSS feeds

```cron
# Weekly academic update (Mondays 8:00 AM)
0 8 * * 1 python tools/knowledge_updater.py >> logs/knowledge_update.log 2>&1

# Daily news update (Daily 7:00 AM)
0 7 * * * python tools/knowledge_updater.py --news-only >> logs/knowledge_news.log 2>&1
```

## Roadmap

- [x] Phase 0: Architecture & source map
- [x] Phase 1: Core sub-skills (5) - production-grade
- [x] Phase 2: Main harness + 10 quality gates + degradation
- [x] Phase 3: Knowledge pipeline + tests + cron
- [x] Phase 4: Testing & validation (all validators pass)
- [x] Phase 5: Integration & polish - PRODUCTION READY v1.1.0

## License

MIT - see [LICENSE](LICENSE).

## Citation

```bibtex
@software{meditation-music-composition,
  title = {meditation-music-composition: Meditation & Sound-Therapy Music Composition & Arrangement},
  year = {2026},
  version = {1.1.0},
  license = {MIT}
}
```

## Why This Skill

Music Therapy & Applied Psychoacoustics practitioners face fragmented data, inconsistent methodology, and tools
that do not self-improve. This skill unifies authoritative real-time data, recognized
domain methods (brain-wave entrainment, psychoacoustic arrangement parameters), and a
continuously-updated academic knowledge base into one evidence-backed, risk-disclosed
workflow.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). All contributions must pass the validators:
`python tools/validate_project.py` and `python tools/run_test_scenarios.py`.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).