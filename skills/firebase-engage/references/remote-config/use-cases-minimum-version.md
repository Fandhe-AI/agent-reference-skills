---
source: https://firebase.google.com/docs/remote-config/use-cases/minimum-version
---

# Enforce a minimum app version

Prompt or require users to update when an old app version is incompatible or insecure.

## Signature / Usage

In-app defaults that never block the app.

Adapted (not in the official docs): the parameters of this use case replace the one in the example. Snippet taken from https://firebase.google.com/docs/remote-config/web/get-started

```javascript
remoteConfig.defaultConfig = {
  "minimum_version": "1.0.0",
  "latest_version": "1.0.0"
};
```

## Options / Props

| Parameter | Description |
| --- | --- |
| `minimum_version` | Earliest supported version, for example `2.4.0` |
| `latest_version` | Optional. Latest available version, for example `2.5.1` |
| `update_url` | Optional. Store URL of the update |

| Comparison result | Action |
| --- | --- |
| Installed version earlier than `minimum_version` | Forced update: full-screen, non-dismissible dialog that opens `update_url`; the rest of the app is blocked |
| Earlier than `latest_version` | Flexible update: dismissible prompt with Update now and Later |
| Otherwise | Continue |

## Notes

- Startup order: set safe in-app defaults, fetch and activate, compare versions, then act. The defaults keep the app usable when it is offline or the fetch fails.
- Do not compare version strings as text: `"1.10.0"` sorts before `"1.2.0"`. Compare the numeric parts, use a semantic versioning library, or use build numbers.
- Android and Apple versions and store URLs often differ; add conditional values with an App rule for each platform.
- Add a [real-time listener](./web-real-time.md) if the requirement must reach active devices without waiting for the next fetch.
- Before raising `minimum_version` for everyone, test the blocking dialog and the store link with a [limited testing group](./use-cases-limited-testing-group.md).
- The check runs in the client, so the backend must still reject unsupported or insecure requests.
- Source: https://firebase.google.com/docs/remote-config/use-cases/minimum-version (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Client parameters and conditions](./parameters-client.md)
- [Use cases](./use-cases.md)
