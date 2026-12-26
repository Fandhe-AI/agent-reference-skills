---
name: tanstack-start
description: >
  TanStack Start (TanStack Router ベースのフルスタック React フレームワーク、
  @tanstack/react-start) の API リファレンス。Next.js とは別フレームワーク。
  createServerFn (validator / handler), createMiddleware, server routes,
  createServerOnlyFn / createIsomorphicFn、SSR / selective SSR / SPA mode /
  static prerendering / ISR、
  TanStack Query 連携 (setupRouterSsrQueryIntegration)、Vitest テスト、hosting。
  ルーティングは tanstack-router スキルを参照。
user-invocable: false
---

# TanStack Start リファレンス

TanStack Start (`@tanstack/react-start`) の API ドキュメントを蒸留したスキル。
ユーザーのタスクに応じて適切な README.md を読み、そこから個別ファイルへ辿ること。

対象 `@tanstack/react-start` 1.170.3 (npm `latest`、2026-12-23 公開。1.169 系は初の stable)。docs は TanStack/router のタグ `release-2026-12-23-1819` (commit `e3bf958`、取得日 2026-12-26) に pin。旧 pin `release-2026-12-05-1858` 比の `docs/start` の差分は 3 ファイル (server-entry-point の streaming 選択、hosting の Railway 節の改稿、migrate-from-next-js の codemod 追記) のみで反映済み。差分の無いページは旧 pin 時点の内容のまま (一部ページの Source 行は旧タグ `release-2026-11-08-0104` / `release-2026-12-05-1858` を指すが、その後の `docs/start` の変更は上記と `release-2026-12-05-1858` で追従した分のみ)。
ルーティングは tanstack-router スキル、`useQuery` / `QueryClient` 自体は tanstack-query スキルを参照（本スキルは Start 側の SSR 連携のみ）。

## ディレクトリ構成

```text
skills/tanstack-start/
  SKILL.md
  references/
    getting-started/
      README.md
      overview.md
      getting-started.md
      build-from-scratch.md
      comparison.md
      start-vs-nextjs.md
      migrate-from-next-js.md
      migrate-from-release-candidate.md
      testing.md
      tutorial-reading-writing-file.md
      tutorial-fetching-external-api.md
    server/
      README.md
      routing.md
      execution-model.md
      code-execution-patterns.md
      import-protection.md
      path-aliases.md
      environment-variables.md
      server-functions.md
      streaming-data-from-server-functions.md
      server-components.md
      static-server-functions.md
      environment-functions.md
      middleware.md
      error-boundaries.md
      server-routes.md
    rendering/
      README.md
      hydration-errors.md
      deferred-hydration.md
      selective-ssr.md
      spa-mode.md
      static-prerendering.md
      isr.md
      server-entry-point.md
      client-entry-point.md
      early-hints.md
      cdn-asset-urls.md
    deployment/
      README.md
      cloudflare-workers.md
      netlify.md
      railway.md
      nitro.md
      vercel.md
      node-docker.md
      bun.md
      appwrite-sites.md
      observability.md
      hosting.md
      production-checklist.md
    auth-data-styling/
      README.md
      authentication-overview.md
      authentication-server-primitives.md
      authentication.md
      databases.md
      css-styling.md
      tailwind-integration.md
      rendering-markdown.md
      seo.md
      geo.md
      tanstack-query.md
  samples/
    README.md
    basic-app.md
    server-function-crud.md
    api-route.md
    auth-middleware.md
    ssr-data-loading.md
    streaming.md
    spa-mode.md
    selective-ssr.md
    static-prerendering.md
    deploy-cloudflare.md
    deploy-vercel-nitro.md
    tailwind-setup.md
    environment-functions.md
    tanstack-query-ssr.md
  scripts/
    README.md
    create-project.md
    install.md
    dev-build.md
    deploy.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| プロジェクトの概要・セットアップ手段の比較・Next.js との違いを知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| 手動セットアップの手順・Next.js からの移行手順を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| ファイルベースストレージ・外部 API 呼び出しのチュートリアルを追いたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| Vitest でのテスト（`tanstackStart()` をテスト設定に入れる、client / server テスト、サーバーファンクションのモック。experimental） | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| RC からの移行（removed APIs: `useSession` / `.inputValidator` / `nitro-v2-vite-plugin`、error / response の挙動変更） | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| `createServerFn` / `.validator` / `.handler`・static server functions・サーバーファンクションからのストリーミング | server | [references/server/README.md](references/server/README.md) |
| `createMiddleware`・`server.handlers`（raw HTTP エンドポイント）・エラーバウンダリ | server | [references/server/README.md](references/server/README.md) |
| 実行モデル（isomorphic 既定の境界）・`createServerOnlyFn` / `createIsomorphicFn` / `createClientOnlyFn`・import protection | server | [references/server/README.md](references/server/README.md) |
| React Server Components (RSC)・file-based routing の入口（ルーティング詳細は TanStack Router スキル）・path aliases・environment variables | server | [references/server/README.md](references/server/README.md) |
| Selective SSR / SPA mode / Static Prerendering / ISR の設定 | rendering | [references/rendering/README.md](references/rendering/README.md) |
| ハイドレーションエラーの原因・対策、deferred hydration | rendering | [references/rendering/README.md](references/rendering/README.md) |
| server entry / client entry・early hints・CDN asset URL の設定 | rendering | [references/rendering/README.md](references/rendering/README.md) |
| Cloudflare Workers / Netlify / Vercel / Node / Bun / Docker へのデプロイ | deployment | [references/deployment/README.md](references/deployment/README.md) |
| Railway / Appwrite Sites へのデプロイ、Nitro のビルド/デプロイ層、Observability の統合 | deployment | [references/deployment/README.md](references/deployment/README.md) |
| ホスティング先の選定・本番リリース前チェックリスト | deployment | [references/deployment/README.md](references/deployment/README.md) |
| 認証の設計（OAuth, CSRF, レート制限）・ログイン/ログアウト実装。session は iron-session + `getCookie` / `setCookie`（組み込み `useSession` は無し） | auth-data-styling | [references/auth-data-styling/README.md](references/auth-data-styling/README.md) |
| TanStack Query 連携（SSR dehydrate / hydrate、リクエスト単位の `QueryClient`、`setupRouterSsrQueryIntegration`） | auth-data-styling | [references/auth-data-styling/README.md](references/auth-data-styling/README.md) |
| データベース連携・Tailwind CSS 導入・CSS スタイリング方針 | auth-data-styling | [references/auth-data-styling/README.md](references/auth-data-styling/README.md) |
| Markdown レンダリング・SEO（meta/JSON-LD/sitemap）・GEO 対応 | auth-data-styling | [references/auth-data-styling/README.md](references/auth-data-styling/README.md) |
| 典型的な使い方・実装パターンを確認したい | samples | [samples/README.md](samples/README.md) |
| インストール・ビルド・デプロイのコマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
