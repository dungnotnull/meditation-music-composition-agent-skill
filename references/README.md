# References Directory

This directory contains domain knowledge, prompt templates, raw context guidelines, and reference documentation used for RAG (Retrieval-Augmented Generation) and agent grounding.

## Purpose

The `/references` directory stores authoritative domain knowledge, structured prompt templates, and context guidelines that the meditation-music-composition skill uses for:
- Domain-specific reasoning patterns
- Evidence hierarchy and citation standards
- Clinical decision frameworks
- Output template structures
- Quality gate definitions

## Directory Structure

```
references/
├── README.md                      # This file
├── domain/                        # Domain knowledge by topic
│   ├── brain-wave-bands.md        # EEG spectrum and entrainment principles
│   ├── solfeggio-frequencies.md   # Solfeggio evidence and traditional claims
│   ├── music-therapy-evidence.md # Cochrane reviews and AMTA guidelines
│   ├── psychoacoustics.md         # Auditory perception and masking principles
│   ├── outcome-measurement.md     # Metrics (HRV, cortisol, PSQI, etc.)
│   └── contraindications.md       # Safety screens and contraindications
├── templates/                     # Prompt and output templates
│   ├── analysis-prompt.md         # Main analysis prompt structure
│   ├── composition-spec.md        # Composition specification template
│   ├── quality-gates.md           # Quality gate definitions and checks
│   └── evidence-chain.md          # Evidence hierarchy and citation format
├── frameworks/                    # Clinical and analytical frameworks
│   ├── therapeutic-targeting.md   # Goal-to-band mapping framework
│   ├── entrainment-selection.md  # Entrainment method decision tree
│   ├── arrangement-parameters.md # Music arrangement parameter ranges
│   └── outcome-protocol.md        # Outcome measurement protocol design
└── standards/                     # Domain standards and guidelines
    ├── evidence-hierarchy.md      # Tier definitions and source classification
    ├── citation-format.md         # Citation and reference formatting
    ├── disclosure-requirements.md # Mandatory disclosure templates
    └── safety-protocols.md        # Clinical safety and contraindication screening
```

## Domain Knowledge Files

### brain-wave-bands.md

Comprehensive reference on EEG frequency bands, their associated states, and relevance to meditation music composition:
- Frequency ranges and characteristics
- Associated states of consciousness
- Entrainment effectiveness per band
- Safety considerations and contraindications

### solfeggio-frequencies.md

Critical analysis of Solfeggio frequencies:
- Historical origins and traditional claims
- Evidence status (Tier 4 - traditional practice)
- Popular frequencies and their purported effects
- When to flag as limited evidence
- Evidence-based alternatives

### music-therapy-evidence.md

Curated evidence base from authoritative sources:
- Cochrane systematic reviews with effect sizes
- AMTA clinical practice guidelines
- Key research papers with DOIs
- Evidence quality assessment framework

### psychoacoustics.md

Psychoacoustic principles relevant to composition:
- ISO 226 loudness contours
- Masking and frequency interactions
- Consonance/dissonance perception
- Spatial audio and reverb principles
- Hearing sensitivity ranges (2-5 kHz peak)

### outcome-measurement.md

Standardized outcome metrics:
- HRV (RMSSD) measurement protocols
- Cortisol assay procedures
- Questionnaire instruments (PSS-10, STAI-S, PSQI)
- EEG band power analysis
- Expected effect directions

### contraindications.md

Comprehensive safety screening:
- Photosensitive epilepsy considerations
- Tinnitus management strategies
- Psychiatric condition precautions
- Hearing impairment accommodations
- Pregnancy considerations

## Template Files

### analysis-prompt.md

Master prompt structure for the main analysis:
- Role definition and persona
- Step-by-step workflow instructions
- Tool usage guidelines
- Output format specification
- Quality gate checklist

### composition-spec.md

Standardized composition specification format:
- Therapeutic goal mapping
- Entrainment design specifications
- Arrangement parameter tables
- Solfeggio layer (with caveats)
- Contraindication screen
- Outcome measurement protocol
- Scenario definitions (best/base/worst)

### quality-gates.md

Complete quality gate reference:
- Universal gates (U1-U6) with check logic
- Domain gates (G1-G4) with enforcement
- Auto-fix procedures per gate
- Exit conditions and retry limits
- Degradation level protocols

### evidence-chain.md

Evidence hierarchy and citation standards:
- Tier definitions (1-4) with examples
- Source classification guidelines
- Citation formatting requirements
- Evidence quality assessment
- Traceability requirements

## Framework Files

### therapeutic-targeting.md

Decision framework for mapping therapeutic goals to brain-wave bands:
- Symptom/goal → band mapping table
- Band selection rationale
- Evidence support per goal
- Contraindication considerations

### entrainment-selection.md

Entrainment method selection framework:
- Binaural vs isochronic vs monaural decision tree
- Delivery format considerations
- Carrier frequency selection
- Layer level and mixing guidelines

### arrangement-parameters.md

Music arrangement parameter reference:
- Tempo ranges by therapeutic goal
- Dynamic range limitations
- Timbre selection guidelines
- Harmonic rhythm conventions
- Tonality and modal choices
- Form and structure principles

### outcome-protocol.md

Outcome measurement protocol design:
- Metric selection by therapeutic goal
- Pre/during/post measurement timing
- Instrument choice and administration
- Expected effect sizes and directions
- Data interpretation guidelines

## Standards Files

### evidence-hierarchy.md

Evidence tier definitions:
- Tier 1: Systematic reviews, meta-analyses, standards
- Tier 2: Peer-reviewed papers, RCTs
- Tier 3: Industry reports, professional guidelines
- Tier 4: News, blogs, traditional practice claims

### citation-format.md

Citation and reference formatting:
- DOI citation format
- Author-year style guidelines
- Tier labeling requirements
- Multiple source conventions
- Unsubstantiated claim flagging

### disclosure-requirements.md

Mandatory disclosure templates:
- Evidence coverage disclosure
- Degradation level notices
- Limitation statements
- Safety advisories
- Traditional practice caveats

### safety-protocols.md

Clinical safety and screening:
- Pre-composition safety screen
- Contraindication detection
- Warning and recommendation protocols
- When to require clinical supervision
- Emergency procedures

## Usage in Skills

Reference files are loaded dynamically by sub-skills as needed:

```markdown
## Tools
- Read (references/domain/brain-wave-bands.md)
- Read (references/templates/composition-spec.md)
```

Skills cite specific reference sections in their output:
- "Per references/domain/brain-wave-bands.md Section 1.1..."
- "Following templates/frameworks/therapeutic-targeting.md..."

## Maintenance

Reference files should be updated:
- When new systematic reviews are published (quarterly)
- When new contraindications are identified (immediately)
- When clinical guidelines change (within 30 days)
- Annual review of all reference content

## Contribution Guidelines

When adding new reference content:
1. Cite authoritative sources (Tier 1-2 preferred)
2. Include DOI or URL for verification
3. Date-stamp all entries
4. Apply appropriate tier labels
5. Cross-reference related sections
6. Update this README's directory structure

## Related Files

- `SECOND-KNOWLEDGE-BRAIN.md` - Living knowledge base
- `skills/sub-*.md` - Sub-skill implementations
- `tools/knowledge_updater.py` - Knowledge crawl pipeline
