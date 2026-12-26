#!/bin/bash
# tools/qa/gate.sh NN — kit v9 gate on the cloud machine (palette, WebGPU, draws, size, end to end). The WebKit/iPhone part cannot run here.
cd "$(dirname "$0")/../.."; export LD_LIBRARY_PATH=/tmp NODE_PATH=/opt/node-tools/node_modules NODE_OPTIONS="--import $PWD/tools/qa/pwpatch.mjs"
tools/slot.sh timeout 200 node qa/v9-gate.mjs --dir ./ch$1 2>&1 | grep -E "PASS|FAIL|WARN|CRASH|Error|pixelCheck|luma|sat|azure" | cut -c1-900
