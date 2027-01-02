#!/bin/bash
# tools/slot.sh CMD…  — at most 4 heavy jobs on this machine at once, whoever starts them (the wait does not count toward the job's own timeout)
while :; do for i in 1 2 3 4; do exec 9>/tmp/slot.$i; if flock -n 9; then "$@"; exit $?; fi; done; sleep 0.$((RANDOM % 5 + 3)); done
