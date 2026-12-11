#!/bin/bash
# post_all.sh の段階指定版。使い方: STAGES="ape ar aot rc" NARROWSET=1 post2.sh <gen 出力> <out root>
# NARROWSET=1: help 日付が 2026-11-14 のスキル（gcp-agent-platform を除く。gcp-devops は device-run 以外）の add_runnable を GCP_REFLECT_NARROW=1 で走らせる
# NAPEAOT=1: その narrow 対象スキルでは ape / aot を走らせない（add_runnable narrow + rc のみ）
set -uo pipefail
R=<REPO_ROOT>; G=$R/_/tools/gcp
W=<SCRATCH>/gcp-left/regen
SRC="$1"; OUT="$2"; LG="$OUT.log"; P=$W/prevhelp-all; ST=" ${STAGES:-ape ar aot rc} "
SURF=$W/../../gcp/sdk593r8/google-cloud-sdk/lib/surface
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 1; }
mkdir -p "$OUT" "$LG"; cp -Rp "$SRC/." "$OUT/"; cd "$R" || exit 1
export GCP_PREVHELP=$P
run() { # $1=tag $2=help date $3=prevhelp date $4=narrow(0/1) rest = files
  local T="$1" HD="$2" PD="$3" NW="$4"; shift 4
  [ $# -gt 0 ] || return 0
  local S="$ST"; [ "$NW" = 1 ] && [ "${NAPEAOT:-0}" = 1 ] && S=" ar "
  export GCP_HELP_DATE=$HD GCP_PREVHELP_DATE=$PD
  case "$S" in *" ape "*) python3 -I $G/add_preview_examples.py "$P" "$@" > "$LG/$T.ape.log" 2>&1 || echo "$T ape failed";; esac
  case "$S" in *" ar "*) if [ "$NW" = 1 ]; then GCP_REFLECT_NARROW=1 python3 -I $G/add_runnable.py "$@" > "$LG/$T.ar.log" 2>&1 || echo "$T ar failed"; else python3 -I $G/add_runnable.py "$@" > "$LG/$T.ar.log" 2>&1 || echo "$T ar failed"; fi;; esac
  case "$S" in *" aot "*) python3 -I $G/add_options_table.py "$P" "$@" > "$LG/$T.aot1.log" 2>&1 || echo "$T aot failed"; python3 -I $G/add_options_table.py "$P" "$@" > "$LG/$T.aot2.log" 2>&1 || echo "$T aot2 failed";; esac
  unset GCP_HELP_DATE GCP_PREVHELP_DATE
}
while IFS=$'\t' read -r SK HD PD; do
  GD=gcloud; [ "$SK" = gcp-cli ] && GD=commands
  D="$OUT/$SK/references/$GD"; [ -d "$D" ] || continue
  NW=0; [ "${NARROWSET:-0}" = 1 ] && [ "$HD" = 2026-11-14 ] && [ "$SK" != gcp-agent-platform ] && NW=1
  F=(); FD=()
  while IFS= read -r f; do case "$f" in */device-run/*) FD+=("$f");; *) F+=("$f");; esac; done < <(find "$D" -name '*.md' ! -name README.md | sort)
  run "$SK" "$HD" "$PD" "$NW" "${F[@]}"
  [ ${#FD[@]} -gt 0 ] && run "$SK-dr" 2026-11-30 2026-11-30 0 "${FD[@]}"
  case "$ST" in *" rc "*) python3 -I $G/gcloud_readme_counts.py "$SURF" "$D" > "$LG/$SK.rc.log" 2>&1 || echo "$SK rc failed";; esac
done < $W/bin/skills.tsv
echo done
