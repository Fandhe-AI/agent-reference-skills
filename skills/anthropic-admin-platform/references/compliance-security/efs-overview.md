<!-- source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/overview, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/faq, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms / last verified: 2026-12-23 -->

# Enterprise Frontier Safeguards (EFS)

Zero data retention (ZDR) for eligible organizations that use Claude's most capable models (Covered Models such as Claude Fable 5.1). Anthropic doesn't retain prompts and responses; Sealed Safety Data is written to a bucket you own, and your own team, not Anthropic reviewers, reviews Safety Cases. Beta; available under your agreement with Anthropic, and settings can change during the beta.

## Signature / Usage

Get access (Claude Platform):

```text
1. Programs page in the Claude Console (platform.claude.com/settings/programs) shows "Enterprise Frontier Safeguards"?
   No -> contact your Anthropic account team, or submit https://claude.com/form/enterprise-frontier-safeguards
2. After Anthropic confirms eligibility, an Organization Admin accepts the terms on the Programs page.
3. Set up EFS with the guide for your platform (Console, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed)).
   On Amazon Bedrock, access is through AWS.
```

## Options / Props

| | Enterprise Frontier Safeguards | Anthropic-managed storage (default) | Legacy ZDR |
| --- | --- | --- | --- |
| Models | Claude's most capable models | Claude's most capable models | Limited model and capability access |
| Checked by | Automated safety monitoring run by Anthropic | Automated safety monitoring run by Anthropic | No automated safety monitoring |
| Sealed Safety Data stored in | Your bucket in your cloud account | Anthropic-managed storage | Not retained |
| Who reviews Safety Cases | Your team (Anthropic Human Review always off) | A small, specialized team at Anthropic while Anthropic Human Review is on (default); Enterprise Data Controls can turn it off | No Safety Cases are produced (no automated safety monitoring); see Notes |
| Encrypted using | Your key (recommended) or Anthropic-managed key | Anthropic-managed key or your key | n/a |

| Term | Meaning |
| --- | --- |
| Sealed Safety Data | Prompts, responses, and model reasoning, encrypted in Anthropic's format; your team can't read it, even in your own bucket |
| Transcript | A readable copy of a prompt and response, for your team |
| Safety Case / Safety Notice | A flagged-case record from automated safety monitoring / a message from Anthropic about one or more cases; neither contains prompts or responses |
| Enterprise Data Controls | On Claude Platform, accepted together with the EFS terms: lets a workspace on Anthropic-managed storage use a customer-managed key or turn off Anthropic Human Review (either turns on Access Transparency for that workspace) |

### Offer EFS to your customers (beta)

Give eligible customers of your product Enterprise Frontier Safeguards: their safety data goes to a bucket you or they hold, and the bucket holder reviews Safety Cases. Beta; needs Anthropic's approval.

| Item | Value |
|------|-------|
| Approval | Ask your account team or Anthropic sales; a company not yet approved to use EFS itself applies first |
| Who holds key and bucket | Recommended: you. A customer can hold their own, then must be eligible |
| Promptable offering with your bucket | Each customer must be eligible |
| Non-promptable offering with your bucket (Claude Platform) | No eligibility check; one user profile for the whole application |
| Workspace | EFS applies to every request in a workspace with it on; send each customer's user profile ID in `anthropic-user-profile-id` |
| `programs.efs.status` | `pending`, `active`, `rejected` (listing profiles returns `programs.efs` as `null`) |
| `features` | `data_retention_exemption`, `cmek`, `storage`, `human_review_exemption`, each `active` or `inactive` |
| Status change event | `user_profile.program_status_updated` (no status inside; re-read the profile, and also check on a schedule) |

Read a customer's EFS status (`programs.efs`) from their user profile. Snippet taken from https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms-onboard:

```bash
curl "https://api.anthropic.com/v1/user_profiles/$PROFILE_ID" \
  -H "Authorization: Bearer $(ant auth print-credentials --access-token)" \
  -H "anthropic-version: 2026-10-21"
```

## Notes

