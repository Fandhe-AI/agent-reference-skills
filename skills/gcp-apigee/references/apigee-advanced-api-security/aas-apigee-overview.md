---
source: https://docs.cloud.google.com/apigee/docs/api-security/aas-apigee-overview
---

# Advanced API Security overview

Advanced API Security monitors and manages the security posture of your APIs. It analyzes API traffic to detect suspicious requests (blocking or flagging them if you decide to), and evaluates API configurations against security standards with recommendations. Its functionality differs depending on where the add-on is enabled: from your Apigee or Apigee hybrid instance (full feature suite, described here) or from API hub (multi-gateway risk assessment). Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Check whether the add-on is enabled

Snippet taken from the enablement page of this category: the organization profile returns the add-ons configuration, which shows whether `apiSecurityConfig` is enabled.

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG" \
  -X GET \
  -H "Content-type: application/json" \
  -H "Authorization: Bearer $TOKEN"
```

### How Advanced API Security protects your APIs

1. Advanced API Security collects data for recent traffic passing through your APIs.
2. It analyzes the data to detect unusual traffic patterns that indicate a threat to your APIs.
3. It presents the results in these pages of the Apigee UI: Abuse detection, Security reports, Risk assessment.
4. After reviewing, you can block or flag requests from specific IP addresses using security actions, and create security alerts.

## Options / Props

### Where to enable the add-on

| Goal | Enable the add-on from | Documentation |
|---|---|---|
| Full suite on Apigee or Apigee hybrid instances (assessment, monitoring, actions) | Your Apigee project / instance | This page |
| Multi-gateway risk assessment across Apigee, Apigee hybrid and Apigee Edge | Your API hub | https://docs.cloud.google.com/apigee/docs/apihub/advanced-api-security-multi-gateway |

### Organization types

| Organization type | Availability |
|---|---|
| Apigee Subscription and Pay-as-you-go organizations | Paid add-on |
| Apigee hybrid organizations | Paid add-on |
| Apigee organizations with data residency enabled | Paid add-on (see the Data residency and Apigee hybrid section of the DRZ concepts page for DRZ-enabled hybrid organizations) |
| Trial organizations | Can be tried for free; contact Apigee Sales |

### Features

| Feature | Description |
|---|---|
| Abuse detection | Shows security incidents (groups of related detected security events). Uses detection rules based on Google's machine-learning algorithms to identify patterns that are signs of malicious activity, including API scraping and anomalies. |
| Security reports | In-depth analysis of threats, for example the number of malicious requests by dimensions such as country of origin. View in the Apigee UI or via the API. |
| Risk assessment | Regularly evaluates API configurations and calculates scores; low scores come with recommendations. |
| Security actions | Define how Apigee handles detected traffic, for example deny requests from an IP address identified as a source of abuse. |
| Security alerts | Notifications about events such as changes to security scores or security incidents. |

## Notes

- Use of Advanced API Security does not affect your runtime traffic or negatively impact the runtime performance of your APIs.
- To use Advanced API Security you must first provision Apigee, then set up and enable Advanced API Security.
- Advanced API Security does not support APIs running under Apigee Adapter for Envoy.
- This product includes GeoLite Data created by MaxMind, available from https://www.maxmind.com.
- Data obfuscation: Advanced API Security works with data obfuscated to a hashed value. Checks in Abuse detection and Security actions are applied before the obfuscation, so abuse from an obfuscated IP address can still be detected. Obfuscated values (such as client IP address) are shown only as hashed values in the UIs and APIs; because obfuscation uses a one-way hash, a hashed value cannot be converted back and does not work in a Security action configuration.
- Multi-gateway choice: if you want the risk assessment that you can apply to multiple Apigee gateways, including Apigee Edge, enable the add-on from your API hub instance; otherwise use the full suite by enabling it from your Apigee instance.
- Distance line: API hub itself is covered by `gcp-api-management`; Apigee organization provisioning is in `gcp-apigee-ops`.
- The source page also shows an architecture diagram.
- Source: https://docs.cloud.google.com/apigee/docs/api-security/aas-apigee-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-security (retrieved 2026-11-30; merged into this page; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-security/enable-security (retrieved 2026-11-30)

## Related

- [enable-security.md](./enable-security.md)
- [security-scores.md](./security-scores.md)
- [abuse-detection.md](./abuse-detection.md)
- [security-actions.md](./security-actions.md)
- [best-practices.md](./best-practices.md)
