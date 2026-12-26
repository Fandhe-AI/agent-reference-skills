# worktree の雛形と `_/` の追補

init-claude の Step 3（rules/ の生成・CLAUDE.md の確定・`.gitignore` の追補）で使う詳細。

## worktree.md

worktree の作成・削除・棚卸しの運用規約。`paths:` 付きの rule として置く（該当ファイルを読んだときだけロードされる）。

- 雛形はこのスキルの `assets/rules/worktree.md`（SKILL.md と同じディレクトリの下）にある。これが正本で、`update-claude` の同名ファイルはその写し（内容を一致させる）。
- 対象リポに合わせて書き換えない。書き写し・要約・整形もしない。
- 対象リポの `.claude/rules/worktree.md` へ `cp` でそのまま写し、`cmp` で一致を確かめる。一致しなければ生成を止めて報告する。
- 対象リポに `dotclaude-via-temp` ルールがあれば `VIA_TEMP='yes'` にする。`_/dotclaude/rules/` に写して `cmp` で確かめた後、`.claude/rules/` へ移す。最終配置先は、写す前と移す直前の両方で無いことを確かめ、あれば上書きせず止める。

シェルのコマンドは、パス・承認の値をソースへ埋め込まず環境変数（`SKILL_DIR`・`TARGET`・`VIA_TEMP`・`APPROVED` のうち使うもの）で渡して実行する（引用符・改行を含むパスでシェル構文を注入されないため）。

