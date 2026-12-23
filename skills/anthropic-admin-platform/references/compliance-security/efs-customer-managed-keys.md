<!-- source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/customer-managed-keys, https://platform.claude.com/docs/en/manage-claude/access-transparency / last verified: 2026-12-23 -->

# Customer-managed keys with EFS

Use a customer-managed key (CMEK) held in AWS KMS, Google Cloud KMS, or Azure Key Vault with Enterprise Frontier Safeguards (EFS) or Enterprise Data Controls. You attach the key to each workspace in the Claude Console. Within about an hour of disabling the key, Anthropic can no longer decrypt data it protects. Beta.

## Signature / Usage

Attach a key to a workspace on Claude Platform (after creating and registering the key with the guide for your KMS):

```text
1. Go to the Data retention page (platform.claude.com/data-controls/retention) in the Claude Console and select the workspace at the top.
2. Select your key under "Encryption key" and save.
```

## Options / Props

| Key | Where it's created | What it does |
| --- | --- | --- |
| Your bucket's key | With your bucket, when you create the bucket and roles | Encrypts your bucket |
| Your customer-managed key | In your KMS | Encrypts your data; the key you attach to a workspace. Don't use the same key for both |

| Event (Claude Platform) | Requests | What to do |
| --- | --- | --- |
| Key revoked or disabled | If the key has taken effect, can keep succeeding up to an hour, then requests to the workspace fail | Re-enable the key or restore Anthropic's access; requests that failed meanwhile aren't retried |
| KMS can't be reached | Can keep succeeding up to an hour, then fail; Messages API returns 503 `cmek_key_unreachable` (retry), Batches API retries for you | Restore access to the key management service |

## Notes

- You need to be an Organization Admin (on Claude Models on Google Cloud (Anthropic managed): `roles/claude.admin`, and no bucket is needed to use a key). Your organization also needs CMEK access, through EFS or by contacting your Anthropic account team.
- Attaching is permanent: you can't detach or swap the key; rotating key material within the same key is supported; to use a different key create a new workspace. On Claude Platform the workspace can't switch to Legacy ZDR.
- Attaching a key can turn on Access Transparency (it cannot be turned off): only for the attached workspace on Claude Platform, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed), and for the whole organization on Claude Enterprise (claude.ai content is not covered). If you offer EFS to your customers, it turns on one workspace at a time (see efs-platforms.md and access-transparency.md).
- Attach the key before the workspace serves traffic; it can take up to a day to take effect on a workspace already serving traffic.
- With customer-owned storage, Sealed Safety Data is encrypted under your customer-managed key before it is written, then again under the bucket's key; Transcripts and Safety Cases are encrypted only under the bucket's key.
- A key turns off some features; read cmek-coverage-claude-platform.md first (for example, structured outputs with Covered Models). A small set of records stays outside your key.
- Claude Platform on AWS key setup is in cmek-claude-platform-on-aws.md; Google Cloud, AWS, and Azure setup in the cmek-* pages.
- Source: https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/customer-managed-keys (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/manage-claude/access-transparency (Access Transparency scope when attaching a key; retrieved 2026-12-23)

## Related

- [efs-overview.md](./efs-overview.md)
- [efs-customer-owned-storage.md](./efs-customer-owned-storage.md)
- [cmek.md](./cmek.md)
- [cmek-data-retention.md](./cmek-data-retention.md)
- [cmek-key-lifecycle.md](./cmek-key-lifecycle.md)
