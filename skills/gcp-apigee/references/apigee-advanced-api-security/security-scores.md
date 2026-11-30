---
source: https://docs.cloud.google.com/apigee/docs/api-security/security-scores
---

# Risk assessment and security scores

Risk assessment continuously evaluates API proxy configurations and calculates security scores to identify vulnerabilities, enforce consistent security standards, detect misconfigurations and recommend fixes. It can also monitor the security posture of APIs over time: a fluctuating score can indicate frequently changing API behavior, such as proxies deployed without necessary security policies, shared flow modifications via flow hook deployments and FlowCallout policy additions, and target server changes. Use Risk Assessment v2 where possible. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Enable the add-on (needed for scores)

Snippet taken from https://docs.cloud.google.com/apigee/docs/api-security/enable-security: the add-on is enabled with `setAddons`. If you add an environment after enabling Advanced API Security, you must run the enable command again before you can view scores for the new environment. The `integrationConfig` and `monetizationConfig` entries are the source's example of add-ons that are already enabled; read your current `addonsConfig` with `organizations.get` and send exactly those entries next to `apiSecurityConfig`, because the body fully replaces the add-ons configuration (an entry the organization does not have would be added).

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG:setAddons" \
  -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-type: application/json" \
  -d '{
    "addonsConfig": {
      "apiSecurityConfig": {
          "enabled": true
      },
      "integrationConfig": {
          "enabled": true
      },
      "monetizationConfig": {
          "enabled": true
      }
    }
  }'
