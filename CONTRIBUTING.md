# Contributing to meditation-music-composition

Thank you for your interest in contributing! This document outlines the process
for contributing to this Music Therapy & Applied Psychoacoustics skill.

## Getting Started

1. Fork the repository and clone your fork.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the existing tests to confirm your environment:
   ```bash
   python tools/test_knowledge_updater.py
   python tools/validate_project.py
   python tools/run_test_scenarios.py
   ```

## Development Workflow

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes. Ensure:
   - All files are UTF-8 encoded (no BOM), LF line endings.
   - No mojibake / encoding corruption in any file.
   - All validators pass: `python tools/validate_project.py`
   - All tests pass: `python tools/test_knowledge_updater.py`
   - All scenario checks pass: `python tools/run_test_scenarios.py`
3. Commit with a clear message describing the change.
4. Push and open a pull request.

## Skill File Standards

- All `.md` skill files use YAML frontmatter with `name:` and `description:`.
- Sub-skills contain sections: Role & Persona, Workflow, Output Format, Quality Gates.
- `main.md` contains: Role & Persona, Harness Execution Protocol, Quality Gates,
  Graceful Degradation, Sub-skills Available, Tools, Output Format.
- SECOND-KNOWLEDGE-BRAIN.md has 7 numbered sections with evidence tiers.
- Python tools use type hints, logging (not print), and `from __future__ import annotations`.

## Knowledge Base Contributions

When adding references to SECOND-KNOWLEDGE-BRAIN.md:
- Include DOI or URL for every entry.
- Tag each entry with an evidence tier (1-4).
- Run `python tools/knowledge_updater.py --dry-run` to verify the crawl pipeline.
- Do not fabricate DOIs or citation counts.

## Evidence Standards

- Tier 1: Systematic review / meta-analysis / official standard
- Tier 2: Peer-reviewed academic paper / RCT
- Tier 3: Industry report / professional association guideline
- Tier 4: News / blog / vendor material / traditional practice

Always flag Solfeggio frequencies as traditional practice with limited clinical
evidence (Tier 4). Never present Solfeggio claims as evidence-based.

## Reporting Issues

Use GitHub Issues to report bugs or request features. Include:
- Description of the issue or request
- Steps to reproduce (for bugs)
- Expected vs actual behavior
- Relevant file paths

## License

By contributing, you agree that your contributions will be licensed under the
MIT License.