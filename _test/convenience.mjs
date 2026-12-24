// node _test/convenience.mjs — resume button, swipe between questions, pinch-zoom pictures (phone emulation, Playwright)
import { createRequire } from "node:module";
const { chromium, devices } = createRequire(import.meta.url)("playwright");
import { spawn } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";
import assert from "node:assert";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const PORT = 8773, BASE = `http://localhost:${PORT}/`;
const sleep = (m) => new Promise((r) => setTimeout(r, m));
const server = spawn("python3", ["-m", "http.server", String(PORT)], { cwd: ROOT, stdio: "ignore" });
process.on("exit", () => server.kill());
for (let i = 0; i < 50; i++) { try { await fetch(BASE); break; } catch { await sleep(100); } }

const browser = await chromium.launch();
const ctx = await browser.newContext({ ...devices["iPhone 13"], serviceWorkers: "block" });
const p = await ctx.newPage(); p.setDefaultTimeout(10000);
const errors = []; p.on("pageerror", (e) => errors.push(e.message));
await p.goto(BASE + "#/");
await p.waitForFunction(() => window.__medlib && window.__medlib.APP.blocks.length > 0);
const go = (h) => p.evaluate((x) => { location.hash = x; }, h);
// fire a touch gesture: points = [[x,y],…] per finger for start, then end positions
const touch = (sel, start, end) => p.evaluate(([sel, start, end]) => {
  const el = document.querySelector(sel);
  const mk = (pts) => pts.map(([x, y], i) => new Touch({ identifier: i, target: el, clientX: x, clientY: y }));
  el.dispatchEvent(new TouchEvent("touchstart", { bubbles: true, cancelable: true, touches: mk(start), targetTouches: mk(start), changedTouches: mk(start) }));
  el.dispatchEvent(new TouchEvent("touchmove", { bubbles: true, cancelable: true, touches: mk(end), targetTouches: mk(end), changedTouches: mk(end) }));
  el.dispatchEvent(new TouchEvent("touchend", { bubbles: true, cancelable: true, touches: [], targetTouches: [], changedTouches: mk(end) }));
}, [sel, start, end]);

let pass = 0;
const t = async (name, fn) => { await fn(); pass++; console.log("✓", name); };

