---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html
---

# Defining Lambda Event Function permissions with an execution role

## Signature / Usage

A Lambda Event Function's execution role is an AWS Identity and Access Management (IAM) role that grants the function permission to access AWS services and resources. For example, you might create an execution role that has permission to send logs to Amazon CloudWatch and upload trace data to AWS X-Ray. This page provides information on how to create, view, and manage a Lambda function's execution role.

Lambda automatically assumes your execution role when you invoke your function. You should avoid manually calling `sts:AssumeRole` to assume the execution role in your function code. If your use case requires that the role assumes itself, you must include the role itself as a trusted principal in your role's trust policy. For more information on how to modify a role trust policy, see [Modifying a role trust policy (console)](https://docs.aws.amazon.com/IAM/latest/UserGuide/roles-managingrole-editing-console.html#roles-managingrole_edit-trust-policy) in the IAM User Guide.

In order for Lambda to properly assume your execution role, the role's [trust policy](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html#permissions-executionrole-api) must specify the Lambda service principal (`lambda.amazonaws.com`) as a trusted service.

**Topics**
- [Creating an execution role in the IAM console](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html#permissions-executionrole-console)
- [Creating and managing roles with the AWS CLI](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html#permissions-executionrole-api)
- [Grant least privilege access to your Lambda execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html#permissions-executionrole-least-privilege)
- [Viewing and updating permissions in the execution role](https://docs.aws.amazon.com/lambda/latest/dg/permissions-executionrole-update.html)
- [Working with AWS managed policies in the execution role](https://docs.aws.amazon.com/lambda/latest/dg/permissions-managed-policies.html)
- [Using source function ARN to control function access behavior](https://docs.aws.amazon.com/lambda/latest/dg/permissions-source-function-arn.html)

### Creating an execution role in the IAM console

By default, Lambda creates an execution role with minimal permissions when you [create a function in the Lambda console](https://docs.aws.amazon.com/lambda/latest/dg/getting-started.html#getting-started-create-function). Specifically, this execution role includes the [`AWSLambdaBasicExecutionRole` managed policy](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambdaBasicExecutionRole.html), which gives your function basic permissions to log events to Amazon CloudWatch Logs. You can select **Create default role** in the **Permissions** section.

You can choose an existing role by selecting **Use another role** in the **Permissions** section. If your Lambda function needs additional permissions to perform tasks such as updating entries in an Amazon DynamoDB database in response to events, you can create a custom execution role with the necessary permissions. To do this, select **Use another role** in the **Permissions** section, which opens a drawer where you can customize your permissions.

> [!NOTE]
> If role manager is enabled in your account, the Lambda console attaches an execution role for you. To customize permissions, create your function, and then edit the function's permissions to select a different role or customize the attached role. For more information, see [Create roles automatically with role manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager.html) in the IAM User Guide.

**To configure an execution role from Console**

1. Enter a **role name** in the Role details section.

1. In the **Policy** section, select **Use existing policy**.

1. Select the AWS managed policies that you want to attach to your role. For example, if your function needs to read from DynamoDB streams, select the **AWSLambdaDynamoDBExecutionRole** managed policy.

1. Choose **Create role**.

Alternatively, when you [create a function in the Lambda console](https://docs.aws.amazon.com/lambda/latest/dg/getting-started.html#getting-started-create-function), you can attach any execution role that you previously created to the function. If you want to attach a new execution role to an existing function, follow the steps in [Updating a function's execution role](https://docs.aws.amazon.com/lambda/latest/dg/permissions-executionrole-update.html).

### Creating and managing roles with the AWS CLI

To create an execution role with the AWS Command Line Interface (AWS CLI), use the **create-role** command. When using this command, you can specify the trust policy inline. A role's trust policy gives the specified principals permission to assume the role. In the following example, you grant the Lambda service principal permission to assume your role. Note that requirements for escaping quotes in the JSON string might vary depending on your shell.

```
aws iam create-role \
  --role-name lambda-ex \
  --assume-role-policy-document '{"Version": "2012-10-17","Statement": [{ "Effect": "Allow", "Principal": {"Service": "lambda.amazonaws.com"}, "Action": "sts:AssumeRole"}]}'
```

You can also define the trust policy for the role using a separate JSON file. In the following example, `trust-policy.json` is a file in the current directory.

**Example trust-policy.json**

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Service": "lambda.amazonaws.com"
      },
      "Action": "sts:AssumeRole"
    }
  ]
}
```

```
aws iam create-role \
  --role-name lambda-ex \
  --assume-role-policy-document file://trust-policy.json
```

To add permissions to the role, use the **attach-role-policy** command. The following command adds the `AWSLambdaBasicExecutionRole` managed policy to the `lambda-ex` execution role.

```
aws iam attach-role-policy --role-name lambda-ex --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
```

After you create your execution role, attach it to your function. When you [create a function in the Lambda console](https://docs.aws.amazon.com/lambda/latest/dg/getting-started.html#getting-started-create-function), you can attach any execution role that you previously created to the function. If you want to attach a new execution role to an existing function, follow the steps in [Updating a function's execution role](https://docs.aws.amazon.com/lambda/latest/dg/permissions-executionrole-update.html#update-execution-role).

### Grant least privilege access to your Lambda execution role

When you first create an IAM role for your Lambda function during the development phase, you might sometimes grant permissions beyond what is required. Before publishing your function in the production environment, as a best practice, adjust the policy to include only the required permissions. For more information, see [Apply least-privilege permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#grant-least-privilege) in the IAM User Guide.

Use IAM Access Analyzer to help identify the required permissions for the IAM execution role policy. IAM Access Analyzer reviews your AWS CloudTrail logs over the date range that you specify and generates a policy template with only the permissions that the function used during that time. You can use the template to create a managed policy with fine-grained permissions, and then attach it to the IAM role. That way, you grant only the permissions that the role needs to interact with AWS resources for your specific use case.

For more information, see [Generate policies based on access activity](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_generate-policy.html) in the IAM User Guide.

### Managing permissions in AWS Lambda

You can use AWS Identity and Access Management (IAM) to manage permissions in AWS Lambda. There are two main categories of permissions that you need to consider when working with Lambda Event Functions:
- Permissions that your Lambda functions need to perform API actions and access other AWS resources
- Permissions that other AWS users and entities need to access your Lambda functions. For more information, see [Granting other AWS entities access to your Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/permissions-granting-access.html).

Lambda functions often need to access other AWS resources, and perform various API operations on those resources. For example, you might have a Lambda function that responds to an event by updating entries in an Amazon DynamoDB database. In this case, your function needs permissions to access the database, as well as permissions to put or update items in that database.

You define the permissions that your Lambda function needs in a special IAM role called an [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html). In this role, you can attach a policy that defines every permission your function needs to access other AWS resources, and read from event sources. Every Lambda function must have an execution role. At a minimum, your execution role must have access to Amazon CloudWatch because Lambda functions log to CloudWatch Logs by default. You can attach the [`AWSLambdaBasicExecutionRole` managed policy](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambdaBasicExecutionRole.html) to your execution role to satisfy this requirement.

To give other AWS accounts, organizations, and services permissions to access your Lambda resources, you have a few options:
- You can use [identity-based policies](https://docs.aws.amazon.com/lambda/latest/dg/access-control-identity-based.html) to grant other users access to your Lambda resources. Identity-based policies can apply to users directly, or to groups and roles that are associated with a user.
- You can use [resource-based policies](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) to give other accounts and AWS services permissions to access your Lambda resources. When a user tries to access a Lambda resource, Lambda considers both the user's identity-based policies and the resource's resource-based policy. When an AWS service such as Amazon Simple Storage Service (Amazon S3) calls your Lambda function, Lambda considers only the resource-based policy.
- You can use an [attribute-based access control (ABAC)](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control.html) model to control access to your Lambda functions. With ABAC, you can attach tags to a Lambda function, pass them in certain API requests, or attach them to the IAM principal making the request. Specify the same tags in the condition element of an IAM policy to control function access.

In AWS, it's a best practice to grant only the permissions required to perform a task ([least-privilege permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#grant-least-privilege)). To implement this in Lambda, we recommend starting with an [AWS managed policy](https://docs.aws.amazon.com/lambda/latest/dg/permissions-managed-policies.html). You can use these managed policies as-is, or as a starting point for writing your own more restrictive policies.

To help you fine-tune your permissions for least-privilege access, Lambda provides some additional conditions you can include in your policies. For more information, see [Fine-tuning the Resources and Conditions sections of policies](https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html).

For more information about IAM, see the *[IAM User Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)*.

## Notes

- Corrected from the official docs: the source says "access DynamoDB"; the AWS Managed Policy Reference for AWSLambdaDynamoDBExecutionRole (https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambdaDynamoDBExecutionRole.html, retrieved 2026-12-07) describes the policy as "Provides list and read access to DynamoDB streams and write permissions to CloudWatch logs." and its actions are `dynamodb:DescribeStream`, `dynamodb:GetRecords`, `dynamodb:GetShardIterator`, `dynamodb:ListStreams` and CloudWatch Logs writes only.
- Corrected from the official docs: the source says "attach-policy-to-role"; the command shown on the same page is `aws iam attach-role-policy`, and the AWS CLI Command Reference (https://docs.aws.amazon.com/cli/latest/reference/iam/attach-role-policy.html, retrieved 2026-12-07) documents the command as `attach-role-policy`.
- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-permissions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-permissions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Managing permissions in AWS Lambda" (decision 2026-12-02).

## Related

- [permissions](./README.md)
- [permissions-executionrole-update](./permissions-executionrole-update.md)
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
