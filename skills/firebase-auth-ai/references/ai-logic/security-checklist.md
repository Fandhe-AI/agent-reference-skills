---
source: https://firebase.google.com/docs/ai-logic/security-checklist
---

# Security checklist

Calling the Gemini API directly from web and mobile apps needs defense in depth to protect your backend, quota, and proprietary prompts: verify apps and users, harden prompts and requests, and watch usage and cost.

## Signature / Usage

**Most critical:** enforce [App Check](./app-check.md) for **all versions** of your app. As part of App Check, consider replay protection: enable limited-use tokens at instantiation so that tokens can be made one-time-use only.

Snippet taken from <https://firebase.google.com/docs/ai-logic/app-check>

```javascript
// ...

// During instantiation, enable usage of limited-use tokens.
const ai = getAI(firebaseApp, {
  backend: new GoogleAIBackend(),
  useLimitedUseAppCheckTokens: true
});

// ...
```

With the Agent Platform Gemini API, the official page passes `new AgentPlatformBackend()` as `backend`. Enabling limited-use tokens is only one step: replay protection is set in the console, as described in [App Check](./app-check.md).

## Options / Props

| Area | Checklist item |
| --- | --- |
| App, device, user | **Enforce** App Check; consider replay protection with limited-use tokens |
| App, device, user | Restrict your Firebase API keys |
| App, device, user | Consider enforcing [authenticated-users mode](./auth-mode.md) |
| Prompts and requests | Use [server prompt templates](./server-prompt-templates-get-started.md) |
| Prompts and requests | Consider enforcing [template-only mode](https://firebase.google.com/docs/ai-logic/server-prompt-templates/template-only-mode) |
| Monitoring | Set up [AI monitoring](./monitoring.md) |
| Limits | Set per-user rate limits and manage [quotas](./quotas.md) |
| Billing | On Blaze: monitor usage and set up budget alerts and spend caps |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/security-checklist (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/ai-logic/app-check (retrieved 2026-12-23; the snippet above)

### App Check

- It verifies that requests come from your authentic app and/or an untampered device. On Web the attestation provider is reCAPTCHA Enterprise.
- On November 2, 2026 Firebase automatically enforced App Check for Firebase AI Logic in all projects.
- For local development, use the [debug provider](../app-check/web-debug-provider.md), then register the app with a production attestation provider before releasing to end users.
- **Warning:** if you unenforce App Check (strongly **not** recommended), on January 21, 2027 Firebase will automatically re-enforce it and it can't be unenforced. See the [FAQ](./faq-and-troubleshooting-2.md).

### API key restrictions

Firebase API keys *identify* your project and app; Firebase-related APIs do not use them to *authorize* calls.

- Set [Application restrictions](https://cloud.google.com/docs/authentication/api-keys#adding_application_restrictions) in the Google Cloud console; for Web, limit by HTTP referrer.
- Review each key's [API restrictions](https://cloud.google.com/docs/authentication/api-keys#adding_api_restrictions) allowlist: include the Firebase AI Logic API (`firebasevertexai.googleapis.com`), and otherwise only the [APIs required](https://firebase.google.com/docs/projects/api-keys#faq-required-apis-for-restricted-firebase-api-key) by the Firebase services your app uses.

### Authenticated-users mode

Unauthenticated requests are rejected with `401: unauthenticated`.

**Important:** this is a **project-wide** setting, and all apps in the project that use Firebase AI Logic must also use Firebase Authentication. Before enforcing it in production, make sure all active, distributed app versions authenticate users before sending requests.

### Server prompt templates

Templates keep prompts, system instructions, and model configuration in the cloud instead of client code, where they could be extracted by decompiling the binary. The app sends only a template ID and input variables, and you can update prompts or switch models without a new release.

Templates that accept variables can **still be susceptible to prompt injection**, because user input is concatenated into the final prompt:

- Validate and sanitize all user input on the client before passing it to a template (such as character limits and expected formats).
- Add system instructions in the template that define guardrails for how user input is processed.

### Template-only mode

Consider it once all app features use templates. Firebase AI Logic then blocks all direct, un-templated requests to the Gemini API (`403: unauthorized`), so arbitrary prompts cannot be sent.

**Important:** this is a **project-wide** setting. Before enforcing it in production, make sure all active, distributed app versions use server prompt templates.

### Monitoring, limits, and billing

- AI monitoring shows request counts, latency, token usage, and error rates, including `401` auth failures and `403` template-only blocks. Individual traces can also be inspected in the Google Cloud console.
- To limit usage spikes and denial-of-wallet attacks, [set rate limits per user](./quotas.md) (default 100 RPM), and review and manage project quotas in the Google Cloud console for each underlying API.
- On the pay-as-you-go Blaze plan, [monitor usage](./monitoring.md) and set up [budget alerts](https://firebase.google.com/docs/projects/billing/avoid-surprise-bills#set-up-budgets) and [spend caps](https://firebase.google.com/docs/projects/billing/avoid-surprise-bills#set-up-spend-cap).

### Next steps

See also the general [Firebase security checklist](https://firebase.google.com/support/guides/security-checklist) and [pricing](./pricing.md).

## Related

- [Production checklist](./production-checklist.md)
- [App Check](./app-check.md)
- [Authenticated-users mode](./auth-mode.md)
