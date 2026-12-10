---
source: https://tanstack.com/router/latest/docs/eslint/eslint-plugin-router
---

# eslint-plugin-router

TanStack Router's own ESLint plugin, enforcing best practices and helping avoid common mistakes.

## Signature / Usage

```js
// eslint.config.js (flat config)
import pluginRouter from '@tanstack/eslint-plugin-router'

export default [
  ...pluginRouter.configs['flat/recommended'],
]
```

```json
// legacy .eslintrc
{
  "extends": ["plugin:@tanstack/eslint-plugin-router/recommended"]
}
```

```js
// React projects (@tanstack/react-router): framework-agnostic rules + React-only rules
import pluginRouter from '@tanstack/eslint-plugin-router'

export default [
  ...pluginRouter.configs['flat/react-recommended'],
]
```

```json
// legacy .eslintrc, React projects
{
  "extends": ["plugin:@tanstack/eslint-plugin-router/react-recommended"]
}
```

```js
// React + type-aware ESLint (parserOptions.projectService: true); adds prefer-structural-sharing
import tseslint from 'typescript-eslint'
import pluginRouter from '@tanstack/eslint-plugin-router'

export default [
  ...tseslint.configs.recommendedTypeChecked,
  ...pluginRouter.configs['flat/react-recommended-type-checked'],
  {
    languageOptions: {
      parserOptions: {
        projectService: true,
      },
    },
  },
  {
    files: ['**/*.{js,mjs,cjs}'],
    ...tseslint.configs.disableTypeChecked,
    rules: {
      ...tseslint.configs.disableTypeChecked.rules,
      '@tanstack/router/prefer-structural-sharing': 'off',
    },
  },
  // Any other config...
]
```
## Notes

- Installed as a separate dev dependency: `@tanstack/eslint-plugin-router`.
- Provides three rules: `@tanstack/router/create-route-property-order`, `@tanstack/router/no-unselected-router-state` (React only) and `@tanstack/router/prefer-structural-sharing` (React only, type-checked).
- Configs: `flat/recommended` / `recommended` (framework-agnostic rules), `flat/react-recommended` / `react-recommended` (adds `no-unselected-router-state`), `flat/react-recommended-type-checked` / `react-recommended-type-checked` (adds `prefer-structural-sharing`). Projects using `@tanstack/solid-router` or `@tanstack/vue-router` should use `flat/recommended`.
- Source: https://github.com/TanStack/router/blob/release-2026-12-05-1858/docs/router/eslint/eslint-plugin-router.md (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [create-route-property-order](./create-route-property-order.md)
- [no-unselected-router-state](./no-unselected-router-state.md)
- [prefer-structural-sharing](./prefer-structural-sharing.md)
