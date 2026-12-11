<!-- source: https://platform.claude.com/docs/en/manage-claude/access-transparency, https://platform.claude.com/docs/en/manage-claude/access-transparency-log / last verified: 2026-12-10 -->

# Access Transparency

Receive an audit record of human access to your organization's data by Anthropic personnel, delivered through the Compliance API Activity Feed. Available to eligible customers on request (not self-serve); covers prompt/response content sent through the Claude Messages API or Claude Code sessions.

## Signature / Usage

```bash
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/activities" \
  --data-urlencode "activity_types[]=anthropic_access" \
  --data-urlencode "limit=50" \
  -H "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  -H "anthropic-version: 2026-10-21"
```

## Options / Props

| Field | Type | Description |
| --- | --- | --- |
| `accessed_at` | RFC 3339 string | When the access occurred (may be earlier than feed visibility) |
| `created_at` | RFC 3339 string | When the activity became visible in the feed |
| `actor` | object | Always `{type: "anthropic_actor", email_address: null}` — individual identity not disclosed |
| `accessor_department` | string | Anthropic team that performed the access, e.g. `Safeguards` |
| `reason_code` | enum | `safety_review`, `incident_response`, `policy_violation_investigation`, `csae_report` |
| `resource_details.type` / `.id` / `.parent` | — | Currently only `message`; `.id` matches the Messages API response `id` |
| `organization_id` / `organization_uuid` | string | Organization the content belongs to (`org_...` tagged ID / UUID) |
| `workspace_id` / `workspace_uuid` | string or null / string | Workspace the content belongs to; `workspace_uuid` is present only when the access was scoped to a workspace |
| `user_profile_id` | string | `uprof_...`; present only when the content was created under a user profile |
| `transparency_log_leaf_index` | integer | Zero-based position of the event in your organization's transparency log (beta). Present whenever the event has a leaf, absent otherwise |

## Notes

- Two event types on the same feed: `anthropic_access` (human view) and `cmek_preserve` (content preserved outside a CMEK key, whether human- or automation-initiated; same field shape).
- Covers: Claude API, Claude Code (via API key), Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed; read with Google Cloud credentials). Does not cover: Batch/Files APIs and anything ZDR does not cover, Claude for Enterprise/Work seats, Cowork, Claude in Chrome, consumer plans, Playground (Workbench), Microsoft Foundry, Amazon Bedrock and Claude Models on Google Cloud (Google managed). On Claude Platform there is no record for data in customer-owned storage (Enterprise Frontier Safeguards), and a workspace without Access Transparency gets no records.
- Tamper-evident: each event recorded after your organization's transparency log (beta) is created is also committed to that append-only, signed log, which you can verify independently of Anthropic's serving systems (inclusion and consistency proofs). See `access-transparency-log.md`. `workspace_uuid` is not one of the log's leaf fields, so an inclusion proof does not cover it.
- Automated processing (model serving, safety classifiers) never generates `anthropic_access` events; an empty feed does not mean no automated processing occurred.
- Delivery is not real-time: events arrive within two business days of the access/preservation.
- Enabled at the organization level (covers all workspaces). With Enterprise Frontier Safeguards (EFS, beta) or Enterprise Data Controls it turns on automatically on Claude Platform / Claude Models on Google Cloud (Anthropic managed) the first time you start connecting customer-owned storage, attach a customer-managed key, or turn off Anthropic Human Review; on Claude Platform on AWS it turns on one workspace at a time (when you turn on EFS or attach a key) and cannot be turned off. Organizations with Access Transparency cannot call the Claude API directly from a browser.
- Events are recorded even while the Compliance API is off but can be read only while it is on (create the Admin API key after turning the Compliance API on). Not every CMEK organization has it (workspace-only CMEK approval, or approval before 2026-11-02).
- Not guaranteed retroactive to content written before enablement (up to a 2-hour gap after enabling).
- Does not change what Anthropic can access — governed independently by your agreement and Usage Policies.
- Source: https://platform.claude.com/docs/en/manage-claude/access-transparency (retrieved 2026-12-10)

## Related

- [compliance-api.md](./compliance-api.md)
- [compliance-activity-feed.md](./compliance-activity-feed.md)
- [access-transparency-log.md](./access-transparency-log.md)
- [cmek.md](./cmek.md)
- [api-and-data-retention.md](./api-and-data-retention.md)
- [efs-human-review-access-transparency.md](./efs-human-review-access-transparency.md)