```

### Risk Assessment v2 scoring

- Score: total points awarded for passed assessment checks divided by total potential points in the profile (0% to 100%). It is a weighted average; the more checks a profile has, the less impact each has. If all weights are equal, the score is a regular average.
- Policies count only when attached to a flow (preflow, conditional flow, post flow in proxies, or shared flow). Shared flows called via flow hooks and via FlowCallout policies (attached to a flow) are included, chained up to five levels deep. For policies in conditional flows only presence counts, not runtime enforcement.
- Checks within a category are assessed individually: with three authentication checks in a profile and one policy present, the proxy gets full points for that one and zero for the other two.
- "OR" example: a custom profile with `OAuthV2 policy check` at Major and `VerifyAPIKey policy check` at Minor gives 100% if both are present, 94% if only OAuthV2, 6% if only VerifyAPIKey, 0% if neither. A monitoring condition plus Cloud Monitoring alert can trigger when the score goes below 6%.

## Options / Props

### Check weights and severity

| Weight | Points |
|---|---|
| Minor | 1 |
| Moderate | 5 |
| Major | 15 |

| Severity | Score range |
|---|---|
| High | 0-50% |
| Medium | 51-90% |
| Low | 91-99% |
| Minimal | 100% (no risk found for the assigned profile) |

### v1 versus v2

| Aspect | v1 | v2 |
|---|---|---|
| Profile required before scoring | Attach a security profile to an environment first | Not needed |
| Score scale | 200-1200 per assessment type (overall = average of the three types) | 0%-100% |
| Check weights | Not supported | Minor / Moderate / Major |
| Authorization/authentication policies checked | Five | Eight, plus a Traffic Management category and `continueOnError` checks |
| Shared flow chaining | Not evaluated | Up to five levels |
| Target scores | Target server scores (200 / 900 / 1200 for no TLS / one-way TLS / mTLS) | Replaced by proxy-based assessments that include the Target Server |
| Source assessment of abusive traffic | Supported | Not supported |
| Custom profiles | Preview (Pre-GA), by security category | Custom profiles with v2 checks plus `google-default` |
| Monitoring in Cloud Monitoring, API hub integration | No | Yes |
| Data delays | Up to 6 hours | 30 to 90 minutes (Subscription) after first enablement; 60 seconds to 5 minutes for new events |

### v2 assessment categories and checks (check names)

| Category | Checks |
|---|---|
| AI | `sanitize-user-prompt-policy-check`, `sanitize-model-response-policy-check`, `semantic-cache-lookup-policy-check` |
| Auth | `auth-policies-check`, `continue-on-error-auth-policies-check`, `access-control-policy-check`, `basic-auth-policy-check`, `hmac-policy-check`, `oauthv2-policy-check`, `validate-saml-assertion-policy-check`, `verify-api-key-policy-check`, `verify-iam-policy-check`, `verify-jws-policy-check`, `verify-jwt-policy-check` |
| CORS | `cors-policies-check`, `cors-policy-check`, `cors-assignmessage-policy-check` |
| Mediation | `mediation-policies-check`, `soap-validation-policy-check`, `oas-validation-policy-check` |
| Target | `tls-target-server-check`, `mtls-target-server-check`, `target-enforce-field-check` |
| Threat | `threat-policies-check`, `continue-on-error-threat-policies`, `json-threat-protection-policy-check`, `regex-protection-policy-check`, `xml-threat-protection-policy-check` |
| Traffic | `traffic-management-policies-check`, `lookup-cache-policy-check`, `quota-policy-check`, `response-cache-policy-check`, `spike-arrest-policy-check` |

### Limits and delays (v2)

| Item | Value |
|---|---|
| Custom profiles per organization | 100 (also 100 in v1) |
| Security monitoring conditions per organization | 1,000 |
| Monitoring conditions per scope and security profile combination | One |
| Change to a monitoring condition reflected in Cloud Monitoring | Up to 5 minutes |
| Scores available in Cloud Monitoring | Up to 6 weeks |
| Custom profile name | 1 to 63 characters: lower case letters, digits, hyphens; first a lower case letter, last a lower case letter or digit; unique |
| Custom profile description | Optional, up to 1,000 characters |

## Notes

- Applicability: Apigee and Apigee hybrid. The add-on is required for either version; Subscription customers enable it for the organization, Pay-as-you-go customers in eligible environments.
- Scores are only generated if an environment has deployed proxies (v1: proxies, target servers and traffic). Only deployed proxies are monitored; an undeployed proxy is monitored again on redeploy. Notification of new assessment calculations is not supported.
- The default profile `google-default` contains all assessments and cannot be edited or deleted. Deleting a custom profile takes effect immediately and removes the ability to assess against it or see previous assessments; in v1 deleting also detaches it from all environments.
- Deleting a monitoring condition in Apigee does not delete the metric tracking in Cloud Monitoring.
- Custom Security Profiles in v1 are Preview and covered by the Pre-GA Offerings Terms; support is through the Apigee - Google Cloud Community forum.
- Source assessment scores (v1) use a time window from 0:00 UTC of the current day to now; Analytics data delay is about 15 to 20 minutes on average.
- v1 shared flow chaining is not supported: policies included via chaining are not assessed.
- v1 profile revision ID increases by 1 when categories change, not when only the description changes.
- The source also shows the full v2 check descriptions and recommendations (for example, add the policy to the proxy; set `continueOnError` to `false` for auth and threat policies), the v1 category recommendations, and Console steps for viewing scores, profiles and monitoring conditions. These are omitted; the page also links to the Security scores and profiles API.
- Distance line: the policies assessed here are documented in `gcp-apigee` policy references; Cloud Monitoring alerting itself is in `gcp-observability`; API hub multi-gateway assessment is in `gcp-api-management`.
- Source inconsistency: the source gives two delays for scores of existing proxies and targets after enablement, "expect 30 to 90 minutes for Subscription organizations and less time for Pay-as-you-go organizations" and "it can take up to 6 hours for the scores for existing proxies and targets to be reflected in an environment"; the enable page (https://docs.cloud.google.com/apigee/docs/api-security/enable-security, retrieved 2026-11-30) says "it can take up to a day". See [enable-security.md](./enable-security.md).
- Source: https://docs.cloud.google.com/apigee/docs/api-security/security-scores (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-security/enable-security (retrieved 2026-11-30)

## Related

- [enable-security.md](./enable-security.md)
- [abuse-detection.md](./abuse-detection.md)
- [security-actions.md](./security-actions.md)
