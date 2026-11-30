---
source: https://docs.cloud.google.com/apigee/docs/api-security/security-actions
---

# Security actions

Security actions define how Apigee handles traffic: explicitly allow, deny or flag requests based on conditions, applied before your API proxies process them. This feature is in Preview (Pre-GA Offerings Terms) and is available for Apigee and Apigee hybrid versions 1.11 and later; Apigee Edge is documented separately. You can manage actions in the Apigee UI, with the Security actions API, or with Terraform (`google_apigee_security_action`).

## Signature / Usage

### Enable the add-on first

Snippet taken from https://docs.cloud.google.com/apigee/docs/api-security/enable-security: the page requires the Advanced API Security add-on to be enabled (Subscription customers per organization; Pay-as-you-go customers in eligible environments). The `setAddons` request overwrites the current add-ons configuration, so include every current add-on entry. The `integrationConfig` and `monetizationConfig` entries are the source's example of add-ons that are already enabled; read your current `addonsConfig` with `organizations.get` and send exactly those entries next to `apiSecurityConfig`, because the body fully replaces the add-ons configuration (an entry the organization does not have would be added).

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

### Create or edit an action (UI)

1. Open Apigee > Advanced API security > Security actions in the Google Cloud console and click Create (or edit an action).
2. General settings: name, optional description, environment, optional proxies, expiration.
3. Rule: action type (Allow, Deny with a predefined or custom response code, or Flag with header name/value pairs) and conditions.
4. Click Create.

### Enable, disable, pause, delete

- Disable or enable an action from the three-dot menu or from the action page.
- "Pause Enabled Actions" temporarily inactivates all active actions; "Resume Paused Actions" resumes them (disabled actions stay disabled).
- Delete permanently removes the action from your configuration.

## Options / Props

### Action types

| Action type | Description | Precedence order |
|---|---|---|
| Allow | Allows requests that would otherwise be blocked by a deny action | 1 |
| Deny | Blocks all requests meeting the conditions; you choose the response code | 2 |
| Flag | Lets requests through and adds up to five headers you define so backends can act on them | 3 |

### Statuses

| Status | Effect |
|---|---|
| Enabled | Active and affects requests as long as it is not expired |
| Disabled | Inactive, does not affect requests |
| Paused | Inactive, does not affect requests |

### Condition types

| Condition type | Value |
|---|---|
| Detection rules | A set of detection rules that a request must have triggered |
| IP addresses/CIDR ranges | IPv4 and IPv6 addresses (comma-separated list), IPv4 CIDR ranges |
| API keys | One or more API keys |
| API products | One or more Apigee API products |
| Access tokens | One or more access tokens |
| Developers | One or more developer email addresses |
| Developer apps | One or more developer apps |
| User agents | One or more user agents |
| HTTP methods | For example GET or PUT |
| Region codes | ISO 3166-1 alpha-2 codes |
| Autonomous system numbers (ASN) | For example "23" |

### Limits and latencies

| Item | Value |
|---|---|
| Enabled actions per environment | At most 1,000 (enabled actions that are also expired count toward this limit) |
| Flag headers per action | At most 5 |
| Proxies per proxy-specific action | At most 100 |
| Conditions of type Detection rules or IP addresses/CIDR ranges | At most two conditions with those types; at most one condition for any other type |
| Change takes effect | Up to 10 minutes after create, edit or delete |
| Added response time | Less than 2 percent for enabled actions |
| Apigee hybrid, API keys / API products / access tokens / developers / developer apps / user agents conditions | Version 1.12 and later |
| Apigee hybrid, ASN / CIDR ranges / HTTP methods / region codes conditions | Version 1.13 and later |

## Notes

- Blocked and flagged requests count toward your API call volume.
- Precedence: when a request meets several actions, the lowest precedence order wins (an allow overrides a deny). Security actions always execute before the AccessControl policy; after that neither influences the other.
- Proxy-specific actions are not supported in Apigee hybrid at this time. An action applies to all current and future proxies in the environment when the Proxies field is left empty; "Select all" selects only current proxies.
- The name and environment of an action cannot be changed after creation. Multiple actions with the same name are not supported; if created in rapid succession only the most recent is effective.
- Security actions for environments created before April 2024 are paused by default and might need to be resumed.
- The API keys, API products, access tokens, developers and developer apps conditions also require the VerifyAPIKey policy or the OAuthV2 policy.
- Permissive: an Allow action overrides deny actions (including detection-rule-based denies) for its matching traffic; scope allow conditions narrowly (for example a trusted IP address).
- Try actions in a disposable environment first: a Deny action blocks live traffic, and deleting an action is permanent.
- Action details: the Overview tab shows action type, total environment traffic, total detected event traffic, traffic affected by the action, and graphs (environment traffic trends, top rules, top countries, action details) for 12 hours, 1 day, 1 week or 2 weeks. The Attributes tab groups the data by dimensions. Effects are only visible once the action was applied to some API traffic.
- Distance line: API products, API key verification and OAuth policies are covered elsewhere in `gcp-apigee`; Cloud Armor IP and geo access control is in `gcp-security`.
- Deprecated: the Apigee hybrid supported-platforms page (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-11-30) says "The official EOL dates for Apigee hybrid versions 1.13 and older have been reached." This covers the hybrid versions 1.11, 1.12 and 1.13 named on this page as minimum versions.
- Source: https://docs.cloud.google.com/apigee/docs/api-security/security-actions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-security/enable-security (retrieved 2026-11-30)

## Related

- [abuse-detection.md](./abuse-detection.md)
- [enable-security.md](./enable-security.md)
- [security-scores.md](./security-scores.md)
