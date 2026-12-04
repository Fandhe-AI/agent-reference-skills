---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/getting-started.html
---

# Getting started with IAM Identity Center

## Signature / Usage

The following outlines how you can get started with IAM Identity Center.

1. **Enable IAM Identity Center**

   When you [enable IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html), you choose between two types of IAM Identity Center instances. These types are: [*organization instances*](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) (recommended) and [*account instances*](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html). To learn more about the different capabilities of these instance types, see [organization and account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html).
> [!NOTE]
> After IAM Identity Center is enabled, you can sign in and open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon/) by doing either of the following:
>
> **Organization instance** - Sign in to AWS using credentials with administrative permissions in the management account.
>
> **Account instance** - Sign in to AWS using credentials with administrative permissions in the AWS account where IAM Identity Center is enabled.

1. **Connect your identity source to IAM Identity Center**

   In IAM Identity Center console, confirm the identity source that you want to use. See the following for identity sources:
   - **External identity provider** - If you have an existing identity provider to manage your workforce users, you can connect it to IAM Identity Center. For more information about how to configure commonly used identity providers to work with IAM Identity Center, see [IAM Identity Center identity source tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html).
   - **Active Directory** - If you are using Active Directory to manage your workforce users, you can connect it to IAM Identity Center. For more information, see [Using Active Directory as an identity source](https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-ad.html).
   - **IAM Identity Center** - Alternatively, you can [create and manage users and groups directly in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/quick-start-default-idc.html).
> [!NOTE]
> To take advantage of a multi-Region setup, you must use an external identity provider or the Identity Center directory as the identity source for your IAM Identity Center. Multi-Region support is not available for Active Directory. For more information, see [Using IAM Identity Center across multiple AWS Regions](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html).

1. **Set up user access to AWS accounts (organization instance only)**

   If you’re using an organization instance of IAM Identity Center, you can [assign user or group access to AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/assignusers.html), using [permission sets](https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetsconcept.html) to grant your users access to AWS accounts and resources.

1. **Set up user access to applications**

   With IAM Identity Center, you can grant users access to two types of applications:

   1. **[AWS managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html)**
      - You can use IAM Identity Center with AWS managed applications like Amazon Q Business, AWS CLI, and Amazon Redshift. For more information, see [AWS managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html) and [Integrating AWS CLI with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/integrating-aws-cli.html).

   1. **[Customer managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps.html)**
      - You can integrate either of the following types of customer managed applications with IAM Identity Center:
        - [Applications listed in IAM Identity Center catalog](https://docs.aws.amazon.com/singlesignon/latest/userguide/saasapps.html)
        - [Your custom applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-set-up-your-own-app-saml2.html)
      - After configuring your application, you can [assign your users access to the application](https://docs.aws.amazon.com/singlesignon/latest/userguide/assignuserstoapp.html).

1. **Provide your users with sign-in instructions for the AWS access portal**

   The AWS access portal is a web portal that provides your users with seamless access to all their assigned applications, AWS accounts, or both. New users in IAM Identity Center must activate their user credentials before they can sign in to the AWS access portal. 

   For information about how to sign in to the AWS access portal, see [Sign in to the AWS access portal](https://docs.aws.amazon.com/signin/latest/userguide/iam-id-center-sign-in-tutorial.html) in the *AWS Sign-In User Guide*. To learn about the sign-in process for the AWS access portal, see [Signing in to the AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosignin.html).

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

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/getting-started.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/getting-started.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page is the getting started overview, whose first step is creating an instance, and the borrowed SCP shows the sso:CreateInstance permission that governs creating an instance.
- Caution: the SCP is a Deny guardrail on "Resource": "*" for sso:CreateInstance; scope the allowed account IDs for real use.
- Caution: {{...}} marks placeholders of the source; replace "<ALLOWED-ACCOUNT-ID>" with your account IDs (the bracketed form is not valid JSON as written).

## Related

- [identity-center-getting-started](./README.md)
- [Quotas and limits in IAM Identity Center](./limits.md)
- [IAM Identity Center prerequisites and considerations](./identity-center-prerequisites.md)
