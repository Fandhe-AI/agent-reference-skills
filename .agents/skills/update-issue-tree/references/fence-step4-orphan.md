# Step 4 の孤児の再配置のフェンス

```bash
# 実行時にエージェントが単一引用符の中を実際の値へ置き換える（二重引用符にしない）
SKILL_NAME='update-issue-tree'
SKILL_DIR='<このスキルの SKILL.md があるディレクトリの絶対パス>'
case "${SKILL_DIR}" in
  /*) ;;
  *) echo "エラー: SKILL_DIR が絶対パスでない。SKILL.md の場所を確かめられないため停止する" >&2; exit 1 ;;
esac
case "${SKILL_DIR}" in
  *'<'*|*'>'*|*$'\n'*|*/../*|*/..|*/./*|*/.)
    echo "エラー: SKILL_DIR に未置換・改行・.. / . の成分がある。停止する" >&2; exit 1 ;;
esac
SKILL_DIR="${SKILL_DIR%/}"
if [[ "${SKILL_DIR##*/}" != "${SKILL_NAME}" ]]; then
  echo "エラー: SKILL_DIR のディレクトリ名が ${SKILL_NAME} と一致しない。停止する" >&2; exit 1
fi
if [[ ! -f "${SKILL_DIR}/SKILL.md" ]]; then
  echo "エラー: ${SKILL_DIR}/SKILL.md が無い。停止する" >&2; exit 1
fi
SCRIPT="${SKILL_DIR}/scripts/reassign-lib.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
# zsh では BASH_SOURCE が空になるので、ライブラリは REASSIGN_LIB を自分のパスとして使う
REASSIGN_LIB="${SCRIPT}"
# ライブラリは対の reassign-sub-issue.sh の存在まで確認したうえで、reassign_one /
# require_plan_array と REASSIGN_SCRIPT を定義する。欠落していれば非ゼロを返すので中断する。
# このフェンスで set -euo pipefail を使ってはならない（理由は reassign-lib.sh 冒頭のコメント参照。
# set -e があると reassign_one 内の `rc=$?` 退避に到達せず、非ゼロ終了を見落とす欠陥が再発する）
source "${REASSIGN_LIB}" || exit 1

# Step 3 と同じガードを同じ関数で行う（非対称を作らない）
require_plan_array ORPHAN_PLAN || exit 1

SKIPPED_ORPHANS=()
NEEDS_REVIEW_ORPHANS=()
for ENTRY in "${ORPHAN_PLAN[@]}"; do
  # ENTRY は "<orphan-issue> <phase-parent> [creation-confirmed]" 形式
  ORPHAN_FLAG=''
  IFS=' ' read -r ORPHAN_NUMBER PHASE_NUMBER ORPHAN_FLAG <<< "${ENTRY}"
  # Step 3 と同じ理由で `if ...; then ... fi` は使わない（`fi` 直後の $? は 0 になる）
  rc=0
  case "${ORPHAN_FLAG}" in
    '')
      reassign_one --issue "${ORPHAN_NUMBER}" --new-parent "${PHASE_NUMBER}" || rc=$?
      ;;
    creation-confirmed)
      # 起票マーカー付きの孤児を、別枠の確認で明示に承認された場合だけ付け替える
      reassign_one --issue "${ORPHAN_NUMBER}" --new-parent "${PHASE_NUMBER}" --allow-creation-marker || rc=$?
      ;;
    *)
      # 許可リストに無い語ではスクリプトを呼ばない（fail-closed）
      echo "エラー: ORPHAN_PLAN の 3 つ目の語 '${ORPHAN_FLAG}' は不正（creation-confirmed のみ可）。中断する" >&2
      exit 1
      ;;
  esac
  if (( rc == 0 )); then
    continue
  fi
  if (( rc == 9 )); then
    SKIPPED_ORPHANS+=("${ORPHAN_NUMBER}")
    continue
  fi
  if (( rc == 10 )); then
    # Step 3 と同じ (c) 扱い。孤児経路は --old-parent を渡さないため通常は起こり得ないが、
    # ループ構造を Step 3 と非対称にしないため同じ分岐を持つ
    NEEDS_REVIEW_ORPHANS+=("#${ORPHAN_NUMBER}: exit=10 restored — 補償復旧が発生。Phase 親 #${PHASE_NUMBER} への紐付けは未達。実状態を確認すること")
    continue
  fi
  if (( rc == 11 )); then
    NEEDS_REVIEW_ORPHANS+=("#${ORPHAN_NUMBER}: exit=11 third-party-parent — 第三者が別親を設定済み。同じコマンドで再実行禁止。stderr の実測親を確認しユーザー承認のうえ再実行すること")
    continue
  fi
  if (( rc == 12 )); then
    # 起票マーカー付きの孤児（起票途中の可能性）。何も書き込んでいない。記録して次の 1 件へ進む
    NEEDS_REVIEW_ORPHANS+=("#${ORPHAN_NUMBER}: exit=12 creation-marker — create-issue-tree の起票途中の可能性。状態ファイルがあれば create-issue-tree の Step 5 を再実行して紐付ける")
    continue
  fi
  echo "エラー: #${ORPHAN_NUMBER} の再配置が exit ${rc} で失敗した。中断する" >&2
  exit "${rc}"
done
if (( ${#SKIPPED_ORPHANS[@]} > 0 )); then
  echo "対象外（cross-repository 親）: ${SKIPPED_ORPHANS[*]}" >&2
fi
if (( ${#NEEDS_REVIEW_ORPHANS[@]} > 0 )); then
  echo "要確認事項（Step 9 のレポートへ転記すること）:" >&2
  printf '  %s\n' "${NEEDS_REVIEW_ORPHANS[@]}" >&2
fi
```
