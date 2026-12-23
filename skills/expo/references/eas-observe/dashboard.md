---
source: https://docs.expo.dev/eas/observe/dashboard/
---

# Expo Observe: Dashboard and update downloads

Open the project in the Expo dashboard and select **Observe**.

## Signature / Usage

Download time of over-the-air updates is collected automatically when the app uses Expo Update and `expo-observe`:

```sh
# Summary of update download time grouped by app version
eas observe:metrics-summary --metric update_download

# Slowest individual update downloads
eas observe:metrics update_download --sort slowest
```

## Options / Props

| Filter | Values |
| --- | --- |
| Platform | Android, iOS |
| Environment | For example `production`, `preview` (default: all) |
| Time range | 1 hour to 60 days (default: last 14 days) |
| Release | App version, native build, or OTA update |

| Page | Content |
| --- | --- |
| App startup | Cold and warm launch, bundle load, time to first render, time to interactive |
| Expo Update | Download time chart (Median, Avg, Min, Max, P90, P99) and a per-update table (Downloads, Median, P90, First downloaded) |
| Events | User-defined and SDK events (SDK 56+) |
| Navigation | Per-route timings (SDK 56+, needs a navigation integration) |
| Errors | JavaScript errors (SDK 57+) and native crashes |

## Notes

- Metric cards show Median, Avg, Min, Max, P90, and P99. Release markers appear on charts; without a release filter, startup cards compare the latest and previous releases.
- A session timeline lists the session's events, device metadata, and counts; `eas observe:session` shows it in the terminal.
- **Handoff to AI** copies the current view, including filters, as a prompt.
- Source: https://docs.expo.dev/eas/observe/dashboard/ (docs/pages/eas/observe/dashboard.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/observe/eas-update/ (docs/pages/eas/observe/eas-update.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Metrics](./metrics.md)
- [EAS CLI](./eas-cli.md)
