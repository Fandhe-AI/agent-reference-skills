# Macro の作成

Macro は Kubb の [AST](./ast.md) に対する、名前付きで合成可能な変換。Adapter が生成する schema・operation ノードを、どのテンプレートが動くより前に書き換える。シンボルのリネーム・フィールドの型変更・メタデータの削除を、出力対象をまたいで行える。Macro は共有された AST 上で動作するため、同じ Macro が全ての入力 Adapter と全ての出力対象（TypeScript、Zod、任意の [Printer](./printers.md)）で動作する。

`defineMacro` は `kubb/kit` から import する。Macro を適用するエンジン `ast.macro.apply` は同じパッケージの `ast` にある。コールバックのシグネチャとコンテキストの各プロパティは AST リファレンス（`reference/kit/ast` の Macros）を参照。

## Signature / Usage

Macro は `name` とノード種別ごとのコールバック（`schema` / `operation` 等）、`match`、`enforce` を持つ。

| Field | What it does |
| --- | --- |
| `name` | Identifies the macro |
| A callback per node kind, such as `schema` or `operation` | Returns a replacement node, or `undefined` to keep the node |
| `match` | Skips nodes the macro does not care about |
| `enforce: 'pre' \| 'post'` | Runs the macro before or after macros without `enforce` |

```typescript
import { ast, defineMacro } from 'kubb/kit'

export const macroIntegerToString = defineMacro({
  name: 'integer-to-string',
  schema(node) {
    if (node.type !== 'integer') return undefined
    // Copy only fields a string schema has: `min`, `max`, `primitive`, and `format` mean something else on an integer.
    const { name, title, description, nullable, optional, deprecated, readOnly, writeOnly } = node
    return ast.factory.createSchema({ type: 'string', name, title, description, nullable, optional, deprecated, readOnly, writeOnly })
  },
})
```

`match` 述語は関心のないノードに対して Macro をスキップし、`enforce` は無指定の Macro より前・後に配置する。

```typescript
import { defineMacro } from 'kubb/kit'

export const macroUntagged = defineMacro({
  name: 'untagged',
  enforce: 'post',
  match: (node) => node.kind === 'Operation',
  operation(node) {
    return node.tags?.length ? undefined : { ...node, tags: ['untagged'] }
  },
})
```

### Plugin での Macro 利用

Plugin の `macros` オプション経由で渡すか、自作 Plugin の `setup` で `addMacro` composable を呼ぶ。Plugin は自身の `macros` オプションも `addMacro` に渡す。同じ `enforce` グループ内では追加順に実行されるため、ユーザーの Macro は Plugin 自身の Macro より後に動く。Macro は Plugin ごとに実行され、他の Plugin が見るノードを変えることはない。

```typescript
import { addMacro, ast, defineExtension, defineMacro, type PluginType } from 'kubb/kit'

const macroDropDescriptions = defineMacro({
  name: 'drop-descriptions',
  schema(node) {
    return 'description' in node && node.description ? { ...node, description: undefined } : undefined
  },
})

type PluginRename = PluginType<'plugin-rename', { macros?: Array<ast.Macro> }>

export const pluginRename = defineExtension<PluginRename>({
  kind: 'plugin',
  meta: { name: 'plugin-rename' },
  setup(options) {
    addMacro(macroDropDescriptions, ...(options.macros ?? []))
    return options
  },
})
```

Macro は Resolver が何かを命名する前に実行される。したがってリネームされた `operationId` や `SchemaNode.name` は生成される名前・パス・ファイルに反映される。

Macro は純粋に保つこと。全 Plugin が同じ AST ノードを共有するため、入力を mutate せず新しいノードを構築して返す。

### schema のリネーム

宣言の `name` だけを変更してはいけない。そのスキーマを指す全ての `$ref` は旧名を解決したままになり、import が Plugin がもう出力しないファイルを指してしまう。宣言のリネームと、それを指す全 ref への `targetName` 設定を 1 つの Macro で行い、その schema を読む全 Plugin に登録する。

`macroRenameSchema` は両方を行う（プロジェクトへコピーして使う Macro。`kubb/kit` には無い）。Plugin 間で名前と import を一致させるため、共有の `macros` 配列を 1 つ各 Plugin へ渡す。

