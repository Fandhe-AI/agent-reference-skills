---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html
---

# What is IAM Identity Center?

## Signature / Usage

AWS IAM Identity Center is the AWS solution for connecting your workforce users to AWS managed applications such as Kiro and AWS Quick, and other AWS resources. You can connect your existing identity provider and synchronize users and groups from your directory, or create and manage your users directly in IAM Identity Center. You can then use IAM Identity Center for either or both of the following:
- User access to applications
- User access to AWS accounts

**Already using IAM for access to AWS accounts?**

You don’t need to make any changes to your current AWS account workflows to use IAM Identity Center for access to AWS managed applications. If you’re using [federation with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html#id_roles_providers_iam) for AWS account access, your users can continue to access AWS accounts in the same way they always have, and you can continue to use your existing workflows to manage that access.

### Why use IAM Identity Center?

IAM Identity Center streamlines and simplifies workforce user access to applications or AWS accounts, or both, through the following key capabilities.

**Integration with AWS managed applications**  
[AWS managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html) such as Kiro and Amazon Redshift integrate with IAM Identity Center. IAM Identity Center provides AWS managed applications with a common view of users and groups.

**Trusted identity propagation across applications**  
With trusted identity propagation, AWS managed applications such as AWS Quick can securely share a user’s identity with other AWS managed applications such as Amazon Redshift and authorize access to AWS resources based on the user’s identity. You can more easily audit user activity because CloudTrail events are logged based on the user and the actions the user initiated. This makes it easier to understand who accessed what. For information about supported use cases, including end-to-end configuration guidance, see [Trusted identity propagation use cases (legacy experience)](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-integrations.html).

**One point of federation to simplify user access to AWS**  
By providing one point of federation, IAM Identity Center reduces the administrative effort required to use multiple AWS managed applications and AWS accounts. With IAM Identity Center, you only federate once, and you have only one certificate to manage when using a [`SAML 2.0`](https://wiki.oasis-open.org/security) identity provider. IAM Identity Center provides AWS managed applications with a common view of users and groups for trusted identity propagation use cases, or when users share access to AWS resources with other people.  
For information about how to configure commonly used identity providers to work with IAM Identity Center, see [IAM Identity Center identity source tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html). If you don’t have an existing identity provider, you can [create and manage users directly in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/quick-start-default-idc.html).

**Ability to manage workforce access to multiple AWS accounts**  
IAM Identity Center gives you options to manage centrally your workforce access to AWS accounts:  
- Your teams can create their IAM roles in AWS accounts and centrally manage role assignments to IAM Identity Center users and groups using the IAM [account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html) feature. See [Why use account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html#why-use-account-access-manager) in the *IAM User Guide* for more information.
- You can also use IAM Identity Center permission sets to centrally create permissions for common job functions such as admin, provision them across AWS accounts, and assign them to users and groups. This optional feature is available only for organization instances of IAM Identity Center.

**Two instance types**  
IAM Identity Center supports two types of instances: *organization instances* and *account instances*. An organization instance is the best practice. It's the only instance that enables you to manage access to AWS accounts and it is recommended for all production use of applications. An organization instance is deployed in the AWS Organizations management account and gives you a single point from which to manage user access across AWS.   
Account instances are bound to the AWS account in which they are enabled. Use account instances of IAM Identity Center only to support isolated deployments of select AWS managed applications. For more information, see [Organization and account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html).

**User-friendly web portal access for your users**  
The AWS access portal is a user-friendly web portal that provides your users with seamless access to all their assigned applications, AWS accounts, or both.

**Multi-Region access to AWS accounts and applications**  
When you replicate your IAM Identity Center instance to additional Regions, your workforce can access their assigned AWS accounts and applications through all enabled Regions, and they can deploy AWS managed applications in each enabled Region.

### IAM Identity Center rename

On July 26, 2022, AWS Single Sign-On was renamed to AWS IAM Identity Center.

#### Legacy namespaces remain the same

The `sso` and `identitystore` API namespaces along with the following related namespaces **remain unchanged** for backward compatibility purposes.

- CLI commands
  - [`aws configure sso`](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html)
  - [`identitystore`](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/identitystore/index.html)
  - [`sso`](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sso/index.html)
  - [`sso-admin`](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sso-admin/index.html)
  - [`sso-oidc`](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sso-oidc/index.html)
- [Managed policies](https://docs.aws.amazon.com/singlesignon/latest/userguide/security-iam-awsmanpol.html) containing `AWSSSO` and `AWSIdentitySync` prefixes
- [Service endpoints](https://docs.aws.amazon.com/general/latest/gr/sso.html#sso_region) containing `sso` and `identitystore`
- [CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_SSO.html) resources containing `AWS::SSO` prefixes
- [Service-linked role](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-service-linked-roles.html#slr-permissions) containing `AWSServiceRoleForSSO`
- Console URLs containing `sso` and `singlesignon`
- Documentation URLs containing `singlesignon`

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

### Integrating AWS CLI with IAM Identity Center

AWS Command Line Interface (CLI) version 2 integration with IAM Identity Center simplifies the sign-in process. Developers can sign in directly to the AWS CLI using the same Active Directory or IAM Identity Center credentials that they normally use to sign in to IAM Identity Center, and access their assigned accounts and roles. For example, after an administrator configures IAM Identity Center to use Active Directory for authentication, a developer can sign into the AWS CLI directly using their Active Directory credentials. 

AWS CLI integration with IAM Identity Center offers the following benefits:
- Enterprises can enable their developers to sign in using credentials from IAM Identity Center or Active Directory by connecting IAM Identity Center to their Active Directory using Directory Service.
- Developers can sign in from the CLI for faster access.
- Developers can list and switch between accounts and roles to which they have assigned access.
- Developers can generate and save named role profiles in their CLI configuration automatically and reference them in the CLI to run commands in desired accounts and roles.
- The CLI manages short-term credentials automatically so developers can start in and stay in the CLI securely without interruption, and run long running scripts.

#### How to integrate AWS CLI with IAM Identity Center

To use the AWS CLI integration with IAM Identity Center, download, install, and configure AWS Command Line Interface version 2. For detailed steps on how to download and integrate the AWS CLI with IAM Identity Center, see [Configuring the AWS CLI to use IAM Identity Center](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html) in the *AWS Command Line Interface User Guide*.

## Notes

<!-- markdownlint-disable MD037 -->

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/integrating-aws-cli.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/integrating-aws-cli.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Integrating AWS CLI with IAM Identity Center" (decision 2026-12-02).
- Adapted (not in the official docs): the source says "**Trusted identity propagation across applications **"; the spaces inside the emphasis markers are removed (MD037).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page introduces IAM Identity Center and its two instance types, and the borrowed SCP shows the sso:CreateInstance permission that governs creating an instance.
- Caution: the SCP is a Deny guardrail on "Resource": "*" for sso:CreateInstance; scope the allowed account IDs for real use.
- Caution: {{...}} marks placeholders of the source; replace "<ALLOWED-ACCOUNT-ID>" with your account IDs (the bracketed form is not valid JSON as written).
- Distance: this page describes IAM Identity Center only; for GitHub Actions OIDC federation see github-docs, and for organization administration of other vendors see anthropic-admin-platform and openai-platform-ops.

## Related

- [identity-center-getting-started](./README.md)
- [Quotas and limits in IAM Identity Center](./limits.md)
