# Configuring Maximum Duration

The maximum duration defines how long a function can run before Vercel terminates it with a 504 `FUNCTION_INVOCATION_TIMEOUT` error. Default is 300s; configurable up to plan limits.

## Signature / Usage

```ts
// Next.js App Router / SvelteKit / Astro / Nuxt / Remix — in function code
export const maxDuration = 30; // seconds
```

```json
// vercel.json — per-file or glob pattern
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "functions": {
    "api/long-task.js": { "maxDuration": 60 },
    "api/*.js": { "maxDuration": 15 }
  }
}
```

## Duration Limits by Plan (Fluid Compute enabled)

### Node.js, Bun and Python Runtimes

| Plan | Default | Maximum |
|------|---------|---------|
| Hobby | 300s (5 min) | 300s (5 min) |
| Pro | 300s (5 min) | 800s (13 min) |
| Enterprise | 300s (5 min) | 800s (13 min) |

### Extended max duration (Beta)

Pro and Enterprise teams can run individual functions for up to 1800s (30 minutes). During the beta, durations above 800s must be configured per function in code or `vercel.json`; project-level defaults above 800s are not supported yet.

| Plan | Default | Maximum | Extended maximum |
|------|---------|---------|------------------|
| Hobby | 300s | 300s | - |
| Pro | 300s | 800s | 1800s (Beta) |
| Enterprise | 300s | 800s | 1800s (Beta) |

Supported runtime versions during the beta: `nodejs22.x`, `nodejs24.x`, `nodejs26.x`, Bun `1.x` and `1.4.x`, `python3.12`, `python3.13`, `python3.14`, `python3.15`. The Bun runtime is included (changelog "Bun runtime now supports large functions and extended max duration"). Secure Compute and Static IPs are supported; BYOC does not support durations above 800s during the beta.

```json
{
  "functions": {
    "api/long-task.py": { "maxDuration": 1800 }
  }
}
```

For Next.js App Router functions on a supported Node.js or Bun runtime, set `export const maxDuration = 1800;` in the route file. For Python framework apps, key the entry on the resolved entrypoint file (e.g. `app/main.py`) instead of an `/api` route.

For long-running handlers holding an HTTP/2 connection open, Vercel sends connection-level HTTP/2 `PING` frames while the response is idle. HTTP/1.1 has no equivalent, so clients and intermediaries may still close idle connections; stream progress or heartbeat data while work is running.

### Edge Runtime

| Limit | Value |
|-------|-------|
| Must begin sending response within | 25 seconds |
| Maximum streaming duration | 300 seconds |

## Configuration by Framework

| Framework | Where to set |
|-----------|-------------|
| Next.js App Router (≥ 13.5) | `export const maxDuration = N` in route file |
| Next.js Pages | `export const config = { maxDuration: N }` |
| SvelteKit | `adapter({ maxDuration: N })` in `svelte.config.js` |
| Astro | `vercel({ maxDuration: N })` in `astro.config.mjs` |
| Nuxt | `defineNuxtConfig({ nitro: { vercel: { functions: { maxDuration: N } } } })` in `nuxt.config.ts` |
| Nitro | `defineConfig({ vercel: { functions: { maxDuration: N } } })` in `nitro.config.ts` |
| Remix | `export const config = { maxDuration: N }` |
| Go, Python, Ruby, older Next.js | `functions` property in `vercel.json` |

## Setting a Project Default

Via dashboard: **Project Settings → Functions → Function Max Duration → Default Max Duration**

Via `vercel.json`:
```json
{
  "functions": {
    "app/api/**/*": { "maxDuration": 5 }
  }
}
```

## Notes

- Promoting a new deployment does not shut down the old one: invocations already running continue until they finish or reach their `timeout`, and the old deployment can still receive new requests. Promises passed to `waitUntil()` and `after()` callbacks share the same duration limit, and unfinished `waitUntil()` promises are cancelled on timeout. See "stop traffic to an old deployment" in `deployment/promoting-deployments.md`
- Source: https://vercel.com/docs/functions/configuring-functions/duration (fetched 2026-12-26)
- Release notes (vercel@69.7.0): the CLI no longer enforces a client-side upper bound for `maxDuration` (`VERCEL_CLI_SKIP_MAX_DURATION_LIMIT` has no effect); the server validates the limit at deploy time, and the plan limits above are unchanged. The CLI still checks that the value is a positive integer or `"max"`. Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)
- Duration is "wall-clock time" — includes all time from start to finish, including I/O waits
- Glob pattern order in `vercel.json` matters; more specific patterns should come first
- For unlimited execution time, use Vercel Workflows instead
- `src/` directory Next.js projects must prefix paths with `/src/` in `vercel.json`

### Checking a Deployment's Max Duration

```bash
vercel inspect <deployment-url> --json
```

The JSON output lists each function's max duration as `timeout` and memory size as `memorySize`; the default `vercel inspect` output does not show them.

## Related

- [limitations.md](./limitations.md)
- [fluid-compute.md](./fluid-compute.md)
- [usage-and-pricing.md](./usage-and-pricing.md)
