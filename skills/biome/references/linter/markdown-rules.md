# Markdown ルール

## Signature / Usage

ルールは `biome.json` の `linter.rules.<group>.<rule>` で有効化する。以下は公式ルールページの "How to configure" から:

```json title="biome.json"
{
	"linter": {
		"rules": {
			"nursery": {
				"useTopLevelHeading": "error"
			}
		}
	}
}
```

## Options / Props

### nursery

| ルール | 推奨 | 説明 |
|-------|------|------|
| useConsistentHeadingLevel | — | 見出しレベルを一貫し順序立てて使うことを強制 |
| useConsistentUnicodeBom | — | ファイル先頭の Unicode BOM を要求または禁止 |
| useFencedCodeLanguage | — | フェンスコードブロックに言語タグを必須化 |
| useSingleTopLevelHeading | — | 1 文書に最上位見出しを 1 つだけにする |
| useTopLevelHeading | — | 文書の先頭を最上位見出しにすることを要求 |

### suspicious

| ルール | 推奨 | 説明 |
|-------|------|------|
| noEmptySource | — | 空ソースを禁止 |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit 7e55b3de, 取得 2026-12-10)
- 対象 Biome 2.6.10。Markdown 節の行数: nursery 5 / suspicious 1、合計 6（個別ページ `rules/*/markdown.mdx` も 6 件）。推奨ルールは無い（nursery・`noEmptySource` とも推奨に含まれない）
- 2.5.15 時点の旧一覧（`/linter/markdown/rules/`）の nursery は 4 ルールで、`useConsistentUnicodeBom`（nursery）と `noEmptySource`（suspicious）が 2.6 で追加された。旧 URL は新サイトで `/linter/rules/#markdown` にリダイレクトされる
- 設定スキーマには `markdown.linter.enabled` がある。2.6.10 のバイナリで `biome.json` に `linter.rules.nursery` だけを書いた最小構成の `biome lint` でも `.md` に `useTopLevelHeading` / `useFencedCodeLanguage` が報告されることを実測した（既定値そのものは公式未確認）
- Markdown 内のコードブロック・frontmatter 等を各言語のルールで検査する `markdown.analyzeEmbeds` がスキーマにある（説明: 既定 `false`）。詳細は公式未確認
- 他ツールとの対応（`@eslint/markdown` / markdownlint）は [markdown-sources.md](./markdown-sources.md)

## Related

- [markdown-sources.md](./markdown-sources.md)
- [javascript-rules.md](./javascript-rules.md)
