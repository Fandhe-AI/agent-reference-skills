# GraphQL ルールのソース

## Signature / Usage

Biome ルールと他ツールのルールの対応表。ルールは `biome.json` の `linter.rules` で有効化する。以下は公式ルールページの "How to configure" から:

```json title="biome.json"
{
	"linter": {
		"rules": {
			"correctness": {
				"noDuplicateFieldDefinitionNames": "error"
			}
		}
	}
}
```

## Options / Props

### Biome 独自ルール

- noEmptySource
- noExcessiveLinesPerFile

### ESLint 対応

| ESLint ルール | Biome ルール |
|---|---|
| unicode-bom | useConsistentUnicodeBom |

### GraphQL-ESLint 対応

| GraphQL-ESLint ルール | Biome ルール |
|---|---|
| description-style | useConsistentGraphqlDescriptions |
| input-name | useInputName |
| lone-anonymous-operation | useLoneAnonymousOperation |
| lone-executable-definition | useLoneExecutableDefinition |
| no-anonymous-operations | useGraphqlNamedOperations |
| no-duplicate-fields | noDuplicateFields |
| no-root-type | noRootType |
| require-deprecation-date | useDeprecatedDate |
| require-deprecation-reason | useDeprecatedReason |
| unique-argument-names | noDuplicateArgumentNames |
| unique-enum-value-names | noDuplicateEnumValueNames |
| unique-field-definition-names | noDuplicateFieldDefinitionNames |
| unique-input-field-names | noDuplicateInputFieldNames |
| unique-operation-name | noDuplicateGraphqlOperationName (inspired) |
| unique-variable-names | noDuplicateVariableNames |

### graphql-schema-linter 対応

| graphql-schema-linter ルール | Biome ルール |
|---|---|
| enum-values-all-caps | useGraphqlNamingConvention (inspired) |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit 7e55b3de, 取得 2026-12-10)。旧 URL（`/linter/graphql/sources/`）は新サイトで `/linter/rules/#graphql` 系にリダイレクトされる。2.6 の公式ページは全言語共通の 1 表で、本ページは各ルールページ（`rules/<kebab>/graphql.mdx`）の "Sources" 行から GraphQL 向けのものだけを抜き出した
- 対象 Biome 2.6.10。対応行 17 件（ESLint 1, GraphQL-ESLint 15, graphql-schema-linter 1）、独自ルール 2 件
- 一部の Biome ルールは元のルールと比べてオプションが少ない。`(inspired)` は元ルールから着想を得たもので挙動が完全一致しない（ルールページの "Inspired from"）。無印は "Same as"
- 2.5.15 時点の旧ページとの差分（追加）: ESLint `unicode-bom` → `useConsistentUnicodeBom`

## Related

- [graphql-rules.md](./graphql-rules.md)
- [javascript-sources.md](./javascript-sources.md)
