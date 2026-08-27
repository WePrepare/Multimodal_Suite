# M12 — Multimodal Analysis Suite

> **Master plan reference:** §38 · **Phase:** 3 · **Owner:** E1 (validity, fusion) + E3 (extractors) · **Depends on:** M11 · **Feeds:** M13, M17, M19 · **Research:** Paper 4
> *"Audio, video, speaking style, fillers, actual content — all matter."* This is that module.

---

## 1. In one paragraph

Four channels of measurement over every answer: **what they said** (content — M13's job), **how they worded it** (language and structure), **how they said it** (voice, pace, pauses, fillers), and **how they showed up** (gaze, head, posture, expressivity). Each channel produces a feature vector with a quality score; each feature has an operational definition and a documented validity record; and nothing reaches a score until it has passed reliability, incremental-validity, and fairness gates. We do not infer emotions, personality, honesty, or hireability from a face — we measure observable behaviours and say exactly what we measured. That discipline is the difference between a contribution and a liability.

---

## 2. Reverse-thinking: the user

### 2.1 What students actually want to know

Ranked by how often they ask:

1. *"Do I say 'um' too much?"* — the universal anxiety
2. *"Do I talk too fast?"*
3. *"Was my answer too long?"*
4. *"Do I look nervous?"* ← **the question we must answer carefully**
5. *"Is my English good enough?"* ← the tier-2/3 anxiety, rarely said out loud

Question 4 is where every "emotion AI" product goes wrong. The honest, useful answer is not *"you looked nervous (73%)"*. It is:

> *"You looked away from the camera during 40% of your answers, mostly when the question got harder. Panels read sustained eye contact as confidence — it's worth practising."*

That is: an observable behaviour, when it happened, why it might matter, and what to do. No mind-reading, and considerably more useful.

### 2.2 The feedback screen

```
┌───────────────────────────────────────────────────────────────────┐
│  How you came across                                              │
│                                                                   │
│  PACE            142 words/min          ▓▓▓▓▓▓▓░░░  a bit fast    │
│                  Comfortable range is 120–150. You hit 180 during │
│                  the DP question — that's usually nerves.         │
│                                                                   │
│  FILLERS         8.2 per 100 words      ▓▓▓▓░░░░░░  worth working │
│                  "basically" ×11, "um" ×9, "like" ×7              │
│                  ▶ hear your top 3 moments                        │
│                                                                   │
│  PAUSES          Good                   ▓▓▓▓▓▓▓▓░░               │
│                  You paused before answering rather than filling  │
│                  the silence. That reads as thoughtful.           │
│                                                                   │
│  STRUCTURE       2 of 4 answers had a clear structure             │
│                  ▶ see your rambliest answer, restructured        │
│                                                                   │
│  ── Presence (camera) ──────────────── not scored, for practice ──│
│  Eye contact     58% of speaking time                             │
│                  You looked away most during the hardest question.│
│  Stillness       Steady                                           │
│                                                                   │
│  ⓘ Presence signals are shown as observations, not scores. They   │
│    tell you how you appeared, not how you felt or how good you    │
│    are. [ Why we do it this way ]                                 │
└───────────────────────────────────────────────────────────────────┘
```

**Every element of that disclaimer is load-bearing.** The "why we do it this way" link goes to a plain-language page about affect inference and its limits — which is both honest and, in front of faculty, a differentiator.

### 2.3 The "hear your top 3 moments" feature

Clicking a filler stat plays three 6-second audio clips of the student's own worst moments, with the filler highlighted in the caption. **Nothing changes behaviour like hearing yourself say "basically" three times in one sentence.** It costs almost nothing (we already have aligned audio) and it is the highest-impact feature in the entire coaching surface.

### 2.4 The consent moment (get this right)

```
┌──────────────────────────────────────────────────────────────┐
│  Camera — optional                                           │
│                                                              │
│  If you turn it on, I'll give you feedback on how you came   │
│  across: eye contact, stillness, how animated you were.      │
│                                                              │
│  What I do:      measure specific, visible behaviours        │
│  What I don't:   guess your emotions, personality, or        │
│                  how good a candidate you are                │
│                                                              │
│  Video is processed on your device. Nothing is uploaded      │
│  unless you separately choose to record the session.         │
│                                                              │
│  This never affects your score.                              │
│                                                              │
│  [ Turn on camera ]        [ Continue without ]              │
└──────────────────────────────────────────────────────────────┘
```

Both buttons are equally weighted. "Continue without" is not a grey link.

---

## 3. Reverse-thinking: the developer

### 3.1 The seven traps

**Trap 1 — Counting fillers by string matching the transcript.** ASR systems *delete* fillers by default — Whisper especially. Naive counting reports 0.8 fillers per 100 words when the truth is 9. Your headline feature is silently broken. *Counter: acoustic filled-pause detection in parallel with lexical matching (§6.2). This is the single most important technical detail in this module.*

**Trap 2 — Treating all disfluency as bad.** Self-repairs ("we used Java — sorry, Python") correlate with careful thinking. Lumping them with filled pauses into one "disfluency score" produces advice that makes people worse. *Counter: three separate measures with separate coaching (§6.2).*

**Trap 3 — Population norms instead of personal baselines.** "You use 40% more fillers than average" is unfair across L1 groups and unhelpful. *Counter: compare to the student's own baseline once ≥3 sessions exist; before that, use a wide "typical range" band, never a percentile.*

**Trap 4 — Gaze without calibration.** Raw gaze vectors depend on camera position, screen size, and where the window is. A student with an external monitor "never looks at the camera" as an artefact. *Counter: 5-point calibration at session start; without it, gaze is not reported (§6.5).*

**Trap 5 — Scoring visual signals before validating them.** This is the trap that ends products. *Counter: the §6.8 validity protocol is a hard gate; unvalidated signals are coaching-only, and the code enforces it via a `disposition` field on every signal.*

**Trap 6 — Uploading video.** Bandwidth, privacy, storage, and consent complexity all explode. *Counter: extract features in the browser (MediaPipe runs at 30 fps on a mid laptop via WASM/WebGL); upload only the feature vector — a few KB per turn instead of megabytes.*

**Trap 7 — Imputing missing modalities as zero.** No camera must not mean "presence: 0". *Counter: per-configuration fusion models and an explicit `not_measured` state everywhere (§6.7).*

### 3.2 The non-obvious hard parts

1. **Clock alignment across four sources.** ASR words, audio frames, video frames, and UI events must share one timeline, or every cross-modal feature is garbage. Establish a single `session_t0` and stamp everything against it.
2. **openSMILE and Praat are slow-ish.** eGeMAPS over a 60-second utterance takes ~300 ms. Fine off the hot path, not fine inline. All of M12 runs async.
3. **Lighting kills vision features silently.** A backlit student produces plausible-looking but meaningless landmarks. Quality gating is mandatory, and quality failure must *suppress* the signal, never lower it.
4. **Personal baselines need a cold-start story.** With one session you have no baseline. Use a wide typical-range band and say "we'll get more precise as you do more sessions".
5. **Fusion needs labels.** You cannot train a fusion model without human ratings of the same constructs. Budget the annotation (M13's calibration study collects delivery ratings at the same time — do them together).

---

## 4. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-12.1 | Extract prosodic features per turn and per 3 s window | P0 |
| FR-12.2 | Detect filled pauses acoustically **and** lexically | P0 |
| FR-12.3 | Classify disfluency structure (repetition / revision / false start / filled pause) | P1 |
| FR-12.4 | Report filler density, repetition rate, and self-correction rate separately | P0 |
| FR-12.5 | Extract linguistic features: STAR structure, coherence, ownership, hedging, density | P0 |
| FR-12.6 | Extract visual features in-browser; upload vectors only | P0 |
| FR-12.7 | Per-user gaze calibration; no calibration → no gaze reporting | P0 |
| FR-12.8 | Quality gating: poor lighting/framing suppresses visual signals | P0 |
| FR-12.9 | Every signal carries a `disposition` (scored / coaching / diagnostic) | P0 |
| FR-12.10 | No signal reaches `scored` without a completed validity record | P0 |
| FR-12.11 | Late-fusion model with per-configuration variants for missing modalities | P0 |
| FR-12.12 | SHAP per-channel contribution for each session | P1 |
| FR-12.13 | Personal baselines after ≥3 sessions; typical-range bands before | P0 |
| FR-12.14 | Accent-fairness: no feature correlating with L1 may be scored | P0 |
| FR-12.15 | Never infer emotion, personality, honesty, or hireability | P0 |
| FR-12.16 | "Hear your moments" clip generation | P1 |
| FR-12.17 | Signal cards documenting every feature | P0 |
| FR-12.18 | All extraction async; never on the conversational hot path | P0 |

---

## 5. Data contracts

```python
Disposition = Literal["scored","coaching","diagnostic","suppressed"]

class SignalCard(BaseModel):
    """One per feature. Lives in docs/signals/. THE artifact that makes this defensible."""
    signal_id: str
    name: str
    operational_definition: str        # exact, measurable, no interpretation
    extraction_method: str
    unit: str
    reliability_testretest: float | None
    convergent_validity_r: float | None    # vs human rating of the same construct
    incremental_validity_dr2: float | None # ΔR² over content alone
    fairness_report: FairnessReport | None
    disposition: Disposition
    version: str
    reviewed_by: str
    reviewed_at: datetime

class ProsodyFeatures(BaseModel):
    speaking_rate_wpm: float
    articulation_rate_wpm: float          # excluding pauses
    pause_count: int
    pause_mean_ms: float
    pause_max_ms: float
    pause_to_speech_ratio: float
    within_clause_pause_ratio: float      # the struggle signal
    time_to_first_content_word_ms: int
    f0_mean_hz: float; f0_cv: float       # coefficient of variation
    energy_rms: float; energy_range_db: float
    trailing_energy_decay: float
    jitter: float; shimmer: float; hnr_db: float
    egemaps: list[float]                  # 88-dim, for the fusion model
    quality: float

class DisfluencyFeatures(BaseModel):
    filled_pause_count: int
    filled_pauses: list[FillerInstance]    # word, t_ms, detection_source
    filler_density_per_100w: float
    repetition_count: int
    revision_count: int                    # self-corrections — often POSITIVE
    false_start_count: int
    prolongation_count: int
    top_fillers: list[tuple[str,int]]
    detection_method_mix: dict[str,int]    # {"lexical": 12, "acoustic_only": 7}

class LanguageFeatures(BaseModel):
    star_components: dict[str, list[SourceSpan]]   # S/T/A/R -> spans
    star_completeness: float
    signposting_count: int
    coherence_entity_grid: float
    new_concept_rate_per_10s: float        # the ramble detector
    self_similarity: float
    tokens_per_keypoint: float             # concision
    pronoun_i_ratio: float; pronoun_we_ratio: float; passive_ratio: float
    hedge_rate: float; booster_rate: float
    mtld: float                            # lexical diversity
    technical_term_density: float
    jargon_without_substance_count: int
    detected_languages: list[str]

class VisualFeatures(BaseModel):
    face_present_ratio: float
    face_count_max: int
    gaze_to_camera_ratio: float | None     # None if uncalibrated
    gaze_aversion_events: list[GazeEvent]  # classified thinking_away vs reading_away
    head_yaw_var: float; head_pitch_var: float; head_roll_var: float
    nod_count: int; shake_count: int
    au_intensities_mean: dict[str,float]   # AU1,2,4,6,12,25
    expressivity_variance: float
    smile_events: int                      # AU6+AU12 co-activation
    blink_rate_per_min: float
    posture_openness: float
    torso_lean_deg: float
    fidget_index: float
    gesture_rate_per_min: float
    engagement_continuity: float
    quality: VisualQuality                 # lighting, framing, resolution, fps

class DeliveryFeatureVector(BaseModel):
    turn_id: UUID
    prosody: ProsodyFeatures | None
    disfluency: DisfluencyFeatures | None
    language: LanguageFeatures | None
    visual: VisualFeatures | None
    modality_config: Literal["content_only","content_voice","content_voice_visual"]
    extractor_versions: dict[str,str]

class FusedAssessment(BaseModel):
    delivery_subscores: dict[str, float]   # fluency, clarity, structure, presence
    channel_contributions: dict[str, float]  # SHAP
    confidence: float
    suppressed_channels: list[str]
    suppression_reasons: dict[str,str]
```

---

## 6. The pipeline in minute detail

### 6.1 Channel A — Prosody
Input: per-turn audio (16 kHz) + WhisperX word alignment.
```
openSMILE eGeMAPSv02              → 88-dim standard acoustic vector
parselmouth (Praat)               → F0 contour, jitter, shimmer, HNR
word timings                      → rate, articulation rate, pause statistics
pause classification              → within-clause vs between-clause via POS of
                                    surrounding tokens (within-clause = struggle)
```
Quality gate: SNR < 10 dB or duration < 3 s → `quality < 0.5` → prosody suppressed for that turn.

### 6.2 Channel B — Disfluency (the one that must be right)

**Dual detection, because ASR deletes fillers:**
```
LEXICAL:   match against a filler lexicon over the ASR output
           en: um, uh, er, hmm, ah, like, basically, actually, you know,
               I mean, so yeah, right
           indian-en: haan, matlab, na, arre, yaar (in code-switched speech)
ACOUSTIC:  a small classifier over 400 ms windows in inter-word gaps
           features: F0 flatness, low energy variance, vowel-like spectrum,
                     duration 150–800 ms
           trained on ~4 hours of hand-labelled Indian-English speech
MERGE:     union, deduped by time overlap; record detection_source per instance
```
**Expected outcome:** acoustic-only detections will be 30–50% of the total. That number is itself worth reporting in the paper, because it shows why naive filler counting is wrong.

**Disfluency structure** — a BERT-based tagger trained on the Switchboard disfluency scheme, labelling each token `reparandum / interregnum / repair / fluent`, then:
```
repetition   : reparandum ≈ repair (string similar)
revision     : reparandum ≠ repair (content changed)   → often POSITIVE
false start  : reparandum with no repair (abandoned)
```
**Reported separately with different coaching**, per FR-12.4. Revisions get: *"You corrected yourself twice — that's a good instinct, panels read it as precision."*

**Multi-word fillers** (`you know`, `I mean`, `sort of`) need phrase matching, and `like` needs disambiguation (comparative "like a hash map" vs filler "it's like, O of n") — handled by a POS + dependency check, accepting some error and documenting it in the signal card.

### 6.3 Channel C — Language
```
STAR labelling      : sentence-level sequence classifier (fine-tuned, ~200 labelled answers)
coherence           : entity-grid transition probabilities + adjacent-sentence
                      embedding cohesion
new-concept rate    : per 10 s window, count concepts not previously mentioned
                      (concept extraction via M4 ontology matching)
self-similarity     : mean pairwise cosine of sentence embeddings within an answer
                      (high + low new-concept rate = "talked in circles")
ownership           : dependency parse → subject of ACTION verbs → I / we / passive
hedging & boosting  : open lexicon (published with the paper), rate per 100 words
MTLD                : standard lexical diversity measure, robust to length
jargon-w/o-substance: technical term mentioned AND no correct relation/definition
                      in the surrounding window (NLI against a concept definition)
```

**Accent fairness [GATE].** The rule: we score **intelligibility and structure**, never native-likeness.
- Pronunciation contributes only via utterance-level ASR confidence, and only as an intelligibility proxy.
- Indian English forms are in the accepted-form list: *do the needful, prepone, revert back, out of station, passed out (graduated), doubt (question)*. A grammar checker trained on US English will flag all of these; ours must not.
- Code-switched segments are excluded from lexical-diversity and hedging measures (different language, different distribution) and never penalised.
- Every language feature goes through the §6.8 fairness gate with L1 group as the subgroup variable.

### 6.4 Channel D — Content
M13's job. Listed here only to keep the four-channel model explicit in code: `DeliveryFeatureVector` deliberately excludes content so the two can be ablated independently.

### 6.5 Channel E — Visual (in-browser)

**Runtime:** MediaPipe Tasks (Face Landmarker with blendshapes, Pose Landmarker) via WASM+WebGL in a Web Worker at 15 fps (not 30 — 15 is sufficient for all our features and halves CPU). OpenFace 2.0 is used **offline** on consented recordings for AU-intensity ground truth and validation, not at runtime.

**Calibration (mandatory for gaze):**
```
5 targets: centre-camera, top-left, top-right, bottom-left, bottom-right
2 seconds each, at session start, framed as "help me see where you're looking"
→ fits a per-user mapping from iris/head-pose vector to screen-space
→ gaze_to_camera_cone = calibrated centre ± 12° 
No calibration (skipped or failed) → gaze_to_camera_ratio = None, not 0
```

**Feature extraction per 15 fps frame → aggregated per turn:**
```
face_present        : Face Landmarker detection confidence > 0.6
face_count          : >1 → integrity signal (M18), visual features suppressed
gaze_to_camera      : fraction of SPEAKING frames within the calibrated cone
gaze_aversion       : contiguous runs outside the cone; classified:
                        thinking_away : < 2.5 s, direction varies, during a pause
                        reading_away  : > 2.5 s, direction stable, DURING speech
                                        → M18 signal
head_pose           : PnP solve → yaw/pitch/roll; variance and drift
nod/shake           : band-pass 0.5–3 Hz on pitch/yaw, peak counting
AUs                 : blendshape → AU mapping (AU1,2,4,6,12,25); intensities
expressivity        : variance of the AU vector over the turn
smile_events        : AU6 & AU12 both above threshold, ≥ 0.5 s
blink_rate          : EAR < 0.21 for 2–5 frames, per minute
posture             : shoulder width / baseline, torso lean from vertical
fidget_index        : high-frequency energy of hand+head landmark velocity,
                      normalised to the student's own first-minute baseline
gesture_rate        : discrete hand-movement events / min
engagement_continuity: fraction of speaking time with face_present AND
                       gaze_in_cone AND head_pose_stable
```

**Quality gating [GATE]:**
```
face_bbox_area < 4% of frame       → framing_poor
mean_luminance < 40 or > 215       → lighting_poor
backlight (bg_lum - face_lum > 60) → lighting_poor
fps < 8                            → performance_poor
any of the above → visual features SUPPRESSED for that turn, reason recorded,
                   report says "couldn't measure — your camera was backlit"
```
Suppression is never a low score. The report tells them how to fix the setup, which is genuinely helpful.

**Hard rules, enforced in code:**
1. Camera opt-in per session, persistent indicator, one-click off with no penalty.
2. Visual features contribute **only** to the Presence dimension, which is reported separately and excluded from the technical composite. Tenant-level disable available.
3. Any signal failing §6.8 gates → `disposition="coaching"`, rendered as an observation, never as points.
4. **No emotion, personality, honesty, hireability, or intelligence inference.** Enforced by: no such fields in any model, a CI grep for forbidden terms (`emotion`, `nervous`, `confident_score`, `stress_level`, `personality`, `hireab`), and code review.
5. Frames processed client-side; only vectors uploaded unless the student separately consents to recording.

### 6.6 Clock alignment
One `session_t0` (server-issued). Audio frames, ASR words, video frames, and UI events all stamped as `ms since t0`. Video frames carry a `performance.now()`-derived offset reconciled against the WebRTC clock at session start. **Any cross-modal feature computed on misaligned clocks is meaningless**, so there's an alignment assertion test in CI.

### 6.7 Fusion

**Late fusion (default):**
```
per-channel calibrated sub-scores → gradient-boosted trees (LightGBM)
                                  → delivery sub-scores (fluency, clarity,
                                    structure, presence)
trained on human delivery ratings from the M13 calibration study
```
Chosen over early fusion because it degrades gracefully, is interpretable per channel, and ablates cleanly.

**Per-configuration models** — three separately trained variants:
```
content_only          (no mic: text mode)
content_voice         (no camera)
content_voice_visual  (full)
```
Never impute a missing modality. A student with no camera is scored by the `content_voice` model and told which model was used.

**Comparison model (Paper 4):** a cross-modal attention transformer (MulT-style) over aligned sequences. Expectation at our data scale: late fusion wins. **We report both regardless** — that's the honest contribution.

**Explanation:** SHAP over the fusion model → per-channel contribution per session → the chart in the report.

### 6.8 The validity protocol [the gate that makes this defensible]

Before any signal may have `disposition="scored"`:

| Step | Test | Threshold |
|---|---|---|
| 1. Reliability | Test-retest across two sessions ≤ 7 days apart, same student | r ≥ 0.6 |
| 2. Convergent validity | vs human rating of **the same construct** (raters rate "pace", "clarity", "engagement" explicitly — not "how good were they") | r ≥ 0.4 |
| 3. Incremental validity | ΔR² over content-only in predicting human overall rating | ΔR² ≥ 0.02 |
| 4. Fairness | Subgroup analysis: gender, L1/accent group, device/camera quality, lighting | no significant gap after correction |
| 5. Documentation | Signal card completed and reviewed by E1 | — |

Fail any step → `disposition="coaching"` (shown as an observation) or `"diagnostic"` (internal only). **The expected outcome for most visual signals in Year 1 is coaching-only, and that is a fine and honest outcome to publish.**

---

## 7. API surface

```
POST /v1/multimodal/{turn_id}/audio       → prosody + disfluency (async job)
POST /v1/multimodal/{turn_id}/visual      client-extracted vectors (batched per turn)
POST /v1/multimodal/calibrate             5-point gaze calibration
GET  /v1/multimodal/{turn_id}/features    DeliveryFeatureVector
GET  /v1/multimodal/{session_id}/fused    FusedAssessment
GET  /v1/multimodal/{session_id}/clips    "hear your moments" clip URIs
GET  /v1/signals                          signal cards + dispositions (public)
GET  /v1/candidates/{id}/baselines        personal baselines (after 3 sessions)
```

---

## 8. UI specification

**Components:** `CameraConsentCard` · `GazeCalibration` · `CameraQualityBanner` (live: "you're backlit") · `DeliveryReport` · `FillerBreakdown` (with clip player) · `PaceTimeline` · `STARBreakdown` · `PresenceSection` (visually separated, labelled) · `ChannelContributionChart` · `SignalExplainer`

**Critical presentation rules:**
1. **Presence is a visually separate section** with its own header and a persistent "not scored" label. It must be impossible to confuse with the technical score.
2. **Suppressed channels say why**: *"Couldn't measure eye contact — your camera was backlit. Here's how to fix it."*
3. **No emotion words anywhere.** A CI check greps the frontend bundle for the forbidden list.
4. **Personal baseline framing**: *"You're at 8 fillers/100 words. Your average is 6, so this session was higher than usual — probably the DP question."* Before 3 sessions: *"Typical range is 3–8. You're at 8."*
5. Every stat is tappable → definition + how it was measured + its disposition.

**Live camera quality banner** (during the session, subtle): if quality gating fails for > 20 s, a small unobtrusive note — *"I can't see you clearly — try facing a window"* — because fixing it mid-session is better than reporting a suppression afterwards.

**Accessibility:** the delivery report is fully usable without audio (transcripts for all clips) and without vision (all charts have data tables); no information conveyed by colour alone.

---

## 9. Edge cases

| ID | Case | Behaviour |
|---|---|---|
| EC-12.1 | No camera | `content_voice` fusion model; presence section absent with an explanation |
| EC-12.2 | No mic (text mode) | `content_only` model; delivery section absent |
| EC-12.3 | Backlit / dark room | Visual suppressed, live banner, report explains the fix |
| EC-12.4 | Calibration skipped | Gaze = `None`; other visual features still computed |
| EC-12.5 | Two faces | Visual suppressed + M18 signal |
| EC-12.6 | Student wears glasses with glare | Blink/EAR unreliable → blink suppressed, others retained |
| EC-12.7 | Student wears a mask / face partially covered | AUs suppressed; gaze and head pose retained |
| EC-12.8 | Low-end device, fps < 8 | Visual suppressed with a device note |
| EC-12.9 | Answer < 3 s | Prosody unreliable → suppressed for that turn |
| EC-12.10 | Entirely code-switched answer | Lexical features excluded, prosody retained, **no penalty**, noted |
| EC-12.11 | Student stutters (speech disability) | **Disfluency measures suppressed on self-declaration**; a settings toggle exists and is respected everywhere. Coaching never targets it |
| EC-12.12 | First session (no baseline) | Typical-range bands, explicitly labelled as such |
| EC-12.13 | Extractor version changes | Historical vectors keep their version; comparisons only within a version window |
| EC-12.14 | Very quiet speaker | Gain normalisation; if SNR too low, suppress and suggest mic position |
| EC-12.15 | Student asks to delete their video features | Deleted; report regenerated without the presence section |

**EC-12.11 is non-negotiable.** Coaching a student on their stutter would be harmful. The self-declaration toggle must exist from day one, be easy to find, and suppress the entire disfluency channel from scoring *and* from coaching.

---

## 10. Failure modes & fallbacks

| Failure | Fallback | User sees |
|---|---|---|
| MediaPipe fails to load | Visual channel absent | "Camera feedback unavailable on this device" |
| openSMILE crashes on a file | Praat-only prosody subset | Fewer prosody stats |
| Disfluency model unavailable | Lexical-only detection, flagged as an undercount | Report notes "filler count may be low" |
| STAR classifier fails | Rule-based fallback (temporal-marker heuristics) | Coarser structure feedback |
| Fusion model unavailable | Per-channel sub-scores shown without a fused summary | Slightly less coherent report |
| Clock misalignment detected | Cross-modal features suppressed, single-channel retained | Alignment-dependent stats absent |

---

## 11. Performance & cost budget

| Operation | Time | Where |
|---|---|---|
| Visual extraction | real-time at 15 fps | client (Web Worker) |
| Feature vector upload | ~4 KB/turn | — |
| Prosody (openSMILE + Praat) per turn | 400 ms | worker, async |
| Disfluency (acoustic + tagger) | 600 ms | worker, async |
| Language features | 900 ms | worker, async |
| Fusion inference | 15 ms | — |
| Clip generation (3 clips) | 800 ms | worker |
| **Per-session marginal cost** | compute only | **≈ ₹0** |

All self-hosted. The only cost is worker CPU, which is why this module is affordable at all — an LLM-based approach to any of this would be 20× the price and less valid.

---

## 12. Test plan

**Unit** — filler detection F1 against 2 hours of hand-labelled audio (**target ≥ 0.85**, and measure lexical-only separately to demonstrate the gap) · STAR labelling F1 · EAR blink detection against manual counts · gaze cone accuracy post-calibration · pause classification.

**Validity studies [these ARE the acceptance criteria]** — run the §6.8 protocol for all 24 signals. Output: 24 signal cards. This is a research task, not an engineering task, and it needs annotated data — schedule it with M13's calibration study.

**Fairness [GATE]** — subgroup analysis by gender, L1 group, device tier, and lighting condition for every candidate-scored signal. Pre-registered analysis plan (Paper 3).

**Robustness** — feature stability across: 3 lighting conditions × 3 devices × 2 distances, same student, same script. High variance across conditions = the signal isn't measuring the person.

**Safety [GATE]** — CI grep of the entire codebase and frontend bundle for: `emotion`, `nervous`, `anxious`, `confidence_score`, `stress_level`, `personality`, `hireab`, `honest`, `deceptive`. Zero matches outside the explicit non-goals documentation.

**Manual QA** (12 min): run a session with camera → deliberately go backlit halfway → confirm the live banner and the suppression → check the report never says a suppressed value → play the filler clips → verify the presence section is visually separate and labelled.

---

## 13. Metrics & acceptance gates

| ID | Metric | Target |
|---|---|---|
| AC-12.1 **[GATE]** | No signal `scored` without a completed signal card | 100% |
| AC-12.2 **[GATE]** | No emotion/personality/honesty inference anywhere | CI grep = 0 |
| AC-12.3 **[GATE]** | Visual signals excluded from the technical composite | architectural test |
| AC-12.4 **[GATE]** | Missing modality never rendered as a low score | UI test |
| AC-12.5 **[GATE]** | Disfluency suppressed on speech-disability declaration | end-to-end test |
| AC-12.6 | Filler detection F1 (dual method) | ≥ 0.85 |
| AC-12.7 | Filler F1, lexical-only (for comparison) | reported (expected ~0.55) |
| AC-12.8 | STAR component F1 | ≥ 0.80 |
| AC-12.9 | Test-retest reliability of scored signals | r ≥ 0.6 |
| AC-12.10 | Subgroup gap on any scored signal | not significant after correction |
| AC-12.11 | Students who rate the delivery feedback "useful" | ≥ 80% |
| AC-12.12 | Students who reduce filler density over 3 sessions | ≥ 50% (the outcome that matters) |

---

## 14. Build order

| Day | Task |
|---|---|
| 1 | Clock alignment infrastructure + alignment assertion tests |
| 2 | Audio feature worker: openSMILE + Praat + pause statistics |
| 3 | Lexical filler detection + lexicon (incl. Indian English) |
| 4 | **Acoustic filled-pause classifier** (label 4h audio, train, integrate) |
| 5 | Disfluency structure tagger (Switchboard scheme) |
| 6 | Language features: STAR classifier, coherence, ownership, hedging |
| 7 | Jargon-without-substance + new-concept rate |
| 8 | MediaPipe in-browser worker: face, pose, landmarks at 15 fps |
| 9 | Gaze calibration + cone mapping + aversion classification |
| 10 | AUs, blink, posture, fidget, engagement continuity |
| 11 | Quality gating + live camera banner + suppression paths |
| 12 | Personal baselines + typical-range bands |
| 13 | Fusion model training (needs M13 ratings) + SHAP + per-config variants |
| 14 | Delivery report UI, clip generation, signal cards, safety grep in CI |

---

## 15. Open decisions

1. **Will any visual signal reach `scored` in Year 1?** Honest expectation: **probably only `engagement_continuity`**, and possibly not even that. Plan for coaching-only and treat any scored visual signal as a bonus. Communicate this to advisors early so it reads as rigour, not failure.
2. **Do we record video at all?** Needed for OpenFace validation and for the student's own replay. Proposal: **opt-in, 30-day retention, separate consent**, and default off.
3. **Who annotates the 4 hours of filler-labelled audio?** ~12 hours of work. Proposal: two team members, double-annotated on a 20% overlap for IRR.
4. **Speech-disability declaration** — where does it live and who can see it? Proposal: student settings, never visible to a placement officer, and it silently suppresses the channel with no explanation shown to anyone else.
5. **Paper 4 framing** — "what each modality contributes" is a good paper *even if the answer is "not much"*. Confirm with the advisors that a mostly-negative result is acceptable as a contribution before investing in the ablation grid. (It should be — it's the honest finding the field needs.)
