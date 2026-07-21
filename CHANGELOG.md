# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2026-07-11

### Added
- Production-grade `tools/validate_project.py` for 8-File Contract validation
- `LICENSE` (MIT), `CONTRIBUTING.md`, `CHANGELOG.md`, `CODE_OF_CONDUCT.md`
- `pyproject.toml` for modern Python packaging
- GitHub Actions CI workflow (`.github/workflows/ci.yml`)
- `tools/__init__.py` for package importability
- Type hints, logging, and dataclass model in `knowledge_updater.py`
- Expanded test suite in `test_knowledge_updater.py` (10 tests)
- Deep domain content in all sub-skills (brain-wave bands table, entrainment formulas,
  arrangement parameters, outcome metrics, contraindication screen)
- Evidence hierarchy, scoring rubric, and composition framework in SECOND-KNOWLEDGE-BRAIN.md
- 8 DOI-cited references in knowledge base (up from 4)

### Changed
- Fixed encoding corruption (mojibake) across all files - clean UTF-8 no-BOM
- Fixed "4 specialized sub-skills" -> "5" in main.md Role & Persona
- Upgraded `requirements.txt` to reflect actual dependencies
- Enhanced `.gitignore` for Python/IDE artifacts
- All sub-skills now have domain-specific content (not generic templates)
- main.md quality gates now include enforcement logic for all gates

### Fixed
- UTF-8 mojibake throughout markdown and Python files
- Sub-skill count mismatch in main.md
- Missing `validate_project.py` referenced in TEST_RESULTS.md
- Missing LICENSE file referenced in README.md

## [1.0.0] - 2026-07-10

### Added
- Initial release: 5 sub-skills, main harness, knowledge base, crawl pipeline
- 6 phases (0-5) of development completed
- Quality gates U1-U6 + G1-G4
- Graceful degradation protocol (5 levels)
- Test scenarios (5) with gate coverage matrix