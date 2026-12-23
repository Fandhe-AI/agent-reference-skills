# app-check

| Name | Description | Path |
| --- | --- | --- |
| overview | What App Check protects, attestation providers, relationship to Authentication, quotas | [overview.md](./overview.md) |
| cloud-functions | `enforceAppCheck`, replay protection with `consumeAppCheckToken`, limited-use tokens | [cloud-functions.md](./cloud-functions.md) |
| monitor-functions-metrics | Callable request verification logs and logs-based metrics | [monitor-functions-metrics.md](./monitor-functions-metrics.md) |
| custom-provider | Token acquisition endpoint with `createToken` and token TTL | [custom-provider.md](./custom-provider.md) |
| custom-resource-backend | Token verification on your own backend, JWT checks, `consume` replay protection | [custom-resource-backend.md](./custom-resource-backend.md) |
| enable-enforcement | Console steps for enforcement and replay protection | [enable-enforcement.md](./enable-enforcement.md) |
| monitor-metrics | Request metric categories and when to enforce | [monitor-metrics.md](./monitor-metrics.md) |
| web-recaptcha-enterprise-provider | Web setup with `ReCaptchaEnterpriseProvider`, TTL, risk threshold | [web-recaptcha-enterprise-provider.md](./web-recaptcha-enterprise-provider.md) |
| web-recaptcha-provider | Web setup with `ReCaptchaV3Provider` (upgrade to Enterprise recommended) | [web-recaptcha-provider.md](./web-recaptcha-provider.md) |
| web-custom-provider | Web `CustomProvider` and `initializeAppCheck` | [web-custom-provider.md](./web-custom-provider.md) |
| web-custom-resource | Send `X-Firebase-AppCheck` with `getToken` / `getLimitedUseToken` | [web-custom-resource.md](./web-custom-resource.md) |
| web-debug-provider | `FIREBASE_APPCHECK_DEBUG_TOKEN` for localhost and CI | [web-debug-provider.md](./web-debug-provider.md) |
| recaptcha-keys | Score-based reCAPTCHA Enterprise key creation | [recaptcha-keys.md](./recaptcha-keys.md) |
| cloud-audit-logs | Audit-logged App Check methods, permissions, and filters | [cloud-audit-logs.md](./cloud-audit-logs.md) |
