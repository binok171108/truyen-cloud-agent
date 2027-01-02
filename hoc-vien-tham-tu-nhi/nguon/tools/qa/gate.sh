#!/bin/bash
cd "$(dirname "$0")/../.."
export NODE_PATH="/tmp/node-tools/node_modules" NODE_OPTIONS="--import $PWD/tools/qa/pwpatch.mjs"
timeout 420 node qa/v9-gate.mjs --dir ./ch$1 2>&1 | grep -E "PASS|FAIL|WARN|CRASH|Error|pixelCheck|luma|sat|azure" | cut -c1-900
