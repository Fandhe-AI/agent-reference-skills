# ドメイン

## 概要

特定のフレームワーク・環境に対応したルール群を一括管理する機能。依存関係から自動検出。

## 設定方法

```json
{
  "linter": {
    "domains": {
      "react": "recommended"   // 推奨ルールのみ
      // "react": "all"        // 全ルール
      // "react": "none"       // 無効
    }
  }
}
```

## 利用可能なドメイン

### フレームワーク・ライブラリ

| ドメイン | 対象 | 説明 |
|---------|------|------|
| react | react >= 16.0.0 | React 固有の問題検出（フック、コンポーネント構造） |
| reactNative | react-native >= 0.60.0 | For React Native (detects runtime problems such as text rendered outside `<Text>`). Configuration key is `reactNative` |
| next | next >= 14.0.0 | Next.js 向け（非同期クライアントコンポーネント、スクリプト最適化） |
| vue | vue >= 3.0.0 | Vue 3 テンプレート構文・コンポーネント検証 |
| svelte | svelte >= 3.0.0 | Svelte フレームワーク固有ルール |
| solid | solid >= 1.0.0 | Solid フレームワーク固有ルール（React ドメインと競合あり） |
| qwik | @builder.io/qwik >= 1.0.0 / @qwik.dev/core >= 2.0.0 | Qwik 最適化パターン |
| astro | astro >= 1.0.0 | Astro 固有ルール（全て nursery） |
| tailwind | tailwindcss >= 4.0.0 | Tailwind CSS-specific rules (all nursery) |
| tanstackQuery | @tanstack/react-query >= 4.0.0 / @tanstack/preact-query >= 5.0.0 / @tanstack/solid-query >= 4.0.0 / @tanstack/svelte-query >= 4.0.0 / @tanstack/vue-query >= 4.0.0 | TanStack Query-specific rules (all nursery) |

### テスト・品質保証

| ドメイン | 対象 | 説明 |
|---------|------|------|
| test | jest >= 26.0.0 / mocha >= 8.0.0 / ava >= 2.0.0 / vitest >= 1.0.0 | テスト汎用ルール（ライブラリ自動検出） |
| playwright | @playwright/test >= 1.0.0 | Playwright テスト向け |

### インフラ・開発ツール

| ドメイン | 対象 | 説明 |
|---------|------|------|
| project | — | モジュールグラフ分析（未宣言依存・循環参照検出） |
| types | — | 型推論エンジン（浮遊 Promise 検出・条件式冗長性） |
| turborepo | turbo >= 1.0.0 | モノレポ環境変数管理 |
| drizzle | drizzle-orm >= 0.9.0 | Safe DB ORM operations (WHERE clause validation, misuse of the outer db object inside a transaction, etc.) |
| convex | convex >= 1.0.0 | Convex-specific rules (`collect` and `process.env` in queries, access control, argument validators, etc.; all nursery) |
| github | — | GitHub Actions-specific rules (`useGithubActionsWorkflowName` / `useGithubActionsWorkflowJobName` / `useGithubActionsWorkflowStepName`; all nursery). Added in 2.6.12 |
| biomePlugin | — | For authoring Biome JS plugins (encourages efficient use of the plugin API). Not auto-enabled, so enable it explicitly in the configuration (all nursery) |

## 特徴

- **自動検出**: 依存関係からドメインを自動判定
- **グローバル認識**: テスト用グローバル変数（test, expect 等）を自動認識
- **パフォーマンス**: Project ドメインはプロジェクト全体スキャンのため処理負荷増加

## Notes

- All 19 domains (astro / biomePlugin / convex / drizzle / github / next / playwright / project / qwik / react / reactNative / solid / svelte / tailwind / tanstackQuery / test / turborepo / types / vue). 2.6 added biomePlugin / convex / tanstackQuery, and the tailwind auto-detection condition changed from tailwindcss >= 3.0.0 to >= 4.0.0. Configuration keys are lowerCamelCase (`reactNative` / `biomePlugin` / `tanstackQuery`); `reactnative` in the 2.5 official example was corrected to `reactNative` in the 2.6 official example (confirmed with configuration_schema.json of 2.6.10)
- 2.6.12 added the `github` domain ("Use this domain with GitHub actions."). The official page lists no dependencies that enable it automatically. It also added rules to the `playwright` / `solid` / `types` / `vue` domains
- The official page states at the top of each domain that Biome automatically enables the recommended rules when the dependency is present. biomePlugin is not auto-enabled. The `github` section has no such statement
- astro / biomePlugin / convex / github / svelte / tailwind / tanstackQuery have only nursery rules (the official page notes "No recommended rules"; drizzle / playwright / reactNative have recommended rules on the 2.6.10 official page, so the earlier "all nursery" description is corrected), so specifying `"recommended"` enables no rules. Enable individual rules explicitly
- types ドメインは project 同様にプロジェクト全体をスキャンし、型推論エンジンを有効化する
- Source: https://biomejs.dev/linter/domains/ (website commit b83164e00b, 2.6.12, retrieved 2026-12-23)
