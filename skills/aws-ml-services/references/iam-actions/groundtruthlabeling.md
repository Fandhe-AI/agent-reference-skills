---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_groundtruthlabeling.html
---

# Amazon GroundTruth Labeling IAM actions, resources and condition keys (`groundtruthlabeling`)

## Signature / Usage

Use `groundtruthlabeling:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `groundtruthlabeling` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.html (lines 169-212 of its Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "GroundTruthConsole",
            "Effect": "Allow",
            "Action": [
                "aws-marketplace:ViewSubscriptions",

                "cognito-idp:AdminAddUserToGroup",
                "cognito-idp:AdminCreateUser",
                "cognito-idp:AdminDeleteUser",
                "cognito-idp:AdminDisableUser",
                "cognito-idp:AdminEnableUser",
                "cognito-idp:AdminRemoveUserFromGroup",
                "cognito-idp:CreateGroup",
                "cognito-idp:CreateUserPool",
                "cognito-idp:CreateUserPoolClient",
                "cognito-idp:CreateUserPoolDomain",
                "cognito-idp:DescribeUserPool",
                "cognito-idp:DescribeUserPoolClient",
                "cognito-idp:ListGroups",
                "cognito-idp:ListIdentityProviders",
                "cognito-idp:ListUsers",
                "cognito-idp:ListUsersInGroup",
                "cognito-idp:ListUserPoolClients",
                "cognito-idp:ListUserPools",
                "cognito-idp:UpdateUserPool",
                "cognito-idp:UpdateUserPoolClient",

                "groundtruthlabeling:DescribeConsoleJob",
                "groundtruthlabeling:ListDatasetObjects",
                "groundtruthlabeling:RunGenerateManifestByCrawlingJob",

                "lambda:InvokeFunction",
                "lambda:ListFunctions",

                "s3:GetObject",
                "s3:PutObject"
            ],
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `groundtruthlabeling:AssociatePatchToManifestJob` | Grants permission to associate a patch file with the manifest file to update the manifest file | Write | not listed | not listed |
| `groundtruthlabeling:CreateBatch` | Grants permission to create a GT\+ Batch | Write | not listed | not listed |
| `groundtruthlabeling:CreateIntakeForm` | Grants permission to create intake form | Write | not listed | not listed |
| `groundtruthlabeling:CreateProject` | Grants permission to create a GT\+ Project | Write | not listed | not listed |
| `groundtruthlabeling:CreateWorkflowDefinition` | Grants permission to create a GT\+ Workflow Definition | Write | not listed | not listed |
| `groundtruthlabeling:DescribeConsoleJob` | Grants permission to get status of GroundTruthLabeling Jobs | Read | not listed | not listed |
| `groundtruthlabeling:GenerateLIDARPreviewTaskConfigJob` | Grants permission to generate LiDAR Preview Task | Write | not listed | not listed |
| `groundtruthlabeling:GetBatch` | Grants permission to get a GT\+ Batch | Read | not listed | not listed |
| `groundtruthlabeling:GetIntakeFormStatus` | Grants permission to get a intake forms | Read | not listed | not listed |
| `groundtruthlabeling:ListBatches` | Grants permission to list a GT\+ Batchs | Read | not listed | not listed |
| `groundtruthlabeling:ListDatasetObjects` | Grants permission to list dataset objects in a manifest file | Read | not listed | not listed |
| `groundtruthlabeling:ListProjects` | Grants permission to list a GT\+ Projects | Read | not listed | not listed |
| `groundtruthlabeling:RunFilterOrSampleDatasetJob` | Grants permission to filter records from a manifest file using S3 select. Get sample entries based on random sampling | Write | not listed | not listed |
| `groundtruthlabeling:RunGenerateManifestByCrawlingJob` | Grants permission to list a S3 prefix and create manifest files from objects in that location | Write | not listed | not listed |
| `groundtruthlabeling:RunGenerateManifestMetricsJob` | Grants permission to generate metrics from objects in manifest | Write | not listed | not listed |
| `groundtruthlabeling:UpdateBatch` | Grants permission to update a GT\+ Batch | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_groundtruthlabeling.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
