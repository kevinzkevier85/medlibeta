// Typing in an OSPE answer box after the key is shown: text is kept, the score is not changed. KF boxes stay locked. Headless Chrome, own server.
// Usage: node _test/type_after.mjs
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const PORT = 8781, DBG = 9354, BASE = `http://localhost:${PORT}/`;
const sleep = (m) => new Promise((r) => setTimeout(r, m));
const prof = fs.mkdtempSync(path.join(os.tmpdir(), "medlib-after-"));
const server = spawn("python", ["-m", "http.server", String(PORT)], { cwd: ROOT, stdio: "ignore" });
const chrome = spawn("C:/Program Files/Google/Chrome/Application/chrome.exe",
  ["--headless=new", `--remote-debugging-port=${DBG}`, `--user-data-dir=${prof}`, "--window-size=1280,900", "about:blank"], { stdio: "ignore" });
const quit = (code) => { chrome.kill(); server.kill(); process.exit(code); };
setTimeout(() => { console.log("FAIL timeout"); quit(1); }, 60000);

let ws, id = 1; const pend = new Map(), errs = [];
for (let i = 0; i < 50 && !ws; i++) {
  try {
    await fetch(BASE + "version.json");
    const p = (await (await fetch(`http://127.0.0.1:${DBG}/json/list`)).json()).find((t) => t.type === "page");
    if (p) { const w = new WebSocket(p.webSocketDebuggerUrl); await new Promise((r) => { w.onopen = r; }); ws = w; }
  } catch {}
  if (!ws) await sleep(200);
}
ws.onmessage = (e) => {
  const m = JSON.parse(e.data);
  if (m.id && pend.has(m.id)) { pend.get(m.id)(m.result); pend.delete(m.id); }
  else if (m.method === "Runtime.exceptionThrown") errs.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
};
const send = (method, params = {}) => new Promise((r) => { const i = id++; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (x) => (await send("Runtime.evaluate", { expression: x, returnByValue: true, awaitPromise: true })).result.value;
const waitFor = async (x) => { for (let t = 0; t < 8000; t += 100) { if (await ev(x)) return true; await sleep(100); } return false; };
let fail = 0;
const ok = (c, msg) => { if (!c) fail++; console.log(c ? "ok  " : "FAIL", msg); };
const BOX = "document.querySelector('.item textarea')";
// real key events, so a read-only box really stays unchanged
const type = async (s) => { await ev(`(() => { const t = ${BOX}; t.focus(); t.select(); })()`); await send("Input.insertText", { text: s }); };
const verdict = () => ev("document.querySelector('.item .verdict > b').innerText");
const first = () => ev("(() => { const e = document.querySelector('.item .firstans'); return e && !e.hidden ? e.innerText : ''; })()");

await send("Runtime.enable");
await send("Page.navigate", { url: BASE + "#/" });
await waitFor("!!(window.__medlib && window.__medlib.APP.blocks.length)");

for (const [set, key] of [["GI/52_OSPE", "External oblique"], ["END/52_KF", null]]) {
  const [B, S] = set.split("/");
  const item = JSON.parse(fs.readFileSync(path.join(ROOT, "data/blocks", B, "exams", S + ".json"), "utf8")).questions[0].items[0];
  const right = key || (item.accepted || [])[0];
  await ev(`location.hash = '#/set/${set}'`);
  await waitFor(`location.hash.includes('${S}') && !!document.querySelector('[data-z="start"]')`);
  await ev(`document.querySelector('[data-z="start"]').click()`);
  await waitFor(`!!${BOX}`);
  await type("zzz wrong");
  await ev(`document.querySelector('[data-z="check"]').click()`);
  await waitFor("!!document.querySelector('.item .verdict')");
  ok((await verdict()) === "ยังไม่ถูก", `${set}: wrong answer is marked wrong`);
  if (S.endsWith("_KF")) {
    await type(right);
    ok((await ev(`${BOX}.value`)) === "zzz wrong", `${set}: KF box stays locked after the key is shown`);
    continue;
  }
  ok((await first()) === "", `${set}: no "answer when checked" line before typing`);
  await type(right);
  ok((await ev(`${BOX}.value`)) === right, `${set}: can type after the key is shown`);
  ok((await first()).includes("zzz wrong"), `${set}: the checked answer is still shown`);
  await sleep(600);
  await send("Page.reload"); await waitFor(`!!${BOX}`);
  ok((await ev(`${BOX}.value`)) === right, `${set}: typed text is there after reload`);
  ok((await verdict()) === "ยังไม่ถูก", `${set}: score did not change`);
  await type(""); await ev(`document.execCommand('delete')`); await sleep(600);
  await send("Page.reload"); await waitFor(`!!${BOX}`);
  ok((await ev(`${BOX}.value`)) === "", `${set}: a cleared box stays cleared`);
}
// look-back page of a finished round
await ev("location.hash = '#/set/GI/52_OSPE/run/1'"); await waitFor("location.hash.includes('52_OSPE/run') && !!document.querySelector('.item .verdict')");
await ev("(() => { const b = [...document.querySelectorAll('button[data-z]')].find((x) => /finish|submit/.test(x.dataset.z)); if (b) { b.click(); b.click(); } })()"); await sleep(500);
const rid = await ev("(() => { const p = JSON.parse(localStorage.getItem('medlib.progress.v1')); const l = p.rounds['GI/52_OSPE']; const r = l[l.length - 1]; return r.done ? r.id : ''; })()");
ok(!!rid, "round finished");
await ev(`location.hash = '#/set/GI/52_OSPE/rev/${rid}/1'`);
await waitFor(`location.hash.includes('/rev/') && !!document.querySelector('.revhead') && !!${BOX}`);
await type("note in look-back"); await sleep(600);
await send("Page.reload"); await waitFor(`!!${BOX}`);
ok((await ev(`${BOX}.value`)) === "note in look-back", "look-back page: typed text is saved");
ok(errs.length === 0, "no JS errors " + errs.join(" | "));
console.log(fail ? `${fail} failed` : "all passed"); quit(fail ? 1 : 0);
