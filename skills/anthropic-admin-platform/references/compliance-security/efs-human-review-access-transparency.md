<!-- source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/human-review-and-access-transparency / last verified: 2026-12-23 -->

# Anthropic Human Review and Access Transparency (EFS)

Who can access your data under Enterprise Frontier Safeguards (EFS) and Enterprise Data Controls, how to turn off Anthropic Human Review, and how to read Access Transparency events. Beta.

## Signature / Usage

Read Access Transparency events on Claude Platform (Compliance Access Key or Admin API key that can read the Activity Feed). Snippet taken from https://platform.claude.com/docs/en/manage-claude/access-transparency (the EFS page itself gives no curl example):

```bash
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/activities" \
  --data-urlencode "activity_types[]=anthropic_access" \
  --data-urlencode "limit=50" \
  -H "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  -H "anthropic-version: 2026-10-21"
```

## Options / Props

| Who | When | Record you get |
| --- | --- | --- |
| Automated safety monitoring | Every workspace with Anthropic-managed storage or EFS; not Legacy ZDR workspaces; fully automated, no person sees content | No `anthropic_access` event |
| A small, specialized team of approved Anthropic reviewers | Only while Anthropic Human Review is on | An `anthropic_access` event per view (where Access Transparency covers it) |

On Claude Platform on AWS the Activity Feed is read with AWS-signed requests: host `aws-external-anthropic.{region}.api.aws`, path `/v1/compliance/activities`, header `anthropic-version: 2023-06-01`, optional filter `activity_types%5B%5D=anthropic_access` (keep the brackets encoded); IAM action `aws-external-anthropic:ListComplianceActivities` (and `UpdateComplianceSettings` on `Resource: "*"` for the Compliance API toggle; `AnthropicFullAccess` includes it).

## Notes

- Anthropic Human Review is on by default for new workspaces on Anthropic-managed storage. EFS workspaces always have it off, and the customer's own team reviews Safety Cases. On Claude Models on Google Cloud (Anthropic managed) and Claude Platform on AWS, EFS is the only way to turn it off.
- Turning it off: Data retention page as an Organization Admin; a change can take up to 2 hours. Anthropic's Claude Managed Agents service then doesn't run sessions or dreams (existing sessions stop accepting new messages) and the Batch API refuses new batches in that workspace. A workspace policy on the Data retention page enforces the setting across new workspaces.
- Access Transparency turns on automatically: on Claude Platform and Claude Models on Google Cloud (Anthropic managed), one workspace at a time when you turn on EFS, attach a customer-managed key, or turn off Human Review for that workspace; on Claude Platform on AWS also one workspace at a time (turning on EFS or attaching a key). It starts recording within 2 hours; events arrive within 2 business days. If you offer EFS to your customers, different rules apply in the organization that carries their traffic.
- The Compliance API must be on to read events; while it is off Anthropic keeps recording and you can read them after turning it on.
- On Claude Platform, an empty result says nothing about data in customer-owned storage: there is no Access Transparency record for it (see AWS CloudTrail for the bucket instead).
- Source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/human-review-and-access-transparency (retrieved 2026-12-23)
- Enterprise Data Controls is in beta on Claude Platform.

## Related

- [access-transparency.md](./access-transparency.md)
- [access-transparency-log.md](./access-transparency-log.md)
- [efs-overview.md](./efs-overview.md)
- [efs-customer-owned-storage.md](./efs-customer-owned-storage.md)
