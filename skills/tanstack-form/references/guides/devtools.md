---
source: https://tanstack.com/form/latest/docs/framework/react/guides/devtools
---

# Devtools

Inspect form state with TanStack Devtools and the TanStack Form plugin.

## Signature / Usage

```bash
npm i @tanstack/react-devtools
npm i @tanstack/react-form-devtools
```

Render `TanStackDevtools` at the root of the application:

```tsx
import { TanStackDevtools } from '@tanstack/react-devtools'

import App from './App'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />

    <TanStackDevtools />
  </StrictMode>,
)
```

Add the form plugin:

```tsx
import { TanStackDevtools } from '@tanstack/react-devtools'
import { formDevtoolsPlugin } from '@tanstack/react-form-devtools'

import App from './App'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />

    <TanStackDevtools plugins={[formDevtoolsPlugin()]} />
  </StrictMode>,
)
```

## Notes

- Source: https://github.com/TanStack/form/blob/@tanstack/react-form@1.33.6/docs/framework/react/guides/devtools.md (tag @tanstack/react-form@1.33.6, commit 9e4588b; retrieved 2026-12-23)
- The official command has no `-D` flag, although [Installation](../getting-started/installation.md) describes the adapter as a dev dependency.
- See [TanStack Devtools](https://tanstack.com/devtools/latest/docs/quick-start) for configuration, and the [devtools example](https://tanstack.com/form/latest/docs/framework/react/examples/devtools).

## Related

- [Debugging](./debugging.md)
- [Installation](../getting-started/installation.md)
