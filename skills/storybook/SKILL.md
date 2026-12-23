---
name: storybook
description: >
  Storybook 11 (UI カタログ) リファレンス。story, CSF 4 (旧 CSF Next / CSF Factories), args, argTypes, TS 7.1, docgenTsconfig,
  decorators, play function, interaction tests, autodocs, main.ts / preview.ts, docgenServer,
  アドオン (a11y, controls, viewport, themes), Vitest addon, test-runner (10.x のみ),
  agent skills, storybook skills / tools CLI, MCP server, components manifest,
  アドオン作成, upgrade / migration (10 → 11)。
user-invocable: false
---

# Storybook リファレンス

Storybook 公式ドキュメントを網羅した API リファレンススキル。
ユーザーのタスクに応じて適切な README.md を読み、そこから個別ファイルへ辿ること。

対象: Storybook 11.1.0 (出典: storybookjs/storybook タグ v11.1.0 の docs/、取得日 2026-12-23)。11.0.3 → 11.1.0 の docs/ 差分を反映して本文を編集したページは Source を v11.1.0 に更新した。Source が v11.0.3 / v10.6.x のままのページは今回未編集で、その版・取得日が取得記録（`main.js|mjs|ts` の表記だけの差分など、本文へ反映していない差分を含むことがある）。

版差の読み方: Storybook 11 の docs は CSF 4 (`preview.meta()` / `meta.story()` / `definePreview` / `defineMain`) を主表記とし、CSF 3 は将来削除予定。references の一部のコード例は CSF 3 / `Preview` 型の形のままで、動作はするが主表記ではない。`@storybook/test-runner` は 11 で削除（`references/writing-tests/test-runner.md` は 10.x 参考）。`features.experimentalDocgenServer` は `docgenServer`（既定で有効）に改名、`features.changeDetection` / `experimentalReview` は削除（常時有効）。`storybook ai setup` は `storybook skills setup` に改名。11.1 は Svelte の docgen が TypeScript 7.1 に対応し（`svelte-vite` / `sveltekit` の公式ページは未対応の記述のまま。React は 11.0.3 時点で対応済み）、React は `storybook init` / `upgrade` が `typescript@^7.1` を追加・引き上げる。また、`typescript.docgenTsconfig`（11.0.4 で追加、既定 `'auto'`）で docgen の program の範囲を選ぶ。移行は `references/releases/migration-guide.md`（10 → 11）と `migration-guide-from-older-version.md`（9 → 10.6、8 → 9.1 を保持）。

## ディレクトリ構成

