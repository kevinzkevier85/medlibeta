/*
 * MedLib data rules — the ONE validator for every way data gets in.
 * Used by: the web form (browser), tools/validate.cjs (Node), import tools and the MCP server (Node, next version).
 * Change the format here only; never write a second copy of these rules.
 * Format documentation: docs/FORMAT.md
 */
(function (root) {
  "use strict";
  const SCHEMA_VERSION = 2;
  const STATUSES = ["verified", "corrected", "draft", "disputed"];
  const SOURCES = ["manual", "claude-mcp", "import"];
  const OPTION_KEYS = ["A", "B", "C", "D", "E"];
  const TYPES = ["MCQ", "KF", "OSPE"];
  const PAPER_TYPES = TYPES;
  const PAPER_ROLES = ["exam", "key"];
  const ITEM_FORMATS = ["short", "select"];

  const isStr = (v) => typeof v === "string" && v.trim().length > 0;
  const isPosInt = (v) => Number.isInteger(v) && v > 0;
  const isStrList = (v) => Array.isArray(v) && v.every((x) => typeof x === "string");

  function questionId(block, cohort, n, type) {
    return `${block}-${cohort}-${type || "MCQ"}-${String(n).padStart(3, "0")}`;
  }

  function checkMechanism(m, where, e) {
    if (m === undefined) return;
    if (!Array.isArray(m) || !m.every((x) => isStr(x) || (x && typeof x === "object" && isStr(x.s))))
      e.push(`${where}mechanism ต้องเป็นรายการขั้นตอน (ข้อความ หรือ {s, answer?, note?})`);
  }

  function checkItem(it, i, e) {
    const w = `items[${i}]`;
    if (!it || typeof it !== "object") { e.push(`${w} ต้องเป็น object`); return; }
    if (!isStr(it.id)) e.push(`${w} ต้องมี id`);
    if (!isStr(it.prompt)) e.push(`${w} ต้องมี prompt (คำถามย่อย)`);
    if (!ITEM_FORMATS.includes(it.format)) e.push(`${w}.format ต้องเป็น ${ITEM_FORMATS.join(" / ")}`);
    if (it.format === "select") {
      if (!Array.isArray(it.options) || it.options.length < 2 || !it.options.every((o) => o && isStr(o.key) && isStr(o.text)))
        e.push(`${w}: แบบ select ต้องมี options [{key, text}] อย่างน้อย 2 ตัว`);
      else if (!Array.isArray(it.answer) || !it.answer.length || !it.answer.every((k) => it.options.some((o) => o.key === k)))
        e.push(`${w}: answer ต้องเป็นรายการ key ที่มีอยู่ใน options`);
      if (it.max_answers !== undefined && !isPosInt(it.max_answers)) e.push(`${w}.max_answers ต้องเป็นตัวเลข`);
    }
    if (it.format === "short") {
      if (it.accepted !== undefined && !isStrList(it.accepted)) e.push(`${w}.accepted ต้องเป็นรายการคำตอบที่ยอมรับ`);
      if (it.keywords_all !== undefined && !isStrList(it.keywords_all)) e.push(`${w}.keywords_all ต้องเป็นรายการคำ`);
    }
    if (it.explanation !== undefined && typeof it.explanation !== "string") e.push(`${w}.explanation ต้องเป็นข้อความ`);
    ["image", "image_caption", "key_image", "key_image_caption"].forEach((k) => { if (it[k] !== undefined && !isStr(it[k])) e.push(`${w}.${k} ต้องเป็นข้อความ`); });
    ["image", "key_image"].forEach((k) => { if (typeof it[k] === "string" && /^data:/i.test(it[k])) e.push(`${w}.${k} ต้องเป็นชื่อไฟล์รูปในโฟลเดอร์บล็อก ไม่ใช่ data URL`); });
    checkMechanism(it.mechanism, `${w}.`, e);
  }

  // ctx: { block } — the block object the question belongs to (optional but recommended)
  function validateQuestion(q, ctx) {
    const e = [];
    if (!q || typeof q !== "object") return ["ข้อมูลข้อสอบต้องเป็น object"];
    if (!/^[A-Z0-9]{2,8}$/.test(q.block || "")) e.push("block ต้องเป็นรหัสบล็อกตัวพิมพ์ใหญ่ 2–8 ตัว เช่น END");
    if (!isPosInt(q.cohort)) e.push("cohort (รุ่น) ต้องเป็นตัวเลขมากกว่า 0");
    if (!isPosInt(q.n)) e.push("n (เลขข้อ) ต้องเป็นตัวเลขมากกว่า 0");
    if (!TYPES.includes(q.type)) e.push(`type ต้องเป็น ${TYPES.join(" / ")}`);
    if (isPosInt(q.cohort) && isPosInt(q.n) && q.block && TYPES.includes(q.type) && q.id !== questionId(q.block, q.cohort, q.n, q.type))
      e.push(`id ต้องเป็น ${questionId(q.block, q.cohort, q.n, q.type)}`);

    if (q.type === "MCQ") {
      if (!isStr(q.stem) || q.stem.trim().length < 10) e.push("โจทย์ (stem) ต้องยาวอย่างน้อย 10 ตัวอักษร");
      const opts = q.options && typeof q.options === "object" && !Array.isArray(q.options) ? q.options : null;
      if (!opts) e.push("ต้องมี options เป็น {A: ..., B: ...}");
      else {
        const keys = Object.keys(opts);
        if (keys.length < 2) e.push("ต้องมีตัวเลือกอย่างน้อย 2 ข้อ");
        keys.forEach((k) => {
          if (!OPTION_KEYS.includes(k)) e.push(`ตัวเลือก "${k}" ใช้ไม่ได้ ใช้ได้แค่ A–E`);
          else if (!isStr(opts[k])) e.push(`ตัวเลือก ${k} ว่างอยู่`);
        });
        if (!isStr(q.answer)) e.push("ยังไม่ได้ใส่เฉลย (answer)");
        else if (!(q.answer in opts)) e.push(`เฉลย ${q.answer} ไม่มีอยู่ในตัวเลือก`);
        if (q.ai_answer !== undefined && (!(q.ai_answer in opts) || q.ai_answer === q.answer)) e.push(`ai_answer ต้องเป็นตัวเลือกที่มีและต่างจากเฉลย`);
        if (q.same_side !== undefined && (typeof q.same_side !== "object" || Array.isArray(q.same_side) || !q.ai_answer ||
            Object.values(q.same_side).some((v) => !["source", "ai", "none"].includes(v)))) e.push(`same_side ต้องเป็น {id: "source"|"ai"|"none"} และมี ai_answer`);
        if (q.also_accept !== undefined) {
          if (!Array.isArray(q.also_accept) || !q.also_accept.length) e.push("also_accept ต้องเป็นรายการตัวเลือก เช่น [\"C\"]");
          else q.also_accept.forEach((k) => {
            if (!(k in opts)) e.push(`also_accept มี ${k} ที่ไม่มีในตัวเลือก`);
            else if (k === q.answer) e.push(`also_accept ซ้ำกับเฉลย ${k}`);
          });
        }
        if (q.option_why !== undefined) {
          if (!q.option_why || typeof q.option_why !== "object") e.push("option_why ต้องเป็น {A: เหตุผล, ...}");
          else Object.keys(q.option_why).forEach((k) => { if (!(k in opts)) e.push(`option_why มี ${k} ที่ไม่มีในตัวเลือก`); });
        }
      }
      if (q.source_answer !== undefined && !(q.options && q.source_answer in q.options)) e.push("source_answer ต้องเป็นตัวเลือกที่มีอยู่");
    } else if (TYPES.includes(q.type)) {
      const lead = q.type === "KF" ? q.case || q.stem : q.stem;
      if (!isStr(lead)) e.push(q.type === "KF" ? "KF ต้องมี case (สถานการณ์)" : "OSPE ต้องมี stem (คำอธิบายสถานี)");
      if (!Array.isArray(q.items) || !q.items.length) e.push("ต้องมี items (คำถามย่อย) อย่างน้อย 1 ข้อ");
      else {
        const seen = new Set();
        q.items.forEach((it, i) => { checkItem(it, i, e); if (it && seen.has(it.id)) e.push(`items id ${it.id} ซ้ำ`); if (it) seen.add(it.id); });
      }
    }

    if (!STATUSES.includes(q.answer_status)) e.push(`answer_status ต้องเป็น ${STATUSES.join(" / ")}`);
    ["explanation", "key_concept", "audit_note", "source_answer_note", "image", "image_caption"].forEach((k) => {
      if (q[k] !== undefined && q[k] !== null && typeof q[k] !== "string") e.push(`${k} ต้องเป็นข้อความ`);
    });
    if (typeof q.image === "string" && /^data:/i.test(q.image)) e.push("image ต้องเป็นชื่อไฟล์รูปในโฟลเดอร์บล็อก ไม่ใช่ data URL");
    checkMechanism(q.mechanism, "", e);
    if (q.topic !== undefined) {
      const tl = ctx && ctx.block && Array.isArray(ctx.block.topics) ? ctx.block.topics : null;
      if (!tl) e.push(`topic ${q.topic}: บล็อกนี้ยังไม่มีรายชื่อหัวข้อ (block.json › topics)`);
      else if (!tl.some((x) => x && x.id === q.topic)) e.push(`topic ${q.topic} ไม่อยู่ในรายชื่อหัวข้อของบล็อก`);
    }

    // refs point at a lecture page ({lecture, pages}) or a page of the original exam/key PDF ({paper, pages})
    if (!Array.isArray(q.refs) || q.refs.length === 0) e.push("ต้องระบุหน้าอ้างอิงอย่างน้อย 1 รายการ (refs: lecture หรือ paper)");
    else {
      const blk = ctx && ctx.block;
      const lecs = blk ? new Map(blk.lectures.map((l) => [l.id, l])) : null;
      const paps = blk ? new Map((blk.papers || []).map((p) => [p.id, p])) : null;
      q.refs.forEach((r, i) => {
        const kind = r && isStr(r.lecture) ? "lecture" : r && isStr(r.paper) ? "paper" : null;
        if (!kind) { e.push(`refs[${i}] ต้องมี lecture หรือ paper`); return; }
        const id = r[kind];
        const map = kind === "lecture" ? lecs : paps;
        const doc = map ? map.get(id) : null;
        if (map && !doc) e.push(`refs[${i}]: ไม่มี ${kind} ${id} ในบล็อกนี้`);
        if (kind === "lecture" && r.pages === undefined) { /* "read this lecture" without a page is fine */ }
        else if (!Array.isArray(r.pages) || !r.pages.length || !r.pages.every(isPosInt))
          e.push(`refs[${i}]: pages ต้องเป็นรายการเลขหน้า เช่น [14, 15]`);
        else if (doc && r.pages.some((p) => p > doc.pages)) e.push(`refs[${i}]: ${id} มีแค่ ${doc.pages} หน้า`);
        if (r.hotspot !== undefined && !(r.hotspot && [1, 2, 3].includes(r.hotspot.tier) && Array.isArray(r.hotspot.years)))
          e.push(`refs[${i}].hotspot ต้องเป็น {tier: 1–3, years: [...]}`);
      });
    }
    if (!isStrList(q.tags) || !q.tags.every(isStr)) e.push("tags ต้องเป็นรายการคำ");
    if (!SOURCES.includes(q.source)) e.push(`source ต้องเป็น ${SOURCES.join(" / ")}`);
    return e;
  }

  function checkDocFile(d, w, e) {
    if (d.drive_file_id !== undefined && typeof d.drive_file_id !== "string") e.push(`${w}: drive_file_id ต้องเป็นข้อความ`);
    if (d.file !== undefined && typeof d.file !== "string") e.push(`${w}: file ต้องเป็นข้อความ`);
    if (d.url !== undefined && !/^https:\/\//.test(d.url || "")) e.push(`${w}: url ต้องขึ้นต้นด้วย https://`);
  }

  function validateBlock(b) {
    const e = [];
    if (!b || typeof b !== "object") return ["block.json ต้องเป็น object"];
    if (!/^[A-Z0-9]{2,8}$/.test(b.id || "")) e.push("id ต้องเป็นตัวพิมพ์ใหญ่ 2–8 ตัว");
    if (!isStr(b.name)) e.push("ต้องมี name");
    if (b.color !== undefined && !/^#[0-9a-fA-F]{6}$/.test(b.color || "")) e.push("color ต้องเป็นรหัสสี #RRGGBB");
    if (!Array.isArray(b.lectures)) e.push("lectures ต้องเป็นรายการ");
    else {
      const seen = new Set();
      b.lectures.forEach((l, i) => {
        if (!l || !isStr(l.id)) { e.push(`lectures[${i}] ต้องมี id`); return; }
        if (seen.has(l.id)) e.push(`lecture id ${l.id} ซ้ำ`);
        seen.add(l.id);
        if (!isStr(l.title)) e.push(`${l.id}: ต้องมี title`);
        if (!isPosInt(l.pages)) e.push(`${l.id}: pages ต้องเป็นจำนวนหน้า`);
        checkDocFile(l, l.id, e);
        if (l.page_index !== undefined && !(Array.isArray(l.page_index) && l.page_index.every((p) => p && isPosInt(p.page) && p.page <= l.pages)))
          e.push(`${l.id}: page_index ต้องเป็นรายการ {page, heading, summary, keywords} ที่เลขหน้าไม่เกินจำนวนหน้า`);
      });
    }
    // papers = original exam / answer-key PDFs (not lectures). Optional.
    if (b.papers !== undefined) {
      if (!Array.isArray(b.papers)) e.push("papers ต้องเป็นรายการ");
      else {
        const used = new Set((Array.isArray(b.lectures) ? b.lectures : []).map((l) => l && l.id));
        b.papers.forEach((p, i) => {
          if (!p || !isStr(p.id)) { e.push(`papers[${i}] ต้องมี id`); return; }
          if (used.has(p.id)) e.push(`id ${p.id} ซ้ำ (ใช้ซ้ำกับ lecture หรือ paper อื่น)`);
          used.add(p.id);
          if (!isStr(p.title)) e.push(`${p.id}: ต้องมี title`);
          if (!isPosInt(p.pages)) e.push(`${p.id}: pages ต้องเป็นจำนวนหน้า`);
          if (!isPosInt(p.cohort)) e.push(`${p.id}: cohort ต้องเป็นเลขรุ่น`);
          if (!PAPER_TYPES.includes(p.type)) e.push(`${p.id}: type ต้องเป็น ${PAPER_TYPES.join(" / ")}`);
          if (!PAPER_ROLES.includes(p.role)) e.push(`${p.id}: role ต้องเป็น ${PAPER_ROLES.join(" / ")}`);
          checkDocFile(p, p.id, e);
        });
      }
    }
    // topics = the block's approved topic list; each exam question names one (question.topic). Optional.
    if (b.topics !== undefined) {
      if (!Array.isArray(b.topics)) e.push("topics ต้องเป็นรายการ {id, name}");
      else {
        const ids = new Set();
        b.topics.forEach((x, i) => {
          if (!x || !/^[a-z0-9-]{2,30}$/.test(x.id || "")) { e.push(`topics[${i}]: id ${x && x.id} ต้องเป็นตัวเล็ก a-z 0-9 - (2–30 ตัว)`); return; }
          if (ids.has(x.id)) e.push(`topic id ${x.id} ซ้ำ`);
          ids.add(x.id);
          if (!isStr(x.name)) e.push(`topic ${x.id}: ต้องมี name`);
        });
      }
    }
    if (b.concepts !== undefined && !/^[\w.-]+\.json$/.test(b.concepts || "")) e.push("concepts ต้องเป็นชื่อไฟล์ .json ในโฟลเดอร์บล็อก เช่น concepts.json");
    if (!Array.isArray(b.exam_sets) || !b.exam_sets.every(isStr)) e.push("exam_sets ต้องเป็นรายการชื่อชุดข้อสอบ");
    return e;
  }

  function validateExamSet(set, block) {
    const e = [];
    if (!set || !set.meta || !Array.isArray(set.questions)) return ["ไฟล์ข้อสอบต้องมี meta และ questions"];
    if (!isStr(set.meta.set_id)) e.push("meta.set_id ว่าง");
    if (block && set.meta.block !== block.id) e.push(`meta.block ต้องเป็น ${block.id}`);
    if (set.meta.type !== undefined && !TYPES.includes(set.meta.type)) e.push(`meta.type ต้องเป็น ${TYPES.join(" / ")}`);
    if (set.meta.time_limit_min !== undefined && !(Number(set.meta.time_limit_min) > 0)) e.push("meta.time_limit_min ต้องเป็นจำนวนนาที");
    if (set.guide !== undefined && !(set.guide && Array.isArray(set.guide.lectures))) e.push("guide ต้องมี lectures[]");
    const seen = new Set();
    set.questions.forEach((q) => {
      const id = (q && q.id) || "?";
      if (seen.has(id)) e.push(`${id}: id ซ้ำ`);
      seen.add(id);
      validateQuestion(q, { block }).forEach((m) => e.push(`${id}: ${m}`));
    });
    return e;
  }

  // questions still waiting for a topic (block has topics) — a warning only: failing the set would hide it on the site
  function untagged(set, block) {
    if (!block || !Array.isArray(block.topics) || !block.topics.length || !set || !Array.isArray(set.questions)) return [];
    return set.questions.filter((q) => q && !q.topic).map((q) => q.id);
  }

  // Quality of the MCQ answer explanation (docs/mcq-explain-brief.md). Returns a list of problems; not part of validateQuestion
  // so older blocks keep loading — tools/validate.cjs enforces it for blocks listed in data/explain_gate.json.
  function explainQuality(q) {
    const p = [];
    if (!q || q.type !== "MCQ" || !q.options) return p;
    const ex = (q.explanation || "").trim();
    if (ex.length < 20 || ex.length > 230 || ex.includes("\n")) p.push("explanation ต้องบรรทัดเดียว 20–230 ตัวอักษร");
    const kc = String(q.key_concept || "").split("\n").map((x) => x.replace(/^\s*•\s*/, "").trim()).filter(Boolean);
    if (kc.length < 2 || kc.length > 4) p.push("key_concept ต้อง 2–4 ข้อ");
    if (kc.some((x) => /สรุป\s*:/.test(x))) p.push("key_concept มีบรรทัด 'สรุป:' ที่เติมอัตโนมัติ");
    if (kc.some((x) => ex && x.length > 20 && (ex.includes(x) || x.includes(ex.slice(0, 40))))) p.push("key_concept ซ้ำกับ explanation");
    const ow = q.option_why || {};
    const keys = Object.keys(q.options).filter((k) => q.options[k]);
    const ok = [q.answer].concat(q.also_accept || []);
    keys.forEach((k) => {
      const raw = ow[k];
      if (!raw) { p.push(`option_why ขาด ${k}`); return; }
      const t = String(raw).replace(/^\s*✓\s*/, "").trim();
      const opt = String(q.options[k]).trim();
      if (ok.includes(k) !== /^\s*✓/.test(raw)) p.push(`option_why ${k}: เครื่องหมาย ✓ ไม่ตรงเฉลย`);
      if (ok.includes(k)) return;
      if (/^ไม่ใช่(คำตอบ|ข้อ)/.test(t) || /ไม่ใช่คำตอบที่(ถูกต้อง|ตรง)/.test(t)) p.push(`option_why ${k}: เป็นคำกลาง ๆ ไม่บอกเหตุผล`);
      else {
        const left = t.toLowerCase().split(opt.toLowerCase()).join("").replace(/[\s:→\-–—()·.,]+/g, "");
        if (t.length < 10 || left.length < 5) p.push(`option_why ${k}: ซ้ำชื่อตัวเลือก ไม่บอกว่าผิดเพราะอะไร`);
      }
    });
    return p;
  }

  // concepts.json = shared knowledge cards ("ความรู้รวม"). Questions of one topic point at one card, so the card
  // grows as more questions of that topic are written. Shown in place of key_concept. Format: docs/FORMAT.md
  // knownIds (optional Set of question ids): when given, every id the file names must exist.
  const CARD_ID = /^[a-z0-9-]{2,40}$/;
  function validateConcepts(c, b, knownIds) {
    const e = [];
    if (!c || typeof c !== "object") return ["concepts ต้องเป็น object"];
    const lec = new Map(((b && b.lectures) || []).map((l) => [l.id, l]));
    const checkQ = (list, w) => {
      if (list === undefined) return;
      if (!isStrList(list)) { e.push(`${w}.q ต้องเป็นรายการรหัสข้อ`); return; }
      if (knownIds) list.forEach((id) => { if (!knownIds.has(id)) e.push(`${w}: ไม่มีข้อ ${id}`); });
    };
    if (c.abbr !== undefined) {
      if (!c.abbr || typeof c.abbr !== "object" || Array.isArray(c.abbr)) e.push("abbr ต้องเป็น {ตัวย่อ: คำเต็ม}");
      else Object.entries(c.abbr).forEach(([k, v]) => { if (!/^[A-Za-z0-9][A-Za-z0-9-]{0,11}$/.test(k) || !isStr(v)) e.push(`abbr ${k}: ต้องเป็นตัวย่อ (ตัวอักษร/ตัวเลข) และคำเต็ม`); });
    }
    if (!Array.isArray(c.cards)) return e.concat("cards ต้องเป็นรายการการ์ด");
    const ids = new Set();
    c.cards.forEach((cd, i) => {
      const w = `cards[${i}]`;
      if (!cd || !CARD_ID.test(cd.id || "")) { e.push(`${w}: id ต้องเป็นตัวเล็ก a-z 0-9 - (2–40 ตัว)`); return; }
      if (ids.has(cd.id)) e.push(`การ์ด ${cd.id} ซ้ำ`);
      ids.add(cd.id);
      if (!isStr(cd.title)) e.push(`${cd.id}: ต้องมี title`);
      if (!Array.isArray(cd.sections) || !cd.sections.length) { e.push(`${cd.id}: ต้องมี sections อย่างน้อย 1 หัวข้อ`); return; }
      cd.sections.forEach((s, j) => {
        const ws = `${cd.id}.sections[${j}]`;
        if (!s || !isStr(s.h)) { e.push(`${ws}: ต้องมี h (หัวข้อ)`); return; }
        if (s.lec !== undefined) {
          const L = s.lec && lec.get(s.lec.lecture);
          if (!L) e.push(`${ws}.lec: ไม่มี lecture ${s.lec && s.lec.lecture} ในบล็อก`);
          else if (!Array.isArray(s.lec.pages) || !s.lec.pages.length || !s.lec.pages.every((p) => isPosInt(p) && p <= L.pages)) e.push(`${ws}.lec: pages ต้องเป็นเลขหน้า 1–${L.pages}`);
          if (s.lec && typeof s.lec.complete !== "boolean") e.push(`${ws}.lec: complete ต้องเป็น true (lecture ครบ ตรวจแล้ว) หรือ false`);
          if (s.lec && !isStr(s.lec.note)) e.push(`${ws}.lec: ต้องมี note บอกว่า lecture มีอะไร/ขาดอะไร`);
        }
        if (s.layout !== undefined && s.layout !== "grid") e.push(`${ws}.layout ต้องเป็น grid`);
        if (s.cols !== undefined) {
          if (!isStrList(s.cols) || s.cols.length < 2) e.push(`${ws}.cols ต้องเป็นหัวตารางอย่างน้อย 2 ช่อง`);
          if (!Array.isArray(s.rows) || !s.rows.length) { e.push(`${ws}: ตารางต้องมี rows`); return; }
          s.rows.forEach((r, k) => {
            if (!r || !isStrList(r.c) || r.c.length !== (s.cols || []).length) e.push(`${ws}.rows[${k}].c ต้องมี ${(s.cols || []).length} ช่องเท่าหัวตาราง`);
            checkQ(r && r.q, `${ws}.rows[${k}]`);
          });
          return;
        }
        if (!Array.isArray(s.rows) || !s.rows.length) { e.push(`${ws}: ต้องมี rows`); return; }
        s.rows.forEach((r, k) => {
          if (!r || !isStr(r.k) || !isStr(r.v)) e.push(`${ws}.rows[${k}] ต้องมี k (หัวข้อย่อย) และ v (เนื้อหา)`);
          checkQ(r && r.q, `${ws}.rows[${k}]`);
        });
      });
    });
    if (!c.questions || typeof c.questions !== "object" || Array.isArray(c.questions)) e.push("questions ต้องเป็น {รหัสข้อ: รหัสการ์ด}");
    else Object.entries(c.questions).forEach(([qid, cid]) => {
      if (!ids.has(cid)) e.push(`questions ${qid}: ไม่มีการ์ด ${cid}`);
      if (knownIds && !knownIds.has(qid)) e.push(`questions: ไม่มีข้อ ${qid}`);
    });
    return e;
  }

  const api = { explainQuality, SCHEMA_VERSION, STATUSES, SOURCES, OPTION_KEYS, TYPES, PAPER_TYPES, PAPER_ROLES, ITEM_FORMATS, questionId, validateQuestion, validateBlock, validateExamSet, validateConcepts, untagged };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.MedLibValidate = api;
})(typeof self !== "undefined" ? self : this);
