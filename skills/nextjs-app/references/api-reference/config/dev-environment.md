# Development Environment Options

`next.config.js` options that only affect local development server behavior.

## allowedDevOrigins

Configures additional origins allowed to request the dev server (Next.js blocks cross-origin requests to dev-only assets by default).

```js filename="next.config.js"
module.exports = {
  allowedDevOrigins: ['local-origin.dev', '*.local-origin.dev'],
}
```

Matching rules:

- Only the `hostname` of the request's `Origin` header is matched (scheme, port, path and query are ignored); write entries the same way, without `https://` and without a port. A no-cors cross-site request (e.g. a script tag loading a dev asset) sends no `Origin`, so the `Referer` hostname is matched instead.
- `*` stands in for exactly one label of the hostname; `**` for one or more and is only supported at the start of the pattern. Partial replacement (`team-*.local-origin.dev`) is not supported.

| Entry | Matches | Does not match |
|------|------|------|
| `local-origin.dev` | `local-origin.dev` | `team.local-origin.dev` |
| `*.local-origin.dev` | `team.local-origin.dev` | `local-origin.dev`, `team.eu.local-origin.dev` |
| `**.local-origin.dev` | `team.local-origin.dev`, `team.eu.local-origin.dev` | `local-origin.dev` |

- The dev server already allows `localhost`, its subdomains and the hostname it was started with; any other hostname needs an entry, such as a tunnel for remote development:

```js filename="next.config.js"
module.exports = {
  allowedDevOrigins: ['*.tunnel.example.com'],
}
```

## devIndicators

Configures the on-screen indicator that shows context about the current route during development.

```ts filename="next.config.ts"
const nextConfig: NextConfig = {
  devIndicators: {
    position: 'bottom-right', // 'bottom-left' | 'bottom-right' | 'top-left' | 'top-right'
  },
}
```

Set `devIndicators: false` to hide the idle indicator. Compile errors, runtime errors, and Insights still appear, and the DevTools menu can be opened whenever a diagnostic badge is visible. To hide it temporarily from the browser, use **Show indicator** in the DevTools Preferences (Next.js DevTools guide).

| Name | Type | Description |
|------|------|-------------|
| `position` | `'bottom-left' \| 'bottom-right' \| 'top-left' \| 'top-right'` | Where the indicator initially appears. Default `bottom-left`; the position can also be changed in the browser by dragging the badge or via the DevTools Position preference. |

- For an indicator that marks a route as dynamic unexpectedly, see "Route information in DevTools" in the Next.js DevTools guide (Static/Dynamic label and its relation to Cache Components); the `next build --debug` troubleshooting steps were removed from this page in `v16.5.1`.
- `appIsrStatus`, `buildActivity`, `buildActivityPosition` were deprecated in `15.2.0` and removed in `16.0.0`.

## httpAgentOptions

Controls HTTP Keep-Alive for server-side `fetch()` calls (relevant for Node.js < 18, where `fetch()` is polyfilled with undici).

```js filename="next.config.js"
module.exports = {
  httpAgentOptions: {
    keepAlive: false,
  },
}
```

## onDemandEntries

Controls how the dev server disposes or keeps built pages in memory.

```js filename="next.config.js"
module.exports = {
  onDemandEntries: {
    maxInactiveAge: 25 * 1000, // ms to keep pages in buffer
    pagesBufferLength: 2, // number of pages kept without disposal
  },
}
```

| Name | Type | Description |
|------|------|-------------|
| `maxInactiveAge` | `number` | Period (ms) the server keeps pages in the buffer. |
| `pagesBufferLength` | `number` | Number of pages kept simultaneously without being disposed. |

## Related

- [deployment options](./deployment.md)
