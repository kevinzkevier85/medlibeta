# Stem key-word highlight (pilot GI 52 MCQ) — short design

**Intent.** Like AMBOSS: after a question is answered/revealed, the words in the stem that point to the answer turn red, so the student sees which clue they missed. User approved 2026-12-21.

**Goals.** Red bold key words in the MCQ stem, only when the key is shown (practice after ตรวจ, exam after submit). Pilot = GI cohort 52 MCQ (95 questions on the site).
**Non-goals.** AMBOSS "Key info" box (needs a new written sentence per question). Highlight inside lecture PDF pages. Other blocks / cohorts until the pilot is reviewed.
**Anti-goals.** Red words visible before answering (gives the answer away). Guessing key words at runtime.

## Approaches
1. **Stored key phrases per question (picked).** Claude picks 2–4 exact substrings of the stem per question, reading stem + key + option_why; stored in the auditor work file, copied to the site by `build_outputs.py`.
2. Runtime guessing (medical-term detection) — rejected: picks words like "leukemia" that don't point to the answer.
3. AMBOSS-style Key info box — rejected for now: needs a written sentence per question (≈9,100), much more data and checking.

## Design
- **Data:** work file question gets `key_phrases: ["chemotherapy", "คลื่นไส้ อาเจียน"]` (each an exact substring of `stem`). `build_outputs.py` copies it into the site question as `key_phrases`. Exam JSON files are never hand-edited.
- **Validator (`lib/validate.js`):** `key_phrases` must be an array of 1–6 non-empty strings, each found in the stem.
- **Logic (`lib/quizcore.js`):** `stemMarks(stem, phrases)` → list of `{t, k}` pieces (k = key word), longest phrase first, no overlaps. Unit-tested.
- **View (`quiz.js`):** MCQ stem renders pieces; key pieces wrapped in `<b class="kw">` only when `reveal`. CSS `.kw { color: red-ish; font-weight: 700 }` (works in dark mode).
- **Release:** bump version, CHANGELOG, `?v=`, `sw.js` VERSION; `node tools/validate.cjs` must pass.

**Left to the builder:** exact red shade per theme; how GI 52 phrases are added to the work file (script with a phrase list).
