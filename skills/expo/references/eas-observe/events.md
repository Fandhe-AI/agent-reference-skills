---
source: https://docs.expo.dev/eas/observe/events/
---

# Expo Observe: User-defined events

Record named events that the built-in metrics don't cover. They are persisted, batched, and sent as OpenTelemetry log records.

## Signature / Usage

```tsx
Observe.logEvent('report.exported', {
  attributes: {
    format: 'csv',
    rowCount: 1248,
    durationMs: 532,
    filters: ['status:active', 'region:us-west'],
  },
});
```

```tsx
Observe.logEvent('sync.failed', {
  severity: 'error',
  attributes: { reason: 'network_timeout' },
});
```

## Options / Props

| Option | Description |
| --- | --- |
| name (first argument) | Stable lowercase dot-separated identifier; the dashboard groups by exact name |
| `attributes` | `string`, `number`, `boolean`, arrays, nested objects; other values are dropped |
| `severity` | `trace`, `debug`, `info` (default), `warn`, `error`, `fatal` |
| `body` | Free-form message |
| `displayName` | Label shown only in the session timeline |

## Notes

- Keep personally identifiable information out of names, attribute keys, and values.
- `expo.` names are reserved: `logEvent` drops such events and attribute keys (with a warning in development). Integrations log their own events, such as `expo-image.oversized`.
- View with `eas observe:events` or **Observe > Events**.
- Source: https://docs.expo.dev/eas/observe/events/ (docs/pages/eas/observe/events.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Traces](./traces.md)
- [Third-party integrations](./integrations-third-party.md)
