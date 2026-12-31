---
source: https://docs.slack.dev/tools/node-slack-sdk/web-api
---

# @slack/web-api: WebClient

`WebClient` calls Web API methods and handles formatting, queuing, retries and pagination.

## Signature / Usage

```javascript
const { WebClient } = require('@slack/web-api');

// Read a token from the environment variables
const token = process.env.SLACK_TOKEN;

// Initialize
const web = new WebClient(token);
```

```javascript
  const result = await web.chat.postMessage({
    text: 'Hello world!',
    channel: conversationId,
  });
```

Without a constructor token (multi-workspace), pass `token` per call:

```javascript
const web = new WebClient();
```

Adapted (not in the official docs): added `await`, inside an async function.

```javascript
  const result = await web.auth.test({ token });
```

Method name as a string, for dynamic calls or methods newer than the installed client:

```javascript
  const response = await web.apiCall('chat.postMessage', {
    text: 'Hello world!',
    channel: conversationId,
  });
```

### Errors

```javascript
const { WebClient, ErrorCode } = require('@slack/web-api');
```

Inside the `catch` block (excerpt):

```javascript
    if (error.code === ErrorCode.PlatformError) {
      console.log(error.data);
    } else {
      // Some other error, oh no!
      console.log('Well, that was unexpected.');
    }
```

### Pagination

Excerpt from an async function:

```javascript
  for await (const page of web.paginate('something.list', { name: 'value' })) {
    // You can inspect each page, find your result, and stop the loop with a `break` statement
    if (containsTheThing(page.something)) {
      result = page.something.thing;
      break;
    }
  }
```

## Options / Props

| `ErrorCode` | Meaning | Extra properties |
| --- | --- | --- |
| `PlatformError` | Slack answered with an error | `data` (response body) |
| `RequestError` | Request could not be sent (network, `api.slack.com` unreachable) | `original` |
| `RateLimitedError` | Too many requests | `retryAfter` (seconds) |
| `HTTPError` | Status other than `200` or `429`, often a proxy, TLS or custom URL problem | `statusCode`, `statusMessage`, `headers`, `body` |

| `paginate()` argument | Role |
| --- | --- |
| 1: method name, 2: options | With only these, returns an async iterator |
| 3: `stopFn(page)` | Return `true` to stop fetching |
| 4: `reducerFn(accumulator, page, index)` | Optional; the promise resolves to the final accumulator, otherwise to `undefined` |

| Logger option | Description |
| --- | --- |
| `logLevel` | `LogLevel.DEBUG`, `INFO` (default), `WARN`, `ERROR` |
| `logger` | Object implementing `setLevel(level)`, `getLevel()`, `setName(name)`, `debug`, `info`, `warn`, `error` (`getLevel()` returns a `LogLevel`, the rest `void`) |
| `allowAbsoluteUrls` | `false` sends every request to the `slackApiUrl` value, even if the method is an absolute URL |

## Notes

- Named methods return a promise that resolves with the response or rejects with an `Error`.
- Every method takes a single options object. TypeScript-aware editors show the argument hints, also in JavaScript projects.
- `for await...of` needs Node v10.0.0 or later.
- Since web-api v8, errors are `Error` subclasses (`instanceof` works); see [Migration](./migration.md).
- The source page's custom logger sample is not valid JavaScript (`debug(...msgs): {`), so only the interface is listed here.
- Corrected from the official docs: the source's multi-workspace sample calls `web.auth.test()` without `await`, so `result` would be a pending promise although the same page says methods return promises.
- Corrected from the official docs: the source's method table omits `getLevel()`, which the [`Logger` interface](https://github.com/slackapi/node-slack-sdk/blob/main/packages/logger/src/index.ts) requires and `InstallProvider` calls.

## Related

- [Transport, retries and rate limits](./web-api-transport.md)
- [File uploads](./web-api-files.md)
- [Modals and OAuth token exchange](./web-api-modals-auth.md)
