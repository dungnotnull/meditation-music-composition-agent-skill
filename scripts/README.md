# Scripts Directory

This directory contains production-grade scripts for automation, database operations, ingestion routines, and local development workflows.

## Purpose

The `/scripts` directory provides executable utilities that support the meditation-music-composition skill infrastructure. These scripts handle repetitive tasks, data operations, and development workflows that need to be run independently or as part of automated pipelines.

## Available Scripts

### Core Utilities

- **knowledge_updater.py** - Academic and news crawl pipeline for the SECOND-KNOWLEDGE-BRAIN.md knowledge base
  - Fetches from Semantic Scholar, ArXiv, and RSS feeds
  - Performs SHA256 deduplication and composite scoring
  - Appends new entries with timestamps and relevance scores

- **validate_project.py** - Structural validator for the 8-File Contract
  - Verifies all required files exist and meet specifications
  - Checks frontmatter, section structure, and content requirements
  - CI-ready for automated validation

- **run_test_scenarios.py** - Production-grade test orchestrator
  - Runs defined test scenarios with structural and content validation
  - Produces detailed test results with pass/fail metrics
  - Supports individual scenario execution or full test suite

### Development Tools

- **setup_environment.py** - Environment setup and dependency verification
  - Creates required directory structure
  - Verifies Python dependencies
  - Configures logging and environment variables

- **run_quality_gates.py** - Standalone quality gate validation
  - Runs U1-U6 universal gates and G1-G4 domain gates
  - Provides detailed gate failure analysis
  - Supports auto-fix suggestions for common failures

- **export_knowledge.py** - Export knowledge base in various formats
  - Exports SECOND-KNOWLEDGE-BRAIN.md as JSON, CSV, or formatted text
  - Supports filtering by tier, date range, or keywords
  - Useful for external integrations and analysis

## Usage

All scripts can be run directly from the project root:

```bash
python scripts/knowledge_updater.py --help
python scripts/validate_project.py
python scripts/run_test_scenarios.py --scenario standard
```

### Common Operations

```bash
# Update knowledge base with latest research
python scripts/knowledge_updater.py

# Preview knowledge updates without writing
python scripts/knowledge_updater.py --dry-run

# Validate project structure
python scripts/validate_project.py

# Run all test scenarios
python scripts/run_test_scenarios.py

# Run specific test scenario
python scripts/run_test_scenarios.py --scenario minimal-input

# Setup development environment
python scripts/setup_environment.py
```

## Configuration

Scripts use the configuration from `/config` directory:

- `config/settings.yaml` - Main configuration settings
- `config/sources.yaml` - Data source configurations
- `config/logging.yaml` - Logging configurations

Environment-specific overrides can be provided via:

```bash
export MMC_CONFIG_PATH=/path/to/config
python scripts/knowledge_updater.py
```

## Error Handling

All scripts follow consistent error handling patterns:

- Exit code 0: Success
- Exit code 1: Configuration or file error
- Exit code 2: Upstream source unreachable
- Exit code 3: Validation failure

Errors are logged to `/logs` directory with detailed context for debugging.

## Dependencies

Core dependencies are listed in `requirements.txt`:

- `requests>=2.31.0` - HTTP client for API calls
- `feedparser>=6.0.10` - RSS feed parsing
- `python-dateutil>=2.8.2` - Date parsing utilities
- `pyyaml>=6.0` - YAML configuration parsing
- `rich>=13.0` - Terminal output formatting (dev mode)

## Development

When adding new scripts:

1. Follow the naming convention: `name.py` for primary modules
2. Include comprehensive docstrings with usage examples
3. Add `--help` support for all user-facing scripts
4. Use consistent exit codes (0=success, 1=config, 2=upstream, 3=validation)
5. Add logging support via the configured logging system
6. Include type hints for all function signatures
7. Write tests in `tests/test_scripts.py`

## Maintenance

Scripts should be reviewed quarterly for:
- Dependency updates and security patches
- Performance optimization opportunities
- Error handling completeness
- Documentation accuracy

## Related Files

- `/config` - Configuration management
- `/tools` - Legacy tools directory (being migrated to scripts)
- `/logs` - Script execution logs
- `requirements.txt` - Python dependencies
