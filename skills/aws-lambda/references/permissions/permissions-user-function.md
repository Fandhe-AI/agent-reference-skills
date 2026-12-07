---
source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-user-function.html
---

# Granting users access to an Event Function

## Signature / Usage

Use [identity-based policies](https://docs.aws.amazon.com/lambda/latest/dg/access-control-identity-based.html) to allow users, user groups, or roles to perform operations on Lambda Event Functions.

> [!NOTE]
> For a function defined as a container image, the user permission to access the image must be configured in Amazon Elastic Container Registry (Amazon ECR). For an example, see [Amazon ECR repository policies](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html#configuration-images-permissions).

The following shows an example of a permissions policy with limited scope. It allows a user to create and manage Lambda functions named with a designated prefix (`intern-`), and configured with a designated execution role.

**Example Function development policy**

Adapted (not in the official docs): `ViewLogs` is limited to read-only CloudWatch Logs actions and `ReadOnlyPermissions` is split into account/list-level and per-function statements; per-function reads are restricted to `intern-*` (see Notes).

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ReadOnlyPermissions",
            "Effect": "Allow",
            "Action": [
                "lambda:GetAccountSettings",
                "lambda:GetEventSourceMapping",
                "lambda:ListEventSourceMappings",
                "lambda:ListFunctions",
                "iam:ListRoles"
            ],
            "Resource": "*"
        },
        {
            "Sid": "ReadFunctionPermissions",
            "Effect": "Allow",
            "Action": [
                "lambda:GetFunction",
                "lambda:GetFunctionConfiguration",
                "lambda:GetFunctionCodeSigningConfig",
                "lambda:GetFunctionConcurrency",
                "lambda:ListTags"
            ],
            "Resource": "arn:aws:lambda:*:*:function:intern-*"
        },
        {
            "Sid": "DevelopFunctions",
            "Effect": "Allow",
            "NotAction": [
                "lambda:AddPermission",
                "lambda:PutFunctionConcurrency"
            ],
            "Resource": "arn:aws:lambda:*:*:function:intern-*"
        },
        {
            "Sid": "DevelopEventSourceMappings",
            "Effect": "Allow",
            "Action": [
                "lambda:DeleteEventSourceMapping",
                "lambda:UpdateEventSourceMapping",
                "lambda:CreateEventSourceMapping"
            ],
            "Resource": "*",
            "Condition": {
                "ArnLike": {
                    "lambda:FunctionArn": "arn:aws:lambda:*:*:function:intern-*"
                }
            }
        },
        {
            "Sid": "PassExecutionRole",
            "Effect": "Allow",
            "Action": [
                "iam:ListRolePolicies",
                "iam:ListAttachedRolePolicies",
                "iam:GetRole",
                "iam:GetRolePolicy",
                "iam:PassRole",
                "iam:SimulatePrincipalPolicy"
            ],
            "Resource": "arn:aws:iam::*:role/intern-lambda-execution-role"
        },
        {
            "Sid": "ViewLogs",
            "Effect": "Allow",
            "Action": [
                "logs:DescribeLogStreams",
                "logs:GetLogEvents",
                "logs:FilterLogEvents"
            ],
            "Resource": "arn:aws:logs:*:*:log-group:/aws/lambda/intern-*"
        }
    ]
}
```

The permissions in the policy are organized into statements based on the [resources and conditions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html) that they support.
- `ReadOnlyPermissions` – The Lambda console uses these permissions when you browse and view functions. List and account-level operations such as `ListFunctions` and `GetAccountSettings` don't support resource patterns, so they require `"Resource": "*"`.

  ```
              "Action": [
                  "lambda:GetAccountSettings",
                  "lambda:GetEventSourceMapping",
                  "lambda:ListEventSourceMappings",
                  "lambda:ListFunctions",
                  "iam:ListRoles"
              ],
              "Resource": "*"
  ```
- `ReadFunctionPermissions` – Read the configuration, concurrency, code signing configuration, and tags of functions. These operations act on a single function, so you can restrict them with a function ARN pattern (or a tag condition).

  ```
              "Action": [
                  "lambda:GetFunction",
                  "lambda:GetFunctionConfiguration",
                  "lambda:GetFunctionCodeSigningConfig",
                  "lambda:GetFunctionConcurrency",
                  "lambda:ListTags"
              ],
              "Resource": "arn:aws:lambda:*:*:function:intern-*"
  ```
- `DevelopFunctions` – Use any Lambda action that operates on functions prefixed with `intern-`, except `AddPermission` and `PutFunctionConcurrency`. `AddPermission` modifies the [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) on the function and can have security implications. `PutFunctionConcurrency` reserves scaling capacity for a function and can take capacity away from other functions.

  ```
              "NotAction": [
                  "lambda:AddPermission",
                  "lambda:PutFunctionConcurrency"
              ],
              "Resource": "arn:aws:lambda:*:*:function:intern-*"
  ```
- `DevelopEventSourceMappings` – Manage event source mappings on functions that are prefixed with `intern-`. These actions operate on event source mappings, but you can restrict them by function with a *condition*.

  ```
              "Action": [
                  "lambda:DeleteEventSourceMapping",
                  "lambda:UpdateEventSourceMapping",
                  "lambda:CreateEventSourceMapping"
              ],
              "Resource": "*",
              "Condition": {
                  "StringLike": {
                      "lambda:FunctionArn": "arn:aws:lambda:*:*:function:intern-*"
                  }
              }
  ```
- `PassExecutionRole` – View and pass only a role named `intern-lambda-execution-role`, which must be created and managed by a user with IAM permissions. `PassRole` is used when you assign an execution role to a function.

  ```
              "Action": [
                  "iam:ListRolePolicies",
                  "iam:ListAttachedRolePolicies",
                  "iam:GetRole",
                  "iam:GetRolePolicy",
                  "iam:PassRole",
                  "iam:SimulatePrincipalPolicy"
              ],
              "Resource": "arn:aws:iam::*:role/intern-lambda-execution-role"
  ```
- `ViewLogs` – Use CloudWatch Logs to view logs for functions that are prefixed with `intern-`.

  ```
              "Action": [
                  "logs:DescribeLogStreams",
                  "logs:GetLogEvents",
                  "logs:FilterLogEvents"
              ],
              "Resource": "arn:aws:logs:*:*:log-group:/aws/lambda/intern-*"
  ```

This policy allows a user to get started with Lambda, without putting other users' resources at risk. It doesn't allow a user to configure a function to be triggered by or call other AWS services, which requires broader IAM permissions. It also doesn't include permission to services that don't support limited-scope policies, like CloudWatch and X-Ray. Use the read-only policies for these services to give the user access to metrics and trace data.

When you configure triggers for your function, you need access to use the AWS service that invokes your function. For example, to configure an Amazon S3 trigger, you need permission to use the Amazon S3 actions that manage bucket notifications. Many of these permissions are included in the [AWSLambda\_FullAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambda_FullAccess.html) managed policy.

### Granting other AWS entities access to your Event Functions

To give other AWS accounts, organizations, and services permissions to access your Lambda resources, you have a few options:
- You can use [identity-based policies](https://docs.aws.amazon.com/lambda/latest/dg/access-control-identity-based.html) to grant other users access to your Lambda resources. Identity-based policies can apply to users directly, or to groups and roles that are associated with a user.
- You can use [resource-based policies](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) to give other accounts and AWS services permissions to access your Lambda resources. When a user tries to access a Lambda resource, Lambda considers both the user's identity-based policies and the resource's resource-based policy. When an AWS service such as Amazon Simple Storage Service (Amazon S3) calls your Lambda function, Lambda considers only the resource-based policy.
- You can use an [attribute-based access control (ABAC)](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control.html) model to control access to your Lambda functions. With ABAC, you can attach tags to a Lambda function, pass them in certain API requests, or attach them to the IAM principal making the request. Specify the same tags in the condition element of an IAM policy to control function access.

To help you fine-tune your permissions for least-privilege access, Lambda provides some additional conditions you can include in your policies. For more information, see [Fine-tuning the Resources and Conditions sections of policies](https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html).

### Identity-based IAM policies for Lambda

You can use identity-based policies in AWS Identity and Access Management (IAM) to grant users in your account access to Lambda. Identity-based policies can apply to users, user groups, or roles. You can also grant users in another account permission to assume a role in your account and access your Lambda resources.

Lambda provides AWS managed policies that grant access to Lambda API actions and, in some cases, access to other AWS services used to develop and manage Lambda resources. Lambda updates these managed policies as needed to ensure that your users have access to new features when they're released.
- [AWSLambda\_FullAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambda_FullAccess.html) – Grants full access to Lambda actions and other AWS services used to develop and maintain Lambda resources.
- [AWSLambda\_ReadOnlyAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambda_ReadOnlyAccess.html) – Grants read-only access to Lambda resources.
- [AWSLambdaRole](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambdaRole.html) – Grants permissions to invoke Event Functions.

AWS managed policies grant permission to API actions without restricting the Lambda functions or layers that a user can modify. For finer-grained control, you can create your own policies that limit the scope of a user's permissions. For information about granting layer access, see [Granting users access to a Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/permissions-user-layer.html).

**Topics**
- [Granting users access to an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/permissions-user-function.html)
- [Granting users access to a Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/permissions-user-layer.html)

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-user-function.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/permissions-user-function.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-granting-access.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/permissions-granting-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Granting other AWS entities access to your Event Functions" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/lambda/latest/dg/access-control-identity-based.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/access-control-identity-based.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Identity-based IAM policies for Lambda" (decision 2026-12-02).
- Adapted from the official docs: `ViewLogs` lists only read actions (`logs:DescribeLogStreams`, `logs:GetLogEvents`, `logs:FilterLogEvents`) instead of `logs:*`, which would also allow deleting log groups and changing retention. The official `ReadOnlyPermissions` statement is split into list/account-level actions (`"Resource": "*"`) and per-function read actions (restricted to `arn:aws:lambda:*:*:function:intern-*`, so code of other functions cannot be downloaded via `GetFunction`), because `GetFunction`, `GetFunctionConfiguration`, `GetFunctionCodeSigningConfig`, `GetFunctionConcurrency` and `ListTags` support function-level resources.
- The policy example uses `"Resource": "*"` as in the source; it is intentionally broad and must be narrowed to your own function or layer ARNs for real use.

## Related

- [permissions](./README.md)
- [lambda-intro-execution-role](./lambda-intro-execution-role.md)
- [permissions-executionrole-update](./permissions-executionrole-update.md)
- [permissions-managed-policies](./permissions-managed-policies.md)
- [permissions-source-function-arn](./permissions-source-function-arn.md)
- [permissions-user-layer](./permissions-user-layer.md)
- [access-control-resource-based](./access-control-resource-based.md)
- [permissions-function-services](./permissions-function-services.md)
- [permissions-function-organization](./permissions-function-organization.md)
- [permissions-function-cross-account](./permissions-function-cross-account.md)
- [permissions-layer-cross-account](./permissions-layer-cross-account.md)
- [attribute-based-access-control](./attribute-based-access-control.md)
- [attribute-based-access-control-example](./attribute-based-access-control-example.md)
- [lambda-api-permissions-ref](./lambda-api-permissions-ref.md)
