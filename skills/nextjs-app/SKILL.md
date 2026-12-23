---
name: nextjs-app
description: >
  Next.js App Router 専用 API リファレンス（Pages Router 非対応）。
  Server Components, Server Actions, layout / page / loading / error,
  dynamic / parallel / intercepting routes, Metadata API (generateMetadata),
  Cache Components, use cache, revalidatePath / revalidateTag / updateTag,
  next/image・next/font・next/link, cookies / headers, next.config.js,
  proxy（旧 middleware）, Turbopack。インフラ・ISR は vercel スキル。
user-invocable: false
---

## 対象バージョン

対象 Next.js v16.5.3（2026-12-17 リリース、npm `latest`）。出典: https://nextjs.org/docs/app 、原本 vercel/next.js tag v16.5.3 `docs/01-app/`。v16.5.1 からの docs 差分（`docs/` と `errors/`）を反映済み。`## Notes` の Source 行が `(v16.5.1)` のページは差分反映時に版表記を据え置いたもの。`scripts/cli.md` / `scripts/bundle-analyzer.md` / `scripts/codemod.md` と Source 行が `(v16.4.6)` のページは v16.5.1 以降で未再確認（未追従）。

### 16.5.2 のセキュリティ修正

`next` 16.0.0〜16.5.1 が対象、16.5.2 で修正（15 系の修正版は 15.5.31）。16 系は 16.5.2 以上へ更新する。各 ID は advisory へのリンク。

