---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html
---

# Organization and account instances of IAM Identity Center

## Signature / Usage

An instance is a single deployment of IAM Identity Center. There are two types of instances available for IAM Identity Center: *organization instances* and *account instances*.
- Organization instance (recommended)

  An instance of IAM Identity Center that you enable in the AWS Organizations management account. Organization instances support all features of IAM Identity Center. We recommend that you deploy an organization instance rather than account instances to minimize the number of management points. 
- Account instance

  An instance of IAM Identity Center that is bound to a single AWS account, and that is visible only within the AWS account and AWS Region in which it is enabled. Use an account instance for simpler, single-account scenarios. You can enable an account instance from either of the following: 
  - An AWS account that isn't managed by AWS Organizations
  - A member account in AWS Organizations

### AWS account types that can enable IAM Identity Center

To enable IAM Identity Center, sign in to the AWS Management Console by using one of the following credentials, depending on the instance type you want to create:
- **Your AWS Organizations management account (recommended)** – Required to create an [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) of IAM Identity Center. Use an organization instance for multi-account permissions and application assignments across the organization.
- **Your AWS Organizations member account** – Use to create an [account instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html) of IAM Identity Center to enable application assignments within that member account. One or more accounts with a member level instance can exist in an organization.
- **A standalone AWS account** – The standalone AWS account isn't managed by AWS Organizations. You can associate only one instance of IAM Identity Center with a standalone AWS account. From a standalone account, you can create either of the following:
  - An [account instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html) for application assignments within that standalone AWS account. If the account later joins an organization, the account instance is kept.
  - An [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html). IAM Identity Center first creates a new organization with your account as the management account. If the account later needs to join a different organization, you must first delete its organization, which deletes the organization instance. For more information, see [Organization instance considerations](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html#about-organization-instance).

Use the following table to compare the capabilities provided by the instance type:

| Capability | Instance in the AWS Organizations management account (recommended) | Instance in a member account | Instance in a standalone AWS account | 
| --- | --- | --- | --- | 
| Manage users | Yes | Yes | Yes | 
| AWS access portal for single-sign on access to your AWS managed applications | Yes | Yes | Yes | 
| OAuth 2.0 (OIDC) customer managed applications | Yes | Yes | Yes | 
| Multi-account permissions | Yes | No | No | 
| AWS access portal for single-sign on access to your AWS accounts | Yes | No | No | 
| SAML 2.0 customer managed applications | Yes | No | No | 
| Delegated administrator can manage instance | Yes | No | No | 
| Encryption at rest using a customer-managed KMS key | Yes | No | No | 
| Replicating IAM Identity Center to additional Regions | Yes | No | No | 

For more information about AWS managed applications and IAM Identity Center, see [AWS managed applications that you can use with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.html).

**Topics**
- [AWS account types that can enable IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html#identity-center-instances-account-types)
- [Organization instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html)
- [Account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html)
- [Delete your IAM Identity Center instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-config.html)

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

<!-- markdownlint-disable MD045 -->

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Adapted (not in the official docs): the source says "| ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png)Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png)Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page compares organization and account instances, and the borrowed SCP shows the sso:CreateInstance permission that governs creating an instance.
- Caution: the SCP is a Deny guardrail on "Resource": "*" for sso:CreateInstance; scope the allowed account IDs for real use.

## Related

- [identity-center-getting-started](./README.md)
- [IAM Identity Center Region data storage and operations](./regions.md)
- [Organization instances of IAM Identity Center](./organization-instances-identity-center.md)
