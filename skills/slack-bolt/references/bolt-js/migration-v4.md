---
source: https://docs.slack.dev/tools/bolt-js/migration/migration-v4
---

# Migrating to v4

Changes from `@slack/bolt` 3.x to 4.x.

## Signature / Usage

Pass built-in middleware without calling it:

```typescript
app.message(directMention, async (args) => {
  // my handler here
});
```

Namespaced re-exports:

```typescript
import { App, type types } from '@slack/bolt';

// Now you can get references to e.g. `types.BotMessageEvent`
```

```typescript
import { webApi } from '@slack/bolt';
// now can use e.g. webApi.WebClient, etc.
```

## Options / Props

| Change | Detail |
| --- | --- |
| Node.js | 18+ and npm 8.6.0+ (14 and 16 dropped) |
| `*MiddlewareArgs` types | Extra helpers are intersected in only when they apply, so no `say: undefined` |
| `@slack/web-api` | v6 → v7; TypeScript builds may need fixes |
| `@slack/socket-mode` | v1 → v2; check custom receiver code |
| `ExpressReceiver` | `express` v4 → v5 |
| `@slack/types` | Exported as `types` |
| `SocketModeFunctions` class | Replaced by a direct function export |
| `ignoreSelf`, `directMention` | Pass directly instead of invoking |
| `AwsEvent` | Union of API Gateway v1 and v2 payloads; narrow with `'path' in awsEvent` |
| Removed | `KnownKeys`, `VerifyOptions`, `OptionsRequest`, `extractRetryNum`, `extractRetryReason`, `defaultRenderHtmlForInstallPath`, `renderHtmlForInstallPath`, `verify` |
| Steps From Apps | Deprecated, removed in v5 |

## Notes

- Some apps may require no code changes.
- The source says to import `defaultProcessEventErrorHandler`, but its code sample imports `defaultProcessEventHandler`.

## Related

- [Migrating to v5](./migration-v5.md)
- [Middleware](./middleware.md)