await t("no round in progress → no resume button", async () => {
  await p.waitForSelector(".grid"); assert.strictEqual(await p.$("#resume"), null);
});
await t("swipe left → next question; swipe right → back; vertical swipe does nothing", async () => {
  await go("#/set/END/52_MCQ"); await p.click('input[name="mode"][value="practice"]'); await p.click('[data-z="start"]');
  await p.waitForSelector(".qcard");
  await touch(".qcard", [[300, 400]], [[120, 410]]); await p.waitForFunction(() => location.hash.endsWith("/run/2"));
  await touch(".qcard", [[300, 400]], [[120, 410]]); await p.waitForFunction(() => location.hash.endsWith("/run/3"));
  await touch(".qcard", [[100, 400]], [[300, 395]]); await p.waitForFunction(() => location.hash.endsWith("/run/2"));
  await touch(".qcard", [[200, 600]], [[230, 200]]); await sleep(300);
  assert.ok((await p.evaluate(() => location.hash)).endsWith("/run/2"));
});
await t("home: ทำต่อจากล่าสุด goes back to the question you were on", async () => {
  await go("#/"); await p.waitForSelector("#resume");
  assert.match(await p.textContent("#resumebar"), /ทำต่อจากล่าสุด/);
  assert.match(await p.textContent("#resumebar"), /52/);
  await p.click("#resume"); await p.waitForFunction(() => location.hash.endsWith("/run/2"));
});
await t("zoomed picture: two-finger pinch scales it, closing resets", async () => {
  await go("#/q/END-51-MCQ-001"); await p.waitForSelector("img[data-zoom]");
  await p.click("img[data-zoom]"); await p.waitForSelector("img.zoom");
  await touch("img.zoom", [[150, 400], [250, 400]], [[100, 400], [300, 400]]);
  const tf = await p.evaluate(() => document.querySelector("img.zoom").style.transform);
  assert.match(tf, /scale\((1\.[5-9]|2)/, tf);
  await p.evaluate(() => document.querySelector("img.zoom").click());
  assert.strictEqual(await p.evaluate(() => document.querySelector("img[data-zoom]").style.transform), "");
});
// a tap = touchstart + touchend at one point; returns false when the page blocked it (then no click would follow on a phone)
const tap = (sel) => p.evaluate((sel) => {
  const el = document.querySelector(sel), pt = [new Touch({ identifier: 0, target: el, clientX: 200, clientY: 400 })];
  el.dispatchEvent(new TouchEvent("touchstart", { bubbles: true, cancelable: true, touches: pt, targetTouches: pt, changedTouches: pt }));
  return el.dispatchEvent(new TouchEvent("touchend", { bubbles: true, cancelable: true, touches: [], targetTouches: [], changedTouches: pt }));
}, sel);
await t("after a pinch, a plain tap still closes the picture", async () => {
  await go("#/q/END-51-MCQ-001"); await p.waitForSelector("img[data-zoom]");
  await p.click("img[data-zoom]"); await p.waitForSelector("img.zoom");
  await touch("img.zoom", [[150, 400], [250, 400]], [[100, 400], [300, 400]]);
  assert.strictEqual(await tap("img.zoom"), true, "tap not blocked");
});
await t("leaving the page while zoomed: the next picture starts fresh", async () => {
  await go("#/q/END-50-MCQ-001"); await p.waitForSelector("img[data-zoom]");
  await p.click("img[data-zoom]"); await p.waitForSelector("img.zoom");
  assert.strictEqual(await p.evaluate(() => document.querySelector("img.zoom").style.transform), "");
  assert.strictEqual(await tap("img.zoom"), true);
});
await t("zoomed picture: a click outside closes it and does not press what is under it; Esc closes too", async () => {
  await go("#/q/END-51-MCQ-001"); await p.waitForSelector("img[data-zoom]");
  await p.waitForFunction(() => !document.querySelector("img.zoom"));
  const spot = async () => p.evaluate(() => {   // an answer button under the dark area
    const r = document.querySelector("img.zoom").getBoundingClientRect();
    for (const b of document.querySelectorAll(".opts button")) {
      const q = b.getBoundingClientRect(), x = q.left + q.width / 2, y = q.top + q.height / 2;
      if (y > 0 && y < innerHeight && (y < r.top - 5 || y > r.bottom + 5)) return { x, y };
    }
    return { x: 5, y: 5 };
  });
  const before = await p.evaluate(() => document.querySelector(".opts").outerHTML);
  await p.click("img[data-zoom]"); await p.waitForSelector("img.zoom");
  const s = await spot(); await p.touchscreen.tap(s.x, s.y);
  await p.waitForFunction(() => !document.querySelector("img.zoom"));
  assert.strictEqual(await p.evaluate(() => document.querySelector(".opts").outerHTML), before, "answer under the dark area was pressed");
  await p.click("img[data-zoom]"); await p.waitForSelector("img.zoom"); await p.keyboard.press("Escape");
  assert.strictEqual(await p.locator("img.zoom").count(), 0);
});
await t("two unfinished rounds of one set (after a sync): resume goes where the set page goes", async () => {
  const qids = Array.from({ length: 10 }, (_, i) => `END-52-MCQ-${String(i + 1).padStart(3, "0")}`);
  const mk = (id, idx, at) => ({ id, kind: "full", mode: "practice", qids, ans: {}, chk: {}, ov: {}, choiceOrder: {}, idx, started: at - 1000, at, elapsed: 0, done: false });
  const prog = { rounds: { "END/52_MCQ": [mk("a", 5, Date.now()), mk("b", 2, Date.now() - 60000)] }, marks: {}, read: {}, mixes: {}, prefs: {} };
  const c2 = await browser.newContext({ serviceWorkers: "block" });
  await c2.addInitScript((x) => localStorage.setItem("medlib.progress.v1", x), JSON.stringify(prog));
  const q = await c2.newPage(); q.setDefaultTimeout(10000);
  await q.goto(BASE + "#/"); await q.waitForSelector("#resume");
  assert.match(await q.textContent("#resume"), /ข้อ 3\//);
  assert.match(await q.getAttribute("#resume", "href"), /\/run\/3$/);
  await c2.close();
});
await t("no page errors", async () => assert.deepStrictEqual(errors, []));
await browser.close(); server.kill();
console.log(`\n${pass} ผ่าน`);
