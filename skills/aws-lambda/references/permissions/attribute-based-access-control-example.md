---
source: https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html
---

# Secure your functions by tag

## Signature / Usage

The following steps demonstrate one way to set up permissions for functions using ABAC. In this example scenario, you'll create four IAM permissions policies. Then, you'll attach these policies to a new IAM role. Finally, you'll create an IAM user and give that user permission to assume the new role.

**Topics**
- [Prerequisites](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#abac-prerequisites)
- [Step 1: Require tags on new functions](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#require-tag-on-create)
- [Step 2: Allow actions based on tags attached to an Event Function and IAM principal](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#restrict-actions-function-tags)
- [Step 3: Grant list permissions](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#abac-list-permissions)
- [Step 4: Grant IAM permissions](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#abac-iam-permissions)
- [Step 5: Create the IAM role](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#abac-create-role)
- [Step 6: Create the IAM user](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#abac-create-user)
- [Step 7: Test the permissions](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#abac-test)
- [Step 8: Clean up your resources](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#abac-clean-up)

### Prerequisites

Make sure that you have a [Lambda execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html). You'll use this role when you grant IAM permissions and when you create an Event Function.

### Step 1: Require tags on new functions

When using ABAC with Lambda, it's a best practice to require that all functions have tags. This helps ensure that your ABAC permissions policies work as expected.

[Create an IAM policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-console.html#access_policies_create-json-editor) similar to the following example. This policy uses the [aws:RequestTag/tag-key](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-requesttag), [aws:ResourceTag/tag-key](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-resourcetag), and [aws:TagKeys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-tagkeys) condition keys to require that new functions and the IAM principal creating the functions both have the `project` tag. The `ForAllValues` modifier ensures that `project` is the only allowed tag. If you don't include the `ForAllValues` modifier, users can add other tags to the function as long as they also pass `project`.

**Example – Require tags on new functions**

```json
{
    "Version":"2012-10-17",
    "Statement": {
      "Effect": "Allow",
      "Action": [
        "lambda:CreateFunction",
        "lambda:TagResource"
      ],
      "Resource": "arn:aws:lambda:*:*:function:*",
      "Condition": {
        "StringEquals": {
          "aws:RequestTag/{{project}}": "${aws:PrincipalTag/{{project}}}",
          "aws:ResourceTag/{{project}}": "${aws:PrincipalTag/{{project}}}"
        },
        "ForAllValues:StringEquals": {
          "aws:TagKeys": "{{project}}"
        }
      }
    }
  }
```

### Step 2: Allow actions based on tags attached to an Event Function and IAM principal

Create a second IAM policy using the [aws:ResourceTag/tag-key](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-resourcetag) condition key to require the principal's tag to match the tag that's attached to the function. The following example policy allows principals with the `project` tag to invoke functions with the `project` tag. The condition compares only the value of the `project` tag; additional tags on the function do not by themselves cause a denial.

**Example – Require matching tags on function and IAM principal**

```json
{
    "Version":"2012-10-17",
    "Statement": [
      {
        "Effect": "Allow",
        "Action": [
          "lambda:InvokeFunction",
          "lambda:GetFunction"
        ],
        "Resource": "arn:aws:lambda:*:*:function:*",
        "Condition": {
          "StringEquals": {
            "aws:ResourceTag/{{project}}": "${aws:PrincipalTag/{{project}}}"
          }
        }
      }
    ]
  }
```

### Step 3: Grant list permissions

Create a policy that allows the principal to list Lambda functions and IAM roles. This allows the principal to see all Lambda functions and IAM roles on the console and when calling the API actions.

**Example – Grant Lambda and IAM list permissions**

```json
{
    "Version":"2012-10-17",
    "Statement": [
      {
        "Sid": "AllResourcesLambdaNoTags",
        "Effect": "Allow",
        "Action": [
          "lambda:GetAccountSettings",
          "lambda:ListFunctions",
          "iam:ListRoles"
        ],
        "Resource": "*"
      }
    ]
  }
```

### Step 4: Grant IAM permissions

Create a policy that allows **iam:PassRole**. This permission is required when you assign an execution role to a function. In the following example policy, replace the example ARN with the ARN of your Lambda execution role.

> [!NOTE]
> Do not use the `ResourceTag` condition key in a policy with the `iam:PassRole` action. You cannot use the tag on an IAM role to control access to who can pass that role. For more information about permissions required to pass a role to a service, see [Granting a user permissions to pass a role to an AWS service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html).

**Example – Grant permission to pass the execution role**

```json
{
    "Version":"2012-10-17",
    "Statement": [
      {
        "Sid": "VisualEditor0",
        "Effect": "Allow",
        "Action": [
          "iam:PassRole"
        ],
        "Resource": "{{arn:aws:iam::{{111122223333}}:role/lambda-ex}}"
      }
    ]
  }
```

### Step 5: Create the IAM role

It's a best practice to [use roles to delegate permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#delegate-using-roles). [Create an IAM role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user.html#roles-creatingrole-user-console) called `abac-project-role`:
- On **Step 1: Select trusted entity**: Choose **AWS account** and then choose **This account**.
- On **Step 2: Add permissions**: Attach the four IAM policies that you created in the previous steps.
- On **Step 3: Name, review, and create**: Choose **Add tag**. For **Key**, enter `project`. Don't enter a **Value**.

### Step 6: Create the IAM user

[Create an IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html#id_users_create_console) called `abac-test-user`. In the **Set permissions** section, choose **Attach existing policies directly** and then choose **Create policy**. Enter the following policy definition. Replace {{111122223333}} with your [AWS account ID](https://docs.aws.amazon.com/general/latest/gr/acct-identifiers.html#FindingYourAccountIdentifiers). This policy allows `abac-test-user` to assume `abac-project-role`.

**Example – Allow IAM user to assume ABAC role**

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": {
      "Effect": "Allow",
      "Action": "sts:AssumeRole",
      "Resource": "arn:aws:iam::{{111122223333}}:role/{{abac-project-role}}"
    }
  }
```

### Step 7: Test the permissions

1. Sign in to the AWS console as `abac-test-user`. For more information, see [Sign in as an IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/console.html#user-sign-in-page).

1. Switch to the `abac-project-role` role. For more information, see [Switching to a role (console)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-console.html).

1. [Create a Lambda function](https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html#using-tags-with-the-console):
   - Under **Permissions**, choose **Change default execution role**, and then for **Execution role**, choose **Use an existing role**. Choose the same execution role that you used in [Step 4: Grant IAM permissions](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#abac-iam-permissions).
   - Under **Advanced settings**, choose **Enable tags** and then choose **Add new tag**. For **Key**, enter `project`. Don't enter a **Value**.

1. [Test the function](https://docs.aws.amazon.com/lambda/latest/dg/testing-functions.html).

1. Create a second Lambda function and add a different tag, such as `environment`. This operation should fail because the ABAC policy that you created in [Step 1: Require tags on new functions](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#require-tag-on-create) only allows the principal to create functions with the `project` tag.

1. Create a third function without tags. This operation should fail because the ABAC policy that you created in [Step 1: Require tags on new functions](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#require-tag-on-create) doesn't allow the principal to create functions without tags.

With this authorization strategy, you can control access without creating new policies for each new user. To grant access to new users, simply give them permission to assume the role that corresponds to their assigned project.

### Step 8: Clean up your resources

**To delete the IAM role**

1. Open the [Roles page](https://console.aws.amazon.com/iam/home#/roles) of the IAM console.

1. Select the role that you created in [step 5](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#abac-create-role).

1. Choose **Delete**.

1. To confirm deletion, enter the role name in the text input field.

1. Choose **Delete**.

**To delete the IAM user**

1. Open the [Users page](https://console.aws.amazon.com/iam/home#/users) of the IAM console.

1. Select the IAM user that you created in [step 6](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html#abac-create-user).

1. Choose **Delete**.

1. To confirm deletion, enter the user name in the text input field.

1. Choose **Delete user**.

**To delete the Lambda Event Function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Select the Event Function that you created.

1. Choose **Actions**, **Delete**.

1. Type **confirm** in the text input field and choose **Delete**.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Corrected from the official docs: the Step 2 sentence "If a function has any other tags, the action is denied" is replaced, because the policy compares only the `project` tag value and additional tags are not a deny condition.
- Only the Step 3 policy (`AllResourcesLambdaNoTags`: `lambda:GetAccountSettings`, `lambda:ListFunctions`, `iam:ListRoles`, no tag condition) uses `"Resource": "*"`, as in the source; the Step 1 and Step 2 policies use `arn:aws:lambda:*:*:function:*` with tag conditions. Narrow these to your own ARNs for real use.

## Related

- [permissions](./README.md)
- [lambda-intro-execution-role](./lambda-intro-execution-role.md)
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
- [lambda-api-permissions-ref](./lambda-api-permissions-ref.md)
