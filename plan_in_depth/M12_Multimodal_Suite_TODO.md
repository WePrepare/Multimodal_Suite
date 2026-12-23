# M12 — TODO · Multimodal Analysis Suite

> **Completion: 6%** — 0 of 18 functional requirements met, 2 partly (FR-12.9, FR-12.10). **Scaffold only** (2026-12-18, PR #1): identity, the manifest and the `SignalCard` validity rule exist; no extractor does. The requirement count is the spec's own, so this is a measure of scope ahead rather than of progress behind.
>
> _Method: `(met + ½ × partial) ÷ total`, counted from the spec, recounted 2026-12-18 (was 0% on 2026-08-28). One measure applied the same way to all nineteen modules so they compare; it counts requirements, not screens or gates._

Task list for taking **M12 — Multimodal Analysis Suite** to 100% of [M12_Multimodal_Suite.md](M12_Multimodal_Suite.md).

> **The plan now lives beside the code.** Until 2026-12-18 a `todo` branch held
> the spec and this list alone; the remote has only `main` now, and
> `plan_in_depth/` is on it next to `Backend/`. Update this list in the same PR
> as the work it describes.

> **Read this first when starting a session on M12.** It is the running state of
> the module: what is done, what is next, and what is deliberately deferred.
> Update it as things land — a stale list is worse than no list, because the
> next session trusts it.

- **Repo:** `Multimodal_Suite`

Legend: ✅ done · 🟡 partly done · ⬜ not started

---

### 2026-12-19 — filler comparison, step 2 done (harness check)

M11's `probe.py`, run unchanged on DisfluencySpeech, kept **0 / 53, 3 / 53 and
35 / 53** fillers for the three prompts, the same as M11's own table, and
invented **0** fillers on 10 clean clips. Details and what was not reproduced
(M11's word-error column) are in `M12_filler_comparison_plan.md` section 8a.
Step 3 (annotator pilot) waits on the plan's four decisions (section 10).

---

### 2026-12-18 — scaffold landed (PR #1)

- `module.json` (API 8112, web 5212, Platform_Core `v0.43.1`, M11 optional with
  an `on_missing` sentence), `PORTS.txt`, backend CI (needs the
  `WEPREPARE_READ_TOKEN` secret, now set).
- `enforce_access` is declared on the router (`ai_core.guard`), with `turn_id`
  resolved to its owner through `m12_turn`. A gate test finds every
  candidate-scoped route and refuses strangers.
- `SignalCard` cannot be built as `scored` without test-retest r ≥ 0.6,
  convergent r ≥ 0.4, ΔR² ≥ 0.02, a fairness report with no significant gap, and
  a reviewer. `FairnessReport` is a **minimal guess** (`groups_checked`,
  `significant_gap_after_correction`) because the spec names it and never
  defines it — decide its real shape with the validity study.
- `GET /v1/signals` returns `[]` and `GET /v1/candidates/{id}/baselines`
  returns `not_measured`. The rest of spec §7 is deliberately unregistered until
  the feature behind each route exists.
- **Open:** the spec puts `/v1/signals` and `/v1/candidates/...` outside the
  `multimodal` noun. The shell routes by the first segment after `/v1`, so these
  may collide with other modules. Settle it before a frontend calls them
  (`/v1/multimodal/signals` is the clean form, and needs a spec amendment).
- **Next:** the verbatim-transcription research item (section 0, Trap 1), then
  FR-12.2 / FR-12.4, the P0 that carries the module's name.

---

### 2026-10-05 — from the voice research (M11, Revision 2)

- The audio M12 builds on is now planned in M11's Revision 2: browser VAD
  (Silero), Groq `whisper-large-v3-turbo` with word timestamps, and WhisperX
  alignment offline — the word timings the fluency features need come from
  there.
- **Trap 1 is already live.** M06's interim filler count (2026-10-04) counts
  fillers in the browser recogniser's transcript, which deletes most of them,
  so it is a floor; M06 says it as a count, never a judgement. A verbatim,
  disfluency-preserving transcription is M12's choice and the 2026-10-04 sweep
  did not cover it — it is this module's first research item.
- The video side (gaze, head pose) stays as the spec has it — features
  extracted in the browser (Trap 6); not re-researched.

---

## 0. Ideas and scouting

Things worth building that did not come from the spec — usually from reading
somebody else's implementation. **New ideas go at the top of this section.**

The rule we keep arriving at: borrow a **technique**, not a **component**. The
platform's contracts — character offsets, per-fact provenance, permanent
evidence — are more demanding than general-purpose tools assume, so integration
usually costs more than reimplementing the one idea we actually wanted.

### 2026-12-18 — verbatim transcription (Trap 1's first research item)

**Question:** what produces a transcript that keeps "um" and "uh", so the
lexical half of FR-12.2 is not counting an already-tidied text?

**M11 already measured part of this** (`Voice_Engine/research/fillers/RESULTS.md`,
2026-10-23, Groq `whisper-large-v3-turbo`, DisfluencySpeech, Apache-2.0):

| Prompt | Fillers kept | Invented on clean clips |
|---|---|---|
| the question alone | 0 / 53 | 0 |
| + OpenAI's example line ("Umm, let me think like, hmm...") | 3 / 53 | 0 |
| + `SPOKEN_STYLE` ("Um, so, uh, let me think. Uh, okay, um, here's what I did.") | 35 / 53, then 30 / 44 on new clips | 0 |

So a **prompt is a floor, not a fix**: about two in three kept, one in three
still lost. M11 ships the third line. M12 must not treat its transcript's filler
count as the truth, which is exactly why the acoustic detector (FR-12.2) is in
the spec.

**What else exists** (from a web search 2026-12-18; vendor and paper claims, not
measured by us):

- **CrisperWhisper** (nyrahealth; INTERSPEECH 2024) is a Whisper large-v3
  fine-tune built for verbatim output with tighter word timestamps; its authors
  report it beats Whisper on verbatim sets (AMI, TED-LIUM). **Licence on its model
  card is cc-by-nc-4.0: non-commercial.** Fine for the project's research; a
  blocker if M12 ever ships commercially. Needs a GPU for live use, so it
  would be offline-only here (the same place WhisperX already sits). Not tried.
- **Prompting hazards:** a study of non-native English ASR found an initial
  prompt makes Whisper more likely to keep disfluencies but also to hallucinate
  words not in the audio (arXiv 2503.06924). M11's check (0 invented on 20 clean
  clips) is encouraging but is one American speaker.
- **Fine-tuning helps lexical accuracy, not necessarily fillers:** a 2025 study
  fine-tuning large-v3-turbo on L2 speech reached 5.5% WER, but the official
  scoring strips "um"/"uh" before scoring, so it does not show better filler
  output (arXiv 2506.04076).

**What we should and should not conclude**

- Lexical filler counts are a **lower bound** and every report that shows one
  must say "at least" (M06 already does).
- The **acoustic detector is the real fix** and its labelled data is the
  bottleneck. Open data worth checking: **Speak & Improve 2025** (about 315 h of
  L2 learner English, 55 h transcribed with disfluencies; arXiv 2506.04076) and
  **IIITH-IED** (10 h of Indian-English lectures with filled pauses annotated).
  Neither was inspected for licence or transcript conventions, and **Svarah**
  (AI4Bharat, 9.6 h, 117 Indian speakers) is an ASR benchmark whose transcripts
  may not keep fillers: confirm before using it. A public frame-level
  filled-pause model exists only for Slovenian, Croatian and Serbian
  (`classla/wav2vecbert2-filledPause`): the *setup* is borrowable (20 ms frames on
  a wav2vec-style encoder), the weights are not.
- Wav2vec2-style models reach F1 0.86 to 0.88 on frame-level disfluency in
  *native* Switchboard speech (arXiv 2506.04076); that is the ceiling to expect,
  not what we will get on accented speech. AC-12.6's 0.85 is therefore hard.

**Still unmeasured (owed before FR-12.2 is built):**

1. The `SPOKEN_STYLE` kept-rate on **real Indian-English interview answers**
   from consenting students (M11 owes the same).
2. "er", "ah", "hmm", which M11 did not measure.
3. CrisperWhisper vs the prompted turbo on the same clips, offline.
4. Whether Speak & Improve and IIITH-IED licences and transcripts let us train
   the acoustic classifier before the 4 h hand-labelling (open decision 3).

**Recommendation:** keep M11's prompted turbo as the live transcript; build the
acoustic detector as the source of truth and report `detection_source` per
instance as the spec already says; run (1) and (3) as one small offline
comparison first, because that number decides whether acoustic-only detections
really are 30 to 50% of the total.

---

## 1. Where the module stands

| | |
|---|---|
| Status | **Scaffold only.** A backend skeleton with identity, the manifest and the `SignalCard` rule, and 18 passing tests. No extractor, no frontend. |
| Spec | Written, and the source of every row below. |
| Scope | 18 functional requirements (15 of them P0), 12 acceptance metrics (5 release-blocking), 15 edge cases. |

Rows are ⬜ unless something real backs them. The scaffold backs only the rows
marked 🟡 below. The point of this list is that the next session can start
from it instead of re-reading a six-hundred-line spec.

---

## 2. Functional requirements

Spec §4, verbatim. This is the authoritative list.

| FR | | Priority |
|---|---|---|
| FR-12.1 | ⬜ Extract prosodic features per turn and per 3 s window | P0 |
| FR-12.2 | ⬜ Detect filled pauses acoustically **and** lexically | P0 |
| FR-12.3 | ⬜ Classify disfluency structure (repetition / revision / false start / filled pause) | P1 |
| FR-12.4 | ⬜ Report filler density, repetition rate, and self-correction rate separately | P0 |
| FR-12.5 | ⬜ Extract linguistic features: STAR structure, coherence, ownership, hedging, density | P0 |
| FR-12.6 | ⬜ Extract visual features in-browser; upload vectors only | P0 |
| FR-12.7 | ⬜ Per-user gaze calibration; no calibration → no gaze reporting | P0 |
| FR-12.8 | ⬜ Quality gating: poor lighting/framing suppresses visual signals | P0 |
| FR-12.9 | 🟡 Every signal carries a `disposition` (scored / coaching / diagnostic) — required on `SignalCard`; no signal exists yet | P0 |
| FR-12.10 | 🟡 No signal reaches `scored` without a completed validity record — enforced in the card type; no card is written yet | P0 |
| FR-12.11 | ⬜ Late-fusion model with per-configuration variants for missing modalities | P0 |
| FR-12.12 | ⬜ SHAP per-channel contribution for each session | P1 |
| FR-12.13 | ⬜ Personal baselines after ≥3 sessions; typical-range bands before | P0 |
| FR-12.14 | ⬜ Accent-fairness: no feature correlating with L1 may be scored | P0 |
| FR-12.15 | ⬜ Never infer emotion, personality, honesty, or hireability | P0 |
| FR-12.16 | ⬜ "Hear your moments" clip generation | P1 |
| FR-12.17 | ⬜ Signal cards documenting every feature | P0 |
| FR-12.18 | ⬜ All extraction async; never on the conversational hot path | P0 |

---

## 3. Acceptance gates

Spec §13. A **[GATE]** is release-blocking; the rest are tracked.

| AC | | Target |
|---|---|---|
| AC-12.1 **[GATE]** | 🟡 No signal `scored` without a completed signal card — type-level gate tests pass; the 100% needs real cards in `docs/signals/` | 100% |
| AC-12.2 **[GATE]** | ⬜ No emotion/personality/honesty inference anywhere | CI grep = 0 |
| AC-12.3 **[GATE]** | ⬜ Visual signals excluded from the technical composite | architectural test |
| AC-12.4 **[GATE]** | ⬜ Missing modality never rendered as a low score | UI test |
| AC-12.5 **[GATE]** | ⬜ Disfluency suppressed on speech-disability declaration | end-to-end test |
| AC-12.6 | ⬜ Filler detection F1 (dual method) | ≥ 0.85 |
| AC-12.7 | ⬜ Filler F1, lexical-only (for comparison) | reported (expected ~0.55) |
| AC-12.8 | ⬜ STAR component F1 | ≥ 0.80 |
| AC-12.9 | ⬜ Test-retest reliability of scored signals | r ≥ 0.6 |
| AC-12.10 | ⬜ Subgroup gap on any scored signal | not significant after correction |
| AC-12.11 | ⬜ Students who rate the delivery feedback "useful" | ≥ 80% |
| AC-12.12 | ⬜ Students who reduce filler density over 3 sessions | ≥ 50% (the outcome that matters) |

---

## 4. Edge cases

Spec §12. Listed in full, because several are one afternoon each and are the
difference between a demo and a product.

| EC | | Expected behaviour |
|---|---|---|
| EC-12.1 | ⬜ No camera | `content_voice` fusion model; presence section absent with an explanation |
| EC-12.2 | ⬜ No mic (text mode) | `content_only` model; delivery section absent |
| EC-12.3 | ⬜ Backlit / dark room | Visual suppressed, live banner, report explains the fix |
| EC-12.4 | ⬜ Calibration skipped | Gaze = `None`; other visual features still computed |
| EC-12.5 | ⬜ Two faces | Visual suppressed + M18 signal |
| EC-12.6 | ⬜ Student wears glasses with glare | Blink/EAR unreliable → blink suppressed, others retained |
| EC-12.7 | ⬜ Student wears a mask / face partially covered | AUs suppressed; gaze and head pose retained |
| EC-12.8 | ⬜ Low-end device, fps < 8 | Visual suppressed with a device note |
| EC-12.9 | ⬜ Answer < 3 s | Prosody unreliable → suppressed for that turn |
| EC-12.10 | ⬜ Entirely code-switched answer | Lexical features excluded, prosody retained, **no penalty**, noted |
| EC-12.11 | ⬜ Student stutters (speech disability) | **Disfluency measures suppressed on self-declaration**; a settings toggle exists and is respected everywhere. Coaching never targets it |
| EC-12.12 | ⬜ First session (no baseline) | Typical-range bands, explicitly labelled as such |
| EC-12.13 | ⬜ Extractor version changes | Historical vectors keep their version; comparisons only within a version window |
| EC-12.14 | ⬜ Very quiet speaker | Gain normalisation; if SNR too low, suppress and suggest mic position |
| EC-12.15 | ⬜ Student asks to delete their video features | Deleted; report regenerated without the presence section |

---

## 5. Data model

Spec §5 declares 7 types. One exists.

| Type | | |
|---|---|---|
| `SignalCard` | ✅ | `models.py`, with the §6.8 thresholds as a validator. `FairnessReport` is a minimal stand-in |
| `ProsodyFeatures` | ⬜ | Not written |
| `DisfluencyFeatures` | ⬜ | Not written |
| `LanguageFeatures` | ⬜ | Not written |
| `VisualFeatures` | ⬜ | Not written |
| `DeliveryFeatureVector` | ⬜ | Not written |
| `FusedAssessment` | ⬜ | Not written |

---

## 6. Deferred — inter-module

Not gaps in this module. Each needs a module that is not built or not wired
yet, and each is listed so it is not mistaken for an oversight.

The spec names **M11, M13, M17, M18, M19**. Until those are wired, anything
depending on them is blocked rather than unstarted, and the distinction
matters: one is work waiting to be done and the other is work that cannot
begin.

---

## 7. First moves

The order that has worked on M01 and M02. Steps 1 and 2 are done (2026-12-18).

1. ✅ **The manifest and the ports.** `module.json` with `depends_on` declaring
   every upstream as OPTIONAL, each with an `on_missing` sentence a student
   can act on. Rule 2: a missing dependency narrows scope, never quality, and
   never silently.
2. ✅ **Identity before endpoints.** Router-level `enforce_access` on
   `ai_core.identity`, so no route can be written without it. A per-route
   check is the one somebody omits on the sixteenth endpoint, and the
   sixteenth endpoint is the one that leaks.
3. **The P0 that carries the module's name**, not the easiest one.
4. 🟡 **Contract gates from the first commit** — every route has a client, every
   hook has a screen, every response field is declared on the frontend. M01
   shipped ten routes nobody could reach before these existed. _Backend half
   done: the stranger-refusal and router-guard gates run in CI. The
   frontend half waits for a `Frontend/` folder._
5. **A golden corpus before the third extraction fix**, not after. On M02 it
   found four real bugs within an hour of existing.

