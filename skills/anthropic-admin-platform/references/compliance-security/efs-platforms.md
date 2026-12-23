<!-- source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms / last verified: 2026-12-23 -->

# Offer EFS to your customers (beta)

Give eligible customers of your product Enterprise Frontier Safeguards: their safety data goes to a bucket you or they hold, and the bucket holder reviews Safety Cases. Beta; needs Anthropic's approval.

## Signature / Usage

Read a customer's EFS status (`programs.efs`) from their user profile. Snippet taken from https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms-onboard:

```bash
curl "https://api.anthropic.com/v1/user_profiles/$PROFILE_ID" \
  -H "Authorization: Bearer $(ant auth print-credentials --access-token)" \
  -H "anthropic-version: 2026-10-21"
```

## Options / Props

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

## Notes

- Continue after approval only once `storage` and `human_review_exemption` are `active` (customers who apply to Anthropic: `storage`, `cmek`, and `human_review_exemption`). Never send protected health information to a workspace with EFS on.
- If your team does not respond to a customer's Safety Cases, Anthropic may suspend the customer's access or yours. Send your own use through your internal organization without a user profile ID.
- Customers who are not eligible go through a separate workspace with EFS off. If your customers serve Claude to their own customers, those cannot get EFS through you.
- Organizations with both a BAA and Legacy ZDR should use EFS in a new organization.
- Setup on Amazon Bedrock and Claude Models on Google Cloud (Google managed) follows separate steps.
- Not collected here: the other `platforms-*` pages (workspace rules, bucket setup, offboarding, troubleshooting).
- Source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms-onboard, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms-status-fields-and-events (retrieved 2026-12-23)

## Related

- [efs-overview.md](./efs-overview.md)
- [efs-safety-cases-api.md](./efs-safety-cases-api.md)
