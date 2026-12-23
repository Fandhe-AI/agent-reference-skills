---
source: https://docs.expo.dev/eas/observe/traces/
---

# Expo Observe: Traces

A trace shows how long an operation and its steps take. Each step is a span (OpenTelemetry data model, W3C Trace Context IDs). Custom spans require SDK 58 with `expo-observe` 58.0.18 or later.

## Signature / Usage

`withSpan` ends the span when the callback settles, and marks it `'error'` on failure:

```tsx
import { Observe } from 'expo-observe';

async function checkout(cart: Cart) {
  return await Observe.withSpan('checkout', async span => {
    span.setAttributes({ 'cart.items': cart.items.length });
    return await submitOrder(cart);
  });
}
```

`startSpan` returns a span that you end yourself:

```tsx
import { Observe } from 'expo-observe';

async function upload(photo: Photo) {
  const span = Observe.startSpan('photo.upload', { attributes: { 'photo.bytes': photo.size } });

  try {
    await uploadPhoto(photo);
    span.end();
  } catch (error) {
    span.end({ status: 'error', message: String(error) });
    throw error;
  }
}
```

Pass `parent` to nest spans (there is no automatic nesting):

```tsx
await Observe.withSpan('checkout', async checkout => {
  await Observe.withSpan('checkout.validate-cart', () => validateCart(), { parent: checkout });
  await Observe.withSpan('checkout.submit-order', () => submitOrder(), { parent: checkout });
});
```

### View traces from the CLI

```sh
# List span names with counts
eas observe:traces

# List individual spans with one name
eas observe:traces --name checkout

# Show every span of one trace as a tree
eas observe:trace <trace-id>
```

`observe:traces` also filters with flags such as `--status` and `--min-duration` (milliseconds); run `eas observe:traces --help` for the rest. `eas observe:session` shows spans in the timeline of a session. In the dashboard, open **Observe > Traces**.

## Options / Props

| API | Description |
| --- | --- |
| `Observe.withSpan(name, fn, options)` | Measures a callback |
| `Observe.startSpan(name, options)` | Span with `setAttributes`, `addEvent`, `end({ status, message })` |
| `Observe.recordSpan(name, { startTime, endTime })` | Records a measured operation (Unix epoch milliseconds, not `performance.now()`) |

## Notes

- A span is sent only if `end()` is called; only the first call counts. At most 32 events per span reach the server. Each span counts as one event of your quota.
- Spans keep running in the background; end them in an `AppState` listener to stop measuring.
- Names must be non-empty, at most 256 characters, and not start with `expo.`. Keep PII out of names and attributes.
- `dispatchingEnabled`, `dispatchInDebug`, and `sampleRate` apply; `errorSampleRate` and `ignoredEvents` don't. At most 2,000 unsent spans are kept.
- Network spans are off by default (see configuration.md).
- Source: https://docs.expo.dev/eas/observe/traces/ (docs/pages/eas/observe/traces.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Configuration](./configuration.md)
- [EAS CLI](./eas-cli.md)
