---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_lambda-access-dynamodb.html
---

# AWS Lambda: Allows a Lambda function to access an Amazon DynamoDB table

## Signature / Usage

This example shows how you might create an identity-based policy that allows read and write access to a specific Amazon DynamoDB table. The policy also allows writing log files to CloudWatch Logs. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

To use this policy, attach the policy to a Lambda [service role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html). A service role is a role that you create in your account to allow a service to perform actions on your behalf. That service role must include AWS Lambda as the principal in the trust policy. For details about how to use this policy, see [How to Create an AWS IAM Policy to Grant AWS Lambda Access to an Amazon DynamoDB Table](https://aws.amazon.com/blogs/security/how-to-create-an-aws-iam-policy-to-grant-aws-lambda-access-to-an-amazon-dynamodb-table/) in the AWS Security Blog.

### JSON

Adapted (not in the official docs): the trailing space after `stream/*` in the `GetStreamRecords` statement's `Resource` is removed.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ReadWriteTable",
            "Effect": "Allow",
            "Action": [
                "dynamodb:BatchGetItem",
                "dynamodb:GetItem",
                "dynamodb:Query",
                "dynamodb:Scan",
                "dynamodb:BatchWriteItem",
                "dynamodb:PutItem",
                "dynamodb:UpdateItem"
            ],
            "Resource": "arn:aws:dynamodb:*:*:table/{{SampleTable}}"
        },
        {
            "Sid": "GetStreamRecords",
            "Effect": "Allow",
            "Action": "dynamodb:GetRecords",
            "Resource": "arn:aws:dynamodb:*:*:table/{{SampleTable}}/stream/*"
        },
        {
            "Sid": "WriteLogStreamsAndGroups",
            "Effect": "Allow",
            "Action": [
                "logs:CreateLogStream",
                "logs:PutLogEvents"
            ],
            "Resource": "*"
        },
        {
            "Sid": "CreateLogGroup",
            "Effect": "Allow",
            "Action": "logs:CreateLogGroup",
            "Resource": "*"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_lambda-access-dynamodb.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_lambda-access-dynamodb.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the `WriteLogStreamsAndGroups` and `CreateLogGroup` statements use `"Resource": "*"`; it is an intentionally broad official example. Narrow `Resource` only for actions that support resource-level permissions (check each action in the Service Authorization Reference); keep `"Resource": "*"` for actions that do not, in a separate statement if the rest is narrowed.
- Adapted (not in the official docs): the `Resource` value of the `GetStreamRecords` statement in the source (retrieved 2026-12-04) ends with a space (`.../stream/* `), which does not match a DynamoDB stream ARN; the space is removed so that the statement matches the table's stream ARNs.

## Related

- [access-management](./README.md)
- [Amazon DynamoDB: Allows access to a specific table](./reference-policies-examples-dynamodb-specific-table.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
