# Configuration Directory

This directory provides dedicated, type-safe configuration management for the meditation-music-composition skill, handling environment variables, LLM parameters, system-wide feature flags, and runtime settings.

## Purpose

The `/config` directory centralizes all configuration management, providing:
- Environment-specific configuration loading
- Type-safe configuration access patterns
- Validation and schema enforcement
- Runtime parameter overrides
- Feature flag management
- Secret and credential management

## Directory Structure

```
config/
├── README.md                      # This file
├── __init__.py                    # Configuration package initialization
├── settings.yaml                  # Main configuration file
├── sources.yaml                   # Data source configurations
├── logging.yaml                   # Logging configuration
├── quality_gates.yaml             # Quality gate definitions and thresholds
├── schema.yaml                    # Configuration schema validation
├── environments/                  # Environment-specific overrides
│   ├── development.yaml           # Development environment settings
│   ├── production.yaml            # Production environment settings
│   └── testing.yaml               # Testing environment settings
└── secrets/                       # Sensitive configuration (gitignored)
    └── secrets.example.yaml      # Example secrets template
```

## Configuration Files

### settings.yaml

Main configuration file containing core settings:

```yaml
# meditation-music-composition main configuration

project:
  name: "meditation-music-composition"
  version: "1.1.0"
  domain: "Music Therapy & Applied Psychoacoustics"
  description: "Evidence-backed meditation and sound-therapy music composition harness"

analysis:
  default_language: "en"
  supported_languages: ["en", "vi"]
  quality_gates:
    universal:
      - id: "U1"
        name: "source_count"
        min_sources: 3
        min_academic: 1
      - id: "U2"
        name: "disclosure_placement"
        position: "before_recommendation"
      - id: "U3"
        name: "evidence_hierarchy"
        tiers: [1, 2, 3, 4]
      - id: "U4"
        name: "language_match"
        strict: true
      - id: "U5"
        name: "template_compliance"
        required_sections: ["executive_summary", "inputs_scope", "evidence_collected", "analysis", "disclosure", "conclusion"]
      - id: "U6"
        name: "claim_traceability"
        require_source_or_flag: true
    domain:
      - id: "G1"
        name: "brain_wave_specification"
        require_formula: true
        require_hz: true
      - id: "G2"
        name: "solfeggio_discipline"
        flag_traditional: true
        tier_level: 4
      - id: "G3"
        name: "therapy_evidence"
        require_cochrane_or_amta: true
      - id: "G4"
        name: "contraindication_screen"
        position: "before_recommendation"
        required: true

  degradation:
    levels: 5
    auto_retry: 2
    exit_on_failure: false
    banner_template: "[!] LIMITATION NOTICE: Level {level} - {message}"

  output:
    template_path: "assets/templates/composition-report.md"
    encoding: "utf-8"
    line_ending: "LF"
    bom: false

knowledge:
  base_path: "SECOND-KNOWLEDGE-BRAIN.md"
  update_schedule: "weekly"
  academic_schedule: "monday 8:00"
  news_schedule: "daily 7:00"
  sources: ["semantic_scholar", "arxiv", "rss"]
  dedup:
    method: "sha256"
    case_insensitive: true
  scoring:
    recency_weight: 0.4
    relevance_weight: 0.4
    citation_weight: 0.2
    max_score: 10
  crawl:
    timeout: 30
    max_retries: 3
    batch_size: 50

validation:
  strict_mode: false
  fail_fast: false
  warn_on_deprecated: true
  schema_validation: true

logging:
  level: "INFO"
  format: "standard"
  console: true
  file: true
  rotation: "10MB"
  retention: 5
```

### sources.yaml

Data source configurations:

