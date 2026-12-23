---
source: https://firebase.google.com/docs/app-check/enable-enforcement
---

# Enable App Check enforcement

Once you [understand how enforcement will affect your users](./monitor-metrics.md), enable it for Firebase AI Logic, SQL Connect, Realtime Database, Cloud Firestore, Cloud Storage, Authentication, Google Identity for iOS, Maps JavaScript API, or Places API (New). All unverified requests to that product are then rejected. For callable functions, see [Enforce App Check in Cloud Functions](./cloud-functions.md).

## Signature / Usage

1. In the Firebase console, go to **Security** > **App Check**.
2. Expand the metrics view of the product.
3. Click **Enforce** and confirm.

It can take up to 15 minutes for enforcement to take effect.

### Replay protection (beta)

By default App Check uses session tokens, cached and re-used until their TTL (30 minutes to 7 days) expires. This is baseline protection. With replay protection:

- Requests that use session tokens are blocked; only a newly minted limited-use token is allowed.
- The token is consumed after verification, so it can be used only once.
- The SDK generates a new token for each request, which can add latency and, depending on the attestation provider, cost.

To enforce it:

1. Enable limited-use tokens in your app. For Firebase AI Logic on the web:

Snippet taken from <https://firebase.google.com/docs/ai-logic/app-check>.

```javascript
// ...

// During instantiation, enable usage of limited-use tokens.
const ai = getAI(firebaseApp, {
  backend: new GoogleAIBackend(),
  useLimitedUseAppCheckTokens: true
});

// ...
```

2. In the Firebase console, go to **Security** > **App Check** and expand the metrics view of the protected API.
3. Make sure that baseline protection is **Enforced**, then click **Continue**.
4. For replay protection, choose **Unenforced (monitoring only)** or **Enforced**.

## Options / Props

| Name | Description |
| --- | --- |
| Enforce | Rejects all unverified requests to the product |
| Replay protection: Unenforced (monitoring only) | Recommended while many users may still run versions without limited-use tokens |
| Replay protection: Enforced | Blocks session tokens and reused tokens |

## Notes

- Source: https://firebase.google.com/docs/app-check/enable-enforcement (retrieved 2026-12-23)
- Among standard Google services, replay protection is currently available only for Firebase AI Logic. It is also available (beta) for [custom backends](./custom-resource-backend.md).
- Before enforcing replay protection, watch **Unverified: Reused token** in the **APIs** tab (requests with an already used token). If a significant share of recent requests is in this category, wait for more users to update.
- `firebaseApp` in the snippet is your Firebase app; import `getAI` and `GoogleAIBackend` from `firebase/ai`.

## Related

- [Monitor request metrics](./monitor-metrics.md)
- [Protect AI Logic with App Check](../ai-logic/app-check.md)
