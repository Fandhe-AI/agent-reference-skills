---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings-archive.html
---

# Archive IAM Access Analyzer findings

## Signature / Usage

When you get a finding for access to a resource that is intentional, you can archive the findings. For example, an external or internal access finding for an Amazon S3 bucket that is accessed for approved workflows or an unused access finding for an access key that may still be necessary. When you archive a finding, it is cleared from active findings list. Archived findings aren't deleted. You can filter the **Findings** page to display your archived findings, and unarchive them at any time.

**To archive findings from the **Findings** page**

1. Select the checkbox next to one or more findings to archive.

1. Choose **Actions** and then choose **Archive**.

   A confirmation is displayed at the top of the screen.

**To archive findings from the **Findings Details** page**

1. Choose the **Finding ID** for the finding to archive.

1. Choose **Archive**.

   A confirmation is displayed at the top of the screen.

To unarchive findings, repeat the preceding steps, but choose **Unarchive** instead of **Archive**. When you unarchive a finding, the status is set to Active.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-eventbridge.html

```json
aws events put-rule --name {{TestRule}} --event-pattern "{\"source\":[\"aws.access-analyzer\"],\"detail-type\":[\"Access Analyzer Finding\"],\"detail\":{\"status\":[\"ACTIVE\"]}}"
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings-archive.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings-archive.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-eventbridge.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it shows an EventBridge event pattern that matches findings by the `status` attribute, the same kind of attribute the page's filters and rules use.

## Related

- [iam-access-analyzer](./README.md)
- [Filter IAM Access Analyzer findings](./access-analyzer-findings-filter.md)
- [Resolve IAM Access Analyzer findings](./access-analyzer-findings-remediate.md)
- [Using AWS Identity and Access Management Access Analyzer](../overview/what-is-access-analyzer.md)
