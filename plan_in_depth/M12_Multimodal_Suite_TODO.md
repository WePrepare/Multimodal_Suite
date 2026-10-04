# M12 — TODO · Multimodal Analysis Suite

> **Completion: 0%** — 0 of 18 functional requirements met. **No repository.** The spec is written and, for several modules, reviewed; nothing is built. The requirement count is the spec's own, so this is a measure of scope ahead rather than of progress behind.
>
> _Method: `(met + ½ × partial) ÷ total`, counted from the spec, 2026-08-28. One measure applied the same way to all nineteen modules so they compare; it counts requirements, not screens or gates._

Task list for taking **M12 — Multimodal Analysis Suite** to 100% of [M12_Multimodal_Suite.md](M12_Multimodal_Suite.md).

> **This is the branch that holds the plan.** The `todo` branch carries the
> spec and this list and nothing else, so the module's own history stays
> about its code. Sync it here when something lands.

> **Read this first when starting a session on M12.** It is the running state of
> the module: what is done, what is next, and what is deliberately deferred.
> Update it as things land — a stale list is worse than no list, because the
> next session trusts it.

- **Repo:** `Multimodal_Suite`

Legend: ✅ done · 🟡 partly done · ⬜ not started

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

_Nothing scouted for this module yet._

---

## 1. Where the module stands

| | |
|---|---|
| Status | **Not started.** No code exists — no backend, no frontend, no tests. |
| Spec | Written, and the source of every row below. |
| Scope | 18 functional requirements (15 of them P0), 12 acceptance metrics (5 release-blocking), 15 edge cases. |

Everything below is ⬜ because nothing is built. That is the honest state and
it is worth writing down rather than leaving three sections saying
_To fill in._ — the point of this list is that the next session can start from
it instead of re-reading a six-hundred-line spec.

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
| FR-12.9 | ⬜ Every signal carries a `disposition` (scored / coaching / diagnostic) | P0 |
| FR-12.10 | ⬜ No signal reaches `scored` without a completed validity record | P0 |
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
| AC-12.1 **[GATE]** | ⬜ No signal `scored` without a completed signal card | 100% |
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

Spec §5 declares 7 types. None exist.

| Type | | |
|---|---|---|
| `SignalCard` | ⬜ | Not written |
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

When work begins, the order that has worked on M01 and M02:

1. **The manifest and the ports.** `module.json` with `depends_on` declaring
   every upstream as OPTIONAL, each with an `on_missing` sentence a student
   can act on. Rule 2: a missing dependency narrows scope, never quality, and
   never silently.
2. **Identity before endpoints.** Router-level `enforce_access` on
   `ai_core.identity`, so no route can be written without it. A per-route
   check is the one somebody omits on the sixteenth endpoint, and the
   sixteenth endpoint is the one that leaks.
3. **The P0 that carries the module's name**, not the easiest one.
4. **Contract gates from the first commit** — every route has a client, every
   hook has a screen, every response field is declared on the frontend. M01
   shipped ten routes nobody could reach before these existed.
5. **A golden corpus before the third extraction fix**, not after. On M02 it
   found four real bugs within an hour of existing.

