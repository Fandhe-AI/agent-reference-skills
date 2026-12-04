---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-archive-rules.html
---

# Archive rules

## Signature / Usage

Archive rules automatically archive new findings that meet the criteria you define when you create the rule. You can also apply archive rules retroactively to archive existing findings that meet the archive rule criteria. For example, you can create an archive rule to automatically archive any findings for a specific Amazon S3 bucket that you regularly grant access to. Or if you grant access to multiple resources to a specific principal, you can create a rule that automatically archives any new finding generated for access granted to that principal. This lets you focus only on active findings that may indicate a security risk.

When you create an archive rule, only new findings that match the rule criteria are automatically archived. Existing findings are not automatically archived. When you create a rule, you can include up to 20 values per criterion in the rule. For a list of filter keys that you can use to create or update an archive rule, see [IAM Access Analyzer filter keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-reference-filter-keys.html).

**Note**  
When you create or edit an archive rule, IAM Access Analyzer does not validate the values you include in the filter for the rule. For example, if you add a rule to match an AWS account, IAM Access Analyzer accepts any value in the field, even if it is not a valid AWS account number.

**To create an archive rule**

1. Open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. Choose **Access analyzer**, then choose **Analyzer settings**.

1. In the **Analyzers** section, choose the analyzer for which you want to create an archive rule.

1. On the **Archive rules** tab, choose **Create archive rule**.

1. Enter a name for the rule if you want to change the default name.

1. In the **Rule** section, under **Criteria**, select a property to match for the rule.

1. Choose an condition for the property value, such as **Contains**, **Is**, or **Not Equals**.

   The operators available depend on the property you choose.

1. Optionally, add additional values for the property, or add additional criteria for the rule. For external access findings, to ensure that your rule won’t archive new findings for public access, you can also include the criterion **Public access** and set it to **false**.

   To add another value for a criterion, choose **Add another value**. To add another criterion for the rule, choose **Add criterion**.

1. When you finish adding criteria and values, choose **Create rule** to apply the rule to new findings only. Choose **Create and archive active findings** to archive new and existing findings based on the rule criteria. In the **Results** section, you can review the list of active findings the archive rule applies to.

For example, to create a rule for external access findings that automatically archives any findings for Amazon S3 buckets: choose **Resource type**, and then choose **Is** for the condition. Next choose **S3 bucket** from the **Value** list.

To create a rule for unused access findings that automatically archives any finding for a particular account: choose **Resource Owner Account**, and then choose **Equals** for the condition. Type the AWS account ID in the **Value** text box.

Continue to define criteria to customize the rule as appropriate for your environment, and then choose **Create rule**.

If you are creating a new rule and add multiple criteria, you can remove a single criterion from the rule by choosing **Remove this criterion**. You can remove a value added for a criterion by choosing **Remove value**.

**To edit an archive rule**

1. Choose name of the rule to edit in the **Name** column.

   You can edit only one archive rule at a time.

1. Add new criteria or remove the existing criteria and values for each criterion.

1. Choose **Save changes** to apply the rule to new findings only. Choose **Save and archive active findings** to archive new and existing findings based on the rule criteria.

**To delete an archive rule**

1. Select the checkbox for the rules that you want to delete.

1. Choose **Delete**.

1. Type **delete** in the **Delete archive rule** confirmation dialog, and then choose **Delete**.

The rules are deleted only from the analyzer in the current Region. You must delete archive rules separately for each analyzer that you created in other Regions.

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

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-archive-rules.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-archive-rules.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-eventbridge.html (retrieved 2026-12-02): the source page has no code, and no page of this skill has an official example that creates, updates or applies an archive rule, so a snippet from a related page of this skill is borrowed. It is an external access finding event sent to EventBridge, not an archive rule definition. It shows the finding attributes that archive rule criteria match: `resourceType` (`AWS::S3::Bucket`, as in the **Resource type** / **S3 bucket** example above), `isPublic` (the **Public access** criterion above), `resource` and `principal.AWS`; [IAM Access Analyzer filter keys](./access-analyzer-reference-filter-keys.md) marks these as supported in an archive rule. Its `status` attribute (`ACTIVE`, `ARCHIVED` or `RESOLVED` in that table) is marked as not supported in an archive rule.

## Related

- [iam-access-analyzer](./README.md)
- [IAM Access Analyzer filter keys](./access-analyzer-reference-filter-keys.md)
- [Add a delegated administrator for IAM Access Analyzer](./access-analyzer-delegated-administrator-add.md)
- [Monitoring AWS Identity and Access Management Access Analyzer with Amazon EventBridge](./access-analyzer-eventbridge.md)
- [Using AWS Identity and Access Management Access Analyzer](../overview/what-is-access-analyzer.md)
