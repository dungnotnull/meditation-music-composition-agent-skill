---
name: meditation-music-composition
description: Meditation & Sound-Therapy Music Composition & Arrangement (Solfeggio & Brain-Wave Research) - Music Therapy & Applied Psychoacoustics evidence-backed analysis harness. Use this skill when composing meditation or sound-therapy music, designing binaural beat or isochronic tone protocols, researching Solfeggio frequencies, creating music therapy interventions, or needing evidence-based guidance on brain-wave entrainment for relaxation, sleep, anxiety reduction, or therapeutic goals. Use for music therapy professionals, sound healers, app developers, researchers, or anyone working with psychoacoustic composition.
version: "1.1.0"
compatibility:
  tools:
    - WebSearch
    - WebFetch
    - Read
    - Write
    - Bash
    - Skill
  min_claude_version: "4.6"
---

# SKILL.md - meditation-music-composition

## Skill Registration & Resolution

### Skill Identity

- **Name:** `meditation-music-composition`
- **Version:** 1.1.0
- **Domain:** Music Therapy & Applied Psychoacoustics
- **Type:** Analysis & Composition Harness
- **Execution Mode:** Sequential Skill Orchestration

### Registration

This skill is registered in the Claude Code skill system via:
1. **File-based:** Located at `~/.claude/skills/meditation-music-composition/SKILL.md`
2. **Project-based:** Activated via project `CLAUDE.md` file
3. **Trigger phrase:** `/meditation-music-composition [query]`

### Resolution

Claude resolves this skill when:
- User explicitly invokes `/meditation-music-composition`
- User query contains meditation/music therapy/brain-wave/entrainment keywords
- Context indicates composition or analysis of therapeutic audio
- Professional music therapy or psychoacoustic guidance is needed

## Skill Architecture

### Design Pattern: Sequential Skill Orchestration

This skill uses a **hierarchical sequential orchestration pattern** where a main harness (`skills/main.md`) coordinates 5 specialized sub-skills in strict order, with quality gate validation at each step.

```
User Input
    ↓
main.md (Harness Orchestrator)
    ├─→ Step 1: sub-gather-requirements
    ├─→ Step 2: sub-evidence-collector
    ├─→ Step 3: sub-core-analysis
    ├─→ Step 4: sub-knowledge-updater
    ├─→ Step 5: sub-advisor
    └─→ Step 6: Quality Gate Review (U1-U6 + G1-G4)
        ↓
Final Output
```

### Sub-Skill Registry

| Sub-Skill | File | Purpose | Input Schema | Output Schema |
|-----------|------|---------|--------------|----------------|
| `sub-gather-requirements` | `skills/sub-gather-requirements.md` | Clarify analysis scope and constraints | UserQuery | RequirementsObject |
| `sub-evidence-collector` | `skills/sub-evidence-collector.md` | Fetch authoritative domain data | RequirementsObject | EvidenceBundle |
| `sub-core-analysis` | `skills/sub-core-analysis.md` | Compose evidence-based music specs | EvidenceBundle + Requirements | CompositionSpec |
| `sub-knowledge-updater` | `skills/sub-knowledge-updater.md` | Query academic knowledge base | TopicKeywords | KnowledgeEvidence |
| `sub-advisor` | `skills/sub-advisor.md` | Synthesize risk-disclosed conclusions | CompositionSpec + Evidence | FinalReport |

## Input/Output Schemas

