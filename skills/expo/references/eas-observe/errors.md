---
source: https://docs.expo.dev/eas/observe/errors/
---

# Expo Observe: Error reporting

Error reporting requires SDK 57 or later; native crashes require `expo-observe` 57.0.21 or later. Errors are persisted, batched, and shown in **Observe > Errors**.

## Signature / Usage

Unhandled JavaScript errors are recorded automatically. To turn that off:

```tsx
import { Observe } from 'expo-observe';

Observe.configure({
  errorHandlingEnabled: false,
});
```

Render errors with a component stack and a fallback UI:

```tsx
import { ObserveErrorBoundary } from 'expo-observe';

export default function FeedScreen() {
  return (
    <ObserveErrorBoundary
      fallback={({ error, resetError }) => <ErrorScreen error={error} onRetry={resetError} />}>
      <Feed />
    </ObserveErrorBoundary>
  );
}
```

Handled errors, with attributes:

```tsx
Observe.reportError(error, {
  attributes: { 'api.operation': 'syncCart', 'http.status': 503 },
});
```

### Source maps for builds and updates

```json eas.json
{
  "build": {
    "production": {
      "uploadSourceMaps": true
    }
  }
}
```

```sh
eas update --upload-source-maps
```

### Native debug symbols

```json eas.json
{
  "build": {
    "production": {
      "android": {
        "uploadDebugSymbols": true
      },
      "ios": {
        "uploadDebugSymbols": true
      }
    }
  }
}
```

### Trigger a workflow on a new error

```yaml .eas/workflows/review-observe-error.yml
name: Review a new Observe error

on:
  observe:
    new_error:
      environments: [production]
      platforms: [android, ios]
      if: ${{ observe.event.severity == 'fatal' }}

jobs:
  error_details:
    type: doc
    params:
      md: |
        # New fatal error
        - Type: ${{ observe.event.exception.type }}
        - Message: ${{ observe.event.exception.message }}
        - Environment: ${{ observe.event.environment }}
        - Platform: ${{ observe.event.platform }}
  review:
    needs: [error_details]
    type: require-approval
```

## Options / Props

| Source | Description |
| --- | --- |
| JavaScript | Unhandled errors, `ObserveErrorBoundary`, `Observe.reportError` |
| Native | Android: uncaught Java / Kotlin exceptions, and OS crash records on Android 11+ (for example `SIGSEGV`). iOS: MetricKit reports; uncaught Objective-C / Swift exceptions on iOS 17+. |

| Requirement | Version |
| --- | --- |
| JavaScript source map upload with builds | EAS CLI 22.0.0+ |
| Source map upload with `eas update --upload-source-maps` | EAS CLI 24.9.0+ |
| Debug symbol upload with builds | EAS CLI 28.3.0+ (Android), 28.1.0+ (iOS) |
| iOS native symbolication | `expo-observe` 57.0.25+ (SDK 57) or 58.0.5+ (SDK 58) |

## Notes

- Native crashes aren't recorded on tvOS or the iOS Simulator. ANRs and out-of-memory terminations aren't recorded on either platform, according to the guide.
- `errorHandlingEnabled: false` affects only unhandled JavaScript errors.
- Upload of source maps and debug symbols works only for builds on Expo Build servers, not `eas build --local`. Source code (`sourcesContent`) is removed from source maps before upload.
- To upload symbols yourself: Android `android/app/build/outputs/mapping/release/mapping.txt` (R8 is on by default in new projects; max 256 MiB); iOS dSYM `.zip` (max 1 GB, 1,000 files, 2 GB uncompressed, no password). Upload in the error dialog or **Project settings > Observe debug symbols**; it also applies to earlier crashes.
- R8 `-renamesourcefileattribute` removes the mapping ID, so frames can't be matched.
- `on.observe.new_error` fires once per new error group (per project, environment, and fingerprint); the event context has no stack trace.
- Keep PII out of error messages.
- Source: https://docs.expo.dev/eas/observe/errors/ (docs/pages/eas/observe/errors.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Configuration](./configuration.md)
- [Workflows syntax](../eas-submit-workflows/workflows-syntax.md)
