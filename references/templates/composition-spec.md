# Composition Specification Template

This template defines the standard structure for meditation music composition specifications. All composition specs should follow this format to ensure consistency and completeness.

## Template Structure

```markdown
# MEDITATION MUSIC COMPOSITION SPEC

**Analyst:** meditation-music-composition v{version}
**Date:** {YYYY-MM-DD}
**Language:** {English/Vietnamese}
**Object:** {object of composition}

---

## Therapeutic Goal

{Goal description} -> Target Band: {band} ({frequency range} Hz)

### Evidence Base
- {Cochrane review citation with effect size and CI}
- {AMTA guideline or professional reference}
- {Additional peer-reviewed reference if applicable}

---

## Entrainment Design

### Method Selection
**Method:** {binaural/isochronic/monaural/music_only}
**Rationale:** {Why this method for this goal/delivery format}

### Technical Parameters
**Carrier Frequencies:**
- Left: {X Hz}
- Right: {Y Hz} (for binaural)

**Beat/Difference Frequency:**
- Formula: `beat_freq = |carrier_left - carrier_right|` = {N Hz}
- Target Band: {band}
- Layer Level: {-N dB} relative to musical layer

**Delivery Requirements:**
- {headphones required/suggested/not required}
- {optimal listening environment}
- {session duration}

---

## Arrangement Parameters

### Musical Structure
| Parameter | Value | Rationale |
|-----------|-------|-----------|
| **Tempo** | {N} BPM | Approximates resting HR/conscious breathing |
| **Dynamic Range** | {<N dB} | Minimizes startle, maintains consistency |
| **Primary Timbres** | {instruments} | Sustained consonant spectra |
| **Harmonic Rhythm** | {N bars/chord} | Slow harmonic motion prevents engagement |
| **Tonality** | {key/mode} | Consonant, stable; avoids tension |
| **Form** | {structure} | Through-composed, no abrupt transitions |
| **Reverb** | {type, decay} | Large-room space enhancement |

### Layer Mix
1. **Entrainment Layer:** {-N dB} (primary therapeutic mechanism)
2. **Musical Layer:** {0 dB} (primary aesthetic)
3. **Ambient/Masking:** {-N dB} (optional pink noise, nature sounds)

---

## Solfeggio Layer (if applicable)

### Optional Cultural Layer
**Frequency:** {N Hz} - TRADITIONAL PRACTICE, LIMITED CLINICAL EVIDENCE (Tier 4)

**Traditional Claim:** {description of traditional claim}

**Evidence Status:**
- No peer-reviewed clinical evidence supports specific healing claims
- Historical connection to medieval Gregorian chant is uncertain
- Included as cultural/aesthetic layer per user request
- Evidence-based entrainment layer (above) is primary mechanism

**Note:** This frequency is included as a cultural/spiritual preference, not as an evidence-based clinical recommendation.

---

## Contraindications

### Safety Screen Results
**Screened Conditions:** {list of conditions screened}

**Adjustments Applied:**
- {Condition}: {adjustment made}
- {Condition}: {adjustment made}

**Safety Advisories:**
- {Warning if applicable}
- {Recommendation for clinical supervision if needed}

---

## Outcomes

### Measurable Outcomes
| Metric | Expected Direction | Measurement Method | Timeline |
|--------|-------------------|-------------------|----------|
| {metric} | {increase/decrease} | {method} | {pre/post/during} |
| {metric} | {increase/decrease} | {method} | {pre/post/during} |

### Expected Effect Sizes
- {Outcome}: {SMD or effect size with CI if known from literature}
- {Outcome}: {SMD or effect size with CI if known from literature}

---

## Scenarios

### Best-Case Scenario
**Condition:** Full evidence + all inputs available + no contraindications

**Composition:**
- Complete specification with all layers
- Full entrainment design with optimal parameters
- Comprehensive outcome measurement protocol
- No restrictions or modifications needed

**Probability:** {High/Moderate/Low}

### Base-Case Scenario
**Condition:** Standard inputs, minor evidence gaps

**Composition:**
- Specification with flagged assumptions
- Evidence-based entrainment with noted gaps
- Recommended testing to confirm outcomes
- Standard duration and parameters

**Probability:** {High/Moderate/Low}

### Worst-Case Scenario
**Condition:** Missing critical input or active contraindication

**Composition:**
- Reduced specification, safety-first approach
- Recommend clinical supervision
- Modified parameters for safety
- Clear limitations stated

**Probability:** {High/Moderate/Low}

---

## Quality Gate Checklist

**Universal Gates (U1-U6):**
- [x] U1: ≥3 sources cited, ≥1 academic/authoritative
- [x] U2: Disclosure/limitations before recommendation
- [x] U3: Evidence hierarchy stated per source (Tier 1-4)
- [x] U4: Language matches user preference
- [x] U5: Output uses declared template (all sections present)
- [x] U6: Every claim traceable to source or flagged

**Domain Gates (G1-G4):**
- [x] G1: Target brain-wave band & entrainment frequency stated with formula/method (Hz)
- [x] G2: Solfeggio frequencies flagged as traditional/low-evidence if used
- [x] G3: Music-therapy evidence (Cochrane/AMTA) cited for therapeutic goal
- [x] G4: Contraindications present before recommendation

**Degradation Level:** {0-4} ({Full data / Some failures / Most failures / Critical missing / All failures})

**Limitations:** {List of limitations if applicable}

---

## References

1. {Author et al. (Year). "Title." *Journal*, **Volume**(Issue), Pages. DOI/URL. (Tier N)}
2. {Author et al. (Year). "Title." *Journal*, **Volume**(Issue), Pages. DOI/URL. (Tier N)}
3. {Organization. (Year). *Title.* URL. (Tier N)}

---

**End of Composition Specification**
```

## Usage Guidelines

### When to Use This Template

Use this template for:
- Complete meditation music composition specifications
- Sound therapy intervention designs
- Therapeutic audio session plans
- Clinical music therapy protocols
- Research study intervention descriptions

### Customization Guidelines

**Required Fields:**
- All sections must be present
- All mandatory fields within sections must be completed
- Follow the template structure exactly

**Optional Fields:**
- Solfeggio layer (only if user-requested)
- Additional outcome metrics beyond the core set
- Extended scenario descriptions
- Custom references section

### Language Adaptations

For Vietnamese language output, translate section headers while maintaining structure:

```markdown
# THÔNG TIN KỸ THUẬT CỦA BÀI NHẠC THIỀN

## Mục tiêu trị liệu
{Goal description} → Dải tần số mục tiêu: {band} ({frequency range} Hz)

## Thiết kế điệu nhịp
{...}
```

## Validation Checklist

Before delivering a composition spec:

- [ ] All sections present
- [ ] Therapeutic goal clearly stated
- [ ] Target band and frequency range specified
- [ ] Entrainment formula provided
- [ ] Arrangement parameters within evidence-based ranges
- [ ] Solfeggio flagged Tier 4 if used
- [ ] Contraindications screened and stated
- [ ] Outcomes measurable with methods
- [ ] Three scenarios defined
- [ ] Quality gates checked
- [ ] References cited with tiers
- [ ] Degradation level stated

## Related Templates

- `references/templates/analysis-report.md` - Full analysis report template
- `references/templates/disclosure-notice.md` - Standard disclosure template
- `assets/templates/composition-report.md` - Final report output template
