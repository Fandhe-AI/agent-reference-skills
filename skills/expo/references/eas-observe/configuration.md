---
source: https://docs.expo.dev/eas/observe/configuration/
---

# Expo Observe: Configuration

Configure with `Observe.configure()` at runtime, and with `extra.eas.observe` / the config plugin at build time.

## Signature / Usage

```tsx
import { Observe } from 'expo-observe';

// Dispatch metrics from ~3% of installations, and errors from all installations.
Observe.configure({
  sampleRate: 0.03,
  errorSampleRate: 1,
});
```

```tsx
import { Observe } from 'expo-observe';

Observe.configure({
  ignoredMetrics: ['expo.app_startup.tti'],
  ignoredEvents: ['reanimated.warning', 'checkout.completed'],
});
```

```tsx
import { Observe } from 'expo-observe';

Observe.configure({
  dispatchInDebug: true,
});
```

### Custom endpoint

OTLP over HTTP (JSON) to `<endpointUrl>/<project-id>/v1/metrics`, `/v1/logs`, and `/v1/traces`:

```json app.json
{
  "expo": {
    "extra": {
      "eas": {
        "observe": {
          "endpointUrl": "https://your-custom-endpoint.com"
        }
      }
    }
  }
}
```

### Network traces (SDK 58 and later)

```ts
Observe.configure({
  networkTraces: { filter: { hosts: ['api.myapp.com'], methods: ['GET', 'POST'] } },
});
```

### User consent (`expo-observe` 58.1.0 and later)

```json app.json
{
  "expo": {
    "plugins": [["expo-observe", { "consent": "not-granted" }]]
  }
}
```

```tsx
import { Observe } from 'expo-observe';

await Observe.setConsent(userAccepted ? 'granted' : 'not-granted');
```

## Options / Props

| Option | Description |
| --- | --- |
| `sampleRate` | Fraction of installations (0 to 1), deterministic per installation |
| `errorSampleRate` | Minimum fraction that sends errors |
| `ignoredMetrics` / `ignoredEvents` | Record but never send |
| `dispatchInDebug` | Send from debug builds (testing only) |
| `dispatchingEnabled` | `false` drops pending data and stops sending |
| `environment` | Defaults to `process.env.NODE_ENV`, else `production` |
| `networkTraces` | `true`, or `{ enabled, filter: { hosts, methods } }`; off by default |
| `extra.eas.observe.endpointUrl` / `compression` | Custom endpoint; `"gzip"` or `"none"` |
| plugin `consent` | `'granted'` (default) or `'not-granted'` |

## Notes

- `compression` was added in `expo-observe` 59.0.3 and is not in 58.1.2 (checked in the published tarballs and CHANGELOG); the guide has no version note. It defaults to `none` for a custom endpoint and `gzip` for the Expo endpoint.
- Changing `endpointUrl`, `compression`, or plugin `consent` needs `npx expo prebuild` and a new build.
- Stored URLs redact user names, passwords, and a fixed list of signature query parameters; other query values are stored as-is.
- Without consent, nothing is written or sent except the consent value and client ID; a revoke deletes stored data. `dispatchingEnabled: false` only stops uploads, so use consent when users must agree first. Without `consent` support in the app config, set the native `expo.modules.observe.CONSENT` meta-data (Android) or the `ExpoObserve.consent` Info.plist key.
- The dashboard toggle **Observe data ingestion** (account or project) stops server-side intake without an app update.
- Source: https://github.com/expo/expo/blob/main/packages/expo-observe/CHANGELOG.md (59.0.3: `compression`; read from the published `expo-observe` 59.0.5 tarball, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/observe/configuration/ (docs/pages/eas/observe/configuration.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Get started](./get-started.md)
- [Traces](./traces.md)
