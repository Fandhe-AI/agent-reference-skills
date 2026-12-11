#!/bin/bash
# usage: waitmany.sh <initial-sleep> PR:HEAD9 ...   各 PR の検査完了を待ち、状態を出す
SS=<SCRATCH>
s=$1; shift
for x in "$@"; do echo "== ${x%%:*}"; bash $SS/bin/waitpr.sh "${x%%:*}" "${x#*:}" "$s" 2>&1 | grep -v '^hint\|^  -\|^    gh'; s=5; done
