// The "OSPEแบบใด" page: every picture exists and every lecture page is inside the lecture. Run: node _test/ospe_drill.test.cjs
const fs = require("fs"), path = require("path"), vm = require("vm"), assert = require("assert");
const gi = path.join(__dirname, "../data/blocks/GI"), dir = path.join(gi, "ospe-drill");
const { DATA, IMGS, PAT, LES } = vm.runInNewContext(fs.readFileSync(path.join(dir, "data.js"), "utf8") + "\n;({ DATA, IMGS, PAT, LES })");
const block = JSON.parse(fs.readFileSync(path.join(gi, "block.json"), "utf8"));
const pages = Object.fromEntries(block.lectures.map((l) => [l.id, l.pages]));
let n = 0;
const t = (name, fn) => { fn(); n++; console.log("ok -", name); };

t("every picture file exists, none is left over", () => {
  IMGS.forEach((im) => assert(fs.existsSync(path.join(dir, im.src)), im.src));
  const used = new Set(IMGS.map((im) => im.src));
  fs.readdirSync(path.join(dir, "img")).forEach((f) => assert(used.has("img/" + f), "not used: " + f));
});
t("picture numbers point at a picture", () => {
  const ids = [...DATA.map((s) => s.im), ...PAT.topics.flatMap((p) => p.imgs.map((x) => x[0])),
    ...LES.list.flatMap((l) => [...l.views.map((v) => v.im), ...l.exam.map((x) => x.im).filter((x) => x !== null)])];
  ids.forEach((i) => assert(IMGS[i], "no picture " + i));
});
t("lecture refs: known lecture, page inside it", () => {
  const refs = [...DATA.flatMap((s) => s.items.flatMap((i) => i.ref)), ...PAT.topics.flatMap((p) => p.rows.flatMap((r) => r.r.map((x) => [x.split(":")[0], +x.split(":")[1]]))),
    ...LES.list.flatMap((l) => l.views.flatMap((v) => [...v.src.matchAll(/(L\d+[AB]?) หน้า (\d+)/g)].map((m) => [m[1], +m[2]])))];
  assert(refs.length > 300, "refs found: " + refs.length);
  refs.forEach(([l, p]) => assert(pages[l] && p >= 1 && p <= pages[l], `${l} หน้า ${p}`));
});
t("past questions behind each row exist in the exam files", () => {
  const ids = new Set(fs.readdirSync(path.join(gi, "exams")).filter((f) => f.endsWith(".json"))
    .flatMap((f) => (JSON.parse(fs.readFileSync(path.join(gi, "exams", f), "utf8")).questions || []).map((q) => q.id)));
  const all = Object.values(PAT.items);
  assert(all.length > 300, "questions found: " + all.length);
  all.forEach((x) => assert(ids.has(x[0]), "no question " + x[0]));
  PAT.topics.forEach((p) => p.rows.forEach((r) => (r.it || []).forEach((k) => assert(PAT.items[k], `${p.id}: ${k}`))));
});
console.log(`${n} passed`);
