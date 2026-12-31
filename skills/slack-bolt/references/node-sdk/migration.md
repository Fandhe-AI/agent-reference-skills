---
source:
  - https://docs.slack.dev/tools/node-slack-sdk/migration
  - https://docs.slack.dev/tools/node-slack-sdk/migration/web-api/migrating-web-api-package-to-v8
  - https://docs.slack.dev/tools/node-slack-sdk/migration/web-api/migrating-web-api-package-to-v7
  - https://docs.slack.dev/tools/node-slack-sdk/migration/socket-mode/migrating-socket-mode-package-to-v3
  - https://docs.slack.dev/tools/node-slack-sdk/migration/socket-mode/migrating-socket-mode-package-to-v2
  - https://docs.slack.dev/tools/node-slack-sdk/migration/webhook/migrating-webhook-package-to-v8
  - https://docs.slack.dev/tools/node-slack-sdk/migration/legacy/migrating-to-v6
  - https://docs.slack.dev/tools/node-slack-sdk/migration/legacy/migrating-to-v5
  - https://docs.slack.dev/tools/node-slack-sdk/migration/legacy/migrating-to-v4
---

# Migration guides

Breaking changes per major version; packages are now versioned independently.

## Signature / Usage

web-api v8, errors as classes (excerpt: the `if` chain sits in a `catch` block around a call on a `client` created elsewhere):

```javascript
import { WebClient, WebAPIPlatformError, WebAPIRequestError } from '@slack/web-api';
```

```javascript
  if (error instanceof WebAPIPlatformError) {
    console.log(error.data.error); // e.g. 'channel_not_found'
  } else if (error instanceof WebAPIRequestError) {
    console.log(error.cause); // the underlying fetch/network error
  }
```

web-api v8, TLS through `fetch` (excerpt: `token` is defined elsewhere):

```javascript
import { WebClient } from '@slack/web-api';
import { fetch, Agent } from 'undici';
import fs from 'node:fs';

const dispatcher = new Agent({
  connect: {
    cert: fs.readFileSync('/path/to/client-cert.pem'),
    key: fs.readFileSync('/path/to/client-key.pem'),
    ca: fs.readFileSync('/path/to/ca-cert.pem'),
  },
});

const client = new WebClient(token, {
  fetch: (url, init) => fetch(url, { ...init, dispatcher }),
});
```

webhook v8, HTTP error details (excerpt from a `catch` block):

```typescript
  if (error instanceof IncomingWebhookHTTPError) {
    console.log(error.statusCode);    // e.g. 404
    console.log(error.body);          // e.g. 'channel_not_found'
    console.log(error.statusMessage); // e.g. 'Not Found'
  } else if (error instanceof IncomingWebhookRequestError) {
    // Network-level failure (DNS, connection refused, timeout, etc.)
    console.log(error.original.message);
  }
```

## Options / Props

| web-api v7 to v8 (Node.js 20) | Replacement |
| --- | --- |
| axios | native `fetch` |
| `agent`, `tls` / `TLSOptions`, `adapter` / `AdapterConfig`, `requestInterceptor` / `RequestInterceptor` | `fetch` option (type `FetchFunction`) |
| `RequestConfig` type | removed |
| `attachOriginalToWebAPIRequestError` | removed; `original` is always set, also available as `cause` |
| `WebAPIHTTPError.headers` | `Record<string, string>` |
| `error.name` (`'Error'`) | class name: `WebAPIPlatformError`, `WebAPIHTTPError`, `WebAPIRequestError`, `WebAPIRateLimitedError` |
| `files.upload` | `filesUploadV2` |
| `rtm.start` | `rtm.connect` |
| `workflows.stepCompleted`, `workflows.stepFailed`, `workflows.updateStep` | none (Steps from Apps retired Sep 2024) |

| socket-mode | Change |
| --- | --- |
| v2 to v3 (Node.js 20) | `ws` replaced by undici; `httpAgent` replaced by `dispatcher` or environment proxy; uses `@slack/web-api@^8`, so `clientOptions.agent` / `tls` become `clientOptions.fetch` |
| v2 to v3 errors | `SMWebsocketError`, `SMPlatformError`, `SMNoReplyReceivedError`, `SMSendWhileDisconnectedError`, `SMSendWhileNotReadyError`; `error.name` matches the class; `ErrorCode` values unchanged; the current client throws neither `SMPlatformError` nor `SMNoReplyReceivedError` |
| v1 to v2 | Events `authenticated` (use `connected` or `connecting`) and `unable_to_socket_mode_start` (use `reconnecting` or `error`) removed; `connected` / `authenticated` properties replaced by `client.websocket?.isActive()` |

