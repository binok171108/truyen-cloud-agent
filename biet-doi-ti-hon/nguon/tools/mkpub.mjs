// The two deliverable copies of the whole book, made from the same sources (models packed by tools/pack.mjs, nothing lost):
//   node tools/mkpub.mjs OUT         preview copy for the web page host: packs as .json (the host serves no binary models), PlayCanvas from jsdelivr
//   node tools/mkpub.mjs OUT game    game copy: packs as .bin, PlayCanvas from ../vendor, nothing else differs
// Only chapters marked ready in book-index.json are copied. Sources, tests and pictures of the making stay out.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import { makePack } from './pack.mjs';
const O = path.resolve(process.argv[2]), GAME = process.argv[3] === 'game', EXT = GAME ? '.bin' : '.json';
fs.rmSync(O, { recursive: true, force: true }); const idx = JSON.parse(fs.readFileSync('book-index.json')), W = (f, d) => { fs.mkdirSync(path.dirname(`${O}/${f}`), { recursive: true }); fs.writeFileSync(`${O}/${f}`, d); };
const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(`${d}/${e.name}`) : [`${d}/${e.name}`]));
const ready = idx.chapters.filter((c) => c.ready); let files = ['index.html', 'book-index.json', 'tts/available.json', ...(GAME ? ['tts/manifest.json', 'tts/tts-lines.csv', 'tts/cap-nhat-tieng.mjs', 'README-TICH-HOP.md', 'DA-SUA-SO-VOI-BAN-CU.md'].filter((f) => fs.existsSync(f)) : []), ...walk('shared'), ...walk('engine'), ...(GAME ? walk('vendor') : [])];
for (const c of ready) files.push(...walk(c.dir).filter((f) => !/\/(src|qa[^/]*|docs|_raw|tools|audio)\//.test(f) && !/\.(md|png|jpg|py|zip|log|blend)$/.test(f) && (GAME || !/tts-lines/.test(f))));
if (!GAME) files = files.filter((f) => f !== 'engine/prop-textures.js');   // nothing loads it, and the page host takes 512 files at most
files = files.filter((f) => (/\.(html|js|css|json|glb|webp|woff2)$/.test(f) || (GAME && /^(tts\/tts-lines\.csv|tts\/cap-nhat-tieng\.mjs|[A-Z-]+\.md)$/.test(f))) && !/shared\/fonts\/.*800/.test(f));
const B64 = (f) => fs.readFileSync(f).toString('base64'), kb = (l) => Math.round(l.reduce((a, f) => a + fs.statSync(f).size, 0) / 1024);
// a chapter's copy of a shared figure or prop points at the shared one, so it is stored and loaded once
const glb = files.filter((f) => f.endsWith('.glb')), sum = new Map(), home = {}; for (const f of [...glb.filter((x) => x.startsWith('shared/')), ...glb.filter((x) => !x.startsWith('shared/'))]) { const h = crypto.createHash('md5').update(fs.readFileSync(f)).digest('hex'); const k = sum.has(h) || /^(shared|ch01|ch02)\//.test(f) ? h : h + f.split('/')[0]; if (!sum.has(k)) sum.set(k, f); home[f] = sum.get(k); }
const users = {}; for (const f of glb) (users[home[f]] ||= new Set()).add(f.split('/')[0]);
// tachBan: a shared figure or prop that most chapters show stays in shared/pack; each of the others gets a small pack of its own, and a chapter fetches at the start only those it shows
const show = {}, dem = {}; Object.assign(globalThis, { innerWidth: 844, innerHeight: 390 }); const { setup: SETUP } = await import(path.resolve('shared/setup.js'));
for (const c of ready) {
  const { CHAPTER_SCRIPT: S } = await import(path.resolve(c.dir, 'chapter-script.js')), LOI = fs.existsSync(`${c.dir}/loi.js`) ? Object.values(await import(path.resolve(c.dir, 'loi.js')))[0] : undefined, T = SETUP(S, LOI), M = new Set(Object.entries(T.props || {}).map(([k, p]) => p.model || k));
  show[c.dir] = new Set(files.filter((f) => /^shared\/models\/(?!set\/).*\.glb$/.test(f)).filter((f) => { const id = path.basename(f, '.glb'); return /\/cast\//.test(f) ? T.cast.some((a) => path.resolve(c.dir, a.url.split('?')[0]) === path.resolve(f)) : M.has(id) || (T.sharedProps || []).includes(id) || !T.sharedProps; }));
  for (const f of show[c.dir]) dem[f] = (dem[f] || 0) + 1;
}
const CORE = (f) => (dem[f] || 0) >= ready.length * 0.6, ban = (f) => `shared/ban-${path.basename(f, '.glb')}`;
const where = (f) => { const [d] = f.split('/'); if (/^shared\/models\/set\//.test(f)) return `shared/late-set-${path.basename(f, '.glb')}`; if (d === 'shared') return CORE(f) ? 'shared/pack' : ban(f); if (users[f].size > 1) return `shared/late-${[...users[f]].sort().join('-')}`; return /\/props\//.test(f) ? `${d}/late-props` : `${d}/pack`; };
const packs = {}; for (const f of Object.values(home)) (packs[where(f)] ||= new Set()).add(f);
// a chapter that shows props of other chapters (the exhibition, chapter 41) gets its own copies: loading those chapters' whole packs would cost far more
const guests = {}; Object.assign(globalThis, { innerWidth: 844, innerHeight: 390 }); for (const c of ready) if (true) {
  const { CHAPTER_SCRIPT: S } = await import(path.resolve(c.dir, 'chapter-script.js')), l = [...new Set([...JSON.stringify(S).matchAll(/"\.\.\/(ch\d\d\/models\/props\/\w+)"/g)].map((m) => m[1] + '.glb'))];
  for (const x of l) { if (!fs.existsSync(x)) throw new Error(`${c.dir}: no file ${x}`); (packs[`${c.dir}/late-props`] ||= new Set()).add(x); home[x] ||= x; } if (l.length) { guests[c.dir] = l; console.log(c.dir, 'shows', l.length, 'props of other chapters'); }
}
// The chapter page can outlive its previous model pack in a phone cache.
const packVersion = {};
let plain = 0, packed = 0; for (const [p, l] of Object.entries(packs)) { fs.mkdirSync(path.dirname(`${O}/${p}`), { recursive: true }); const r = makePack(`${O}/${p}${EXT}`, [...l], (f) => f); plain += r.plain; packed += r.packed;
  if (GAME) packVersion[p] = '?b=' + crypto.createHash('sha256').update(fs.readFileSync(`${O}/${p}${EXT}`)).digest('hex').slice(0, 12);
}
for (const f of files) {
  if (f.endsWith('.glb') || (f.endsWith('.woff2') && !GAME)) continue;
  if (f.endsWith('.html')) {
    let s = fs.readFileSync(f, 'utf8');
    if (f === 'index.html') { if (!GAME) s = s.replace(/url\((shared\/fonts\/[^)]+)\)/g, (_, u) => `url(data:font/woff2;base64,${B64(u)})`); }
    else {
      const d = f.split('/')[0], need = {}, own = true, rel = (x) => (x.startsWith(d + '/') ? './' + x.slice(d.length + 1) : '../' + x);
      for (const x of glb) if (x.startsWith(d + '/') || (own && x.startsWith('shared/'))) (need[where(home[x])] ||= []).push(`${rel(x)}=${home[x]}`);
      for (const x of guests[d] || []) (need[`${d}/late-props`] ||= []).push(`${rel(x)}=${x}`);
      const lazy = (p) => p.includes('/late-') || (p.startsWith('shared/ban-') && ![...show[d]].some((x) => where(home[x]) === p)), P = Object.entries(need).map(([p, l]) => `${p.includes('/ban-') && lazy(p) ? '~' : ''}${rel(p)}${EXT}${packVersion[p] || ''}|${l}`).join(' '), eager = Object.keys(need).filter((p) => !lazy(p)), v = 'v=p3';
      s = s.replace(/ *<link rel="preload" as="fetch"[^>]*\.glb[^>]*>\n?/g, '').replace(/<script src="\.\.\/vendor\/playcanvas\.min\.js[^"]*"><\/script>/, (m) => `${GAME ? m : '<script src="https://cdn.jsdelivr.net/npm/playcanvas@2.23.3/build/playcanvas.min.js"></script>'}\n  <script src="../shared/pack.js?${v}" data-packs="${P}"></script>`);
      s = s.replace('data-expect-kb="0"', `data-expect-kb="${kb(eager.map((p) => `${O}/${p}${EXT}`))}"`); if (!s.includes('data-packs')) throw new Error(f + ': no place for the packs');
    }
    W(f, s);
  } else W(f, fs.readFileSync(f));
}
// Version the complete import chain in both editions, including the hand controller.
{
  const IMP = /((?:from|import)\s*\(?\s*['"])(\.{1,2}\/[^'"?]+\.js)(\?[^'"]*)?(['"])/g, md = (b) => crypto.createHash('md5').update(b).digest('hex').slice(0, 8), raw = new Map(walk(O).map((f) => [f, fs.readFileSync(f)])), memo = {};
  const deps = (f, seen = new Set()) => { if (seen.has(f) || !raw.has(f)) return seen; seen.add(f); if (f.endsWith('.js')) for (const m of raw.get(f).toString().matchAll(IMP)) deps(path.resolve(path.dirname(f), m[2]), seen); return seen; };
  const num = (from, rel) => { const f = path.resolve(path.dirname(from), rel); if (!raw.has(f)) throw new Error(`${from}: no file ${rel}`); return (memo[f] ||= md([...deps(f)].sort().map((x) => md(raw.get(x))).join(''))); };
  for (const [f, b] of raw) {
    if (!/\.(js|html)$/.test(f)) continue; let s = b.toString(); s = s.replace(IMP, (_, a, r, q, z) => `${a}${r}?b=${num(f, r)}${z}`);
    if (f.endsWith('.html')) s = s.replace(/((?:src|href)=")(\.{1,2}\/[^"?]+\.(?:js|css))(\?[^"]*)?"/g, (_, a, r) => `${a}${r}?b=${num(f, r)}"`).replace(/((?:\.{1,2}\/)[^\s"|]+\.json)\|/g, (_, r) => `${r}?b=${num(f, r)}|`);
    if (f.endsWith('.html')) {
      // Chapter cards in the contents are generated dynamically, all from the same set.
      if (f === path.join(O, 'index.html')) {
        const revision = md(ready.map(c=>num(f, c.dir+'/textures/poster.webp')).join(''))
        s = s.replace('shared/cover.webp"', 'shared/cover.webp?b='+num(f,'shared/cover.webp')+'"')
             .replaceAll('/textures/poster.webp"', '/textures/poster.webp?b='+revision+'"')
             .replaceAll('/index.html`', '/index.html?b='+revision+'`')
      } else if (s.includes('data-poster="')) {
        s = s.replace('./textures/poster.webp"', './textures/poster.webp?b='+num(f,'./textures/poster.webp')+'"')
      }
    }
    fs.writeFileSync(f, s);
  }
}
const all = walk(O); console.log(all.length, 'files', (kb(all) / 1024).toFixed(1), 'MB; models', Math.round(plain / 1024), 'KB (duplicates already out) ->', Math.round(packed / 1024), 'KB'); for (const c of ready) { const l = walk(`${O}/${c.dir}`); console.log(c.dir, l.length, kb(l), 'KB'); } for (const p of Object.keys(packs).filter((x) => x.startsWith('shared'))) console.log(p, kb([`${O}/${p}${EXT}`]), 'KB');
