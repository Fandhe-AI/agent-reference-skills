---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings-view.html
---

# Review IAM Access Analyzer findings

## Signature / Usage

After you enable IAM Access Analyzer, the next step is to review any findings to determine whether the access identified in the finding is intentional or unintentional. You can also review findings to determine similar findings for access that is intended, and then [create an archive rule](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-archive-rules.html) to automatically archive those findings. You can also review archived and resolved findings.

You should review all of the findings in your account to determine whether the external, internal, or unused access is expected and approved. If the access identified in the finding is expected, you can archive the finding. When you archive a finding, the status is changed to **Archived**, and the finding is removed from the active findings list. The finding is not deleted. You can view your archived findings at any time. Work through all of the findings in your account until you have zero active findings. After you get to zero findings, you know that any new **Active** findings that are generated are from a recent change in your environment.

**Tip**  
If you have a large number of findings to review, use the IAM Access Analyzer API or AWS CLI commands to programmatically retrieve and manage your findings.

**To review active findings for all types of access analyzers**

1. Open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. Choose **Access analyzer**. The findings dashboard is displayed.

1. Choose **Select analyzers**.

1. In the **Select analyzers** window, choose a maximum of one external access analyzer and a maximum of one internal access analyzer from the **Resource access analyzers** dropdown. Choose an unused access analyzer from the **Unused access analyzers** dropdown.

1. Choose **Update summary**. A summary of the active findings for the selected access analyzers is displayed on the dashboard. Choose a finding type in the **Resource access findings** or **Unused access findings** sections to view all active findings of the selected type.

   For more information on viewing the findings dashboard, see [View the IAM Access Analyzer findings dashboard](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-dashboard.html).

**Note**  
Findings are displayed only if you have permission to view findings for the analyzer.

### External and internal access findings

**Note**  
IAM Access Analyzer charges for internal access analysis based on the number of resources monitored per Region per month. For more details about pricing, see [IAM Access Analyzer pricing](https://aws.amazon.com/iam/access-analyzer/pricing).

1. Under **Access Analyzer**, choose **Resource analysis**.

1. Choose **Select analyzers**.

1. In the **Select analyzers** window, choose a maximum of one external access analyzer and a maximum of one internal access analyzer from the **Resource access analyzers** dropdown.

1. Choose **Update summary**.

   The **Resource analysis** page displays the following details about the resources with active findings for the selected access analyzers:

**Name**  
The name of the resource with active findings.

**Type**  
The type of the resource.

**Owner account**  
This column is displayed only if you are using an organization as the zone of trust for one or more of the selected analyzers. The account in the organization that owns the resource reported in the finding.

**Active findings**  
A visual representation of the number and type of active findings for the resource. Hover over the field to display more information about the findings for the resource.

**Public access**  
Indicates whether any of the findings for the resource allow public access.

### Unused access findings

**Note**  
IAM Access Analyzer charges for unused access analysis based on the number of IAM roles and users analyzed per month. For more details about pricing, see [IAM Access Analyzer pricing](https://aws.amazon.com/iam/access-analyzer/pricing).

1. Under **Access Analyzer**, choose **Unused access**.

1. Choose **Select analyzers**.

1. In the **Select analyzers** window, choose an unused access analyzer from the **Unused access analyzers** dropdown.

1. Choose **Update summary**.

   The **Unused access** page displays the following details about the IAM entities that generated the findings for the selected access analyzer:

**Finding ID**  
The unique ID assigned to the finding. Choose the finding ID to display additional details about the IAM entity that generated the finding.

**Finding type**  
The type of unused access finding: **Unused access key**, **Unused password**, **Unused permission**, or **Unused role**.

**IAM entity**  
The IAM entity reported in the finding. This can be an IAM user or role.

**AWS account ID**  
This column is displayed only if you set up the analyzer for all AWS accounts in the organization. The AWS account in the organization that owns the IAM entity reported in the finding.

**Last updated**  
The last time that the IAM entity reported in the finding was updated, or when the entity was created if no updates have been made.

**Status**  
The status of the finding (**Active**, **Archived**, or **Resolved**).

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

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings-view.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings-view.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-securityhub-integration.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it shows a typical IAM Access Analyzer finding as delivered to Security Hub CSPM, which illustrates the finding structure the page describes.

## Related

- [iam-access-analyzer](./README.md)
- [View the IAM Access Analyzer findings dashboard](./access-analyzer-dashboard.md)
- [Filter IAM Access Analyzer findings](./access-analyzer-findings-filter.md)
- [Using AWS Identity and Access Management Access Analyzer](../overview/what-is-access-analyzer.md)
