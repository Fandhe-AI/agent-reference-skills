# カスタムプラグインの作成

`listPets.ts` に 1 つの API operation の method と path を書き出すプラグインを作成し、テストする（docs 5.x tutorials/creating-plugins "Create a Kubb plugin" に準拠。旧パスから `/docs/5.x/tutorials/creating-plugins` へ移動）。Node.js 22.22 以上・npm・TypeScript の知識が必要。すべての作成 API は `kubb` に含まれる `kubb/kit` から利用する。

## 手順

### 1. プロジェクトを作成する

```shell
mkdir kubb-first-plugin
cd kubb-first-plugin
npm init -y
npm pkg set type=module
npm install -D kubb typescript @types/node vitest
mkdir src
```

### 2. 仕様を追加する

プロジェクトルートに `petStore.yaml` を作成する（`GET /pets`、`operationId: listPets`、`200` レスポンスのみの最小仕様）。

### 3. プラグインを作成する

`defineExtension`（`kind: 'plugin'`）は `meta` と `setup` 関数を取る。`setup` 内で setup context の composable `setResolver` / `addTemplate` を使って resolver と template を登録し、プラグインのオプションを返す。

```typescript
import { addTemplate, ast, createResolver, defineExtension, defineTemplate, setResolver } from 'kubb/kit'

const resolver = createResolver({ pluginName: 'plugin-example' })

const operationComment = defineTemplate({
  kind: 'Operation',
  render(node, ctx) {
    const name = ctx.resolver.name(node.operationId)
    return [
      ast.factory.createFile({
        baseName: `${name}.ts`,
        path: `${ctx.root}/${name}.ts`,
        sources: [
          ast.factory.createSource({
            nodes: [ast.factory.createText(`// ${node.method} ${node.path}\n`)],
          }),
        ],
      }),
    ]
  },
})

export const pluginExample = defineExtension({
  kind: 'plugin',
  meta: { name: 'plugin-example', version: '1.0.0' },
  setup(options) {
    setResolver(resolver)
    addTemplate(operationComment)
    return options
  },
})
```

Kubb は operation ごとに `render` を 1 回呼ぶ。各呼び出しは HTTP method と path を示すコメントのファイルを 1 つ返し、resolver が `operationId` からファイル名を作る。

### 4. 生成する

```typescript
import { defineConfig } from 'kubb/config'
import { pluginExample } from './src/plugin'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginExample()],
})
```

```shell
npx kubb generate
```

`src/gen/listPets.ts` に `GET` と `/pets` を示すコメント（`// GET /pets`）が入る。

### 5. 出力をテストする

メモリストレージと小さなフィクスチャでインプロセスビルドを実行する。`kubb` の `createKubb` は `defineConfig` と同じ adapter・parser の既定値を供給する。

```typescript
import { describe, expect, it } from 'vitest'
import { createKubb } from 'kubb'
import { memoryStorage } from 'kubb/kit'
import { pluginExample } from './plugin'

const input = {
  openapi: '3.0.3',
  info: { title: 'Pets', version: '1.0.0' },
  paths: {
    '/pets': {
      get: {
        operationId: 'listPets',
        responses: { '200': { description: 'A list of pets' } },
      },
    },
  },
}

describe('pluginExample', () => {
  it('emits an operation comment', async () => {
    const { files, storage } = await createKubb({
      input,
      output: { path: './gen' },
      storage: memoryStorage(),
      plugins: [pluginExample()],
    }).build()

    const file = files.find((file) => file.baseName === 'listPets.ts')
    expect(file).toBeDefined()
    expect(await storage.readItem(file!.path)).toContain('/pets')
  })
})
```

```shell
npx vitest run src/plugin.test.ts
```

## Notes

- Source: https://kubb.dev/docs/5.x/tutorials/creating-plugins (kubb@5.40.0 の docs/5.x/tutorials/creating-plugins.md、取得日 2026-12-10)
- Migration (5.20 → 5.40): the tutorial now registers a template with `defineTemplate({ kind: 'Operation', render })` and `addTemplate` instead of `defineGenerator({ name, operation })` and `addGenerator` (v5.23.5, #4741; `defineGenerator` / `addGenerator` are deprecated and removed in Kubb v6, `reference/deprecations.md`). The Node.js requirement now links to the installation prerequisites instead of naming a version; the 5.20 text "22.22 or higher" is not repeated in the 5.40 tutorial (check `introduction/installation`). The page's "Continue" links go to How plugins work (`introduction/architecture#plugins`), the Template reference, and Publish a plugin.
- Migration (5.11 → 5.20): the tutorial requires Node.js 22.22 or higher (was 22.12) and no longer adds a configurable prefix; it ends with testing the output in memory with `createKubb` and Vitest (docs diff 5.11 → 5.20)
- 5.40 のチュートリアルは `defineExtension` と composable（`setResolver` / `addTemplate`）を使う（5.20 は `addGenerator`）。旧版ページの `definePlugin(() => ({ name, hooks: { 'kubb:plugin:setup'(ctx) { ... } } }))` 形式は動作するが非推奨（`@kubb/kit` README）。setup context の詳細は [plugins.md](../kit/plugins.md) を参照
- 旧版ページの命名規則（公式 `@kubb/plugin-<name>`、コミュニティ `kubb-plugin-<name>`、ランタイム名 `plugin-<name>`）・プロジェクトレイアウト・依存宣言（`dependencies`）の記述は 5.20 のチュートリアルに無い。依存は plugin 名をキーとするレコードで宣言し、必須の依存が欠けると `KUBB_MISSING_DEPENDENCY` でビルドが失敗する（[overview.md](../plugins/overview.md)）
- 公開とレジストリへの申請は [publish-a-plugin.md](./publish-a-plugin.md) を参照（旧 submit-to-the-registry は統合済み）
- Template・Resolver の概念的な役割は [kit/templates](../kit/templates.md)・[resolvers.md](./resolvers.md)（旧 Generator は [generators.md](./generators.md)）を参照
- 命名・パスのカスタマイズだけが目的なら、独自プラグインではなく [resolver-customization.md](./resolver-customization.md) を使う方が簡潔

## Related

- [concepts-plugins](./concepts-plugins.md)
- [kit/templates](../kit/templates.md)
- [generators](./generators.md)
- [resolvers](./resolvers.md)
- [resolver-customization](./resolver-customization.md)
- [publish-a-plugin](./publish-a-plugin.md)
- [submit-to-the-registry](./submit-to-the-registry.md)
