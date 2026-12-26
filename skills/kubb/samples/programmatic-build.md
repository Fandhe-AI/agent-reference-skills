# Programmatic Build

`createKubb()` API を使い Node.js スクリプトやビルドシステムから Kubb をプログラマティックに実行するワークフロー。

```typescript [build.ts]
import { createKubb } from 'kubb'
import { Diagnostics } from 'kubb/kit'
import { pluginTs } from '@kubb/plugin-ts'

const kubb = createKubb({ input: './petStore.yaml', output: { path: './gen' }, plugins: [pluginTs()] })
const { files, diagnostics } = await kubb.safeBuild()

if (Diagnostics.hasError(diagnostics)) process.exit(1)
```

## 診断と所要時間の出力

```typescript
import { createKubb } from 'kubb'
import { Diagnostics } from 'kubb/kit'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginAxios } from '@kubb/plugin-axios'

const kubb = createKubb({
  input: './petStore.yaml',
  output: { path: './gen' },
  plugins: [pluginTs(), pluginAxios()],
})

const { files, diagnostics } = await kubb.safeBuild()

if (Diagnostics.hasError(diagnostics)) {
  for (const diagnostic of diagnostics.filter(Diagnostics.isProblem)) {
    if (diagnostic.severity === 'error') {
      console.error(`${diagnostic.plugin ?? 'kubb'}: ${diagnostic.message}`)
    }
  }
  process.exit(1)
}

for (const { plugin, duration } of diagnostics.filter(Diagnostics.isPerformance)) {
  console.log(`${plugin}: ${duration}ms`)
}
console.log(`Generated ${files.length} files`)
files.forEach((file) => console.log(`  ${file.path}`))
```

## Notes

- `createKubb(userConfig, options?)` は `defineConfig` と同じデフォルトを適用するため、CLI と同じファイルが生成される。`options` は `hooks` / `signal` / `harness`。`@kubb/core` の `createKubb` はデフォルト（adapter を含む）を適用しない
- `.safeBuild()` はパイプラインの失敗では例外を投げず、問題を `diagnostics` に集める。ただしプラグインの `dependencies` コールバックの例外や `signal` の中断など、setup は reject しうるため `try` / `catch` で囲む。`.build()` は error 診断があると `AggregateError` を投げる
- `.generate()` は `kubb:generation:*` / `kubb:setup:*` hook、`safeBuild()`、出力の後処理まで実行し、`{ success, files, diagnostics, input, document }` を返す
- 複数 config は `@kubb/core` の `Kubb.generate(configs)`（`for await` で 1 件ずつ受け取る）
- `using kubb = createKubb(config)` で解放できる。`kubb.hooks.hook(name, handler)` はビルド前に登録する。`.driver` は `setup()` からビルド終了までの外では例外、`BuildOutput.driver` は非推奨
- Source: https://kubb.dev/docs/5.x/reference/kit/engine（`docs/5.x/reference/kit/engine.md` of `kubb@5.43.0`、取得日 2026-12-26）
