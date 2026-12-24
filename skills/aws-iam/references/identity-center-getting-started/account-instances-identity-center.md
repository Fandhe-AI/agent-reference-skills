---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html
---

# Account instances of IAM Identity Center

## Signature / Usage

 With an account instance of IAM Identity Center, you can deploy supported AWS managed applications and OIDC-based customer managed applications. Account instances support isolated deployments of applications in a single AWS account, leveraging IAM Identity Center workforce identity and access portal features. 

Account instances are bound to a single AWS account and are used only to manage user and group access for supported applications in the same account and AWS Region. You are limited to one account instance per AWS account. You can create an account instance from either of the following: a member account in AWS Organizations or a standalone AWS account that isn't managed by AWS Organizations.

For instructions on enabling an account instance of IAM Identity Center, see [To enable an instance of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html#to-enable-identity-center-instance) and choose the **Account** tab.

### When to use an account instance

In most cases, an [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) is recommended. Use account instances only if one of the following scenarios applies:
- You want to run a temporary trial of a supported AWS managed application to determine if the application suits your business needs.
- You don’t have plans to adopt IAM Identity Center across your organization, but you want to support one or more AWS managed applications.
- You have an organization instance of IAM Identity Center, but you want to deploy a supported AWS managed application to an isolated set of users that are distinct from users in your organization instance.
- You do not control the AWS organization in which you operate. For example, a third-party controls the AWS organization that manages your AWS accounts.
- You have a standalone AWS account that might later join an organization, such as one that your company or a partner manages, and you want to keep your application users and assignments when it joins.

> [!IMPORTANT]
> If you plan to use IAM Identity Center to support applications in multiple accounts, use an organization instance. Account instances do not support this use case.

### AWS managed applications that support account instances

See [AWS managed applications that you can use with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.html) to learn which AWS managed applications support account instances of IAM Identity Center. Verify the availability of account instance creation with your AWS managed application.

### Availability constraints for member accounts

To deploy account instances of IAM Identity Center in AWS Organizations member accounts, one of the following conditions must be true:
- There is no organization instance of IAM Identity Center in your organization. 
- There is an organization instance of IAM Identity Center in your organization and the instance administrator permits creation of account instances of IAM Identity Center (for organization instances created after November 15, 2023).
- There is an organization instance of IAM Identity Center in your organization and the instance administrator manually enabled creation of account instances by member accounts in the organization (for organization instances created before November 15, 2023). For instructions, see [Permit account instance creation in member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-instance-console.html). 

After one of the preceding conditions is met, all of the following conditions must be true:
- Your administrator hasn’t created a [Service Control Policy](https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html) that prevents member accounts from creating account instances.
- You do not already have an instance of IAM Identity Center in this same account, regardless of AWS Region.
- You're working in an AWS Region where IAM Identity Center is available. For information about Regions, see [IAM Identity Center Region data storage and operations](https://docs.aws.amazon.com/singlesignon/latest/userguide/regions.html).

### Account instance considerations

An account instance is designed for specialized use cases, and offers a subset of features available to an organization instance. Consider the following before creating an account instance:
- Account instances do not support permission sets and therefore do not support access to AWS accounts.
- You can’t convert or merge an account instance into an organization instance.
- Only select [AWS managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.html) support account instances.
- Use account instances for isolated users that will use applications in a single account only and for the lifetime of the applications used.
- Applications that are attached to an account instance must remain attached to the account instance until you delete the application and its resources.
- An account instance must remain in the AWS account where it is created.
- When an AWS account with an account instance joins an organization, the account instance is kept as a separate instance and continues to operate in the account. The account instance is then subject to the policies of the organization, such as [service control policies (SCPs)](https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html). When you set up an application in the account, you can choose the organization instance, if the organization has one, or the account instance, depending on which instance types the application supports. For the instance types that each application supports, see [AWS managed applications that you can use with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html

```json
{

    "Version":"2012-10-17",
    "Statement" : [
        {
            "Sid": "DenyMemberAccountInstances",
            "Effect": "Deny",
            "Action": "sso:CreateInstance",
            "Resource": "*",
            "Condition": {
                 "StringNotEquals": {
                    "aws:PrincipalAccount": [{{"<ALLOWED-ACCOUNT-ID>"}}]
                }
            }
        }
    ]
}
```

### Permit account instance creation in member accounts

If you enabled IAM Identity Center before November 15, 2023, you have an [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) of IAM Identity Center with the ability for member accounts to create account instances disabled by default. You can choose whether your member accounts can create account instances by enabling the account instance feature in the IAM Identity Center console. 

**To enable creation of account instances by member accounts in your organization**
> [!IMPORTANT]
> Enabling account instances of IAM Identity Center for member accounts is a one-time operation. This means that this operation cannot be reversed. Once enabled, you can limit the creation of account instances by creating a service control policy (SCP). For instructions, see [Control account instance creation with Services Control Policies](https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html).

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**, and then choose the **Management** tab.

1. In the **Account instances of IAM Identity Center** section, choose **Enable account instances of IAM Identity Center**.

1. In the **Enable account instances of IAM Identity Center** dialog box, confirm that you want to allow member accounts in your organization to create account instances by choosing **Enable**.

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-instance-console.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-instance-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Permit account instance creation in member accounts" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes account instances, whose creation the SCP controls, and the borrowed SCP shows the sso:CreateInstance permission that governs creating an instance.
- Caution: the SCP is a Deny guardrail on "Resource": "*" for sso:CreateInstance; scope the allowed account IDs for real use.

## Related

- [identity-center-getting-started](./README.md)
- [Organization instances of IAM Identity Center](./organization-instances-identity-center.md)
- [Use Service Control Policies to control account instance creation](./control-account-instance.md)