### Input Schema (UserQuery)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "description": "User query for meditation music composition",
  "required": ["query"],
  "properties": {
    "query": {
      "type": "string",
      "description": "Natural language query describing the composition or analysis request",
      "examples": [
        "Compose a 20-minute alpha-entrainment track for pre-surgery anxiety",
        "Design a Solfeggio-based session for stress relief with evidence caveats",
        "What binaural beat protocol is evidence-supported for insomnia?"
      ]
    },
    "language": {
      "type": "string",
      "enum": ["en", "vi", "auto"],
      "default": "auto",
      "description": "Output language preference (auto-detect if 'auto')"
    },
    "constraints": {
      "type": "array",
      "items": {"type": "string"},
      "description": "Specific constraints or limitations for the composition",
      "examples": ["headphone delivery only", "no Solfeggio frequencies", "max duration 30min"]
    },
    "target_audience": {
      "type": "string",
      "description": "Intended audience for the composition",
      "examples": ["clinical population", "general relaxation", "meditation practitioners"]
    },
    "delivery_format": {
      "type": "string",
      "enum": ["headphones", "speakers", "streaming", "any"],
      "default": "any",
      "description": "Delivery format for the composition"
    }
  }
}
```

### Internal Schema (RequirementsObject)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "description": "Structured requirements object passed between sub-skills",
  "required": ["object", "therapeutic_goal", "language", "scope"],
  "properties": {
    "object": {
      "type": "string",
      "description": "Object of analysis/composition"
    },
    "therapeutic_goal": {
      "type": "string",
      "enum": ["sleep", "deep_meditation", "relaxation", "focus", "anxiety_reduction", "stress_reduction", "other"],
      "description": "Primary therapeutic goal"
    },
    "language": {
      "type": "string",
      "enum": ["en", "vi"],
      "description": "Output language"
    },
    "scope": {
      "type": "string",
      "description": "Analysis scope and boundaries"
    },
    "constraints": {
      "type": "array",
      "items": {"type": "string"},
      "description": "User-specified constraints"
    },
    "timeframe": {
      "type": "string",
      "description": "Timeframe for composition or analysis"
    },
    "available_inputs": {
      "type": "array",
      "items": {"type": "string"},
      "description": "Available input materials or data"
    },
    "target_audience": {
      "type": "string",
      "description": "Target audience for the composition"
    },
    "delivery_format": {
      "type": "string",
      "enum": ["headphones", "speakers", "streaming", "any"],
      "description": "Delivery format"
    },
    "contraindications_known": {
      "type": "array",
      "items": {"type": "string"},
      "description": "Known contraindications or safety considerations",
      "examples": ["epilepsy", "tinnitus", "PTSD", "hearing_impairment", "pregnancy"]
    }
  }
}
```

