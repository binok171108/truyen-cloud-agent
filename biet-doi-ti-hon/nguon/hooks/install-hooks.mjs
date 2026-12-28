#!/usr/bin/env node
// Installs Story Kit v9 Git pre-commit & pre-push hooks in the current git repo.
// Claude Code hooks are already pre-wired automatically via .claude/settings.json!
import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const KIT_ROOT = path.resolve(__dirname, '..');

let gitDir;
try {
  gitDir = execSync('git rev-parse --git-dir', { cwd: KIT_ROOT, encoding: 'utf8' }).trim();
  gitDir = path.resolve(KIT_ROOT, gitDir);
} catch {
  console.log('INFO: Not inside a git repository yet (Claude .claude/settings.json hooks & qa/pack-release.mjs remain active).');
  process.exit(0);
}

const hooksDir = path.join(gitDir, 'hooks');
fs.mkdirSync(hooksDir, { recursive: true });
const hookScript = `#!/bin/sh\nnode "${path.join(KIT_ROOT, 'hooks', 'git-gate-hook.mjs').replace(/\\/g, '/')}" || exit 1\n`;

for (const name of ['pre-commit', 'pre-push']) {
  const target = path.join(hooksDir, name);
  fs.writeFileSync(target, hookScript, { mode: 0o755 });
  console.log(`INSTALLED_GIT_HOOK: ${target}`);
}
