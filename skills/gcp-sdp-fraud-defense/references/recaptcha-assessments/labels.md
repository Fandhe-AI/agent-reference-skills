---
source: https://docs.cloud.google.com/recaptcha/docs/labels
---

# Labels for reCAPTCHA Keys

A label is a key-value pair you assign to Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise) keys to organize resources and manage costs at scale. Label information is forwarded to the billing system, so you can filter and group costs by label in billing reports and query billing data exports.

## Signature / Usage

Manage labels with the gcloud CLI (`--labels` on `gcloud recaptcha keys create` and `update`):

Adapted (not in the official docs): the source starts the command with a `$ ` shell prompt, which a shell would run as a command named `$`; the prompt is removed.

```bash
gcloud recaptcha keys update test-key --labels="foo=bar" --web \
    --domains=test.com.mx
```

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/keys/update (gcloud 593.0.0 help). It also changes the key's allowed domains to `test.com.mx` (`--web` and `--domains`); `--labels` alone is the label change.
- Corrected from the official docs: the help example starts with a shell prompt, `$ gcloud recaptcha keys update test-key --labels="foo=bar" --web \`.
- Requirements: each resource can have up to 64 labels; each label is a key-value pair. Keys have a minimum length of 1 character and a maximum length of 63 characters, and cannot be empty; values can be empty and have a maximum length of 63 characters. Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes; all characters must use UTF-8 encoding, and international characters are allowed. Keys must start with a lowercase letter or international character. The key portion must be unique within a single resource, but the same key can be used with multiple resources. There is no limit on how many labels you can apply across all resources within a project.
- Common uses: team or cost center labels (`team:research`, `team:analytics`), component labels (`component:redis`, `component:frontend`, `component:ingest`, `component:dashboard`), environment or stage labels (`environment:production`, `environment:test`), state labels (`state:active`, `state:readytodelete`, `state:archive`), and ownership labels (`team:shopping-cart`).
- For Google Cloud Armor, labels assigned to reCAPTCHA keys have no effect. Cloud Armor itself is covered by the `gcp-security` skill.
- Do not include sensitive information, including personally identifiable information, in labels. Avoid creating large numbers of unique labels, such as timestamps or per-call values.
- Labels are queryable annotations only and cannot set conditions on policies; tags (https://docs.cloud.google.com/resource-manager/docs/tags/tags-overview) allow or deny policies conditionally.
- The gcloud flag reference is https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/keys/create#--labels.
- Source: https://docs.cloud.google.com/recaptcha/docs/labels (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [access-control.md](./access-control.md)
