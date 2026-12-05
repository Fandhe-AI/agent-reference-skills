---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-abac-attributes.html
---

# Select your attributes for access control

## Signature / Usage

Use the following procedure to set up attributes for your ABAC configuration.

> [!NOTE]
> This procedure applies only when you want to map attributes from your IAM Identity Center directory for use as session tags. If you are passing attributes from an external identity provider (IdP) through SAML assertions, you do not need to configure attribute mappings here. For more information, see [Choosing attributes when using an external identity provider as your identity source](https://docs.aws.amazon.com/singlesignon/latest/userguide/attributesforaccesscontrol.html#abac-getting-started-idp). Values set in the mapping from the Identity Center directory overwrite values set in SAML assertions.

**To select your attributes using the IAM Identity Center console**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**

1. On the **Settings** page, choose the **Attributes for access control** tab, and then choose **Manage attributes**.

1. On the **Attributes for access control** page, choose **Add attribute** and enter the **Key** and **Value** details. This is where you will be mapping the attribute coming from your identity source to an attribute that IAM Identity Center passes as a session tag.

   **Key** represents the name you are giving to the attribute for use in policies. This can be any arbitrary name, but you need to specify that exact name in the policies you author for access control. For example, lets say that you are using Okta (an external IdP) as your identity source and need to pass your organization's cost center data along as session tags. In **Key**, you would enter a similarly matched name like **CostCenter** as your key name. It's important to note that whichever name you choose here, it must also be named exactly the same in your `aws:PrincipalTag condition key` (that is, `"ec2:ResourceTag/CostCenter": "${aws:PrincipalTag/CostCenter}"`).

   > [!NOTE]
   > Use a single-value attribute for your key, for example, **Manager**. IAM Identity Center doesn't support multi-value attributes for ABAC, for example, **Manager, IT Systems**.

   **Value** represents the content of the attribute coming from your configured identity source. Here you can enter any value from the appropriate identity source table listed in [Attribute mappings between IAM Identity Center and External Identity Providers directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/attributemappingsconcept.html). For example, using the context provided in the above mentioned example, you would review the list of supported IdP attributes and determine that the closest match of a supported attribute would be **`${path:enterprise.costCenter}`** and you would then enter it in the **Value** field. See the screenshot provided above for reference. Note, that you can’t use external IdP attribute values outside of this list for ABAC unless you use the option of passing attributes through the SAML assertion.

1. Choose **Save changes**.

Now that you have configured mapping your access control attributes, you need to complete the ABAC configuration process. To do this, create your ABAC rules and add them to your permission sets and/or resource-based policies. This is required so that you can grant user identities access to AWS resources. For more information, see [Create permission policies for ABAC in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-abac-policies.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-abac-policies.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeInstances"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "ec2:StartInstances",
                "ec2:StopInstances"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "ec2:ResourceTag/CostCenter": "${aws:PrincipalTag/CostCenter}"
                }
            }
        }
    ]
}
```

### Disable attributes for access control

Use the following procedure to disable the ABAC feature and delete all of the attribute mappings that have been configured.

**To disable Attributes for access control**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**.

1. On the **Settings** page, choose the **Attributes for access control** tab, and then choose **Manage attributes**.

1. On the **Manage attributes for access control** page, choose **Disable**.

1. In the **Disable attributes for access control** dialog window, review the information and when ready enter **DISABLE**, and then choose **Confirm**.

   > [!IMPORTANT]
   > This step deletes all attributes and stops the use of attributes for access control when federating into AWS accounts regardless of whether any attributes are present in SAML assertions from an external identity source provider.

## Notes

<!-- markdownlint-disable-file MD037 -->

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-abac-attributes.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-abac-attributes.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/disable-abac.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/disable-abac.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Disable attributes for access control" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-abac-policies.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed policy uses the `aws:PrincipalTag` condition key with an access control attribute, which relates to ABAC in IAM Identity Center.
- Caution: the borrowed policy allows `ec2:DescribeInstances` on `"Resource": "*"` and limits `ec2:StartInstances` and `ec2:StopInstances` through a tag condition; review the resources it applies to before real use.
- The screenshot of the Key and Value fields in the IAM Identity Center console is not reproduced; the sentence "See the screenshot provided above for reference." is kept verbatim.

## Related

- [identity-center-aws-account-access](./README.md)
- [Create permission policies for ABAC in IAM Identity Center](./configure-abac-policies.md)
- [Attributes for access control](./attributesforaccesscontrol.md)
- [Attribute-based access control](./abac.md)
- [Checklist: Configuring ABAC in AWS using IAM Identity Center](./abac-checklist.md)
