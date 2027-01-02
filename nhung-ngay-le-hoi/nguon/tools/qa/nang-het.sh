#!/bin/bash
# lift of every chapter given, three at a time
export LD_LIBRARY_PATH=/tmp NODE_PATH=/opt/node-tools/node_modules; cd /home/user/book; S=$1; shift; printf '%s\n' "$@" | xargs -P 3 -I{} sh -c "timeout 115 node tools/qa/nang.mjs {} $S 2>&1 | tail -1" | sort
