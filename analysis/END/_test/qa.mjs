// QA for every quiz in Output/quiz/ (+ map pages if present): JS errors, question count,
// guidereader content, lecture links resolve to real PDF pages, no horizontal scroll at phone width.
// Usage: node _test/qa.mjs     (needs Chrome at the default Windows path)
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const sleep = (m) => new Promise((r) => setTimeout(r, m));
const prof = path.join(ROOT, '_test', 'chrome-qa');
fs.rmSync(prof, { recursive: true, force: true });
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',
  ['--headless=new', '--remote-debugging-port=9348', `--user-data-dir=${prof}`, '--allow-file-access-from-files', '--window-size=420,860', 'about:blank'], { stdio: 'ignore' });
let ws, id = 1; const pend = new Map(); let errs = [];
for (let i = 0; i < 50 && !ws; i++) {
  try {
    const p = (await (await fetch('http://127.0.0.1:9348/json/list')).json()).find((t) => t.type === 'page');
    if (p) { ws = new WebSocket(p.webSocketDebuggerUrl); await new Promise((r) => { ws.onopen = r; }); }
  } catch {}
  await sleep(200);
}
ws.onmessage = (e) => {
  const m = JSON.parse(e.data);
  if (m.id && pend.has(m.id)) { pend.get(m.id)(m.result); pend.delete(m.id); }
  else if (m.method === 'Runtime.exceptionThrown') errs.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
};
const send = (method, params = {}) => new Promise((r) => { const i = id++; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expr) => (await send('Runtime.evaluate', { expression: expr, returnByValue: true })).result.value;
await send('Runtime.enable');

const lec = JSON.parse(fs.readFileSync(path.join(ROOT, 'Output/data/lectures.json'), 'utf8')).lectures;
const pages = Object.fromEntries(lec.map((l) => [l.file, l.page_count]));
let pass = 0, fail = 0;
const ok = (c, msg) => { if (c) pass++; else { fail++; console.log('FAIL', msg); } };

// hub + linkbook pages: no JS error, no horizontal scroll, every lecture link points to a real page
for (const f of ['index.html', 'map_MCQ.html', 'whatif.html'].filter((f) => fs.existsSync(path.join(ROOT, 'Output/quiz', f)))) {
  errs = [];
  await send('Page.navigate', { url: pathToFileURL(path.join(ROOT, 'Output/quiz', f)).href });
  await sleep(1200);
  ok(errs.length === 0, `${f}: JS errors ${errs.join(' | ')}`);
  ok(await ev('document.documentElement.scrollWidth <= window.innerWidth + 1'), `${f}: horizontal scroll`);
  const ll = await ev(`[...document.querySelectorAll('a[href*=".pdf"]')].map(a => decodeURIComponent(a.getAttribute('href')))`) || [];
  const badl = ll.filter((h) => { const m = h.match(/([^/]+\.pdf)#page=(\d+)$/); return !m || !(m[1] in pages) || +m[2] > pages[m[1]]; });
  ok(badl.length === 0, `${f}: bad lecture links ${badl.slice(0, 3)}`);
  console.log(`${f}: ${ll.length} lecture links`);
}

const files = fs.readdirSync(path.join(ROOT, 'Output/quiz')).filter((f) => /^quiz_.+\.html$/.test(f));
for (const f of files) {
  errs = [];
  const set = f.replace(/^quiz_|\.html$/g, '');
  const exam = JSON.parse(fs.readFileSync(path.join(ROOT, `Output/data/exam_${set}.json`), 'utf8'));
  await send('Page.navigate', { url: pathToFileURL(path.join(ROOT, 'Output/quiz', f)).href });
  await sleep(1500);
  ok(errs.length === 0, `${f}: JS errors ${errs.join(' | ')}`);
  ok(await ev('Object.keys(__quiz.QMAP).length') === exam.questions.length, `${f}: question count`);
  ok(await ev('document.documentElement.scrollWidth <= window.innerWidth + 1'), `${f}: horizontal scroll`);
  const guide = await ev(`(document.querySelector('[data-tab="guide"]').click(), document.querySelector('#tab-guide').innerText.length)`);
  ok(guide > 2000, `${f}: guidereader looks empty (${guide} chars)`);
  const links = await ev(`[...document.querySelectorAll('a[href*=".pdf"]')].map(a => decodeURIComponent(a.getAttribute('href')))`) || [];
  let bad = 0;
  for (const h of links) {
    const m = h.match(/([^/]+\.pdf)(?:#page=(\d+))?$/);  // whole-lecture links have no #page
    if (!m || !(m[1] in pages) || (m[2] && +m[2] > pages[m[1]]) || !fs.existsSync(path.join(ROOT, '../../data/blocks/END/pdf', m[1]))) { bad++; console.log('  bad link', h); }
  }
  ok(links.length > 0 && bad === 0, `${f}: ${bad}/${links.length} bad lecture links`);
  console.log(`${f}: ${exam.questions.length} q, ${links.length} pdf links checked`);
}
console.log(`pass ${pass} / fail ${fail}`);
chrome.kill();
process.exit(fail ? 1 : 0);
