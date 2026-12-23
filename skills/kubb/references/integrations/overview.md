# Integrations overview

Run Kubb from places other than the CLI (Kubb Studio, CI builds, build tool plugins, openapi-import, AI assistants). All of them use the same `kubb.config.ts`.

## Signature / Usage

ビルドツール連携は `kubb` に同梱の `unplugin-kubb` 経由で、`kubb.config.ts` を単一の `config` オブジェクトとして受け取り、ツールのビルド時に生成する。

| 区分 | 連携 | 内容 |
|------|------|------|
| Studio | Kubb Studio | Connect a local project and review the generated files in the browser |
| CI | CI builds | Publish an installable package for each pull request from GitHub Actions, GitLab CI, or any CI |
| Build tools | Vite / webpack / Rollup / Rolldown / Rspack / esbuild / Farm / Nuxt / Astro | Generate when the build of Vite, webpack, Rollup, Rolldown, Rspack, esbuild, Farm, Nuxt, or Astro starts. Import from `kubb/vite` `kubb/webpack` `kubb/rollup` `kubb/rolldown` `kubb/rspack` `kubb/esbuild` `kubb/farm` `kubb/nuxt` `kubb/astro` respectively |
| TypeScript | openapi-import | Import `*.openapi.yaml` in TypeScript and type-check a plugin's output without generated files |
| AI assistants | Claude Code / Cursor, etc. | Run Kubb through the CLI or Kubb Studio (official `docs/5.x/ai`) |

```text
kubb/vite  kubb/webpack  kubb/rollup  kubb/rolldown  kubb/rspack
kubb/esbuild  kubb/farm  kubb/nuxt  kubb/astro
```

上記は原文の各カード（「Import from `kubb/<tool>`.」）に記載された import パス。import 形式（default / named）は原文のオーバービューには記載がないため未記載。ビルドツール別の例は [unplugin.md](../helpers/unplugin.md) を参照。`config` を省略すると、連携は CLI と同様に `kubb.config.ts` を読み込む。

### Import a spec

ビルドツール連携では `*.openapi.yaml` / `*.openapi.yml` を import すると、config の全 plugin の出力が 1 つのモジュールとして得られる。import に対して生成ファイルは書かれない。`input` の無い config はこの import だけを扱う。

```ts
import { type Pet, petStatusEnum } from './petStore.openapi.yaml'
```

plugin が別ファイルに書くコード（バンドルされた client ランタイム等）は含まれない。`tsc` とエディターで型を得るには [openapi-import.md](./openapi-import.md) を参照。

## Notes

- Partial update (5.40 → 5.42, retrieved 2026-12-23): only the parts named here follow kubb@5.42.0; the rest of the page is as retrieved at the version in its Source line. The bundler defaults bullet was updated: reporters were removed (5.41.6, #5012).
- Source: https://kubb.dev/docs/5.x/integrations/overview (docs/5.x/integrations/overview.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): The official overview became a page of only cards and diagrams, the three cards CI snapshots / GitHub Actions / GitLab CI were merged into "CI builds", and an AI assistants card was added. The "experimental" label for openapi-import is not in the 5.40.0 card text. The "Import a spec" section below and the import paths keep the 5.20.0 overview's wording (not in the 5.40.0 overview); for the latest, see the openapi-import page and the official build-tools pages. Not recorded individually in the changelog
- Vite・Nuxt・Astro はビルド時のみ生成する。開発サーバーを起動する前に `kubb generate` を実行する
- バンドラー連携は `defineConfig` と同じ既定値を適用し、ビルド中に `output.format` / `output.lint` / `output.postGenerate` を実行する。サマリーのみを表示する（原文は reference/configuration の Defaults を参照）
- Migration (5.11 → 5.20): the 5.11.0 docs said bundler integrations apply fewer defaults than the CLI (no Markdown parser, no reporters, no `output.postGenerate`); the 5.20.0 docs state the opposite for defaults and `postGenerate` as above. The changelog records generating once per build in every bundler (5.9.0, #4266) and the `kubb generate` summary after a build (5.9.4, #4293), but not the defaults change itself.
- 本ページはオーバービュー。ビルドツール別ページ（vite / webpack / rollup / rolldown / rspack / esbuild / farm / nuxt / astro）はこのカテゴリには含まれない

## Related

- [studio.md](./studio.md)
- [ci.md](./ci.md)
- [github-actions.md](./github-actions.md)
- [gitlab.md](./gitlab.md)
- [openapi-import.md](./openapi-import.md)
- [unplugin.md](../helpers/unplugin.md)