```bash
SKILL_DIR="${SKILL_DIR:?環境変数 SKILL_DIR にこのスキルの絶対パスを渡す}"
TARGET="${TARGET:?環境変数 TARGET に対象リポジトリの絶対パスを渡す}"
VIA_TEMP="${VIA_TEMP:?環境変数 VIA_TEMP に yes か no を渡す}"
for v in "${SKILL_DIR}" "${TARGET}"; do
  case "${v}" in
    /*) ;;
    *) echo "エラー: 絶対パスでない（${v}）。停止する" >&2; exit 1 ;;
  esac
  case "${v}" in
    *'<'*|*'>'*|*$'\n'*) echo "エラー: 未置換・改行を含むパスがある。停止する" >&2; exit 1 ;;
  esac
done
SRC="${SKILL_DIR%/}/assets/rules/worktree.md"
FINAL="${TARGET%/}/.claude/rules/worktree.md"
case "${VIA_TEMP}" in
  yes) DST="${TARGET%/}/_/dotclaude/rules/worktree.md" ;;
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

## CLAUDE.md に入れる 3 行

`paths:` 付きの rule は該当ファイルを読むまでロードされず、作成前には読まれない。そのため、Step 3-6 で CLAUDE.md を確定するとき次の 3 行を入れる（列は対象リポの表に合わせる）。

Rules 表（`worktree.md` の行）:

```markdown
| `worktree.md` | worktree を作成・削除・棚卸しする前に必ず読む（`paths:` 付き。置き場は `_/worktrees/`、操作は `manage-worktrees`） |
```

Conventions（開発原則の索引。`paths:` 無しの rule を増やさず、必ず作る CLAUDE.md に 1 行だけ置く）:

```markdown
- 開発原則: 設計・実装・レビュー・デバッグで判断に迷ったら、`dev-principles` の索引から場面に合う原則を選び、`references/<群>.md` の該当節だけを読む（本書と rules の規約が優先）
```

Conventions（確認の前の索引。CLAUDE.md に 1 行だけ置き、計画承認などの既存の記述は変えない）:

```markdown
- 確認の前: ユーザーに質問・確認する前に `decide-before-ask` の手順で判定し、判断記録と判断軸で決まるものは決めて報告する（計画承認・安全上の確認・手順や規約が定める確認は省かない）
```

## `_/` の無視の診断

`_/`（worktree・計画・一時ファイルの置き場）ディレクトリ全体が git に無視されているか（`_/worktrees/` だけの無視では足りない）を、`_/` 自体と `_/` 配下の通常名の探査パス（`_/.` で始まる名前は `_/.*` のような単一ファイルの無視に当たるため使わない）の全部が無視されるかで確かめる。`git check-ignore` の終了コードで判定する（`.gitignore` を grep しない）。`-v` 付きは否定パターンでも終了コード 0 を返すため、状態の判定には `-q` を使い、無視元を読むのは無視されているときだけにする。終了コードが 0・1 以外なら検査失敗として止める（fail-closed）。

```bash
TARGET="${TARGET:?環境変数 TARGET に対象リポジトリの絶対パスを渡す}"
case "${TARGET}" in
  /*) ;;
  *) echo "エラー: 絶対パスでない（${TARGET}）。停止する" >&2; exit 1 ;;
esac
case "${TARGET}" in
  *'<'*|*'>'*|*$'\n'*) echo "エラー: 未置換・改行を含むパスがある。停止する" >&2; exit 1 ;;
esac
for PROBE in '_/' '_/ignore-probe' '_/worktrees/ignore-probe'; do
  rc=0
  git -C "${TARGET}" check-ignore -q --no-index -- "${PROBE}" || rc=$?
  case "${rc}" in
    0) ;;
    1) echo "propose: _/ が無視されていない。.gitignore への 1 行の追補を提案する"; exit 0 ;;
    *) echo "エラー: check-ignore が失敗した（終了コード ${rc}）。無視の判定を中断する" >&2; exit 1 ;;
  esac
done
PROBE='_/ignore-probe'
LINE="$(git -C "${TARGET}" check-ignore -v --no-index -- "${PROBE}")" || { echo "エラー: 無視元を読めない。停止する" >&2; exit 1; }
if [ "${LINE%%:*}" = '.gitignore' ]; then
  echo "ok: リポのトップの .gitignore で無視されている。追補は不要"
else
  echo "propose: 無視元が .gitignore でない（info/exclude 等）。チームで共有されないため .gitignore への追補を提案する"
fi
```

`propose:` のときは、`.gitignore` の末尾へ `_/` を 1 行足す提案を、承認を求める提示（構成案・ギャップ一覧）に含める。`ok:` のときは何もしない。

## `_/` の追記

承認を得たときだけ、`.gitignore` の末尾に `_/` を 1 行足す。承認が無い、または対話できない環境では書かずに、提案を報告して止める。コミットはしない。

```bash
TARGET="${TARGET:?環境変数 TARGET に対象リポジトリの絶対パスを渡す}"
case "${TARGET}" in
  /*) ;;
  *) echo "エラー: 絶対パスでない（${TARGET}）。停止する" >&2; exit 1 ;;
esac
case "${TARGET}" in
  *'<'*|*'>'*|*$'\n'*) echo "エラー: 未置換・改行を含むパスがある。停止する" >&2; exit 1 ;;
esac
APPROVED="${APPROVED:?環境変数 APPROVED に yes か no を渡す}"
case "${APPROVED}" in
  yes) ;;
  no) echo "追記しない（承認が無い）。提案だけ報告する"; exit 0 ;;
  *) echo "エラー: APPROVED は yes か no。停止する" >&2; exit 1 ;;
esac
GI="${TARGET%/}/.gitignore"
if [ -L "${GI}" ] || { [ -e "${GI}" ] && [ ! -f "${GI}" ]; }; then
  echo "エラー: .gitignore が symlink か通常ファイルでない。書かずに停止する" >&2; exit 1
fi
if [ -s "${GI}" ] && [ -n "$(tail -c 1 "${GI}")" ]; then
  printf '\n' >> "${GI}" || exit 1
fi
printf '%s\n' '_/' >> "${GI}" || exit 1
echo "追記した: ${GI}（コミットはしない）"
```

## settings.json に入れないもの

`WorktreeCreate` / `WorktreeRemove` の hook は settings.json の雛形に入れない。実測では `WorktreeRemove` は対話の終了時に Remove を選んだときだけ発火し、`-p`・Agent・Workflow では発火せず worktree が残る。hook を使うと `.worktreeinclude` のコピーも失われる。対話で Keep を選んだときと `cleanupPeriodDays` のスイープは未検証。
