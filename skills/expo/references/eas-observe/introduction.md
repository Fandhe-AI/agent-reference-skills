---
source: https://docs.expo.dev/eas/observe/introduction/
---

# Expo Observe: Introduction

Expo Observe is a performance monitoring service for Expo apps in production: startup times, rendering, user experience, errors, and traces across real devices.

## Signature / Usage

```sh
# Install the library
npx expo install expo-observe
```

Wrap the root layout with `ObserveRoot` (`AppMetricsRoot` on SDK 55) and call `markInteractive()` when the app is ready for input.

## Options / Props

| Capability | Description |
| --- | --- |
| Production performance data | Startup, render, bundle load, and Expo Update download times |
| Release comparison | Metrics across app versions and OTA updates |
| Per-route navigation metrics | With the Expo Router or React Navigation integration |
| Session investigation | Drill into individual sessions |
| User-defined events and traces | `Observe.logEvent`, custom spans, network request spans |
| Error reporting | JavaScript errors (SDK 57+) and native crashes (`expo-observe` 57.0.21+) |
| Access | `eas observe:` commands, the Expo MCP Server, the dashboard |

## Notes

- Android, iOS, and tvOS; SDK 55 or later. Not available in Expo Go (use a development or production build).
- Free plan: 100,000 events per month; paid plans: 500,000 (roughly 10,000 and 50,000 monthly active users). Beyond that, pricing is usage-based.
- Users are identified by an anonymous per-installation ID, which is not personally identifiable. Data is deleted after 90 days.
- Offline metrics are stored on the device and sent when the app moves to the background with connectivity, or with `dispatchEvents()`.
- Debug builds don't dispatch unless `dispatchInDebug` is `true`.
- Not a development-time profiler; use React Native DevTools and Expo Atlas for that. Native stack traces aren't symbolicated without uploaded debug symbols.
- Source: https://docs.expo.dev/eas/observe/introduction/ (docs/pages/eas/observe/introduction.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Get started](./get-started.md)
- [Metrics](./metrics.md)
