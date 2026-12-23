---
source: https://firebase.google.com/docs/app-check/monitor-metrics
---

# Monitor App Check request metrics

After adding the App Check SDK and before enforcing it, check that enforcement will not disrupt legitimate users. For Firebase AI Logic, SQL Connect, Realtime Database, Cloud Firestore, Cloud Storage, Authentication, Google Identity for iOS, Maps JavaScript API, and Places API (New), use the App Check request metrics screen.

## Signature / Usage

In the Firebase console, open **Security** > **App Check** > **APIs** tab to view the request metrics of a product.

Callable functions are not covered by this screen; make the same decision from their logs, as in [Monitor callable functions](./monitor-functions-metrics.md). The log filter for that:

Snippet taken from <https://firebase.google.com/docs/app-check/monitor-functions-metrics>.

```text
resource.type="cloud_function"
resource.labels.function_name="YOUR_CLOUD_FUNCTION"
resource.labels.region="us-central1"
labels.firebase-log-type="callable-request-verification"
```

## Options / Props

| Name | Description |
| --- | --- |
| Verified | Requests with a valid App Check token; only these are allowed after enforcement |
| Outdated client | No App Check token; possibly an older app version without the App Check SDK |
| Unknown origin | No App Check token and not apparently from the Firebase SDK; possibly stolen API keys or forged requests |
| Invalid | Invalid App Check token; possibly an inauthentic client or an emulated environment |
| Reused token | Token already used by a previous request. With replay protection enforced, a token can be used only once |

## Notes

- Source: https://firebase.google.com/docs/app-check/monitor-metrics (retrieved 2026-12-23)
- Enforce App Check as early as possible. With Firebase AI Logic, enforce it before you commit the app to a public source repository, share it, or make it public.
- Replay protection monitoring is available only for Firebase AI Logic. For custom backends (beta) you need your own monitoring.
- The official page says the metrics are broken down into four categories but lists five, including "Reused token"; the table lists all five.

### When to enforce

- Almost all recent requests are from verified clients: consider enabling enforcement.
- A significant portion are likely from outdated clients: wait for more users to update, because enforcing breaks app versions without the App Check SDK.
- The app has not launched yet: enable enforcement immediately.

## Related

- [Enable enforcement](./enable-enforcement.md)
- [Monitor callable functions](./monitor-functions-metrics.md)
