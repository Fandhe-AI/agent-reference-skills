---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-prerequisites.html
---

# IAM Identity Center prerequisites and considerations

## Signature / Usage

You can use IAM Identity Center for access to AWS managed applications only, AWS accounts only, or both. If you are using IAM federation to manage access to AWS accounts, you can continue to do so while using IAM Identity Center for application access.

Before enabling IAM Identity Center, consider the following:
- AWS Region

  You first enable IAM Identity Center in a single, [supported](https://docs.aws.amazon.com/singlesignon/latest/userguide/regions.html) Region for each instance of IAM Identity Center. If you want to use IAM Identity Center for single-sign on access to AWS accounts, the Region must be accessible by all of the users in your organization. If you plan to use IAM Identity Center for application access, be aware that some AWS managed applications, such as Amazon SageMaker AI, can operate only in the Regions they support. Also, most AWS managed applications require IAM Identity Center to be available in the same Region as the application. This can be achieved by co-locating them in the same Region, or when supported, by replicating the IAM Identity Center instance to the desired deployment Region of an AWS managed application. For more information, see [Considerations for choosing an AWS Region](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-region-considerations.html).
- Application access only

  You can use IAM Identity Center only for user access to applications such as Kiro, using your existing identity provider. For more information, see [Using IAM Identity Center for user access to applications only](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-for-apps-only.html).
> [!NOTE]
> Access to application resources is managed independently by the application owner.
>
> - Quota for IAM roles

  IAM Identity Center creates IAM roles to give users permissions to account resources. For more information, see [IAM roles created by IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-and-iam-roles.html).
- IAM Identity Center and AWS Organizations

  AWS Organizations is recommended, but not required, for use with IAM Identity Center. If you haven't set up an organization, you do not have to. If you've already set up AWS Organizations and are going to add IAM Identity Center to your organization, make sure that all AWS Organizations features are enabled. For more information, see [IAM Identity Center and AWS Organizations](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-and-orgs.html).

IAM Identity Center web interfaces, including the access portal and the IAM Identity Center console, are intended to be accessed by humans through supported web browsers. Compatible browsers include the latest three versions of Microsoft Edge, Mozilla Firefox, Google Chrome, and Apple Safari. Accessing these endpoints using non-browser based paths is not supported. For programmatic access to IAM Identity Center services, we recommend using the documented APIs available in the IAM Identity Center and Identity Store API reference guides.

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

### Using IAM Identity Center for user access to applications only

 You can use IAM Identity Center for user access to applications such as Kiro, AWS accounts, or both. You can connect your existing identity provider and synchronize users and groups from your directory, or [create and manage users directly in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/quick-start-default-idc.html). For information about how to connect your existing identity provider to IAM Identity Center, see the [IAM Identity Center identity source tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html).

**Already using IAM for access to AWS accounts?**

You don’t need to make any changes to your current AWS account workflows to use IAM Identity Center for access to AWS managed applications. If you’re using [federation with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html#id_roles_providers_iam) for AWS account access, your users can continue to access AWS accounts in the same way they always have, and you can continue to use your existing workflows to manage that access.

### IAM roles created by IAM Identity Center

When you assign a user to an AWS account IAM Identity Center creates IAM roles to give users permissions to resources.

 When you assign a permission set, IAM Identity Center creates corresponding IAM Identity Center-controlled IAM roles in each account, and attaches the policies speciﬁed in the permission set to those roles. IAM Identity Center manages the role, and allows the authorized users you’ve deﬁned to assume the role, by using the AWS access portal or AWS CLI. As you modify the permission set, IAM Identity Center ensures that the corresponding IAM policies and roles are updated accordingly. Replicating your IAM Identity Center instance to additional Regions doesn’t affect existing IAM roles, and it doesn't create new IAM roles.

> [!NOTE]
> Permissions sets are not used to grant permissions to applications.

If you've already configured IAM roles in your AWS account, we recommend that you check whether your account is approaching the quota for IAM roles. The default quota for IAM roles per account is 1000 roles. For more information, see [IAM object quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#reference_iam-quotas-entities). 

If you are nearing the quota, consider requesting a quota increase. Otherwise, you might experience problems with IAM Identity Center when you provision permission sets to accounts that have exceeded the IAM role quota. For information about how to request a quota increase, see [Requesting a quota increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the *Service Quotas User Guide*.

> [!NOTE]
> If you are reviewing IAM roles in an account that is already using IAM Identity Center, you might notice role names beginning with “AWSReservedSSO\_”. These are the roles which the IAM Identity Center service has created in the account, and they came from assigning a permission set to the account.

### IAM Identity Center and AWS Organizations

AWS Organizations is recommended, but not required, for use with IAM Identity Center. If you haven't set up an organization, you do not have to. When you enable IAM Identity Center, you will choose whether to enable the service with AWS Organizations. When you set up an organization, the AWS account that sets up the organization becomes the management account of the organization. The root user of the AWS account is now the owner of the organizational management account. Any additional AWS accounts you invite to your organization are member accounts. The management account creates the organizations resources, organizational units, and policies that manage the member accounts. Permissions are delegated to member accounts by the management account. 

> [!NOTE]
> We recommend that you enable IAM Identity Center with AWS Organizations, which creates an organization instance of IAM Identity Center. An organization instance is our recommended best practice because it supports all features of IAM Identity Center and provides central management capabilities. For more information, see [Organization instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html).

If you've already set up AWS Organizations and are going to add IAM Identity Center to your organization, make sure that all AWS Organizations features are enabled. When you create an organization, enabling all features is the default. For more information, see [Enabling all features in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html) in the *AWS Organizations User Guide*.

To enable an organization instance of IAM Identity Center, you must sign in to the AWS Management Console by signing in to your AWS Organizations management account as a user that has administrative credentials or as the root user (not recommended unless no other administrative users exist). For more information, see [Creating and managing an AWS Organization](http://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org.html) in the *AWS Organizations User Guide*.

When signed in with administrative credentials from an AWS Organizations member account, you can enable an account instance of IAM Identity Center. Account instances have limited capabilities and are bound to a single AWS account. 

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-prerequisites.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-prerequisites.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-for-apps-only.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-for-apps-only.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Using IAM Identity Center for user access to applications only" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-and-iam-roles.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-and-iam-roles.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "IAM roles created by IAM Identity Center" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-and-orgs.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-and-orgs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "IAM Identity Center and AWS Organizations" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page lists prerequisites for enabling an instance, and the borrowed SCP shows the sso:CreateInstance permission that governs creating an instance.
- Caution: the SCP is a Deny guardrail on "Resource": "*" for sso:CreateInstance; scope the allowed account IDs for real use.
- Caution: {{...}} marks placeholders of the source; replace "<ALLOWED-ACCOUNT-ID>" with your account IDs (the bracketed form is not valid JSON as written).

## Related

- [identity-center-getting-started](./README.md)
- [Getting started with IAM Identity Center](./getting-started.md)
- [IAM Identity Center Region data storage and operations](./regions.md)
