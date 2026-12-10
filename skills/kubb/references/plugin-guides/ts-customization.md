# plugin-ts: Customization

生成される型をカスタマイズする。TypeScript の名前に prefix を付ける、schema 型の出力を変える、description を削除する。

## Signature / Usage

[TypeScript plugin の設定例](https://kubb.dev/extensions/kubb-labs/plugin-ts#example)から始め、その `pluginTs()` に以下を適用する。

### Prefix type names

`resolver.name` を上書きし、プラグインの PascalCase ルールを保つため `resolverTs.name` を先に呼ぶ:

```typescript
import { pluginTs, resolverTs } from '@kubb/plugin-ts'

pluginTs({
  resolver: {
    name(name) {
      return 'Api' + resolverTs.name(name)
    },
  },
})
```

Before:

```typescript
export type Pet = { name: string }
```

After:

```typescript
export type ApiPet = { name: string }
```

ファイル名は `resolver.file` も上書きしたときだけ変わる。すべての [resolver member](https://kubb.dev/extensions/kubb-labs/plugin-ts/options#resolver-members) は公式の options ページを参照。

### Map schema types

[printer handler](https://kubb.dev/extensions/kubb-labs/plugin-ts/options#printer) を置き換える。各 handler は TypeScript の型を文字列で返す:

```typescript
import { pluginTs } from '@kubb/plugin-ts'

pluginTs({
  printer: {
    nodes: {
      date() {
        return 'Date'
      },
      integer() {
        return 'bigint'
      },
    },
  },
})
```

Before:

```typescript
export type Pet = {
  birthday?: string
  age?: number
}
```

After:

```typescript
export type Pet = {
  birthday?: Date
  age?: bigint
}
```

schema ごとに専用の handler がある:

| Schema                                  | Handler                               |
| --------------------------------------- | ------------------------------------- |
| `format: date`                          | `date`                                |
| `format: date-time`                     | `datetime`                            |
| `integer`, `format: int32` or no format | `integer`                             |
| `integer`, `format: int64`              | `bigint`, already `bigint` by default |

### Remove descriptions

[macro](https://kubb.dev/docs/5.x/reference/plugin-options#macros) で schema の description を消す:

```typescript
import { pluginTs } from '@kubb/plugin-ts'
import { defineMacro } from 'kubb/kit'

const dropDescriptions = defineMacro({
  name: 'drop-descriptions',
  schema(node) {
    return 'description' in node && node.description
      ? { ...node, description: undefined }
      : undefined
  },
})

pluginTs({ macros: [dropDescriptions] })
```

Before:

```typescript
export type Pet = {
  /**
   * @description The name of the pet
   * @type string
   */
  name: string
}
```

After:

```typescript
export type Pet = {
  name: string
}
```

## Notes

- OpenAPI ドキュメントは変わらない。同じ macro は `pluginZod` でも使える（例外あり。zod-customization の Remove descriptions を参照）
- コンパイラーノードを返す handler は deprecated で次のメジャーで削除。それまでは `@kubb/parser-ts` と `typescript` 5 / 6（TypeScript 7 では `@typescript/typescript6`）が必要で、`@kubb/parser-ts` が無いとビルドはインストールを促すエラーで止まる
- Migration (5.11 → 5.20): `ast.defineMacro` from `kubb/kit` is now imported as `defineMacro`; printer handlers return type strings instead of `ts.factory` nodes
- Migration (v5 → v6): `operations` now defaults to `'inline'`, so `@kubb/plugin-ts` writes only schema types; see [ts-migrate-to-v6](./ts-migrate-to-v6.md) (6.0.0 CHANGELOG)
- Source inconsistency: the Remove descriptions "Before" example keeps `@type string` in the property comment, but the 6.0.0 CHANGELOG says property comments no longer end with `@type`. The example is kept as published
- Source: https://kubb.dev/extensions/kubb-labs/plugin-ts/guides/customization （`@kubb/plugin-ts@6.0.12`、kubb-labs/plugins タグ `@kubb/plugin-ts@6.0.12`、取得日 2026-12-10）

## Related

- [plugin-ts](../plugins/plugin-ts.md)
- [ts-migrate-to-v6](./ts-migrate-to-v6.md)
- [zod-customization](./zod-customization.md)
