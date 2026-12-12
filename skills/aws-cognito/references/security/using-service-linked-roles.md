---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/using-service-linked-roles.html
---

# Using service-linked roles for Amazon Cognito

## Signature / Usage

Amazon Cognito uses AWS Identity and Access Management (IAM)[ service-linked roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html#iam-term-service-linked-role). A service-linked role is a unique type of IAM role with a trust policy that permits an AWS service to assume the role. Service-linked roles are predefined by Amazon Cognito and include all the permissions that the service requires to call other AWS services on your behalf. 

A service-linked role makes setting up Amazon Cognito easier because you don’t have to manually add the necessary permissions. Amazon Cognito defines the permissions of its service-linked roles, and unless defined otherwise, only Amazon Cognito can assume its roles. The defined permissions include the trust policy and the permissions policy, and that permissions policy cannot be attached to any other IAM entity.

You can delete a service-linked role only after first deleting their related resources. This protects your Amazon Cognito resources because you can't inadvertently remove permission to access the resources.

For information about other services that support service-linked roles, see [AWS Services That Work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html) and look for the services that have **Yes **in the **Service-Linked Role** column. Choose a **Yes** with a link to view the service-linked role documentation for that service.

### Service-linked role permissions for Amazon Cognito

Amazon Cognito uses the following service-linked roles:
- ** AWSServiceRoleForAmazonCognitoIdpEmailService** – Allows Amazon Cognito user pools service to use your Amazon SES identities for sending email.
- ** AWSServiceRoleForAmazonCognitoIdp** – Allows Amazon Cognito user pools to publish events and configure endpoints for your Amazon Pinpoint projects, and to manage the app client secrets that Amazon Cognito stores for you in AWS Secrets Manager.

**AWSServiceRoleForAmazonCognitoIdpEmailService**

The `AWSServiceRoleForAmazonCognitoIdpEmailService` service-linked role trusts the following services to assume the role:
- `email.cognito-idp.amazonaws.com`

The role permissions policy allows Amazon Cognito to complete the following actions on the specified resources:

**Allowed Actions for AWSServiceRoleForAmazonCognitoIdpEmailService:**
- Action: `ses:SendEmail` and `ses:SendRawEmail`
- Resource: `*`

The policy denies Amazon Cognito the ability to complete the following actions on the specified resources:

**Denied Actions**
- Action: `ses:List*`
- Resource: `*`

With these permissions, Amazon Cognito can use your verified email addresses in Amazon SES only to email your users. Amazon Cognito emails your users when they perform certain actions in the client app for a user pool, such as signing up or resetting a password.

You must configure permissions to allow an IAM entity (such as a user, group, or role) to create, edit, or delete a service-linked role. For more information, see [Service-linked role permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/using-service-linked-roles.html#service-linked-role-permissions) in the *IAM User Guide*.

**AWSServiceRoleForAmazonCognitoIdp**

The AWSServiceRoleForAmazonCognitoIdp service-linked role trusts the following services to assume the role:
- `cognito-idp.amazonaws.com`

The role permissions policy is the AWS managed policy `AmazonCognitoIdpServiceRolePolicy`. To view the policy document, see [AmazonCognitoIdpServiceRolePolicy](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonCognitoIdpServiceRolePolicy.html) in the *AWS Managed Policy Reference Guide*. For changes to this policy, see [Amazon Cognito updates to AWS managed policies](https://docs.aws.amazon.com/cognito/latest/developerguide/security-iam-awsmanpol.html#security-iam-awsmanpol-updates).

With this policy, Amazon Cognito can complete the following actions on the specified resources:

**Allowed Actions for AWSServiceRoleForAmazonCognitoIdp**
- Action: `cognito-idp:Describe*`

  Resource: `*`
- Action: `secretsmanager:DeleteSecret`, `secretsmanager:RestoreSecret`, `secretsmanager:DescribeSecret`, `secretsmanager:PutSecretValue`, `secretsmanager:UpdateSecretVersionStage`, `secretsmanager:RotateSecret`, `secretsmanager:ReplicateSecretToRegions`, and `secretsmanager:RemoveRegionsFromReplication`

  Resource: Secrets in the same AWS account as the role. The secret name must begin with `cognito-idp!`, and the secret must have the `aws:secretsmanager:owningService` tag with the value `cognito-idp`.

With these permissions, Amazon Cognito can do the following:
- Call `Describe` Amazon Cognito API operations for you.
- Manage the app client secrets that Amazon Cognito stores for you in AWS Secrets Manager.

Amazon Cognito uses the Secrets Manager permissions to rotate the secrets and set their rotation schedule. It also uses them to replicate the secrets to the Regions of your replica user pools. When Amazon Cognito deletes or restores a user pool, it uses them to delete or restore the secrets of the user pool's app clients.

These permissions don't apply to other secrets in your account. For more information, see [Managing app client secrets with AWS Secrets Manager](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html#user-pool-settings-client-apps-asm-managed-secrets).

> [!NOTE]
> When you integrate Amazon Cognito with Amazon Pinpoint using `createUserPoolClient` and `updateUserPoolClient`, resource permissions are added to the SLR as an inline policy. The inline policy provides `mobiletargeting:UpdateEndpoint` and `mobiletargeting:PutEvents` permissions. These permissions allow Amazon Cognito to publish events and configure endpoints for Pinpoint projects you integrate with Cognito.

### Creating a service-linked role for Amazon Cognito

You don't need to manually create a service-linked role. When you configure a user pool to use your Amazon SES configuration to handle email delivery in the AWS Management Console, the AWS CLI, or the Amazon Cognito API, Amazon Cognito creates the service-linked role for you. 

If you delete this service-linked role, and then need to create it again, you can use the same process to recreate the role in your account. When you configure a user pool to use your Amazon SES configuration to handle email delivery, Amazon Cognito creates the service-linked role for you again. 

Before Amazon Cognito can create this role, the IAM permissions that you use to set up your user pool must include the `iam:CreateServiceLinkedRole` action. For more information about updating permissions in IAM, see [Changing Permissions for an IAM User](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_change-permissions.html) in the *IAM User Guide*.

### Editing a service-linked role for Amazon Cognito

 You can't edit the AmazonCognitoIdp or AmazonCognitoIdpEmailService service-linked roles in AWS Identity and Access Management. After you create a service-linked role, you can't change the name of the role because various entities might reference the role. However, you can edit the description of the role using IAM. For more information, see [Editing a service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/using-service-linked-roles.html#edit-service-linked-role) in the *IAM User Guide*.

### Deleting a service-linked role for Amazon Cognito

If you no longer need to use a feature or service that requires a service-linked role, we recommend that you delete that role. If you delete the role, you only retain entities that Amazon Cognito actively monitors or maintains. Before you can delete AmazonCognitoIdp or AmazonCognitoIdpEmailService service-linked roles, you must do one of the following for each user pool that uses the role:
- Delete the user pool.
- Update the email settings in the user pool to use the default email functionality. The default setting doesn't use the service-linked role.

Remember to perform the action in each AWS Region with a user pool that uses the role.

> [!NOTE]
> If the Amazon Cognito service is using the role when you try to delete the resources, then the deletion might fail. If that happens, wait for a few minutes and try the operation again.

**To update an Amazon Cognito user pool to use the default email functionality**

1. Sign in to the AWS Management Console and open the Amazon Cognito console at [https://console.aws.amazon.com/cognito](https://console.aws.amazon.com/cognito).

1. Choose **Manage User Pools**.

1. On the **Your User Pools** page, choose the user pool that you want to update.

1. In the navigation menu on the left, choose **Message customizations**.

1. Under **Do you want to send emails through your Amazon SES Configuration?**, choose **No - Use Cognito (Default)**.

1. When you finish setting your email account options, choose **Save changes**.

### Supported Regions for Amazon Cognito service-linked roles

Amazon Cognito supports service-linked roles in all AWS Regions where the service is available. For more information, see [AWS Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#cognito_identity_region).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "Allow administrators to manage the key",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:{{aws}}:iam::{{111122223333}}:root"
            },
            "Action": "kms:*",
            "Resource": "*"
        },
        {
            "Sid": "AllowCognitoToUseKeyForManagedClientSecret",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:{{aws}}:iam::{{111122223333}}:role/aws-service-role/cognito-idp.amazonaws.com/AWSServiceRoleForAmazonCognitoIdp"
            },
            "Action": [
                "kms:Decrypt",
                "kms:GenerateDataKey",
                "kms:DescribeKey"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "kms:ViaService": "secretsmanager.{{us-east-1}}.amazonaws.com"
                },
                "StringLike": {
                    "kms:EncryptionContext:SecretARN": "arn:{{aws}}:secretsmanager:{{us-east-1}}:{{111122223333}}:secret:cognito-idp!*"
                }
            }
        },
        {
            "Sid": "AllowApplicationToDecryptManagedClientSecret",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:{{aws}}:iam::{{111122223333}}:role/{{MyApplicationRole}}"
            },
            "Action": [
                "kms:Decrypt"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "kms:ViaService": "secretsmanager.{{us-east-1}}.amazonaws.com"
                },
                "StringLike": {
                    "kms:EncryptionContext:SecretARN": "arn:{{aws}}:secretsmanager:{{us-east-1}}:{{111122223333}}:secret:cognito-idp!*"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/using-service-linked-roles.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/using-service-linked-roles.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html (retrieved 2026-12-11): the source page has no code, so the KMS key policy statement that names the service-linked role `AWSServiceRoleForAmazonCognitoIdp`, which this page describes as the role that manages app client secrets in AWS Secrets Manager, is borrowed.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; list markers `+` are written as `-`; the wording is unchanged.
- Omitted: the console procedure **To delete an Amazon Cognito user pool** and the block **To manually delete the service-linked role using IAM** of "Deleting a service-linked role for Amazon Cognito", because they permanently delete a user pool and a role; the sentences that precede them are kept.
- Distinction: this page describes how Amazon Cognito uses IAM. For IAM roles and policies and AWS STS see the `aws-iam` skill.

## Related

- [README](./README.md)
- [Identity and access management for Amazon Cognito](./security-iam.md)
- [AWS managed policies for Amazon Cognito](./security-iam-awsmanpol.md)
- [How Amazon Cognito works with IAM](./security-iam-service-with-iam.md)

<!-- markdownlint-disable-file MD037 MD039 -->
