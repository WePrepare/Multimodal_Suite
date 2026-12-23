# M12 — Filler-transcription comparison: plan

> **Status: draft, 2026-12-18. Nothing here has been run.** It turns the owed items from the TODO's section 0 (verbatim transcription) into one small offline study. Wording about consent is a **draft for the advisors to approve**, not an approved protocol.

## 1. Question

On real Indian-English interview answers, how many of the "um", "uh", "er", "ah" and "hmm" a student actually said does each transcriber write down, and how many does it invent?

This number decides whether the spec's "acoustic-only detections will be 30 to 50% of the total" (§6.2) is true for our students, and so how much work the acoustic classifier must carry.

## 2. What is compared

| Arm | What | Where it runs |
|---|---|---|
| A | M11's live path: Groq `whisper-large-v3-turbo` with the question plus `asr.SPOKEN_STYLE` as the prompt | Groq API, as M11 does |
| B | Same model, question alone (what M06 used before 2026-10-23). The baseline | Groq API |
| C | CrisperWhisper (verbatim fine-tune of large-v3) | Offline, GPU or a slow CPU run |

Arm C is **research only**: its model card says cc-by-nc-4.0. If C wins by a wide margin, that is a finding about the ceiling, not a decision to ship it.

Reuse `Voice_Engine/research/fillers/probe.py` for A and B (same pacing, same scoring of kept and invented fillers). Only C and the human reference are new.

## 3. The audio

**Target: 30 answers from 6 to 10 consenting students, 60 to 90 seconds each**, answering ordinary interview questions in the way they would in a mock interview. At least a third should be recorded on a phone or a laptop microphone, not a headset, because that is how students will really use it.

Not a control corpus: M11's DisfluencySpeech result is one American speaker re-performing Switchboard, which is the gap being closed. Keep that corpus as the sanity check that this pipeline reproduces M11's numbers (A should keep about 30 to 35 of 44 to 53 there) before trusting the new results.

Add 10 deliberately fluent answers (read aloud or rehearsed) as the **invented-filler control**, and 3 seconds each of silence and room noise, as M11 does.

## 4. Consent and data handling (draft)

Nothing is recorded until each student has read and agreed to something close to:

> We are recording your answers to test how well our software notices "um" and "uh". Your voice and the transcripts will be used only for this test, kept on one team laptop and not uploaded anywhere except to the speech service named here for transcription. We will not use them to judge you or to train anything. You can stop at any time, and you can ask for your recordings to be deleted until DATE and we will delete them within 7 days.

Rules to confirm with the advisors **before** recording:

1. Whether this needs formal ethics review at your institution. I do not know the rule; ask.
2. Whether sending audio to Groq is acceptable under that consent. If not, Arms A and B need a local model (`faster-whisper`), which is a different arm.
3. Recordings are identified by a random id. The id-to-name sheet is kept apart from the audio and deleted at the end.
4. Students who stutter or have declared a speech disability are **not asked to take part**, and their data is never used to tune a detector (EC-12.11).
5. Retention: delete the audio at the end of the study; keep only the counts.

## 5. The reference ("truth")

Two people each mark every filler in every answer by listening, not from any transcript, on the same sheet: time, which word (um, uh, er, ah, hmm, other), and "unsure".

- **Double-annotate all of it**: 30 answers is small enough, and this is the study's own reliability check. Report Cohen's kappa on "is there a filler here" at the filler level, matching within 250 ms.
- **Disagreements** are settled by a third listen together, and anything still unclear is dropped from both the count and the score, with the number dropped reported.
- Do **not** show annotators any machine transcript first.
- 30 answers of 60 to 90 seconds is 30 to 45 minutes of audio. At an assumed 4 to 8 minutes of annotation per minute of audio (a guess; the pilot will measure it) that is about 2 to 6 hours per annotator. This is the first slice of the 12 hours open decision 3 already budgets, so it is not extra cost.

This labelled set doubles as the first seed for the acoustic classifier's evaluation set. **Hold it out of any training**; train on other data.

## 6. Measures

Per arm, per filler type, and overall:

- **Recall**: reference fillers the transcript contains, matched by word and by time within 500 ms.
- **Invented**: transcript fillers with no reference filler near them, per 100 words, on fluent and silent controls separately.
- **Word error rate on non-filler words**, to catch a prompt that helps fillers and hurts content (M11 saw the opposite, which is worth re-checking here).
- **Hallucination on silence**: count of sentences written over silence or noise.
- Report **per speaker** as well as pooled; with 6 to 10 speakers a pooled number can hide one speaker the method fails on.

