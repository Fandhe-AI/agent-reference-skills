---
source: https://firebase.google.com/docs/perf-mon/custom-code-traces
---

# Custom code traces

Measure the duration of your own code, with optional metrics and attributes.

## Signature / Usage

`perf` is the instance from `getPerformance(app)`; see [Get started on web](./get-started-web.md).

```javascript
import { trace } from "firebase/performance";

const t = trace(perf, "CUSTOM_TRACE_NAME");
t.start();

// Code that you want to trace
// ...

t.stop();
```

With a custom metric:

```javascript
import { trace } from "firebase/performance";

async function getInventory(inventoryIds) {
  const t = trace(perf, "inventoryRetrieval");

  // Tracks the number of IDs fetched (the metric could help you to optimize in the future)
  t.incrementMetric("numberOfIds", inventoryIds.length);

  // Measures the time it takes to request inventory based on the amount of inventory
  t.start();
  const inventoryData = await retrieveInventory(inventoryIds);
  t.stop();

  return inventoryData;
}
```

With the browser's User Timing API, also before the SDK has loaded:

```javascript
const performance = window.performance;

performance.mark("measurementStart");

// Code that you want to trace
// ...

performance.mark("measurementStop");
performance.measure("customTraceName", "measurementStart", "measurementStop");
```

## Options / Props

| `PerformanceTrace` method | Purpose |
| --- | --- |
| `start()`, `stop()` | Measure; `stop()` logs the trace |
| `record(startTime, duration, options?)` | Log a known duration in milliseconds, with `metrics` and `attributes` |
| `incrementMetric(name, num?)`, `putMetric(name, num)`, `getMetric(name)` | Custom metrics; values are rounded down to integers |
| `putAttribute`, `getAttribute`, `removeAttribute`, `getAttributes` | [Custom attributes](./attributes.md) |

| Limit | Value |
| --- | --- |
| Trace and metric names | 100 characters, no leading `_`, no surrounding whitespace |
| Metrics per trace | 32, including duration |
| Attributes per trace | 5 |

## Notes

- A trace object is for one measurement: a second `start()`, or `stop()` without `start()`, throws. Create a new trace each time.
- In the `getInventory` example, a rejected request skips `t.stop()`, so failed calls are not logged. Call `t.stop()` in a `finally` block if you want to measure them too.
- User Timing traces cannot have custom metrics or attributes.
- Avoid very frequent traces, for example one per animation frame.
- The troubleshooting page says that names have at most 32 characters. This guide and the SDK (metric names) allow 100.
- Method behavior was read from `@firebase/performance` 0.7.15.
- Source: https://firebase.google.com/docs/perf-mon/custom-code-traces (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Attributes](./attributes.md)
- [Console](./console.md)
