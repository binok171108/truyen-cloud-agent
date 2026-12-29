// So lời của truyện mới với bảng khóa, từng ký tự.  node kiem-loi.mjs khoa-loi.json THU-MUC-TTS [cau-doi-ten.json]
// THU-MUC-TTS chứa chNN/tts-lines.json do tools/tts.mjs xuất; mỗi dòng phải có goc (mã trong bảng khóa), voice, text.
// Sai chữ, sai vai, thiếu câu, thừa câu, lặp câu hoặc lệch thứ tự: thoát với mã 1.
import fs from 'node:fs'; import path from 'node:path';
const [khoaF, dir, doiF] = process.argv.slice(2), khoa = JSON.parse(fs.readFileSync(khoaF, 'utf8')), doi = doiF ? JSON.parse(fs.readFileSync(doiF, 'utf8')) : {}, loi = []; const vf = doiF && path.join(path.dirname(doiF), 'doi-vai.json'), vai = vf && fs.existsSync(vf) ? JSON.parse(fs.readFileSync(vf, 'utf8')) : {};   // renamed friends
const K = new Map(khoa.map((k, i) => [k.ma, { ...k, i, chu: doi[k.ma] ?? k.chu, vai: vai[k.vai]?.[0] || k.vai }])); let n = 0;
// chương đã viết lại: so với loi/loi-moi.json thay cho bảng khóa cũ
const MF = doiF && path.join(path.dirname(doiF), 'loi-moi.json'), MOI = MF && fs.existsSync(MF) ? JSON.parse(fs.readFileSync(MF, 'utf8')) : {};
for (const [c, m] of Object.entries(MOI)) { for (const k of [...K.keys()]) if (k.startsWith(c + '.')) K.delete(k); let i = 0; for (const [k, t] of Object.entries(m.chu)) K.set(`moi${c.slice(2)}.${k}`, { ma: `moi${c.slice(2)}.${k}`, chuong: c, i: i++, vai: t[0], chu: t[2], loai: /^t\d+\.l/.test(k) ? 'chinh' : '' }); }
for (const d of fs.readdirSync(dir).filter((x) => /^ch\d\d$/.test(x) && (!process.env.CH || x === `ch${process.env.CH}`) && fs.existsSync(path.join(dir, x, 'tts-lines.json'))).sort()) {
  const L = JSON.parse(fs.readFileSync(path.join(dir, d, 'tts-lines.json'), 'utf8')).lines, c = `cd${d.slice(2)}`, thay = new Set(); let truoc = -1;
  for (const l of L) {
    const k = K.get(l.goc); n++;
    if (!k) { loi.push(`${d}: câu thừa "${l.text}"`); continue; }
    if (thay.has(l.goc)) loi.push(`${l.goc}: xuất hiện hai lần`); thay.add(l.goc);
    if (l.text !== k.chu) loi.push(`${l.goc}: khác chữ\n   gốc: ${k.chu}\n   mới: ${l.text}`);
    if (k.vai && l.voice !== k.vai) loi.push(`${l.goc}: khác vai (${k.vai} -> ${l.voice})`);
    if (k.loai === 'chinh') { if (k.i < truoc) loi.push(`${l.goc}: sai thứ tự`); truoc = k.i; }
  }
  for (const k of K.values()) if (k.chuong === c && !thay.has(k.ma)) loi.push(`${k.ma}: thiếu câu "${k.chu}"`);
}
console.log(n, 'câu đã so,', loi.length, 'lỗi'); for (const e of loi.slice(0, 60)) console.log(' -', e); process.exit(loi.length || !n ? 1 : 0);