### Internal Schema (EvidenceBundle)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "description": "Bundle of authoritative evidence collected by evidence-collector",
  "required": ["current_data", "authoritative_docs", "degradation_level"],
  "properties": {
    "current_data": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "source": {"type": "string"},
          "data": {"type": "object"},
          "timestamp": {"type": "string", "format": "date-time"},
          "tier": {"type": "integer", "minimum": 1, "maximum": 4}
        }
      },
      "description": "Current real-time data with sources and timestamps"
    },
    "authoritative_docs": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "title": {"type": "string"},
          "source": {"type": "string"},
          "url": {"type": "string"},
          "date": {"type": "string"},
          "tier": {"type": "integer", "minimum": 1, "maximum": 4},
          "excerpt": {"type": "string"}
        }
      },
      "description": "Authoritative documents and standards"
    },
    "recent_news": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "title": {"type": "string"},
          "source": {"type": "string"},
          "url": {"type": "string"},
          "date": {"type": "string"},
          "tier": {"type": "integer", "minimum": 1, "maximum": 4}
        }
      },
      "description": "Recent domain news and developments"
    },
    "reference_benchmarks": {
      "type": "array",
      "items": {"type": "object"},
      "description": "Reference benchmarks from knowledge base"
    },
    "degradation_level": {
      "type": "integer",
      "minimum": 0,
      "maximum": 4,
      "description": "Data availability degradation level (0=full, 4=unavailable)"
    }
  }
}
```

### Internal Schema (CompositionSpec)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "description": "Detailed music composition specification",
  "required": ["therapeutic_goal", "target_band", "entrainment_design", "arrangement_parameters"],
  "properties": {
    "therapeutic_goal": {
      "type": "string",
      "description": "Primary therapeutic goal"
    },
    "target_band": {
      "type": "string",
      "enum": ["delta", "theta", "alpha", "beta", "gamma"],
      "description": "Target brain-wave frequency band"
    },
    "target_frequency_range": {
      "type": "string",
      "description": "Target frequency range in Hz",
      "pattern": "^\\d+\\.?\\d*-\\d+\\.?\\d*\\s*Hz$"
    },
    "entrainment_design": {
      "type": "object",
      "required": ["method", "beat_frequency"],
      "properties": {
        "method": {
          "type": "string",
          "enum": ["binaural", "isochronic", "monaural", "music_only"],
          "description": "Entrainment method"
        },
        "carrier_frequencies": {
          "type": "array",
          "items": {"type": "number"},
          "description": "Carrier frequencies in Hz",
          "minItems": 1
        },
        "beat_frequency": {
          "type": "number",
          "description": "Beat frequency in Hz",
          "exclusiveMinimum": 0,
          "maximum": 40
        },
        "layer_level_db": {
          "type": "number",
          "description": "Layer level relative to musical layer (dB)",
          "minimum": -30,
          "maximum": 0
        },
        "formula": {
          "type": "string",
          "description": "Mathematical formula for entrainment calculation"
        }
      }
    },
    "arrangement_parameters": {
      "type": "object",
      "properties": {
        "tempo_bpm": {
          "type": "integer",
          "minimum": 40,
          "maximum": 120,
          "description": "Tempo in beats per minute"
        },
        "dynamic_range_db": {
          "type": "number",
          "maximum": 12,
          "description": "Dynamic range in decibels"
        },
        "timbres": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Primary timbres and instruments"
        },
        "harmonic_rhythm_bars": {
          "type": "integer",
          "minimum": 1,
          "maximum": 16,
          "description": "Chords per harmonic change"
        },
        "tonality": {
          "type": "string",
          "description": "Key or mode"
        },
        "form": {
          "type": "string",
          "description": "Musical form structure"
        },
        "reverb_decay": {
          "type": "number",
          "description": "Reverb decay time in seconds"
        }
      }
    },
    "solfeggio_layer": {
      "type": "object",
      "properties": {
        "frequency": {
          "type": "number",
          "description": "Solfeggio frequency in Hz"
        },
        "traditional_claim": {
          "type": "string",
          "description": "Traditional claim associated with frequency"
        },
        "evidence_tier": {
          "type": "integer",
          "enum": [4],
          "description": "Evidence tier (always 4 for Solfeggio)"
        }
      }
    },
    "contraindications": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "condition": {"type": "string"},
          "adjustment": {"type": "string"},
          "rationale": {"type": "string"}
        }
      },
      "description": "Contraindication screening results and adjustments"
    },
    "outcomes": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "metric": {"type": "string"},
          "expected_direction": {"type": "string"},
          "measurement_method": {"type": "string"}
        }
      },
      "description": "Measurable outcomes with metrics and methods"
    },
    "scenarios": {
      "type": "object",
      "properties": {
        "best": {"type": "string"},
        "base": {"type": "string"},
        "worst": {"type": "string"}
      },
      "description": "Best/base/worst case scenario descriptions"
    }
  }
}
```

