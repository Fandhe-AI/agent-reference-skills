---
source: https://firebase.google.com/docs/ai-logic/production-checklist
---

# Production checklist

Best practices to review before real end users use your app's AI features: access and security, monitoring and limits, and configuration management. Many items can be done as soon as development starts.

## Signature / Usage

**Most critical:** enforce [App Check](./app-check.md), and use [Remote Config](./solutions-remote-config.md) or [server prompt templates](./server-prompt-templates-get-started.md) so that you can change the configuration of your AI feature without releasing a new app version.

The official guide strongly recommends controlling the model name remotely. With Remote Config already initialized as `remoteConfig` (and `getValue` and `fetchAndActivate` imported from `firebase/remote-config`), fetch and activate the value before using it.

Snippet taken from <https://firebase.google.com/docs/ai-logic/change-model-name-remotely>

```javascript
// Fetch and activate Remote Config.
try {
  await fetchAndActivate(remoteConfig);
} catch(err) {
  console.error('Remote Config fetch failed', err);
}

console.log('Remote Config fetched.');

// Assign Remote Config values.
const modelName = getValue(remoteConfig, 'model_name').asString();
```

The full setup, including in-app defaults, is in [Change the model name remotely](./change-model-name-remotely.md).

## Options / Props

| Area | Checklist item |
| --- | --- |
| General | Review the [Firebase launch checklist](https://firebase.google.com/support/guides/launch-checklist) |
| General | Use separate Firebase projects for development, testing, and production ([more](https://firebase.google.com/support/guides/launch-checklist#projects-follow-best-practices)) |
| Security | Review the [Firebase security checklist](https://firebase.google.com/support/guides/security-checklist) and the [AI Logic security checklist](./security-checklist.md) |
| Security | **Enforce** App Check; consider enforcing replay protection |
| Security | Restrict your Firebase API keys |
| Security | Consider enforcing [authenticated-users mode](./auth-mode.md) |
| Monitoring | Set up [AI monitoring](./monitoring.md) |
| Limits | Set per-user rate limits and manage project [quotas](./quotas.md) |
| Billing | On Blaze: monitor usage and set up budget alerts and spend caps |
| Configuration | Use only stable model versions |
| Configuration | Use Remote Config or server prompt templates |
| Configuration | Agent Platform Gemini API only: set the model location |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/production-checklist (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/ai-logic/change-model-name-remotely (retrieved 2026-12-23; the snippet above)

### App Check

App Check verifies that requests come from your authentic app and/or an untampered device, which protects the Gemini API from abuse when it is called directly from the app. On Web the attestation provider is reCAPTCHA Enterprise. Replay protection makes tokens one-time-use only, which gives more protection than the baseline; see [replay protection](./app-check.md).

**Important:** on November 2, 2026 Firebase automatically enforced App Check for Firebase AI Logic in all projects. See the [FAQ](./faq-and-troubleshooting-2.md).

### API key restrictions

Firebase API keys *identify* your project and app; Firebase-related APIs do not use them to *authorize* calls. To prevent unauthorized use:

- Set [Application restrictions](https://cloud.google.com/docs/authentication/api-keys#adding_application_restrictions) in the Google Cloud console; for Web, limit by HTTP referrer.
- Review each key's [API restrictions](https://cloud.google.com/docs/authentication/api-keys#adding_api_restrictions) allowlist: include the Firebase AI Logic API (`firebasevertexai.googleapis.com`), and otherwise only the [APIs required](https://firebase.google.com/docs/projects/api-keys#faq-required-apis-for-restricted-firebase-api-key) by the Firebase services your app uses.

### Authenticated users

With authenticated-users mode, every request via Firebase AI Logic must carry valid Firebase Authentication credentials; unauthenticated requests are rejected with `401: unauthenticated`. Read the [considerations](./auth-mode.md) before enforcing it.

### Monitoring, limits, and billing

- AI monitoring shows request counts, latency, token usage, and error rates. You can also inspect individual traces in the Google Cloud console.
- To limit usage spikes and denial-of-wallet attacks, [set rate limits per user](./quotas.md) (default 100 RPM), and review and manage project quotas in the Google Cloud console for each underlying API.
- On the pay-as-you-go Blaze plan, [monitor usage](./monitoring.md) and set up [budget alerts](https://firebase.google.com/docs/projects/billing/budget-alerts) and [spend caps](https://firebase.google.com/docs/projects/billing/spend-caps).

### Model version

Use only [stable model versions](./models.md) in production (like `gemini-4-hydrogen`). Do **not** use a preview or experimental version or a `-latest` alias.

### Remote configuration

- **Strongly recommended:** change the model name on demand as models are released or shut down.
- Optional: control other parameters, even conditionally, such as model configuration (like max output tokens), safety settings, system instructions, and prompt data.
- Optional: [set a `minimum_version` parameter](https://firebase.google.com/docs/remote-config/use-cases/minimum-version) in Remote Config to prompt or force users to upgrade.

### Location (Agent Platform Gemini API only)

[Set a location](./locations.md) to help optimize quota and prevent latency. If you don't specify one, the default is `global` (when using the new "Agent Platform" initialization syntax). Set it during initialization, or optionally change it dynamically per user location with Remote Config.

## Related

- [Security checklist](./security-checklist.md)
- [App Check](./app-check.md)
- [Change the model name remotely](./change-model-name-remotely.md)
