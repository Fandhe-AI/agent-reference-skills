#!/usr/bin/env bash
# trim-lib.sh: trim-scan.sh と trim-verify.sh が source する共通部分（単独では実行しない）。
# - TRIM_EXT: 対象にする拡張子（ERE）。TRIM_EXCLUDE_RE: 触らないパス（ERE。入れ子にも効く）
# - trim_is_excluded: パスが除外対象かを返す。trim_list_files: 追跡済みの対象を NUL 区切りで出す（除外後）
# - trim_validate_target: 空・改行・絶対パス・.. の成分・- と : 始まりを拒否する（リポジトリルート相対）
# - trim_validate_base: 許可文字だけを通し、- 始まりを拒否する
# - trim_awk_selftest: 補助 awk を既知入力で確かめる（壊れていると両側が空になり、差分があっても一致するため）
# 前提: bash 3.2 以上。mapfile・連想配列・${var,,} は使わない。除外は pathspec に頼らない（git の版で結果が揃わない）。

TRIM_EXT='ts|tsx|js|jsx|mjs|cjs|py|rs|go|rb|java|kt|swift|cs|php|c|cpp|h|hpp|sh|bash|jq'
TRIM_EXCLUDE_RE='(^|/)(vendor|third_party|testdata|fixtures|dist|node_modules|\.agents)/|\.min\.js$|\.pb\.go$|_pb2\.py$'

# 第 1 引数のパスが除外対象なら 0、対象外なら 1。
trim_is_excluded() { [[ "$1" =~ ${TRIM_EXCLUDE_RE} ]]; }

# 第 1 引数: 出力ファイル（NUL 区切り）、第 2 引数: TARGET。grep の終了コードは 0・1 を正常（1 は全件除外）、2 以上を失敗にする。
trim_list_files() {
  local out="$1" target="$2" rc=0
  git ls-files -z -- "${target}" > "${out}.all" || return 1
  grep -zvE "${TRIM_EXCLUDE_RE}" "${out}.all" > "${out}" || rc=$?
  [ "${rc}" -le 1 ] || return 1
  return 0
}

trim_validate_target() {
  local t="$1" nl=$'\n'
  if [[ -z "${t}" || "${t}" == *"${nl}"* ]]; then echo "エラー: TARGET が空か、改行を含む" >&2; return 1; fi
  case "${t}" in
    /*) echo "エラー: TARGET は絶対パスにできない（リポジトリルート相対）" >&2; return 1 ;;
    *'<'*|*'>'*) echo "エラー: TARGET に未置換の山括弧がある" >&2; return 1 ;;
    -*|:*) echo "エラー: TARGET を - か : で始められない" >&2; return 1 ;;
    ..|../*|*/../*|*/..) echo "エラー: TARGET に .. の成分を含められない" >&2; return 1 ;;
  esac
  return 0
}

trim_validate_base() {
  local b="$1"
  if [[ ! "${b}" =~ ^[A-Za-z0-9._/~^@{}-]+$ || "${b}" == -* ]]; then
    echo "エラー: BASE の形式が不正（英数字と ._/~^@{}- のみ・- 始まり不可）" >&2; return 1
  fi
  return 0
}

# 第 1 引数: 補助 awk のパス。入力と期待値を 1 組ずつ strip に通し、1 件でも違えば 1 を返す。
trim_awk_selftest() {
  local awkf="$1" out
  _st() {
    out="$(printf '%s' "$2" | LC_ALL=C awk -v mode=strip -v name="$1" -f "${awkf}")" || return 1
    [[ "${out}" == "$3" ]]
  }
  _rt() {
    out="$(printf '%s' "$2" | LC_ALL=C awk -v mode=rtdoc -v name="$1" -f "${awkf}")" || return 1
    [[ "${out}" == "$3" ]]
  }
  _st t.js $'// c\nx\n' 'x' &&
  _st t.js $'/* a\n b */\nx\n/* y */ z();\n' $'x\n/* y */ z();' &&
  _st t.py $'# c\nx = 1\n' 'x = 1' &&
  _st t.py $'def f():\n    """d\n    m\n    """\n    return 1\n' $'def f():\n    return 1' &&
  _st t.sh $'cat <<EOF\n# in\nEOF\n# c\nx\n' $'cat <<EOF\n# in\nEOF\nx' &&
  _st t.js $'a = `\n// in\n`\n// c\nb\n' $'a = `\n// in\n`\nb' &&
  _st t.rs $'/// a\n/// ```\n/// x\n/// ```\nfn f() {}\n' $'/// ```\n/// x\n/// ```\nfn f() {}' &&
  _st t.js $'// eslint-disable-next-line\n// c\nx\n' $'// eslint-disable-next-line\nx' &&
  _rt t.py $'import typer\ndef f():\n    """d"""\n    return 1\n' '    """d"""' &&
  _rt t.py $'def f():\n    """d"""\n    return 1\n' ''
}
