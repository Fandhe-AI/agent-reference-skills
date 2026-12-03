---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_datapipeline_not-owned.html
---

# AWS Data Pipeline: Denies access to DataPipeline pipelines that a user did not create

## Signature / Usage

This example shows how you might create an identity-based policy that denies access to pipelines that a user did not create. If the value of the `PipelineCreator` field matches the caller's unique user ID (`${aws:userid}`, not the IAM user name), then the specified actions are not denied. This policy only denies and does not grant any permissions.

> [!IMPORTANT]
> This policy does not allow any actions. Use this policy in combination with other policies that allow specific actions. 

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ExplicitDenyIfNotTheOwner",
            "Effect": "Deny",
            "Action": [
                "datapipeline:ActivatePipeline",
                "datapipeline:AddTags",
                "datapipeline:DeactivatePipeline",
                "datapipeline:DeletePipeline",
                "datapipeline:DescribeObjects",
                "datapipeline:EvaluateExpression",
                "datapipeline:GetPipelineDefinition",
                "datapipeline:PollForTask",
                "datapipeline:PutPipelineDefinition",
                "datapipeline:QueryObjects",
                "datapipeline:RemoveTags",
                "datapipeline:ReportTaskProgress",
                "datapipeline:ReportTaskRunnerHeartbeat",
                "datapipeline:SetStatus",
                "datapipeline:SetTaskStatus",
                "datapipeline:ValidatePipelineDefinition"
            ],
            "Resource": ["*"],
            "Condition": {
                "StringNotEquals": {"datapipeline:PipelineCreator": "${aws:userid}"}
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_datapipeline_not-owned.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_datapipeline_not-owned.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Corrected from the official docs: the source says "the IAM user name, then the specified actions are not denied. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI"; the policy's condition compares the `PipelineCreator` field with `${aws:userid}` (the unique ID of the caller), not the IAM user name, and the policy contains only a `Deny` statement and grants nothing.
- Caution: the `Deny` statement uses `"Resource": ["*"]`, limited only by its `Condition`; it is an intentionally broad official example, so check the condition and the identities it is attached to before real use.

## Related

- [access-management](./README.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
- [AWS: Deny access to Amazon S3 resources outside your account except AWS Data Exchange](./reference-policies-examples-resource-account-data-exch.md)
- [Amazon DynamoDB: Allows access to a specific table](./reference-policies-examples-dynamodb-specific-table.md)
