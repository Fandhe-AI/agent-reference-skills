---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-transformation.html
---

# AWS Application Transformation Service IAM actions, resources and condition keys (`application-transformation`)

## Signature / Usage

Use `application-transformation:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `application-transformation` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/microservice-extractor/latest/userguide/microservice-extractor-prerequisites.html (lines 59-109 of its Markdown twin https://docs.aws.amazon.com/microservice-extractor/latest/userguide/microservice-extractor-prerequisites.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ApplicationTransformationAccess",
            "Effect": "Allow",
            "Action": [
                "application-transformation:*"
            ],
            "Resource": "*"
        },
        {
            "Sid": "KMSPermissions",
            "Effect": "Allow",
            "Action": [
                "kms:DescribeKey",
                "kms:Encrypt",
                "kms:Decrypt",
                "kms:CreateGrant",
                "kms:GenerateDataKey"
            ],
            "Resource": "arn:aws:kms:::*",
            "Condition": {
                "ForAnyValue:StringLike": {
                    "kms:ResourceAliases": "alias/application-transformation*"
                }
            }
        },
        {
            "Sid": "S3Access",
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:PutObject",
                "s3:CreateBucket",
                "s3:ListBucket",
                "s3:PutBucketOwnershipControls",
                "s3:ListAllMyBuckets",
                "s3:GetBucketLocation"
            ],
            "Resource": [
                "arn:aws:s3:::*"
            ],
            "Condition": {
                "StringEquals": {
                    "aws:ResourceAccount": "${aws:PrincipalAccount}"
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `application-transformation:GetContainerization` | Grants permission to get the details of all Containerization jobs | Read | not listed | not listed |
| `application-transformation:GetDeployment` | Grants permission to get the details of all Deployment jobs | Read | not listed | not listed |
| `application-transformation:GetGroupingAssessment` | Grants permission to Get the details of a Grouping Assessment Operation | Read | not listed | not listed |
| `application-transformation:GetPortingCompatibilityAssessment` | Grants permission to Get Porting Compatibility Operation | Read | not listed | not listed |
| `application-transformation:GetPortingRecommendationAssessment` | Grants permission to Get the details of a Porting Recommendation Assessment Operation | Read | not listed | not listed |
| `application-transformation:GetRuntimeAssessment` | Grants permission to Get the details of a Runtime Assessment Operation | Read | not listed | not listed |
| `application-transformation:PutLogData` | Grants permission to Push Logs (Intended for Clients Only) | Write | not listed | not listed |
| `application-transformation:PutMetricData` | Grants permission to Push Metrics Data (Intended for Clients Only) | Write | not listed | not listed |
| `application-transformation:StartContainerization` | Grants permission to start a Containerization job | Write | not listed | not listed |
| `application-transformation:StartDeployment` | Grants permission to start a Deployment job | Write | not listed | not listed |
| `application-transformation:StartGroupingAssessment` | Grants permission to Start a Grouping Assessment Operation | Write | not listed | not listed |
| `application-transformation:StartPortingCompatibilityAssessment` | Grants permission to Start Porting Compatibility Operation | Write | not listed | not listed |
| `application-transformation:StartPortingRecommendationAssessment` | Grants permission to Start the Porting Recommendation Assessment Operation | Write | not listed | not listed |
| `application-transformation:StartRuntimeAssessment` | Grants permission to Start a Runtime Assessment Operation | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-transformation.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/microservice-extractor/latest/userguide/microservice-extractor-prerequisites.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/microservice-extractor/latest/userguide/microservice-extractor-prerequisites.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/microservice-extractor/latest/userguide/microservice-extractor-prerequisites.html): it allows `application-transformation:*` on `*`, that is, every action of the service on every resource. List only the actions you need and, for actions that support resource types (see the actions table), narrow `Resource`. Its second statement limits the `kms:` actions to `arn:aws:kms:::*`, but the Service Authorization Reference gives `arn:${Partition}:kms:${Region}:${Account}:key/${KeyId}` as the ARN format of the `key` resource type of those actions. Its third statement limits `s3:ListAllMyBuckets` to `arn:aws:s3:::*`, but the Service Authorization Reference lists no resource type for that action. Whether these statements allow those actions has not been verified.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
