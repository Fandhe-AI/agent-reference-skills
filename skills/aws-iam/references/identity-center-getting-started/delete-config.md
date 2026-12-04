---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-config.html
---

# Delete your IAM Identity Center instance

## Signature / Usage

When an IAM Identity Center instance is deleted, all the data in that instance is deleted and cannot be recovered. The following table describes what data is deleted based on the directory type that is configured in IAM Identity Center.

| What data gets deleted | Connected directory - AWS Managed Microsoft AD, AD Connector, or external identity provider | IAM Identity Center identity store | 
| --- | --- | --- | 
| All permission sets you have configured for AWS accounts | Yes  | Yes  | 
| All applications you have configured in IAM Identity Center | Yes  | Yes  | 
| All user assignments you have configured for AWS accounts and applications | Yes  | Yes  | 
| All users and groups in the directory or store | N/A | Yes  | 

If you replicated your IAM Identity Center instance to additional Regions, you must remove those Regions before deleting the instance.

Use the following procedure to delete your IAM Identity Center instance.

**To delete your IAM Identity Center instance**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. In the left navigation pane, choose **Settings**.

1. On the **Settings** page, choose the **Management** tab.

1. In the **Delete IAM Identity Center configuration** section, choose **Delete**.

1. In the **Delete IAM Identity Center configuration** dialog, select each checkbox to acknowledge you understand that your data will be deleted. Type your IAM Identity Center instance in the text box, and then choose **Confirm**.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-config.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-config.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Adapted (not in the official docs): the source says "| ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Adapted (not in the official docs): the source says "| ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |"; the decorative icon images in the table cells are not reproduced (the Yes / No text is kept).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page deletes an instance of IAM Identity Center, the counterpart of creating one, and the borrowed SCP shows the sso:CreateInstance permission that governs creating an instance.
- Caution: the SCP is a Deny guardrail on "Resource": "*" for sso:CreateInstance; scope the allowed account IDs for real use.
- Caution: {{...}} marks placeholders of the source; replace "<ALLOWED-ACCOUNT-ID>" with your account IDs (the bracketed form is not valid JSON as written).

## Related

- [identity-center-getting-started](./README.md)
- [Use Service Control Policies to control account instance creation](./control-account-instance.md)
- [Enable IAM Identity Center](./enable-identity-center.md)
