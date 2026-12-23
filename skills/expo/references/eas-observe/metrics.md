---
source: https://docs.expo.dev/eas/observe/reference/metrics/
---

# Expo Observe: Metrics reference

A session starts when the app process launches and ends when it terminates. A user is an anonymous per-installation ID. All durations are in seconds.

## Signature / Usage

Custom params and route name on the TTI event (SDK 56 and later):

```tsx
import { useObserve } from 'expo-observe';

const { markInteractive } = useObserve();

markInteractive({
  params: {
    tenant: 'acme',
    cohort: 'beta',
    cacheHit: true,
  },
});
```

```tsx
import { useObserve } from 'expo-observe';

const { markInteractive } = useObserve();

markInteractive({
  routeName: '/feed',
  params: { cacheHit: true },
});
```

Or mark interactive declaratively:

```tsx
import { ObserveInteractiveMarker } from 'expo-observe';

function Feed({ items }) {
  if (!items) {
    return <Spinner />;
  }

  return (
    <>
      <FeedList items={items} />
      <ObserveInteractiveMarker />
    </>
  );
}
```

## Options / Props

| Metric | Measures | Recommendation |
| --- | --- | --- |
| Cold launch | Process creation to system finished initializing (native only) | Under 1.5s |
| Warm launch | Returning an in-memory process to the foreground | Under 0.5s |
| Bundle load | Loading and evaluating the JavaScript bytecode | Under 0.3s |
| Time to first render (TTR) | Native launch end to the first React render | Under 2s including cold launch |
| Time to interactive (TTI) | Launch until the user can interact; needs `markInteractive()` | Under 3s including cold launch |
| Update download | Expo Update bundle download | — |

### TTI event params

| Param | Meaning |
| --- | --- |
| `expo.frameRate.slowFrames` / `frozenFrames` | Frames of 17 ms or more / 700 ms or more |
| `expo.frameRate.totalDelay` | Total time frames exceeded their target (seconds) |
| `expo.device.lowPowerMode` / `batteryLevel` / `batteryCharging` / `thermalState` | Power and thermal state |
| `expo.network.connected` / `type` / `isExpensive` | Network state |
| `expo.network.isConstrained` (iOS) / `dataSaverEnabled` (Android) | Low Data Mode / Data Saver |
| `expo.network.requests.count` / `failed` / `bytesReceived` / `bytesSent` / `totalDuration` | Requests during launch |
| `expo.network.requests.throughputBytesPerSecond` / `slowest.*` | Throughput and the slowest request (duration, host, status, time to first byte, bytes) |

### Memory warnings (SDK 57+, iOS)

| Param | Meaning |
| --- | --- |
| `expo.memory.allocated` / `physical` / `available` | Bytes (`available` omitted on the Simulator) |
| `expo.memory.warningsCount` | Warnings so far in the session |

## Notes

- Improve launch times by removing unused native modules, shrinking the bundle, lazy-loading screens, and avoiding synchronous I/O or blocking requests at startup. With `expo-updates`, keep `fallbackToCacheTimeout` at `0`.
- `markInteractive()` records only the first call per launch.
- High TTI with low frame delay points to the launch sequence; high delay to main thread contention; frozen frames to hard blocking. High TBT with low TTR looks ready but feels frozen.
- Network params summarize the 200 most recent requests.
- A session ending shortly after `expo.memory.warning` is likely an out-of-memory termination, which isn't reported as a crash.
- Data is deleted after about 90 days (up to 93).
- Source: https://docs.expo.dev/eas/observe/reference/metrics/ (docs/pages/eas/observe/reference/metrics.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Navigation integrations](./integrations-navigation.md)
- [Configuration](./configuration.md)
