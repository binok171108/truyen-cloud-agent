#!/usr/bin/env node
// Story Kit v9 — Fast Zero-Browser Cryptographic Receipt Verifier (<100ms)
// Called automatically by Claude Stop hook, Git pre-commit/pre-push hooks, and delivery verifier!
// Usage: node qa/verify-receipt.mjs --dir <chapterDir> [--kit-root <kitRoot>]

import fs from 'node:fs';
import path from 'node:path';
import {
  KIT_ROOT,
  computeChapterContentHash,
  verifyEngineIntegrity,
  computeReceiptSignature,
} from './v9-common.mjs';

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--dir') args.dir = argv[++i];
    else if (argv[i] === '--kit-root') args.kitRoot = argv[++i];
    else if (argv[i] === '--json') args.json = true;
  }
  return args;
}

export function verifyChapterReceipt(chapterDir, kitRoot = KIT_ROOT) {
  const absDir = path.resolve(chapterDir);
  const errors = [];

  const eng = verifyEngineIntegrity(kitRoot);
  if (!eng.ok) {
    errors.push(`INV-V9-0 ENGINE/QA/HOOK TAMPERED: ${eng.failed.join(', ')}`);
  }

  const receiptPath = path.join(absDir, 'qa-v9', 'gate-pass.receipt.json');
  if (!fs.existsSync(receiptPath)) {
    errors.push(`MISSING QA RECEIPT: ${path.relative(process.cwd(), receiptPath)} (chưa chạy node qa/v9-gate.mjs --dir "${absDir}"!)`);
    return { ok: false, errors, chapterDir: absDir, chapterName: path.basename(absDir) };
  }

  let receipt;
  try {
    receipt = JSON.parse(fs.readFileSync(receiptPath, 'utf8'));
  } catch (e) {
    errors.push(`CORRUPT QA RECEIPT JSON: ${e.message}`);
    return { ok: false, errors, chapterDir: absDir, chapterName: path.basename(absDir) };
  }

  if (receipt.kitVersion !== 'v9' || receipt.passed !== true) {
    errors.push(`RECEIPT NOT PASSED (kitVersion=${receipt.kitVersion}, passed=${receipt.passed})`);
  }

  const expectedSig = computeReceiptSignature(receipt);
  if (receipt.signature !== expectedSig) {
    errors.push('RECEIPT SIGNATURE MISMATCH (biên lai QA bị sửa tay!)');
  }

  if (eng.manifestSha256 && receipt.engineManifestSha256 !== eng.manifestSha256) {
    errors.push('RECEIPT STALE ENGINE MANIFEST (cần chạy lại qa/v9-gate.mjs với bản kit khóa hiện tại)');
  }

  const liveHash = computeChapterContentHash(absDir);
  if (receipt.chapterContentSha256 !== liveHash.sha256) {
    const oldMap = new Map((receipt.trackedFiles || []).map((f) => [f.rel, f.sha256]));
    const changed = [];
    for (const f of liveHash.files) {
      if (oldMap.get(f.rel) !== f.sha256) changed.push(f.rel);
    }
    for (const rel of oldMap.keys()) {
      if (!liveHash.files.some((f) => f.rel === rel)) changed.push(`${rel} (deleted)`);
    }
    errors.push(`CHAPTER EDITED AFTER QA (code/asset đã đổi sau khi chạy QA: ${changed.slice(0, 6).join(', ')}) — BẮT BUỘC chạy lại qa/v9-gate.mjs!`);
  }

  for (const inv of ['INV-V9-0', 'INV-V9-1', 'INV-V9-2', 'INV-V9-3', 'INV-V9-4', 'INV-V9-5', 'INV-V9-6']) {
    if (receipt.invariants?.[inv] !== 'PASS') {
      errors.push(`INVARIANT FAILED OR MISSING: ${inv}=${receipt.invariants?.[inv]}`);
    }
  }

  return {
    ok: errors.length === 0,
    errors,
    chapterDir: absDir,
    chapterName: path.basename(absDir),
    receipt,
  };
}

if (import.meta.url === `file://${process.argv[1]?.replace(/\\/g, '/')}` || process.argv[1]?.endsWith('verify-receipt.mjs')) {
  const args = parseArgs(process.argv);
  if (!args.dir) {
    console.error('Usage: node qa/verify-receipt.mjs --dir <chapterDir> [--kit-root <kitRoot>] [--json]');
    process.exit(2);
  }
  const res = verifyChapterReceipt(args.dir, args.kitRoot || KIT_ROOT);
  if (args.json) {
    console.log(JSON.stringify(res, null, 2));
  } else if (res.ok) {
    console.log(`RECEIPT_VERIFY_PASS [${res.chapterName}] sha=${res.receipt.chapterContentSha256.slice(0, 12)} draws=${JSON.stringify(res.receipt.metrics?.drawsPerScene)} gpu=${res.receipt.metrics?.gpuChecked}`);
  } else {
    console.error(`RECEIPT_VERIFY_FAIL [${res.chapterName}]:`);
    for (const e of res.errors) console.error(`  - ${e}`);
  }
  process.exit(res.ok ? 0 : 1);
}
