---
source: https://firebase.google.com/docs/perf-mon/console
---

# Performance dashboard

Follow key metrics, find regressions, and filter traces in the Firebase console.

## Signature / Usage

Custom attributes appear as filters in the console. `perf` is the instance from `getPerformance(app)`. Snippet taken from https://firebase.google.com/docs/perf-mon/attributes

```javascript
import { trace } from "firebase/performance";

const t = trace(perf, "test_trace");
t.putAttribute("experiment", "A");
```

## Options / Props

| Area | Use |
| --- | --- |
| Metrics board | Your own selection of metrics, with the change over the time range. Each project member has their own board |
| Traces table | All traces, sortable by value or change |
| Trace details | All metrics of a trace, filters by attribute |
| User sessions (Apple, Android) | Timeline of the traces in one session, with CPU and memory |

| Traces | Subtab |
| --- | --- |
| Custom code, app start, foreground, background | **Custom traces** |
| Network requests | **Network requests** |
| Page load | **Page load** |
| Screen rendering | **Screen rendering** |

| Color of a change | Meaning |
| --- | --- |
| Red, green | Worse, better |
| Grey | Unchanged, or no desired direction, for example payload size |

## Notes

- The default percentile is the 75th for web and the 90th for Apple and Android.
- With **Last 7 days**, the table shows the selected percentile of the most recent day. With **Last 24 hours**, it shows the median of the most recent hour.
- To find a cause, open the trace, choose an attribute such as **Country**, sort by the latest value, and add filters.
- Source: https://firebase.google.com/docs/perf-mon/console (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Attributes](./attributes.md)
- [Alerts](./alerts.md)
