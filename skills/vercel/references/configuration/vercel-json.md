# vercel.json

Static JSON configuration file for overriding Vercel project defaults. Place in the project root. Supports all properties listed below. Use only one config file: `vercel.json`, `vercel.ts` **or** `vercel.toml`.

## Signature / Usage

```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "buildCommand": "next build",
  "cleanUrls": true,
  "trailingSlash": false,
  "rewrites": [{ "source": "/about", "destination": "/about-our-company.html" }]
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `$schema` | `string` | — | URL to enable IDE autocomplete and schema validation |
| `buildCommand` | `string \| null` | — | Override the Build Command (also overrides `build` in `package.json`) |
| `bunVersion` | `"1.4.x" \| "1.x"` | — | Use Bun runtime (Beta, all plans) instead of Node.js for Vercel Functions and Routing Middleware not using the Edge runtime. Vercel manages Bun minor versions; `1.4.x` and `1.x` are the only valid values |
| `cleanUrls` | `boolean` | `false` | Remove `.html` extensions and redirect extension-based paths with 308 |
| `crons` | `Cron[]` | — | Schedule cron jobs for the production deployment |
| `schedules` | `Object` | — | Named schedules (public beta); see [schedules](#schedules-public-beta) below |
| `devCommand` | `string \| null` | — | Override the Development Command |
| `fluid` | `boolean` | — | Enable Fluid compute per-deployment (enabled by default for new projects since April 2025) |
| `framework` | `string \| null` | — | Override the Framework Preset slug (use `null` for "Other") |
| `functions` | `Record<GlobPattern, FunctionConfig>` | — | Configure Vercel Function memory, duration, runtime per glob |
| `headers` | `HeaderRule[]` | — | Add custom HTTP response headers |
| `ignoreCommand` | `string \| null` | — | Override the Ignored Build Step command (exit 0 = skip build, exit 1 = build) |
| `images` | `ImagesConfig` | — | Configure Vercel Image Optimization API |
| `installCommand` | `string \| null` | — | Override the Install Command (empty string skips install) |
| `outputDirectory` | `string \| null` | — | Override the build Output Directory |
| `public` | `boolean` | — | No longer supported; can cause deployment failures. Remove it from `vercel.json` |
| `proxy` | `{entrypoint, matcher?}` | — | Explicitly configure the file built as Routing Middleware (see `proxy` below) |
| `redirects` | `RedirectRule[]` | — | Redirect requests to different URLs |
| `bulkRedirectsPath` | `string` | — | Path to a CSV/JSON/JSONL file (or folder) of bulk redirects |
| `regions` | `string[]` | `["iad1"]` | Deploy functions to specific Vercel regions |
| `functionFailoverRegions` | `string[]` | — | Failover regions for functions (Enterprise) |
| `rewrites` | `RewriteRule[]` | — | Rewrite (proxy) requests to different paths or external URLs |
| `routes` | `RouteRule[]` | — | Low-level PCRE-based routing rules |
| `skipMiddlewareRequestBody` | `boolean` | `false` | Skip forwarding the client request body to Routing Middleware, reducing Fast Origin Transfer and potentially TTFB. Vercel Functions and rewrite targets still receive the body |
| `trailingSlash` | `boolean \| undefined` | `undefined` | `true` = add slash, `false` = remove slash, `undefined` = no redirect |

### `crons` item

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `path` | `string` | Yes | Path to invoke (must start with `/`). Max 512 chars |
| `schedule` | `string` | Yes | Cron expression. Max 256 chars |

### `functions` value

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `runtime` | `string` | No | npm package of a Community Runtime (e.g. `vercel-php@0.5.2`) |
| `memory` | `number` | No | MB of memory (unavailable with Fluid compute — set in dashboard instead) |
| `maxDuration` | `number \| "max"` | No | Max seconds per invocation, integer from `1` to the plan maximum. `"max"` resolves to the plan maximum at deploy time (not to the extended max duration beta) |
| `supportsCancellation` | `boolean` | No | Support request cancellation (Node.js runtime only) |
| `includeFiles` | `string` | No | Glob of files to bundle into the function |
| `excludeFiles` | `string` | No | Glob of files to exclude from the bundle |
| `regions` | `string[]` | No | Override project-level `regions` for this function |
| `functionFailoverRegions` | `string[]` | No | Override project-level failover regions for this function |

### `headers` item

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `source` | `string` | Yes | Path pattern (excluding querystring) |
| `headers` | `{key: string, value: string}[]` | Yes | Response headers to add |
| `has` | `HasObject[]` | No | Condition: apply only when these properties are **present** |
| `missing` | `HasObject[]` | No | Condition: apply only when these properties are **absent** |

### `redirects` item

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `source` | `string` | Yes | Incoming path pattern |
| `destination` | `string` | Yes | Target absolute path or external URL |
| `permanent` | `boolean` | No | `true` = 308, `false` = 307 (default `true`) |
| `statusCode` | `number` | No | Explicit status code; mutually exclusive with `permanent` |
| `has` | `HasObject[]` | No | Conditional redirect based on presence |
| `missing` | `HasObject[]` | No | Conditional redirect based on absence |

### `rewrites` item

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `source` | `string` | Yes | Incoming path pattern |
| `destination` | `string` | Yes | Target path or external URL |
| `has` | `HasObject[]` | No | Apply only when properties are present |
| `missing` | `HasObject[]` | No | Apply only when properties are absent |

### `images` config

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `sizes` | `number[]` | Yes | Allowed image widths |
| `localPatterns` | `{pathname: string, search: string}[]` | No | Allowed local path patterns |
| `remotePatterns` | `RemotePattern[]` | No | Allowed external domains/paths |
| `minimumCacheTTL` | `number` | No | Cache TTL in seconds for optimized images |
| `qualities` | `number[]` | No | Allowed quality values |
| `formats` | `("image/avif" \| "image/webp")[]` | No | Output formats |
| `dangerouslyAllowSVG` | `boolean` | No | Allow SVG input (default `false`) |
| `contentSecurityPolicy` | `string` | No | CSP header for optimized images |
| `contentDispositionType` | `"inline" \| "attachment"` | No | `Content-Disposition` header value |

### `HasObject`

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `type` | `"header" \| "cookie" \| "query" \| "host"` | Yes | Which part of the request to check |
| `key` | `string` | Yes (except `host`) | Key to match |
| `value` | `string \| object` | No | Value to match; object supports `pre`, `suf`, `eq`, `neq`, `inc`, `ninc`, `re` |

### `proxy` fields

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `entrypoint` | `string` | Yes | Routing Middleware entrypoint relative to the project root; must be an existing file. TypeScript/JavaScript: a path ending in `.ts` or `.js` (e.g. `src/proxy.ts`). Python: a `module:attribute` ASGI/WSGI value (e.g. `proxy:proxy`) |
| `matcher` | `string \| string[]` | No | Path matcher(s) starting with `/` selecting which requests run the middleware. Without it the middleware runs on every request |

```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "proxy": {
    "entrypoint": "proxy.ts",
    "matcher": "/api/:func*"
  }
}
```

### `routes` item (extra fields)

| Name | Type | Description |
|------|------|-------------|
| `src` / `dest` / `status` | aliases `source` / `destination` / `statusCode` | Aliases for consistency with `rewrites` / `redirects` / `headers` |
| `env` | `string[]` | Whitelist of env var names whose values replace `$VAR` / `${VAR}` in `dest` at request time (unset variables stay literal) |
| `transforms` | `Transform[]` | `type`: `request.query`, `request.headers`, `response.headers` or `request.path`; `op`: `append`, `set`, `delete`; `target.key` (string or matcher object with `eq`, `neq`, `inc`, `ninc`, `pre`, `suf`, `gt`, `gte`, `lt`, `lte`); `args`; `env` (max 64 entries, expands `$VAR` in `args`) |

### `bulkRedirectsPath` fields

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `source` | `string` | Yes | Incoming path or URL. Max 2048 chars |
| `destination` | `string` | Yes | Target path or URL. Max 2048 chars |
| `permanent` | `boolean` | No | Default `false` (307) |
| `statusCode` | `integer` | No | 301, 302, 303, 307, or 308 |
| `caseSensitive` | `boolean` | No | Default `false` |
| `preserveQueryParams` | `boolean` | No | Default `false` |

### schedules (public beta)

Each key of the `schedules` object is a schedule name (1 to 256 characters; renaming a key deletes the old schedule and creates a new one). Set exactly one target: `function`, `path`, `topic`, or `entrypoint`.

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `schedule` | `string` | — | Five-field cron expression evaluated in `timezone`; required unless declared in code |
| `timezone` | `string` | `UTC` | IANA timezone |
| `jitter` | `integer` | 1 min (Pro, Enterprise), 15 min (Hobby) | Jitter window in minutes, 1 to 15; Hobby always uses 15 |
| `function` | `string` | — | Function identifier (path under `.vercel/output/functions` without `.func`) of a private function whose only trigger is `schedule/v1beta` |
| `path` | `string` | — | Path on the deployment to request; starts with `/`, up to 512 characters |
| `requestMethod` | `"GET" \| "POST"` | `POST` | HTTP method for `path`; only valid with `path` |
| `topic` | `string` | — | Vercel Queues topic to publish to |
| `perimeter` | `string` | — | Egress Firewall perimeter ID; only valid with `entrypoint` per the configuration page (private beta; the release notes below also mention `image`) |

`service`, `root`, `entrypoint`, `runtime`, `run`, `bindings`, and `publishContainerImages` are also accepted; see the Schedules configuration page. To keep an existing Cron Job route handler, use `path` with `"requestMethod": "GET"` and remove the matching `crons` entry in the same change (keeping both runs the route twice). New production schedules start active even if you disabled Cron Jobs, so omit jobs you want to keep paused. If `CRON_SECRET` is set, path schedules send it as a `Bearer` token, so keep the check while the route is public.

```json title="vercel.json"
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "schedules": {
    "daily-report": {
      "schedule": "0 9 * * *",
      "path": "/api/daily-report",
      "requestMethod": "GET"
    },
    "cleanup": {
      "schedule": "0 * * * *",
      "path": "/api/cleanup",
      "requestMethod": "GET"
    }
  }
}
```

## Notes

- `proxy`: TypeScript/JavaScript entrypoints run on Node.js, or Bun when `bunVersion` is set; Python entrypoints run on the Python runtime; the middleware must use the same runtime as the app. In TS/JS the matcher can instead be exported as `config.matcher` from the entrypoint. Set per-function options with `functions` keyed by the entrypoint path (e.g. `"proxy.ts": { "maxDuration": 10 }`)
- `routes` `request.path` transform: only `op: "set"` with a single string `args` (must start with `/`, no `//host`, no query string, no whitespace or control characters); it overrides the path the runtime sees (`req.url`), does not change route selection, and is last-write-wins across matching routes. Inside a service's own `routes` it changes the path the service observes
- Deprecated `routes` properties: `handle` (use `rewrites`), `important` (use `redirects` / `headers`), `override` (use `rewrites`)
- `crons`: Cron Jobs are described as a legacy feature to be migrated to Schedules (timezones, private function and queue targets, runtime creation). Schedules are in public beta (changelog 2026-11-05); existing jobs migrate automatically after June 30, 2027, once Schedules is generally available, with no action required; the `crons` key and `vercel crons` keep working (changelog 2026-12-17)
- `bunVersion`: if `package.json` sets `engines.node` and no Bun version, `engines.node` takes precedence; the build warns and functions run on Node.js. Remove `engines.node` to run on Bun
- `public`: the validator no longer accepts it; remove the key
- Legacy properties still supported but deprecated: `name`, `version`, `alias`, `scope`, `env`, `build.env`, `builds`
- Cannot use `functions` and `builds` together; `builds` is legacy
- `bunVersion` (`"1.4.x"` or `"1.x"`) with Next.js ISR requires `bun run --bun` in the `build` and `dev` scripts in `package.json` (e.g. `bun run --bun next build`)
- `skipMiddlewareRequestBody` (changelog 2026-10-08): enable only if your Routing Middleware does not read or access the request body; redeploy for the change to take effect. Also available in `vercel.ts`
- `vercel.toml` is a third format with the same properties as `vercel.json` (supports comments, flatter structure); use only one of `vercel.json`, `vercel.ts` or `vercel.toml`
- `cleanUrls` does not work with Next.js under `vercel dev` (works in deployed env)
- `has` in `redirects` / `rewrites` does not work locally with `vercel dev`
- Bulk redirects do not support wildcard or header matching
- Source: https://vercel.com/docs/project-configuration/vercel-json (fetched 2026-11-14; `crons` section re-checked 2026-12-24)
- Source: https://vercel.com/docs/schedules/configuration (fetched 2026-12-24)
- Source: https://vercel.com/docs/schedules/migrate-from-cron-jobs (fetched 2026-12-24)
- Source: https://vercel.com/changelog/vercel-schedules-is-now-in-public-beta (fetched 2026-12-24)
- Source: https://vercel.com/changelog/vercel-cron-jobs-will-migrate-to-schedules (fetched 2026-12-24)
- `routes` is case-insensitive for `src`; prefer `rewrites`/`redirects`/`headers` for new code

