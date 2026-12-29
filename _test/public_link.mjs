// node _test/public_link.mjs — links attached to reports and contact messages must use site.json › site_url,
// never the host the page was opened from. Real headless Chrome; POST /report is faked, nothing is sent out.
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import assert from "node:assert";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const PORT = 8792, DBG = 9362, BASE = `http://127.0.0.1:${PORT}/`;
const SITE = JSON.parse(fs.readFileSync(path.join(ROOT, "site.json"), "utf8")).site_url;
const sleep = (m) => new Promise((r) => setTimeout(r, m));
const server = spawn(process.platform === "win32" ? "python" : "python3", ["-m", "http.server", String(PORT), "--bind", "127.0.0.1"], { cwd: ROOT, stdio: "ignore" });
const chrome = spawn(process.env.CHROME || "C:/Program Files/Google/Chrome/Application/chrome.exe",
  ["--headless=new", `--remote-debugging-port=${DBG}`, `--user-data-dir=${fs.mkdtempSync(path.join(os.tmpdir(), "medlib-link-"))}`, "about:blank"], { stdio: "ignore" });
process.on("exit", () => { server.kill(); chrome.kill(); });

let ws, id = 1; const pend = new Map(), errs = [];
for (let i = 0; i < 60 && !ws; i++) {
  try { await fetch(BASE + "site.json"); const p = (await (await fetch(`http://127.0.0.1:${DBG}/json/list`)).json()).find((t) => t.type === "page");
    if (p) { ws = new WebSocket(p.webSocketDebuggerUrl); await new Promise((r) => { ws.onopen = r; }); } } catch {}
  if (!ws) await sleep(200);
}
assert.ok(ws, "Chrome did not start");
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id) { pend.get(m.id)(m.result); pend.delete(m.id); } else if (m.method === "Runtime.exceptionThrown") errs.push(m.params.exceptionDetails.text); };
const send = (method, params = {}) => new Promise((r) => { const i = id++; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (x) => { const r = await send("Runtime.evaluate", { expression: x, returnByValue: true, awaitPromise: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || x); return r.result.value; };
const until = async (x) => { for (let i = 0; i < 100; i++) { if (await ev(x)) return; await sleep(100); } throw new Error("timeout: " + x); };
const click = (sel) => ev(`document.querySelector(${JSON.stringify(sel)}).click()`);

await send("Runtime.enable"); await send("Page.enable");
// fake the worker before any page script runs; __down = true makes it fail
await send("Page.addScriptToEvaluateOnNewDocument", { source: `window.__sent = []; { const f = window.fetch; window.fetch = (u, o) => String(u).endsWith("/report") ? (window.__sent.push(JSON.parse(o.body)), window.__down ? Promise.reject(new Error("down")) : Promise.resolve(new Response('{"ok":true,"number":42}', { status: 201 }))) : f(u, o); }` });

let pass = 0;
const t = async (name, fn) => { await fn(); pass++; console.log("✓", name); };
const Q = "#/q/END-52-MCQ-005";
const openQ = async (down) => {
  await send("Page.navigate", { url: "about:blank" }); await sleep(100);
  await send("Page.navigate", { url: BASE + Q });
  await until(`!!(window.__medlib && window.__medlib.APP.blocks.length && document.querySelector(".opt"))`);
  await ev(`window.__down = ${down}`);
};
const report = async () => {
  if (!(await ev(`!!document.querySelector(".report")`))) await click(".opt");
  await until(`!!document.querySelector(".report")`);
  await ev(`document.querySelector(".report").open = true; document.querySelector('[data-rep-cat="stem"]').click(); document.querySelector("[data-rep-reason]").value = "ทดสอบลิงก์"`);
  await click('[data-z="report"]'); await until("window.__sent.length > 0");
};
const contact = async () => {
  await click('.sidecontact'); await until(`!!document.querySelector("#cpanel")`);
  await ev(`document.querySelector("#ctext").value = "ทดสอบลิงก์"; document.querySelector('[data-act="ccat"][data-c="bug"]').click()`);
  await click('[data-act="contactsend"]'); await until("window.__sent.length > 0");
};
const onlyPublic = (s, what) => { assert.ok(s.includes(SITE + "#/"), `${what}: no public link in ${s}`); assert.ok(!s.includes("127.0.0.1"), `${what}: leaks the current host: ${s}`); };

await t("site_url is the public address", async () => { assert.strictEqual(SITE, "https://medlibeta.pages.dev/"); });
await t("report: page sent to the worker is the public link to the same question", async () => { await openQ(false); await report(); assert.ok((await ev("__sent[0].page")).startsWith(SITE + "#/")); onlyPublic(await ev("__sent[0].page"), "report"); });
await t("contact: page sent to the worker is the public link", async () => { await openQ(false); await contact(); onlyPublic(await ev("__sent[0].page"), "contact"); });
await t("report when the worker is down: copied text has the public link, no GitHub link", async () => {
  await openQ(true); await report(); await until(`!!document.querySelector("[data-rep-msg] [data-copy]")`);
  onlyPublic(await ev(`document.querySelector("[data-rep-msg] [data-copy]").dataset.copy`), "copy");
  assert.strictEqual(await ev(`document.querySelectorAll('a[href*="github.com"]').length`), 0);
});
await t("contact when the worker is down: same", async () => {
  await openQ(true); await contact(); await until(`!!document.querySelector("#cpanel [data-copy]")`);
  onlyPublic(await ev(`document.querySelector("#cpanel [data-copy]").dataset.copy`), "copy");
  assert.strictEqual(await ev(`document.querySelectorAll('a[href*="github.com"]').length`), 0);
});
await t("no page errors", async () => { assert.deepStrictEqual(errs, []); });
console.log(`${pass} ผ่าน`);
process.exit(0);
