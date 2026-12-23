---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm.html
---

# AWS Certificate Manager IAM actions, resources and condition keys (`acm`)

## Signature / Usage

Use `acm:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `acm` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/acm/latest/userguide/security_iam_id-based-policy-examples.html (lines 156-163 of its Markdown twin https://docs.aws.amazon.com/acm/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Action": "acm:GetCertificate",
        "Resource": "arn:aws:acm:us-east-1:123456789012:certificate/certificate_ID"
    }
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `acm:AddTagsToCertificate` | Grants permission to add one or more tags to a certificate | Tagging, Write | certificate\* | `acm:CertificateKeyPairOrigin`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm:CreateAcmeDomainValidation` | Grants permission to create an ACME domain validation | Write | acme-endpoint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm:CreateAcmeEndpoint` | Grants permission to create an ACME endpoint | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `acm:CreateAcmeExternalAccountBinding` | Grants permission to create an ACME external account binding | Write | acme-endpoint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm:CreateTimeStamp` | Grants permission to create an RFC 3161 timestamp token over a submitted message digest | Write | not listed | not listed |
| `acm:DeleteAcmeDomainValidation` | Grants permission to delete an ACME domain validation | Write | acme-domain-validation\* | `aws:ResourceTag/${TagKey}` |
| `acm:DeleteAcmeEndpoint` | Grants permission to delete an ACME endpoint | Write | acme-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `acm:DeleteAcmeExternalAccountBinding` | Grants permission to delete an ACME external account binding | Write | acme-external-account-binding\* | `aws:ResourceTag/${TagKey}` |
| `acm:DeleteCertificate` | Grants permission to delete a certificate and its associated private key | Write | certificate\* | `acm:CertificateKeyPairOrigin`, `aws:ResourceTag/${TagKey}` |
| `acm:DeleteMemberCertificate` | Grants permission to delete a certificate in a member account | Write | not listed | `acm:MemberAccountId`, `acm:MemberRegion`, `acm:MemberResourceArn` |
| `acm:DeleteMemberCertificateAuthority` | Grants permission to delete a certificate authority in a member account | Write | not listed | `acm:MemberAccountId`, `acm:MemberRegion`, `acm:MemberResourceArn` |
| `acm:DescribeAcmeAccount` | Grants permission to retrieve details of an ACME account | Read | acme-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `acm:DescribeAcmeDomainValidation` | Grants permission to retrieve details of an ACME domain validation | Read | acme-domain-validation\* | `aws:ResourceTag/${TagKey}` |
| `acm:DescribeAcmeEndpoint` | Grants permission to retrieve details of an ACME endpoint | Read | acme-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `acm:DescribeAcmeExternalAccountBinding` | Grants permission to retrieve details of an ACME external account binding | Read | acme-external-account-binding\* | `aws:ResourceTag/${TagKey}` |
| `acm:DescribeCertificate` | Grants permission to retreive a certificates and its metadata | Read | certificate\* | `aws:ResourceTag/${TagKey}` |
| `acm:ExportCertificate` | Grants permission to export an exportable certificate for use anywhere | Read | certificate\* | `acm:DomainNames`, `aws:ResourceTag/${TagKey}` |
| `acm:GetAccountConfiguration` | Grants permission to retrieve account level configuration from AWS Certificate Manager | Read | not listed | not listed |
| `acm:GetAcmeExternalAccountBindingCredentials` | Grants permission to retrieve credentials for an ACME external account binding | Read | acme-external-account-binding\* | `aws:ResourceTag/${TagKey}` |
| `acm:GetCertificate` | Grants permission to retrieve a certificate and certificate chain for a certificate ARN | Read | certificate\* | `aws:ResourceTag/${TagKey}` |
| `acm:GetInventoryConfiguration` | Grants permission to retrieve the certificate inventory configuration for the organization | Read | not listed | not listed |
| `acm:GetInventoryInsights` | Grants permission to retrieve certificate inventory insights for the organization | Read | not listed | not listed |
| `acm:ImportCertificate` | Grants permission to import a 3rd party certificate into AWS Certificate Manager (ACM) | Write | certificate\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm:ListAcmeAccounts` | Grants permission to list ACME accounts | List | acme-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `acm:ListAcmeDomainValidations` | Grants permission to list ACME domain validations | List | acme-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `acm:ListAcmeEndpoints` | Grants permission to list ACME endpoints | List | not listed | not listed |
| `acm:ListAcmeExternalAccountBindings` | Grants permission to list ACME external account bindings | List | acme-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `acm:ListCertificateDomainValidations` | Grants permission to list domain validation methods for a certificate | List | certificate\* | `aws:ResourceTag/${TagKey}` |
| `acm:ListCertificates` | Grants permission to retrieve a list of certificates for specific certificate parameters | List | not listed | not listed |
| `acm:ListInventoryFindings` | Grants permission to retrieve certificate inventory health findings for the organization | Read | not listed | not listed |
| `acm:ListInventoryRelatedResources` | Grants permission to list related resources for a certificate in the organization inventory | List | not listed | not listed |
| `acm:ListInventoryUsages` | Grants permission to list certificate usages in the organization inventory | List | not listed | not listed |
| `acm:ListTagsForCertificate` | Grants permission to lists the tags that have been associated with a certificate | Read | certificate\* | `aws:ResourceTag/${TagKey}` |
| `acm:ListTagsForResource` | Grants permission to list tags for a resource | Read | acme-domain-validation, acme-endpoint, acme-external-account-binding | `aws:ResourceTag/${TagKey}` |
| `acm:PutAccountConfiguration` | Grants permission to update account level configuration in AWS Certificate Manager | Write | not listed | not listed |
| `acm:PutInventoryConfiguration` | Grants permission to update the certificate inventory configuration for the organization | Write | not listed | not listed |
| `acm:RemoveTagsFromCertificate` | Grants permission to remove one or more tags from a certificate | Tagging, Write | certificate\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm:RenewCertificate` | Grants permission to renew an eligible private certificate | Write | certificate\* | `aws:ResourceTag/${TagKey}` |
| `acm:RenewMemberCertificate` | Grants permission to renew a certificate in a member account | Write | not listed | `acm:MemberAccountId`, `acm:MemberRegion`, `acm:MemberResourceArn` |
| `acm:RequestCertificate` | Grants permission to requests a public or private certificate | Write | not listed | `acm:CertificateAuthority`, `acm:CertificateKeyPairOrigin`, `acm:CertificateTransparencyLogging`, `acm:DomainNames`, `acm:Export`, `acm:KeyAlgorithm`, `acm:ValidationMethod`, `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `acm:ResendValidationEmail` | Grants permission to resend an email to request domain ownership validation | Write | certificate\* | `aws:ResourceTag/${TagKey}` |
| `acm:RestoreMemberCertificateAuthority` | Grants permission to restore a certificate authority in a member account | Write | not listed | `acm:MemberAccountId`, `acm:MemberRegion`, `acm:MemberResourceArn` |
| `acm:RevokeAcmeAccount` | Grants permission to revoke an ACME account | Write | acme-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `acm:RevokeAcmeExternalAccountBinding` | Grants permission to revoke an ACME external account binding | Write | acme-external-account-binding\* | `aws:ResourceTag/${TagKey}` |
| `acm:RevokeCertificate` | Grants permission to revoke an exportable certificate | Write | certificate\* | `acm:CertificateKeyPairOrigin`, `acm:DomainNames`, `aws:ResourceTag/${TagKey}` |
| `acm:RevokeMemberCertificate` | Grants permission to revoke a certificate in a member account | Write | not listed | `acm:MemberAccountId`, `acm:MemberRegion`, `acm:MemberResourceArn` |
| `acm:RevokeMemberIssuedCertificate` | Grants permission to revoke a certificate issued by a certificate authority in a member account | Write | not listed | `acm:MemberAccountId`, `acm:MemberRegion`, `acm:MemberResourceArn` |
| `acm:SearchCertificates` | Grants permission to retrieve a list of certificates matching search criteria | List | not listed | not listed |
| `acm:SearchInventory` | Grants permission to search certificate inventory across the organization | List | not listed | not listed |
| `acm:TagResource` | Grants permission to add tags to a resource | Tagging, Write | acme-domain-validation, acme-endpoint, acme-external-account-binding | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | acme-domain-validation, acme-endpoint, acme-external-account-binding | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm:UpdateAcmeDomainValidation` | Grants permission to update an ACME domain validation | Write | acme-domain-validation\* | `aws:ResourceTag/${TagKey}` |
| `acm:UpdateAcmeEndpoint` | Grants permission to update an ACME endpoint | Write | acme-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `acm:UpdateCertificate` | Grants permission to update a certificate | Write | certificate\* | `acm:CertificateKeyPairOrigin`, `aws:ResourceTag/${TagKey}` |
| `acm:UpdateCertificateOptions` | Grants permission to update a certificate configuration. Use this to specify whether to opt in to or out of certificate transparency logging or to update the certificate domain validation method | Write | certificate\* | `acm:ValidationMethod`, `aws:ResourceTag/${TagKey}` |
| `acm:UpdateMemberCertificateAuthority` | Grants permission to update a certificate authority in a member account | Write | not listed | `acm:MemberAccountId`, `acm:MemberRegion`, `acm:MemberResourceArn` |
| `acm:UpdateMemberCertificateOptions` | Grants permission to update certificate options in a member account | Write | not listed | `acm:MemberAccountId`, `acm:MemberRegion`, `acm:MemberResourceArn` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `acme-domain-validation` | `arn:${Partition}:acm:${Region}:${Account}:acme-endpoint/${AcmeEndpointId}/acme-domain-validation/${AcmeDomainValidationId}` | `aws:ResourceTag/${TagKey}` |
| `acme-endpoint` | `arn:${Partition}:acm:${Region}:${Account}:acme-endpoint/${AcmeEndpointId}` | `aws:ResourceTag/${TagKey}` |
| `acme-external-account-binding` | `arn:${Partition}:acm:${Region}:${Account}:acme-endpoint/${AcmeEndpointId}/acme-external-account-binding/${ExternalAccountBindingId}` | `aws:ResourceTag/${TagKey}` |
| `certificate` | `arn:${Partition}:acm:${Region}:${Account}:certificate/${CertificateId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `acm:CertificateAuthority` | Filters access by certificateAuthority in the request. Can be used to restrict which Certificate Authorites certificates can be issued from | String |
| `acm:CertificateKeyPairOrigin` | Filters access by certificateKeyPairOrigin in the request. Can be used to restrict which certificate provisioning paths are permitted | String |
| `acm:CertificateTransparencyLogging` | Filters access by certificateTransparencyLogging option in the request. Default 'ENABLED' if no key is present in the request | String |
| `acm:DomainNames` | Filters access by domainNames in the request. This key can be used to restrict which domains can be in certificate requests | ArrayOfString |
| `acm:Export` | Filters access by the export option in the request. Can be used to restrict creation of certificates that can be exported | String |
| `acm:KeyAlgorithm` | Filters access by keyAlgorithm in the request | String |
| `acm:MemberAccountId` | Filters access by the account ID of the member account that owns the resource | String |
| `acm:MemberRegion` | Filters access by the AWS Region of the resource in the member account | String |
| `acm:MemberResourceArn` | Filters access by the ARN of the resource in the member account | ARN |
| `acm:ValidationMethod` | Filters access by validationMethod in the request. Default 'EMAIL' if no key is present in the request | String |
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddTagsToCertificate` | not listed | `acm:AddTagsToCertificate` |
| `DeleteCertificate` | not listed | `acm:DeleteCertificate` |
| `DescribeCertificate` | not listed | `acm:DescribeCertificate` |
| `ExportCertificate` | not listed | `acm:ExportCertificate` |
| `GetAccountConfiguration` | not listed | `acm:GetAccountConfiguration` |
| `GetCertificate` | not listed | `acm:GetCertificate` |
| `ImportCertificate` | not listed | `acm:AddTagsToCertificate`, `acm:ImportCertificate` |
| `ListCertificateDomainValidations` | not listed | `acm:ListCertificateDomainValidations` |
| `ListCertificates` | not listed | `acm:ListCertificates` |
| `ListTagsForCertificate` | not listed | `acm:ListTagsForCertificate` |
| `ListTagsForResource` | not listed | `acm:ListTagsForResource` |
| `PutAccountConfiguration` | not listed | `acm:PutAccountConfiguration` |
| `RemoveTagsFromCertificate` | not listed | `acm:RemoveTagsFromCertificate` |
| `RenewCertificate` | not listed | `acm:RenewCertificate` |
| `RequestCertificate` | not listed | `acm:AddTagsToCertificate`, `acm:RequestCertificate` |
| `ResendValidationEmail` | not listed | `acm:ResendValidationEmail` |
| `RevokeCertificate` | not listed | `acm:RevokeCertificate` |
| `SearchCertificates` | not listed | `acm:SearchCertificates` |
| `TagResource` | not listed | `acm:TagResource` |
| `UntagResource` | not listed | `acm:UntagResource` |
| `UpdateCertificateOptions` | not listed | `acm:UpdateCertificateOptions` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/acm/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/acm/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 156-163 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 21 entries for this prefix (the rows of "API operations and the actions they authorize"). For 34 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
