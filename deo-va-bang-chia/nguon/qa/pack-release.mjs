#!/usr/bin/env node
// Story Kit v9 — Hardened Release Packager & Cloud Delivery Verifier
// Refuses to package ANY chapter unless qa/v9-gate.mjs exits 0 and signs a fresh receipt!
// Usage:
//   node qa/pack-release.mjs --dir ./my-chapter [--out ./my-chapter-v9.zip]
//   node qa/pack-release.mjs --verify-dir ./my-chapter

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { KIT_ROOT } from './v9-common.mjs';
import { verifyChapterReceipt } from './verify-receipt.mjs';

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--dir') args.dir = argv[++i];
    else if (argv[i] === '--out') args.out = argv[++i];
    else if (argv[i] === '--verify-dir') args.verifyDir = argv[++i];
    else if (argv[i] === '--static-root') args.staticRoot = argv[++i];
    else if (argv[i] === '--recheck') args.recheck = true;
  }
  return args;
}

const args = parseArgs(process.argv);

if (args.verifyDir) {
  const res = verifyChapterReceipt(args.verifyDir, KIT_ROOT);
  if (res.ok) {
    console.log(`DELIVERY_VERIFIED_PASS [${res.chapterName}]`);
    console.log(JSON.stringify(res.receipt.metrics, null, 2));
    process.exit(0);
  } else {
    console.error(`DELIVERY_REJECTED [${res.chapterName}]:`);
    for (const e of res.errors) console.error('  - ' + e);
    process.exit(1);
  }
}

if (!args.dir) {
  console.error('Usage: node qa/pack-release.mjs --dir <chapterDir> [--out <out.zip>] [--recheck]');
  console.error('       node qa/pack-release.mjs --verify-dir <chapterDir>');
  process.exit(2);
}

const chapterDir = path.resolve(args.dir);
const preCheck = args.recheck ? { ok: false } : verifyChapterReceipt(chapterDir, KIT_ROOT);

if (!preCheck.ok) {
  console.log('Running mandatory Story Kit v9 Gate before packaging...');
  const gateArgs = [path.join(KIT_ROOT, 'qa', 'v9-gate.mjs'), '--dir', chapterDir];
  if (args.staticRoot) gateArgs.push('--static-root', path.resolve(args.staticRoot));
  try {
    execFileSync(process.execPath, gateArgs, { stdio: 'inherit' });
  } catch {
    console.error('PACK_RELEASE_ABORTED: Chapter failed mandatory Story Kit v9 QA gate.');
    process.exit(1);
  }
}

const postCheck = verifyChapterReceipt(chapterDir, KIT_ROOT);
if (!postCheck.ok) {
  console.error('PACK_RELEASE_ABORTED: Receipt verification failed after gate.');
  for (const e of postCheck.errors) console.error('  - ' + e);
  process.exit(1);
}

const outZip = path.resolve(args.out || path.join(path.dirname(chapterDir), `${path.basename(chapterDir)}-v9-verified.zip`));
if (fs.existsSync(outZip)) fs.unlinkSync(outZip);

if (process.platform === 'win32') {
  execFileSync('pwsh', [
    '-NoProfile', '-Command',
    `Compress-Archive -Path "${chapterDir}" -DestinationPath "${outZip}" -Force`,
  ], { stdio: 'inherit' });
} else {
  execFileSync('zip', ['-r', '-q', outZip, path.basename(chapterDir)], { cwd: path.dirname(chapterDir), stdio: 'inherit' });
}

console.log(`PACK_RELEASE_PASS -> ${outZip} (${(fs.statSync(outZip).size / 1024).toFixed(1)} KB, signed receipt embedded)`);