### Output Schema (FinalReport)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "description": "Final meditation music composition report",
  "required": ["report_header", "executive_summary", "inputs_scope", "evidence_collected", "composition_spec", "disclosure", "conclusion", "quality_gate_checklist"],
  "properties": {
    "report_header": {
      "type": "object",
      "required": ["title", "date", "version", "language", "domain"],
      "properties": {
        "title": {"type": "string"},
        "date": {"type": "string", "format": "date"},
        "version": {"type": "string"},
        "language": {"type": "string", "enum": ["en", "vi"]},
        "domain": {"type": "string"}
      }
    },
    "executive_summary": {
      "type": "string",
      "description": "2-3 sentence summary of verdict and headline action"
    },
    "inputs_scope": {
      "type": "object",
      "description": "Analysis inputs and scope definition"
    },
    "evidence_collected": {
      "type": "object",
      "description": "Collected evidence with sources, dates, and tier labels"
    },
    "composition_spec": {
      "$ref": "#/definitions/CompositionSpec",
      "description": "Core composition specification"
    },
    "academic_evidence": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "citation": {"type": "string"},
          "tier": {"type": "integer", "minimum": 1, "maximum": 4},
          "relevance": {"type": "string"}
        }
      },
      "description": "Academic and research evidence from knowledge base"
    },
    "disclosure": {
      "type": "object",
      "required": ["coverage", "limitations", "safety_advisories"],
      "properties": {
        "coverage": {"type": "string"},
        "limitations": {"type": "array", "items": {"type": "string"}},
        "safety_advisories": {"type": "array", "items": {"type": "string"}}
      },
      "description": "Mandatory disclosure section"
    },
    "conclusion": {
      "type": "object",
      "required": ["verdict", "key_risks", "evidence_chain", "remediation"],
      "properties": {
        "verdict": {
          "type": "string",
          "enum": [
            "Evidence-Based Composition",
            "Promising (emerging evidence)",
            "Limited Evidence (traditional)",
            "Inconclusive"
          ]
        },
        "key_risks": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "risk": {"type": "string"},
              "probability": {"type": "string"},
              "impact": {"type": "string"}
            }
          }
        },
        "evidence_chain": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Evidence traceability chain"
        },
        "remediation": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Remediation actions and next steps"
        }
      },
      "description": "Final conclusion with verdict and recommendations"
    },
    "quality_gate_checklist": {
      "type": "object",
      "description": "Quality gate pass/fail checklist with limitations"
    }
  }
}
```

## Tool Definitions

### Required Tools

| Tool | Purpose | Usage Pattern | Sub-Skills |
|------|---------|---------------|------------|
| **WebSearch** | Live domain research | Search Cochrane, AMTA, academic sources | evidence-collector, core-analysis, knowledge-updater |
| **WebFetch** | Document retrieval | Fetch papers, guidelines, standards | evidence-collector |
| **Read** | Knowledge base access | Read SECOND-KNOWLEDGE-BRAIN.md, reference files | All sub-skills |
| **Write** | Knowledge updates | Append to knowledge base via knowledge_updater.py | knowledge-updater |
| **Bash** | Script execution | Run knowledge_updater.py pipeline | main (knowledge updates) |
| **Skill** | Sub-skill invocation | Orchestrate 5 sub-skills sequentially | main |

### Tool Usage Protocols

#### WebSearch Protocol

```markdown
# When to use WebSearch
- Gap-filling when knowledge base lacks current evidence
- Fetching latest Cochrane reviews or AMTA guidelines
- Verifying recent developments or updated standards
- Maximum 2-3 queries per analysis (avoid over-fetching)

# Search patterns
"Cochrane review music therapy [therapeutic goal]"
"AMTA clinical practice [condition]"
"brain wave entrainment [specific method] evidence"
```

#### Read Protocol

```markdown
# Knowledge base access
- Read SECOND-KNOWLEDGE-BRAIN.md for domain evidence
- Read reference files for frameworks and templates
- Load configuration from config/ directory

# Read frequency
- Knowledge base: every analysis (Steps 3, 4)
- Reference files: as needed per sub-skill
- Configuration: once per session
```

#### Skill Invocation Protocol

```markdown
# Sub-skill invocation order (MANDATORY)
1. Skill("sub-gather-requirements") -> RequirementsObject
2. Skill("sub-evidence-collector") -> EvidenceBundle
3. Skill("sub-core-analysis") -> CompositionSpec
4. Skill("sub-knowledge-updater") -> KnowledgeEvidence
5. Skill("sub-advisor") -> FinalReport

# Error handling
- If sub-skill fails: apply degradation protocol
- If sub-skill times out: retry once, then degrade
- If sub-skill returns invalid output: flag, continue to next step
```

## Execution Flow

### Phase 1: Pre-Flight

```python
# Language detection
LANG = detect_language(user_query)

# Configuration loading
config = load_config(env="production")
sources = load_sources()

# Quality gate initialization
gates = initialize_quality_gates(config)
```

### Phase 2: Sequential Execution

```python
# Step 1: Gather requirements
requirements = Skill("sub-gather-requirements", {
    "query": user_query,
    "language": LANG
})

