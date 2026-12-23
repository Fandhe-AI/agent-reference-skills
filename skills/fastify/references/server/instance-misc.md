---
source: https://fastify.dev/docs/latest/Reference/Server/
---

# Instance Miscellaneous Properties

Remaining top-level instance properties: the underlying Node server, the logger, the Fastify version, the raw router lookup, and the frozen initial configuration snapshot.

## Signature / Usage

```js
const fastify = require('fastify')({ https: { allowHTTP1: true, key, cert }, logger: { level: 'trace' } })
console.log(fastify.initialConfig)
fastify.routing(req, res)
```

## Options / Props

| Name | Description |
|------|-------------|
| `server` | `.server` — the Node core `http.Server`/`https.Server` object returned by the factory function. Intended only for attaching listeners; misuse can break Fastify features. |
| `log` | `.log` — the logger instance (see `Logging.md`, `errors-logging` category). |
| `version` | `.version` — the Fastify version of the instance, used for plugin compatibility checks. |
| `routing` | `.routing(req, res)` — accesses the internal router's `lookup` method directly, matching a raw request to its handler. |
| `initialConfig` | `.initialConfig` — a frozen, read-only object of the options passed to the factory function; setting a property throws. |

## Notes

- `initialConfig` exposes: `connectionTimeout`, `keepAliveTimeout`, `handlerTimeout`, `bodyLimit`, `caseSensitive`, `http2`, `https` (boolean or `{ allowHTTP1 }`), `disableRequestLogging`, `onProtoPoisoning`, `onConstructorPoisoning`, `pluginTimeout`, `requestIdHeader`, `requestIdLogLabel`, `http2SessionTimeout`, and a nested `routerOptions` object (`allowUnsafeRegex`, `buildPrettyMeta`, `caseSensitive`, `compile`, `constraints`, `defaultRoute`, `ignoreDuplicateSlashes`, `ignoreTrailingSlash`, `maxParamLength`, `onBadUrl`, `querystringParser`, `useSemicolonDelimiter`).
- When `routerOptions` is passed, `initialConfig.routerOptions` reports the value the router uses for each of these options, including a deprecated top-level router option that `routerOptions` does not set.
- Source: https://raw.githubusercontent.com/fastify/fastify/v5.12.10/docs/Reference/Server.md (tag v5.12.10, fetched 2026-12-23)
- Migration (v5 → v6): `initialConfig` no longer exposes `disableRequestLogging` or `requestIdLogLabel`. (v6 is a prerelease: 6.0.0-alpha.7, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-alpha.7/docs/Reference/Server.md (fetched 2026-12-23). See [migration-v6](../guides/migration-v6.md).

## Related

- [Instance Lifecycle](./instance-lifecycle.md)
- [Router Options](./router-options.md)
