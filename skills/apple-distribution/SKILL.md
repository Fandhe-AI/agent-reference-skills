---
name: apple-distribution
description: >
  App Store Connect API 4.6.1 (REST) アプリ配布リファレンス。JWT 認証,Retention Messaging,Apps,Builds,Bundle IDs,
  Certificates,Devices,Provisioning Profiles,TestFlight (Beta Groups / Testers),Sandbox Testers,
  App Review,App Replacement,In-App Purchases,Subscriptions,Promotional Offers,Sales Reports,Webhooks,
  Xcode Cloud,Alternative Distribution,Game Center,Custom Product Pages,Phased Release,Analytics。
user-invocable: false
---

本スキルは **App Store Connect API (REST)** を中心としたアプリ配布・収益化のリファレンスです。JWT 認証から TestFlight ベータ配布、In-App Purchases・Subscriptions の管理、売上レポートの取得まで網羅しています。

対象バージョン: App Store Connect API 4.6.1（2026-11-18 公開、2026-12-10 取得。変更は multiseat の招待ホスト・ボリューム価格帯・価格変更プレビュー・年齢レーティング属性で、`release-notes.md` / `apps.md` / `app-infos.md` / `subscriptions.md` に反映。4.6 は 2026-11-14 取得、4.5.1 以前のページは 2026-10-16 取得のまま、Apple DocC JSON 出典: https://developer.apple.com/documentation/appstoreconnectapi ）。2026-12-24 に OpenAPI 仕様 4.6.1（https://developer.apple.com/sample-code/app-store-connect/app-store-connect-openapi-specification.zip ）と照合し、食い違う記述を修正。`app-replacement/` は App Store Connect API ではなく配布時の entitlement で、2026-12-26 取得（iOS / iPadOS。リファレンスは 27.1、告知は 27.2 以降と記載）。

## ディレクトリ構成

