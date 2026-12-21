# Stem key-word highlight (pilot GI 52) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** After the key is shown, key words in an MCQ stem turn red bold; data for GI 52 MCQ.
**Architecture:** `key_phrases` (exact stem substrings) flows repair.json → build_work.py → work json → build_outputs.py → exam JSON. Pure splitter in `lib/quizcore.js`; `quiz.js` wraps key pieces in `<b class="kw">` only when `reveal`.
**Tech Stack:** vanilla JS (no build), Python auditor tools, node assert tests.
**Spec:** `docs/superpowers/specs/2026-12-21-stem-highlight-design.md`

## Global Constraints
- Never hand-edit `data/blocks/*/exams/*.json` (generated); edit `auditor/data/work/gi_52_MCQ.repair.json` and rebuild.
- Data rules live only in `lib/validate.js`.
- Red words never shown before reveal.
- Release: bump `version.json`, `CHANGELOG.md`, `?v=` in `index.html`, `VERSION` in `sw.js`; `node tools/validate.cjs` passes.

## Review Focus
- Phrase appears twice in stem → mark every occurrence.
- Overlapping phrases ("คลื่นไส้" and "คลื่นไส้ อาเจียน") → longest wins, no nested tags.
- Stem with `<`/`&` or newlines → still escaped, `\n` → `<br>`.
- Question without `key_phrases` → stem renders exactly as before.
- Phrase not in stem (typo / fix_thai changed text) → validator error, not silent.

---

### Task 1: `stemMarks` splitter
**Files:** Modify `lib/quizcore.js` (add to `api`); Test `_test/quizcore.test.cjs`
**Produces:** `stemMarks(stem: string, phrases?: string[]) -> Array<{t: string, k: boolean}>`; pieces concatenate back to `stem`.
- [ ] Tests: `stemMarks("a chemo b chemo", ["chemo"])` → 4 pieces, both "chemo" k=true; `stemMarks("คลื่นไส้ อาเจียน", ["คลื่นไส้","คลื่นไส้ อาเจียน"])` → `[{t:"คลื่นไส้ อาเจียน",k:true}]`; no phrases → `[{t:stem,k:false}]`; empty-string phrase ignored.
- [ ] Run `node _test/quizcore.test.cjs` → FAIL (not a function); implement (longest-first scan, case-sensitive); run → PASS.

### Task 2: validator rule
**Files:** Modify `lib/validate.js` (MCQ question checks near line 106)
- [ ] `key_phrases`, if present: array of 1–6 non-empty strings, each `stem.includes(p)`; else error `key_phrases "<p>" ไม่อยู่ในโจทย์`.
- [ ] `node tools/validate.cjs` → still passes (no data yet).

### Task 3: render
**Files:** Modify `quiz.js` (`questionHTML`, MCQ stem line ~206); `style.css` (or the app stylesheet) add `.stem .kw{color:#d32f2f;font-weight:700}` + dark-theme lighter red.
- [ ] Stem HTML = `stemMarks(q.stem, reveal ? q.key_phrases : null).map(p => p.k ? `<b class="kw">${txt(p.t)}</b>` : txt(p.t)).join("")`.

### Task 4: pipeline + GI 52 data
**Files:** `auditor/tools/build_work.py:84` and `auditor/tools/build_outputs.py:223` add `"key_phrases"` to copied fields; `auditor/data/work/gi_52_MCQ.repair.json` add `key_phrases` per question (2–4 per question, picked from stem + key + option_why).
- [ ] `python auditor/tools/build_work.py --set gi_52_MCQ` then `python auditor/tools/build_outputs.py --block gi`.
- [ ] `git diff --stat` on GI exams: only 52_MCQ gains `key_phrases`; lecture refs unchanged (apply_topics runs at end).
- [ ] `node tools/validate.cjs` passes; all 95 questions have `key_phrases`.

### Task 5: release + commit
- [ ] Version 0.72.0 in the 4 places; validate; quizcore tests; commit on branch `kel-stem-highlight` (based on `kel-gi-43-46-lecture-pages`).