```typescript
import { ast, defineMacro } from 'kubb/kit'

export function macroRenameSchema({ from, to }: { from: string; to: string }) {
  return defineMacro({
    name: 'rename-schema',
    schema(node) {
      const refNode = ast.schema.narrow(node, 'ref')

      if (!refNode) {
        return node.name === from ? { ...node, name: to } : undefined
      }

      // A ref node can be the renamed schema's own declaration, a pointer to it, or both at once.
      const renamesDeclaration = refNode.name === from
      const renamesTarget = ast.ref.getName(refNode) === from
      if (!renamesDeclaration && !renamesTarget) return undefined

      return {
        ...refNode,
        ...(renamesDeclaration ? { name: to } : {}),
        ...(renamesTarget ? { targetName: to } : {}),
      }
    },
  })
}
```

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'
import { macroRenameSchema } from './macroRenameSchema.ts'

const macros = [macroRenameSchema({ from: 'Order', to: 'StoreOrder' })]

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs({ macros }), pluginZod({ macros })],
})
```

### 標準搭載 Macro

`kubb/kit` は一般的な正規化用の Macro を export する。Plugin の `macros` オプションで自作のものと組み合わせる。各 Macro の内容は AST リファレンスの built-in macros 表を参照。

```typescript
import { defineConfig } from 'kubb/config'
import { macroDedupeUnion, macroDiscriminatorEnum } from 'kubb/kit'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs({
      macros: [macroDedupeUnion, macroDiscriminatorEnum({ propertyName: 'kind', values: ['cat', 'dog'] })],
    }),
  ],
})
```

Macro を共有モジュールから export すれば、Plugin・プロジェクト間で再利用できる。

## Notes

- Source: https://kubb.dev/docs/5.x/how-to/customize#macros (kubb@5.40.0 の docs/5.x/how-to/customize.md、取得日 2026-12-10)
- Removed upstream (5.40): the standalone `docs/5.x/how-to/macros` page is gone; its content is now the "Macros" section of the single [Customize generated code](./customize.md) page (`how-to/customize`). The 5.20 text below this line is kept where the 5.40 page no longer repeats it.
- Migration (5.20 → 5.40): `addMacro(...macros)` takes several macros in one call and `setMacros` is deprecated (v5.23.5, #4742; `reference/deprecations.md`: use `addMacro(...macros)`). The user's `macros` option now goes to `addMacro(...macros)` in a plugin's own `setup`; within one `enforce` group macros run in the order added. `ast.macro.compareOrder` (earlier `compareEnforce`) sorts `enforce` values.
- Migration (5.11 → 5.20): `ast.defineMacro` is deprecated in favor of `defineMacro` from `kubb/kit`, and the macro engine `ast.applyMacros` moved to `ast.macro.apply` (deprecated in 5.18.6; Kubb v6 removes the old names). `ast.composeMacros` was removed in 5.15.2 (changelog v5.18.6 / v5.15.2)
- Migration (5.11 → 5.20): `macroSimplifyUnion` was renamed to `macroDedupeUnion` (5.16.0; the old name stays as a deprecated alias until the next major, `reference/deprecations.md`), and `macroRenameSchema` was removed from `kubb/kit` in 5.15.2, so copy the source shown above into the project (changelog v5.16.0 / v5.15.2). An operation-based `include` runs after macros, so operations a macro retags keep their schemas (v5.29.0, #4833)
- The plugin example uses `defineExtension({ kind: 'plugin' })` with the `addMacro` composable in `setup`; `definePlugin` is deprecated. The `match` / `enforce` shape and the callback context are documented in [ast.md](../kit/ast.md)
- Macro と [Printer](./printers.md) の使い分けは printers.md の「Printer override or macro」セクションを参照
- Macro は AST の 2 回目のパスとして [architecture.md](./architecture.md) のパイプラインに位置づけられる

## Related

- [customize](./customize.md)
- [ast](./ast.md)
- [printers](./printers.md)
- [architecture](./architecture.md)
- [concepts-plugins](./concepts-plugins.md)
