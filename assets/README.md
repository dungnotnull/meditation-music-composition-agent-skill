# Assets Directory

This directory contains static resources, system diagrams, architecture schemas, output templates, and other non-code assets used by the meditation-music-composition skill.

## Purpose

The `/assets` directory stores static files that define the skill's architecture, visual representations, templates, and structured resources. These assets provide:
- System architecture documentation
- Visual diagrams for understanding
- Structured templates for outputs
- Quality gate and validation schemas
- Configuration examples and samples

## Directory Structure

```
assets/
├── README.md                      # This file
├── diagrams/                      # System and architecture diagrams
│   ├── architecture-overview.svg  # High-level system architecture
│   ├── harness-flow.svg          # Detailed harness execution flow
│   ├── data-flow.svg             # Data flow through the system
│   ├── quality-gates.svg         # Quality gate decision tree
│   └── knowledge-pipeline.svg    # Knowledge update pipeline
├── templates/                     # Output and document templates
│   ├── composition-report.md      # Composition specification template
│   ├── analysis-report.md        # Full analysis report template
│   ├── disclosure-notice.md       # Standard disclosure template
│   └── evidence-chain.md         # Evidence citation template
├── schemas/                       # JSON and validation schemas
│   ├── requirements-schema.json   # Requirements object schema
│   ├── composition-schema.json    # Composition spec schema
│   ├── evidence-bundle-schema.json # Evidence bundle schema
│   └── quality-gate-schema.json  # Quality gate validation schema
├── config-examples/               # Configuration file examples
│   ├── settings-example.yaml      # Main settings example
│   ├── sources-example.yaml       # Data sources example
│   └── logging-example.yaml       # Logging configuration example
└── media/                         # Static media files
    ├── brain-wave-chart.png       # EEG frequency band visualization
    ├── entrainment-methods.png    # Entrainment method comparison
    └── logo.svg                   # Project logo/icon
```

## Diagrams

### architecture-overview.svg

High-level system architecture showing:
- User input paths
- Main harness orchestration
- Sub-skill relationships
- Quality gate integration
- Knowledge pipeline flow
- External data sources

### harness-flow.svg

Detailed execution flow for the main harness:
- Pre-flight language detection
- Step 1-5 execution sequence
- Quality gate review process
- Graceful degradation paths
- Error handling flows
- Output generation

### data-flow.svg

Data flow visualization showing:
- Input sources (user, knowledge base, web)
- Data transformation through each step
- Evidence collection and synthesis
- Quality gate validation points
- Final output structure

### quality-gates.svg

Quality gate decision tree illustrating:
- Universal gates (U1-U6) flow
- Domain gates (G1-G4) enforcement
- Auto-fix and retry logic
- Exit conditions
- Degradation level triggers

### knowledge-pipeline.svg

Knowledge update pipeline showing:
- Crawl sources (Semantic Scholar, ArXiv, RSS)
- SHA256 deduplication process
- Composite scoring algorithm
- Knowledge base append operation
- Update logging and verification

## Templates

### composition-report.md

Standard template for music composition specifications:
```markdown
# Meditation Music Composition Spec

## Therapeutic Goal
[goal description] -> Target Band: [band] ([X-Y Hz])

## Entrainment Design
[method, carriers, beat frequency, layer level]

## Arrangement Parameters
[tempo, dynamic range, timbres, harmony, etc.]

## Solfeggio Layer
[frequency with Tier 4 caveat, if applicable]

## Contraindications
[safety screen results and adjustments]

## Outcomes
[metrics, methods, expected directions]

## Scenarios
[best, base, worst case descriptions]
```

### analysis-report.md

Full analysis report template with all sections:
```markdown
# Meditation & Sound-Therapy Music Composition Report
**Date:** YYYY-MM-DD | **Version:** X.X | **Language:** XX

## Executive Summary
[2-3 sentence summary]

## Inputs & Scope
[object, goals, constraints, timeframe, audience]

## Evidence Collected
[data with sources, dates, tier labels]

## Analysis / Composition Spec
[core analysis and composition design]

## Action / Control Plan
[deployment, measurement, safety actions]

## Academic & Research Evidence
[knowledge base citations with tiers]

## [!] Disclosure / Limitations
[mandatory notice before recommendation]

## Recommendation / Conclusion
[verdict, scenarios, risks, evidence chain]
```

### disclosure-notice.md

Standard disclosure templates for different situations:
- Evidence coverage disclosure
- Degradation level notice (Levels 0-4)
- Traditional practice caveat (Solfeggio)
- Safety advisories
- Limitation statements

### evidence-chain.md

Evidence citation and chain templates:
- Single source citation format
- Multiple source aggregation
- Tier labeling conventions
- Unsubstantiated claim flagging
- Evidence traceability

## Schemas

### requirements-schema.json

JSON Schema for the requirements object:
```json
{
  "type": "object",
  "required": ["object", "therapeutic_goal", "language"],
  "properties": {
    "object": {"type": "string"},
    "therapeutic_goal": {"type": "string"},
    "constraints": {"type": "array"},
    "timeframe": {"type": "string"},
    "available_inputs": {"type": "array"},
    "target_audience": {"type": "string"},
    "language": {"type": "string", "enum": ["en", "vi", "other"]},
    "contraindications_known": {"type": "array"}
  }
}
```

