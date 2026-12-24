// node _test/apply_topics.test.cjs — tools/apply_topics.cjs on a throwaway block folder
"use strict";
const assert = require("assert");
const fs = require("fs");
const os = require("os");
const path = require("path");
const { applyTopics } = require("../tools/apply_topics.cjs");

let pass = 0;
const t = (name, fn) => { fn(); pass++; console.log("✓", name); };
const TOP = [{ id: "thyroid", name: "Thyroid" }, { id: "adrenal", name: "Adrenal & steroids" }];
const q = (n, extra = {}) => ({ id: `X-1-MCQ-00${n}`, block: "X", cohort: 1, n, type: "MCQ", stem: "stem text here", ...extra });

function makeBlock(map, opts = {}) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "topics-"));
  fs.mkdirSync(path.join(dir, "exams"));
  fs.writeFileSync(path.join(dir, "block.json"), JSON.stringify({ id: "X", name: "X", lectures: [{ id: "L1", title: "One", pages: 9 }, { id: "L2", title: "Two", pages: 9 }], exam_sets: ["1_MCQ"] }, null, 2) + "\n");
  const paper = { refs: [{ paper: "MCQ1", pages: [1] }] };
  const set = { meta: { set_id: "1_MCQ", block: "X" }, questions: [q(1, paper), q(2, paper), q(3, { ...paper, ...(opts.oldTopic ? { topic: "adrenal" } : {}) })] };
  fs.writeFileSync(path.join(dir, "exams", "1_MCQ.json"), JSON.stringify(set, null, 1));
  fs.writeFileSync(path.join(dir, "topics.json"), JSON.stringify({ topics: TOP, questions: map, ...(opts.lectures ? { lectures: opts.lectures } : {}), ...(opts.own ? { lecture_pages_from_map: true } : {}) }, null, 2));
  return dir;
}
const read = (dir, f) => fs.readFileSync(path.join(dir, f), "utf8");
const snap = (dir) => [read(dir, "block.json"), read(dir, "exams/1_MCQ.json")];