```yaml
sources:
  academic:
    semantic_scholar:
      name: "Semantic Scholar"
      base_url: "https://api.semanticscholar.org/graph/v1"
      api_key: "${SEMAPHANTIC_API_KEY:}"  # Optional
      timeout: 30
      max_results: 50
      rate_limit: 100  # requests per minute
      tier: 2
      enabled: true

    arxiv:
      name: "ArXiv"
      base_url: "http://export.arxiv.org/api/query"
      timeout: 30
      max_results: 50
      categories:
        - "q-bio.NC"  # Neuroscience and behavior
        - "cs.NE"     # Neural and evolutionary computing
        - "physics.med-ph"  # Medical physics
      tier: 2
      enabled: true

  professional:
    cochrane:
      name: "Cochrane Library"
      base_url: "https://www.cochranelibrary.com/"
      search_path: "/advancedSearch"
      timeout: 30
      tier: 1
      enabled: true

    amta:
      name: "American Music Therapy Association"
      base_url: "https://www.musictherapy.org/"
      timeout: 30
      tier: 3
      enabled: true

    nccih:
      name: "NIH NCCIH"
      base_url: "https://www.nccih.nih.gov/"
      timeout: 30
      tier: 2
      enabled: true

  rss:
    music_therapy:
      name: "Music Therapy News"
      url: "https://musictherapy.org/feed/"
      update_frequency: "daily"
      timeout: 15
      tier: 3
      enabled: true

    neuroscience_news:
      name: "Neuroscience News"
      url: "https://neurosciencenews.com/feed/"
      update_frequency: "daily"
      timeout: 15
      tier: 3
      enabled: true

  fallback:
    wikipedia:
      name: "Wikipedia"
      base_url: "https://en.wikipedia.org/wiki/"
      timeout: 15
      tier: 4
      enabled: false  # Only enable in degraded mode
```

### logging.yaml

Logging configuration:

```yaml
logging:
  version: 1
  disable_existing_loggers: false

  formatters:
    standard:
      format: "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
      datefmt: "%Y-%m-%d %H:%M:%S"

    detailed:
      format: "%(asctime)s [%(levelname)s] [%(module)s:%(funcName)s:%(lineno)d] %(name)s: %(message)s"
      datefmt: "%Y-%m-%d %H:%M:%S"

    json:
      class: "pythonjsonlogger.jsonlogger.JsonFormatter"
      format: "%(asctime)s %(levelname)s %(name)s %(message)s"

  handlers:
    console:
      class: logging.StreamHandler
      level: INFO
      formatter: standard
      stream: ext://sys.stdout

    console_detailed:
      class: logging.StreamHandler
      level: DEBUG
      formatter: detailed
      stream: ext://sys.stderr

    file:
      class: logging.handlers.RotatingFileHandler
      level: DEBUG
      formatter: standard
      filename: logs/meditation_music_composition.log
      maxBytes: 10485760  # 10MB
      backupCount: 5
      encoding: utf-8

    file_json:
      class: logging.handlers.RotatingFileHandler
      level: INFO
      formatter: json
      filename: logs/meditation_music_composition.json
      maxBytes: 10485760
      backupCount: 5
      encoding: utf-8

  loggers:
    meditation_music_composition:
      level: DEBUG
      handlers: [console, file]
      propagate: false

    meditation_music_composition.knowledge:
      level: DEBUG
      handlers: [console, file, file_json]
      propagate: false

    meditation_music_composition.validation:
      level: INFO
      handlers: [console, file]
      propagate: false

  root:
    level: WARNING
    handlers: [console]
```

### quality_gates.yaml

Quality gate definitions and thresholds:

