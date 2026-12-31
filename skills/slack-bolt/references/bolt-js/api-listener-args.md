---
source:
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/AllMiddlewareArgs
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/Context
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/SlackCommandMiddlewareArgs
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/SlackViewMiddlewareArgs
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/SlackOptionsMiddlewareArgs
  - https://docs.slack.dev/tools/bolt-js/reference/type-aliases/SlackEventMiddlewareArgs
  - https://docs.slack.dev/tools/bolt-js/reference/type-aliases/SlackActionMiddlewareArgs
  - https://docs.slack.dev/tools/bolt-js/reference/type-aliases/SlackShortcutMiddlewareArgs
  - https://docs.slack.dev/tools/bolt-js/reference/type-aliases/SayFn
  - https://docs.slack.dev/tools/bolt-js/reference/type-aliases/RespondFn
  - https://docs.slack.dev/tools/bolt-js/reference/type-aliases/RespondArguments
  - https://docs.slack.dev/tools/bolt-js/reference/type-aliases/AckFn
---

# Listener argument types

TypeScript shapes of what listeners and middleware receive.

## Signature / Usage

```ts
type SayFn = (message) => Promise<ChatPostMessageResponse>;
```

```ts
type RespondFn = (message) => Promise<Awaited<ReturnType<FetchFunction>>>;
```

```ts
type AckFn<Response> = (response?) => Promise<void>;
```

```ts
type RespondArguments = DistributiveOmit<ChatPostMessageArguments, "channel" | "text"> & object;
```

## Options / Props

`AllMiddlewareArgs` (present everywhere):

| Name | Type |
| --- | --- |
| `client` | `WebClient` |
| `context` | `Context & CustomContext` |
| `logger` | `Logger` |
| `next` | `NextFn` |

Per listener type:

| Type | Fields |
| --- | --- |
| `SlackEventMiddlewareArgs<EventType>` | `event`, `payload`, `body` (`EnvelopedEvent`); `message` for message events; `say` if the event carries a channel ID |
| `SlackActionMiddlewareArgs<Action>` | `action`, `payload`, `body`, `ack`, `respond`; `say` when a channel ID exists; optional `complete`, `fail`, `inputs` |
| `SlackCommandMiddlewareArgs` | `command`, `payload`, `body` (`SlashCommand`), `ack: AckFn<string \| RespondArguments>`, `say`, `respond` |
| `SlackViewMiddlewareArgs` | `view`, `payload` (`ViewOutput`), `body`, `ack`, `respond` |
| `SlackOptionsMiddlewareArgs<Source>` | `options`, `payload`, `body`, `ack` |
| `SlackShortcutMiddlewareArgs<Shortcut>` | `shortcut`, `payload`, `body`, `ack: AckFn<void>`, `respond` |

`RespondArguments` additions:

| Name | Type |
| --- | --- |
| `text` | `string` |
| `response_type` | `"in_channel" \| "ephemeral"` |
| `replace_original` | `boolean` |
| `delete_original` | `boolean` |
| `thread_ts` | `string` |

`Context` (also accepts arbitrary keys):

| Name | Type | Notes |
| --- | --- | --- |
| `botToken` | `string` | `xoxb-`; preferred by `say` |
| `userToken` | `string` | `xoxp-` |
| `botId`, `botUserId` | `string` | Used by `ignoreSelf` |
| `userId`, `teamId`, `enterpriseId` | `string` | |
| `isEnterpriseInstall` | `boolean` | |
| `functionBotAccessToken`, `functionExecutionId` | `string` | Custom steps |
| `functionInputs` | `FunctionInputs` | |
| `retryNum`, `retryReason` | `number`, `string` | Events API only |

## Notes

- `action` and `payload` hold the element for block actions and legacy interactive messages; for other action types they hold the entire body.
- The type reference describes `userToken` as a bot token; its `xoxp-` prefix is that of a user token.
- `say` takes a string or `SayArguments`.

## Related

- [Listener functions](./listener-functions.md)
- [Middleware](./middleware.md)
