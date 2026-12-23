---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_billing.html
---

# AWS Billing IAM actions, resources and condition keys (`billing`)

## Signature / Usage

Use `billing:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `billing` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/security-iam.html (lines 114-152 of its Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/security-iam.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ManageDataHubDatasets",
            "Effect": "Allow",
            "Action": [
                "bcm-data-hub:CreateDataset",
                "bcm-data-hub:ListDatasets",
                "bcm-data-hub:GetDataset",
                "bcm-data-hub:GetDatasetSchema",
                "bcm-data-hub:UpdateDataset",
                "bcm-data-hub:DeleteDataset",
                "bcm-data-hub:TagResource",
                "bcm-data-hub:UntagResource",
                "bcm-data-hub:ListTagsForResource"
            ],
            "Resource": "*"
        },
        {
            "Sid": "ReadBillingViews",
            "Effect": "Allow",
            "Action": [
                "billing:ListBillingViews",
                "billing:GetBillingView"
            ],
            "Resource": "*"
        },
        {
            "Sid": "ReadOrganization",
            "Effect": "Allow",
            "Action": [
                "organizations:DescribeOrganization",
                "organizations:ListDelegatedAdministrators"
            ],
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `billing:AssociateContract` | Grants permission to associate a Private Pricing Addendum with the caller's AWS account | Write | contract\* | not listed |
| `billing:AssociateSourceViews` | Grants permission to associate source views to a billing view | Write | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:CancelContractualInvestmentAttestation` | Grants permission to cancel an attestation claiming an investment award for an outcome completion within a Private Pricing Addendum | Write | contract\* | not listed |
| `billing:CreateBillingView` | Grants permission to create a billing view | Write | billingview\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `billing:CreateContractualInvestmentAttestation` | Grants permission to create an attestation claiming an investment award for an outcome completion within a Private Pricing Addendum | Write | contract\* | not listed |
| `billing:DeleteBillingView` | Grants permission to delete a billing view | Write | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:DisassociateContract` | Grants permission to disassociate a Private Pricing Addendum from the caller's AWS account | Write | contract\* | not listed |
| `billing:DisassociateSourceViews` | Grants permission to disassociate source views from a billing view | Write | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:GetBillingPreferences` | Grants permission to view billing preferences such as reserved instance, savings plans and credits sharing | Read | not listed | not listed |
| `billing:GetBillingView` | Grants permission to get the metadata for a specified billing view | Read | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:GetCreditAllocationHistory` | Grants permission to view a credit allocation history | Read | not listed | not listed |
| `billing:GetCredits` | Grants permission to view credits that have been redeemed | Read | not listed | not listed |
| `billing:GetCumulativeTracking` | Grants permission to get cumulative spend tracking for a contract | Read | contract\* | not listed |
| `billing:GetEnterpriseSupportChargeSummary` | Grants permission to view Enterprise Support charge summary data | Read | not listed | not listed |
| `billing:GetEnterpriseSupportContractDetails` | Grants permission to view Enterprise Support contract details | Read | not listed | not listed |
| `billing:GetForecastTracking` | Grants permission to get forecasted spend tracking for a contract | Read | contract\* | not listed |
| `billing:GetMonthlyTracking` | Grants permission to get monthly spend tracking for a contract | Read | contract\* | not listed |
| `billing:GetPayerTracking` | Grants permission to get payer-level spend tracking for a contract | Read | contract\* | not listed |
| `billing:GetResourcePolicy` | Grants permission to get the resource policy specified billing view | Permissions management, Write | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:ListAccountContractMappings` | Grants permission to list the mappings between accounts and contracts | List | not listed | not listed |
| `billing:ListBillingViewSegments` | Grants permission to get the list of billing view segments for a specified billing view | List | not listed | not listed |
| `billing:ListBillingViews` | Grants permission to get a list of all your available billing views | Read | not listed | not listed |
| `billing:ListBusinessSupportAccountCharges` | Grants permission to view Business Support charges broken down by linked account | List | not listed | not listed |
| `billing:ListBusinessSupportSubscriptionHistory` | Grants permission to view Business Support subscription contract history | List | not listed | not listed |
| `billing:ListContractClins` | Grants permission to list the contract line item numbers (CLINs) of a contract | Read | contract\* | not listed |
| `billing:ListContracts` | Grants permission to list the contracts visible to the caller's account | List | not listed | not listed |
| `billing:ListContractualInvestmentAttestations` | Grants permission to list the investment attestations submitted under a Private Pricing Addendum | Read | contract\* | not listed |
| `billing:ListContractualInvestmentSummaries` | Grants permission to list the investment summaries within a Private Pricing Addendum | Read | contract\* | not listed |
| `billing:ListContractualInvestments` | Grants permission to list the investments under an investment summary of a Private Pricing Addendum | Read | contract\* | not listed |
| `billing:ListCreditEntitlementPeriods` | Grants permission to view the measurement periods of a credit entitlement | Read | not listed | not listed |
| `billing:ListCreditEntitlements` | Grants permission to view the credit entitlements the caller's account is set to receive | Read | not listed | not listed |
| `billing:ListEnterpriseSupportLinkedAccountCharges` | Grants permission to view Enterprise Support charges broken down by linked account | List | not listed | not listed |
| `billing:ListSourceViewsForBillingView` | Grants permission to get the list of source views for a specified billing view | List | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:ListTagsForResource` | Grants permission to get the list of tags for a specified billing view | Read | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:RedeemCredits` | Grants permission to redeem an AWS credit | Write | not listed | not listed |
| `billing:SplitCredit` | Grants permission to split a credit into multiple child credits in the same account | Write | not listed | not listed |
| `billing:TagResource` | Grants permission to add tags to a specified billing view | Tagging, Write | billingview\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `billing:TransferCredit` | Grants permission to transfer a credit to another account under the same payer | Write | not listed | not listed |
| `billing:UntagResource` | Grants permission to remove a tag from a specified billing view | Tagging, Write | billingview\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `billing:UpdateBillingPreferences` | Grants permission to update billing preferences such as reserved instance, savings plans and credits sharing | Write | not listed | not listed |
| `billing:UpdateBillingView` | Grants permission to update a billing view | Write | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:DeleteResourcePolicy` | Grants permission to delete a billing view resource policy | Permissions management, Write | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:GetBillingData` | Grants permission to perform queries on billing information | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `billing:GetBillingDetails` | Grants permission to view detailed line item billing information | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `billing:GetBillingNotifications` | Grants permission to view notifications sent by AWS related to your accounts billing information | Read | not listed | not listed |
| `billing:GetBillingViewData` | Grants permission to get cost and usage data for a specified billng view | Read | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:GetContractInformation` | Grants permission to retrieve your contract information such as the contract's Legal Entity Name, term and accounts | Read | contract | not listed |
| `billing:GetIAMAccessPreference` | Grants permission to retrieve the state of the Allow IAM Access billing preference | Read | not listed | not listed |
| `billing:GetSellerOfRecord` | Grants permission to retrieve the account's default Seller of Record | Read | not listed | not listed |
| `billing:PutContractInformation` | Grants permission to set the account's contract information end-user organization names and if the account is used to service public-sector customers | Write | not listed | not listed |
| `billing:PutResourcePolicy` | Grants permission to put a billing view resource policy | Permissions management, Write | billingview\* | `aws:ResourceTag/${TagKey}` |
| `billing:UpdateIAMAccessPreference` | Grants permission to update the Allow IAM Access billing preference | Write | not listed | not listed |
| `billing:UseSourceView` | Grants permission to use a billing view as a data source for other billing views | Read | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `billingview` | `arn:${Partition}:billing::${Account}:billingview/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `contract` | `arn:${Partition}:billing::${Account}:contract/${ContractId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateContract` | not listed | `billing:AssociateContract` |
| `AssociateSourceViews` | not listed | `billing:AssociateSourceViews`, `billing:UseSourceView` |
| `CancelContractualInvestmentAttestation` | not listed | `billing:CancelContractualInvestmentAttestation` |
| `CreateBillingView` | not listed | `billing:CreateBillingView`, `billing:TagResource`, `billing:UseSourceView` |
| `CreateContractualInvestmentAttestation` | not listed | `billing:CreateContractualInvestmentAttestation` |
| `DeleteBillingView` | not listed | `billing:DeleteBillingView` |
| `DisassociateContract` | not listed | `billing:DisassociateContract` |
| `DisassociateSourceViews` | not listed | `billing:DisassociateSourceViews` |
| `GetBillingPreferences` | not listed | `billing:GetBillingPreferences`, `aws-portal:ViewBilling` |
| `GetBillingView` | not listed | `billing:GetBillingView` |
| `GetContractInformation` | not listed | `billing:GetContractInformation` |
| `GetCreditAllocationHistory` | not listed | `billing:GetCreditAllocationHistory` |
| `GetCredits` | not listed | `billing:GetCredits`, `aws-portal:ViewBilling` |
| `GetEnterpriseSupportChargeSummary` | not listed | `billing:GetEnterpriseSupportChargeSummary` |
| `GetEnterpriseSupportContractDetails` | not listed | `billing:GetEnterpriseSupportContractDetails` |
| `GetResourcePolicy` | not listed | `billing:GetResourcePolicy` |
| `ListBillingViewSegments` | not listed | `billing:ListBillingViewSegments` |
| `ListBillingViews` | not listed | `billing:ListBillingViews` |
| `ListBusinessSupportAccountCharges` | not listed | `billing:ListBusinessSupportAccountCharges` |
| `ListBusinessSupportSubscriptionHistory` | not listed | `billing:ListBusinessSupportSubscriptionHistory` |
| `ListContracts` | not listed | `billing:ListContracts` |
| `ListContractualInvestmentAttestations` | not listed | `billing:ListContractualInvestmentAttestations` |
| `ListContractualInvestmentSummaries` | not listed | `billing:ListContractualInvestmentSummaries` |
| `ListContractualInvestments` | not listed | `billing:ListContractualInvestments` |
| `ListEnterpriseSupportLinkedAccountCharges` | not listed | `billing:ListEnterpriseSupportLinkedAccountCharges` |
| `ListSourceViewsForBillingView` | not listed | `billing:ListSourceViewsForBillingView` |
| `ListTagsForResource` | not listed | `billing:ListTagsForResource` |
| `RedeemCredits` | not listed | `billing:RedeemCredits`, `aws-portal:ModifyBilling` |
| `SplitCredit` | not listed | `billing:SplitCredit` |
| `TagResource` | not listed | `billing:TagResource` |
| `TransferCredit` | not listed | `billing:TransferCredit` |
| `UntagResource` | not listed | `billing:UntagResource` |
| `UpdateBillingPreferences` | not listed | `billing:UpdateBillingPreferences`, `aws-portal:ModifyBilling` |
| `UpdateBillingView` | not listed | `billing:UpdateBillingView` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_billing.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/security-iam.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/security-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
