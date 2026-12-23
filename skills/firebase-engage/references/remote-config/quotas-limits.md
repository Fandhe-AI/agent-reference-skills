---
source: https://firebase.google.com/docs/remote-config/quotas-limits
---

# Remote Config quotas and limits

Technical limits for templates, parameters, conditions, and real-time connections.

## Signature / Usage

List the stored template versions, up to the 300-version limit. Snippet taken from https://firebase.google.com/docs/remote-config/automate-rc

```bash
firebase remoteconfig:versions:list --limit 0
```

## Options / Props

| Resource | Limit | Details |
| --- | --- | --- |
| Parameters | 3,000 per template type | 3,000 for client and 3,000 for server templates |
| Conditions | 2,000 per project | Shared across all templates |
| Template versions | 300 per template type | Includes deleted versions. Excess versions are purged, and versions older than 90 days are deleted |
| Template version description | 1,024 characters | |
| Experiments and rollouts | 24 combined | Running A/B Testing experiments plus rollouts per project |
| Real-time connections | 20,000,000 per project | Beyond it new connections are rejected and the SDK falls back to periodic fetching; suspended while a new template propagates |

| Element | Limit | Details |
| --- | --- | --- |
| Parameter key | 256 characters | Starts with `_` or a letter A-Z, a-z; can include numbers |
| Total value content | 1,000,000 characters | Sum of all parameter value strings in a project |
| Group name | 256 characters | |
| Custom signals | 100 per app instance | |
| Custom signal key | 250 characters | |
| Custom signal value | 500 characters | 250 when using regular expressions |
| Installation IDs | 50 per condition | |
| User property values | 100 per condition | |
| Condition name | 256 characters | |
| Regular expressions | RE2 syntax | |

## Notes

- The active template is not deleted when it is older than 90 days; the REST definition applies the 90-day rule only to versions that are not being served.
- Official pages disagree on some limits. The parameters page says 3,000 parameters "per project" while this page and the overview say per template type. The programmatic guide still mentions 2,000 parameter keys. The condition reference gives 100 characters for condition names, so keep names within 100 characters to satisfy both.
- Do not use Remote Config for changes that need the user's authorization, for confidential data, or to circumvent platform requirements.
- Source: https://firebase.google.com/docs/remote-config/quotas-limits (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Client parameters and conditions](./parameters-client.md)
- [Condition reference](./condition-reference.md)
- [Pricing](./pricing.md)
