#!/usr/bin/env node
// Story Kit v9 — Claude Code PreToolUse Guard Hook (INV-V9-0 Tamper Blocker)
// Blocks Edit/Write/MultiEdit calls that attempt to modify locked engine/, qa/, hooks/, or .claude/ files!

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const KIT_ROOT = path.resolve(__dirname, '..');

const LOCKED_DIRS = ['engine', 'qa', 'hooks', '.claude'];

let raw = '';
try {
  raw = fs.readFileSync(0, 'utf8');
} catch {
  process.exit(0);
}
if (!raw.trim()) process.exit(0);

let payload;
try {
  payload = JSON.parse(raw);
} catch {
  process.exit(0);
}

const toolName = payload.tool_name || payload.tool || '';
const input = payload.tool_input || payload.input || {};
const targetPath = input.file_path || input.path || input.Path || '';

if (!targetPath || !/Edit|Write|NotebookEdit/i.test(toolName)) {
  process.exit(0);
}

const absTarget = path.resolve(targetPath);
const rel = path.relative(KIT_ROOT, absTarget).split(path.sep).join('/');

if (!rel.startsWith('..') && !path.isAbsolute(rel)) {
  const topDir = rel.split('/')[0];
  if (LOCKED_DIRS.includes(topDir)) {
    const reason = `[STORY-KIT-V9 LOCKED INV-V9-0] Cấm sửa file khóa "${rel}". Chỉ được chỉnh sửa trong thư mục chương truyện của bạn (ví dụ ./my-chapter/).`;
    console.log(JSON.stringify({ decision: 'block', reason }));
    process.exit(2);
  }
}

process.exit(0);