```yaml
quality_gates:
  universal:
    U1:
      name: "Source Count Requirement"
      description: "At least 3 sources cited, with at least 1 academic/authoritative"
      min_sources: 3
      min_academic: 1
      auto_fix: "fetch_from_knowledge_base"
      enforcement: "append_before_delivery"
      retry_max: 2

    U2:
      name: "Disclosure Placement"
      description: "Disclosure/limitations must appear before recommendation"
      position: "before_recommendation"
      auto_fix: "prepend_standard_disclosure"
      enforcement: "block_until_present"
      retry_max: 2

    U3:
      name: "Evidence Hierarchy"
      description: "Evidence hierarchy (Tier 1-4) stated per source"
      tiers: [1, 2, 3, 4]
      auto_fix: "annotate_source_tiers"
      enforcement: "tag_each_source"
      retry_max: 1

    U4:
      name: "Language Match"
      description: "Output language matches user preference"
      detection: "pre_flight"
      auto_fix: "translate_output"
      enforcement: "run_language_detection"
      retry_max: 1

    U5:
      name: "Template Compliance"
      description: "Output uses declared template with all required sections"
      required_sections:
        - "executive_summary"
        - "inputs_scope"
        - "evidence_collected"
        - "analysis"
        - "disclosure"
        - "conclusion"
      auto_fix: "reformat_to_template"
      enforcement: "check_sections_present"
      retry_max: 2

    U6:
      name: "Claim Traceability"
      description: "Every claim traceable to at least 1 source or flagged as analyst judgment"
      auto_fix: "flag_unsupported_claims"
      enforcement: "mark_claim_with_source_or_flag"
      retry_max: 2

  domain:
    G1:
      name: "Brain-Wave Specification"
      description: "Target brain-wave band and entrainment frequency stated with formula/method (Hz)"
      require_formula: true
      require_hz: true
      auto_fix: "define_band_and_entrainment"
      enforcement: "block_until_band_and_hz_stated"
      retry_max: 2

    G2:
      name: "Solfeggio Discipline"
      description: "Solfeggio frequencies flagged as traditional/low-evidence if used"
      flag_traditional: true
      tier_level: 4
      auto_fix: "flag_solfeggio_evidence_level"
      enforcement: "require_tier_4_caveat"
      retry_max: 1

    G3:
      name: "Therapy Evidence"
      description: "Music-therapy evidence (Cochrane/AMTA) cited for the therapeutic goal"
      require_cochrane_or_amta: true
      min_sources: 1
      auto_fix: "fetch_therapy_evidence"
      enforcement: "require_cochrane_or_amta_citation"
      retry_max: 2

    G4:
      name: "Contraindication Screen"
      description: "Contraindications (e.g. epilepsy with binaural) present before recommendation"
      position: "before_recommendation"
      required: true
      auto_fix: "prepend_contraindication_section"
      enforcement: "block_until_screen_done"
      retry_max: 2
```

### schema.yaml

Configuration schema validation:

```yaml
schema:
  version: "1.0"
  type: "object"
  required: ["project", "analysis", "knowledge", "validation", "logging"]

  properties:
    project:
      type: "object"
      required: ["name", "version", "domain"]
      properties:
        name: {"type": "string", "minLength": 1}
        version: {"type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$"}
        domain: {"type": "string"}

    analysis:
      type: "object"
      required: ["default_language", "supported_languages", "quality_gates"]
      properties:
        default_language: {"type": "string", "enum": ["en", "vi"]}
        supported_languages: {"type": "array", "items": {"type": "string"}}
        quality_gates: {"$ref": "#/definitions/quality_gates"}

    knowledge:
      type: "object"
      required: ["base_path", "update_schedule"]
      properties:
        base_path: {"type": "string"}
        update_schedule: {"type": "string"}
        sources: {"type": "array", "items": {"type": "string"}}
        dedup: {"type": "object"}
        scoring: {"type": "object"}

  definitions:
    quality_gates:
      type: "object"
      properties:
        universal: {"type": "object"}
        domain: {"type": "object"}
```

### Environment-Specific Configurations

#### development.yaml

```yaml
# Development environment overrides
analysis:
  validation:
    strict_mode: false
    fail_fast: false

logging:
  level: "DEBUG"
  console_detailed: true

knowledge:
  crawl:
    timeout: 60  # Longer timeout for debugging
    max_retries: 5

validation:
  schema_validation: true
  warn_on_deprecated: true
```

#### production.yaml

