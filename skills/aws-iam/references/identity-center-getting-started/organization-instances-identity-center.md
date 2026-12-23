---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html
---

# Organization instances of IAM Identity Center

## Signature / Usage

When you enable IAM Identity Center in conjunction with AWS Organizations, you are creating an organization instance of IAM Identity Center. Your organization instance must be enabled in your management account and you can centrally manage the access of users and groups with a single organization instance. You can have only one organization instance for each management account in AWS Organizations. 

If you enabled IAM Identity Center before November 15, 2023, you have an organization instance of IAM Identity Center. 

To enable an organization instance of IAM Identity Center, see [To enable an instance of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html#to-enable-identity-center-instance).

### When to use an organization instance

An organization instance is the primary method of enabling IAM Identity Center and usually, an organization instance is recommended. Organization instances offer the following benefits:
- **Support for all features of IAM Identity Center** – Including managing permissions for multiple AWS accounts in your organization, assigning access to customer managed applications, and multi-Region replication.
- **Reduction of the number of management points** – An organization instance has a single management point, the management account. We recommend that you enable an organization instance, rather than an account instance, to reduce the number of management points.
- **Central control of the creation of account instances** – You can control whether account instances can be created by member accounts in your organization as long as you haven't deployed an instance of IAM Identity Center to your organization in an opt-in Region (AWS Region that is disabled by default). 

For instructions on enabling an organization instance of IAM Identity Center, see [To enable an instance of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html#to-enable-identity-center-instance).

### Instance configuration options

When you enable an organization instance in a Region that supports multi-Region (see [AWS Capabilities by Region](https://builder.aws.com/build/capabilities/explore)), you choose an instance configuration. In other Regions, your instance is created with default settings.

> [!NOTE]
> The **Multi-Region instance** and **Custom instance** (create new key) options create a customer managed KMS key tagged with `CreatedBy: IAM Identity Center` and replicate it to the additional Region on your behalf. Verify that your IAM principal has `kms:CreateKey`, `kms:TagResource`, and `kms:ReplicateKey` permissions in addition to the [permissions needed to enable IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/security-iam-awsmanpol.html).

#### Single-Region instance

Your instance is created in the current Region.
- **Encryption at rest** – Your data is encrypted with an AWS owned key. You can switch to a customer managed key later from the Settings page.
- **Permission sets** – Enabled by default, allowing you to manage AWS account access for users and groups. This cannot be disabled once enabled.
- **Primary Region** – Your instance is created in the current Region. This cannot be changed after creation.
- **Additional Regions** – No additional Regions are configured. You can add Regions later from the Settings page.

#### Multi-Region instance

Your instance is created in the current Region and replicated to an additional Region for resilient AWS account and application access.
- **Encryption at rest** – Your data is encrypted with a customer managed multi-Region key that is created in your account with a key policy that supports replication. The key is tagged with `CreatedBy: IAM Identity Center` so you can easily identify it in your account. The key can be changed later. AWS KMS charges apply.
- **Permission sets** – Enabled by default, allowing you to manage AWS account access for users and groups. This cannot be disabled once enabled.
- **Primary Region** – Your instance is created in the current Region. This cannot be changed after creation.
- **Additional Regions** – Your instance is replicated to an additional Region for resilient AWS account and application access. You can change the Region or add more Regions later.

#### Custom instance

Configure your instance settings individually.

Encryption at rest  
Choose one of the following. A customer managed key is required to add additional Regions.  
- **Use AWS owned key** – Your data is encrypted with a key that AWS owns and manages. No additional charges apply.
- **Create a new customer managed key** – A multi-Region key is created in your account with a baseline key policy that supports replication. AWS KMS charges apply.
- **Choose an existing customer managed key** – Use a key already in your account. Ensure the key policy meets the requirements for your instance. AWS KMS charges apply.

Permission sets  
You can choose to enable permission sets, allowing you to manage AWS account access for users and groups. This cannot be disabled once enabled.

Additional Regions  
Add Regions for resilient AWS account and application access. The customer managed AWS KMS key must also be available in the selected Region.

For instructions on enabling an organization instance, see [Enable IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html). For more information about multi-Region support, see [Using IAM Identity Center across multiple AWS Regions](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html).

### Organization instance considerations

An organization instance is enabled in the management account of an organization. Consider the following before creating an organization instance:
- If you enable IAM Identity Center from a standalone AWS account and choose an organization instance, IAM Identity Center creates a new organization with your account as the management account.
- A management account can't join a different organization until you delete its organization. For more information, see [Deleting an organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_delete.html) in the *AWS Organizations User Guide*.
- Deleting the organization deletes its organization instance. All data in the instance is deleted and can't be recovered, and users lose access to the AWS accounts and applications that they accessed through the instance. For the data that is deleted, see [Delete your IAM Identity Center instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-config.html).
- If a standalone account might later join a different organization, such as one that your company manages, consider an [account instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html) instead. An account instance is kept when the account joins an organization.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes organization instances, and the borrowed SCP shows the sso:CreateInstance permission that governs creating an instance.
- Caution: the SCP is a Deny guardrail on "Resource": "*" for sso:CreateInstance; scope the allowed account IDs for real use.

## Related

- [identity-center-getting-started](./README.md)
- [Organization and account instances of IAM Identity Center](./identity-center-instances.md)
- [Account instances of IAM Identity Center](./account-instances-identity-center.md)
