---
source: https://docs.cloud.google.com/apigee/docs/api-security/abuse-detection
---

# Abuse detection

Abuse detection shows security incidents involving your APIs. A security incident is a group of events with similar patterns that could represent a security threat; machine learning models detect patterns that signal malicious activity (including API scraping and anomalies) and cluster events. This feature is in Preview (Pre-GA Offerings Terms); support is through the Apigee - Google Cloud Community forum. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. Access it in the Apigee UI, the Incidents API or the Security stats API.

## Signature / Usage

### Check whether your platform strips X-Forwarded-For headers

By default Apigee uses the first public IP address in the X-Forwarded-For (XFF) header. For organizations with significant internal traffic, private IPs listed before public IPs (for example behind a public load balancer) are ignored, so the load balancer IP can be attributed an artificially large amount of traffic and flagged as anomalous. Configure client IP address resolution for the environment to mitigate false positives.

Snippet taken from https://docs.cloud.google.com/apigee/docs/api-security/best-practices: a stats call that shows whether XFF headers are stripped (a first response line of `"name": "(not set)",` means they are).

Adapted (not in the official docs): the URL is single-quoted (and the `\(` `\)` escapes dropped) because the unquoted `&` would end the command in a shell and run the rest in the background.

```bash
curl 'https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/stats/x_forwarded_for_ip?select=avg(total_response_time)&timeRange=9/24/2018%2000:00~10/25/2018%2000:00&timeUnit=day' \
 -H "Authorization: Bearer $TOKEN"
```

### Workflow in the Apigee UI

1. Open Apigee > Advanced API Security > Abuse detection in the Google Cloud console and opt in to model training (see Notes).
2. Choose the time period (1 day, 1 week or 2 weeks) and select an affected environment.
3. Review Incidents or Detected traffic; open Incident details (Overview, Attributes, Details, Raw data, Abuse Detail).
4. Click Create Security Action to block or flag related requests, archive reviewed incidents, or exclude known traffic.

## Options / Props

### Risk levels

| Risk level | Meaning |
|---|---|
| Severe | High risk; prioritize investigating |
| Moderate | Some risk, less than severe; prioritize over low |
| Low | Investigate last |

Risk level is based on characteristics such as the number of rules detected, their types and the relative size of the incident compared to legitimate traffic.

### Incident list fields

| Field | Description |
|---|---|
| Incident name | Generated name; "Miscellaneous" for low risk traffic that did not fit well-defined threat patterns |
| Risk level | Focus on High risk first; higher confidence than Low |
| Top detection rules | Top detection rules triggered |
| Incident traffic | Total number of events (API calls tagged by a related detection rule) |
| First / Last event detected, Duration, UUID | Timing and identifier |

### Attributes (dimensions)

| Attribute | View |
|---|---|
| API products | By API product |
| Countries/Regions | By origin of events |
| AppGroup apps, AppGroups | By AppGroup app / AppGroup name (`(not set)` when none) |
| Developers, Developer apps | By developer / application |
| Proxies, Response codes, Rules, User agents | By proxy, response code, detection rule, user agent |

### Exclusion list fields

| Field | Description |
|---|---|
| Display name | Name shown in the Exclusions tab |
| IP addresses and CIDR ranges | At least one; at most 30 total per list; prefer CIDR ranges |
| Reason | Select from the reasons provided |
| Details (optional) | Comment on why the traffic is excluded |

### Limits

| Item | Value |
|---|---|
| Incident data shown in the UI | Only incidents with Last event detected within 14 days; use the Incidents API or Security reports API for older data |
| Exclusion lists per environment | 15 |
| CIDR ranges and IP addresses per exclusion list | 30 |
| Time for excluded traffic to drop out of new incidents | Up to three days |
| Raw data tab | Limited to 1,000 rows, a sample (not necessarily the most recent) |

## Notes

- Opt in: you must explicitly opt in so the machine learning models can train on your API traffic data; without it you see no detections from the Advanced Anomaly Detection rule. The data is used only for your organization and not shared with other Google Cloud customers. Change the setting at any time through Settings on the Abuse detection page (needs `apigee.securitySettings.update`, `roles/apigee.securityAdmin` or `roles/apigee.admin`).
- Privacy: IP addresses are not displayed by default; select Display all IP addresses to see them.
- Archiving hides an incident from the Incidents list unless Include archived incidents is selected; it does not delete it and can be undone with Unarchive.
- Excluded traffic no longer appears in new detections or incidents but remains in earlier reports, marked in the Exclusions column. Only CIDR ranges and IP addresses are supported for exclusion at this time.
- Excluding traffic suppresses detection for those sources; keep exclusion lists limited to known automated test or probe sources.
- Ingress access logs: if Cloud Logging for Apigee ingress access logs is enabled, IP and API key detail pages link to Cloud Logging; this is not available with Apigee hybrid at this time. AppGroups are not supported in Apigee hybrid at this time. Cloud Logging for ingress logs has pricing implications; see Logging Apigee access logs.
- When first enabling or re-enabling Advanced API Security there is a delay while events are clustered into incidents, then periodic delays. The Incident details attribute page can load slowly for high-traffic organizations.
- Distance line: client IP resolution and Cloud Logging are Apigee administration and `gcp-observability` topics; the `(not set)` attribute value is explained in the Apigee analytics docs.
- The source also shows Console steps for each view (Environment details, Incident details Overview, Detected traffic, Details view, Abuse Detail tab).
- Corrected from the official docs: the original command was `curl https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/stats/x_forwarded_for_ip?select=avg\(total_response_time\)&timeRange=9/24/2018%2000:00~10/25/2018%2000:00&timeUnit=day \`; the URL is now quoted so `&` is not interpreted by the shell. The source's `timeRange` values are old example dates; adjust them to a recent range.
- Source: https://docs.cloud.google.com/apigee/docs/api-security/abuse-detection (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-security/best-practices (retrieved 2026-11-30)

## Related

- [best-practices.md](./best-practices.md)
- [security-actions.md](./security-actions.md)
- [enable-security.md](./enable-security.md)
