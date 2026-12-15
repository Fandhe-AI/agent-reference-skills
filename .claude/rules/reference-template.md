---
name: reference-template
description: 個別リファレンスページのテンプレート（Signature / Options / Notes / Related）と README 索引表の書式規約。
paths:
  - "skills/**/*.md"
---

# リファレンスファイル書式

個別リファレンスページと README 索引の書式規約。

## 個別ページの書式

```markdown
# Name

## Signature / Usage

\`\`\`ts
functionName(param: Type): ReturnType
\`\`\`

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| option | string | — | 説明 |

## Notes

- 重要な挙動・制約・バージョン差異

## Related

- [RelatedName](../other-category/related-page.md)
```

## 規約

- 空セクションは省略する（`## Notes` に書くことがなければ丸ごと削除）
- コード例は最小1つ必須。過剰に増やさない（例外は `gcp-architecture` のみ。公式の設計ガイドがほぼ散文で借りられる関連コードも無いため、公式ページ自身にコードがある場合だけ載せる。2026-11-30 のユーザー判断）。`aws-*` の機械生成ページは、公式例の無い operation に限りモデルの protocol と `http` trait から組んだ要求行（値・本文なし、直前に `Generated example (not in the official docs): ...`）を fence にでき、`iam-actions` ページはサービスのドキュメントにポリシー例が無い場合に限り fence を省ける（2026-12-01 のユーザー判断。詳細は `AGENTS.md`）。`azure-*` は、Learn から転記するガイドページが `gcp-architecture` と同じ扱い（公式ページにコードがある場合だけ載せる）、機械生成の `references/rest/` は仕様から組んだ要求行（メソッド・パス・`api-version`、値・本文なし、直前に `Generated example (not in the official docs): ...`）を fence にでき、`references/rbac/` と `azure-services-index` は公式例が無ければ fence を省ける（2026-12-02 のユーザー判断。詳細は `AGENTS.md`）
- 本文はドキュメント原文の言語（通常英語）で書く。日本語は SKILL.md の description と探索ガイド（SKILL.md が 30KB を超えるときはスキル直下の補助ファイル。`skill-anatomy.md`「補助ファイル」）のみ。補助ファイルは `references/` に置かない
- `## Related` のリンクは相対パスを使用する
- `## Options / Props` が存在する場合は必ず表形式。散文で書かない

## README 索引の書式

カテゴリ直下の `README.md` はカテゴリ名の H1 見出しと索引表のみで構成する。前置きの説明文は書かない。`samples/` `scripts/` 直下の README.md も同じ書式に従う。

```markdown
# <category>

| Name | Description | Path |
| --- | --- | --- |
| functionName | One-line description in source language | [functionName.md](./functionName.md) |
```

- Path のリンクは README.md と同じディレクトリ内の相対パス（`./<file>.md`）にする。`samples/<file>` `scripts/<file>` のようにディレクトリ名を重ねない

## 関連

- `.claude/rules/skill-anatomy.md`
- `.claude/rules/japanese-style.md`