### Release notes: vercel.json changes in Vercel CLI 65.16.0 to 69.8.0

These fields appear only in the CLI release notes, not on the vercel.json docs page above (not re-verified against the schema).

- `functions` (including service functions): `triggers` is accepted as the stable name of `experimentalTriggers` with the same fields. A function that sets both is rejected (vercel@68.9.0). In 68.9.0 `vercel build`, `vercel dev` and `vercel deploy` sent and read it as `experimentalTriggers`; since vercel@69.0.0 `vercel build` writes `triggers` to `.vc-config.json`
- `services.<name>`: accepts `proxy` with the same shape as the top-level `proxy` (vercel@68.0.0); `image` (and `daemons.<name>.image`) runs a prebuilt Vercel Container Registry image instead of building one, an image without a tag or digest runs `:latest`, and an image service or daemon needs no root or entrypoint and cannot set build settings or `functions` (vercel@67.0.0)
- `publishContainerImages` (top-level, `services.<name>`, `schedules.<name>`, `builds[].config`): pushes Dockerfile images to Vercel Container Registry when OCI layout output is enabled (vercel@68.3.0); it also covers the container images of Next.js `route.go` handlers (vercel@68.7.0)
- `schedules.<name>`: prebuilt Vercel Container Registry images are supported on command schedules (vercel@68.7.0). `command` was renamed `run` in vercel@65.16.0 (same argument array and rules; requires a Dockerfile or Containerfile entrypoint and a root), and `command` is no longer accepted
- `functions` `triggers` / `experimentalTriggers`: top-level `subscribers` and bare `queue/v1` markers are accepted (vercel@69.1.0); function-target `subscribers` compile into `queue/v1` triggers in `.vc-config.json` using the subscriber key as the consumer group, and untargeted bare queue trigger markers warn (vercel@69.5.0)
- `daemons.<name>.perimeter` (vercel@69.1.0) and `perimeter` on schedules with an `entrypoint` or `image` (vercel@69.5.0) are accepted
- Source: https://vercel.com/docs/cli/release-notes (vercel@65.16.0 to 69.8.0, fetched 2026-12-24)

## Related

- [vercel-ts.md](./vercel-ts.md)
- [git-configuration.md](./git-configuration.md)
- [build-output-api.md](./build-output-api.md)