```text
skills/storybook/
  SKILL.md
  references/
    get-started/
      README.md
      browse-stories.md
      frameworks.md
      install.md
      setup.md
      whats-a-story.md
      why-storybook.md
      frameworks/
        README.md
        angular.md
        angular-vite.md
        nextjs.md
        nextjs-vite.md
        preact-vite.md
        react-native-web-vite.md
        react-vite.md
        react-webpack5.md
        svelte-vite.md
        sveltekit.md
        tanstack-react.md
        vue3-vite.md
        web-components-vite.md
    writing-stories/
      README.md
      args.md
      build-pages.md
      csf.md
      csf-api.md
      csf-upgrade.md
      decorators.md
      loaders.md
      mocking-modules.md
      mocking-network-requests.md
      mocking-providers.md
      multiple-components.md
      naming-and-hierarchy.md
      parameters.md
      play-function.md
      tags.md
      typescript.md
    writing-tests/
      README.md
      accessibility-testing.md
      in-ci.md
      interaction-testing.md
      portable-stories.md
      snapshot-testing.md
      stories-in-end-to-end-tests.md
      test-coverage.md
      test-runner.md   # 11 で削除 (10.x 参考ページ)
      vitest-addon.md
      vitest-addon-migration-guide.md
      visual-testing.md
    writing-docs/
      README.md
      autodocs.md
      build-documentation.md
      code-panel.md
      doc-blocks.md
      mdx.md
    essentials/
      README.md
      actions.md
      backgrounds.md
      controls.md
      highlight.md
      measure-and-outline.md
      toolbars-and-globals.md
      viewport.md
    configure/
      README.md
      addons.md
      change-detection.md
      compilers.md
      environment-variables.md
      eslint-plugin.md
      features-and-behavior.md
      frameworks.md
      frameworks-feature-support.md
      images-and-assets.md
      sidebar-and-urls.md
      story-layout.md
      story-rendering.md
      styling-and-css.md
      telemetry.md
      theming.md
      typescript.md
    builders/
      README.md
      builder-api.md
      vite.md
      webpack.md
    sharing/
      README.md
      design-integrations.md
      embed.md
      package-composition.md
      publish-storybook.md
      storybook-composition.md
    api/
      README.md
      arg-types.md
      cli-options.md
      new-frameworks.md
      parameters.md
      main-config/
        README.md
        addons.md
        babel.md
        babel-default.md
        build.md
        core.md
        docs.md
        env.md
        features.md
        framework.md
        indexers.md
        log-level.md
        manager-head.md
        preview-annotations.md
        preview-body.md
        preview-head.md
        refs.md
        security.md
        static-dirs.md
        stories.md
        story-sorts.md
        swc.md
        tags.md
        typescript.md
        vite-final.md
        webpack-final.md
      doc-blocks/
        README.md
        arg-types.md
        canvas.md
        color-palette.md
        controls.md
        description.md
        icon-gallery.md
        markdown.md
        meta.md
        primary.md
        source.md
        stories.md
        story.md
        subtitle.md
        table-of-contents.md
        title.md
        typeset.md
        unstyled.md
        use-of.md
      portable-stories/
        README.md
        jest.md
        playwright.md   # 10.6.0 で削除済み (履歴ページ)
        vitest.md
    ai/
      README.md
      agents-md.md
      best-practices.md
      connect.md
      manifests.md
      mcp-server.md
      mcp-server-api.md
      overview.md
      published-storybook.md
      skill-component-docs.md
      skill-setup.md
      skill-test-stories.md
      skill-ui-review.md
      skill-write-stories.md
    addons/
      README.md
      addon-knowledge-base.md
      addon-migration-guide.md
      addon-types.md
      addons-api.md
      configure-addons.md
      install-addons.md
      integration-catalog.md
      introduction.md
      writing-addons.md
      writing-presets.md
    releases/
      README.md
      feature-lifecycle.md
      migration-guide.md
      migration-guide-from-older-version.md
      upgrading.md
  samples/
    README.md
    accessibility-testing.md
    args-composition.md
    autodocs.md
    basic-story.md
    decorators.md
    global-styles-setup.md
    loaders.md
    parameters.md
    play-function.md
  scripts/
    README.md
    addons.md
    build.md
    cli.md
    install.md
    sandbox.md
    test.md
    upgrade.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| インストール、セットアップ、フレームワーク選択、ストーリーとは何か | get-started | [references/get-started/README.md](references/get-started/README.md) |
| CSF 4 (Component Story Format)、CSF 3 → 4 アップグレード、Args、Decorators、Play function、Loaders、Tags、Mocking、TypeScript | writing-stories | [references/writing-stories/README.md](references/writing-stories/README.md) |
| Interaction テスト、A11y テスト、Visual テスト、Vitest addon (移行含む)、test-runner (11 で削除、10.x 参考)、E2E でのストーリー利用、CI、テストカバレッジ | writing-tests | [references/writing-tests/README.md](references/writing-tests/README.md) |
| Autodocs、MDX、Doc Blocks、ドキュメントビルド、Code Panel | writing-docs | [references/writing-docs/README.md](references/writing-docs/README.md) |
| Actions、Controls、Viewport、Backgrounds、Toolbars、Highlight | essentials | [references/essentials/README.md](references/essentials/README.md) |
| CSS、TypeScript、Theming、Telemetry、環境変数、サイドバー、アドオン登録、コンパイラー、変更検出 (change detection)、ESLint plugin、フレームワーク別機能対応表 | configure | [references/configure/README.md](references/configure/README.md) |
| Vite、Webpack、Builder API | builders | [references/builders/README.md](references/builders/README.md) |
| Storybook の公開・共有、デザインツール連携、Composition、埋め込み | sharing | [references/sharing/README.md](references/sharing/README.md) |
| ArgTypes、Parameters、CLI オプション (`skills` / `tools` を含む)、新フレームワーク追加 (CSF 本体は writing-stories) | api | [references/api/README.md](references/api/README.md) |
| main.js / main.ts の framework、stories、storySorts (story-sorts)、addons、features (docgenServer 等)、babel、security 等の設定 | api/main-config | [references/api/main-config/README.md](references/api/main-config/README.md) |
| Canvas、Source、Meta、Controls 等の Doc Block コンポーネント | api/doc-blocks | [references/api/doc-blocks/README.md](references/api/doc-blocks/README.md) |
| Vitest・Jest での Portable Stories (Playwright 版は 10.6.0 で削除済み) | api/portable-stories | [references/api/portable-stories/README.md](references/api/portable-stories/README.md) |
| エージェント連携 (skills: setup / component-docs / write-stories / test-stories / ui-review)、AGENTS.md、Storybook MCP server (@storybook/addon-mcp)、components manifest、公開 Storybook の MCP | ai | [references/ai/README.md](references/ai/README.md) |
| アドオンのインストール・設定・自作、presets、Addon API | addons | [references/addons/README.md](references/addons/README.md) |
| アップグレード、移行ガイド (10→11、9→10、8→9)、feature lifecycle | releases | [references/releases/README.md](references/releases/README.md) |
| フレームワーク別セットアップ (Next.js / TanStack React / Angular Vite / Vue / SvelteKit 等) | get-started/frameworks | [references/get-started/frameworks/README.md](references/get-started/frameworks/README.md) |
| 典型的な使い方・実装例を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンド・ビルド・テスト実行・アップグレードを知りたい | scripts | [scripts/README.md](scripts/README.md) |
