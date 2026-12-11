#!/bin/bash
# usage: locked_refresh.sh SKILL IDX MSG — mkchain と同じ .wt.lock を取ってから refresh_pr.sh を実行する
B=<SCRATCH>/bin
cd <REPO_ROOT>
until mkdir "$B/.wt.lock" 2>/dev/null; do sleep 5; done
SKILL="$1" bash "$B/refresh_pr.sh" "$2" "$3" 2>&1 | tail -3; rc=${PIPESTATUS[0]}
git checkout -q main
rmdir "$B/.wt.lock"
exit $rc
