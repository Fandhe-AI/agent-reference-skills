---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm-pca.html
---

# AWS Private Certificate Authority IAM actions, resources and condition keys (`acm-pca`)

## Signature / Usage

Use `acm-pca:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `acm-pca` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/privateca/latest/userguide/auth-CustManagedPolicies.html (lines 29-38 of its Markdown twin https://docs.aws.amazon.com/privateca/latest/userguide/auth-CustManagedPolicies.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
   {
      "Version":"2012-10-17",
      "Statement":[
         {
            "Effect":"Allow",
            "Action":"acm-pca:CreateCertificateAuthorityAuditReport",
            "Resource":"*"
         }
      ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `acm-pca:CreateCertificateAuthority` | Grants permission to create an AWS Private CA and its associated private key and configuration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `acm-pca:CreateCertificateAuthorityAssociation` | Grants permission to associate a service-affiliated AWS Private CA with a resource of the affiliated service | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:CreateCertificateAuthorityAuditReport` | Grants permission to create an audit report for an AWS Private CA | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:CreateCertificateAuthorityReplica` | Grants permission to create a replica of a multi-Region AWS Private CA in another Region, including each replica that BatchCreateCertificateAuthorityReplica creates | Write | certificate-authority\* | `acm-pca:ReplicaRegion`, `aws:ResourceTag/${TagKey}` |
| `acm-pca:CreatePermission` | Grants permission to create a permission for an AWS Private CA | Permissions management, Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DeleteCertificateAuthority` | Grants permission to delete an AWS Private CA and its associated private key and configuration | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DeleteCertificateAuthorityAssociation` | Grants permission to delete an association between a service-affiliated AWS Private CA and a resource of the affiliated service | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DeletePermission` | Grants permission to delete a permission for an AWS Private CA | Permissions management, Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DeletePolicy` | Grants permission to delete the policy for an AWS Private CA | Permissions management, Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DescribeCertificateAuthority` | Grants permission to return a list of the configuration and status fields contained in the specified AWS Private CA | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:DescribeCertificateAuthorityAuditReport` | Grants permission to return the status and information about an AWS Private CA audit report | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:GetCertificate` | Grants permission to retrieve an AWS Private CA certificate and certificate chain for the certificate authority specified by an ARN | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:GetCertificateAuthorityCertificate` | Grants permission to retrieve an AWS Private CA certificate and certificate chain for the certificate authority specified by an ARN | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:GetCertificateAuthorityCsr` | Grants permission to retrieve an AWS Private CA certificate signing request (CSR) for the certificate-authority specified by an ARN | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:GetPolicy` | Grants permission to retrieve the policy on an AWS Private CA | Read | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:ImportCertificateAuthorityCertificate` | Grants permission to import an SSL/TLS certificate into AWS Private CA for use as the CA certificate of an AWS Private CA | Write | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:IssueCertificate` | Grants permission to issue an AWS Private CA certificate | Write | certificate-authority\* | `acm-pca:TemplateArn`, `acm-pca:x509Ext/BasicConstraints/CA`, `acm-pca:x509Ext/BasicConstraints/critical`, `acm-pca:x509Ext/BasicConstraints/pathLen`, `acm-pca:x509Ext/BasicConstraints/present`, `acm-pca:x509Ext/ExtendedKeyUsage`, `acm-pca:x509Ext/ExtendedKeyUsage/count`, `acm-pca:x509Ext/ExtendedKeyUsage/critical`, `acm-pca:x509Ext/ExtendedKeyUsage/present`, `acm-pca:x509Ext/KeyUsage`, `acm-pca:x509Ext/KeyUsage/critical`, `acm-pca:x509Ext/KeyUsage/present`, `acm-pca:x509Key/algorithm`, `acm-pca:x509Key/curve`, `acm-pca:x509Key/namedCurve`, `acm-pca:x509Key/size`, `acm-pca:x509SAN/count`, `acm-pca:x509SAN/critical`, `acm-pca:x509SAN/DNS`, `acm-pca:x509SAN/IP`, `acm-pca:x509SAN/Name/CN`, `acm-pca:x509SAN/OtherName/${OID}`, `acm-pca:x509SAN/present`, `acm-pca:x509SAN/RFC822`, `acm-pca:x509SAN/URI`, `acm-pca:x509Signature/algorithm`, `acm-pca:x509Subject/C`, `acm-pca:x509Subject/CN`, `acm-pca:x509Subject/empty`, `acm-pca:x509Subject/O`, `acm-pca:x509Subject/OU`, `acm-pca:x509Validity/durationDays`, `acm-pca:x509Validity/durationHours`, `acm-pca:x509Validity/notAfter`, `acm-pca:x509Validity/notBefore`, `aws:ResourceTag/${TagKey}` |
| `acm-pca:ListCertificateAuthorities` | Grants permission to retrieve a list of the AWS Private CA certificate authority ARNs, and a summary of the status of each CA in the calling account | List | not listed | not listed |
| `acm-pca:ListCertificateAuthorityAssociations` | Grants permission to list the associations of a service-affiliated AWS Private CA | List | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
| `acm-pca:ListCertificateAuthorityReplicas` | Grants permission to list the replicas of a multi-Region AWS Private CA | List | certificate-authority\* | `aws:ResourceTag/${TagKey}` |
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
| `acm-pca:ReplicaRegion` | Filters access by the AWS Region in which a replica of a multi-Region CA is created | String |
| `acm-pca:TemplateArn` | Filters access by the arn of the certificate template used in Issue Certificate request | ARN |
| `acm-pca:x509Ext/BasicConstraints/CA` | Filters access by the CA flag in the Basic Constraints extension of the To-Be-Signed certificate | Bool |
| `acm-pca:x509Ext/BasicConstraints/critical` | Filters access by whether the Basic Constraints extension is marked critical in the To-Be-Signed certificate | Bool |
| `acm-pca:x509Ext/BasicConstraints/pathLen` | Filters access by the path length constraint in the Basic Constraints extension of the To-Be-Signed certificate | Numeric |
| `acm-pca:x509Ext/BasicConstraints/present` | Filters access by whether the Basic Constraints extension is present in the To-Be-Signed certificate | Bool |
| `acm-pca:x509Ext/ExtendedKeyUsage` | Filters access by the Extended Key Usage purposes, as OIDs and RFC 5280 names, in the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509Ext/ExtendedKeyUsage/count` | Filters access by the number of Extended Key Usage purposes in the To-Be-Signed certificate | Numeric |
| `acm-pca:x509Ext/ExtendedKeyUsage/critical` | Filters access by whether the Extended Key Usage extension is marked critical in the To-Be-Signed certificate | Bool |
| `acm-pca:x509Ext/ExtendedKeyUsage/present` | Filters access by whether the Extended Key Usage extension is present in the To-Be-Signed certificate | Bool |
| `acm-pca:x509Ext/KeyUsage` | Filters access by the Key Usage values in the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509Ext/KeyUsage/critical` | Filters access by whether the Key Usage extension is marked critical in the To-Be-Signed certificate | Bool |
| `acm-pca:x509Ext/KeyUsage/present` | Filters access by whether the Key Usage extension is present in the To-Be-Signed certificate | Bool |
| `acm-pca:x509Key/algorithm` | Filters access by the public key algorithm in the To-Be-Signed certificate | String |
| `acm-pca:x509Key/curve` | Filters access by the elliptic curve name for EC and SM2 keys in the To-Be-Signed certificate, whether the curve is designated by OID or by explicit parameters that match a named curve | String |
| `acm-pca:x509Key/namedCurve` | Filters access by whether the EC or SM2 public key in the To-Be-Signed certificate designates its curve by a named curve OID rather than by explicit parameters | Bool |
| `acm-pca:x509Key/size` | Filters access by the public key size in bits in the To-Be-Signed certificate | Numeric |
| `acm-pca:x509SAN/DNS` | Filters access by the DNS names in the Subject Alternative Name extension of the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509SAN/IP` | Filters access by the IP addresses in the Subject Alternative Name extension of the To-Be-Signed certificate | ArrayOfIPAddress |
| `acm-pca:x509SAN/Name/CN` | Filters access by the Directory Name Common Name in the Subject Alternative Name extension of the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509SAN/OtherName/${OID}` | Filters access by the OtherName values keyed by type-id OID in the Subject Alternative Name extension of the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509SAN/RFC822` | Filters access by the email addresses in the Subject Alternative Name extension of the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509SAN/URI` | Filters access by the URIs in the Subject Alternative Name extension of the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509SAN/count` | Filters access by the number of Subject Alternative Name entries in the To-Be-Signed certificate | Numeric |
| `acm-pca:x509SAN/critical` | Filters access by whether the Subject Alternative Name extension is marked critical in the To-Be-Signed certificate | Bool |
| `acm-pca:x509SAN/present` | Filters access by whether the Subject Alternative Name extension is present in the To-Be-Signed certificate | Bool |
| `acm-pca:x509Signature/algorithm` | Filters access by the signature algorithm in the To-Be-Signed certificate | String |
| `acm-pca:x509Subject/C` | Filters access by the Subject Country in the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509Subject/CN` | Filters access by the Subject Common Name in the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509Subject/O` | Filters access by the Subject Organization in the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509Subject/OU` | Filters access by the Subject Organizational Unit in the To-Be-Signed certificate | ArrayOfString |
| `acm-pca:x509Subject/empty` | Filters access by whether the Subject has no populated relative distinguished name in the To-Be-Signed certificate | Bool |
| `acm-pca:x509Validity/durationDays` | Filters access by the validity period duration in days of the To-Be-Signed certificate | Numeric |
| `acm-pca:x509Validity/durationHours` | Filters access by the validity period duration in hours of the To-Be-Signed certificate | Numeric |
| `acm-pca:x509Validity/notAfter` | Filters access by the validity end date in the To-Be-Signed certificate | Date |
| `acm-pca:x509Validity/notBefore` | Filters access by the validity start date in the To-Be-Signed certificate | Date |
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchCreateCertificateAuthorityReplica` | not listed | `acm-pca:CreateCertificateAuthorityReplica` |
| `CreateCertificateAuthority` | not listed | `acm-pca:CreateCertificateAuthority`, `acm-pca:TagCertificateAuthority` |
| `CreateCertificateAuthorityAssociation` | not listed | `acm-pca:CreateCertificateAuthorityAssociation` |
| `CreateCertificateAuthorityAuditReport` | not listed | `acm-pca:CreateCertificateAuthorityAuditReport` |
| `CreateCertificateAuthorityReplica` | not listed | `acm-pca:CreateCertificateAuthorityReplica` |
| `CreatePermission` | not listed | `acm-pca:CreatePermission` |
| `DeleteCertificateAuthority` | not listed | `acm-pca:DeleteCertificateAuthority` |
| `DeleteCertificateAuthorityAssociation` | not listed | `acm-pca:DeleteCertificateAuthorityAssociation` |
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
| `ListCertificateAuthorityAssociations` | not listed | `acm-pca:ListCertificateAuthorityAssociations` |
| `ListCertificateAuthorityReplicas` | not listed | `acm-pca:ListCertificateAuthorityReplicas` |
| `ListPermissions` | not listed | `acm-pca:ListPermissions` |
| `ListTags` | not listed | `acm-pca:ListTags` |
| `PutPolicy` | not listed | `acm-pca:PutPolicy` |
| `RestoreCertificateAuthority` | not listed | `acm-pca:RestoreCertificateAuthority` |
| `RevokeCertificate` | not listed | `acm-pca:RevokeCertificate` |
| `TagCertificateAuthority` | not listed | `acm-pca:TagCertificateAuthority` |
| `UntagCertificateAuthority` | not listed | `acm-pca:UntagCertificateAuthority` |
| `UpdateCertificateAuthority` | not listed | `acm-pca:UpdateCertificateAuthority` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm-pca.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/privateca/latest/userguide/auth-CustManagedPolicies.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/privateca/latest/userguide/auth-CustManagedPolicies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
