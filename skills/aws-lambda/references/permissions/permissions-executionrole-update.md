---
source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-executionrole-update.html
---

# Viewing and updating permissions in the execution role

## Signature / Usage

This topic covers how you can view and update your function's [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

**Topics**
- [Viewing a function's execution role](https://docs.aws.amazon.com/lambda/latest/dg/permissions-executionrole-update.html#view-execution-role)
- [Updating a function's execution role](https://docs.aws.amazon.com/lambda/latest/dg/permissions-executionrole-update.html#update-execution-role)

### Viewing a function's execution role

To view a function's execution role, use the Lambda console.

**To view a function's execution role (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of a function.

1. Choose **Configuration**, and then choose **Permissions**.

1. Under **Execution role**, you can view the role that's currently being used as the function's execution role. For convenience, you can view all the resources and actions that the function can access under the **Resource summary** section. You can also choose a service from the dropdown list to see all permissions related to that service.

### Updating a function's execution role

You can add or remove permissions from a function's execution role at any time, or configure your function to use a different role. If your function needs access to any other services or resources, you must add the necessary permissions to the execution role.

When you add permissions to your function, perform a trivial update to its code or configuration as well. This forces running instances of your function, which have outdated credentials, to stop and be replaced.

To update a function's execution role, you can use the Lambda console.

**To update a function's execution role (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of a function.

1. Choose **Configuration**, and then choose **Permissions**.

1. Under **Execution role**, choose **Edit**.

1. If you want to update your function to use a different role as the execution role, choose the new role in the dropdown menu under **Existing role**.

> [!NOTE]
> If you want to update the permissions within an existing execution role, you can only do so in the AWS Identity and Access Management (IAM) console.

   If you want to create a new role to use as the execution role, choose **Create a new role from AWS policy templates** under **Execution role**. Then, enter a name for your new role under **Role name**, and specify any policies you want to attach to the new role under **Policy templates**.

1. Choose **Save**.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html

```
aws iam create-role \
  --role-name lambda-ex \
  --assume-role-policy-document '{"Version": "2012-10-17","Statement": [{ "Effect": "Allow", "Principal": {"Service": "lambda.amazonaws.com"}, "Action": "sts:AssumeRole"}]}'
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-executionrole-update.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/permissions-executionrole-update.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html (retrieved 2026-12-02): an `aws iam create-role` command that creates an execution role from the CLI, the role this page updates.

## Related

- [permissions](./README.md)
- [lambda-intro-execution-role](./lambda-intro-execution-role.md)
- [permissions-managed-policies](./permissions-managed-policies.md)
- [permissions-source-function-arn](./permissions-source-function-arn.md)
- [permissions-user-function](./permissions-user-function.md)
- [permissions-user-layer](./permissions-user-layer.md)
- [access-control-resource-based](./access-control-resource-based.md)
- [permissions-function-services](./permissions-function-services.md)
- [permissions-function-organization](./permissions-function-organization.md)
- [permissions-function-cross-account](./permissions-function-cross-account.md)
- [permissions-layer-cross-account](./permissions-layer-cross-account.md)
- [attribute-based-access-control](./attribute-based-access-control.md)
- [attribute-based-access-control-example](./attribute-based-access-control-example.md)
- [lambda-api-permissions-ref](./lambda-api-permissions-ref.md)
