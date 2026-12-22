# rules の追補手順

update-claude の Step 2-2（Rules 診断）と Step 4-2（不足 Rules を追加する）の詳細。止める条件と承認の境界は SKILL.md の 4-2 にある。

## context-budget.md の追加と旧雛形の差し替え

context（トークン）の消費を最小にする規約。`paths:` を付けない常時ロードの rule である。

- 診断は存在の有無と、過去に配った雛形とバイト一致するか（sha256）だけを見る。過去の雛形と一致しない既存のファイルは、雛形と中身が違っても旧版とみなさず、差分も提案しない。リポごとに予算の超過の一覧などを足して調整してあるため。
- 過去の雛形とバイト一致する（配ったまま調整していない）ファイルは旧雛形とみなす。`diff -u` で雛形との差分を提示し、承認された場合だけ差し替える。承認が無い、または対話できない環境では差し替えず、差分と旧雛形である旨を報告して止める。
- sha256 を計算できない・ファイルが symlink などの通常ファイルでないときは判定不能とし、旧雛形とも調整済みとも扱わず、差し替えない。
- 無い場合だけ追加を提案し、承認後にこのスキルの `assets/rules/context-budget.md`（SKILL.md と同じディレクトリの下。`init-claude` の同名ファイルを正本とする写しで、内容を一致させる）を `cp` でそのまま写す。対象リポに合わせた書き換え・要約・整形はしない。
- 写した後に `cmp` で一致を確かめる。一致しなければ止めて報告する。
- 対象リポに `dotclaude-via-temp` ルールがあれば `VIA_TEMP='yes'` にする。`_/dotclaude/rules/` に写して `cmp` で確かめた後、`.claude/rules/` へ移す。最終配置先の `.claude/rules/context-budget.md` は、写す前と移す直前の両方で無いことを確かめ、あれば上書きせず止める。

過去に配った雛形の sha256（雛形を変えたら、変える前の値をここと診断・差し替えの `OLD_SHA256S` の両方へ足す。消さない。テストが 3 箇所の一致を確かめる）:

| sha256 | バイト数 |
|--------|---------|
| `713ca581b82da5e38922764a1950a94d23f9de95a679538a451cb9dbe52b1284` | 2,945 |
| `6f1b71ec5a2848cc83997879b60dfd64da27f5fc87b6d3090dee5347fb42c648` | 2,853 |

診断（2-2）:

```bash
SKILL_DIR='<このスキルの SKILL.md があるディレクトリの絶対パス>'
TARGET='<対象リポジトリの絶対パス>'
OLD_SHA256S='713ca581b82da5e38922764a1950a94d23f9de95a679538a451cb9dbe52b1284 6f1b71ec5a2848cc83997879b60dfd64da27f5fc87b6d3090dee5347fb42c648'
for v in "${SKILL_DIR}" "${TARGET}"; do
  case "${v}" in
    /*) ;;
    *) echo "エラー: 絶対パスでない（${v}）。停止する" >&2; exit 1 ;;
  esac
  case "${v}" in
    *'<'*|*'>'*|*$'\n'*) echo "エラー: 未置換・改行を含むパスがある。停止する" >&2; exit 1 ;;
  esac
done
f="${TARGET%/}/.claude/rules/context-budget.md"
SRC="${SKILL_DIR%/}/assets/rules/context-budget.md"
sha256_of() {
  local out
  if command -v sha256sum >/dev/null 2>&1; then out="$(sha256sum "$1")" || return 1
  else out="$(shasum -a 256 "$1")" || return 1; fi
  printf '%s\n' "${out%% *}"
}
if [ ! -e "${f}" ] && [ ! -L "${f}" ]; then
  echo "無し: 追加を提案する"
elif [ -L "${f}" ] || [ ! -f "${f}" ]; then
  echo "判定不能: 通常ファイルでない。差し替えない"
elif [ ! -f "${SRC}" ]; then
  echo "判定不能: 雛形 ${SRC} が無い。差し替えない"
elif cmp -s "${SRC}" "${f}"; then
  echo "最新: 雛形と一致する。何もしない"
elif ! h="$(sha256_of "${f}")" || [ -z "${h}" ]; then
  echo "判定不能: sha256 を計算できない。差し替えない"
else
  case " ${OLD_SHA256S} " in
    *" ${h} "*) echo "旧雛形: 差し替えを提案する（差分は下）"; diff -u "${f}" "${SRC}" ;;
    *) echo "あり（調整済み）: 上書きしない（中身は比べない）" ;;
  esac
fi
```

