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
{
    "account": "111122223333",
    "detail": {
        "accountId": "111122223333",
        "action": [
            "s3:GetObject"
        ],
        "analyzedAt": "2019-11-21T01:22:22Z",
        "condition": {},
        "createdAt": "2019-11-20T04:58:50Z",
        "id": "22222222-dcba-4444-dcba-333333333333",
        "isDeleted": false,
        "isPublic": false,
        "principal": {
            "AWS": "999988887777"
        },
        "region": "us-west-2",
        "resource": "arn:aws:s3:::amzn-s3-demo-bucket",
        "resourceType": "AWS::S3::Bucket",
        "status": "ACTIVE",
        "updatedAt": "2019-11-21T01:14:07Z",
        "version": "1.0"
    },
    "detail-type": "Access Analyzer Finding",
    "id": "11111111-2222-4444-aaaa-333333333333",
    "region": "us-west-2",
    "resources": [
        "arn:aws:access-analyzer:us-west-2:111122223333:analyzer/MyAnalyzer"
    ],
    "source": "aws.access-analyzer",
    "time": "2019-11-21T01:22:33Z",
    "version": "0"
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings-archive.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings-archive.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-eventbridge.html (retrieved 2026-12-02): the source page has no code, and no page of this skill has an official example of archiving or unarchiving a finding, so a snippet from a related page of this skill is borrowed. It is an external access finding event, not the archive action itself; the EventBridge page says that "IAM Access Analyzer sends an event to EventBridge for each generated finding, for a change to the status of an existing finding, and when a finding is deleted." Its `status` attribute is the finding status (`ACTIVE`, `ARCHIVED` or `RESOLVED` in [IAM Access Analyzer filter keys](./access-analyzer-reference-filter-keys.md)) that the steps on this page change; when you unarchive a finding, the status is set to Active.

## Related

- [iam-access-analyzer](./README.md)
- [IAM Access Analyzer filter keys](./access-analyzer-reference-filter-keys.md)
- [Filter IAM Access Analyzer findings](./access-analyzer-findings-filter.md)
- [Resolve IAM Access Analyzer findings](./access-analyzer-findings-remediate.md)
- [Using AWS Identity and Access Management Access Analyzer](../overview/what-is-access-analyzer.md)