t("writes topics to block.json and topic to tagged questions", () => {
  const dir = makeBlock({ "X-1-MCQ-001": "thyroid", "X-1-MCQ-002": "adrenal" });
  const r = applyTopics(dir);
  assert.strictEqual(r.tagged, 2); assert.deepStrictEqual(r.untagged, ["X-1-MCQ-003"]);
  assert.deepStrictEqual(JSON.parse(read(dir, "block.json")).topics, TOP);
  const qs = JSON.parse(read(dir, "exams/1_MCQ.json")).questions;
  assert.strictEqual(qs[0].topic, "thyroid"); assert.strictEqual(qs[1].topic, "adrenal");
  assert.deepStrictEqual(Object.keys(qs[0]).slice(0, 6), ["id", "block", "cohort", "n", "type", "topic"]);
});
t("question left out of the map loses an old topic", () => {
  const dir = makeBlock({ "X-1-MCQ-001": "thyroid" }, { oldTopic: true });
  applyTopics(dir);
  assert.ok(!("topic" in JSON.parse(read(dir, "exams/1_MCQ.json")).questions[2]));
});
t("running twice changes nothing; indents kept", () => {
  const dir = makeBlock({ "X-1-MCQ-001": "thyroid" });
  applyTopics(dir); const a = snap(dir); applyTopics(dir);
  assert.deepStrictEqual(snap(dir), a);
  assert.match(a[0], /^\{\n  "id"/); assert.match(a[1], /^\{\n "meta"/); assert.ok(a[0].endsWith("\n")); assert.ok(!a[1].endsWith("\n"));
});
t("unknown topic → throws, nothing written", () => {
  const dir = makeBlock({ "X-1-MCQ-001": "nope" }), before = snap(dir);
  assert.throws(() => applyTopics(dir), (e) => /nope/.test(e.message));
  assert.deepStrictEqual(snap(dir), before);
});
t("question id no longer in the exams → listed as stale, the rest still tagged", () => {
  const dir = makeBlock({ "X-1-MCQ-001": "thyroid", "X-1-MCQ-009": "thyroid" });
  const r = applyTopics(dir);
  assert.deepStrictEqual(r.stale, ["X-1-MCQ-009"]); assert.strictEqual(r.tagged, 1);
  assert.strictEqual(JSON.parse(read(dir, "exams/1_MCQ.json")).questions[0].topic, "thyroid");
});
t("lectures: focus and near are carried into the exam refs", () => {
  const dir = makeBlock({}, { own: true, lectures: { "X-1-MCQ-001": [{ lecture: "L1", pages: [2], focus: "Keratin pearl" }, { lecture: "L1", pages: [3], focus: "x", near: true }] } });
  applyTopics(dir);
  assert.deepStrictEqual(JSON.parse(read(dir, "exams/1_MCQ.json")).questions[0].refs.slice(1), [{ lecture: "L1", pages: [2], focus: "Keratin pearl" }, { lecture: "L1", pages: [3], focus: "x", near: true }]);
});
t("lectures: adds {lecture} refs after the paper refs, once; dropping one from the map removes it", () => {
  const dir = makeBlock({ "X-1-MCQ-001": "thyroid" }, { lectures: { "X-1-MCQ-001": ["L1", "L2"], "X-1-MCQ-002": ["L2"] } });
  applyTopics(dir); const a = snap(dir); applyTopics(dir); assert.deepStrictEqual(snap(dir), a);
  const qs = JSON.parse(read(dir, "exams/1_MCQ.json")).questions;
  assert.deepStrictEqual(qs[0].refs, [{ paper: "MCQ1", pages: [1] }, { lecture: "L1" }, { lecture: "L2" }]);
  assert.deepStrictEqual(qs[1].refs, [{ paper: "MCQ1", pages: [1] }, { lecture: "L2" }]);
  const tj = JSON.parse(read(dir, "topics.json")); delete tj.lectures["X-1-MCQ-002"];
  fs.writeFileSync(path.join(dir, "topics.json"), JSON.stringify(tj));
  applyTopics(dir);
  assert.deepStrictEqual(JSON.parse(read(dir, "exams/1_MCQ.json")).questions[1].refs, [{ paper: "MCQ1", pages: [1] }]);
});
t("lectures: unknown lecture id → throws, nothing written", () => {
  const dir = makeBlock({}, { lectures: { "X-1-MCQ-001": ["L9"] } }), before = snap(dir);
  assert.throws(() => applyTopics(dir), (e) => /L9/.test(e.message));
  assert.deepStrictEqual(snap(dir), before);
});
const P14 = { lecture: "L1", pages: [1, 4] };
const refsOf = (dir, i) => JSON.parse(read(dir, "exams/1_MCQ.json")).questions[i].refs;
t("lectures with pages: written after paper refs, same on a second run", () => {
  const dir = makeBlock({}, { lectures: { "X-1-MCQ-001": [P14, "L2"] } });
  applyTopics(dir); const a = snap(dir); applyTopics(dir);
  assert.deepStrictEqual(snap(dir), a);
  assert.deepStrictEqual(refsOf(dir, 0), [{ paper: "MCQ1", pages: [1] }, P14, { lecture: "L2" }]);
});
t("changed pages replace the old ref of that lecture", () => {
  const dir = makeBlock({}, { lectures: { "X-1-MCQ-001": [P14] } }); applyTopics(dir);
  const f = path.join(dir, "topics.json"), m = JSON.parse(read(dir, "topics.json"));
  m.lectures["X-1-MCQ-001"] = [{ lecture: "L1", pages: [7] }]; fs.writeFileSync(f, JSON.stringify(m));
  applyTopics(dir);
  assert.deepStrictEqual(refsOf(dir, 0), [{ paper: "MCQ1", pages: [1] }, { lecture: "L1", pages: [7] }]);
});
t("refs with pages that are not in the map are left alone (CVS)", () => {
  const dir = makeBlock({}, { lectures: { "X-1-MCQ-001": ["L1", { lecture: "L2", pages: [3] }] } });
  const f = path.join(dir, "exams", "1_MCQ.json"), s = JSON.parse(read(dir, "exams/1_MCQ.json"));
  s.questions[0].refs = [P14]; s.questions[1].refs = [P14]; fs.writeFileSync(f, JSON.stringify(s, null, 1));
  applyTopics(dir);
  assert.deepStrictEqual(refsOf(dir, 0), [P14, { lecture: "L2", pages: [3] }]);
  assert.deepStrictEqual(refsOf(dir, 1), [P14]);
});
t("bad page (past the end, or not a list of numbers) → throws, nothing written", () => {
  for (const pages of [[10], [], [0], "3"]) {
    const dir = makeBlock({}, { lectures: { "X-1-MCQ-001": [{ lecture: "L1", pages }] } }), before = snap(dir);
    assert.throws(() => applyTopics(dir), /X-1-MCQ-001.*L1/); assert.deepStrictEqual(snap(dir), before);
  }
});
t("lecture map id no longer in the exams → listed as stale", () => {
  assert.deepStrictEqual(applyTopics(makeBlock({}, { lectures: { "X-1-MCQ-009": [P14] } })).stale, ["X-1-MCQ-009"]);
});
t("lecture_pages_from_map: dropping a question from the map removes its pages too", () => {
  const dir = makeBlock({}, { own: true, lectures: { "X-1-MCQ-001": [P14, { lecture: "L1", pages: [8] }], "X-1-MCQ-002": [P14] } }); applyTopics(dir);
  assert.deepStrictEqual(refsOf(dir, 0), [{ paper: "MCQ1", pages: [1] }, P14, { lecture: "L1", pages: [8] }]);
  const m = JSON.parse(read(dir, "topics.json")); delete m.lectures["X-1-MCQ-002"];
  fs.writeFileSync(path.join(dir, "topics.json"), JSON.stringify(m)); applyTopics(dir);
  assert.deepStrictEqual(refsOf(dir, 1), [{ paper: "MCQ1", pages: [1] }]);
});
console.log(`\n${pass} ผ่าน`);