- Source inconsistency: the overview page's comparison cards list "Enterprise Data Controls" for the Anthropic-managed card and "A small, specialized team at Anthropic or your team" for the Legacy ZDR card under "Who reviews Safety Cases". The Human Review and Access Transparency page (https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/human-review-and-access-transparency, retrieved 2026-12-10) states that Anthropic Human Review is on by default on Anthropic-managed storage and that Legacy ZDR workspaces are not covered by automated safety monitoring; the table above follows that page (see efs-human-review-access-transparency.md).
- EFS applies to a whole workspace on Claude Platform: every request to every model in that workspace, including models that don't require retention. Use separate workspaces for other traffic (the API key or workspace ID decides). Access to EFS does not turn it on for any workspace.
- Covers Messages API requests in an EFS workspace regardless of model. Does not cover data stored by features for their own use (code execution containers, Files API uploads, Batch API results, Claude Managed Agents sessions). The Batch API refuses new batches, and Anthropic's Claude Managed Agents service doesn't run sessions or dreams, in a workspace with Anthropic Human Review off.
- EFS applies from the time the setup takes effect; earlier data stays where it was written. A new workspace starts using customer-owned storage usually within 10 minutes (then wait 10 more after the first object), Access Transparency starts recording within 2 hours, a Human Review change applies within 2 hours, and a customer-managed key can take up to a day on a workspace already serving traffic.
- Not a HIPAA-eligible service and not covered by your BAA; do not send PHI to an EFS workspace. If your company has a BAA with Anthropic, EFS is currently not available.
- No charge from Anthropic and no change to model behavior, pricing, or rate limits; your cloud provider bills for storage, reads, writes, key operations, and egress. Anthropic does not train on enterprise data without explicit permission.
- Bucket provider by platform: Claude Platform uses Amazon S3 or Google Cloud Storage; Claude Platform on AWS uses Amazon S3; Claude Models on Google Cloud (Anthropic managed) uses Google Cloud Storage.
- A request from a workspace on Legacy ZDR to a model that requires 30-day retention returns a 400 error unless Anthropic authorized your organization; send it from an EFS or Anthropic-managed workspace.
- Distinct from Legacy ZDR and HIPAA readiness described in api-and-data-retention.md.
- Source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/overview and https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/faq (retrieved 2026-12-23)
- Not collected here (see the official pages): setup guides (`https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/setup-console`, `setup-claude-platform-on-aws`, `setup-claude-models-on-google-cloud-anthropic-managed`, `setup-amazon-bedrock`, `setup-google-cloud-agent-platform`), `https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/external-storage`, `https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/external-storage-manage`, `https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/flagged-cases`, `https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-case-files`.

### Notes: offering EFS to your customers

- Continue after approval only once `storage` and `human_review_exemption` are `active` (customers who apply to Anthropic: `storage`, `cmek`, and `human_review_exemption`). Never send protected health information to a workspace with EFS on.
- If your team does not respond to a customer's Safety Cases, Anthropic may suspend the customer's access or yours. Send your own use through your internal organization without a user profile ID.
- Customers who are not eligible go through a separate workspace with EFS off. If your customers serve Claude to their own customers, those cannot get EFS through you.
- Organizations with both a BAA and Legacy ZDR should use EFS in a new organization.
- Setup on Amazon Bedrock and Claude Models on Google Cloud (Google managed) follows separate steps.
- Not collected here: the other `platforms-*` pages (workspace rules, bucket setup, offboarding, troubleshooting).
- Source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms-onboard, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms-status-fields-and-events (retrieved 2026-12-23)

## Related

- [efs-customer-owned-storage.md](./efs-customer-owned-storage.md)
- [efs-customer-managed-keys.md](./efs-customer-managed-keys.md)
- [efs-safety-cases-api.md](./efs-safety-cases-api.md)
- [efs-human-review-access-transparency.md](./efs-human-review-access-transparency.md)
- [api-and-data-retention.md](./api-and-data-retention.md)
- <https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/setup-console>
- <https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/flagged-cases>
