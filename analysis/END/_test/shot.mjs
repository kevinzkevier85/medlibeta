// Screenshot a page: node _test/shot.mjs <relative html path> <out.png> [width] [height] [scrollToSelector]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [rel, out, w = 430, h = 900, sel = ''] = process.argv.slice(2);
const sleep = (m) => new Promise((r) => setTimeout(r, m));
const prof = path.join(ROOT, '_test', 'chrome-shot'); fs.rmSync(prof, { recursive: true, force: true });
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--remote-debugging-port=9349', `--user-data-dir=${prof}`, `--window-size=${w},${h}`, 'about:blank'], { stdio: 'ignore' });
let ws, id = 1; const pend = new Map();
for (let i = 0; i < 50 && !ws; i++) { try { const p = (await (await fetch('http://127.0.0.1:9349/json/list')).json()).find((t) => t.type === 'page'); if (p) { ws = new WebSocket(p.webSocketDebuggerUrl); await new Promise((r) => { ws.onopen = r; }); } } catch {} await sleep(200); }
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m.result); pend.delete(m.id); } };
const send = (method, params = {}) => new Promise((r) => { const i = id++; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send('Page.navigate', { url: pathToFileURL(path.join(ROOT, rel)).href }); await sleep(1200);
if (sel) { await send('Runtime.evaluate', { expression: `document.querySelector(${JSON.stringify(sel)}).scrollIntoView()` }); await sleep(300); }
const r = await send('Page.captureScreenshot', { format: 'png' });
fs.writeFileSync(path.join(ROOT, out), Buffer.from(r.data, 'base64')); chrome.kill(); console.log('saved', out);