### composition-schema.json

JSON Schema for composition specifications:
```json
{
  "type": "object",
  "required": ["therapeutic_goal", "target_band", "entrainment_design"],
  "properties": {
    "therapeutic_goal": {"type": "string"},
    "target_band": {"type": "string", "enum": ["delta", "theta", "alpha", "beta", "gamma"]},
    "entrainment_design": {
      "type": "object",
      "properties": {
        "method": {"type": "string"},
        "carrier_frequencies": {"type": "array"},
        "beat_frequency": {"type": "number"},
        "layer_level_db": {"type": "number"}
      }
    },
    "arrangement_parameters": {
      "tempo_bpm": {"type": "number", "minimum": 40, "maximum": 120},
      "dynamic_range_db": {"type": "number", "maximum": 12}
    },
    "contraindications": {"type": "array"},
    "outcomes": {"type": "array"},
    "scenarios": {"type": "object"}
  }
}
```

### evidence-bundle-schema.json

JSON Schema for evidence bundles returned by evidence collector.

### quality-gate-schema.json

JSON Schema for quality gate validation results.

## Configuration Examples

### settings-example.yaml

Example main configuration file showing all available settings:
```yaml
# meditation-music-composition settings

project:
  name: "meditation-music-composition"
  version: "1.1.0"
  domain: "Music Therapy & Applied Psychoacoustics"

analysis:
  default_language: "en"
  supported_languages: ["en", "vi"]
  quality_gates:
    universal: ["U1", "U2", "U3", "U4", "U5", "U6"]
    domain: ["G1", "G2", "G3", "G4"]
  degradation_levels: 5
  retry_max: 2

knowledge:
  update_schedule: "weekly"
  sources: ["semantic_scholar", "arxiv", "rss"]
  dedup_method: "sha256"
  scoring_weights:
    recency: 0.4
    relevance: 0.4
    citations: 0.2
```

### sources-example.yaml

Example data sources configuration:
```yaml
sources:
  academic:
    semantic_scholar:
      base_url: "https://api.semanticscholar.org/graph/v1"
      timeout: 30
      max_results: 50
    arxiv:
      base_url: "http://export.arxiv.org/api/query"
      categories: ["q-bio.NC", "cs.NE", "physics.med-ph"]

  rss:
    music_therapy:
      url: "https://musictherapy.org/feed/"
      update_frequency: "daily"
    neuroscience:
      url: "https://neurosciencenews.com/feed/"
      update_frequency: "daily"

  professional:
    amta:
      url: "https://www.musictherapy.org/"
      tier: 3
    cochrane:
      url: "https://www.cochranelibrary.com/"
      tier: 1
```

### logging-example.yaml

Example logging configuration:
```yaml
logging:
  version: 1
  disable_existing_loggers: false

  formatters:
    standard:
      format: "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
      datefmt: "%Y-%m-%d %H:%M:%S"

  handlers:
    console:
      class: logging.StreamHandler
      level: INFO
      formatter: standard
      stream: ext://sys.stdout

    file:
      class: logging.handlers.RotatingFileHandler
      level: DEBUG
      formatter: standard
      filename: logs/meditation_music_composition.log
      maxBytes: 10485760  # 10MB
      backupCount: 5

  loggers:
    meditation_music_composition:
      level: DEBUG
      handlers: [console, file]
      propagate: false

  root:
    level: INFO
    handlers: [console]
```

## Media Files

### brain-wave-chart.png

Visualization of EEG frequency bands showing:
- Delta (0.5-4 Hz): Deep sleep
- Theta (4-8 Hz): Deep meditation, REM
- Alpha (8-13 Hz): Relaxed wakefulness
- Beta (13-30 Hz): Active thinking
- Gamma (30-100 Hz): Peak integration

Used in reports and documentation to illustrate band concepts.

### entrainment-methods.png

Comparison diagram of entrainment methods:
- Binaural beats (stereo headphones required)
- Isochronic tones (no headphones needed)
- Monaural beats (no headphones needed)

Shows effectiveness, requirements, and use cases.

### logo.svg

Project logo/icon for branding and identification.

## Usage

Assets are referenced by skills and tools:

```markdown
## Diagram Reference
See assets/diagrams/architecture-overview.svg for system overview.

## Template Usage
Use the template in assets/templates/composition-report.md for output.

## Schema Validation
Validate against assets/schemas/composition-schema.json.
```

Tools load assets as needed:

```python
from pathlib import Path

template_path = Path("assets/templates/composition-report.md")
schema_path = Path("assets/schemas/composition-schema.json")
```

## Asset Maintenance

Diagrams should be updated when:
- Architecture changes significantly
- New sub-skills are added
- Quality gates are modified
- Data sources change

Templates should be reviewed quarterly for:
- Section completeness
- Field accuracy
- Formatting consistency
- Language support

Schemas should be versioned with:
- Schema version field
- Change log
- Migration guides

## Related Files

- `/references` - Domain knowledge and templates
- `/config` - Runtime configuration
- `/skills` - Skill implementations
- `/tools` - Asset processing utilities
