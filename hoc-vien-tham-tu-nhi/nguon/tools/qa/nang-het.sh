#!/bin/bash
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
export NODE_PATH="/tmp/node-tools/node_modules"; cd "$ROOT"; S=$1; shift
printf '%s\n' "$@" | xargs -P 3 -I{} sh -c "timeout 115 node tools/qa/nang.mjs {} $S 2>&1 | tail -1" | sort
