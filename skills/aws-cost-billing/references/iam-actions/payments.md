---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_payments.html
---

# AWS Payments IAM actions, resources and condition keys (`payments`)

## Signature / Usage

Use `payments:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `payments` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-connected-accounts.html (lines 32-52 of its Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-connected-accounts.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "payments:CreateConnectedAccount",
        "payments:ListConnectedAccounts"
      ],
      "Resource": "*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "payments:GetConnectedAccount",
        "payments:DeleteConnectedAccount"
      ],
      "Resource": "arn:aws:payments::111122223333:connectedaccount/*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `payments:BatchGetFinancialRecord` | Grants permission to get information about multiple financial records | Read | not listed | not listed |
| `payments:GetAccountBalance` | Grants permission to get a balance of the account | Read | not listed | not listed |
| `payments:GetFinancialRecord` | Grants permission to get information about a financial record | Read | not listed | not listed |
| `payments:GetPaymentInstrument` | Grants permission to get information about a payment instrument | Read | payment-instrument\* | `aws:ResourceTag/${TagKey}` |
| `payments:ListFinancialRecords` | Grants permission to list financial records | List | not listed | not listed |
| `payments:ListPaymentInstruments` | Grants permission to list payment instrument metadata | List | not listed | not listed |
| `payments:AcceptFinancingApplicationTerms` | Grants permission to accept financing application terms provided by a lender | Write | not listed | not listed |
| `payments:CreateConnectedAccount` | Grants permission to create a connected account | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `payments:CreateFinancingApplication` | Grants permission to create a financing application | Write | not listed | not listed |
| `payments:CreatePaymentInstrument` | Grants permission to create a payment instrument | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `payments:CreatePaymentsManagerIntegration` | Grants permission to create an AWS Payments Manager integration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `payments:CreatePaymentsManagerIntegrationUser` | Grants permission to add a user to an AWS Payments Manager integration | Write | payments-manager-integration\* | `aws:ResourceTag/${TagKey}` |
| `payments:DeleteConnectedAccount` | Grants permission to delete a connected account | Write | connectedaccount\* | `aws:ResourceTag/${TagKey}` |
| `payments:DeletePaymentInstrument` | Grants permission to delete a payment instrument | Write | not listed | not listed |
| `payments:DeletePaymentsManagerIntegration` | Grants permission to delete an AWS Payments Manager integration | Write | payments-manager-integration\* | `aws:ResourceTag/${TagKey}` |
| `payments:DeletePaymentsManagerIntegrationUser` | Grants permission to remove a user from an AWS Payments Manager integration | Write | payments-manager-integration\* | `aws:ResourceTag/${TagKey}` |
| `payments:GetConnectedAccount` | Grants permission to get information about a connected account | Read | connectedaccount\* | `aws:ResourceTag/${TagKey}` |
| `payments:GetFinancingApplication` | Grants permission to get information about a financing application | Read | not listed | not listed |
| `payments:GetFinancingLine` | Grants permission to get information about a financing line | Read | not listed | not listed |
| `payments:GetFinancingLineWithdrawal` | Grants permission to get information about a financing line withdrawal | Read | not listed | not listed |
| `payments:GetFinancingOption` | Grants permission to get information about a financing option | Read | not listed | not listed |
| `payments:GetPaymentStatus` | Grants permission to view payment information, such as payment status, payment history, payments due, financing details, financial records and account balances, including through the GetFinancialRecord, BatchGetFinancialRecord, ListFinancialRecords, and GetAccountBalance APIs | Read | not listed | not listed |
| `payments:GetPaymentsManagerIntegration` | Grants permission to get information about an AWS Payments Manager integration | Read | payments-manager-integration\* | `aws:ResourceTag/${TagKey}` |
| `payments:ListConnectedAccounts` | Grants permission to list connected accounts | List | not listed | not listed |
| `payments:ListFinancingApplications` | Grants permission to list financing application metadata | List | not listed | not listed |
| `payments:ListFinancingLineWithdrawals` | Grants permission to list financing line withdrawals metadata | List | not listed | not listed |
| `payments:ListFinancingLines` | Grants permission to list financing line metadata | List | not listed | not listed |
| `payments:ListPaymentPreferences` | Grants permission to get payment preferences (preferred payment currency, preferred payment method, etc.) | List | not listed | not listed |
| `payments:ListPaymentProgramOptions` | Grants permission to list information about payment options | List | not listed | not listed |
| `payments:ListPaymentProgramStatus` | Grants permission to list information about payment program eligibility and enrolment status | List | not listed | not listed |
| `payments:ListPaymentsManagerIntegrationUsers` | Grants permission to list users of an AWS Payments Manager integration | List | payments-manager-integration\* | `aws:ResourceTag/${TagKey}` |
| `payments:ListPaymentsManagerIntegrations` | Grants permission to list AWS Payments Manager integrations | List | not listed | not listed |
| `payments:ListTagsForResource` | Grants permission to list tags on a payment resource | List | connectedaccount, payment-instrument, payments-manager-integration | `aws:ResourceTag/${TagKey}` |
| `payments:MakePayment` | Grants permission to make a payment, authenticate a payment, verify a payment method, and generate a funding request document for Advance Pay | Write | not listed | not listed |
| `payments:TagResource` | Grants permission to tag a payment resource | Tagging, Write | connectedaccount, payment-instrument, payments-manager-integration | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `payments:UntagResource` | Grants permission to untag a payment resource | Tagging, Write | connectedaccount, payment-instrument, payments-manager-integration | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `payments:UpdateFinancingApplication` | Grants permission to update a financing application | Write | not listed | not listed |
| `payments:UpdatePaymentInstrument` | Grants permission to update a payment instrument | Write | not listed | not listed |
| `payments:UpdatePaymentPreferences` | Grants permission to update payment preferences (preferred payment currency, preferred payment method, etc.) | Write | not listed | not listed |
| `payments:UpdatePaymentsManagerIntegration` | Grants permission to update an AWS Payments Manager integration | Write | payments-manager-integration\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `connectedaccount` | `arn:${Partition}:payments::${Account}:connectedaccount/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `payment-instrument` | `arn:${Partition}:payments::${Account}:payment-instrument:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `payments-manager-integration` | `arn:${Partition}:payments::${Account}:payments-manager-integration/${IntegrationId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchGetFinancialRecord` | not listed | `payments:BatchGetFinancialRecord`, `payments:GetPaymentStatus`, `aws-portal:ViewBilling` |
| `GetAccountBalance` | not listed | `payments:GetAccountBalance`, `payments:GetPaymentStatus`, `aws-portal:ViewBilling` |
| `GetFinancialRecord` | not listed | `payments:GetFinancialRecord`, `payments:GetPaymentStatus`, `aws-portal:ViewBilling` |
| `GetPaymentInstrument` | not listed | `payments:GetPaymentInstrument`, `aws-portal:ViewPaymentMethods` |
| `ListFinancialRecords` | not listed | `payments:GetPaymentStatus`, `payments:ListFinancialRecords`, `aws-portal:ViewBilling` |
| `ListPaymentInstruments` | not listed | `payments:ListPaymentInstruments`, `aws-portal:ViewPaymentMethods` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_payments.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-connected-accounts.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-connected-accounts.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 32-52 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
