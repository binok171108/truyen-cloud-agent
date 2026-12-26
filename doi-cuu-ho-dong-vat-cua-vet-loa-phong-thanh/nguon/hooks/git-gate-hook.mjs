#!/usr/bin/env node
// Story Kit v9 — Universal Git Pre-Commit / Pre-Push Hook (Codex, Antigravity, Claude, Gemini CLI)
// Blocks git commit/push if any staged/present story chapter lacks a valid fresh qa-v9/gate-pass.receipt.json!

import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { verifyChapterReceipt } from '../qa/verify-receipt.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const KIT_ROOT = path.resolve(__dirname, '..');
const SKIP_DIRS = new Set(['engine', 'qa', 'hooks', 'template', 'vendor', 'models', 'docs', '.claude', '.git', 'node_modules']);

let dirsToCheck = [];
try {
  const staged = execSync('git diff --cached --name-only', { cwd: KIT_ROOT, encoding: 'utf8' })
    .split(/\r?\n/)
    .filter(Boolean);
  const topSet = new Set(staged.map((f) => f.split('/')[0]));
  for (const top of topSet) {
    if (SKIP_DIRS.has(top) || top.startsWith('.')) continue;
    const full = path.join(KIT_ROOT, top);
    if (fs.existsSync(full) && fs.statSync(full).isDirectory() && fs.existsSync(path.join(full, 'index.html'))) {
      dirsToCheck.push(full);
    }
  }
} catch {
  // Fallback: verify all chapter dirs under KIT_ROOT
  for (const entry of fs.readdirSync(KIT_ROOT, { withFileTypes: true })) {
    if (!entry.isDirectory() || SKIP_DIRS.has(entry.name) || entry.name.startsWith('.')) continue;
    const full = path.join(KIT_ROOT, entry.name);
    if (fs.existsSync(path.join(full, 'index.html'))) dirsToCheck.push(full);
  }
}

let failed = false;
for (const dir of dirsToCheck) {
  const res = verifyChapterReceipt(dir, KIT_ROOT);
  if (!res.ok) {
    failed = true;
    console.error(`\n[STORY-KIT-V9 GIT HOOK BLOCK] Chương "${res.chapterName}" CHƯA ĐẠT CỔNG QA v9:`);
    for (const e of res.errors) console.error(`  ✗ ${e}`);
    console.error(`  → Chạy: node qa/v9-gate.mjs --dir "${dir}"\n`);
  }
}

process.exit(failed ? 1 : 0);
