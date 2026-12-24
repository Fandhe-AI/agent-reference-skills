---
source: https://firebase.google.com/docs/perf-mon/disable-sdk
---

# Disable Performance Monitoring

Control on web which performance data is sent, before or after initialization.

## Signature / Usage

Adapted (not in the official docs): the page names the two flags; the example sets them.

```javascript
import { getPerformance } from "firebase/performance";

const perf = getPerformance(app);
perf.instrumentationEnabled = false;
perf.dataCollectionEnabled = false;
```

## Options / Props

| Flag | Controls |
| --- | --- |
| `instrumentationEnabled` | Automatic traces: page load and network requests |
| `dataCollectionEnabled` | Custom code traces |

## Notes

- To send nothing before the user agrees, do not call `getPerformance()` until then. Starting with both flags off (`initializePerformance(app, {dataCollectionEnabled: false, instrumentationEnabled: false})`) stops trace logging, but the SDK still creates a Firebase installation ID and fetches its configuration from Remote Config.
- The flags are not stored. Set them on every page load.
- Mobile apps use `Info.plist` or manifest keys, or Remote Config; see the [official page](https://firebase.google.com/docs/perf-mon/disable-sdk).
- The flags were checked against the `@firebase/performance` 0.7.15 types.
- Source: https://firebase.google.com/docs/perf-mon/disable-sdk (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./get-started-web.md)
