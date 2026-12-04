---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-dashboard.html
---

# View the IAM Access Analyzer findings dashboard

## Signature / Usage

AWS Identity and Access Management Access Analyzer organizes external, internal, and unused access findings into a visual summary dashboard. The dashboard helps you gain visibility into the effective use of permissions at scale and identify accounts and AWS resources that need attention. You can use the dashboard to review findings by AWS organization, account, and finding type.

For external and internal access findings:

- The dashboard highlights the split between public access findings, external access findings, and internal access findings.
- The dashboard provides a breakdown of findings by resource type.

For unused access findings:

- The dashboard highlights the AWS accounts with the most unused access findings.
- The dashboard provides a breakdown of findings by type.

After you create any type of access analyzer, IAM Access Analyzer automatically adds new findings to the relevant dashboard. This allows you to identify and prioritize the areas with the most security concerns.

The summary dashboards give you a high-level view of the access issues detected by IAM Access Analyzer across your AWS environment. You can then drill down into the individual findings to investigate further and take appropriate actions to resolve them.

### Viewing the summary dashboard for external and internal access analyzers
**Note**  
After you create or update an analyzer, it can take time for the summary dashboard to reflect updates to findings.

1. Open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. Choose **Access Analyzer**. The **Summary** window is displayed.

1. Choose **Select analyzers**.

1. In the **Select analyzers** window, choose **Organization** or **Account** for the **Zone of trust**.
**Note**  
Only the AWS Organizations management account or delegated administrator can choose **Organization** as the zone of trust.

1. Choose external and internal access analyzers from the **Resource access analyzers** dropdown.
**Note**  
You can select a maximum of one external access analyzer and a maximum of one internal access analyzer.

1. Choose **Update**. A summary of the findings for the selected external and internal access analyzers is displayed in the **Resource access findings** section.

![Resource findings access analyzer dashboard.](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/access-analyzer-dashboard-external-internal-new.png)

In the preceding image, the resource findings dashboard is visible from within the **Summary** page.

1. The **Active findings** section includes the number of active findings for public access, the number of active findings that provide access outside of the account or organization, and the number of active internal access findings for the selected analyzers. Choose a number to list all of the active findings of each type.

1. The **Resource types** section includes a breakdown of the resource types with active findings for the selected analyzers. Choose **View all active findings** for a complete list of active findings for the selected analyzers.

1. The **Key resources** section includes a summary of the key resources with active findings. This information helps you prioritize findings for your business-critical resources. Choose **View all active findings** for a complete list of active findings for the selected analyzers.

### Viewing the summary dashboard for unused access analyzers
**Note**  
After you create or update an analyzer, based on the amount of users and roles, it can take time for the summary dashboard to reflect updates to findings.

1. Open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. Choose **Access Analyzer**. The **Access Analyzer Summary** window is displayed.

1. Choose **Select analyzers**.

1. In the **Select analyzers** window, choose **Organization** or **Account** for the **Zone of trust**.
**Note**  
Only the AWS Organizations management account or delegated administrator can choose **Organization** as the zone of trust.

1. Choose an unused access analyzer from the **Unused access analyzers** dropdown.

1. Choose **Update summary**. A summary of the findings for the selected unused access analyzer is displayed in the **Unused access findings** section.

![Unused access analyzer dashboard.](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/access-analyzer-dashboard-unused-new.png)

In the preceding image, the unused access findings dashboard is visible from within the **Summary** page.

1. The **Active findings** section includes the number of active findings for unused roles, unused credentials, and unused permissions in your account or organization. **Unused credentials** include both unused access key and unused password findings. **Unused permissions** include both users and roles with unused permissions. Choose a number to list all of the active findings of each type.

1. The **Findings overview** section includes a breakdown of the type of active findings. Choose **View all active findings** for a complete list of active findings for the analyzer's account or organization.

1. The **Finding status** section includes a breakdown of the status of findings (**Active**, **Archived**, and **Resolved**) for your account or organization. You can select the findings statuses to display in the **Filter displayed data** dropdown.

1. The **Accounts with the most findings for unused access** section is only displayed if the selected accounts of your unused access analyzer is at the organization level. It includes a breakdown of the accounts in your organization with the most active findings. This is not an exhaustive list of every account in your organization. Your analyzer might have active findings for other accounts not listed in this section.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-securityhub-integration.html

```JSON
{
    "SchemaVersion": "2018-10-08",
    "Id": "arn:aws:access-analyzer:us-west-2:111122223333:analyzer/my-analyzer/arn:aws:s3:::amzn-s3-demo-bucket",
    "ProductArn": "arn:aws:securityhub:us-west-2::product/aws/access-analyzer",
    "GeneratorId": "aws/access-analyzer",
    "AwsAccountId": "111122223333",
    "Types": ["Software and Configuration Checks/AWS Security Best Practices/External Access Granted"],
    "CreatedAt": "2020-11-10T16:17:47Z",
    "UpdatedAt": "2020-11-10T16:43:49Z",
    "Severity": {
        "Product": 1,
        "Label": "LOW",
        "Normalized": 1
    },
    "Title": "AwsS3Bucket/arn:aws:s3:::amzn-s3-demo-bucket/ allows cross-account access",
    "Description": "AWS::S3::Bucket/arn:aws:s3:::amzn-s3-demo-bucket/ allows cross-account access from AWS 444455556666",
    "Remediation": {
        "Recommendation": {"Text": "If the access isn't intended, it indicates a potential security risk. Use the console for the resource to modify or remove the policy that grants the unintended access. You can use the Rescan button on the Finding details page in the Access Analyzer console to confirm whether the change removed the access. If the access is removed, the status changes to Resolved."}
    },
    "SourceUrl": "https://console.aws.amazon.com/access-analyzer/home?region=us-west-2#/findings/details/dad90d5d-63b4-6575-b0fa-ef9c556ge798",
    "Resources": [
        {
            "Type": "AwsS3Bucket",
            "Id": "arn:aws:s3:::amzn-s3-demo-bucket",
            "Details": {
                "Other": {
                    "External Principal Type": "AWS",
                    "Condition": "none",
                    "Action Granted": "s3:GetObject,s3:GetObjectVersion",
                    "External Principal": "444455556666"
                }
            }
        }
    ],
    "WorkflowState": "NEW",
    "Workflow": {"Status": "NEW"},
    "RecordState": "ACTIVE"
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-dashboard.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-dashboard.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-securityhub-integration.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it shows a typical IAM Access Analyzer finding as delivered to Security Hub CSPM, which illustrates the finding structure the page describes.

## Related

- [iam-access-analyzer](./README.md)
- [Manage an IAM Access Analyzer unused access analyzer](./access-analyzer-manage-unused.md)
- [Review IAM Access Analyzer findings](./access-analyzer-findings-view.md)
- [Using AWS Identity and Access Management Access Analyzer](../overview/what-is-access-analyzer.md)
