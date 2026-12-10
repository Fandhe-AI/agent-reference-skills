---
source: https://tanstack.com/router/latest/docs/eslint/eslint-plugin-router
---

# ESLint

Configure `@tanstack/eslint-plugin-router` to enforce route-definition best practices. Install first (see `install.md`).

## Configure Flat Config (ESLint 9.0+)

```js
import pluginRouter from '@tanstack/eslint-plugin-router'

export default [
  ...pluginRouter.configs['flat/recommended'],
  // Any other config...
]
```

## Configure for React

Projects using `@tanstack/react-router` add the React-only rule `no-unselected-router-state` with `flat/react-recommended` (legacy: `plugin:@tanstack/eslint-plugin-router/react-recommended`). With type-aware linting (`parserOptions.projectService: true`), `flat/react-recommended-type-checked` (legacy: `.../react-recommended-type-checked`) also enables `prefer-structural-sharing`.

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

## Configure Legacy Config (`.eslintrc`)

```json
{
  "extends": ["plugin:@tanstack/eslint-plugin-router/recommended"]
}
```

## Notes

- Rules: `@tanstack/router/create-route-property-order`, `@tanstack/router/no-unselected-router-state` (React only), `@tanstack/router/prefer-structural-sharing` (React only, requires type information)
- `flat/recommended` / `recommended` contain only framework-agnostic rules. Use `flat/recommended` with `@tanstack/solid-router` / `@tanstack/vue-router`
- Source: https://github.com/TanStack/router/blob/release-2026-12-05-1858/docs/router/eslint/eslint-plugin-router.md (pinned release-2026-12-05-1858, retrieved 2026-12-10)
- When using `@typescript-eslint`'s type-checked rulesets, configure the `only-throw-error` rule to allow TanStack Router's `Redirect` and `NotFoundError` exceptions, to avoid conflicts between the plugins
