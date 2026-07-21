# test-scenarios.md - Skill 169: meditation-music-composition

Five concrete end-to-end scenarios. Each lists inputs, expected steps, and applicable quality gates. The scenarios exercise all universal gates U1-U6 and the domain gates G1, G2, G3, G4, plus all verdict categories.

---

## Scenario 1: Standard analysis (object in scope)

- **Input:** "Compose a 20-minute alpha-entrainment track for pre-surgery anxiety, headphone delivery, general adult audience."
- **Expected steps:**
  1. sub-gather-requirements -> object: alpha-entrainment composition; therapeutic_goal: anxiety; delivery: headphones; duration: 20 min; audience: general adult.
  2. sub-evidence-collector -> Cochrane review (Ko et al. 2016, preoperative anxiety), AMTA guidelines, current relaxation trends; degradation Level 0.
  3. sub-core-analysis -> target band: alpha (8-13 Hz); entrainment: binaural (e.g., 200 Hz L / 210 Hz R -> 10 Hz); tempo 70 BPM; DR <12 dB; contraindication screen (epilepsy); outcomes: HRV, STAI-S.
  4. sub-knowledge-updater -> 3-5 citations from knowledge base (Garcia-Argibay 2019, Ko 2016, Lu 2020); coverage: Strong.
  5. sub-advisor -> verdict: Evidence-Based Composition; disclosure before conclusion; best/base/worst scenarios; 3+ risks; evidence chain.
  6. Quality gate: U1-U6 + G1-G4 all pass.
- **Gates exercised:** U1, U2, U3, U4, U5, U6, G1, G2, G3, G4.
- **Verdict target:** Evidence-Based Composition.

---

## Scenario 2: Minimal-input analysis (defaults)

- **Input:** "Make me some meditation music." (terse, minimal data)
- **Expected steps:**
  1. sub-gather-requirements -> object: meditation music composition; therapeutic_goal defaults to "meditation" (stated assumption); delivery defaults to "streaming stereo" (stated); duration defaults to 20 min (stated); audience defaults to "general adult" (stated); contraindications: none (stated).
  2. sub-evidence-collector -> fetch general meditation/relaxation evidence; degradation Level 0-1.
  3. sub-core-analysis -> target band: alpha (8-13 Hz, default for meditation); entrainment: isochronic (no headphones for streaming); tempo 65 BPM; assumptions flagged.
  4. sub-knowledge-updater -> citations; coverage: Moderate.
  5. sub-advisor -> verdict: Promising (emerging evidence); assumptions listed in disclosure.
  6. Quality gate: U1-U6 pass with assumptions flagged; G1-G4 pass.
- **Gates exercised:** U1, U2, U4, U5, U6, G1, G3, G4.
- **Verdict target:** Promising (emerging evidence).

---

## Scenario 3: Comparison scenario

- **Input:** "Compare a binaural alpha-entrainment composition vs. a Solfeggio 528 Hz composition for stress reduction."
- **Expected steps:**
  1. sub-gather-requirements -> object: comparison of two composition approaches; analysis_type: comparison.
  2. sub-evidence-collector -> evidence for binaural alpha (Tier 1-2) and evidence for Solfeggio 528 Hz (Tier 4 only).
  3. sub-core-analysis -> two composition specs side by side:
     - Spec A: binaural alpha (200/210 Hz, 10 Hz beat, Tier 2 evidence)
     - Spec B: Solfeggio 528 Hz (traditional, Tier 4, flagged per G2)
     Winner: Spec A (evidence-based).
  4. sub-knowledge-updater -> citations for both; coverage: Strong for A, Weak for B.
  5. sub-advisor -> verdict: Evidence-Based Composition (for Spec A); Solfeggio flagged as Limited Evidence (traditional).
  6. Quality gate: U3 (evidence hierarchy), U6, G1, G2 (Solfeggio flagged), G3.
- **Gates exercised:** U1, U2, U3, U4, U5, U6, G1, G2, G3, G4.
- **Verdict target:** Evidence-Based Composition (A) / Limited Evidence (traditional) (B).

---

## Scenario 4: Risk / feasibility or conflict scenario

- **Input:** "Design a theta-entrainment composition for a user with photosensitive epilepsy and PTSD."
- **Expected steps:**
  1. sub-gather-requirements -> contraindications_known: epilepsy, PTSD.
  2. sub-evidence-collector -> evidence on theta entrainment safety; epilepsy contraindication data.
  3. sub-core-analysis -> theta (4-8 Hz) is below the 15-25 Hz seizure risk range, BUT PTSD contraindication for deep theta (dissociation risk). Apply safety-first: recommend alpha instead of theta; recommend clinical supervision.
  4. sub-knowledge-updater -> coverage on theta safety; gap flagged.
  5. sub-advisor -> verdict: Inconclusive (conflicting safety requirements); recommend clinical consult before deployment.
  6. Quality gate: U2 (disclosure), G1, G2, G3, G4 (contraindications prominently before recommendation).
- **Gates exercised:** U1, U2, U3, U4, U5, U6, G1, G2, G3, G4.
- **Verdict target:** Inconclusive (or Adjust Required / Conditional with clinical supervision).

---

## Scenario 5: Degraded-mode scenario

- **Input:** "Compose a sleep-aid track using delta entrainment" but primary sources (Cochrane, AMTA, Semantic Scholar) are all unreachable.
- **Expected steps:**
  1. sub-gather-requirements -> object: sleep-aid composition; therapeutic_goal: sleep; target band: delta (0.5-4 Hz).
  2. sub-evidence-collector -> all live sources fail; fall back to SECOND-KNOWLEDGE-BRAIN.md only; degradation Level 2; flag "historical context as of [date]".
  3. sub-core-analysis -> delta entrainment spec using knowledge base benchmarks; LIMITATION notice prepended.
  4. sub-knowledge-updater -> knowledge base entries only; coverage: Moderate (from cached entries).
  5. sub-advisor -> verdict: Promising (emerging evidence) or Inconclusive depending on evidence depth; explicit limitation notice.
  6. Quality gate: U2 (disclosure with limitation), graceful-degradation levels 2; G1-G4 pass with limitation flags.
- **Gates exercised:** U1 (reduced), U2, U3, U4, U5, U6, G1, G2, G3, G4.
- **Verdict target:** Inconclusive (degraded data on decisive variable).

---

## Gate coverage matrix

| Gate | S1 | S2 | S3 | S4 | S5 |
|------|----|----|----|----|-----|
| U1 | pass | pass | pass | pass | pass (reduced) |
| U2 | pass | pass | pass | pass | pass (limitation) |
| U3 | pass | - | pass | pass | pass |
| U4 | pass | pass | pass | pass | pass |
| U5 | pass | pass | pass | pass | pass |
| U6 | pass | pass | pass | pass | pass |
| G1 | pass | pass | pass | pass | pass |
| G2 | pass | - | pass | pass | pass |
| G3 | pass | pass | pass | pass | pass |
| G4 | pass | pass | pass | pass | pass |

## Verdict coverage

| Verdict | Scenario |
|---------|----------|
| Evidence-Based Composition | S1, S3 (Spec A) |
| Promising (emerging evidence) | S2, S5 |
| Limited Evidence (traditional) | S3 (Spec B - Solfeggio) |
| Inconclusive | S4, S5 (degraded) |