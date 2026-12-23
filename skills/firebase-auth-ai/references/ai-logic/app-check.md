---
source: https://firebase.google.com/docs/ai-logic/app-check
---

# Protect Firebase AI Logic with App Check

Calling the Gemini API directly from a web app exposes it to abuse by unauthorized clients. Use Firebase AI Logic, a proxy gateway that verifies App Check before a request reaches the Gemini API, and enforce App Check. It protects both the Gemini Developer API and the Agent Platform Gemini API (formerly Vertex AI).

**On November 2, 2026, Firebase automatically enforced App Check for Firebase AI Logic in all projects.** If you unenforced or delayed it, see [Enforcement deadline](#enforcement-deadline).

## Signature / Usage

1. **Enforce App Check** (if it is not already): **Security** > **App Check** > **APIs** tab, click the **Firebase AI Logic** row, click **Set up**, set **Baseline protection** to **Enforced**, set **Replay protection** to **Disabled**, and confirm.
2. **Local development**: set up the [debug provider](../app-check/web-debug-provider.md) in a debug build. **Keep your debug token and debug build private**: do not commit the debug token to a public repository, and do not ship the debug token or the debug build in production builds of your app.

```javascript
self.FIREBASE_APPCHECK_DEBUG_TOKEN = true;
initializeAppCheck(app, { /* App Check options */ });
```

3. **Production**: register your apps and set up a production attestation provider. For Web this is [reCAPTCHA Enterprise](../app-check/web-recaptcha-enterprise-provider.md), or a [custom provider](../app-check/custom-provider.md) if the built-in ones are not enough.

You do not need to register apps to enforce App Check for a pre-production app that only uses the debug provider, but you must register them before releasing to end users.

### Replay protection

By default App Check uses session tokens (TTL 30 minutes to 7 days) that can be re-used until they expire; this is baseline protection. With replay protection, only a newly minted limited-use token is accepted, and it is consumed after verification, so it can be used only once. The SDK generates a new token for each request, which can add latency and cost.

Minimum Web SDK version for replay protection: 12.14.0.

1. Enable limited-use tokens when you create the service instance.

```javascript
// ...

// During instantiation, enable usage of limited-use tokens.
const ai = getAI(firebaseApp, {
  backend: new GoogleAIBackend(),
  useLimitedUseAppCheckTokens: true
});

// ...
```

2. In the **APIs** tab, click the Firebase AI Logic row, click **Set up**, keep **Baseline protection** as **Enforced**, and set **Replay protection** to **Monitoring only** or **Enforced**.

## Options / Props

| Name | Description |
| --- | --- |
| `useLimitedUseAppCheckTokens` | `getAI` option. Uses limited-use App Check tokens |
| Replay protection: Monitoring only | Use while many users may run versions without limited-use tokens; watch **Unverified: Reused token** |
| Replay protection: Enforced | Blocks session tokens and reused tokens |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/app-check (retrieved 2026-12-23)
- Enforce App Check as early as possible, before you commit the app to a public source repository, share it, or make it public. All app versions that use Firebase AI Logic need it.
- The Firebase AI Logic API (`firebasevertexai.googleapis.com`) must be enabled in the project.
- Limited-use tokens have a fixed TTL of 5 minutes and are not cached. If you only enable them without enforcing replay protection, they can be re-used until they expire, and session tokens are still accepted.
- Consider controlling limited-use tokens with a Remote Config parameter rather than hard-coding the setting. Read the value before the first `getAI()` call: in `@firebase/ai` 3.2.0 the option is fixed when the instance for an app and backend is created, and a later `getAI()` call with a different value throws.
- `firebaseApp` and `app` are your Firebase app; import `getAI` and `GoogleAIBackend` from `firebase/ai`. With the Agent Platform Gemini API, the official page uses `AgentPlatformBackend` instead of `GoogleAIBackend`.
- App Check does not authenticate users.
- The official pages name the same replay protection option differently: **Monitoring only** here and **Unenforced (monitoring only)** in [Enable App Check enforcement](../app-check/enable-enforcement.md).
- For the `403 PERMISSION_DENIED` errors that App Check causes, see [Error codes](./error-codes.md).

### Enforcement deadline

- Unenforcing App Check is strongly **not** recommended. You can unenforce it only until January 21, 2027 (**Set up** > **Baseline protection: Unenforced (monitoring only)**, replay protection **Disabled** or **Monitoring only**). On January 21, 2027, Firebase automatically re-enforces App Check, and it cannot be unenforced after that.
- If your project had delayed the November 2026 auto-enforcement, you can move the date in the **Enforces:** date picker of the Firebase AI Logic row, up to January 21, 2027.
- While App Check is unenforced, the Gemini API is vulnerable to abuse. If you only want to try things out, use the debug provider instead.

### App that is already released

Released versions without App Check send unverified requests, which are blocked while App Check is enforced.

1. Temporarily unenforce App Check (only possible until January 21, 2027).
2. Ship a production attestation provider as soon as possible, ideally with limited-use tokens enabled.
3. [Monitor request metrics](../app-check/monitor-metrics.md).
4. Enforce App Check (and optionally replay protection) once almost all requests are verified, and before January 21, 2027.

## Related

- [App Check overview](../app-check/overview.md)
- [Enable App Check enforcement](../app-check/enable-enforcement.md)
- [Error codes](./error-codes.md)
