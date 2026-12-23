# AWS Certificate Manager Private Certificate Authority API (acm-pca)

| Name | Description | Path |
|---|---|---|
| `BatchCreateCertificateAuthorityReplica` | Creates replicas of an `ACTIVE` multi-Region private certificate authority (CA) in up to 20 Amazon Web Services Regions. | [operations-1.md](operations-1.md#batchcreatecertificateauthorityreplica) |
| `CreateCertificateAuthority` | Creates a root or subordinate private certificate authority (CA). | [operations-1.md](operations-1.md#createcertificateauthority) |
| `CreateCertificateAuthorityAssociation` | Associates an Amazon Web Services resource with a service-affiliated private certificate authority (CA), authorizing ... | [operations-1.md](operations-1.md#createcertificateauthorityassociation) |
| `CreateCertificateAuthorityAuditReport` | Creates an audit report that lists every time that your CA private key is used to issue a certificate. | [operations-1.md](operations-1.md#createcertificateauthorityauditreport) |
| `CreateCertificateAuthorityReplica` | Creates a replica of an `ACTIVE` multi-Region private certificate authority (CA) in the Amazon Web Services Region that ... | [operations-1.md](operations-1.md#createcertificateauthorityreplica) |
| `CreatePermission` | Grants one or more permissions on a private CA to the Certificate Manager (ACM) service principal (`acm.amazonaws.com`). | [operations-1.md](operations-1.md#createpermission) |
| `DeleteCertificateAuthority` | Deletes a private certificate authority (CA). | [operations-1.md](operations-1.md#deletecertificateauthority) |
| `DeleteCertificateAuthorityAssociation` | Removes the association between an Amazon Web Services resource and a service-affiliated private certificate authority ... | [operations-1.md](operations-1.md#deletecertificateauthorityassociation) |
| `DeletePermission` | Revokes permissions on a private CA granted to the Certificate Manager (ACM) service principal (acm.amazonaws.com). | [operations-1.md](operations-1.md#deletepermission) |
| `DeletePolicy` | Deletes the resource-based policy attached to a private CA. | [operations-1.md](operations-1.md#deletepolicy) |
| `DescribeCertificateAuthority` | Lists information about your private certificate authority (CA) or one that has been shared with you. | [operations-1.md](operations-1.md#describecertificateauthority) |
| `DescribeCertificateAuthorityAuditReport` | Lists information about a specific audit report created by calling the CreateCertificateAuthorityAuditReport action. | [operations-1.md](operations-1.md#describecertificateauthorityauditreport) |
| `GetCertificate` | Retrieves a certificate from your private CA or one that has been shared with you. | [operations-1.md](operations-1.md#getcertificate) |
| `GetCertificateAuthorityCertificate` | Retrieves the certificate and certificate chain for your private certificate authority (CA) or one that has been shared ... | [operations-1.md](operations-1.md#getcertificateauthoritycertificate) |
| `GetCertificateAuthorityCsr` | Retrieves the certificate signing request (CSR) for your private certificate authority (CA). | [operations-1.md](operations-1.md#getcertificateauthoritycsr) |
| `GetPolicy` | Retrieves the resource-based policy attached to a private CA. | [operations-1.md](operations-1.md#getpolicy) |
| `ImportCertificateAuthorityCertificate` | Imports a signed private CA certificate into Amazon Web Services Private CA. | [operations-1.md](operations-1.md#importcertificateauthoritycertificate) |
| `IssueCertificate` | Uses your private certificate authority (CA), or one that has been shared with you, to issue a client certificate. | [operations-1.md](operations-1.md#issuecertificate) |
| `ListCertificateAuthorities` | Lists the private certificate authorities that you created by using the CreateCertificateAuthority action. | [operations-1.md](operations-1.md#listcertificateauthorities) |
| `ListCertificateAuthorityAssociations` | Lists the resource associations for a service-affiliated private certificate authority (CA). | [operations-1.md](operations-1.md#listcertificateauthorityassociations) |
| `ListCertificateAuthorityReplicas` | Lists the replicas of a multi-Region private certificate authority (CA). | [operations-1.md](operations-1.md#listcertificateauthorityreplicas) |
| `ListPermissions` | List all permissions on a private CA, if any, granted to the Certificate Manager (ACM) service principal ... | [operations-1.md](operations-1.md#listpermissions) |
| `ListTags` | Lists the tags, if any, that are associated with your private CA or one that has been shared with you. | [operations-1.md](operations-1.md#listtags) |
| `PutPolicy` | Attaches a resource-based policy to a private CA. | [operations-1.md](operations-1.md#putpolicy) |
| `RestoreCertificateAuthority` | Restores a certificate authority (CA) that is in the `DELETED` state. | [operations-1.md](operations-1.md#restorecertificateauthority) |
| `RevokeCertificate` | Revokes a certificate that was issued inside Amazon Web Services Private CA. | [operations-1.md](operations-1.md#revokecertificate) |
| `TagCertificateAuthority` | Adds one or more tags to your private CA. | [operations-1.md](operations-1.md#tagcertificateauthority) |
| `UntagCertificateAuthority` | Remove one or more tags from your private CA. | [operations-1.md](operations-1.md#untagcertificateauthority) |
| `UpdateCertificateAuthority` | Updates the status or configuration of a private certificate authority (CA). | [operations-1.md](operations-1.md#updatecertificateauthority) |
| Data types | Structures, unions, enums and errors referenced by the operations of `acm-pca`. | [shapes-1.md](shapes-1.md) |
