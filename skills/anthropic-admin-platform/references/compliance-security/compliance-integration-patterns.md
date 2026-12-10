<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-integration-patterns / last verified: 2026-12-10 -->

# Design your compliance integration

Choose between window polling and cursor-driven Activity Feed consumption, correlate Compliance API events with your SIEM, and plan content retention. Required scope: `read:compliance_activities`.

## Signature / Usage

```bash
# Window polling
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/activities" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  --header "anthropic-version: 2026-10-21" \
  --data-urlencode "created_at.gte=2026-04-20T07:00:00Z" \
  --data-urlencode "created_at.lt=2026-04-20T08:00:00Z" \
  --data-urlencode "limit=5000"

# Cursor-driven incremental read
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/activities" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  --header "anthropic-version: 2026-10-21" \
  --data-urlencode "limit=5000" \
  --data-urlencode "before_id=$first_id"
```

## Options / Props

| Pattern | Choose when |
| --- | --- |
| Window polling | Fixed schedule, stateless workers, tolerate replaying/overlapping windows |
| Cursor-driven incremental reads | Lowest latency, avoid re-reading pages, durable cursor storage available |

| Compliance API field | SIEM join target |
| --- | --- |
| `actor.user_id` | Stable identity-provider user ID (preferred over email) |
| `actor.email_address` | Directory email fallback |
| `actor.ip_address` | Network/VPN/endpoint logs |
| `created_at` | Time-window correlation |

## Notes

- Max `limit` per page is 5,000; cursors are opaque; requests capped at 600/min per parent organization.
- Window polling: set `created_at.lt` at least 1 minute in the past (the documented indexing lag); tile windows without gaps; deduplicate on activity `id` and widen/reconcile to catch late-indexed activities.
- Cursor-driven: persist `first_id` from the final page (`has_more: false`) and pass as `before_id` next run; persist only after finishing the full loop, not on intermediate pages.
- Treat the feed as at-least-once delivery; deduplicate on `id`. No `total_count` or checksum is returned — log starting cursor, terminal `last_id`, record count, and `request-id` for completeness attestation.
- `compliance_api_accessed` activities record who queried compliance data; ingest them for self-audit.
- Retention horizons: Activity Feed and remote session transcripts 6 years (Anthropic-controlled; remote transcripts unless a user deletes the session sooner); local session transcripts (sessions on users' machines) 6 years by default, or your organization's custom conversation retention period when a finite one is set, and 30 days in organizations with HIPAA readiness enabled; chat/file/project content follows your org's claude.ai retention policy; Compliance API hard-deletes are not retained.

### Additional points (2026-12)

- Source: https://platform.claude.com/docs/en/manage-claude/compliance-integration-patterns (retrieved 2026-12-10)
- A `created_at.lt` bound too close to the present permanently drops late-indexed activities; Security posture activities can take longer than 1 minute to become queryable.
- Most (not all) Compliance API calls emit `compliance_api_accessed`; read `actor.api_key_id` on `api_actor` activities to attribute access to a key. A gap does not prove nobody queried. `actor.ip_address` / `actor.user_agent` are absent on some actor types (`anthropic_actor`, `scim_directory_sync_actor`); check `actor.type` first.
- Retention horizons also include: remote session transcripts other than Claude Tag (no default period; controlled by users, and by the organization's retention policy for sessions started from a chat) and Claude Tag session transcripts (no default period; deleted with their channel or Slack workspace; export them if you must keep them).
- Not covered: prompt text from Console / API-key workloads (except flagged messages via the Safety Cases API), on-device activity never sent to Anthropic, Claude Code via API key or cloud platforms or cloud sessions (returned only for projects in the new projects experience), non-Cowork/Claude Code local sessions under HIPAA readiness and ZDR sessions, thinking blocks and binary content, the original file of text-extracted attachments, local session system prompts, tool definitions / MCP config, and local transcripts when the CMEK key is unusable (503). Store exports with provenance metadata (endpoint, parameters, run timestamp, content hash).

## Related

- [compliance-activity-feed.md](./compliance-activity-feed.md)
- [compliance-content-data.md](./compliance-content-data.md)
- [compliance-faq.md](./compliance-faq.md)