```text
skills/apple-distribution/
  SKILL.md
  references/
    app-replacement/          # App Replacement entitlement (App Store Connect API の外)
      README.md
      app-replacement.md
    asc-api-core/
      README.md
      creating-api-keys.md
      generating-tokens.md
      revoking-api-keys.md
      rate-limits.md
      release-notes.md
      apps.md
      app-infos.md
      app-store-versions.md
      builds.md
      bundle-ids.md
      certificates.md
      devices.md
      profiles.md
      users.md
      pagination.md
      error-handling.md
      uploading-assets.md
    asc-testflight-iap/
      README.md
      beta-groups.md
      beta-testers.md
      beta-app-review.md
      builds-beta.md
      beta-build-localizations.md
      in-app-purchases.md
      subscriptions.md
      subscription-groups.md
      promotional-offers.md
      app-price-points.md
      sales-finance-reports.md
      win-back-offers.md
      retention-messaging.md
      promoted-purchases.md
      iap-subscription-versions.md
    asc-app-store/
      README.md
      customer-reviews.md
      customer-review-responses.md
      custom-product-pages.md
      app-events.md
      review-submissions.md
      app-store-review-details.md
      phased-releases.md
      release-requests.md
      app-availability-pre-orders.md
      app-store-version-experiments.md
      territories.md
    asc-app-asset-library/
      README.md
      understanding-the-app-asset-library.md
      image-assets.md
      video-assets.md
      placements.md
      reference-data.md
      migrating-to-the-app-asset-library.md
    asc-users-access-extra/
      README.md
      sandbox-testers.md
      user-invitations.md
    asc-provisioning-extra/
      README.md
      bundle-id-capabilities.md
      merchant-ids.md
      pass-type-ids.md
    asc-webhooks/
      README.md
      configuring-webhook-notifications.md
      webhook-deliveries.md
      webhook-events.md
      webhook-pings.md
      webhooks.md
    asc-xcode-cloud/
      README.md
      artifacts.md
      build-actions.md
      build-runs.md
      issues.md
      macos-versions.md
      products.md
      test-results.md
      workflows.md
      xcode-versions.md
    asc-alternative-distribution/
      README.md
      alternative-distribution-domains.md
      alternative-distribution-keys.md
      alternative-distribution-packages.md
      configuring-alternative-marketplaces.md
      configuring-web-distribution.md
      marketplace-search-configurations.md
      notifications.md
    asc-game-center/
      README.md
      game-center-activities.md
      game-center-achievements.md
      game-center-app-versions.md
      game-center-challenges.md
      game-center-details.md
      game-center-groups.md
      game-center-leaderboard-sets.md
      game-center-leaderboards.md
      game-center-matchmaking-rules.md
    asc-reporting-extra/
      README.md
      analytics-report-requests.md
      analytics-reports-instances-segments.md
      diagnostic-signatures-logs.md
      power-performance-metrics.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 旧アプリの利用者を新アプリへ移行する (App Replacement entitlement) | app-replacement | [references/app-replacement/README.md](references/app-replacement/README.md) |
| API キーの作成・失効、JWT トークン生成、レート制限、リリースノート | asc-api-core | [references/asc-api-core/README.md](references/asc-api-core/README.md) |
| Apps・App Infos・App Store Versions の取得・更新 | asc-api-core | [references/asc-api-core/README.md](references/asc-api-core/README.md) |
| Builds の一覧取得・管理、Bundle IDs / Certificates / Devices / Profiles の操作 | asc-api-core | [references/asc-api-core/README.md](references/asc-api-core/README.md) |
| Users のロール管理、ページネーション、エラー処理、アセットのアップロード | asc-api-core | [references/asc-api-core/README.md](references/asc-api-core/README.md) |
| Beta Groups / Testers の作成・招待、TestFlight ビルド配布 | asc-testflight-iap | [references/asc-testflight-iap/README.md](references/asc-testflight-iap/README.md) |
| Beta App Review の提出、Beta Build Localizations の管理 | asc-testflight-iap | [references/asc-testflight-iap/README.md](references/asc-testflight-iap/README.md) |
| In-App Purchases・Subscriptions・Subscription Groups の設定 | asc-testflight-iap | [references/asc-testflight-iap/README.md](references/asc-testflight-iap/README.md) |
| Promotional Offers・App Price Points の設定、Sales/Finance Reports の取得 | asc-testflight-iap | [references/asc-testflight-iap/README.md](references/asc-testflight-iap/README.md) |
| Retention Messaging (解約時メッセージ・Retention Offers) の設定・審査提出、Win-back Offers・Promoted Purchases の設定、IAP / Subscription のバージョン管理 | asc-testflight-iap | [references/asc-testflight-iap/README.md](references/asc-testflight-iap/README.md) |
| カスタマーレビューの取得・レビューへの返信、Custom Product Pages・In-App Events の管理 | asc-app-store | [references/asc-app-store/README.md](references/asc-app-store/README.md) |
| Review Submissions の提出、App Store Review Details、段階的リリース (Phased Release)・手動リリース | asc-app-store | [references/asc-app-store/README.md](references/asc-app-store/README.md) |
| 提供地域・予約注文 (Pre-Orders) の設定、製品ページ最適化 (Experiments)、Territories の取得 | asc-app-store | [references/asc-app-store/README.md](references/asc-app-store/README.md) |
| スクリーンショット・App Preview・In-App Event メディアのアップロードと配置 | asc-app-asset-library | [references/asc-app-asset-library/README.md](references/asc-app-asset-library/README.md) |
| 配置 (Placements) の順序変更、仕様の確認 (reference data)、スクリーンショットセットからの移行 | asc-app-asset-library | [references/asc-app-asset-library/README.md](references/asc-app-asset-library/README.md) |
| Sandbox Testers での IAP テスト、チームへの User Invitations 送付 | asc-users-access-extra | [references/asc-users-access-extra/README.md](references/asc-users-access-extra/README.md) |
| Bundle ID Capabilities の有効化、Merchant ID (Apple Pay)、Pass Type IDs (Wallet) の管理 | asc-provisioning-extra | [references/asc-provisioning-extra/README.md](references/asc-provisioning-extra/README.md) |
| Webhook の設定・購読イベント確認、配信履歴の確認、テスト ping の送信 | asc-webhooks | [references/asc-webhooks/README.md](references/asc-webhooks/README.md) |
| Xcode Cloud の Workflows / Build Runs / Build Actions の管理、Artifacts / Test Results / Issues の取得 | asc-xcode-cloud | [references/asc-xcode-cloud/README.md](references/asc-xcode-cloud/README.md) |
| EU の Alternative Marketplace / Web Distribution の設定、配布パッケージ・検索設定の管理 | asc-alternative-distribution | [references/asc-alternative-distribution/README.md](references/asc-alternative-distribution/README.md) |
| Game Center の Achievements / Leaderboards / Challenges / Matchmaking Rules の設定 | asc-game-center | [references/asc-game-center/README.md](references/asc-game-center/README.md) |
| Analytics レポートリクエスト、診断ログ・電力/パフォーマンス指標の取得 | asc-reporting-extra | [references/asc-reporting-extra/README.md](references/asc-reporting-extra/README.md) |