# Step 2: Collect evidence
evidence = Skill("sub-evidence-collector", {
    "requirements": requirements,
    "sources": sources
})

# Step 3: Core analysis
composition = Skill("sub-core-analysis", {
    "requirements": requirements,
    "evidence": evidence
})

# Step 4: Knowledge query
knowledge = Skill("sub-knowledge-updater", {
    "topics": extract_topics(composition),
    "language": LANG
})

# Step 5: Synthesis
report = Skill("sub-advisor", {
    "composition": composition,
    "evidence": evidence,
    "knowledge": knowledge
})
```

### Phase 3: Quality Gate Review

```python
# Run all gates
checklist = run_quality_gates(report, gates)

# Auto-fix failures
for gate in checklist.failed_gates:
    fixed = apply_auto_fix(gate, report)
    if not fixed and gate.retries < 2:
        gate.retries += 1
        retry_gate(gate, report)
    else:
        flag_limitation(gate)

# Deliver output
deliver_report(report, checklist)
```

## Quality Gates

### Universal Gates (U1-U6)

| Gate | Check | Auto-Fix | Enforcement |
|------|-------|----------|-------------|
| U1 | >=3 sources, >=1 academic | Fetch from knowledge base | Append before delivery |
| U2 | Disclosure before recommendation | Prepend disclosure | Block until present |
| U3 | Evidence hierarchy per source | Annotate tiers | Tag each source |
| U4 | Language match | Translate output | Run detection |
| U5 | Template compliance | Reformat | Check sections |
| U6 | Claims traceable | Flag unsupported | Mark each claim |

### Domain Gates (G1-G4)

| Gate | Check | Auto-Fix | Enforcement |
|------|-------|----------|-------------|
| G1 | Band + Hz with formula | Define band & Hz | Block until stated |
| G2 | Solfeggio flagged Tier 4 | Flag evidence level | Require caveat |
| G3 | Cochrane/AMTA cited | Fetch therapy evidence | Require citation |
| G4 | Contraindications screened | Prepend section | Block until done |

## Graceful Degradation

### Degradation Levels

```
Level 0: All primary sources available → Full analysis
Level 1: Some sources fail → Use secondary, flag substitutions
Level 2: Most sources fail → Knowledge base only, flag historical
Level 3: Critical input missing → Proceed with available, flag DATA UNAVAILABLE
Level 4: All sources + KB fail → Emit DATA UNAVAILABLE, do not fabricate
```

### Degradation Banner

```markdown
---
[!] LIMITATION NOTICE
This output was generated with reduced data availability (Level N).
Cross-check with current data before acting. Substituted/missing sources
are flagged inline.
---
```

## Error Handling

### Error Types & Recovery

| Error Type | Detection | Recovery | Retry Limit |
|------------|-----------|----------|-------------|
| Source timeout | No response 30s | Retry alternate source | 3 |
| Invalid input | Schema mismatch | Ask user confirmation | 2 |
| Missing input | Field absent | Proceed with available + flag | N/A |
| Stale data | Timestamp old | Flag, request refresh | 1 |
| Knowledge miss | No matches | WebSearch gap-fill | 2 |

### Exit Conditions

- All gates pass → Deliver output
- Critical gate fails after retries → Flag limitation, deliver partial
- All sources fail + KB fail → Emit "DATA UNAVAILABLE", exit cleanly
- User input invalid → Ask for clarification, do not fabricate

## Configuration Management

### Configuration Hierarchy

1. **Base configuration:** `config/settings.yaml`
2. **Environment overrides:** `config/environments/{env}.yaml`
3. **Runtime overrides:** Environment variables (`MMC_*`)
4. **Feature flags:** `config/quality_gates.yaml`

### Environment Variables

```bash
MMC_ENVIRONMENT=production        # Environment selection
MMC_LOG_LEVEL=INFO                # Logging level
MMC_KNOWLEDGE_TIMEOUT=30          # Source timeout (seconds)
MMC_SEMANTIC_API_KEY=xxx         # API keys
```

## Dependencies

### Python Dependencies

```txt
requests>=2.31.0      # HTTP client for API calls
feedparser>=6.0.10    # RSS feed parsing
python-dateutil>=2.8.2 # Date parsing
pyyaml>=6.0           # YAML configuration
```

### System Dependencies

- Python 3.9+
- Internet connection for WebSearch/WebFetch
- File system access for Read/Write operations

## Validation

### Schema Validation

All inputs and outputs validate against JSON schemas defined in `assets/schemas/`:

```python
from jsonschema import validate, ValidationError

