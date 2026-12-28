#!/usr/bin/env node
// Story Kit v9 — Claude Code Stop Hook (Mechanical Anti-Skip QA Gate!)
// Automatically runs when Claude tries to finish a turn.
// BLOCKS stopping if ANY story chapter in the kit workspace lacks a fresh, valid,
// cryptographically signed qa-v9/gate-pass.receipt.json matching current files!

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { verifyChapterReceipt } from '../qa/verify-receipt.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const KIT_ROOT = path.resolve(__dirname, '..');

const SKIP_DIRS = new Set(['engine', 'qa', 'hooks', 'template', 'vendor', 'models', 'docs', '.claude', '.git', 'node_modules']);

function findChapterDirs(rootDir) {
  const found = [];
  for (const entry of fs.readdirSync(rootDir, { withFileTypes: true })) {
    if (!entry.isDirectory() || SKIP_DIRS.has(entry.name) || entry.name.startsWith('.')) continue;
    const dir = path.join(rootDir, entry.name);
    if (fs.existsSync(path.join(dir, 'index.html'))) {
      found.push(dir);
    }
  }
  return found;
}

let raw = '';
try {
  raw = fs.readFileSync(0, 'utf8');
} catch {}

let payload = {};
try {
  if (raw.trim()) payload = JSON.parse(raw);
} catch {}

const chapters = findChapterDirs(KIT_ROOT);
if (chapters.length === 0) {
  process.exit(0);
}

const failures = [];
for (const dir of chapters) {
  const res = verifyChapterReceipt(dir, KIT_ROOT);
  if (!res.ok) {
    failures.push({ name: res.chapterName, dir, errors: res.errors });
  }
}

if (failures.length > 0) {
  const details = failures
    .map((f) => `- ${f.name}: ${f.errors.join(' | ')}\n  Chạy ngay: node qa/v9-gate.mjs --dir "${f.dir}"`)
    .join('\n');
  const reason = `[STORY-KIT-V9 STOP HOOK BLOCK] Không được phép bàn giao/kết thúc khi chương truyện chưa qua cổng kiểm định tự động hoặc vừa bị sửa sau khi QA:\n${details}`;
  console.log(JSON.stringify({ decision: 'block', reason }));
  process.exit(0);
}

process.exit(0);
