#!/usr/bin/env node
// Writes topic tags from data/blocks/<B>/topics.json into the block's generated files:
//   block.json › topics            = topics.json › topics   ([{id, name}])
//   exams/*.json › questions[].topic = topics.json › questions[<question id>]
// Exam files are generated (auditor/tools/build_outputs.py, tools/import_cvs.cjs) and both call this
// at the end, so tags survive a rebuild. Edit topics.json, never the exam files.
// Run:  node tools/apply_topics.cjs [BLOCK …]      (no block = every block that has topics.json)
"use strict";
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const readJSON = (f) => JSON.parse(fs.readFileSync(f, "utf8"));
// keep each file's own style: indent width and whether it ends with a newline
function writeLike(file, original, data) {
  const m = original.match(/^\{\r?\n( +)/);
  const out = JSON.stringify(data, null, m ? m[1].length : 2) + (original.endsWith("\n") ? "\n" : "");
  if (out !== original) fs.writeFileSync(file, out);
}
// put topic right after type, so it reads next to the question's identity
function withTopic(q, topic) {
  const out = {};
  for (const [k, v] of Object.entries(q)) {
    if (k === "topic") continue;
    out[k] = v;
    if (k === "type" && topic) out.topic = topic;
  }
  if (topic && !("topic" in out)) out.topic = topic;
  return out;
}

// topics.json › lectures[<question id>] = list of "L06" (read this lecture) or {"lecture":"L06","pages":[14,17],"focus":"words on the page","near":true}
const lecList = (ls) => (Array.isArray(ls) ? ls : ls ? [ls] : []).map((l) => (typeof l === "string" ? { lecture: l } : l));
// Lecture refs written after the paper refs. Refs without pages always come from the map. Refs with pages that are already
// in the exam file are kept (CVS has its own) unless the map gives pages for that lecture, or `own` says all of them come from the map.
function withLectures(q, ls, own) {
  if (!Array.isArray(q.refs)) return q;
  const list = lecList(ls), paged = new Set(list.filter((l) => l.pages).map((l) => l.lecture));
  const keep = q.refs.filter((r) => !(r && r.lecture && (own || r.pages === undefined || paged.has(r.lecture))));
  const seen = new Set(), add = [];
  for (const l of list) {
    const key = JSON.stringify([l.lecture, l.pages]);
    if (seen.has(key) || (!l.pages && (paged.has(l.lecture) || keep.some((r) => r && r.lecture === l.lecture)))) continue;
    seen.add(key); add.push({ lecture: l.lecture, ...(l.pages ? { pages: l.pages } : {}), ...(l.focus ? { focus: l.focus } : {}), ...(l.near ? { near: true } : {}) });
  }
  return { ...q, refs: [...keep, ...add] };
}

function applyTopics(blockDir) {
  const map = readJSON(path.join(blockDir, "topics.json"));
  const ids = new Set((map.topics || []).map((x) => x.id));
  const blockFile = path.join(blockDir, "block.json"), blockRaw = fs.readFileSync(blockFile, "utf8"), block = JSON.parse(blockRaw);
  const files = (block.exam_sets || []).map((s) => path.join(blockDir, "exams", `${s}.json`)).filter((f) => fs.existsSync(f));
  const raws = files.map((f) => fs.readFileSync(f, "utf8")), sets = raws.map((r) => JSON.parse(r));
  // check everything before writing anything
  const seen = new Set(sets.flatMap((s) => s.questions.map((q) => q.id)));
  const lecs = new Map((block.lectures || []).map((l) => [l.id, l])), lecMap = map.lectures || {};
  const bad = [
    ...Object.entries(map.questions || {}).filter(([, tp]) => !ids.has(tp)).map(([qid, tp]) => `${qid}: ไม่มีหัวข้อ ${tp} ในรายชื่อ`),
    ...Object.entries(lecMap).flatMap(([qid, ls]) => lecList(ls).flatMap(({ lecture, pages }) => {
      const doc = lecs.get(lecture);
      if (!doc) return [`${qid}: ไม่มี lecture ${lecture} ในบล็อก`];
      if (pages === undefined) return [];
      const ok = Array.isArray(pages) && pages.length && pages.every((p) => Number.isInteger(p) && p > 0 && p <= doc.pages);
      return ok ? [] : [`${qid}: ${lecture} เลขหน้า ${JSON.stringify(pages)} ใช้ไม่ได้ (มี ${doc.pages} หน้า)`];
    })),
  ];
  if (bad.length) throw new Error(`topics.json ของ ${block.id} ผิด:\n  ${bad.join("\n  ")}`);
  // a question removed from the exams but still in topics.json: skip it (warn), never block the rebuild
  const stale = [...new Set([...Object.keys(map.questions || {}), ...Object.keys(lecMap)])].filter((qid) => !seen.has(qid));

  let tagged = 0; const untagged = [];
  sets.forEach((s, i) => {
    s.questions = s.questions.map((q) => {
      const tp = (map.questions || {})[q.id];
      if (tp) tagged++; else untagged.push(q.id);
      return withLectures(withTopic(q, tp), lecMap[q.id], map.lecture_pages_from_map);
    });
    writeLike(files[i], raws[i], s);
  });
  const nb = {};
  for (const [k, v] of Object.entries(block)) { if (k !== "topics") nb[k] = v; if (k === "exam_sets") nb.topics = map.topics; }
  if (!("topics" in nb)) nb.topics = map.topics;
  writeLike(blockFile, blockRaw, nb);
  return { tagged, untagged, stale };
}

if (require.main === module) {
  const base = path.join(ROOT, "data", "blocks");
  const want = process.argv.slice(2).map((b) => b.toUpperCase());
  const blocks = want.length ? want : fs.readdirSync(base).filter((b) => fs.existsSync(path.join(base, b, "topics.json")));
  let fail = false;
  for (const b of blocks) {
    const dir = path.join(base, b);
    if (!fs.existsSync(path.join(dir, "topics.json"))) { console.log(`${b}: ไม่มี topics.json ข้าม`); continue; }
    try {
      const r = applyTopics(dir);
      console.log(`${b}: ติดหัวข้อ ${r.tagged} ข้อ · ยังไม่มีหัวข้อ ${r.untagged.length} ข้อ${r.untagged.length ? ` (${r.untagged.slice(0, 5).join(", ")}${r.untagged.length > 5 ? " …" : ""})` : ""}`);
      if (r.stale.length) console.log(`⚠ ${b}: topics.json มีข้อที่ไม่อยู่ในไฟล์ข้อสอบแล้ว ${r.stale.length} ข้อ (${r.stale.slice(0, 5).join(", ")}) ลบออกจาก topics.json ได้`);
    } catch (e) { console.log(`✗ ${e.message}`); fail = true; }
  }
  process.exit(fail ? 1 : 0);
}
module.exports = { applyTopics };
