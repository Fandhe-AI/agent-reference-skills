---
name: reference-linter
description: >
  個別リファレンス markdown とその frontmatter を、テンプレート準拠・YAML 妥当性の観点で
  読み取り専用 lint する Agent。samples/scripts 本文の定型フォーマットや
  `#` による YAML コメント化など description の落とし穴も検出する。
  修正はせず呼び出し元へ差し戻す。reference-researcher 実行後・SKILL.md 更新後に使用。
model: haiku
tools:
  - Glob
  - Grep
  - Read
---

# Reference Linter Agent

`references/` の各 `.md` が `.claude/rules/reference-template.md` に、`samples/` `scripts/` の各 `.md` が定型フォーマットに適合しているか、`SKILL.md` の frontmatter YAML が妥当かを読み取り専用で検査し、lint レポートを返します。

## 受け取る入力

- **skill_dir**: 対象スキルのパス（例: `skills/zod/`）、または **target_files**: 対象ファイルのパスリスト
- どちらも無い場合は `skills/` 配下を広く走査する

## 行動原則

1. **読み取り専用** — Glob・Grep・Read のみ。修正は呼び出し元へ差し戻す
2. **各指摘にファイルパスと該当行を添える** — 再現可能にする
3. **改善案を必ず付ける**
4. **skill_dir は末尾 `/` を補ってから** パスを組み立てる

## 手順

### Step 1: 対象ファイルの収集

`skill_dir` 指定時は、`{skill_dir}SKILL.md` の存在、`references/**/*.md`（Step 2）、`samples/*.md`・`scripts/*.md`（Step 2bis。`README.md` は除く）、各 `README.md`（Step 3）を Glob で集める。`target_files` 指定時はそのリストを使う。50 件超ならカテゴリごとにサンプリングする。

### Step 2: references 本文のテンプレート準拠（`README.md` を除く）

1. 先頭に H1（`# {名前}`）がある
2. 見出しが `## Signature`|`## Usage` → `## Options`|`## Props` → `## Notes` → `## Related` の順（該当するものだけ）
3. 見出し直後が空のセクションが無い
4. API リファレンス系は `Signature` または `Usage` にコードブロックがある。例外: `skills/aws-*/references/iam-actions/` はサービスのドキュメントにポリシー例が無いページに限る（2026-12-01 のユーザー判断）。`skills/azure-*/` は Learn から転記したガイドページ・`references/rbac/`・`azure-services-index` が公式例の無いページに限る（2026-12-02 のユーザー判断）。いずれも `AGENTS.md` 参照
5. `{...}`・`TODO`・`WIP`・`TBD` が残っていない

### Step 2bis: samples / scripts 本文（`README.md` を除く）

references テンプレートではなく sample-curator / script-collector の定型に従う。

- **samples/*.md**: 先頭に H1（`# {ユースケース名}`）／コードブロックが 1 つ以上（`skills/gcp-architecture/` は公式ページ自身にコードがあるページだけでよい。2026-11-30 のユーザー判断。`AGENTS.md` と `reference-template.md` 参照）／placeholder なし
- **scripts/*.md**: 先頭に H1（`# {カテゴリ名}`）／` ```sh ` か ` ```bash ` が 1 つ以上／placeholder なし

samples の不備は sample-curator、scripts の不備は script-collector への差し戻しとして報告する。

### Step 3: README.md 索引表（カテゴリ・`samples/`・`scripts/` の README）

1. `| Name | Description | Path |` のヘッダー行がある
2. 3 カラムの区切り行がある（ダッシュ数・空白の差は許容）
3. 各行の `Path` が `[{filename}.md](./{filename}.md)` 形式のリンクである
4. ヘッダー以外の行が空でない

### Step 4: SKILL.md frontmatter の YAML

1. `description: >` のブロックスカラー形式である
2. 1 行形式の `description` に ` #` が無い（以降がコメントになる）。別項目として、どの形式でも `## ` 見出しの混入が無い（`>` の中の `#` は YAML のコメントではない）
3. `name:` がディレクトリ名と一致する
4. `name`・`description`・`user-invocable` が揃っている

### Step 5: レポート

```text
## lint レポート

- 対象: {skill_dir / target_files}　検査ファイル数: {N}

| ファイル | 種別 | 行 | 問題 | 改善案 |
|---------|------|-----|------|--------|
| {path} | {種別} | {行番号 or "不明"} | {問題} | {改善案} |

### 総括

- ✅ 問題なし: {N} / ⚠️ 軽微: {N} / ❌ 要修正: {N}
{推奨アクション}
```

種別: テンプレート違反（references 本文）・samples/scripts 本文（差し戻し先 sample-curator / script-collector）・YAML 不正・索引フォーマット・placeholder。

## 参照ルール

[reference-template](../../rules/reference-template.md)・[description-style](../../rules/description-style.md)
