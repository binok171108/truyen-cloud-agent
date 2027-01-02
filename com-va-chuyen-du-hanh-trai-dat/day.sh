#!/bin/bash
# day.sh "chương vừa đạt" "mọi chương mở trong mục lục" "lời commit"
cd /home/user/truyen-cloud-agent; git fetch -q origin main && git merge --ff-only -q origin/main || exit 1
/home/user/luu-repo.sh $1; (cd com-va-chuyen-du-hanh-trai-dat/nguon && node tools/mkbook.mjs $2)
git add com-va-chuyen-du-hanh-trai-dat; git commit -q -m "$3

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012RS8RzisyWvBTxxNuSvwQM"
git diff --stat origin/main HEAD | tail -1; git diff --name-only origin/main HEAD | cut -d/ -f2-3 | sort | uniq -c
node huong-dan/cong-cu/kiem-day.mjs origin/main HEAD && git push origin main 2>&1 | tail -1
H=$(git rev-parse HEAD); for i in $(seq 16); do r=$(gh api "repos/binok171108/truyen-cloud-agent/actions/runs?head_sha=$H" --jq '.workflow_runs[]|"\(.name) \(.status) \(.conclusion) \(.html_url)"'); echo "$r" | grep -q completed && break; sleep 5; done; echo "$H $r"
