---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_aws-portal.html
---

# AWS Billing Console IAM actions, resources and condition keys (`aws-portal`)

## Signature / Usage

Use `aws-portal:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `aws-portal` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (lines 78-87 of its Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "aws-portal:ViewBilling",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `aws-portal:GetConsoleActionSetEnforced` | Grants permission to view whether existing or fine-grained IAM actions are being used to control authorization to Billing, Cost Management, and Account consoles | Read | not listed | not listed |
| `aws-portal:ModifyAccount` | Allow or deny IAM users permission to modify Account Settings | Write | not listed | not listed |
| `aws-portal:ModifyBilling` | Allow or deny IAM users permission to modify billing settings | Write | not listed | not listed |
| `aws-portal:ModifyPaymentMethods` | Allow or deny IAM users permission to modify payment methods | Write | not listed | not listed |
| `aws-portal:UpdateConsoleActionSetEnforced` | Grants permission to change whether existing or fine-grained IAM actions will be used to control authorization to Billing, Cost Management, and Account consoles | Write | not listed | not listed |
| `aws-portal:ViewAccount` | Allow or deny IAM users permission to view account settings | Read | not listed | not listed |
| `aws-portal:ViewBilling` | Allow or deny IAM users permission to view billing pages in the console | Read | not listed | not listed |
| `aws-portal:ViewPaymentMethods` | Allow or deny IAM users permission to view payment methods | Read | not listed | not listed |
| `aws-portal:ViewUsage` | Allow or deny IAM users permission to view AWS usage reports | Read | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_aws-portal.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html): the page states that the IAM actions of the `aws-portal` namespace reached the end of standard support in July 2023, and points to fine-grained actions as the replacement.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