| webhook v7 to v8 (Node.js 20) | Change |
| --- | --- |
| `agent` | `fetch` option; `undici` is not a dependency of the package |
| `IncomingWebhookHTTPError` | no `original`; has `statusCode`, `statusMessage`, `body` |
| `IncomingWebhookRequestError` | `original` is a plain `Error` |
| Base class | `SlackWebhookError` |

### web-api v6 to v7 (Node.js 18 for everyone; argument changes affect TypeScript only)

| Area | Change |
| --- | --- |
| Arguments | Arbitrary properties rejected; use `// @ts-expect-error` to force one |
| `auth.test`, `apps.connections.open` | Argument object required (`{}`) |
| `channels.*`, `groups.*`, `im.*`, `mpim.*` | Deprecated; use `conversations.*` |
| `chat.postMessage`, `postEphemeral`, `scheduleMessage` | One of `text`, `attachments`, `blocks` required |
| `chat.*` | `as_user: true` excludes `icon_emoji`, `icon_url`, `username`; only one icon option; `reply_broadcast` requires `thread_ts` |
| `conversations.*` | Exactly one of `channel_id`/`invite_id` (`acceptSharedInvite`), `emails`/`user_ids` (`inviteShared`), `channel`/`users` (`open`) |
| `files.*` | `content` or `file` required; `thread_ts` requires `channels` or `channel_id`; `files.remote.*` takes `file` or `external_id` |
| `reactions.add` | `channel` and `timestamp` required |
| `reactions.get`/`remove`, `stars.add`/`remove` | `channel` + `timestamp`, or `file`, or `file_comment` |
| `bookmarks.*` | `type` only `link`; `link` required for `add` |
| `views.*` | `trigger_id` or `interactivity_pointer`; `update` takes `external_id` or `view_id` |
| `users.profile.set` | `profile` is an object, not a string |
| `users.list` | `presence` removed |
| `admin.*` | ID arrays need at least one item; many strings became enums |

### Legacy coordinated releases

| Version | Change |
| --- | --- |
| v6 (`web-api`, `rtm-api`, `webhook` 6.0.0; `oauth` 2.0.0) | Node 12.13.0, npm 6.12.0, TypeScript 4.1; OAuth `storeOrgInstallation` / `fetchOrgInstallation` removed (branch on `isEnterpriseInstall`); `events-api` and `interactive-messages` deprecated in favour of Bolt |
| v5 | `@slack/client` split into `@slack/web-api`, `@slack/rtm-api`, `@slack/webhook`; Node 8.9.0; callbacks replaced by promises; `scopes`, `acceptedScopes`, `retryAfter` moved to `response_metadata`; `agent` takes one value; `ErrorCode` string values changed, `RTM` / `IncomingWebhook` prefixes dropped; `logger` must be an object; token rotation and `apps.*`, `files.comments.add` / `edit` removed; `raw_message` replaced by `slack_event` |
| v4 | Methods take one object; `slackAPIUrl` renamed `slackApiUrl`; `transport` / `socketFn` replaced by `agent` and `tls`; `RtmClient` renamed `RTMClient`; `dataStore`, `reconnect()`, `updateMessage()` removed; `dm` / `mpdm` methods removed (use `im` / `mpim`); webhook options now snake_case; `retryPolicies` export |

## Notes

- `error.code` checks keep working in web-api v8 and socket-mode v3, though `instanceof` is recommended.
- Proxy options on new majors: `http.setGlobalProxyFromEnv()`, `NODE_USE_ENV_PROXY=1`, or an undici dispatcher.
- Corrected from the official docs: the v2 guide names `isActive()` as if it were a client method, and the v3 guide presents all five error classes as thrown; see [Socket Mode](./socket-mode.md) and the [SDK source](https://github.com/slackapi/node-slack-sdk/blob/main/packages/socket-mode/src/SocketModeClient.ts).

## Related

- [Version and support policy](./getting-started.md)
- [Socket Mode](./socket-mode.md)
- [WebClient transport](./web-api-transport.md)
