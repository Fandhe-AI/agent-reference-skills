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

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-securityhub-integration.html

```JSON
{
    "Findings": [
    {
      "SchemaVersion": "2018-10-08",
      "Id": "arn:aws:access-analyzer:us-west-2:111122223333:analyzer/integTestAnalyzer-DO-NOT-DELETE/arn:aws:iam::111122223333:role/TestRole/UnusedPermissions",
      "ProductArn": "arn:aws:securityhub:us-west-2::product/aws/access-analyzer",
      "ProductName": "IAM Access Analyzer",
      "CompanyName": "AWS",
      "Region": "us-west-2",
      "GeneratorId": "aws/access-analyzer",
      "AwsAccountId": "111122223333",
      "Types": [
        "Software and Configuration Checks/AWS Security Best Practices/Unused Permission"
      ],
      "CreatedAt": "2023-09-18T16:29:09.657Z",
      "UpdatedAt": "2023-09-21T20:39:16.651Z",
      "Severity": {
        "Product": 1,
        "Label": "LOW",
        "Normalized": 1
      },
      "Title": "AwsIamRole/arn:aws:iam::111122223333:role/IsengardRole-DO-NOT-DELETE/ contains unused permissions",
      "Description": "AWS::IAM::Role/arn:aws:iam::111122223333:role/IsengardRole-DO-NOT-DELETE/ contains unused service and action-level permissions",
      "Remediation": {
        "Recommendation": {
          "Text":"If the unused permissions aren’t required, delete the permissions to refine access to your account. Use the IAM console to modify or remove the policy that grants the unused permissions. If all the unused permissions are removed, the status of the finding changes to Resolved."
        }
      },
      "SourceUrl": "https://us-west-2.console.aws.amazon.com/access-analyzer/home?region=us-west-2#/unused-access-findings?resource=arn%3Aaws%3Aiam%3A%3A903798373645%3Arole%2FTestRole",
      "ProductFields": {
      "numberOfUnusedActions": "256",
      "numberOfUnusedServices": "15",
      "resourceOwnerAccount": "111122223333",
      "findingId": "DEMO24d8d-0d3f-4d3d-99f4-299fc8a62ee7",
      "findingType": "UnusedPermission",
      "aws/securityhub/FindingId": "arn:aws:securityhub:us-west-2::product/aws/access-analyzer/arn:aws:access-analyzer:us-west-2:111122223333:analyzer/integTestAnalyzer-DO-NOT-DELETE/arn:aws:iam::111122223333:role/TestRole/UnusedPermissions",
      "aws/securityhub/ProductName": "AM Access Analyzer",
      "aws/securityhub/CompanyName": "AWS"
    },
    "Resources": [
    {
      "Type": "AwsIamRole",
      "Id": "arn:aws:iam::111122223333:role/TestRole"
    }
  ],
  "WorkflowState": "NEW",
  "Workflow": {
    "Status": "NEW"
    },
  "RecordState": "ARCHIVED",
  "FindingProviderFields": {
    "Severity": {
      "Label": "LOW"
    },
    "Types": [
    "Software and Configuration Checks/AWS Security Best Practices/Unused Permission"
    ]
  }
  }
]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings-archive.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings-archive.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-securityhub-integration.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it shows a Security Hub ASFF finding whose `RecordState` is `ARCHIVED`. `RecordState` is only an example of an ASFF delivery; it is a different thing from the Analyzer finding status (`ACTIVE` / `ARCHIVED` / `RESOLVED`), and the two do not correspond one-to-one (external access is delivered to Security Hub as a per-resource aggregated state). The skill has no example of the archive action itself (the API reference page lists `UpdateFindings` with status `ARCHIVE`, but it has no code).

## Related

- [iam-access-analyzer](./README.md)
- [Filter IAM Access Analyzer findings](./access-analyzer-findings-filter.md)
- [Resolve IAM Access Analyzer findings](./access-analyzer-findings-remediate.md)
- [Using AWS Identity and Access Management Access Analyzer](../overview/what-is-access-analyzer.md)
