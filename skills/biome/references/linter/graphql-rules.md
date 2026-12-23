# GraphQL ルール

## Signature / Usage

Rules are enabled with `linter.rules.<group>.<rule>` in `biome.json`. The following is from "How to configure" on the official rule page:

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

### correctness

| ルール | 推奨 | 説明 |
|-------|------|------|
| noDuplicateArgumentNames | ○ | フィールド・ディレクティブの引数名の重複を禁止 |
| noDuplicateEnumValueNames | ○ | enum 値名の重複を禁止 |
| noDuplicateFieldDefinitionNames | ○ | Disallow duplicate field definition names in a type (promoted from nursery) |
| noDuplicateInputFieldNames | ○ | 入力オブジェクト内フィールドの重複を禁止 |
| noDuplicateVariableNames | ○ | 変数定義の重複を禁止 |
| useGraphqlNamedOperations | ○ | GraphQL 操作に名前を必須（nursery から昇格） |
| useLoneAnonymousOperation | ○ | 複数操作のドキュメントでの匿名操作を禁止（nursery から昇格） |

### nursery

| ルール | 推奨 | 説明 |
|-------|------|------|
| useConsistentUnicodeBom | — | Require or disallow a Unicode BOM at the start of a file |

### style

| ルール | 推奨 | 説明 |
|-------|------|------|
| noExcessiveLinesPerFile | — | ファイルの行数上限 |
| noRootType | — | 指定したルート型の使用禁止 |
| useConsistentGraphqlDescriptions | — | 説明のスタイル（block / inline）を統一 |
| useDeprecatedReason | ○ (warn) | @deprecated に理由を必須 |
| useGraphqlNamingConvention | — | enum 値の大文字化を検証 |
| useInputName | — | mutation 引数名を常に "input" に |
| useLoneExecutableDefinition | — | query / mutation / subscription / fragment を別ファイルに |

### suspicious

| ルール | 推奨 | 説明 |
|-------|------|------|
| noDuplicateFields | ○ (info) | 操作内の重複フィールドを禁止 |
| noDuplicateGraphqlOperationName | — | Disallow duplicate operation names in a document |
| noEmptySource | — | 空ソースを禁止 |
| useDeprecatedDate | — | @deprecated に削除日を要求 |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit b83164e00b, retrieved 2026-12-23). The old URL (`/linter/graphql/rules/`) redirects to `/linter/rules/#graphql` on the new site
- Targets Biome 2.6.12. Row counts in the GraphQL section: correctness 7 / nursery 1 / style 7 / suspicious 4, 19 in total (there are also 19 individual pages `rules/*/graphql.mdx`)
- `noDuplicateArgumentNames` / `noDuplicateEnumValueNames` / `noDuplicateInputFieldNames` / `noDuplicateVariableNames` / `noDuplicateGraphqlOperationName` / `useGraphqlNamedOperations` / `useLoneAnonymousOperation` were promoted from nursery (`noDuplicateGraphqlOperationName` is in suspicious)
- Differences from the list as of 2.5.15: `noDuplicateFieldDefinitionNames` was promoted from nursery to correctness (recommended), and `useConsistentUnicodeBom` was added to nursery
- Correction: the old page listed `noDuplicateGraphqlOperationName` as recommended, but the 2.6.10 list and the rule page ("This rule isn't recommended") say it is not recommended
- `(warn)` / `(info)` mean that the default severity of the recommended rule is warning / information respectively (no mark means error)

## Related

- [graphql-sources.md](./graphql-sources.md)
- [javascript-rules.md](./javascript-rules.md)