```yaml
# Production environment overrides
analysis:
  validation:
    strict_mode: true
    fail_fast: true

logging:
  level: "INFO"
  console_detailed: false
  file_json: true

knowledge:
  crawl:
    timeout: 30
    max_retries: 3

validation:
  schema_validation: true
  warn_on_deprecated: false
```

#### testing.yaml

```yaml
# Testing environment overrides
analysis:
  validation:
    strict_mode: true
    fail_fast: true

logging:
  level: "DEBUG"
  file: false  # Don't write to files during tests

knowledge:
  sources: ["mock"]  # Use mock sources
  crawl:
    timeout: 5

validation:
  schema_validation: true
```

### Secrets Configuration

#### secrets.example.yaml

Example secrets template (DO NOT commit actual secrets):

```yaml
# Example secrets configuration
# Copy to secrets.yaml and fill in actual values
# secrets.yaml is gitignored

api_keys:
  semantic_scholar: "your-api-key-here"
  # Optional: Get from https://www.semanticscholar.org/product/api#api-key

credentials:
  # Add any service credentials here
  # Example:
  # service_name:
  #   username: "your-username"
  #   password: "your-password"

tokens:
  # Add any authentication tokens here

certificates:
  # Add any certificate paths or content here
```

## Usage

### Loading Configuration

```python
from config import get_config, get_sources, get_logging_config

# Get main configuration
config = get_config()
print(config.project.version)

# Get data sources
sources = get_sources()
print(sources.academic.semantic_scholar.base_url)

# Get logging configuration
logging_config = get_logging_config()
logging.config.dictConfig(logging_config)
```

### Environment Selection

```python
import os
from config import get_config

# Set environment (default: production)
os.environ['MMC_ENVIRONMENT'] = 'development'
config = get_config()

# Or explicitly load
from config import load_environment_config
config = load_environment_config('production')
```

### Runtime Overrides

```python
from config import get_config, override_config

config = get_config()

# Temporary override
with override_config({'analysis.degradation.levels': 3}):
    # Use overridden value
    pass

# Restore original value
```

### Feature Flags

```python
from config import get_config

config = get_config()

# Check feature flag
if config.knowledge.sources.get('semantic_scholar', {}).get('enabled'):
    # Feature is enabled
    pass
```

## Configuration API

The config package provides a Python API for type-safe configuration access:

```python
# config/__init__.py
from typing import Optional, Dict, Any
import yaml
from pathlib import Path

class Config:
    """Configuration container with type-safe access patterns"""

    def __init__(self, config_dict: Dict[str, Any]):
        self._config = config_dict

    @property
    def project(self) -> ProjectConfig:
        return ProjectConfig(self._config.get('project', {}))

    @property
    def analysis(self) -> AnalysisConfig:
        return AnalysisConfig(self._config.get('analysis', {}))

    @property
    def knowledge(self) -> KnowledgeConfig:
        return KnowledgeConfig(self._config.get('knowledge', {}))

    # ... additional properties

def get_config(env: Optional[str] = None) -> Config:
    """Load and return configuration for specified environment"""
    # Implementation

def get_sources() -> SourcesConfig:
    """Load and return data sources configuration"""
    # Implementation

def get_logging_config(env: Optional[str] = None) -> Dict[str, Any]:
    """Load and return logging configuration"""
    # Implementation
```

## Configuration Validation

Configuration files are validated on load:

```python
from config import validate_config, ConfigError

try:
    config = get_config()
    validate_config(config)
except ConfigError as e:
    print(f"Configuration error: {e}")
```

## Environment Variables

Configuration can be overridden via environment variables:

```bash
# Set environment
export MMC_ENVIRONMENT=production

# Override specific settings
export MMC_LOG_LEVEL=DEBUG
export MMC_KNOWLEDGE_TIMEOUT=60
export MMC_SEMANTIC_API_KEY=your-key-here
```

## Related Files

- `/scripts` - Configuration-driven scripts
- `/assets/config-examples` - Configuration examples
- `/tools` - Legacy configuration (being migrated)
- `.env` - Local environment overrides (gitignored)
