# Brain-Wave Bands and Entrainment

## Overview

The human EEG spectrum is conventionally divided into five frequency bands, each associated with distinct states of consciousness and cognitive functions. Understanding these bands is essential for designing evidence-based meditation and therapeutic music compositions.

## Frequency Bands

| Band | Frequency Range | Associated State | Relevance to Meditation Music | Clinical Evidence |
|------|----------------|------------------|-------------------------------|------------------|
| **Delta** | 0.5-4 Hz | Deep dreamless sleep, healing, regeneration | Sleep-aid compositions, deep restoration, pain management | Strong evidence for sleep induction (Trahan 2018) |
| **Theta** | 4-8 Hz | Deep meditation, REM sleep, creativity,直觉 | Profound meditative states, shamanic/journey work, hypnosis | Moderate evidence for meditation enhancement |
| **Alpha** | 8-13 Hz | Relaxed wakefulness, light meditation, flow states | General relaxation, stress reduction, pre-sleep preparation | Strong evidence for anxiety reduction (Ko 2016) |
| **Beta** | 13-30 Hz | Active thinking, focus, alertness | (Caution: may increase arousal; use selectively) | Limited evidence for focus, may increase anxiety |
| **Gamma** | 30-100 Hz | Integration, insight, peak cognition, compassion | Advanced meditation (monk studies); not standard target | Emerging evidence in expert meditators |

## Band Selection Framework

### Therapeutic Goal → Band Mapping

| Therapeutic Goal | Primary Band | Secondary Band | Rationale |
|-----------------|--------------|----------------|-----------|
| **Sleep onset** | Delta (0.5-4 Hz) | Theta (4-8 Hz) | Slowest cortical oscillations match sleep transitions |
| **Deep meditation** | Theta (4-8 Hz) | Delta (0.5-4 Hz) | Theta predominates in meditative states |
| **Relaxation / stress reduction** | Alpha (8-13 Hz) | Theta (4-8 Hz) | Alpha correlates with calm, parasympathetic activation |
| **Focus / concentration** | Low Beta (13-20 Hz) | Alpha (8-13 Hz) | Use cautiously; may increase arousal |
| **Anxiety reduction** | Alpha (8-13 Hz) | Theta (4-8 Hz) | Alpha correlates with reduced STAI-S scores |
| **Pain management** | Theta (4-8 Hz) | Delta (0.5-4 Hz) | Theta associated with pain perception reduction |

### Band Selection Decision Tree

```
START
  |
  v
User specifies therapeutic goal?
  YES → Map to primary band (see table above)
  NO → Ask user to clarify goal
  |
  v
Check contraindications:
  - Epilepsy? → Avoid 15-25 Hz range
  - Tinnitus? → Prefer lower frequencies (<500 Hz carriers)
  - PTSD/psychiatric? → Avoid deep theta; clinical supervision
  |
  v
Select entrainment method based on delivery format:
  - Headphones → Binaural beats (most effective)
  - Speakers → Isochronic or monaural beats
  - Streaming → Isochronic tones (most robust)
  |
  v
Set carrier frequencies:
  - Binaural: 100-300 Hz carriers (avoid 2-5 kHz sensitivity peak)
  - Isochronic: Base tone 200-400 Hz
  - Formula: beat_freq = |carrier_left - carrier_right|
  |
  v
Calculate layer levels:
  - Entrainment layer 6-10 dB below musical layer
  - Subtle entrainment; music remains primary aesthetic
  |
  v
OUTPUT: Complete entrainment design specification
```

## Entrainment Methods

### Binaural Beats

**Principle:** Two slightly different tones presented separately to each ear create a perceived beat at the difference frequency.

**Formula:** `beat_frequency = |carrier_left - carrier_right|`

**Example:** 200 Hz left ear, 204 Hz right ear → 4 Hz theta beat

**Requirements:**
- Stereo headphones required (cannot work with mono/speaker playback)
- Carrier frequencies typically 100-300 Hz range
- Difference frequency = target entrainment frequency

**Evidence:**
- Garcia-Argibay et al. (2019): Binaural beats show moderate effect on anxiety and mood
- Most effective for theta/alpha ranges (4-13 Hz)
- Less effective for delta (requires very close frequencies)

**Contraindications:**
- Not suitable for speaker-based delivery
- May cause discomfort in individuals with hearing asymmetry
- Avoid 15-25 Hz range for photosensitive epilepsy

### Isochronic Tones

**Principle:** Regular pulses of a single tone at the target frequency.

**Formula:** `pulse_rate = target_frequency (Hz); duty_cycle = 50%`

**Example:** 200 Hz tone pulsed at 10 Hz → Alpha entrainment

