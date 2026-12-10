---
source: https://vite.dev/guide/api-environment-plugins#registering-safe-modules
---

# Registering Safe Modules (addSafeModule)

During dev, a plugin can call `this.environment.addSafeModule(id)` to allow a resolved module ID to be loaded outside `server.fs.allow`.

## Signature / Usage

```ts
import type { Plugin } from 'vite'

// runtimeId is a normalized absolute path, optionally with a query.
// runtimeUrl is the URL to insert into the transformed code.
function runtimePlugin(runtimeId: string, runtimeUrl: string): Plugin {
  return {
    name: 'plugin-runtime',
    transform: {
      filter: { code: '__RUNTIME_URL__' },
      handler(code) {
        if (this.environment.mode === 'dev') {
          this.environment.addSafeModule(runtimeId)
        }
        return code.replaceAll('__RUNTIME_URL__', JSON.stringify(runtimeUrl))
      },
    },
  }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `addSafeModule(id)` | `(id: string) => void` | Register a resolved module ID as safe to load in this environment, even outside `server.fs.allow`. `server.fs.deny` still applies. Call from the plugin's `transform` hook when it adds a reference to the module. |

## Notes

- For filesystem modules, pass a normalized absolute path, optionally with a query. Use Vite's `normalizePath` utility to normalize filesystem paths.
- The method registers both the full ID and the path with its query and hash removed. Other query variants must be registered separately.
- When a plugin adds a reference that Vite cannot discover through import analysis, register the referenced ID in the same `transform` hook so that the referenced module passes the access check when it is requested later.
- Added in Vite 8.4 (announced with the allow-list based file serve check, `server.fs.strict: 'extended'`); the 8.4.2 `vite` package declares `addSafeModule(id: string): void` on `DevEnvironment` (`dist/node/index.d.ts`).
- Source: https://vite.dev/guide/api-environment-plugins#registering-safe-modules (docs at tag `v8.4.2`, fetched 2026-12-10)

## Related

- [server.fs.strict / allow / deny](../config-dev/server-fs.md)
- [DevEnvironment class](./dev-environment-class.md)
- [Per-environment Hooks / configEnvironment](./per-environment-hooks.md)
