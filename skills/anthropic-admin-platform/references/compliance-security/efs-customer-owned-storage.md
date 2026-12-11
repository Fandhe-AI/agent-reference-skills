<!-- source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/customer-owned-storage / last verified: 2026-12-10 -->

# Customer-owned storage (EFS)

A bucket in your own cloud account that receives a workspace's Sealed Safety Data (required for EFS) and, optionally on Claude Platform, Transcripts and Safety Cases. Beta. You create the bucket, an encryption key, and roles (Amazon S3) or custom roles and grants to Anthropic's accounts (Google Cloud Storage); the setup itself is in the official external-storage guide.

## Signature / Usage

Where each data category goes (a workspace on the EFS card has two storage settings):

```text
Sealed Safety Data storage          required; your own storage only
Safety Case and Transcript storage  optional on Claude Platform, required on Claude Models on Google Cloud (Anthropic managed);
                                    Transcripts and Safety Cases always go to the same bucket
```

## Options / Props

| Data category | Who can read it | If Anthropic can't write to your bucket |
| --- | --- | --- |
| Sealed Safety Data (prompts, responses, model reasoning in Anthropic's format) | Your team can't read it; used by automated safety monitoring | Amazon S3: requests keep working during a grace period of up to 24 hours, then fail; see the manage guide |
| Transcripts (readable prompts and responses; may include requests that never lead to a Safety Case, so plan who can read the bucket) | Your team | On Claude Platform / Claude Platform on AWS a failure of this storage alone doesn't block requests; you receive no Transcripts or Safety Cases meanwhile |
| Safety Correspondence (Safety Cases, Safety Notices, your Safety Case Responses; never prompts or responses) | Your team and Anthropic (Amazon S3: Anthropic reads Safety Cases and responses through the review role but can't read Transcripts or change responses) | Same as Transcripts |

## Notes

- Sealed Safety Data stays in your bucket up to 28 days after the request (retention period). On Google Cloud Storage your bucket's lifecycle rules delete each object at 28 days and remove it permanently at least a day later; on Amazon S3 (Claude Platform) Anthropic deletes an object once everything in it is past retention (old versions and some objects stay longer).
- Without a bucket under Safety Case and Transcript storage on Claude Platform, your team gets Safety Cases only if the organization has access to the Safety Cases API (efs-safety-cases-api.md).
- Anthropic's systems write Sealed Safety Data to your bucket and read it back to run automated safety monitoring; for Amazon S3 these calls appear in your AWS CloudTrail. Anthropic does not charge for storage; your cloud provider bills storage, reads, writes, key operations, and transfer.
- A workspace that uses both a bucket and a customer-managed key has two separate keys (the bucket's key and the customer-managed key); see efs-customer-managed-keys.md.
- On Claude Platform on AWS, with EFS Anthropic deletes prompts and responses promptly after the response is generated and written to your bucket.
- Source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/customer-owned-storage (retrieved 2026-12-10)
- Not collected here (see the official pages): `https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/external-storage` (bucket, key, and role creation, 161 KB), `https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/external-storage-manage` (status, failure recovery, change or stop), `https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/safety-case-files`.

## Related

- [efs-overview.md](./efs-overview.md)
- [efs-customer-managed-keys.md](./efs-customer-managed-keys.md)
- [efs-safety-cases-api.md](./efs-safety-cases-api.md)
- <https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/external-storage>
- <https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/external-storage-manage>
