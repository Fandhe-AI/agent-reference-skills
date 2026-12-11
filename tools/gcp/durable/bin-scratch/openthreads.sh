#!/bin/bash
# usage: openthreads.sh <pr> — 未解決スレッドの ID・パス・行・本文を出す
SS=<SCRATCH>
bash "$SS/bin/threads.sh" "$1" | jq -r 'select(.isResolved==false)|"=== \(.id) \(.path):\(.line)\n\(.body)\n"' | sed -E 's/<!--.*-->//'
