---
source: https://docs.slack.dev/tools/node-slack-sdk/web-api
---

# WebClient retries, rate limits and transport

Constructor options of `@slack/web-api` that control retrying, concurrency and how HTTP requests are sent.

## Signature / Usage

```javascript
const { WebClient, retryPolicies } = require('@slack/web-api');

const web = new WebClient(token, {
  retryConfig: retryPolicies.fiveRetriesInFiveMinutes,
});
```

```javascript
const { WebClient, WebClientEvent } = require('@slack/web-api');
const token = process.env.SLACK_TOKEN;

const web = new WebClient(token);

web.on(WebClientEvent.RATE_LIMITED, (numSeconds, { url }) => {
  console.log(`A rate-limiting error occurred while calling ${url} and the app is going to retry in ${numSeconds} seconds.`);
});
```

Proxy for one client (v8 `fetch` option with undici):

```javascript
import { WebClient } from '@slack/web-api';
import { ProxyAgent } from 'undici';

const token = process.env.SLACK_TOKEN;
const dispatcher = new ProxyAgent('http://corporate.proxy:8080');

const web = new WebClient(token, {
  fetch: (input, init) => globalThis.fetch(input, { ...init, dispatcher }),
});
```

Process-wide proxy via environment variables:

```shell
NODE_USE_ENV_PROXY=1 HTTPS_PROXY=http://corporate.proxy:8080 node app.js
```

## Options / Props

| Option | Default | Description |
| --- | --- | --- |
| `retryConfig` | `retryPolicies.tenRetriesInAboutThirtyMinutes` | Retry policy; `{ retries: 0 }` disables |
| `rejectRateLimitedCalls` | — | `true`: rate-limited calls reject with `ErrorCode.RateLimitedError` instead of waiting and retrying |
| `maxRequestConcurrency` | 100 | Maximum in-flight requests |
| `slackApiUrl` | `https://slack.com/api/` | Replacement URL prefix, e.g. a mock server |
| `fetch` | built-in `fetch` | Custom transport function |
| `tls` | — | Documented on this page; removed in v8 (see Notes) |
| `requestInterceptor` | — | Documented on this page; removed in v8 |
| `adapter` | — | Documented on this page; removed in v8 |

| `retryPolicies` value | Behaviour |
| --- | --- |
| `tenRetriesInAboutThirtyMinutes` | Default |
| `fiveRetriesInFiveMinutes` | Five attempts in five minutes |
| `rapidRetryPolicy` | For fast tests |

## Notes

- Transient failures such as unreachable network are retried; errors returned by Slack such as an invalid token are not.
- Rate limits are handled by waiting and retrying automatically, so the promise resolves only with a real response. Use `WebClientEvent.RATE_LIMITED` to log or tell users.
- A very low concurrency slows the app; a very high one leaves more unfinished work to lose on a crash.
- `NODE_USE_ENV_PROXY` needs Node.js v22.21.0, v24.0.0 or later; `http.setGlobalProxyFromEnv()` needs v24.14.0 or later. Match the undici major to your Node.js (e.g. `undici@7` for v24).
- Source contradiction: this page still describes `tls`, `requestInterceptor` and `adapter` (with axios links), while the [v8 migration guide](https://docs.slack.dev/tools/node-slack-sdk/migration/web-api/migrating-web-api-package-to-v8) says they were removed. On v8 use `fetch`.

## Related

- [WebClient](./web-api.md)
- [Migration](./migration.md)