# Validate input
try:
    validate(instance=user_query, schema=input_schema)
except ValidationError as e:
    raise InputError(f"Invalid input: {e.message}")

# Validate output
try:
    validate(instance=report, schema=output_schema)
except ValidationError as e:
    raise OutputError(f"Invalid output: {e.message}")
```

### Contract Validation

Run `tools/validate_project.py` to verify 8-File Contract compliance:

```bash
python tools/validate_project.py
```

## Testing

### Test Scenarios

Located in `tests/test-scenarios.md`:
1. **Standard:** Full composition with all inputs
2. **Minimal-input:** Minimal user input, maximum inference
3. **Comparison:** Multiple therapeutic goals comparison
4. **Risk/conflict:** Contraindication scenarios
5. **Degraded-mode:** Level 2-3 degradation testing

### Running Tests

```bash
# Run all scenarios
python tools/run_test_scenarios.py

# Run specific scenario
python tools/run_test_scenarios.py --scenario minimal-input

# Run with verbose output
python tools/run_test_scenarios.py --verbose
```

## Knowledge Pipeline

### Crawl Schedule

```cron
# Weekly academic update (Mondays 8:00 AM)
0 8 * * 1 python tools/knowledge_updater.py >> logs/knowledge_update.log 2>&1

# Daily news update (Daily 7:00 AM)
0 7 * * * python tools/knowledge_updater.py --news-only >> logs/knowledge_news.log 2>&1
```

### Manual Execution

```bash
# Full crawl
python tools/knowledge_updater.py

# Preview without writing
python tools/knowledge_updater.py --dry-run

# News only
python tools/knowledge_updater.py --news-only

# Custom keywords
python tools/knowledge_updater.py --keywords "binaural beats" "music therapy"
```

## Integration Patterns

### Claude Code Integration

```markdown
# In project CLAUDE.md
When `/meditation-music-composition` is invoked:
1. Load this SKILL.md
2. Follow execution flow
3. Apply quality gates
4. Deliver validated output
```

### Programmatic Integration

```python
# Python API (for external tools)
from scripts.meditation_music_composition import compose

composition = compose(
    therapeutic_goal="anxiety_reduction",
    target_audience="clinical",
    delivery_format="headphones",
    duration_minutes=20
)
```

## Maintenance

### Update Procedures

1. **Weekly:** Review new knowledge entries in SECOND-KNOWLEDGE-BRAIN.md
2. **Monthly:** Update quality gate thresholds if needed
3. **Quarterly:** Review and update source configurations
4. **Annually:** Full skill audit and version update

### Versioning

Follow semantic versioning (MAJOR.MINOR.PATCH):
- MAJOR: Breaking changes to architecture or schemas
- MINOR: New features or sub-skills
- PATCH: Bug fixes, documentation updates

## Support & Issues

- **Documentation:** See `README.md` and `PROJECT-detail.md`
- **Issues:** Report via GitHub Issues
- **Discussions:** Use GitHub Discussions for questions
- **Standards:** Reference `D:\972026\SKILL-STANDARD.md`

## License

MIT License - See LICENSE file for details

## Credits

- **Domain:** Music Therapy & Applied Psychoacoustics
- **Evidence Sources:** Cochrane, AMTA, NIH NCCIH, peer-reviewed journals
- **Architecture:** Based on 972026 Skill Library standard
- **Version:** 1.1.0 (Production Ready)

---

**End of SKILL.md**
