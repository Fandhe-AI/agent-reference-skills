---
source: https://tanstack.com/router/latest/docs/eslint/eslint-plugin-router
---

# ESLint

Configure `@tanstack/eslint-plugin-router` to enforce route-definition best practices. Install first (see `install.md`).

## Flat Config を設定する（ESLint 9.0+）

```js
import pluginRouter from '@tanstack/eslint-plugin-router'

export default [
  ...pluginRouter.configs['flat/recommended'],
  // Any other config...
]
```

## React 向け Config を設定する

`@tanstack/react-router` を使うプロジェクトは `flat/react-recommended`（Legacy は `plugin:@tanstack/eslint-plugin-router/react-recommended`）で React 専用ルール `no-unselected-router-state` を追加する。型情報付き lint（`parserOptions.projectService: true`）では `flat/react-recommended-type-checked`（Legacy は `.../react-recommended-type-checked`）で `prefer-structural-sharing` も有効になる。

```js
import pluginRouter from '@tanstack/eslint-plugin-router'

export default [
  ...pluginRouter.configs['flat/react-recommended'],
  // Any other config...
]
```

```json
{
  "extends": ["plugin:@tanstack/eslint-plugin-router/react-recommended"]
}
```

## Legacy Config を設定する（`.eslintrc`）

```json
{
  "extends": ["plugin:@tanstack/eslint-plugin-router/recommended"]
}
```

## Notes

- Rules: `@tanstack/router/create-route-property-order`, `@tanstack/router/no-unselected-router-state`（React のみ）, `@tanstack/router/prefer-structural-sharing`（React のみ・型情報必須）
- `flat/recommended` / `recommended` は framework 非依存ルールのみ。`@tanstack/solid-router` / `@tanstack/vue-router` では `flat/recommended` を使う
- Source: https://github.com/TanStack/router/blob/release-2026-12-05-1858/docs/router/eslint/eslint-plugin-router.md（pin release-2026-12-05-1858、取得 2026-12-10）
- When using `@typescript-eslint`'s type-checked rulesets, configure the `only-throw-error` rule to allow TanStack Router's `Redirect` and `NotFoundError` exceptions, to avoid conflicts between the plugins
