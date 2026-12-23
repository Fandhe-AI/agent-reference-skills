---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53domains.html
---

# Amazon Route 53 Domains IAM actions, resources and condition keys (`route53domains`)

## Signature / Usage

Use `route53domains:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `route53domains` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.html (lines 225-239 of its Markdown twin https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "route53domains:Get*",
                "route53domains:List*"
            ],
            "Resource": [
                "*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `route53domains:AcceptDomainTransferFromAnotherAwsAccount` | Grants permission to accept the transfer of a domain from another AWS account to the current AWS account | Write | not listed | not listed |
| `route53domains:AssociateDelegationSignerToDomain` | Grants permission to associate a new delegation signer to a domain | Write | not listed | not listed |
| `route53domains:CancelDomainTransferToAnotherAwsAccount` | Grants permission to cancel the transfer of a domain from the current AWS account to another AWS account | Write | not listed | not listed |
| `route53domains:CheckDomainAvailability` | Grants permission to check the availability of one domain name | Read | not listed | not listed |
| `route53domains:CheckDomainTransferability` | Grants permission to check whether a domain name can be transferred to Amazon Route 53 | Read | not listed | not listed |
| `route53domains:DeleteDomain` | Grants permission to delete domains | Write | not listed | not listed |
| `route53domains:DeleteTagsForDomain` | Grants permission to delete the specified tags for a domain | Tagging, Write | not listed | not listed |
| `route53domains:DisableDomainAutoRenew` | Grants permission to configure Amazon Route 53 to automatically renew the specified domain before the domain registration expires | Write | not listed | not listed |
| `route53domains:DisableDomainTransferLock` | Grants permission to remove the transfer lock on the domain (specifically the clientTransferProhibited status) to allow domain transfers | Write | not listed | not listed |
| `route53domains:DisassociateDelegationSignerFromDomain` | Grants permission to disassociate an existing delegation signer from a domain | Write | not listed | not listed |
| `route53domains:EnableDomainAutoRenew` | Grants permission to configure Amazon Route 53 to automatically renew the specified domain before the domain registration expires | Write | not listed | not listed |
| `route53domains:EnableDomainTransferLock` | Grants permission to set the transfer lock on the domain (specifically the clientTransferProhibited status) to prevent domain transfers | Write | not listed | not listed |
| `route53domains:GetContactReachabilityStatus` | Grants permission to get information about whether the registrant contact has responded for operations that require confirmation that the email address for the registrant contact is valid, such as registering a new domain | Read | not listed | not listed |
| `route53domains:GetDomainDetail` | Grants permission to get detailed information about a domain | Read | not listed | not listed |
| `route53domains:GetDomainPrices` | Grants permission to get the prices of operations for the given domain name | Read | not listed | not listed |
| `route53domains:GetDomainSuggestions` | Grants permission to get a list of suggested domain names given a string, which can either be a domain name or simply a word or phrase (without spaces) | Read | not listed | not listed |
| `route53domains:GetOperationDetail` | Grants permission to get the current status of an operation that is not completed | Read | not listed | not listed |
| `route53domains:ListDomains` | Grants permission to list all the domain names registered with Amazon Route 53 for the current AWS account | List | not listed | not listed |
| `route53domains:ListOperations` | Grants permission to list the operation IDs of operations that are not yet complete | List | not listed | not listed |
| `route53domains:ListPrices` | Grants permission to list the prices of operations for TLDs | List | not listed | not listed |
| `route53domains:ListTagsForDomain` | Grants permission to list all the tags that are associated with the specified domain | Read | not listed | not listed |
| `route53domains:PushDomain` | Grants permission to change the IPS tag of .uk domain to initiate a transfer process from Route 53 to another registrar | Write | not listed | not listed |
| `route53domains:RegisterDomain` | Grants permission to register domains | Write | not listed | not listed |
| `route53domains:RejectDomainTransferFromAnotherAwsAccount` | Grants permission to reject the transfer of a domain from another AWS account to the current AWS account | Write | not listed | not listed |
| `route53domains:RenewDomain` | Grants permission to renew domains for the specified number of years | Write | not listed | not listed |
| `route53domains:ResendContactReachabilityEmail` | Grants permission to resend the confirmation email to the current email address for the registrant contact for operations that require confirmation that the email address for the registrant contact is valid, such as registering a new domain | Write | not listed | not listed |
| `route53domains:ResendOperationAuthorization` | Grants permission to resend the operation authorization | Write | not listed | not listed |
| `route53domains:RestoreDomain` | Grants permission to restore domains | Write | not listed | not listed |
| `route53domains:RetrieveDomainAuthCode` | Grants permission to get the AuthCode for the domain | Write | not listed | not listed |
| `route53domains:TransferDomain` | Grants permission to transfer a domain from another registrar to Amazon Route 53 | Write | not listed | not listed |
| `route53domains:TransferDomainToAnotherAwsAccount` | Grants permission to transfer a domain from the current AWS account to another AWS account | Write | not listed | not listed |
| `route53domains:UpdateDomainContact` | Grants permission to update the contact information for domain | Write | not listed | not listed |
| `route53domains:UpdateDomainContactPrivacy` | Grants permission to update the domain contact privacy setting | Write | not listed | not listed |
| `route53domains:UpdateDomainNameservers` | Grants permission to replace the current set of name servers for a domain with the specified set of name servers | Write | not listed | not listed |
| `route53domains:UpdateTagsForDomain` | Grants permission to add or update tags for a specified domain | Tagging, Write | not listed | not listed |
| `route53domains:ViewBilling` | Grants permission to get all the domain-related billing records for the current AWS account for a specified period | Read | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptDomainTransferFromAnotherAwsAccount` | not listed | `route53domains:AcceptDomainTransferFromAnotherAwsAccount` |
| `AssociateDelegationSignerToDomain` | not listed | `route53domains:AssociateDelegationSignerToDomain` |
| `CancelDomainTransferToAnotherAwsAccount` | not listed | `route53domains:CancelDomainTransferToAnotherAwsAccount` |
| `CheckDomainAvailability` | not listed | `route53domains:CheckDomainAvailability` |
| `CheckDomainTransferability` | not listed | `route53domains:CheckDomainTransferability` |
| `DeleteDomain` | not listed | `route53domains:DeleteDomain` |
| `DeleteTagsForDomain` | not listed | `route53domains:DeleteTagsForDomain` |
| `DisableDomainAutoRenew` | not listed | `route53domains:DisableDomainAutoRenew` |
| `DisableDomainTransferLock` | not listed | `route53domains:DisableDomainTransferLock` |
| `DisassociateDelegationSignerFromDomain` | not listed | `route53domains:DisassociateDelegationSignerFromDomain` |
| `EnableDomainAutoRenew` | not listed | `route53domains:EnableDomainAutoRenew` |
| `EnableDomainTransferLock` | not listed | `route53domains:EnableDomainTransferLock` |
| `GetContactReachabilityStatus` | not listed | `route53domains:GetContactReachabilityStatus` |
| `GetDomainDetail` | not listed | `route53domains:GetDomainDetail` |
| `GetDomainPrices` | not listed | `route53domains:GetDomainPrices` |
| `GetDomainSuggestions` | not listed | `route53domains:GetDomainSuggestions` |
| `GetOperationDetail` | not listed | `route53domains:GetOperationDetail` |
| `ListDomains` | not listed | `route53domains:ListDomains` |
| `ListOperations` | not listed | `route53domains:ListOperations` |
| `ListPrices` | not listed | `route53domains:ListPrices` |
| `ListTagsForDomain` | not listed | `route53domains:ListTagsForDomain` |
| `PushDomain` | not listed | `route53domains:PushDomain` |
| `RegisterDomain` | not listed | `route53domains:RegisterDomain`, `route53:CreateHostedZone` |
| `RejectDomainTransferFromAnotherAwsAccount` | not listed | `route53domains:RejectDomainTransferFromAnotherAwsAccount` |
| `RenewDomain` | not listed | `route53domains:RenewDomain` |
| `ResendContactReachabilityEmail` | not listed | `route53domains:ResendContactReachabilityEmail` |
| `ResendOperationAuthorization` | not listed | `route53domains:ResendOperationAuthorization` |
| `RestoreDomain` | not listed | `route53domains:RestoreDomain` |
| `RetrieveDomainAuthCode` | not listed | `route53domains:RetrieveDomainAuthCode` |
| `TransferDomain` | not listed | `route53domains:TransferDomain` |
| `TransferDomainToAnotherAwsAccount` | not listed | `route53domains:TransferDomainToAnotherAwsAccount` |
| `UpdateDomainContact` | not listed | `route53domains:UpdateDomainContact` |
| `UpdateDomainContactPrivacy` | not listed | `route53domains:UpdateDomainContactPrivacy` |
| `UpdateDomainNameservers` | not listed | `route53domains:UpdateDomainNameservers` |
| `UpdateTagsForDomain` | not listed | `route53domains:UpdateTagsForDomain` |
| `ViewBilling` | not listed | `route53domains:ViewBilling` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53domains.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