| GHSA | 深刻度 | 影響 |
| --- | --- | --- |
| [GHSA-4f2j-f7g9-g3gf](https://github.com/vercel/next.js/security/advisories/GHSA-4f2j-f7g9-g3gf) | High | Vercel 上で、Server Action の redirect 連鎖によるプラットフォーム認証ヘッダーの漏えい |
| [GHSA-rq6j-fh97-5944](https://github.com/vercel/next.js/security/advisories/GHSA-rq6j-fh97-5944) | High | 静的配信ディレクトリと重なる `distDir` でビルド成果物と Server Action 暗号鍵が公開（self-host） |
| [GHSA-88fg-wmqf-r2vf](https://github.com/vercel/next.js/security/advisories/GHSA-88fg-wmqf-r2vf) | High | streaming する Route Handler への `HEAD` で DoS（self-host） |
| [GHSA-8887-pcm3-cj28](https://github.com/vercel/next.js/security/advisories/GHSA-8887-pcm3-cj28) | High | 細工した TIFF による画像最適化の DoS（self-host） |
| [GHSA-7v27-pfr2-q832](https://github.com/vercel/next.js/security/advisories/GHSA-7v27-pfr2-q832) | High | `images.remotePatterns` で許可した攻撃者管理ホストの PNG による DoS（self-host） |
| [GHSA-v7pf-f7p7-pj9g](https://github.com/vercel/next.js/security/advisories/GHSA-v7pf-f7p7-pj9g) | Moderate | 攻撃者が影響できる `<Link href>` の prefetch による XSS |
| [GHSA-v3w4-h9c5-whmh](https://github.com/vercel/next.js/security/advisories/GHSA-v3w4-h9c5-whmh) | Moderate | query 条件付き matcher の proxy 認可が query パラメーターの重複で回避 |
| [GHSA-ccxq-p9j9-rxm5](https://github.com/vercel/next.js/security/advisories/GHSA-ccxq-p9j9-rxm5) | Moderate | Turbopack の `next/font/google` が侵害された CA を信頼し続ける |

16 系より前の対象範囲（いずれも 15.5.29 以下、修正版 15.5.31）の下限は advisory ごとに異なる。

- 13.0.0 以降（13〜15 系）: GHSA-4f2j-f7g9-g3gf
- 15.0.0 以降: GHSA-rq6j-fh97-5944、GHSA-ccxq-p9j9-rxm5
- 15.2.1 以降: GHSA-v7pf-f7p7-pj9g（15 系は `experimental.clientSegmentCache` 有効時のみ）
- 15.5.0 以降: その他の 4 件

## 対象範囲

本スキルは Next.js の **App Router（`app/` ディレクトリ）専用**のリファレンスである。
Pages Router（`pages/` ディレクトリ、`getStaticProps` / `getServerSideProps` / `getInitialProps` 等）は対象外。
Pages Router からの移行手順のみ `references/guides/app-router-migration.md` に含む。

プラットフォームの実行挙動（Vercel の CDN・ISR インフラ・Edge 実行環境・デプロイ設定）は `vercel` スキルが担当する。
本スキルは「App Router でどう書くか（API 仕様・ファイル規約）」に徹する。

## ディレクトリ構成

```text
skills/nextjs-app/
  SKILL.md
  references/
    getting-started/
      README.md
      installation.md
      project-structure.md
      layouts-and-pages.md
      linking-and-navigating.md
      server-and-client-components.md
      fetching-data.md
      mutating-data.md
      caching.md
      revalidating.md
      error-handling.md
      css.md
      images.md
      fonts.md
      metadata-and-og-images.md
      route-handlers.md
      proxy.md
      deploying.md
      upgrading.md
    guides/
      README.md
      adopting-partial-prefetching.md
      agent-upgrade.md
      ai-agents.md
      ai-models.md
      analytics.md
      background-jobs.md
      app-router-migration.md
      authentication.md
      authentication-with-cache-components.md
      backend-for-frontend.md
      building.md
      caching-without-cache-components.md
      cdn-caching.md
      ci-build-caching.md
      client-side-data-fetching.md
      client-side-data-fetching-swr.md
      client-side-data-fetching-tanstack-query.md
      codemods.md
      content-security-policy.md
      css-in-js.md
      custom-webpack.md
      custom-server.md
      cypress.md
      data-security.md
      debugging.md
      devtools.md
      deploying-to-platforms.md
      draft-mode.md
      environment-variables.md
      forms.md
      from-create-react-app.md
      from-vite.md
      how-revalidation-works.md
      incremental-static-regeneration.md
      incremental-static-regeneration-cache-components.md
      instant-navigation.md
      instrumentation.md
      interactive-apps.md
      internationalization.md
      jest.md
      json-ld.md
      keeping-pages-static.md
      lazy-loading.md
      local-development.md
      mcp.md
      mdx.md
      memory-usage.md
      migrating-to-cache-components.md
      multi-tenant.md
      multi-zones.md
      offline-support.md
      open-telemetry.md
      optimizing-prefetching.md
      optimizing-the-static-shell.md
      package-bundling.md
      playwright.md
      ppr-platform-guide.md
      prefetching.md
      preserving-ui-state.md
      preventing-flash-before-hydration.md
      production-checklist.md
      progressive-web-apps.md
      public-static-pages.md
      redirecting.md
      react-introspection.md
      request-insights.md
      rendering-philosophy.md
      runtime-prefetching.md
      sass.md
      scripts.md
      self-hosting.md
      server-actions.md
      server-and-client-boundary.md
      single-page-applications.md
      static-exports.md
      streaming.md
      tailwind-v3-css.md
      testing.md
      third-party-libraries.md
      turbopack-migration.md
      version-14.md
      version-15.md
      version-16.md
      videos.md
      view-transitions.md
      vitest.md
    api-reference/
      functions/
        README.md
        after.md
        cacheLife.md
        cacheTag.md
        catchError.md
        unstable_catchError.md
        connection.md
        cookies.md
        draftMode.md
        fetch.md
        forbidden.md
        generateImageMetadata.md
        generateMetadata.md
        generateSitemaps.md
        generateStaticParams.md
        generateViewport.md
        headers.md
        ImageResponse.md
        image-optimizer-transform.md
        io.md
        navigation.md
        NextRequest.md
        NextResponse.md
        not-found.md
        permanentRedirect.md
        prefetch.md
        redirect.md
        refresh.md
        revalidatePath.md
        revalidateTag.md
        root-params.md
        unauthorized.md
        unstable_cache.md
        unstable_noStore.md
        unstable_rethrow.md
        updateTag.md
        useLinkStatus.md
        use-offline.md
        use-params.md
        usePathname.md
        use-server-inserted-html.md
        useReportWebVitals.md
        useRouter.md
        use-search-params.md
        use-selected-layout-segment.md
        use-selected-layout-segments.md
        userAgent.md
      file-conventions/
        README.md
        default.md
        dynamic-routes.md
        error.md
        forbidden.md
        instrumentation.md
        instrumentation-client.md
        intercepting-routes.md
        layout.md
        loading.md
        mdx-components.md
        not-found.md
        page.md
        parallel-routes.md
        proxy.md
        proxy-go.md
        public-folder.md
        route.md
        route-go.md
        route-groups.md
        src-folder.md
        template.md
        unauthorized.md
        metadata.md
        metadata/
          README.md
          app-icons.md
          manifest.md
          opengraph-image.md
          robots.md
          sitemap.md
        route-segment-config.md
        route-segment-config/
          README.md
          dynamicParams.md
          ensureStatic.md
          instant.md
          maxDuration.md
          preferredRegion.md
          prefetch.md
          runtime.md
      components/
        README.md
        font.md
        form.md
        image.md
        link.md
        script.md
      directives/
        README.md
        use-cache.md
        use-cache-private.md
        use-cache-remote.md
        use-client.md
        use-server.md
      config/
        README.md
        overview.md
        agent-features.md
        images.md
        headers-redirects-rewrites.md
        routing.md
        build-output.md
        caching.md
        bundling.md
        react-experimental.md
        dev-environment.md
        deployment.md
        env-and-checks.md
        typescript.md
        eslint.md
        create-next-app.md
        next-cli.md
      misc/
        README.md
        adapters.md
        adapters-configuration.md
        adapters-creating-an-adapter.md
        adapters-api-reference.md
        adapters-testing-adapters.md
        adapters-routing-with-next-routing.md
        adapters-implementing-ppr-in-an-adapter.md
        adapters-immutable-static-assets.md
        adapters-runtime-integration.md
        adapters-invoking-entrypoints.md
        adapters-output-types.md
        adapters-routing-information.md
        adapters-use-cases.md
        edge-runtime.md
        turbopack.md
  samples/
    README.md
    server-component-data-fetching.md
    server-actions-form.md
    dynamic-route-static-params.md
    route-file-conventions.md
    route-handler-get-post.md
    metadata-and-og-image.md
    on-demand-revalidation.md
    streaming-with-suspense.md
    parallel-intercepting-routes-modal.md
  scripts/
    README.md
    install.md
    cli.md
    codemod.md
    telemetry.md
    info.md
    bundle-analyzer.md
    env.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. まず対象が **App Router** の話題か確認する（Pages Router の API は本スキル対象外）
2. 下記マッピング表でタスクに対応するカテゴリを探す
3. そのカテゴリの README.md（`references/{category}/README.md` または `samples/README.md` / `scripts/README.md`）を参照して目的のページを特定する
4. 該当ページの `.md` を Read して詳細を確認する
5. デプロイ先の CDN 挙動・ISR インフラ・Edge 実行環境など**プラットフォーム側の話題**は `vercel` スキルを参照する

## タスク → カテゴリ マッピング

### 基本概念・セットアップ

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| プロジェクトを新規作成したい、フォルダ構成を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| ページ・レイアウトの作り方、Server/Client Components の使い分けを知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| データ取得・データ更新（Server Actions）の基本を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| CSS・画像・フォント最適化、metadata の基本を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |

### 機能別ガイド・運用

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| Server Actions でフォームを実装したい、認証・国際化を実装したい | guides | [references/guides/README.md](references/guides/README.md) |
| ISR・Draft Mode・ストリーミング・PPR を使いたい | guides | [references/guides/README.md](references/guides/README.md) |
| Cache Components への移行、Partial Prefetching・instant navigation を導入したい（migrating-to-cache-components, adopting-partial-prefetching, instant-navigation, optimizing-prefetching, keeping-pages-static） | guides | [references/guides/README.md](references/guides/README.md) |
| クライアント側データ取得（SWR / TanStack Query 連携）を実装したい | guides | [references/guides/README.md](references/guides/README.md) |
| AI コーディングエージェント連携（ai-agents, react-introspection, mcp, agent-upgrade, config の agent-features）を設定したい | guides | [references/guides/README.md](references/guides/README.md) |
| Route Handler から AI モデルを呼びたい（ai-models、AI SDK / AI Gateway） | guides | [references/guides/README.md](references/guides/README.md) |
| webpack 設定を Turbopack へ移行したい（turbopack-migration） | guides | [references/guides/README.md](references/guides/README.md) |
| Jest/Vitest/Playwright/Cypress でテストしたい | guides | [references/guides/README.md](references/guides/README.md) |
| Pages Router / CRA / Vite からの移行、バージョンアップ手順を知りたい | guides | [references/guides/README.md](references/guides/README.md) |
| マルチテナント・マルチゾーン構成、本番前チェックリストを確認したい | guides | [references/guides/README.md](references/guides/README.md) |

### 関数 API

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `cookies` / `headers` / `redirect` / `notFound` の使い方を知りたい | api-reference/functions | [references/api-reference/functions/README.md](references/api-reference/functions/README.md) |
| `revalidatePath` / `revalidateTag` / `updateTag` / `unstable_cache` でキャッシュ制御したい | api-reference/functions | [references/api-reference/functions/README.md](references/api-reference/functions/README.md) |
| `generateMetadata` / `generateStaticParams` / `generateViewport` を書きたい | api-reference/functions | [references/api-reference/functions/README.md](references/api-reference/functions/README.md) |
| `useRouter` / `usePathname` / `useSearchParams` / `useParams` / `useServerInsertedHTML`（CSS-in-JS レジストリ）を使いたい | api-reference/functions | [references/api-reference/functions/README.md](references/api-reference/functions/README.md) |
| ランタイム処理の遅延（`navigation` / `prefetch` / `io`）、`catchError`、`next/root-params`、`use-offline` を使いたい | api-reference/functions | [references/api-reference/functions/README.md](references/api-reference/functions/README.md) |

### ファイル規約

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `layout` / `page` / `loading` / `error` / `template` / `default` の役割を知りたい | api-reference/file-conventions | [references/api-reference/file-conventions/README.md](references/api-reference/file-conventions/README.md) |
| Dynamic Routes / Route Groups / Parallel Routes / Intercepting Routes を実装したい | api-reference/file-conventions | [references/api-reference/file-conventions/README.md](references/api-reference/file-conventions/README.md) |
| `route.ts` でカスタム API エンドポイントを作りたい | api-reference/file-conventions | [references/api-reference/file-conventions/README.md](references/api-reference/file-conventions/README.md) |
| favicon/manifest/robots/sitemap/OG 画像のファイル規約を知りたい | api-reference/file-conventions | [references/api-reference/file-conventions/metadata/README.md](references/api-reference/file-conventions/metadata/README.md) |
| 静的出力を必須にしたい（`ensureStatic` / `instant`）、`prefetch` / `dynamicParams` / `runtime` / `preferredRegion` / `maxDuration` を設定したい | api-reference/file-conventions | [references/api-reference/file-conventions/route-segment-config/README.md](references/api-reference/file-conventions/route-segment-config/README.md) |

### 組み込みコンポーネント・ディレクティブ

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `next/image` / `next/font` / `next/link` / `Form` / `next/script` を使いたい | api-reference/components | [references/api-reference/components/README.md](references/api-reference/components/README.md) |
| `use client` / `use server` / `use cache` の使い分けを知りたい | api-reference/directives | [references/api-reference/directives/README.md](references/api-reference/directives/README.md) |

### 設定・ツール

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `next.config.js` のオプション（images, headers/redirects/rewrites, routing, caching 等）を調べたい | api-reference/config | [references/api-reference/config/README.md](references/api-reference/config/README.md) |
| TypeScript / ESLint 設定、`create-next-app` / `next` CLI（設定リファレンス）を調べたい | api-reference/config | [references/api-reference/config/README.md](references/api-reference/config/README.md) |
| `next` CLI・`create-next-app` の実行コマンドをコピペしたい | scripts | [scripts/README.md](scripts/README.md) |
| デプロイアダプター（adapters）を作成・設定したい | api-reference/misc | [references/api-reference/misc/README.md](references/api-reference/misc/README.md) |
| Edge Runtime の制約、Turbopack の設定を知りたい | api-reference/misc | [references/api-reference/misc/README.md](references/api-reference/misc/README.md) |

### 実例・コマンド

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| 典型的な使い方を知りたい（データ取得、Server Actions フォーム、Route Handler、metadata、モーダル等） | samples | [samples/README.md](samples/README.md) |
| インストール・CLI・codemod・テレメトリ・バンドル解析コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |

### 補足

| タスク | 参照先 |
| --- | --- |
| Vercel の CDN・ISR インフラ・Edge 実行環境・デプロイ設定を知りたい | `vercel` スキル |