追加（4-2。承認後だけ実行する）:

```bash
SKILL_DIR='<このスキルの SKILL.md があるディレクトリの絶対パス>'
TARGET='<対象リポジトリの絶対パス>'
VIA_TEMP='<対象リポに dotclaude-via-temp ルールがあれば yes、無ければ no>'
for v in "${SKILL_DIR}" "${TARGET}"; do
  case "${v}" in
    /*) ;;
    *) echo "エラー: 絶対パスでない（${v}）。停止する" >&2; exit 1 ;;
  esac
  case "${v}" in
    *'<'*|*'>'*|*$'\n'*) echo "エラー: 未置換・改行を含むパスがある。停止する" >&2; exit 1 ;;
  esac
done
SRC="${SKILL_DIR%/}/assets/rules/context-budget.md"
FINAL="${TARGET%/}/.claude/rules/context-budget.md"
case "${VIA_TEMP}" in
  yes) DST="${TARGET%/}/_/dotclaude/rules/context-budget.md" ;;
  no) DST="${FINAL}" ;;
  *) echo "エラー: VIA_TEMP は yes か no。停止する" >&2; exit 1 ;;
esac
if [ ! -f "${SRC}" ]; then
  echo "エラー: 雛形 ${SRC} が無い。停止する" >&2; exit 1
fi
for p in "${FINAL}" "${DST}"; do
  if [ -e "${p}" ] || [ -L "${p}" ]; then
    echo "エラー: ${p} が既にある。上書きせず停止する" >&2; exit 1
  fi
done
mkdir -p "$(dirname "${DST}")" || exit 1
cp "${SRC}" "${DST}" || exit 1
cmp "${SRC}" "${DST}" || { echo "エラー: 写しが雛形と一致しない。停止する" >&2; exit 1; }
if [ "${DST}" != "${FINAL}" ]; then
  mkdir -p "$(dirname "${FINAL}")" || exit 1
  if [ -e "${FINAL}" ] || [ -L "${FINAL}" ]; then
    echo "エラー: ${FINAL} が既にある。上書きせず停止する（写しは ${DST} に残る）" >&2; exit 1
  fi
  mv -n "${DST}" "${FINAL}" || exit 1
  cmp "${SRC}" "${FINAL}" || { echo "エラー: 移した後の内容が雛形と一致しない。停止する" >&2; exit 1; }
fi
```

旧雛形の差し替え（4-2。診断で「旧雛形」と出て、承認された後だけ実行する。対象が過去の雛形のままであることを、写す前と置き換える直前の両方で確かめる）:

