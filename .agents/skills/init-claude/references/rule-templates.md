# rules の雛形

init-claude の Step 3-3（rules/ を生成する）で使う雛形のうち、SKILL.md の外に置いたもの。

## context-budget.md

context（トークン）の消費を最小にする規約。`paths:` を付けない常時ロードの rule として置く。

- 雛形はこのスキルの `assets/rules/context-budget.md`（SKILL.md と同じディレクトリの下）にある。これが正本で、`update-claude` の同名ファイルはその写し（内容を一致させる）。
- 他の rule と違い、対象リポの言語・構成に合わせて書き換えない。書き写し・要約・整形もしない。文が雛形と違うと、`update-claude` の追補や下流での比較で差分になる。
- 対象リポの `.claude/rules/context-budget.md` へ `cp` でそのまま写し、`cmp` で一致を確かめる。一致しなければ生成を止めて報告する。
- 対象リポに `dotclaude-via-temp` ルールがあれば `VIA_TEMP='yes'` にする。`_/dotclaude/rules/` に写して `cmp` で確かめた後、`.claude/rules/` へ移す。最終配置先の `.claude/rules/context-budget.md` は、写す前と移す直前の両方で無いことを確かめ、あれば上書きせず止める。
- 既に `.claude/rules/context-budget.md` があれば上書きしない（既存の `.claude/` の追補は `update-claude` で行う）。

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

Step 3-6 で CLAUDE.md の Rules 表を確定するとき、次の 1 行を入れる（列は対象リポの表に合わせる）。

```markdown
| `context-budget.md` | main / 全 agent | context 予算（常時ロードの予算・書き足すときの原則・読み方・委譲・出力の扱い） |
```

### 雛形の理由と説明

雛形は常時ロードされるため、規範（原則・予算・作業の習慣）だけを置き、理由と説明はここに残す。雛形は単体で完結させ、下流の `docs/` を指さない。

- 規約の前提: セッションを始めるたびに CLAUDE.md と `paths:` の無い rules が全文 context へ入り、委譲のたびに agent の本文が入る。一度増えた常時ロードは毎回のセッションで払い続けることになる。
- パスに紐づかない行動規範に `paths:` を付けない理由: 必要な場面で読まれなくなる。
- 単一の巨大ファイルへまとめない理由: 全文を読まれて削減にならない。

## code-comment-style.md の雛形骨子

正本は Fandhe-AI/agent-cli-skills の `.claude/rules/code-comment-style.md`。対象リポの言語・構成に合わせて調整する（`paths` frontmatter で対象拡張子を絞ってよい）。

```markdown
# コメント規約

読み手は長いコメントを読み飛ばす。今のコードを読むのに要る要点だけを短く書く。

## 書くこと

- 役割: 1 行。自明なら省く
- 契約: 前提・戻り値・エラーの意味・呼び出し元が守ること
- 理由: コードから読めない why・制約（1〜2 行）
- セキュリティ上の前提（認証・権限・信頼境界）: 短くても省かない

## 書かないこと

- 経緯（旧実装との比較・撤回の理由・修正の巡・レビュー指摘名・日付やタスク番号ごとの履歴）→ コミット本文・PR 本文へ
- コードの言い換え・シグネチャの繰り返し
- 起こり得る全ケースの散文での列挙 → テスト・references / docs へ
- 他ファイルの内容の再掲 → パスで参照する
- 自明なモジュールの「責務境界」節

## 長さの目安

| 対象 | 上限 |
|------|------|
| 関数・型の doc | 要約 1 行 + 本文 5 行まで |
| ファイル・モジュール冒頭 | 15 行まで |
| 関数内 | 3 行まで |

超える詳細は references / docs へ移し、コメントには 1 行の参照を残す。

## 書き方

- 1 文 1 要点。契約が 3 項目以上なら「- 前提:」「- 戻り値:」「- エラー:」のラベル付き箇条書き
- 参照（Issue 番号・文書パス）は 1 つまで。経緯の説明には使わない
- コードを変えたらコメントも直す。古くなった経緯は消す
- 言語の doc 形式に従う（Rust: `///`、TypeScript / JavaScript: `/** */`、Python: docstring 等）。doc 内のコード例は消さず、長さの目安にも数えない
```

## out-of-scope-tracking.md の雛形骨子

```markdown
# 実装対象外の追跡規約

## 目的

実装・レビュー中にスコープ外と判断した事項を放置しない。
後で埋もれるのを防ぐため、発見したタイミングで Issue に記録して追跡可能にする。

## フロー

1. **検出**: 実装・レビュー中にスコープ外と判断した事項をメモする
2. **既存 Issue の確認**:
   ```bash
   gh issue list --search "${KEYWORD}" --state open
   ```
   キーワードは `"${KEYWORD}"` でクォートして渡す。
3. **ユーザーに承認を得る**: 既存 Issue への追記か新規起票かをユーザーと確認する
4. **記録**:
   - 既存 Issue がある場合:

```bash
gh issue comment "${ISSUE_NUMBER}" --body "$(cat <<'EOF'
（本文をここに記述）
EOF
)"
```

   - 存在しない場合: `create-issue-tree` または `create-issue` で適切な親 Issue 配下に起票
5. **元 PR・レビューに切り出し先を記録**: コメントまたは PR 本文に切り出し先の Issue 番号を記載する

## 注意

- ユーザーの承認なしに勝手に Issue を起票しない
- スコープ外の修正を現在の PR に混入させない（別 Issue・別 PR で対処する）
```