Uncertainty: bootstrap over answers, 95% interval. With this sample, treat differences under about 10 points of recall as noise and say so.

## 7. What each outcome means

| Result | Consequence |
|---|---|
| A recalls at least 70% with near-zero invented | Keep M11's prompt as the lexical channel; the acoustic detector fills the gap and can be smaller. Keep "at least" wording |
| A recalls under 50% on real answers | M11's number does not transfer to Indian-English speech. The acoustic detector is the main source, and M11 needs to know |
| C beats A by more than 15 points | Offline batch path (like WhisperX) may use C for research reports; not for the product unless the licence changes |
| Invented fillers above 1 per 100 words | Do not ship the prompt for M06's notes without a guard; tell M11 |
| "er", "ah", "hmm" recalled far worse than "um", "uh" | The lexicon in §6.2 over-promises; narrow it or lean on acoustic only for those |

## 8. Order of work

1. Get advisors' answer on section 4 (no recording before this).
2. ✅ Run the M11 probe unchanged on DisfluencySpeech to confirm the harness (about an hour; one Groq key, paced). **Done 2026-12-18/19; see section 8a.**
3. Write the annotation sheet and a 5-answer pilot with the two annotators; settle the marking rules.
4. Record the 30 answers plus controls.
5. Annotate; compute kappa; fix the reference.
6. Run Arms A, B, C; score; write the results beside M11's `research/fillers/RESULTS.md` style (`research/fillers_real/RESULTS.md` in this repo).
7. Update the TODO and tell M11 either way.

Steps 2 and 3 can start without any student audio.

### 8a. Step 2 result: the harness reproduces M11 (2026-12-18/19)

M11's `research/fillers/probe.py` was run unchanged (Groq `whisper-large-v3-turbo`, one key, paced, DisfluencySpeech, no student audio). Fillers kept, over the 30 clips that have fillers (53 in total):

| Prompt | This run | M11's RESULTS.md |
|---|---|---|
| question alone | 0 / 53 | 0 / 53 |
| + OpenAI example line | 3 / 53 | 3 / 53 |
| + `SPOKEN_STYLE` | 35 / 53 | 35 / 53 |

On the 10 clips with no fillers, all three prompts invented 0 fillers and none read the prompt back; word error was 9 / 174 (5.2%) for all three, so on clean speech the prompt does not change the words.

So Arm A here is M11's prompted turbo at **about two in three kept**, and Arm B is the **0 of 53** baseline. The harness is fit to score the real answers in step 6.

**Not reproduced:** M11's word-error figures (10.5%, 8.8%, 6.5%) are over the clips *with* fillers, and the first run crashed before saving them. The 5.2% above is controls only and is not comparable. This costs little, because step 6 scores the arms against human-marked fillers anyway.

**For whoever reruns it:**
- `probe.py` fetches signed Hugging Face links once, then downloads clips over about 5 minutes. The control clips came last and got **HTTP 403** (links had expired). Download every clip first, then call Groq.
- Two full sweeps close together can leave `hear()` asleep for a long `retry-after` with nothing printed when output goes to a file. Use `python -u`, and run the 10 control clips alone (30 requests) if only they are missing.
- Ten clean clips is a small control; zero invented is consistent with M11, not strong on its own.

## 9. Risks

- **Small sample.** 30 answers from under 10 people shows direction, not a population estimate. Say so in the result.
- **Mock-interview speech is not real-interview speech.** Students are calmer in a mock; filler rates may be lower than in a real interview.
- **Annotators are the weakest link.** Two classmates marking "um" by ear will disagree on hesitation sounds; the pilot in step 3 exists to find that early.
- **Groq limits.** M11's probe notes 20 requests a minute on one key; 40 answers across two arms is about 80 calls, so about 5 minutes, but a 429 should wait, never rotate keys.
- **Arm C needs a GPU** or a long CPU run. If neither is available, drop C and say the comparison is A against B only.

## 10. Decisions needed from you

1. Who are the six to ten students, and who are the two annotators?
2. Does this need ethics approval at your institution, and who answers that?
3. Is sending audio to Groq acceptable under the consent, or must everything stay on the laptop?
4. Is a GPU available for Arm C?