```bash
SKILL_DIR='<このスキルの SKILL.md があるディレクトリの絶対パス>'
TARGET='<対象リポジトリの絶対パス>'
VIA_TEMP='<対象リポに dotclaude-via-temp ルールがあれば yes、無ければ no>'
OLD_SHA256S='713ca581b82da5e38922764a1950a94d23f9de95a679538a451cb9dbe52b1284 6f1b71ec5a2848cc83997879b60dfd64da27f5fc87b6d3090dee5347fb42c648'
for v in "${SKILL_DIR}" "${TARGET}"; do
  case "${v}" in
    /*) ;;
    *) echo "エラー: 絶対パスでない（${v}）。停止する" >&2; exit 1 ;;
  esac
  case "${v}" in
    *'<'*|*'>'*|*$'\n'*) echo "エラー: 未置換・改行を含むパスがある。停止する" >&2; exit 1 ;;
  esac
done
SRC="${SKILL_DIR%/}/assets/rules/context-budget.md"
FINAL="${TARGET%/}/.claude/rules/context-budget.md"
case "${VIA_TEMP}" in
  yes) DST="${TARGET%/}/_/dotclaude/rules/context-budget.md" ;;
  no) DST="${FINAL}" ;;
  *) echo "エラー: VIA_TEMP は yes か no。停止する" >&2; exit 1 ;;
esac
sha256_of() {
  local out
  if command -v sha256sum >/dev/null 2>&1; then out="$(sha256sum "$1")" || return 1
  else out="$(shasum -a 256 "$1")" || return 1; fi
  printf '%s\n' "${out%% *}"
}
still_old() {
  local h
  { [ ! -L "${FINAL}" ] && [ -f "${FINAL}" ]; } || return 1
  h="$(sha256_of "${FINAL}")" && [ -n "${h}" ] || return 1
  case " ${OLD_SHA256S} " in *" ${h} "*) return 0 ;; *) return 1 ;; esac
}
if [ ! -f "${SRC}" ]; then
  echo "エラー: 雛形 ${SRC} が無い。停止する" >&2; exit 1
fi
still_old || { echo "エラー: ${FINAL} が過去の雛形のままでない。上書きせず停止する" >&2; exit 1; }
if [ "${DST}" != "${FINAL}" ]; then
  if [ -e "${DST}" ] || [ -L "${DST}" ]; then
    echo "エラー: ${DST} が既にある。上書きせず停止する" >&2; exit 1
  fi
  mkdir -p "$(dirname "${DST}")" || exit 1
  cp "${SRC}" "${DST}" || exit 1
  cmp "${SRC}" "${DST}" || { echo "エラー: 写しが雛形と一致しない。停止する" >&2; exit 1; }
  still_old || { echo "エラー: ${FINAL} が変わった。上書きせず停止する（写しは ${DST} に残る）" >&2; exit 1; }
  mv -f "${DST}" "${FINAL}" || exit 1
else
  cp "${SRC}" "${FINAL}" || exit 1
fi
cmp "${SRC}" "${FINAL}" || { echo "エラー: 差し替えた後の内容が雛形と一致しない。停止する" >&2; exit 1; }
```

CLAUDE.md に Rules 表があれば、4-5 で次の 1 行を足す（列は対象リポの表に合わせる）。

```markdown
| `context-budget.md` | main / 全 agent | context 予算（常時ロードの予算・書き足すときの原則・読み方・委譲・出力の扱い） |
```

## code-comment-style.md の旧版判定

旧版の判定は、次のどちらかに当たること（「経緯」の語の有無では判定しない。新しい規約にも「書かないこと」側に出る）。

```bash
f=.claude/rules/code-comment-style.md
rc=0; grep -q '長さの目安' "${f}" || rc=$?
case "${rc}" in
  0) ;;
  1) echo "旧版: 長さの目安の節が無い" ;;
  *) echo "判定不能: grep が失敗（exit ${rc}）。旧版でないとは扱わない" ;;
esac
rc=0; grep -nE '積極的に記載|背景・経緯' "${f}" || rc=$?
case "${rc}" in
  0) echo "旧版: 経緯を書く対象にしている（上の行）" ;;
  1) ;;
  *) echo "判定不能: grep が失敗（exit ${rc}）。旧版でないとは扱わない" ;;
esac
```

## code-comment-style.md の更新手順

手順:

1. `init-claude` の雛形骨子を対象リポの言語・構成に合わせて調整したものを、一時ファイルに作る（対象リポに `dotclaude-via-temp` ルールがあれば `_/dotclaude/rules/` 経由。無ければ任意の一時ディレクトリ）
2. `diff -u .claude/rules/code-comment-style.md <一時ファイル>` の差分をユーザーに提示し、承認を待つ。リポ固有の節（言語別の細則・独自の例）は保持する前提で、旧版の「書く対象」と「長さ」に当たる節だけを置き換える案にする
3. 承認された場合だけ更新する。承認が無い、または対話できない環境では更新せず、差分と旧版である旨を報告して止める
4. 更新後は旧版の判定を再実行し、旧版の表示が出ないことを確かめる
