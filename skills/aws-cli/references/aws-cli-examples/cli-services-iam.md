---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-iam.html
---

# Using IAM in the AWS CLI

## Signature / Usage

You can access the features of AWS Identity and Access Management (IAM) using the AWS Command Line Interface (AWS CLI). To list the AWS CLI commands for IAM, use the following command.

```
aws iam help
```

This topic shows examples of AWS CLI commands that perform common tasks for IAM.

Before you run any commands, set your default credentials. For more information, see [Configuring settings for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html).

For more information on the IAM service, see the [AWS Identity and Access Management User Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html).

### Creating IAM users and groups

**To create a group and add a new user to it**

1. Use the [`create-group`](https://docs.aws.amazon.com/cli/latest/reference/iam/create-group.html) command to create the group.

   ```
   $ aws iam create-group --group-name {{MyIamGroup}}
   {
       "Group": {
           "GroupName": "MyIamGroup",
           "CreateDate": "2018-12-14T03:03:52.834Z",
           "GroupId": "AGPAJNUJ2W4IJVEXAMPLE",
           "Arn": "arn:aws:iam::123456789012:group/{{MyIamGroup}}",
           "Path": "/"
       }
   }
   ```

1. Use the [`create-user`](https://docs.aws.amazon.com/cli/latest/reference/iam/create-user.html) command to create the user.

   ```
   $ aws iam create-user --user-name {{MyUser}}
   {
       "User": {
           "UserName": "{{MyUser}}",
           "Path": "/",
           "CreateDate": "2018-12-14T03:13:02.581Z",
           "UserId": "AIDAJY2PE5XUZ4EXAMPLE",
           "Arn": "arn:aws:iam::123456789012:user/{{MyUser}}"
       }
   }
   ```

1. Use the [`add-user-to-group`](https://docs.aws.amazon.com/cli/latest/reference/iam/add-user-to-group.html) command to add the user to the group.

   ```
   $ aws iam add-user-to-group --user-name {{MyUser}} --group-name {{MyIamGroup}}
   ```

1. To verify that the `MyIamGroup` group contains the `MyUser`, use the [`get-group`](https://docs.aws.amazon.com/cli/latest/reference/iam/get-group.html) command.

   ```
   $ aws iam get-group --group-name {{MyIamGroup}}
   {
       "Group": {
           "GroupName": "{{MyIamGroup}}",
           "CreateDate": "2018-12-14T03:03:52Z",
           "GroupId": "AGPAJNUJ2W4IJVEXAMPLE",
           "Arn": "arn:aws:iam::123456789012:group/{{MyIamGroup}}",
           "Path": "/"
       },
       "Users": [
           {
               "UserName": "{{MyUser}}",
               "Path": "/",
               "CreateDate": "2018-12-14T03:13:02Z",
               "UserId": "AIDAJY2PE5XUZ4EXAMPLE",
               "Arn": "arn:aws:iam::123456789012:user/{{MyUser}}"
           }
       ],
       "IsTruncated": "false"
   }
   ```

### Attaching an IAM managed policy to a user

The policy in this example provides the user with "Power User Access".

**To attach an IAM managed policy to a user**

Adapted (not in the official docs): the policy ARN variable is double-quoted in `echo` and `attach-user-policy`.

1. Determine the Amazon Resource Name (ARN) of the policy to attach. The following command uses `list-policies` to find the ARN of the policy with the name `PowerUserAccess`. It then stores that ARN in an environment variable.

   ```
   $ export {{POLICYARN}}=$(aws iam list-policies --query 'Policies[?PolicyName==`PowerUserAccess`].{ARN:Arn}' --output text)
   $ echo "${{POLICYARN}}"
   arn:aws:iam::aws:policy/PowerUserAccess
   ```

1. To attach the policy, use the [`attach-user-policy`](https://docs.aws.amazon.com/cli/latest/reference/iam/attach-user-policy.html) command, and reference the environment variable that holds the policy ARN.

   ```
   $ aws iam attach-user-policy --user-name {{MyUser}} --policy-arn "${{POLICYARN}}"
   ```

1. Verify that the policy is attached to the user by running the [`list-attached-user-policies`](https://docs.aws.amazon.com/cli/latest/reference/iam/list-attached-user-policies.html) command.

   ```
   $ aws iam list-attached-user-policies --user-name {{MyUser}}
   {
       "AttachedPolicies": [
           {
               "PolicyName": "PowerUserAccess",
               "PolicyArn": "arn:aws:iam::aws:policy/PowerUserAccess"
           }
       ]
   }
   ```

For more information, see [Access Management Resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-additional-resources.html). This topic provides links to an overview of permissions and policies, and links to examples of policies for accessing Amazon S3, Amazon EC2, and other services.

### Setting an initial password for an IAM user

The following command uses [`create-login-profile`](https://docs.aws.amazon.com/cli/latest/reference/iam/create-login-profile.html) to set an initial password on the specified user. When the user signs in for the first time, the user is required to change the password to something that only the user knows.

```
$ aws iam create-login-profile --user-name {{MyUser}} --password {{My!User1Login8P@ssword}} --password-reset-required
{
    "LoginProfile": {
        "UserName": "{{MyUser}}",
        "CreateDate": "2018-12-14T17:27:18Z",
        "PasswordResetRequired": true
    }
}
```

You can use the `update-login-profile` command to *change* the password for a user.

```
$ aws iam update-login-profile --user-name {{MyUser}} --password {{My!User1ADifferentP@ssword}}
```

### Creating an access key for an IAM user

You can use the [`create-access-key`](https://docs.aws.amazon.com/cli/latest/reference/iam/create-access-key.html) command to create an access key for a user. An access key is a set of security credentials that consists of an access key ID and a secret key. 

A user can create only two access keys at one time. If you try to create a third set, the command returns a `LimitExceeded` error.

```
$ aws iam create-access-key --user-name {{MyUser}}
{
    "AccessKey": {
        "UserName": "{{MyUser}}",
        "AccessKeyId": "AKIAIOSFODNN7EXAMPLE",
        "Status": "Active",
        "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
        "CreateDate": "2018-12-14T17:34:16Z"
    }
}
```

Use the [`delete-access-key`](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-access-key.html) command to delete an access key for a user. Specify which access key to delete by using the access key ID.

```
$ aws iam delete-access-key --user-name {{MyUser}} --access-key-id AKIAIOSFODNN7EXAMPLE
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-iam.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-services-iam.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- Mechanical change: the introductory video (an image link in a table) is omitted.
- Corrected from the official docs: a stray trailing `~` after the `export` command in the source is removed.
- Adapted from the official docs: the policy ARN variable is double-quoted when passed to `echo` and `attach-user-policy`.
- The `PowerUserAccess` policy in the source is an intentionally broad managed policy used as an example; in real use attach the narrowest policy that fits the task.
- `aws iam delete-access-key` permanently deletes the access key. `AKIAIOSFODNN7EXAMPLE`, and `wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY` are AWS's documented placeholder values, not real credentials; never store real keys in files or commit them.
- IAM itself (users, roles, policies) is covered by the aws-iam skill; this page shows only the CLI commands.
- The commands in this page are examples run against your own AWS account and incur the usual charges. Resource names, IDs, and ARNs in the examples are placeholders; replace them with your own values and run the commands only in an account and Region where changes are acceptable.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [aws-cli-examples](./README.md)
- [Using Amazon Glacier in the AWS CLI](./cli-services-glacier.md)
- [Using high-level (s3) commands in the AWS CLI](./cli-services-s3-commands.md)
