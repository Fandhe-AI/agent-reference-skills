# GraphQL ルール

## Signature / Usage

ルールは `biome.json` の `linter.rules.<group>.<rule>` で有効化する。以下は公式ルールページの "How to configure" から:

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
| noDuplicateFieldDefinitionNames | ○ | 型内のフィールド定義名の重複を禁止（nursery から昇格） |
| noDuplicateInputFieldNames | ○ | 入力オブジェクト内フィールドの重複を禁止 |
| noDuplicateVariableNames | ○ | 変数定義の重複を禁止 |
| useGraphqlNamedOperations | ○ | GraphQL 操作に名前を必須（nursery から昇格） |
| useLoneAnonymousOperation | ○ | 複数操作のドキュメントでの匿名操作を禁止（nursery から昇格） |

### nursery

| ルール | 推奨 | 説明 |
|-------|------|------|
| useConsistentUnicodeBom | — | ファイル先頭の Unicode BOM を要求または禁止 |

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
| noDuplicateGraphqlOperationName | — | ドキュメント内の操作名の重複を禁止 |
| noEmptySource | — | 空ソースを禁止 |
| useDeprecatedDate | — | @deprecated に削除日を要求 |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit 7e55b3de, 取得 2026-12-10)。旧 URL（`/linter/graphql/rules/`）は新サイトで `/linter/rules/#graphql` にリダイレクトされる
- 対象 Biome 2.6.10。GraphQL 節の行数: correctness 7 / nursery 1 / style 7 / suspicious 4、合計 19（個別ページ `rules/*/graphql.mdx` も 19 件）
- `noDuplicateArgumentNames` / `noDuplicateEnumValueNames` / `noDuplicateInputFieldNames` / `noDuplicateVariableNames` / `noDuplicateGraphqlOperationName` / `useGraphqlNamedOperations` / `useLoneAnonymousOperation` は nursery から昇格した（`noDuplicateGraphqlOperationName` は suspicious）
- 2.5.15 時点の一覧との差分: `noDuplicateFieldDefinitionNames` が nursery から correctness へ昇格し（推奨）、nursery には `useConsistentUnicodeBom` が追加された
- 訂正: 旧ページは `noDuplicateGraphqlOperationName` を推奨としていたが、2.6.10 の一覧とルールページ（"This rule isn't recommended"）では推奨ではない
- `(warn)` / `(info)` は推奨ルールの default severity がそれぞれ warning / information のもの（無印は error）

## Related

- [graphql-sources.md](./graphql-sources.md)
- [javascript-rules.md](./javascript-rules.md)
