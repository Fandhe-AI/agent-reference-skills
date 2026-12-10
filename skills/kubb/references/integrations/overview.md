# Integrations overview

Kubb を CLI 以外の場所（Kubb Studio、CI build、ビルドツール plugin、openapi-import、AI アシスタント）から実行する。すべて同じ `kubb.config.ts` を使う。

## Signature / Usage

ビルドツール連携は `kubb` に同梱の `unplugin-kubb` 経由で、`kubb.config.ts` を単一の `config` オブジェクトとして受け取り、ツールのビルド時に生成する。

| 区分 | 連携 | 内容 |
|------|------|------|
| Studio | Kubb Studio | ローカルプロジェクトを接続し、生成ファイルをブラウザーでレビュー |
| CI | CI builds | GitHub Actions・GitLab CI・任意の CI から pull request ごとにインストール可能な package を公開 |
| Build tools | Vite / webpack / Rollup / Rolldown / Rspack / esbuild / Farm / Nuxt / Astro | Vite・webpack・Rollup・Rolldown・Rspack・esbuild・Farm・Nuxt・Astro のビルド開始時に生成。それぞれ `kubb/vite` `kubb/webpack` `kubb/rollup` `kubb/rolldown` `kubb/rspack` `kubb/esbuild` `kubb/farm` `kubb/nuxt` `kubb/astro` から import |
| TypeScript | openapi-import | `*.openapi.yaml` を TypeScript で import し、生成ファイルなしで plugin の出力を型チェック |
| AI assistants | Claude Code / Cursor など | CLI または Kubb Studio 経由で Kubb を実行（公式 `docs/5.x/ai`） |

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

- Source: https://kubb.dev/docs/5.x/integrations/overview （kubb@5.40.0 の docs/5.x/integrations/overview.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): 公式の overview はカードと図のみのページになり、CI snapshots / GitHub Actions / GitLab CI の 3 カードは「CI builds」に統合、AI assistants カードが追加された。openapi-import の「experimental」表記は 5.40.0 のカード文に無い。下の「Import a spec」節と import パスは 5.20.0 の overview の記述を残しており（5.40.0 の overview には無い）、最新は openapi-import ページと build-tools の公式ページを参照。changelog に個別記録なし
- Vite・Nuxt・Astro はビルド時のみ生成する。開発サーバーを起動する前に `kubb generate` を実行する
- バンドラー連携は `defineConfig` と同じ既定値を適用し、ビルド中に `output.format` / `output.lint` / `output.postGenerate` を実行する。サマリーは表示するが `json` / `file` / `html` reporter は実行しない（原文は reference/configuration の Defaults を参照）
- Migration (5.11 → 5.20): the 5.11.0 docs said bundler integrations apply fewer defaults than the CLI (no Markdown parser, no reporters, no `output.postGenerate`); the 5.20.0 docs state the opposite for defaults and `postGenerate` as above. The changelog records generating once per build in every bundler (5.9.0, #4266) and the `kubb generate` summary after a build (5.9.4, #4293), but not the defaults change itself.
- 本ページはオーバービュー。ビルドツール別ページ（vite / webpack / rollup / rolldown / rspack / esbuild / farm / nuxt / astro）はこのカテゴリには含まれない

## Related

- [studio.md](./studio.md)
- [ci.md](./ci.md)
- [github-actions.md](./github-actions.md)
- [gitlab.md](./gitlab.md)
- [openapi-import.md](./openapi-import.md)
- [unplugin.md](../helpers/unplugin.md)