**Requirements:**
- No headphones required (works with speakers)
- Base tone typically 200-400 Hz
- 50% duty cycle (equal on/off time)

**Evidence:**
- More perceptually salient than binaural beats
- Effective for all frequency ranges
- May cause listener fatigue at higher pulse rates

**Contraindications:**
- Can cause listener fatigue at high repetition rates
- May be too intrusive for some meditation practices

### Monaural Beats

**Principle:** Both tones mixed acoustically before reaching the ear.

**Formula:** `beat_frequency = |tone1 - tone2|` (mixed before playback)

**Example:** 200 Hz + 204 Hz mixed → 4 Hz beat

**Requirements:**
- No headphones required
- Similar to binaural but pre-mixed

**Evidence:**
- Less researched than binaural beats
- May be more effective than binaural for some frequencies

## Entrainment Parameters

### Layer Level and Mixing

| Parameter | Recommended Range | Rationale |
|-----------|------------------|-----------|
| **Entrainment layer level** | -6 to -10 dB relative to musical layer | Subtle entrainment; music remains primary aesthetic |
| **Musical layer level** | 0 dB (reference) | Primary aesthetic experience |
| **Dynamic range** | <12 dB total | Minimizes startle, maintains consistent loudness |
| **Carrier frequencies** | 100-300 Hz (binaural), 200-400 Hz (isochronic) | Avoid 2-5 kHz sensitivity peak |

### Duration and Timing

| Application | Duration | Frequency | Timing Considerations |
|-------------|----------|-----------|----------------------|
| **Sleep induction** | 20-45 minutes | Daily (bedtime) | Allow time for transition to deep sleep |
| **Meditation** | 15-30 minutes | 3-5x per week | Consistent schedule enhances entrainment |
| **Stress reduction** | 10-20 minutes | As needed | Can be used more frequently |
| **Focus** | 10-25 minutes | As needed | Avoid overuse; may cause fatigue |

## Safety and Contraindications

### Photosensitive Epilepsy

**Risk:** Binaural/isochronic stimulation near 15-25 Hz may trigger seizures.

**Screening:** Ask about epilepsy, seizures, or photosensitivity before use.

**Adjustments:**
- Avoid frequencies in 15-25 Hz range
- Use music-only compositions
- Provide clear warning labels

### Tinnitus

**Risk:** High-frequency sustained tones may exacerbate tinnitus.

**Screening:** Ask about tinnitus or hearing conditions.

**Adjustments:**
- Use lower carrier frequencies (<500 Hz)
- Avoid high-frequency content
- Provide volume control options

### Psychiatric Conditions

**Risk:** Deep theta/gamma entrainment may trigger dissociative episodes.

**Screening:** Ask about PTSD, psychosis, or dissociation history.

**Adjustments:**
- Recommend clinical supervision
- Use alpha frequencies (8-13 Hz) as safer alternative
- Monitor for adverse reactions

### Pregnancy

**Risk:** No known contraindications for standard relaxation music.

**Guidance:** Standard relaxation music is safe; avoid extreme volume.

## Evidence Summary

### Systematic Reviews

| Study | Population | Intervention | Effect Size | Quality |
|-------|------------|--------------|-------------|---------|
| Ko et al. 2016 (Cochrane) | Preoperative patients | Music for anxiety | SMD -0.68 (95% CI) | Tier 1 |
| Trahan et al. 2018 | Adults with insomnia | Music for sleep | SMD -0.63 | Tier 2 |
| Garcia-Argibay 2019 | Healthy adults | Binaural beats | Small-moderate | Tier 2 |

### Key Findings

1. **Alpha entrainment (8-13 Hz):** Strong evidence for anxiety reduction
2. **Theta entrainment (4-8 Hz):** Moderate evidence for meditation enhancement
3. **Delta entrainment (0.5-4 Hz):** Moderate evidence for sleep induction
4. **Binaural beats:** More effective than isochronic for theta/alpha ranges
5. **Individual differences:** Response varies widely; individual titration often needed

## References

- Garcia-Argibay, M., et al. (2019). "Auditory beat stimulation and its effects on cognition and mood." *PLoS ONE*, 14(7): e0215384.
- Ko, N. M., et al. (2016). "Music for preoperative anxiety." *Cochrane Database of Systematic Reviews*, CD008690.
- Trahan, E., et al. (2018). "Music as a sleep aid in humans." *Sleep Medicine*, 48: 81-89.
- Lu, Y., et al. (2020). "The effect of music on heart rate variability." *Frontiers in Neuroscience*, 14: 795.

## See Also

- `references/domain/psychoacoustics.md` - Auditory perception principles
- `references/frameworks/entrainment-selection.md` - Method decision framework
- `references/domain/contraindications.md` - Complete safety screening
