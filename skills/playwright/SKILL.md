---
name: playwright
description: >
  Playwright v1.66 (E2E / コンポーネントテストフレームワーク) リファレンス。
  test, expect, page, locator, getByRole / getByText / getByLabel / getByTestId / getByRef、
  toBeVisible, click, fill, route, mock, fixtures、playwright.config.ts、
  auth 永続化、Credentials (passkeys / WebAuthn)、WebStorage、WebMCP、
  Playwright MCP / playwright-cli、trace viewer、screencast、test locks (-exclusive-)、
  failures reporter、codegen、UI モード。
user-invocable: false
---

# Playwright E2E テストフレームワーク リファレンス

Playwright の全 API ドキュメントを網羅したスキル。
ユーザーのタスクに応じて適切な README.md を読み、そこから個別ファイルへ辿ること。

対象: Playwright v1.66.1（出典 microsoft/playwright v1.66.1 タグの docs/src、取得 2026-12-23）。v1.65.1（記録が v1.64.1 のページは v1.64.1）との差分があったページ（retries / configuration / web-server / projects / global-setup / reporters / parallelism / annotations / fixtures / browser-context / locator / page / request / screencast / tracing / locators / emulation / actions / aria-snapshots / dialogs-downloads / videos / api-testing / evaluate / browsers / ci / trace-viewer / cli / playwright-cli / mcp）のみ v1.66.1 で更新した。他のページは `Source:` 行の版のまま。samples は v1.65 / v1.66 の破壊的変更の影響が無いことを確認し、dialog-handling / configuration の Notes のみ更新した。

## ディレクトリ構成

```text
skills/playwright/
  SKILL.md
  references/
    getting-started/
      README.md
      ci.md
      running-and-debugging.md
      writing-tests.md
    test-runner/
      README.md
      annotations.md
      configuration.md
      fixtures.md
      global-setup.md
      parallelism.md
      projects.md
      reporters.md
      retries.md
      sharding.md
      timeouts.md
      web-server.md
    core-concepts/
      README.md
      actions.md
      assertions.md
      auto-waiting.md
      emulation.md
      frames.md
      isolation.md
      locators.md
      pages.md
    guides/
      README.md
      accessibility.md
      api-testing.md
      aria-snapshots.md
      authentication.md
      best-practices.md
      clock.md
      dialogs-downloads.md
      events.md
      mock-apis.md
      mock-browser-apis.md
      navigations.md
      network.md
      parameterize.md
      pom.md
      screenshots.md
      videos.md
      visual-testing.md
      webview2.md
    tooling/
      README.md
      cli.md
      codegen.md
      mcp.md
      playwright-cli.md
      test-agents.md
      trace-viewer.md
      ui-mode.md
    advanced/
      README.md
      browsers.md
      chrome-extensions.md
      component-testing.md
      evaluate.md
      service-workers.md
      typescript.md
    api/
      README.md
      assertions.md
      browser-context.md
      credentials.md
      locator.md
      page.md
      request.md
      screencast.md
      tracing.md
      web-storage.md
      webmcp.md
  samples/
    README.md
    accessibility-testing.md
    api-testing.md
    authentication.md
    basic-test.md
    codegen.md
    configuration.md
    custom-fixtures.md
    device-emulation.md
    dialog-handling.md
    locators.md
    network-mocking.md
    page-object-model.md
    parameterized-tests.md
    visual-testing.md
  scripts/
    README.md
    install.md
    cli.md
    generate.md
    debug.md
    ci.md
    mcp-cli.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| テスト作成の基本、最初のテスト、CI セットアップ、デバッグ実行 | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| playwright.config.ts、fixtures、annotations、parallelism (shuffle)、sharding、retries (retryStrategy、条件付き retries)、project webServer、timeouts、test locks | test-runner | [references/test-runner/README.md](references/test-runner/README.md) |
| locators (locateOnlyVisible)、assertions、actions、auto-waiting、emulation、frames、isolation | core-concepts | [references/core-concepts/README.md](references/core-concepts/README.md) |
| 認証、ネットワークモック、API テスト、ビジュアルテスト、POM、アクセシビリティ、ベストプラクティス、クロック制御、ナビゲーション、スクリーンショット、動画録画、API モック、WebView2 | guides | [references/guides/README.md](references/guides/README.md) |
| CLI コマンド、codegen、trace viewer、UI mode、test agents、Playwright MCP、playwright-cli (エージェント向け CLI) | tooling | [references/tooling/README.md](references/tooling/README.md) |
| TypeScript、ブラウザ管理、Chrome 拡張、コンポーネントテスト、evaluate、service workers | advanced | [references/advanced/README.md](references/advanced/README.md) |
| Page、Locator、BrowserContext、APIRequestContext、Assertions クラス API、Credentials (passkeys)、WebStorage、WebMCP、Screencast、Tracing (HAR) | api | [references/api/README.md](references/api/README.md) |
| 典型的な使い方を知りたい、実装サンプルを参照したい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンド・CI 実行・デバッグコマンド・MCP / playwright-cli コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
