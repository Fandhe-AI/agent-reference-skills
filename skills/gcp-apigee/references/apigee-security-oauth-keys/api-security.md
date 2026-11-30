---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/api-security
---

# API security overview

This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). API security involves controlling access to your APIs, guarding against malicious message content, accessing and masking sensitive encrypted data at runtime, protecting your backend services against direct access, and other important safeguards. The page is an index of the security topics in the Apigee documentation.

## Signature / Usage

The simplest app-based control is a VerifyAPIKey policy that reads the API key from the request.

```xml
<VerifyAPIKey name="APIKeyValidation">
  <APIKey ref="request.queryparam.apikey"/>
</VerifyAPIKey>
```

## Options / Props

| Topic | Description | Official page |
|---|---|---|
| OAuth home | Links to introductory topics, examples, and how-to topics. | https://docs.cloud.google.com/apigee/docs/api-platform/security/oauth/oauth-home |
| Using SAML policies | Overview of Apigee's support for SAML, with a pointer to the policy you need. | https://docs.cloud.google.com/apigee/docs/api-platform/security/saml |
| Data-masking and hiding | Mask sensitive data such as credit card numbers or health information. | https://docs.cloud.google.com/apigee/docs/api-platform/security/data-masking |
| Last-mile security | Protect yourself against threats to your backend resources. | https://docs.cloud.google.com/apigee/docs/api-platform/security/last-mile-security |
| API keys | Introduction to API keys, the simplest form of app-based security. | https://docs.cloud.google.com/apigee/docs/api-platform/security/api-keys |
| Content-based security | Apigee policies that protect your APIs against content-carried threats. | https://docs.cloud.google.com/apigee/docs/api-platform/security/content-based-security |
| Key Value Maps and property sets | Store data that should not be hard-coded in proxy logic, such as credentials, private keys, or tokens. | https://docs.cloud.google.com/apigee/docs/api-platform/cache/key-value-maps and https://docs.cloud.google.com/apigee/docs/api-platform/cache/property-sets |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/api-security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/security/setting-api-key-validation (the source overview page has no code).
- Distance line: Cloud Armor, IAP, Secret Manager and VPC Service Controls are covered by `gcp-security`; this skill covers security inside Apigee proxies.

## Related

- [api-keys.md](./api-keys.md)
- [oauth-introduction.md](./oauth-introduction.md)
