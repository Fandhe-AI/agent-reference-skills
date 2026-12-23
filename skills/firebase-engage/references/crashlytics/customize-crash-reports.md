---
source: https://firebase.google.com/docs/crashlytics/customize-crash-reports
---

# Customize crash reports

Which report customizations exist, and on which platforms.

## Signature / Usage

Web: report a handled exception with custom keys. Snippet taken from https://firebase.google.com/docs/crashlytics/web/customize-crash-reports

```typescript
import { recordError, getCrashlytics } from '@firebase/crashlytics';
import { app } from './lib/firebase';

const crashlytics = getCrashlytics(app);

async function submitPaymentForm() {
  try {
    await api.processTransaction();
  } catch (error) {
    // Manually record handled exceptions with diagnostic context
    recordError(crashlytics, error, {
      userTier: 'Premium Gold',
      checkoutStage: 'BillingAddressVerification',
      transactionCode: 'tx_8412_err',
      retryAttempts: 2
    });
    showFallbackBanner(error);
  }
}
```

## Options / Props

| Feature | Web | Apple, Android, Flutter, Unity |
| --- | --- | --- |
| Custom keys | Yes, as attributes | Yes |
| Report exceptions | Yes, `recordError()` | Yes, as non-fatal events |
| Force flush of telemetry | Yes, `flush()` | No |
| Sampling rate | Yes, console or Firebase Telemetry Admin API | No |
| Disable or enable collection | Yes, telemetry endpoints with the Firebase Telemetry Admin API | Yes, automatic collection in the app; see opt-in reporting |
| Custom log messages | Not listed | Yes |
| User identifiers | Not listed | Yes |
| Breadcrumb logs | Not listed | Yes |
| Opt-in reporting | Not listed | Yes, turn off automatic collection and enable it per user in the app |
| GWP-ASan reports | No | Android NDK and Unity only |

## Notes

- Custom keys can be used to search and filter reports in the console.
- Mobile apps store non-fatal events on the device and send them with the next fatal report or the next start.
- `@firebase/crashlytics` 0.2.1 also exports `log()` and an experimental `breadcrumbs()` feature, although this page does not list them for web.
- `api.processTransaction()` and `showFallbackBanner()` are your own functions, as in the official example.
- Do not put personally identifiable information into keys, logs, or messages.
- Web details, including sampling and disabling collection: [official guide](https://firebase.google.com/docs/crashlytics/web/customize-crash-reports).
- Source: https://firebase.google.com/docs/crashlytics/customize-crash-reports (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Crash-free metrics](./crash-free-metrics.md)
