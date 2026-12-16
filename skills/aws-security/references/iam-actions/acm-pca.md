---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm-pca.html
---

# AWS Private Certificate Authority IAM actions, resources and condition keys (`acm-pca`)

## Signature / Usage

Use `acm-pca:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `acm-pca` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `acm-pca:CreateCertificateAuthority` | Grants permission to create an AWS Private CA and its associated private key and configuration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm-pca:CreateCertificateAuthorityAuditReport` | Grants permission to create an audit report for an AWS Private CA | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:CreatePermission` | Grants permission to create a permission for an AWS Private CA | Permissions management, Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DeleteCertificateAuthority` | Grants permission to delete an AWS Private CA and its associated private key and configuration | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DeletePermission` | Grants permission to delete a permission for an AWS Private CA | Permissions management, Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DeletePolicy` | Grants permission to delete the policy for an AWS Private CA | Permissions management, Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DescribeCertificateAuthority` | Grants permission to return a list of the configuration and status fields contained in the specified AWS Private CA | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DescribeCertificateAuthorityAuditReport` | Grants permission to return the status and information about an AWS Private CA audit report | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:GetCertificate` | Grants permission to retrieve an AWS Private CA certificate and certificate chain for the certificate authority specified by an ARN | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:GetCertificateAuthorityCertificate` | Grants permission to retrieve an AWS Private CA certificate and certificate chain for the certificate authority specified by an ARN | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:GetCertificateAuthorityCsr` | Grants permission to retrieve an AWS Private CA certificate signing request (CSR) for the certificate-authority specified by an ARN | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:GetPolicy` | Grants permission to retrieve the policy on an AWS Private CA | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:ImportCertificateAuthorityCertificate` | Grants permission to import an SSL/TLS certificate into AWS Private CA for use as the CA certificate of an AWS Private CA | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:IssueCertificate` | Grants permission to issue an AWS Private CA certificate | Write | certificate-authority\* | `acm-pca:TemplateArn`, `aws:ResourceTag/${TagKey}` |
| `acm-pca:ListCertificateAuthorities` | Grants permission to retrieve a list of the AWS Private CA certificate authority ARNs, and a summary of the status of each CA in the calling account | List | not listed | not listed |
| `acm-pca:ListPermissions` | Grants permission to list the permissions that have been applied to the AWS Private CA certificate authority | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:ListTags` | Grants permission to list the tags that have been applied to the AWS Private CA certificate authority | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:PutPolicy` | Grants permission to put a policy on an AWS Private CA | Permissions management, Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:RestoreCertificateAuthority` | Grants permission to restore an AWS Private CA from the deleted state to the state it was in when deleted | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:RevokeCertificate` | Grants permission to revoke a certificate issued by an AWS Private CA | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:TagCertificateAuthority` | Grants permission to add one or more tags to an AWS Private CA | Tagging, Write | certificate-authority\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm-pca:UntagCertificateAuthority` | Grants permission to remove one or more tags from an AWS Private CA | Tagging, Write | certificate-authority\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm-pca:UpdateCertificateAuthority` | Grants permission to update the configuration of an AWS Private CA | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `certificate-authority` | `arn:${Partition}:acm-pca:${Region}:${Account}:certificate-authority/${CertificateAuthorityId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `acm-pca:TemplateArn` | Filters access by the arn of the certificate template used in Issue Certificate request | ARN |
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateCertificateAuthority` | not listed | `acm-pca:CreateCertificateAuthority`, `acm-pca:TagCertificateAuthority` |
| `CreateCertificateAuthorityAuditReport` | not listed | `acm-pca:CreateCertificateAuthorityAuditReport` |
| `CreatePermission` | not listed | `acm-pca:CreatePermission` |
| `DeleteCertificateAuthority` | not listed | `acm-pca:DeleteCertificateAuthority` |
| `DeletePermission` | not listed | `acm-pca:DeletePermission` |
| `DeletePolicy` | not listed | `acm-pca:DeletePolicy` |
| `DescribeCertificateAuthority` | not listed | `acm-pca:DescribeCertificateAuthority` |
| `DescribeCertificateAuthorityAuditReport` | not listed | `acm-pca:DescribeCertificateAuthorityAuditReport` |
| `GetCertificate` | not listed | `acm-pca:GetCertificate` |
| `GetCertificateAuthorityCertificate` | not listed | `acm-pca:GetCertificateAuthorityCertificate` |
| `GetCertificateAuthorityCsr` | not listed | `acm-pca:GetCertificateAuthorityCsr` |
| `GetPolicy` | not listed | `acm-pca:GetPolicy` |
| `ImportCertificateAuthorityCertificate` | not listed | `acm-pca:ImportCertificateAuthorityCertificate` |
| `IssueCertificate` | not listed | `acm-pca:GetCertificate`, `acm-pca:IssueCertificate` |
| `ListCertificateAuthorities` | not listed | `acm-pca:ListCertificateAuthorities` |
| `ListPermissions` | not listed | `acm-pca:ListPermissions` |
| `ListTags` | not listed | `acm-pca:ListTags` |
| `PutPolicy` | not listed | `acm-pca:PutPolicy` |
| `RestoreCertificateAuthority` | not listed | `acm-pca:RestoreCertificateAuthority` |
| `RevokeCertificate` | not listed | `acm-pca:RevokeCertificate` |
| `TagCertificateAuthority` | not listed | `acm-pca:TagCertificateAuthority` |
| `UntagCertificateAuthority` | not listed | `acm-pca:UntagCertificateAuthority` |
| `UpdateCertificateAuthority` | not listed | `acm-pca:UpdateCertificateAuthority` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm-pca.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `acm-pca:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
