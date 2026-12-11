#!/bin/bash
# 1 コマンドの --help をキャッシュに保存（API は呼ばない）。引数: <cache dir> <track cmd...>
C="$1"; shift; line="$*"
# トップレベル（トラックの次の語）が auth / init / config / components のものだけ除外（--help は実行しないが念のため）
set -- $line; case "$2" in auth|init|config|components) echo "SKIP $line"; exit 0;; esac
W=<SCRATCH>/gcp-left/regen
f="$C/$(echo "$line" | tr ' ' '_').txt"; [ -e "$f" ] && exit 0
/opt/homebrew/bin/timeout 120 $W/bin/gx.sh $line --help > "$f.part" 2>/dev/null < /dev/null; rc=$?
if [ $rc -eq 0 ] && [ -s "$f.part" ]; then mv "$f.part" "$f"; else echo "FAIL rc=$rc $line"; fi
