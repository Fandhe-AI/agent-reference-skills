# worktree 関連の診断と追補

update-claude の Step 2・4 で使う詳細。`worktree.md` の雛形は `assets/rules/worktree.md`（SKILL.md と同じディレクトリの下。`init-claude` の同名ファイルの写し）。

## 診断

| 対象 | 状態 | 扱い |
|------|------|------|
| `.claude/rules/worktree.md` | 無い | 雛形をそのまま追加する（承認後） |
| 同上 | 雛形とバイト一致（`cmp`） | 何もしない |
| 同上 | 違う（既存・調整済み） | 上書きしない。`diff -u` を提示するだけにし、個別に承認されたときだけ更新する |
| 同上 | symlink | 触らない。報告するだけ |
| CLAUDE.md の索引 | `grep -n '^- 開発原則:.*dev-principles' CLAUDE.md` に当たらない | 次節の Conventions の 1 行を足す |
| CLAUDE.md の索引（確認の前） | `decide-before-ask` が導入済みか今回補完するときに、`grep -n '確認.*前.*decide-before-ask' CLAUDE.md` に当たらない（文面が違っても当たれば足さない） | 次節の確認の前の 1 行を足す |
| CLAUDE.md の Rules 表 | `worktree.md` の行が無い | 次節の表の 1 行を足す |
| `_/` の無視 | 下の診断が `propose:` | `.gitignore` への追補を提案する |

承認が無い、または対話できない環境では、何も書かず差分と提案を報告して止める。追補は無いものだけを足し、既存の行・節は書き換えない。

## worktree.md の追加

承認後、`.claude/rules/worktree.md` が無いときだけ、雛形を `cp` で写して `cmp` で一致を確かめる。`dotclaude-via-temp` ルールがあれば `_/dotclaude/rules/` 経由にする（最終配置先は写す前と移す直前の両方で無いことを確かめ、あれば上書きせず止める）。手順:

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

## CLAUDE.md に足す 3 行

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

`WorktreeCreate` / `WorktreeRemove` の hook は settings.json に追補しない。実測では `WorktreeRemove` は対話の終了時に Remove を選んだときだけ発火し、`-p`・Agent・Workflow では発火せず worktree が残る。hook を使うと `.worktreeinclude` のコピーも失われる。既存の settings.json は変えない。
