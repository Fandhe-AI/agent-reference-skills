---
source: https://firebase.google.com/docs/app-check/cloud-audit-logs
---

# Cloud Audit Logs for Firebase App Check

Cloud Audit Logs record administrative and data access operations on App Check resources. Query them in the Logs Explorer.

## Signature / Usage

In the [Logs Explorer](https://console.cloud.google.com/logs/query), run:

```text
protoPayload.serviceName="firebaseappcheck.googleapis.com"
```

To filter by method, use `protoPayload.methodName="<full method name>"`, for example `protoPayload.methodName="google.firebase.appcheck.v1.ConfigService.CreateDebugToken"`.

## Options / Props

### ConfigService (v1)

Method names are prefixed with `google.firebase.appcheck.v1.ConfigService.`.

| Method | Permission | Permission type | Audit log type |
| --- | --- | --- | --- |
| `BatchGetAppAttestConfigs` | `firebaseappcheck.appAttestConfig.get` | ADMIN_READ | Data access |
| `BatchGetDeviceCheckConfigs` | `firebaseappcheck.deviceCheckConfig.get` | ADMIN_READ | Data access |
| `BatchGetPlayIntegrityConfigs` | `firebaseappcheck.playIntegrityConfig.get` | ADMIN_READ | Data access |
| `BatchGetRecaptchaEnterpriseConfigs` | `firebaseappcheck.recaptchaEnterpriseConfig.get` | ADMIN_READ | Data access |
| `BatchGetRecaptchaV3Configs` | `firebaseappcheck.recaptchaConfig.get` | ADMIN_READ | Data access |
| `BatchUpdateResourcePolicies` | `firebaseappcheck.resourcePolicies.update` | ADMIN_WRITE | Admin activity |
| `BatchUpdateServices` | `firebaseappcheck.services.update` | ADMIN_WRITE | Admin activity |
| `CreateDebugToken` | `firebaseappcheck.debugTokens.update` | ADMIN_WRITE | Admin activity |
| `CreateResourcePolicy` | `firebaseappcheck.resourcePolicies.update` | ADMIN_WRITE | Admin activity |
| `DeleteDebugToken` | `firebaseappcheck.debugTokens.update` | ADMIN_WRITE | Admin activity |
| `DeleteResourcePolicy` | `firebaseappcheck.resourcePolicies.update` | ADMIN_WRITE | Admin activity |
| `GetAppAttestConfig` | `firebaseappcheck.appAttestConfig.get` | ADMIN_READ | Data access |
| `GetDebugToken` | `firebaseappcheck.debugTokens.get` | ADMIN_READ | Data access |
| `GetDeviceCheckConfig` | `firebaseappcheck.deviceCheckConfig.get` | ADMIN_READ | Data access |
| `GetPlayIntegrityConfig` | `firebaseappcheck.playIntegrityConfig.get` | ADMIN_READ | Data access |
| `GetRecaptchaEnterpriseConfig` | `firebaseappcheck.recaptchaEnterpriseConfig.get` | ADMIN_READ | Data access |
| `GetRecaptchaV3Config` | `firebaseappcheck.recaptchaConfig.get` | ADMIN_READ | Data access |
| `GetResourcePolicy` | `firebaseappcheck.resourcePolicies.get` | ADMIN_READ | Data access |
| `GetService` | `firebaseappcheck.services.get` | ADMIN_READ | Data access |
| `ListDebugTokens` | `firebaseappcheck.debugTokens.get` | ADMIN_READ | Data access |
| `ListResourcePolicies` | `firebaseappcheck.resourcePolicies.get` | ADMIN_READ | Data access |
| `ListServices` | `firebaseappcheck.services.get` | ADMIN_READ | Data access |
| `UpdateAppAttestConfig` | `firebaseappcheck.appAttestConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdateDebugToken` | `firebaseappcheck.debugTokens.update` | ADMIN_WRITE | Admin activity |
| `UpdateDeviceCheckConfig` | `firebaseappcheck.deviceCheckConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdatePlayIntegrityConfig` | `firebaseappcheck.playIntegrityConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdateRecaptchaEnterpriseConfig` | `firebaseappcheck.recaptchaEnterpriseConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdateRecaptchaV3Config` | `firebaseappcheck.recaptchaConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdateResourcePolicy` | `firebaseappcheck.resourcePolicies.update` | ADMIN_WRITE | Admin activity |
| `UpdateService` | `firebaseappcheck.services.update` | ADMIN_WRITE | Admin activity |

### TokenVerificationService (v1)

Method names are prefixed with `google.firebase.appcheck.v1.TokenVerificationService.`.

| Method | Permission | Permission type | Audit log type |
| --- | --- | --- | --- |
| `MintAppCheckToken` | `firebaseappcheck.tokens.mint` | ADMIN_READ | Data access |

### ConfigService (v1beta)

Method names are prefixed with `google.firebase.appcheck.v1beta.ConfigService.`.

| Method | Permission | Permission type | Audit log type |
| --- | --- | --- | --- |
| `BatchGetAppAttestConfigs` | `firebaseappcheck.appAttestConfig.get` | ADMIN_READ | Data access |
| `BatchGetDeviceCheckConfigs` | `firebaseappcheck.deviceCheckConfig.get` | ADMIN_READ | Data access |
| `BatchGetPlayIntegrityConfigs` | `firebaseappcheck.playIntegrityConfig.get` | ADMIN_READ | Data access |
| `BatchGetRecaptchaConfigs` | `firebaseappcheck.recaptchaConfig.get` | ADMIN_READ | Data access |
| `BatchGetRecaptchaEnterpriseConfigs` | `firebaseappcheck.recaptchaEnterpriseConfig.get` | ADMIN_READ | Data access |
| `BatchGetRecaptchaV3Configs` | `firebaseappcheck.recaptchaConfig.get` | ADMIN_READ | Data access |
| `BatchUpdateResourcePolicies` | `firebaseappcheck.resourcePolicies.update` | ADMIN_WRITE | Admin activity |
| `BatchUpdateServices` | `firebaseappcheck.services.update` | ADMIN_WRITE | Admin activity |
| `CreateDebugToken` | `firebaseappcheck.debugTokens.update` | ADMIN_WRITE | Admin activity |
| `CreateResourcePolicy` | `firebaseappcheck.resourcePolicies.update` | ADMIN_WRITE | Admin activity |
| `DeleteDebugToken` | `firebaseappcheck.debugTokens.update` | ADMIN_WRITE | Admin activity |
| `DeleteResourcePolicy` | `firebaseappcheck.resourcePolicies.update` | ADMIN_WRITE | Admin activity |
| `GetAppAttestConfig` | `firebaseappcheck.appAttestConfig.get` | ADMIN_READ | Data access |
| `GetDebugToken` | `firebaseappcheck.debugTokens.get` | ADMIN_READ | Data access |
| `GetDeviceCheckConfig` | `firebaseappcheck.deviceCheckConfig.get` | ADMIN_READ | Data access |
| `GetPlayIntegrityConfig` | `firebaseappcheck.playIntegrityConfig.get` | ADMIN_READ | Data access |
| `GetRecaptchaConfig` | `firebaseappcheck.recaptchaConfig.get` | ADMIN_READ | Data access |
| `GetRecaptchaEnterpriseConfig` | `firebaseappcheck.recaptchaEnterpriseConfig.get` | ADMIN_READ | Data access |
| `GetRecaptchaV3Config` | `firebaseappcheck.recaptchaConfig.get` | ADMIN_READ | Data access |
| `GetResourcePolicy` | `firebaseappcheck.resourcePolicies.get` | ADMIN_READ | Data access |
| `GetService` | `firebaseappcheck.services.get` | ADMIN_READ | Data access |
| `ListDebugTokens` | `firebaseappcheck.debugTokens.get` | ADMIN_READ | Data access |
| `ListResourcePolicies` | `firebaseappcheck.resourcePolicies.get` | ADMIN_READ | Data access |
| `ListServices` | `firebaseappcheck.services.get` | ADMIN_READ | Data access |
| `UpdateAppAttestConfig` | `firebaseappcheck.appAttestConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdateDebugToken` | `firebaseappcheck.debugTokens.update` | ADMIN_WRITE | Admin activity |
| `UpdateDeviceCheckConfig` | `firebaseappcheck.deviceCheckConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdatePlayIntegrityConfig` | `firebaseappcheck.playIntegrityConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdateRecaptchaConfig` | `firebaseappcheck.recaptchaConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdateRecaptchaEnterpriseConfig` | `firebaseappcheck.recaptchaEnterpriseConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdateRecaptchaV3Config` | `firebaseappcheck.recaptchaConfig.update` | ADMIN_WRITE | Admin activity |
| `UpdateResourcePolicy` | `firebaseappcheck.resourcePolicies.update` | ADMIN_WRITE | Admin activity |
| `UpdateService` | `firebaseappcheck.services.update` | ADMIN_WRITE | Admin activity |

### TokenVerificationService (v1beta)

Method names are prefixed with `google.firebase.appcheck.v1beta.TokenVerificationService.`.

| Method | Permission | Permission type | Audit log type |
| --- | --- | --- | --- |
| `MintAppCheckToken` | `firebaseappcheck.tokens.mint` | ADMIN_READ | Data access |
| `VerifyAppCheckToken` | `firebaseappcheck.appCheckTokens.verify` | ADMIN_WRITE | Admin activity |

## Notes

- Source: https://firebase.google.com/docs/app-check/cloud-audit-logs (retrieved 2026-12-23)
- Data Access audit logs must be [enabled](https://cloud.google.com/logging/docs/audit/configure-data-access).
- The official per-method sections are condensed here into tables (66 methods); each section's filter is `protoPayload.methodName="<full method name>"`.
- The permission type of a method decides the log category: `ADMIN_READ`, `DATA_READ`, and `DATA_WRITE` produce Data Access logs, and `ADMIN_WRITE` produces Admin Activity logs. None of the methods in the tables above is a long-running or streaming operation.

### Methods that don't produce audit logs

The following `TokenExchangeService` methods of both `google.firebase.appcheck.v1` and `google.firebase.appcheck.v1beta` produce no audit logs: `ExchangeAppAttestAssertion`, `ExchangeAppAttestAttestation`, `ExchangeCustomToken`, `ExchangeDebugToken`, `ExchangeDeviceCheckToken`, `ExchangePlayIntegrityToken`, `ExchangeRecaptchaEnterpriseToken`, `ExchangeRecaptchaV3Token`, `GenerateAppAttestChallenge`, `GeneratePlayIntegrityChallenge`, `GetPublicJwkSet`. In `v1beta` only, `ExchangeRecaptchaToken` also produces none.

## Related

- [App Check overview](./overview.md)
- [Web debug provider](./web-debug-provider.md)
