---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.html
---

# Examples of policy summaries

## Signature / Usage

The following examples include JSON policies with their associated [policy summaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_understand-policy-summary.html), the [service summaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_understand-service-summary.html), and the [action summaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_understand-action-summary.html) to help you understand the permissions given through a policy.

### Policy 1: DenyCustomerBucket

This policy demonstrates an allow and a deny for the same service.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "FullAccess",
            "Effect": "Allow",
            "Action": ["s3:*"],
            "Resource": ["*"]
        },
        {
            "Sid": "DenyCustomerBucket",
            "Action": ["s3:*"],
            "Effect": "Deny",
            "Resource": ["arn:aws:s3:::customer", "arn:aws:s3:::customer/*" ]
        }
    ]
}
```

***DenyCustomerBucket** Policy Summary:*

***DenyCustomerBucket S3 (Explicit deny)** Service Summary:*

***GetObject (Read)** Action Summary:*

### Policy 2: DynamoDbRowCognitoID

This policy provides row-level access to Amazon DynamoDB based on the user's Amazon Cognito ID.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "dynamodb:DeleteItem",
                "dynamodb:GetItem",
                "dynamodb:PutItem",
                "dynamodb:UpdateItem"
            ],
            "Resource": [
                "arn:aws:dynamodb:us-west-1:123456789012:table/myDynamoTable"
            ],
            "Condition": {
                "ForAllValues:StringEquals": {
                    "dynamodb:LeadingKeys": [
                        "${cognito-identity.amazonaws.com:sub}"
                    ]
                }
            }
        }
    ]
}
```

***DynamoDbRowCognitoID** Policy Summary:*

***DynamoDbRowCognitoID DynamoDB (Allow)** Service Summary:*

***GetItem (List)** Action Summary:*

### Policy 3: MultipleResourceCondition

This policy includes multiple resources and conditions.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:PutObject",
                "s3:PutObjectAcl"
            ],
            "Resource": ["arn:aws:s3:::Apple_bucket/*"],
            "Condition": {"StringEquals": {"s3:x-amz-acl": ["public-read"]}}
        },
        {
            "Effect": "Allow",
            "Action": [
                "s3:PutObject",
                "s3:PutObjectAcl"
            ],
            "Resource": ["arn:aws:s3:::Orange_bucket/*"],
            "Condition": {"StringEquals": {
                "s3:x-amz-acl": ["custom"],
                "s3:x-amz-grant-full-control": ["1234"]
            }}
        }
    ]
}
```

***MultipleResourceCondition** Policy Summary:*

***MultipleResourceCondition S3 (Allow)** Service Summary:*

***PutObject (Write)** Action Summary:*

### Policy 4: EC2\_troubleshoot

The following policy allows users to get a screenshot of a running Amazon EC2 instance, which can help with EC2 troubleshooting. This policy also permits viewing information about the items in the Amazon S3 developer bucket.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:GetConsoleScreenshot"
            ],
            "Resource": [
                "*"
            ]
        },
        {
            "Effect": "Allow",
            "Action": [
                "s3:ListBucket"
            ],
            "Resource": [
                "arn:aws:s3:::developer"
            ]
        }
    ]
}
```

***EC2\_Troubleshoot** Policy Summary:*

***EC2\_Troubleshoot S3 (Allow)** Service Summary:*

***ListBucket (List)** Action Summary:*

### Policy 5: CodeBuild\_CodeCommit\_CodeDeploy

This policy provides access to specific CodeBuild, CodeCommit, and CodeDeploy resources. Because these resources are specific to each service, they appear only with the matching service. If you include a resource that does not match any services in the `Action` element, then the resource appears in all action summaries.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "Stmt1487980617000",
            "Effect": "Allow",
            "Action": [
                "codebuild:*",
                "codecommit:*",
                "codedeploy:*"
            ],
            "Resource": [
                "arn:aws:codebuild:us-east-2:123456789012:project/my-demo-project",
                "arn:aws:codecommit:us-east-2:123456789012:MyDemoRepo",
                "arn:aws:codedeploy:us-east-2:123456789012:application:WordPress_App",
                "arn:aws:codedeploy:us-east-2:123456789012:instance/AssetTag*"
            ]
        }
    ]
}
```

***CodeBuild\_CodeCommit\_CodeDeploy** Policy Summary:*

***CodeBuild\_CodeCommit\_CodeDeploy CodeBuild (Allow)** Service Summary:*

***CodeBuild\_CodeCommit\_CodeDeploy StartBuild (Write)** Action Summary:*

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- The screenshots and diagrams of the source page are not reproduced; the text that refers to them is kept as in the source.
- Caution: these are intentionally broad or public example policies for demonstrating policy summaries (for example `"s3:*"` on `"Resource": ["*"]`, a `public-read` ACL condition on `Apple_bucket`, `ec2:GetConsoleScreenshot` on `"Resource": ["*"]`, and service-wide `codebuild:*`, `codecommit:*`, `codedeploy:*`); narrow them before using them for real permissions. The account ID `123456789012` and the bucket names are placeholders of the source.

## Related

- [access-management](./README.md)
- [Policy summary (list of services)](./access-policies-understand-policy-summary.md)
- [Service summary (list of actions)](./access-policies-understand-service-summary.md)
- [Action summary (list of resources)](./access-policies-understand-action-summary.md)
