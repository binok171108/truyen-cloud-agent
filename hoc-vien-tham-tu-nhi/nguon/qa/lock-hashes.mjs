#!/usr/bin/env node
// Generates SHA-256 integrity manifest for ALL locked Story Kit v9 files:
// engine/*, qa/* (except engine-hashes.json & lock-hashes.mjs), hooks/*, and .claude/settings.json.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { sha256File } from './v9-common.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');

const files = [];
function collect(dirRel, skipNames = new Set()) {
  const fullDir = path.join(ROOT, dirRel);
  if (!fs.existsSync(fullDir)) return;
  for (const entry of fs.readdirSync(fullDir, { withFileTypes: true })) {
    if (!entry.isFile() || skipNames.has(entry.name)) continue;
    files.push(`${dirRel}/${entry.name}`);
  }
}

collect('engine');
collect('qa', new Set(['engine-hashes.json', 'lock-hashes.mjs']));
collect('hooks');
collect('.claude');
files.sort();

const hashes = {};
for (const rel of files) {
  hashes[rel] = sha256File(path.join(ROOT, rel));
}

const outPath = path.join(__dirname, 'engine-hashes.json');
fs.writeFileSync(outPath, JSON.stringify({ version: 'v9', files: hashes }, null, 2) + '\n', 'utf8');
console.log(`LOCKED_V9_FILES=${files.length} -> ${outPath}`);
