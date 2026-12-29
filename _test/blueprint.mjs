// node _test/blueprint.mjs — the #/blueprint/<block> page, in headless Chromium (Playwright).
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
import { spawn } from "node:child_process";
import path from "node:path";
import fs from "node:fs";
import { fileURLToPath } from "node:url";
import assert from "node:assert";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const PORT = 8773, BASE = `http://localhost:${PORT}/`;
const sleep = (m) => new Promise((r) => setTimeout(r, m));
const server = spawn("python3", ["-m", "http.server", String(PORT)], { cwd: ROOT, stdio: "ignore" });
process.on("exit", () => server.kill());
for (let i = 0; i < 50; i++) { try { await fetch(BASE); break; } catch { await sleep(100); } }

const block = JSON.parse(fs.readFileSync(path.join(ROOT, "data/blocks/GI/block.json"), "utf8"));
const set51 = JSON.parse(fs.readFileSync(path.join(ROOT, "data/blocks/GI/exams/51_MCQ.json"), "utf8"));
const n51L6 = set51.questions.filter((q) => (q.refs || []).some((r) => r.lecture === "L6")).length;
assert.ok(n51L6 > 0, "fixture: 51 MCQ has L6 questions");

const browser = await chromium.launch();
let pass = 0;
const t = async (name, fn) => { await fn(); pass++; console.log("✓", name); };
async function page(user, width = 1100) {
  const ctx = await browser.newContext({ serviceWorkers: "block", viewport: { width, height: 900 } });
  if (user) await ctx.addInitScript((u) => localStorage.setItem("medlib.user.v1", u), JSON.stringify(user));
  const p = await ctx.newPage(); p.setDefaultTimeout(10000);
  const errors = []; p.on("pageerror", (e) => errors.push(e.message));
  await p.goto(BASE + "#/");
  await p.waitForFunction(() => window.__medlib && window.__medlib.APP.blocks.length > 0 && !window.__medlib.APP.loading);
  p.go = async (h) => { await p.evaluate((x) => { location.hash = x; }, h); await sleep(300); };
  p.errors = errors;
  return p;
}
const cell = (p, lec, col) => p.evaluate(([l, c]) => {
  const tbl = document.querySelector("table.blueprint"); if (!tbl) return null;
  const heads = [...tbl.querySelectorAll("thead th")].map((x) => x.textContent.trim());
  const row = [...tbl.querySelectorAll("tbody tr")].find((r) => r.dataset.l === l); if (!row) return undefined;
  const i = heads.indexOf(c); return i < 0 ? undefined : row.children[i].textContent.trim();
}, [lec, col]);

await t("GI: one row per lecture, column 51 of L6 = count from the exam file", async () => {
  const p = await page();
  await p.go("#/blueprint/GI");
  const rows = await p.$$eval("table.blueprint tbody tr", (x) => x.length);
  assert.strictEqual(rows, block.lectures.length);
  assert.strictEqual(await cell(p, "L6", "51"), String(n51L6));
  assert.strictEqual(await cell(p, "L6", "ปีนี้ (spec)"), "6");
  const h = await p.$eval("table.blueprint tbody tr", (r) => r.getBoundingClientRect().height);
  assert.ok(h < 120, `row height ${h}px`);
  assert.doesNotMatch(await p.$eval("tr[data-l='L6'] td", (x) => x.textContent), /^L6 L6/);
  assert.deepStrictEqual(p.errors, []);
});

await t("ฝึก opens a practice set of that lecture", async () => {
  const p = await page();
  await p.go("#/blueprint/GI");
  await p.click("table.blueprint tbody tr[data-l='L6'] [data-z='mixlec']");
  await p.waitForFunction(() => location.hash.startsWith("#/set/"));
});

await t("ฝึก on a tab: only that exam type, as many questions as the รวม column", async () => {
  const p = await page();
  await p.go("#/blueprint/GI/OSPE");
  const total = Number(await cell(p, "L6", "รวม"));
  assert.ok(total > 0, "fixture: OSPE has L6 questions");
  await p.click("table.blueprint tbody tr[data-l='L6'] [data-z='mixlec']");
  await p.waitForFunction(() => location.hash.startsWith("#/set/"));
  const ids = await p.evaluate(() => Object.values(window.__medlib.PROG.mixes).pop().qids);
  assert.strictEqual(ids.length, total);
  assert.ok(ids.every((x) => x.includes("-OSPE-")), "only OSPE questions");
});

await t("KF tab: spec shows KF counts, cohorts with no lecture tags have no column of zeros", async () => {
  const p = await page();
  await p.go("#/blueprint/GI/KF");
  assert.strictEqual(await cell(p, "L6", "ปีนี้ (spec)"), "9");
  assert.strictEqual(await cell(p, "L6", "52"), undefined);
});

await t("set 51_MCQ switched off → column 51 gone", async () => {
  const p = await page({ settings: { hiddenSets: ["GI/51_MCQ"] }, questions: [] });
  await p.go("#/blueprint/GI");
  assert.strictEqual(await cell(p, "L6", "51"), undefined);
  assert.notStrictEqual(await cell(p, "L6", "50"), undefined);
});

await t("block with no lectures → message, no table", async () => {
  const p = await page();
  const bid = await p.evaluate(() => window.__medlib.APP.blocks.find((b) => !b.lectures.length).id);
  await p.go(`#/blueprint/${bid}`);
  assert.strictEqual(await p.$("table.blueprint"), null);
  assert.match(await p.textContent("#main, main"), /ยังไม่มีข้อมูล lecture/);
});

await t("type with no lecture tags and no spec → message instead of a table of zeros", async () => {
  const p = await page();
  await p.go("#/blueprint/END/OSPE");
  assert.strictEqual(await p.$("table.blueprint"), null);
  assert.match(await p.textContent("#main, main"), /OSPE ของบล็อกนี้ยังไม่ระบุ lecture/);
  assert.ok(await p.$("a[href='#/blueprint/END/MCQ']"), "tabs still there");
});

await t("390 px: page does not scroll sideways", async () => {
  const p = await page(null, 390);
  await p.go("#/blueprint/GI");
  const over = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  assert.ok(over <= 1, `overflow ${over}px`);
});

await t("block page links to the blueprint", async () => {
  const p = await page();
  await p.go("#/b/GI");
  assert.ok(await p.$("a[href='#/blueprint/GI']"));
});

console.log(`\n${pass} ผ่าน`);
await browser.close(); server.kill(); process.exit(0);
