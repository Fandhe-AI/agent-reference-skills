---
source: https://docs.slack.dev/tools/bolt-js/migration/migration-v5
---

# Migrating to v5

v5 moves from axios to native `fetch`, removes Workflow Steps and requires Node.js 20.

## Signature / Usage

Proxy or custom TLS per client:

```typescript
import { App } from '@slack/bolt';
import { fetch, ProxyAgent, Agent } from 'undici';
import fs from 'node:fs';

// TLS only
const tlsDispatcher = new Agent({
  connect: {
    cert: fs.readFileSync('/path/to/client-cert.pem'),
    key: fs.readFileSync('/path/to/client-key.pem'),
    ca: fs.readFileSync('/path/to/ca-cert.pem'),
  },
});

const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  signingSecret: process.env.SLACK_SIGNING_SECRET,
  clientOptions: {
    fetch: (url, init) => fetch(url, { ...init, dispatcher: tlsDispatcher }),
  },
});
```

Socket Mode behind a proxy:

```typescript
import { App, SocketModeReceiver } from '@slack/bolt';
import { fetch, ProxyAgent } from 'undici';

const dispatcher = new ProxyAgent('http://corporate.proxy:8080');

const receiver = new SocketModeReceiver({
  appToken: process.env.SLACK_APP_TOKEN,
  dispatcher,
});

const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  receiver,
  clientOptions: {
    fetch: (url, init) => fetch(url, { ...init, dispatcher }),
  },
});
```

Or let Node handle the proxy (needs Node.js v22.21.0, v24.0.0 or later):

```bash
NODE_USE_ENV_PROXY=1 HTTPS_PROXY=http://corporate.proxy:8080 node app.js
```

Typed Web API errors:

Adapted (not in the official docs): the global handler takes the error itself rather than `{ error }`.

```typescript
import { WebAPIPlatformError, WebAPIRequestError } from '@slack/web-api';

app.error(async (error) => {
  if (error instanceof WebAPIPlatformError) {
    console.log(error.data.error); // e.g. 'channel_not_found'
  } else if (error instanceof WebAPIRequestError) {
    console.log(error.cause); // the underlying fetch/network error
  }
});
```

## Options / Props

| Change | Action |
| --- | --- |
| Node.js 18 dropped | Node 20+, npm 9.6.4+ |
| `AppOptions.agent`, `clientTls` removed | `clientOptions.fetch` or `http.setGlobalProxyFromEnv()` |
| `SocketModeReceiver` proxy agents replaced | `dispatcher` option (undici `Dispatcher`) |
| `WorkflowStep`, `app.step()`, related types removed | `app.function()` |
| `respond()` returns a Fetch `Response` | Use `.status`, `.text()` / `.json()` |
| `respond()` throws `RespondError` on non-2xx | Replace `AxiosError` handling; `statusCode` |
| Error classes extend `Error` | Use `instanceof` |
| Dependencies | `@slack/web-api` v8, `socket-mode` v3, `logger` v5, `oauth` v4, `types` v3 |

## Notes

- TypeScript projects targeting below ES2022 without `skipLibCheck` may fail with `TS2304: Cannot find name 'ErrorOptions'`; raise the target to `es2022` or set `skipLibCheck`.
- If you use no proxy or TLS settings and ignore the `respond()` result, a version bump is usually enough.
- With `SocketModeReceiver`, pass the dispatcher to both the receiver and `clientOptions.fetch`.
- Corrected from the official docs: `NODE_USE_ENV_PROXY` is not available on every Node.js 20+ release; the minimum versions come from the Node Slack SDK `web-api` page.
- Corrected from the official docs: `app.error` receives an object with `error` only when `extendedErrorHandler: true` is set (error handling page), which the sample does not show; the handler now takes the error directly.

## Related

- [Migrating to v4](./migration-v4.md)
- [Error types](./api-errors.md)
- [web-api v7 to v8](https://docs.slack.dev/tools/node-slack-sdk/migration/web-api/migrating-web-api-package-to-v8)
