---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm/service/2015-12-08/acm-2015-12-08.json
---

# AWS Certificate Manager data types (acm) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `acm`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm/service/2015-12-08/acm-2015-12-08.json#L8504-L8510 (shape `InventoryExpiryWindowOptions`, lines 8504-8510 of the model file, verbatim):

```json
    "com.amazonaws.acm#InventoryExpiryWindowOptions": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "Options for the EXPIRY_WINDOW aggregate. This aggregate has no options."
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have access required to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccountScope

- Kind: structure
- The accounts to collect from, selected by account ID, by organizational unit, or both. When Mode is INCLUDE or EXCLUDE, AccountIds or OrganizationalUnitIds must list at least one ID. An empty list counts as absent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [AccountScopeMode](shapes-1.md#accountscopemode) | yes |  | How AccountIds and OrganizationalUnitIds are applied. |
| `OrganizationalUnitIds` | list<string> | no | length ..100 | The organizational units to include or exclude. |
| `AccountIds` | list<string> | no | length ..500 | The accounts to include or exclude. |

### AccountScopeMode

- Kind: enum
- How the account and organizational unit lists are applied. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ALL_ACCOUNTS` | Collect from every account in the organization. AccountIds and OrganizationalUnitIds must be absent or empty. |
| `INCLUDE` | Collect only from the listed accounts and organizational units. |
| `EXCLUDE` | Collect from every account except the listed accounts and organizational units. |

### AcmCertificateArnMatch

- Kind: enum
- Which certificates of an ACM certificate a search matches. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `CURRENT` | The certificate the ACM certificate holds now. |
| `ANY` | Every certificate the ACM certificate has held, including the current one and ones a renewal or reimport replaced. |

### AcmCertificateArnPredicate

- Kind: structure
- An ACM certificate ARN, and which of its certificates to match. An ACM certificate holds one certificate at a time, and a renewal or reimport replaces it. - CURRENT matches the certificate it holds now. This is the one ListInventoryRelatedResources reports with AssociationStatus CURRENT. - ANY matches every certificate it has held, including the current one. Both reflect the inventory as of its last update of each certificate. An ARN the inventory has not collected matches nothing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the ACM certificate. |
| `Match` | [AcmCertificateArnMatch](shapes-1.md#acmcertificatearnmatch) | yes |  | Which of the ACM certificate's certificates to match. |

### AcmCertificateExport

- Kind: enum
- Whether a certificate can be exported. For what each value means, see CertificateExport in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AcmCertificateKeyPairOrigin

- Kind: enum
- Where a certificate's key pair came from. For what each value means, see CertificateKeyPairOrigin in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `AWS_MANAGED` |  |
| `ACME` |  |
| `CUSTOMER_PROVIDED` |  |

### AcmCertificateManagedBy

- Kind: enum
- The service that manages a certificate. For what each value means, see CertificateManagedBy in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `CLOUDFRONT` |  |

### AcmCertificateOptions

- Kind: structure
- The certificate options a member operation can set: the Export and ValidationMethod options of the ACM CertificateOptions type. The ACM certificate transparency logging preference is not included. For details, see CertificateOptions in the AWS Certificate Manager API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Export` | [AcmCertificateExport](shapes-1.md#acmcertificateexport) | no |  | Whether the certificate can be exported. ACM decides whether this value can change. For details, see CertificateOptions in the AWS Certificate Manager API Reference. |
| `ValidationMethod` | [AcmValidationMethod](shapes-1.md#acmvalidationmethod) | no |  | How ACM validates that the certificate's owner controls its domains. |

### AcmCertificateStatus

- Kind: enum
- Where an AWS Certificate Manager (ACM) certificate is in its lifecycle. For what each value means, see CertificateStatus in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `PENDING_VALIDATION` |  |
| `ISSUED` |  |
| `INACTIVE` |  |
| `EXPIRED` |  |
| `VALIDATION_TIMED_OUT` |  |
| `REVOKED` |  |
| `FAILED` |  |

### AcmCertificateType

- Kind: enum
- How AWS Certificate Manager (ACM) holds a certificate. For what each value means, see CertificateType in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `IMPORTED` |  |
| `AMAZON_ISSUED` |  |
| `PRIVATE` |  |

### AcmFailureReason

- Kind: enum
- Why an AWS Certificate Manager (ACM) renewal failed, as ACM reports it in RenewalSummary.RenewalStatusReason. For what each value means, see FailureReason in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `NO_AVAILABLE_CONTACTS` |  |
| `ADDITIONAL_VERIFICATION_REQUIRED` |  |
| `DOMAIN_NOT_ALLOWED` |  |
| `INVALID_PUBLIC_DOMAIN` |  |
| `DOMAIN_VALIDATION_DENIED` |  |
| `CAA_ERROR` |  |
| `PCA_LIMIT_EXCEEDED` |  |
| `PCA_INVALID_ARN` |  |
| `PCA_INVALID_STATE` |  |
| `PCA_REQUEST_FAILED` |  |
| `PCA_NAME_CONSTRAINTS_VALIDATION` |  |
| `PCA_RESOURCE_NOT_FOUND` |  |
| `PCA_INVALID_ARGS` |  |
| `PCA_INVALID_DURATION` |  |
| `PCA_ACCESS_DENIED` |  |
| `SLR_NOT_FOUND` |  |
| `OTHER` |  |

### AcmMetadataCertificate

- Kind: structure
- What DescribeCertificate in AWS Certificate Manager (ACM) reported for an ACM certificate when the inventory read it. Members keep the names ACM uses in CertificateDetail. A member is absent when ACM did not report it in that read. Three members are named UpdatedAt. This structure's UpdatedAt is when the inventory read it. RenewalSummary.UpdatedAt and UpdateSummary.UpdatedAt are the times ACM reports for the renewal and the update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdatedAt` | timestamp | yes |  | When the inventory last read this from ACM, in UTC. This is the inventory's time, not a time ACM reports. The UpdatedAt members of RenewalSummary and UpdateSummary are times ACM reports. |
| `DomainName` | string | no | length 1..253 | ACM DomainName: the certificate's primary domain name. |
| `Serial` | string | no | length 0..128 | ACM Serial: the serial number of the certificate the ACM certificate holds. |
| `NotAfter` | timestamp | no |  | ACM NotAfter: the end of the validity period of the certificate the ACM certificate holds. |
| `Status` | [AcmCertificateStatus](shapes-1.md#acmcertificatestatus) | no |  | ACM Status: where the certificate is in its lifecycle. Some values might never appear here, because the inventory records only the certificates it tracks. |
| `Type` | [AcmCertificateType](shapes-1.md#acmcertificatetype) | no |  | ACM Type: how ACM holds the certificate. |
| `InUseByCount` | long | no | range 0.. | The number of AWS resources in the InUseBy list in ACM for this certificate, when the inventory last read it (see UpdatedAt). For the resources the inventory observed, use ListInventoryUsages. The two can differ. |
| `RenewalEligibility` | [AcmRenewalEligibility](shapes-1.md#acmrenewaleligibility) | no |  | ACM RenewalEligibility: whether ACM can renew the certificate. |
| `RenewalSummary` | [AcmRenewalSummary](shapes-1.md#acmrenewalsummary) | no |  | ACM RenewalSummary, without its domain validation details. Present only when ACM reports a renewal. |
| `Options` | [AcmMetadataCertificateOptions](shapes-1.md#acmmetadatacertificateoptions) | no |  | ACM Options: the export and validation options. |
| `UpdateSummary` | [AcmUpdateSummary](shapes-1.md#acmupdatesummary) | no |  | ACM UpdateSummary, without its domain validation details. It is the last requested change to the certificate, such as a new validation method. Present only when ACM reports one. |
| `CertificateKeyPairOrigin` | [AcmCertificateKeyPairOrigin](shapes-1.md#acmcertificatekeypairorigin) | no |  | ACM CertificateKeyPairOrigin: where the certificate's key pair came from. |
| `ManagedBy` | [AcmCertificateManagedBy](shapes-1.md#acmcertificatemanagedby) | no |  | ACM ManagedBy: the service that manages the certificate. Absent when no service manages it. |
| `CreatedAt` | timestamp | no |  | ACM CreatedAt: when the certificate was requested from ACM. Absent when ACM did not return it. |
| `IssuedAt` | timestamp | no |  | ACM IssuedAt: when ACM issued the certificate. Present only when Type is AMAZON_ISSUED. |
| `ImportedAt` | timestamp | no |  | ACM ImportedAt: when the certificate was imported. Present only when Type is IMPORTED. |
| `RevokedAt` | timestamp | no |  | ACM RevokedAt: when the certificate was revoked. Present only when Status is REVOKED. |
| `RevocationReason` | [AcmMetadataRevocationReason](shapes-1.md#acmmetadatarevocationreason) | no |  | ACM RevocationReason. Present only when Status is REVOKED. |
| `CertificateAuthorityArn` | string | no | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | ACM CertificateAuthorityArn: the AWS Private Certificate Authority (AWS Private CA) certificate authority that issued the certificate. Present only when Type is PRIVATE. |
| `AcmeEndpointArn` | string | no | length 1..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]{12}:acme-endpoint/.+$` | The ACME endpoint ARN the certificate was issued through, when ACM issued it through ACME. Absent otherwise. |
| `AcmeAccountId` | string | no | length 1..256 | The ACME account that requested the certificate, when ACM issued it through ACME. Absent otherwise. |

### AcmMetadataCertificateExport

- Kind: enum
- Whether a certificate can be exported. For what each value means, see CertificateExport in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AcmMetadataCertificateOptions

- Kind: structure
- ACM Options: the certificate's export and validation options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Export` | [AcmMetadataCertificateExport](shapes-1.md#acmmetadatacertificateexport) | no |  | ACM Export: whether the certificate can be exported. |
| `ValidationMethod` | [AcmMetadataValidationMethod](shapes-1.md#acmmetadatavalidationmethod) | no |  | ACM ValidationMethod: how domain ownership is validated. |

### AcmMetadataRevocationReason

- Kind: enum
- Why a certificate was revoked. For what each value means, see RevocationReason in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `UNSPECIFIED` |  |
| `KEY_COMPROMISE` |  |
| `CA_COMPROMISE` |  |
| `AFFILIATION_CHANGED` |  |
| `SUPERCEDED` |  |
| `SUPERSEDED` |  |
| `CESSATION_OF_OPERATION` |  |
| `CERTIFICATE_HOLD` |  |
| `REMOVE_FROM_CRL` |  |
| `PRIVILEGE_WITHDRAWN` |  |
| `A_A_COMPROMISE` |  |

### AcmMetadataValidationMethod

- Kind: enum
- How AWS Certificate Manager (ACM) validates domain ownership. For what each value means, see ValidationMethod in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `EMAIL` |  |
| `DNS` |  |
| `HTTP` |  |

### AcmRenewalEligibility

- Kind: enum
- Whether AWS Certificate Manager (ACM) can renew a certificate. For what each value means, see RenewalEligibility in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ELIGIBLE` |  |
| `INELIGIBLE` |  |

### AcmRenewalStatus

- Kind: enum
- Where an AWS Certificate Manager (ACM) renewal is. For what each value means, see RenewalStatus in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `PENDING_AUTO_RENEWAL` |  |
| `PENDING_VALIDATION` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### AcmRenewalSummary

- Kind: structure
- ACM RenewalSummary, without its domain validation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RenewalStatus` | [AcmRenewalStatus](shapes-1.md#acmrenewalstatus) | yes |  | ACM RenewalStatus: where the renewal is. |
| `RenewalStatusReason` | [AcmFailureReason](shapes-1.md#acmfailurereason) | no |  | ACM RenewalStatusReason: why the renewal failed. Present only when ACM reports one. |
| `UpdatedAt` | timestamp | yes |  | ACM UpdatedAt: when the renewal status last changed, as ACM reports it. This is the time ACM reports, not when the inventory read it. |

### AcmRevocationReason

- Kind: enum
- Why a certificate is revoked. For what each value means, see RevocationReason in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `UNSPECIFIED` |  |
| `KEY_COMPROMISE` |  |
| `CA_COMPROMISE` |  |
| `AFFILIATION_CHANGED` |  |
| `SUPERCEDED` |  |
| `SUPERSEDED` |  |
| `CESSATION_OF_OPERATION` |  |
| `CERTIFICATE_HOLD` |  |
| `REMOVE_FROM_CRL` |  |
| `PRIVILEGE_WITHDRAWN` |  |
| `A_A_COMPROMISE` |  |

### AcmUpdateStatus

- Kind: enum
- Where an AWS Certificate Manager (ACM) update is. For what each value means, see UpdateStatus in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `PENDING_DOMAIN_VALIDATION` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### AcmUpdateSummary

- Kind: structure
- ACM UpdateSummary, without its domain validation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [AcmUpdateStatus](shapes-1.md#acmupdatestatus) | no |  | ACM Status: where the update is. |
| `Type` | [AcmUpdateType](shapes-1.md#acmupdatetype) | no |  | ACM Type: what the update changes. |
| `RequestedAt` | timestamp | no |  | ACM RequestedAt: when the update was requested. |
| `UpdatedAt` | timestamp | no |  | ACM UpdatedAt: when the update's status last changed, as ACM reports it. This is the time ACM reports, not when the inventory read it. |

### AcmUpdateType

- Kind: enum
- What an AWS Certificate Manager (ACM) update changes. For what each value means, see UpdateType in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `DOMAIN_VALIDATION_METHOD` |  |

### AcmValidationMethod

- Kind: enum
- How AWS Certificate Manager (ACM) validates domain ownership. For what each value means, see ValidationMethod in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `EMAIL` |  |
| `DNS` |  |
| `HTTP` |  |

### AcmeAccount

- Kind: structure
- Contains detailed information about an ACME account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountUrl` | string | no |  | The URL of the ACME account. |
| `PublicKeyThumbprint` | string | no |  | The thumbprint of the public key associated with the ACME account. |
| `Status` | [AcmeAccountStatus](shapes-1.md#acmeaccountstatus) | no |  | The status of the ACME account. |
| `CreatedAt` | timestamp | no |  | The time at which the ACME account was created. |
| `AcmeExternalAccountBindingArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-external-account-binding/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the external account binding associated with this ACME account. |
| `Contacts` | list<string> | no | sensitive | The contact information for the ACME account. |

### AcmeAccountStatus

- Kind: enum

| Value | Description |
|---|---|
| `VALID` |  |
| `DEACTIVATED` |  |
| `REVOKED` |  |

### AcmeAccountSummary

- Kind: structure
- Contains summary information about an ACME account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountUrl` | string | no |  | The URL of the ACME account. |
| `PublicKeyThumbprint` | string | no |  | The thumbprint of the public key associated with the ACME account. |
| `Status` | [AcmeAccountStatus](shapes-1.md#acmeaccountstatus) | no |  | The status of the ACME account. |
| `CreatedAt` | timestamp | no |  | The time at which the ACME account was created. |
| `AcmeExternalAccountBindingArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-external-account-binding/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the external account binding associated with this ACME account. |
| `Contacts` | list<string> | no | sensitive | The contact information for the ACME account. |

### AcmeAuthorizationBehavior

- Kind: enum

| Value | Description |
|---|---|
| `PRE_APPROVED` |  |

### AcmeContact

- Kind: enum

| Value | Description |
|---|---|
| `REQUIRED` |  |
| `NOT_REQUIRED` |  |

### AcmeDomainValidationFailureReason

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_DENIED` |  |
| `DOMAIN_MISMATCH` |  |
| `DOMAIN_NOT_ALLOWED` |  |
| `ENDPOINT_NOT_ACTIVE` |  |
| `HOSTED_ZONE_NOT_FOUND` |  |
| `INTERNAL_FAILURE` |  |
| `INVALID_CHANGE_BATCH` |  |
| `INVALID_PUBLIC_DOMAIN` |  |
| `TIMED_OUT` |  |

### AcmeDomainValidationStatus

- Kind: enum

| Value | Description |
|---|---|
| `VALIDATING` |  |
| `VALID` |  |
| `INVALID` |  |
| `DELETING` |  |

### AcmeEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### AcmeExternalAccountBinding

- Kind: structure
- Contains detailed information about an ACME external account binding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeExternalAccountBindingArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-external-account-binding/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME external account binding. |
| `AcmeEndpointArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |
| `RoleArn` | string | no | length 1..2048; pattern `^arn:aws[a-z-]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role associated with the external account binding. |
| `ExpiresAt` | timestamp | no |  | The time at which the external account binding expires. |
| `RevokedAt` | timestamp | no |  | The time at which the external account binding was revoked. |
| `LastUsedAt` | timestamp | no |  | The time at which the external account binding was last used. |
| `CreatedAt` | timestamp | no |  | The time at which the external account binding was created. |
| `UpdatedAt` | timestamp | no |  | The time at which the external account binding was last updated. |

### AcmeExternalAccountBindingSummary

- Kind: structure
- Contains summary information about an ACME external account binding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeExternalAccountBindingArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-external-account-binding/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME external account binding. |
| `AcmeEndpointArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |
| `RoleArn` | string | no | length 1..2048; pattern `^arn:aws[a-z-]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role associated with the external account binding. |
| `ExpiresAt` | timestamp | no |  | The time at which the external account binding expires. |
| `RevokedAt` | timestamp | no |  | The time at which the external account binding was revoked. |
| `LastUsedAt` | timestamp | no |  | The time at which the external account binding was last used. |
| `CreatedAt` | timestamp | no |  | The time at which the external account binding was created. |
| `UpdatedAt` | timestamp | no |  | The time at which the external account binding was last updated. |

### AgentAutomationDetail

- Kind: structure
- What a provider reported about a certificate it keeps renewed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]{12}:certificate/.+$` | The ACM certificate ARN the provider keeps renewed. |

### AgentDiscoveryDetail

- Kind: structure
- What a provider's discovery scan observed about a served certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Port` | integer | yes | range 1..65535 | The TCP or UDP port the certificate was observed on. |
| `ServerName` | string | no | length 1..255 | The Server Name Indication (SNI) server name the certificate was served for, when the provider reported one. |

### AgentUsageDetail

- Kind: union
- Detail about a usage that a provider reported. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Discovery` | [AgentDiscoveryDetail](shapes-1.md#agentdiscoverydetail) | no |  | A usage the provider observed while it scanned a host for served certificates. |
| `Automation` | [AgentAutomationDetail](shapes-1.md#agentautomationdetail) | no |  | A usage the provider reported while it renewed one configured certificate. |

### CertificateExport

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### CertificateHealthSeverity

- Kind: enum
- A certificate's health. A series is the set of certificates that one ACM certificate holds across renewals and reimports. The value is the highest severity among the open findings of the series in which the certificate is a current certificate. Other values say why the certificate has no open findings, or that its findings have not been evaluated yet. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `CRITICAL` | The highest open finding is critical. |
| `HIGH` | The highest open finding is high. |
| `MEDIUM` | The highest open finding is medium. |
| `LOW` | The highest open finding is low. |
| `INFORMATIONAL` | The only open findings are informational. |
| `HEALTHY` | Rules apply to the certificate and it has no open findings. |
| `NOT_APPLICABLE` | Findings were evaluated and no rule applies to the certificate, for example because it is not current in any ACM certificate. |
| `NOT_EVALUATED` | No evaluation has run for this certificate yet. |

### CertificateKeyPairOrigin

- Kind: enum
- The origin of the certificate's key pair.

| Value | Description |
|---|---|
| `AWS_MANAGED` |  |
| `ACME` |  |
| `CUSTOMER_PROVIDED` |  |

### CertificateManagedBy

- Kind: enum

| Value | Description |
|---|---|
| `CLOUDFRONT` |  |

### CertificateStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VALIDATION` |  |
| `ISSUED` |  |
| `INACTIVE` |  |
| `EXPIRED` |  |
| `VALIDATION_TIMED_OUT` |  |
| `REVOKED` |  |
| `FAILED` |  |

### CertificateTransparencyLoggingPreference

- Kind: enum
- Deprecated: Certificate transparency logging opt-out is no longer available.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### CertificateType

- Kind: enum

| Value | Description |
|---|---|
| `IMPORTED` |  |
| `AMAZON_ISSUED` |  |
| `PRIVATE` |  |

### CertificateUsage

- Kind: enum
- The Extended Key Usage profile of an Amazon N2 certificate. Valid values:<br>- `CLIENT_AND_SERVER_AUTH` – Authenticates both the client and the server.<br>- `CLIENT_AUTH_ONLY` – Authenticates only the client.

| Value | Description |
|---|---|
| `CLIENT_AND_SERVER_AUTH` |  |
| `CLIENT_AUTH_ONLY` |  |

### CommonNameFilter

- Kind: structure
- Filters certificates by common name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | length 1..256 | The value to match against. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | yes |  | The comparison operator to use. |

### ComparisonOperator

- Kind: enum
- The comparison operator to use for string filters. Valid values are `CONTAINS` and `EQUALS`.

| Value | Description |
|---|---|
| `CONTAINS` |  |
| `EQUALS` |  |

### ConflictException

- Kind: structure (error, client)
- You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomAttribute

- Kind: structure
- Defines the X.500 relative distinguished name (RDN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | no |  | Specifies the object identifier (OID) of the attribute type of the relative distinguished name (RDN). |
| `Value` | string | no |  | Specifies the attribute value of relative distinguished name (RDN). |

### DistinguishedName

- Kind: structure
- Contains X.500 distinguished name information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommonName` | string | no |  | The common name (CN) attribute. |
| `DomainComponents` | list<string> | no |  | The domain component attributes. |
| `Country` | string | no |  | The country (C) attribute. |
| `CustomAttributes` | list<[CustomAttribute](shapes-1.md#customattribute)> | no |  | A list of custom attributes in the distinguished name. Each custom attribute contains an object identifier (OID) and its corresponding value. |
| `DistinguishedNameQualifier` | string | no |  | The distinguished name qualifier attribute. |
| `GenerationQualifier` | string | no |  | The generation qualifier attribute. |
| `GivenName` | string | no |  | The given name attribute. |
| `Initials` | string | no |  | The initials attribute. |
| `Locality` | string | no |  | The locality (L) attribute. |
| `Organization` | string | no |  | The organization (O) attribute. |
| `OrganizationalUnit` | string | no |  | The organizational unit (OU) attribute. |
| `Pseudonym` | string | no |  | The pseudonym attribute. |
| `SerialNumber` | string | no |  | The serial number attribute. |
| `State` | string | no |  | The state or province (ST) attribute. |
| `Surname` | string | no |  | The surname attribute. |
| `Title` | string | no |  | The title attribute. |

### DnsNameFilter

- Kind: structure
- Filters certificates by DNS name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | length 1..256 | The DNS name value to match against. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | yes |  | The comparison operator to use. |

### DnsPrevalidationOptions

- Kind: structure
- DNS prevalidation options for domain validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainScope` | [DomainScope](shapes-1.md#domainscope) | no |  | The scope of domains covered by this prevalidation. |
| `HostedZoneId` | string | no | length 1..32; pattern `^Z[A-Z0-9]+$` | The Route 53 hosted zone ID for DNS validation. |

### DomainMatch

- Kind: enum
- How a domain name is matched. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `EQUALS` | The name exactly. |
| `IN_DOMAIN` | The name and every name under it. |
| `CONTAINS` | Every name that contains the value anywhere. The value must be at least 3 characters. |

### DomainPredicate

- Kind: structure
- A domain name and how to match it. - EQUALS matches the name exactly. - IN_DOMAIN matches the name and every name under it, at label boundaries. For example, example.com matches www.example.com but not notexample.com. - CONTAINS matches every name that contains the value anywhere. For example, example matches www.example.com and notexample.org. An asterisk is always matched literally. For example, \*.example.com does not match www.example.com.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | length 1..253 | The domain name, 1 to 253 characters. For CONTAINS, part of a name, 3 to 253 characters: letters, digits, hyphens, and dots, optionally after a leading `*.`. |
| `Match` | [DomainMatch](shapes-1.md#domainmatch) | yes |  | How to match the domain name. |

### DomainScope

- Kind: structure
- Specifies the scope of domain validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExactDomain` | [DomainScopeOption](shapes-1.md#domainscopeoption) | no |  | Whether validation applies to the exact domain. |
| `Subdomains` | [DomainScopeOption](shapes-1.md#domainscopeoption) | no |  | Whether validation applies to subdomains. |
| `Wildcards` | [DomainScopeOption](shapes-1.md#domainscopeoption) | no |  | Whether validation applies to wildcard domains. |

### DomainScopeOption

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DomainStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VALIDATION` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### DomainValidationOption

- Kind: structure
- Contains information about the domain names that you want ACM to use to send you emails that enable you to validate domain ownership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | A fully qualified domain name (FQDN) in the certificate request. |
| `ValidationDomain` | string | yes | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The domain name that you want ACM to use to send you validation emails. This domain name is the suffix of the email addresses that you want ACM to use. This must be the same as the `DomainName` value or a superdomain of the `DomainName` value. For example, if you request a certificate for `testing.example.com`, you can specify `example.com` for this value. In that case, ACM sends domain validation emails to the following five addresses:<br>- admin@example.com<br>- administrator@example.com<br>- hostmaster@example.com<br>- postmaster@example.com<br>- webmaster@example.com |

### EmailValidationChallenge

- Kind: structure
- Contains the email addresses used for email-based domain validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValidationEmails` | list<string> | no |  | A list of email addresses that ACM uses to send domain validation emails. |
| `ValidationDomain` | string | no | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The domain name that ACM uses to send validation emails. |

### ExpiryEventsConfiguration

- Kind: structure
- Object containing expiration events options associated with an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DaysBeforeExpiry` | integer | no | range 1.. | Specifies the number of days prior to certificate expiration when ACM starts generating `EventBridge` events. ACM sends one event per day per certificate until the certificate expires. By default, accounts receive events starting 45 days before certificate expiration. |

### ExtendedKeyUsage

- Kind: structure
- The Extended Key Usage X.509 v3 extension defines one or more purposes for which the public key can be used. This is in addition to or in place of the basic purposes specified by the Key Usage extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ExtendedKeyUsageName](shapes-1.md#extendedkeyusagename) | no |  | The name of an Extended Key Usage value. |
| `OID` | string | no |  | An object identifier (OID) for the extension value. OIDs are strings of numbers separated by periods. The following OIDs are defined in RFC 3280 and RFC 5280.<br>- `1.3.6.1.5.5.7.3.1 (TLS_WEB_SERVER_AUTHENTICATION)`<br>- `1.3.6.1.5.5.7.3.2 (TLS_WEB_CLIENT_AUTHENTICATION)`<br>- `1.3.6.1.5.5.7.3.3 (CODE_SIGNING)`<br>- `1.3.6.1.5.5.7.3.4 (EMAIL_PROTECTION)`<br>- `1.3.6.1.5.5.7.3.8 (TIME_STAMPING)`<br>- `1.3.6.1.5.5.7.3.9 (OCSP_SIGNING)`<br>- `1.3.6.1.5.5.7.3.5 (IPSEC_END_SYSTEM)`<br>- `1.3.6.1.5.5.7.3.6 (IPSEC_TUNNEL)`<br>- `1.3.6.1.5.5.7.3.7 (IPSEC_USER)` |

### ExtendedKeyUsageName

- Kind: enum

| Value | Description |
|---|---|
| `TLS_WEB_SERVER_AUTHENTICATION` |  |
| `TLS_WEB_CLIENT_AUTHENTICATION` |  |
| `CODE_SIGNING` |  |
| `EMAIL_PROTECTION` |  |
| `TIME_STAMPING` |  |
| `OCSP_SIGNING` |  |
| `IPSEC_END_SYSTEM` |  |
| `IPSEC_TUNNEL` |  |
| `IPSEC_USER` |  |
| `ANY` |  |
| `NONE` |  |
| `CUSTOM` |  |

### FailureDetails

- Kind: structure
- Contains details about a failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Reason` | [AcmeDomainValidationFailureReason](shapes-1.md#acmedomainvalidationfailurereason) | no |  | The reason for the failure. |
| `Message` | string | no |  | A message describing the failure. |

### FailureReason

- Kind: enum

| Value | Description |
|---|---|
| `NO_AVAILABLE_CONTACTS` |  |
| `ADDITIONAL_VERIFICATION_REQUIRED` |  |
| `DOMAIN_NOT_ALLOWED` |  |
| `INVALID_PUBLIC_DOMAIN` |  |
| `DOMAIN_VALIDATION_DENIED` |  |
| `CAA_ERROR` |  |
| `PCA_LIMIT_EXCEEDED` |  |
| `PCA_INVALID_ARN` |  |
| `PCA_INVALID_STATE` |  |
| `PCA_REQUEST_FAILED` |  |
| `PCA_NAME_CONSTRAINTS_VALIDATION` |  |
| `PCA_RESOURCE_NOT_FOUND` |  |
| `PCA_INVALID_ARGS` |  |
| `PCA_INVALID_DURATION` |  |
| `PCA_ACCESS_DENIED` |  |
| `SLR_NOT_FOUND` |  |
| `OTHER` |  |

### Filters

- Kind: structure
- This structure can be used in the ListCertificates action to filter the output of the certificate list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `extendedKeyUsage` | list<[ExtendedKeyUsageName](shapes-1.md#extendedkeyusagename)> | no |  | Specify one or more ExtendedKeyUsage extension values. |
| `keyUsage` | list<[KeyUsageName](shapes-1.md#keyusagename)> | no |  | Specify one or more KeyUsage extension values. |
| `keyTypes` | list<[KeyAlgorithm](shapes-1.md#keyalgorithm)> | no |  | Specify one or more algorithms that can be used to generate key pairs.<br>Default filtering returns only `RSA_1024` and `RSA_2048` certificates that have at least one domain. To return other certificate types, provide the desired type signatures in a comma-separated list. For example, `"keyTypes": ["RSA_2048","RSA_4096"]` returns both `RSA_2048` and `RSA_4096` certificates. |
| `exportOption` | [CertificateExport](shapes-1.md#certificateexport) | no |  | Specify `ENABLED` or `DISABLED` to identify certificates that can be exported. |
| `managedBy` | [CertificateManagedBy](shapes-1.md#certificatemanagedby) | no |  | Identifies the Amazon Web Services service that manages the certificate issued by ACM. |

### FindingCounts

- Kind: structure
- Counts of a certificate's open findings by severity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Critical` | long | yes | range 0.. | Open findings of critical severity. |
| `High` | long | yes | range 0.. | Open findings of high severity. |
| `Medium` | long | yes | range 0.. | Open findings of medium severity. |
| `Low` | long | yes | range 0.. | Open findings of low severity. |
| `Informational` | long | yes | range 0.. | Open findings of informational severity. |

### FindingReason

- Kind: enum
- Why a rule with more than one cause fired. A series is the set of certificates that one ACM certificate holds across renewals and reimports; its current certificates are the ones it holds now. Only NO_USAGE_EVIDENCE has more than one cause. It returns USAGE_NOT_OBSERVABLE, EXPIRED_NOT_IN_USE, or NOT_IN_USE. NO_VALID_CERTIFICATE, ACM_RENEWAL_OVERDUE, EXPIRING_SOON, and EXPIRED_CERTIFICATE_IN_USE return no reason. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `USAGE_NOT_OBSERVABLE` | Returned by NO_USAGE_EVIDENCE. The certificate is imported, issued through ACME, or exported, so it might be used outside ACM-integrated services, where the inventory cannot observe its usage. |
| `EXPIRED_NOT_IN_USE` | Returned by NO_USAGE_EVIDENCE. Every current certificate in the series is expired or revoked, and none is in use. |
| `NOT_IN_USE` | Returned by NO_USAGE_EVIDENCE. The inventory can observe where the certificate is used, and no usage has been observed. |

### FindingRuleId

- Kind: enum
- The rule that produced a finding. A series is the set of certificates that one ACM certificate holds across renewals and reimports; its current certificates are the ones it holds now. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `NO_VALID_CERTIFICATE` | Every current certificate in the series is expired or revoked, and the series is in use. If at least one current certificate is valid and a resource uses an expired or revoked one, EXPIRED_CERTIFICATE_IN_USE is returned instead. |
| `ACM_RENEWAL_OVERDUE` | ACM has not renewed the series, and the valid current certificate that expires first is past the point where renewal should have started. |
| `EXPIRING_SOON` | ACM does not renew the series, because it was imported or issued through ACME, and the valid current certificate that expires first is within its expiry window. By default, the window is 45 days. For a certificate valid less than 141 days, the window is a third of its validity, minus 2 days. For an ACME certificate, the window is at most 25 days. The rule does not apply to a certificate valid 51 days or less. |
| `NO_USAGE_EVIDENCE` | No current certificate in the series has an observed usage. |
| `EXPIRED_CERTIFICATE_IN_USE` | A resource uses a current certificate in the series that is expired or revoked. At least one other current certificate in the series is valid. Move the resource to a valid certificate. If no current certificate in the series is valid, NO_VALID_CERTIFICATE is returned instead, so the two rules never apply to the same series. |

### FindingSeverity

- Kind: enum
- How severe a finding is. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `CRITICAL` | Needs action now: the certificate is failing or about to fail. |
| `HIGH` | Serious: the certificate fails soon unless someone acts. |
| `MEDIUM` | Should be fixed: left alone, the problem can cause a failure later. |
| `LOW` | Minor: worth cleaning up. |
| `INFORMATIONAL` | Worth knowing; no action needed. |

### GeneralName

- Kind: union
- Describes an ASN.1 X.400 `GeneralName` as defined in [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280). Only one of the following naming options should be provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryName` | [DistinguishedName](shapes-1.md#distinguishedname) | no |  | Contains information about the certificate subject. The `Subject` field in the certificate identifies the entity that owns or controls the public key in the certificate. The entity can be a user, computer, device, or service. The `Subject` must contain an X.500 distinguished name (DN). A DN is a sequence of relative distinguished names (RDNs). The RDNs are separated by commas in the certificate. |
| `DnsName` | string | no |  | Represents `GeneralName` as a DNS name. |
| `IpAddress` | string | no |  | Represents `GeneralName` as an IPv4 or IPv6 address. |
| `OtherName` | [OtherName](shapes-1.md#othername) | no |  | Represents `GeneralName` using an `OtherName` object. |
| `RegisteredId` | string | no |  | Represents `GeneralName` as an object identifier (OID). |
| `Rfc822Name` | string | no |  | Represents `GeneralName` as an [RFC 822](https://datatracker.ietf.org/doc/html/rfc822) email address. |
| `UniformResourceIdentifier` | string | no |  | Represents `GeneralName` as a URI. |

### HttpRedirect

- Kind: structure
- Contains information for HTTP-based domain validation of certificates requested through Amazon CloudFront and issued by ACM. This field exists only when the certificate type is `AMAZON_ISSUED` and the validation method is `HTTP`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedirectFrom` | string | no |  | The URL including the domain to be validated. The certificate authority sends `GET` requests here during validation. |
| `RedirectTo` | string | no |  | The URL hosting the validation token. `RedirectFrom` must return this content or redirect here. |

### InternalServerException

- Kind: structure (error, server)
- The request processing has failed because of an unknown error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidArgsException

- Kind: structure (error, client)
- One or more of request parameters specified is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidArnException

- Kind: structure (error, client)
- The requested Amazon Resource Name (ARN) does not refer to an existing resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDomainValidationOptionsException

- Kind: structure (error, client)
- One or more values in the DomainValidationOption structure is incorrect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client)
- An input parameter was invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidStateException

- Kind: structure (error, client)
- Processing has reached an invalid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidTagException

- Kind: structure (error, client)
- One or both of the values that make up the key-value pair is not valid. For example, you cannot specify a tag value that begins with `aws:`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InventoryAggregate

- Kind: enum
- The aggregates GetInventoryInsights can return. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `EXPIRY_WINDOW` | Groups certificates by fixed expiry windows. Each window counts whole days from the result's UpdatedAt to NotAfter, rounded down. The windows are: expired, 0 to 7, 8 to 30, 31 to 60, 61 to 90, and 91 or more. |
| `ISSUANCE_TYPE` | Groups certificates by X509Details.IssuanceType. |
| `REGION` | Groups certificates by Region code. |
| `IN_USE` | Groups certificates by usage presence. Value is "true" for certificates with at least one observed usage, and "false" for certificates with none. |
| `KEY_ALGORITHM` | Groups certificates by X509Details.KeyAlgorithm. A key algorithm without its own InventoryKeyAlgorithm value counts under OTHER. |
| `HIGHEST_FINDING_SEVERITY` | Groups certificates by InventoryCertificate.HighestFindingSeverity. Each group's Value is the CertificateHealthSeverity value. The NOT_EVALUATED group counts the certificates whose findings have not been evaluated yet. This is CertificateCount minus the evaluated groups. Like every ranked group, it is omitted when its count is 0. |

### InventoryAggregateGroup

- Kind: structure
- A group in an aggregate result. For EXPIRY_WINDOW, Value is absent, and MinDays and MaxDays bound the window. The expired group has MaxDays -1 and no MinDays. The 91 or more group has MinDays 91 and no MaxDays. For ranked aggregates, MinDays and MaxDays are absent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | length 1..256 | The group key for a ranked aggregate: - ISSUANCE_TYPE: the IssuanceType value. - REGION: the Region code. - IN_USE: "true" or "false". - KEY_ALGORITHM: the InventoryKeyAlgorithm value. - HIGHEST_FINDING_SEVERITY: the CertificateHealthSeverity value. Absent for EXPIRY_WINDOW. Clients must accept values they do not know. 1 to 256 characters. |
| `Count` | long | yes |  | The number of certificates in the group. |
| `MinDays` | integer | no |  | Inclusive lower bound, in whole days remaining. Absent on the expired EXPIRY_WINDOW group, which has MaxDays -1. |
| `MaxDays` | integer | no |  | Inclusive upper bound, in whole days remaining. On the expired EXPIRY_WINDOW group, it is -1. This means the certificate had already expired: its NotAfter is before the result's UpdatedAt. That group has no MinDays. -1 is the only negative value. Absent on the 91 or more group. |

### InventoryAggregateRequest

- Kind: union
- Selects one aggregate and carries its options. Only HighestFindingSeverity takes options. Each member returns the InventoryAggregateResult with the matching Aggregate: - ExpiryWindow: EXPIRY_WINDOW - IssuanceType: ISSUANCE_TYPE - Region: REGION - InUse: IN_USE - KeyAlgorithm: KEY_ALGORITHM - HighestFindingSeverity: HIGHEST_FINDING_SEVERITY

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExpiryWindow` | [InventoryExpiryWindowOptions](shapes-1.md#inventoryexpirywindowoptions) | no |  | Requests expiry-window groups. |
| `IssuanceType` | [InventoryIssuanceTypeOptions](shapes-1.md#inventoryissuancetypeoptions) | no |  | Requests issuance-type groups. |
| `Region` | [InventoryRegionOptions](shapes-1.md#inventoryregionoptions) | no |  | Requests Region groups. |
| `InUse` | [InventoryInUseOptions](shapes-1.md#inventoryinuseoptions) | no |  | Requests usage-presence groups. |
| `KeyAlgorithm` | [InventoryKeyAlgorithmOptions](shapes-1.md#inventorykeyalgorithmoptions) | no |  | Requests key-algorithm groups. |
| `HighestFindingSeverity` | [InventoryHighestFindingSeverityOptions](shapes-1.md#inventoryhighestfindingseverityoptions) | no |  | Requests groups by the highest severity among each certificate's open findings. Certificates whose findings have not been evaluated are counted in a NOT_EVALUATED group, so the groups sum to CertificateCount. |

### InventoryAggregateResult

- Kind: structure
- One requested aggregate and its groups. EXPIRY_WINDOW always returns its six fixed groups, including groups with a count of 0. They are ordered from expired to 91 or more days. ISSUANCE_TYPE, REGION, IN_USE, KEY_ALGORITHM, and HIGHEST_FINDING_SEVERITY are ranked aggregates. A ranked aggregate omits groups with a count of 0. It orders groups by Count, descending, and then by Value, ascending. It returns at most 100 groups, and OtherCount carries the remainder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Aggregate` | [InventoryAggregate](shapes-1.md#inventoryaggregate) | yes |  | The aggregate this result reports. |
| `Status` | [InventoryAggregateStatus](shapes-1.md#inventoryaggregatestatus) | yes |  | COMPLETE results include Groups; FAILED results omit them. |
| `UpdatedAt` | timestamp | no |  | When this aggregate's counts were last recomputed, in UTC. EXPIRY_WINDOW measures days remaining from this time. Absent when Status is FAILED, or when the organization's counts have not been computed yet. |
| `Groups` | list<[InventoryAggregateGroup](shapes-1.md#inventoryaggregategroup)> | no | length ..100 | Present only when Status is COMPLETE. Can be empty for a ranked aggregate. |
| `OtherCount` | long | no |  | The total count of certificates in ranked groups beyond the 100 returned. Absent when every group was returned. |
| `CertificateTypeGroups` | list<[InventoryCertificateTypeGroup](shapes-1.md#inventorycertificatetypegroup)> | no | length ..100 | The severity groups of each certificate type. Present only on a COMPLETE HIGHEST_FINDING_SEVERITY result requested with GroupBy CERTIFICATE_TYPE. Groups still holds the severity groups of all certificate types. A certificate type with no certificates is omitted. The rest are ordered alphabetically by CertificateType value. |

### InventoryAggregateStatus

- Kind: enum
- Whether an aggregate result holds counts. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `COMPLETE` | The aggregate was computed, and Groups holds the result. |
| `FAILED` | The precomputed data for this aggregate is not ready, so Groups and UpdatedAt are absent. For example, EXPIRY_WINDOW is FAILED before its counts are first computed, and when its latest computation is more than 48 hours old. HIGHEST_FINDING_SEVERITY with GroupBy is FAILED until the organization's per-type counts have first been computed. Other aggregates in the same response are not affected. Retry later. |

### InventoryAssociationStatus

- Kind: enum
- Whether an ACM certificate still holds a certificate. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `CURRENT` | The ACM certificate holds this certificate now. |
| `REPLACED` | A renewal or reimport replaced this certificate in the ACM certificate. |

### InventoryCertificateIdentity

- Kind: structure
- Who or what a certificate identifies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subject` | string | no |  | The subject distinguished name. Absent for a certificate without a subject. |
| `Identifiers` | list<string> | yes | length ..100 | The names the certificate identifies, such as its DNS subject alternative names. Holds at most the first 100 names. HasAdditionalIdentifiers says whether there are more. For every name, see SubjectAlternativeNames in the certificate's X509Details. |
| `HasAdditionalIdentifiers` | boolean | no |  | Whether the certificate has more identifiers than are returned in Identifiers. If true, only the first 100 are returned. If false, Identifiers holds them all. |

### InventoryCertificateType

- Kind: enum
- What kind of certificate a certificate is, for grouping counts. A certificate has exactly one type. If more than one type applies, the first in this order takes precedence: IMPORTED, ACME, PUBLIC_TLS, PRIVATE_TLS, then OTHER. For example, a certificate exported from ACM and imported again is IMPORTED. An ACME-managed ACM certificate is ACME, never PUBLIC_TLS. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `PUBLIC_TLS` | A publicly trusted certificate that ACM issued. |
| `PRIVATE_TLS` | A privately trusted certificate that ACM issued from AWS Private Certificate Authority (AWS Private CA). |
| `ACME` | A certificate that ACM issued and manages through Automatic Certificate Management Environment (ACME). |
| `IMPORTED` | A certificate imported into ACM. |
| `OTHER` | Any other certificate, such as one that AWS Private CA issued outside ACM, or one that is held in neither ACM nor AWS Private CA. |

### InventoryCertificateTypeGroup

- Kind: structure
- The HIGHEST_FINDING_SEVERITY groups of one certificate type. They are ranked like the aggregate's own groups. Groups with a count of 0 are omitted, and the rest are ordered by Count, descending, and then by Value, ascending. The NOT_EVALUATED group counts this type's certificates whose findings have not been evaluated yet. This is CertificateCount minus the type's evaluated groups, so the groups sum to CertificateCount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateType` | [InventoryCertificateType](shapes-1.md#inventorycertificatetype) | yes |  | The certificate type these groups count. |
| `CertificateCount` | long | yes |  | The number of certificates of this type in the organization's inventory, evaluated or not. It comes from the same precomputed counts as GetInventoryInsightsOutput.CertificateCount. |
| `Groups` | list<[InventoryAggregateGroup](shapes-1.md#inventoryaggregategroup)> | yes | length ..100 | The severity groups of this certificate type, with the CertificateHealthSeverity value as each group's Value. |

### InventoryExpiryNotification

- Kind: structure
- Certificate expiry notifications for the organization. A notification is sent at the chosen Frequency for each certificate that is not expired or revoked and whose NotAfter is within LeadTimeDays. With Enabled true, the topic must be a standard (non-FIFO) Amazon SNS topic in the management account and the home Region. It must also be in the partition of the endpoint you call. PutInventoryConfiguration checks only the ARN. Each save with Enabled true verifies the topic again after the call returns. Nothing is delivered until LastDeliveryStatus is VERIFIED. Notifications are sent only while inventory Status is ENABLED. The setting is returned as saved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether notifications are sent. Defaults to false. When true, Channel and TopicArn are required. |
| `Channel` | [InventoryNotificationChannel](shapes-1.md#inventorynotificationchannel) | no |  | Where notifications are delivered. Set together with TopicArn. |
| `TopicArn` | string | no | length 1..1024; pattern `^arn:aws(-[a-z]+)*:sns:[a-z]{2,}(-[a-z]+)+-[0-9]+:[0-9]{12}:([A-Za-z0-9_-]{1,256}\|[A-Za-z0-9_-]{1,251}\.fifo)$` | The Amazon SNS topic to publish to. Set together with Channel. |
| `LeadTimeDays` | integer | no | range 7..90 | Days before NotAfter that notifications start: 7, 30, 60, or 90. Defaults to 7. |
| `Frequency` | [InventoryNotificationFrequency](shapes-1.md#inventorynotificationfrequency) | no |  | How often a notification is sent for a certificate within LeadTimeDays. Defaults to ONCE. |

### InventoryExpiryWindowOptions

- Kind: structure
- Options for the EXPIRY_WINDOW aggregate. This aggregate has no options.

(no members)

### InventoryHighestFindingSeverityGroupBy

- Kind: enum
- The second breakdown a HIGHEST_FINDING_SEVERITY aggregate can return. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `CERTIFICATE_TYPE` | Breaks the severity groups down by InventoryCertificateType. |

### InventoryHighestFindingSeverityOptions

- Kind: structure
- Options for the HIGHEST_FINDING_SEVERITY aggregate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupBy` | [InventoryHighestFindingSeverityGroupBy](shapes-1.md#inventoryhighestfindingseveritygroupby) | no |  | Adds a second breakdown to the result. CERTIFICATE_TYPE returns the severity groups of each certificate type, in CertificateTypeGroups. These come from the same precomputed counts as Groups. The result is FAILED until the organization's per-type counts have first been computed. If you omit it, the result has only the severity groups. |

### InventoryInUseOptions

- Kind: structure
- Options for the IN_USE aggregate. This aggregate has no options.

(no members)

### InventoryIssuanceTypeOptions

- Kind: structure
- Options for the ISSUANCE_TYPE aggregate. This aggregate has no options.

(no members)

### InventoryKeyAlgorithm

- Kind: enum
- The algorithm of a certificate's public key. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `RSA_1024` | RSA with a 1024-bit key. |
| `RSA_2048` | RSA with a 2048-bit key. |
| `RSA_3072` | RSA with a 3072-bit key. |
| `RSA_4096` | RSA with a 4096-bit key. |
| `EC_prime256v1` | Elliptic curve P-256 (prime256v1). |
| `EC_secp384r1` | Elliptic curve P-384 (secp384r1). |
| `EC_secp521r1` | Elliptic curve P-521 (secp521r1). |
| `ED25519` | EdDSA with the Ed25519 curve. |
| `ED448` | EdDSA with the Ed448 curve. |
| `OTHER` | A key algorithm that has no value of its own in this list. |

### InventoryKeyAlgorithmOptions

- Kind: structure
- Options for the KEY_ALGORITHM aggregate. This aggregate has no options.

(no members)

### InventoryNotificationChannel

- Kind: enum
- Where expiry notifications are delivered. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `SNS` | An Amazon SNS topic. |

### InventoryNotificationDeliveryStatus

- Kind: structure
- The latest verification or delivery outcome for the configured topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [InventoryNotificationDeliveryStatusCode](shapes-1.md#inventorynotificationdeliverystatuscode) | yes |  | The latest outcome. |
| `UpdatedAt` | timestamp | no |  | When Status last changed. Can be absent while PENDING_VERIFICATION. |
| `Message` | string | no | length ..1024 | Why verification or delivery failed. Present only for VERIFICATION_FAILED and DELIVERY_FAILED. |

### InventoryNotificationDeliveryStatusCode

- Kind: enum
- The verification or delivery outcome for the configured topic. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `PENDING_VERIFICATION` | The topic has not been verified since the latest save with Enabled true. Nothing is delivered. |
| `VERIFIED` | The topic accepted a verification message. Notifications are delivered. |
| `VERIFICATION_FAILED` | The topic rejected the verification message, for example because its policy or key policy does not allow AWS Certificate Manager to publish. Nothing is delivered. |
| `DELIVERED` | The latest notification was delivered. |
| `DELIVERY_FAILED` | The latest notification could not be delivered. The configuration is kept. |

### InventoryNotificationFrequency

- Kind: enum
- How often a notification is sent for a certificate within LeadTimeDays. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ONCE` | One notification per certificate. |
| `DAILY` | One notification per certificate each day. |
| `WEEKLY` | One notification per certificate each week. |

### InventoryRegionOptions

- Kind: structure
- Options for the REGION aggregate. This aggregate has no options.

(no members)

### InventorySortOrder

- Kind: enum
- The direction search results are sorted in. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ASCENDING` | Smallest or earliest first. |
| `DESCENDING` | Largest or latest first. |

### InventoryStatus

- Kind: enum
- Whether collection is on. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ENABLED` | Collection is on. |
| `DISABLED` | Collection is off, and the configuration is kept. If the organization has an ACM plan, a DISABLED request keeps collection on until the plan ends at the end of the billing period. Status stays ENABLED until then. |

### InventoryTier

- Kind: enum
- An AWS Certificate Manager (ACM) plan. This API calls the ACM plan the inventory tier. An organization with no ACM plan has no InventoryTierConfiguration. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ESSENTIALS` | The Essentials plan. |
| `PRO` | The Pro plan. |

### InventoryTierConfiguration

- Kind: structure
- The organization's ACM plan, whether it is in effect yet, and any scheduled change to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tier` | [InventoryTier](shapes-1.md#inventorytier) | yes |  | The plan in effect, or, while Status is PENDING, the plan being applied. |
| `Status` | [InventoryTierStatus](shapes-1.md#inventorytierstatus) | yes |  | PENDING while a requested plan is not yet in effect, usually for a few seconds after PutInventoryConfiguration. ACTIVE after the plan takes effect. A scheduled downgrade or end of the plan shows as ACTIVE with a ScheduledChange. |
| `ScheduledChange` | [InventoryTierScheduledChange](shapes-1.md#inventorytierscheduledchange) | no |  | A change that is scheduled but not yet in effect: a move to a lower plan, or the end of the plan. Absent when no change is scheduled. |

### InventoryTierScheduledChange

- Kind: structure
- A scheduled change to the ACM plan: a move to a lower plan, or the end of the plan. A move to a higher plan takes effect immediately, so it is never scheduled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tier` | [InventoryTier](shapes-1.md#inventorytier) | no |  | The lower plan that takes effect. Absent when the plan ends with no plan to follow. |
| `EffectiveAt` | timestamp | yes |  | When the change takes effect. |

### InventoryTierStatus

- Kind: enum
- Whether a requested ACM plan is in effect. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `PENDING` | The plan was requested and is not yet in effect. |
| `ACTIVE` | The plan is in effect. |

### InventoryTimeRange

- Kind: structure
- A time range that includes After and excludes Before. Set at least one of them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `After` | timestamp | no |  | The start of the range, included. |
| `Before` | timestamp | no |  | The end of the range, excluded. Must be later than After. |

### InventoryUsageStatus

- Kind: enum
- Whether a certificate was observed in use, as counted when it was last collected. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `IN_USE` | Observed in use at least once. |
| `NOT_IN_USE` | No observed usages. |

### InventoryX509Details

- Kind: structure
- Details of an X.509 certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Issuer` | string | yes |  | The issuer distinguished name, exactly as in the certificate. |
| `SerialNumber` | string | yes |  | The serial number. Its format is not guaranteed: compare it, but do not parse it. Its format can differ from the format ACM or AWS Private CA reports for the same certificate. |
| `NotBefore` | timestamp | yes |  | The start of the validity period. |
| `NotAfter` | timestamp | yes |  | The end of the validity period. |
| `SubjectAlternativeNames` | list<string> | yes | length ..1000 | The subject alternative names. |
| `KeyAlgorithm` | [InventoryKeyAlgorithm](shapes-1.md#inventorykeyalgorithm) | yes |  | The algorithm of the certificate's public key. |
| `IssuanceType` | [IssuanceType](shapes-1.md#issuancetype) | yes |  | How the certificate was issued or brought into AWS. |
| `SignatureAlgorithm` | string | no |  | The algorithm the issuer used to sign the certificate, as read from the certificate, such as SHA256WITHRSA or SHA384WITHECDSA. The values are not a closed list. Certificates from any issuer can use any signature algorithm, and new algorithms are added over time. Absent when the algorithm was not recorded. |
| `KeySizeBits` | integer | no | range 1.. | The size of the public key in bits. |

### IssuanceType

- Kind: enum
- How a certificate was issued or brought into AWS. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `AMAZON_ISSUED` | Issued by AWS Certificate Manager. |
| `PRIVATE_CA_ISSUED` | Issued by AWS Certificate Manager (ACM) from a certificate authority in AWS Private Certificate Authority (AWS Private CA). ACM manages and renews it. |
| `IMPORTED` | Issued elsewhere and imported into AWS Certificate Manager (ACM). |
| `EXTERNAL` | Issued elsewhere and observed in use, without being held in AWS Certificate Manager (ACM). |
| `PRIVATE_CA_DIRECT` | Issued by a certificate authority in AWS Private CA without ACM, such as through the AWS Private CA IssueCertificate operation. ACM does not manage or renew it. |

### KeyAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `RSA_1024` |  |
| `RSA_2048` |  |
| `RSA_3072` |  |
| `RSA_4096` |  |
| `EC_prime256v1` |  |
| `EC_secp384r1` |  |
| `EC_secp521r1` |  |

### KeyUsage

- Kind: structure
- The Key Usage X.509 v3 extension defines the purpose of the public key contained in the certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [KeyUsageName](shapes-1.md#keyusagename) | no |  | A string value that contains a Key Usage extension name. |

### KeyUsageName

- Kind: enum

| Value | Description |
|---|---|
| `DIGITAL_SIGNATURE` |  |
| `NON_REPUDIATION` |  |
| `KEY_ENCIPHERMENT` |  |
| `DATA_ENCIPHERMENT` |  |
| `KEY_AGREEMENT` |  |
| `CERTIFICATE_SIGNING` |  |
| `CRL_SIGNING` |  |
| `ENCIPHER_ONLY` |  |
| `DECIPHER_ONLY` |  |
| `ANY` |  |
| `CUSTOM` |  |

### LifecycleManagement

- Kind: structure
- Turns Certificate actions for organizations on or off. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts. To turn them on, inventory Status must be ENABLED. Turning them on starts setting up the access the service needs in every member account. Setup requires AWS Organizations trusted access; if it is off, setup fails and LifecycleManagement.ProvisioningStatus is FAILED.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [LifecycleManagementStatus](shapes-1.md#lifecyclemanagementstatus) | yes |  | ENABLED turns Certificate actions for organizations on. DISABLED turns them off. |

### LifecycleManagementStatus

- Kind: enum
- Whether Certificate actions for organizations are on. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts, such as RenewMemberCertificate. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ENABLED` | Certificate actions are on. |
| `DISABLED` | Certificate actions are off. |

### LimitExceededException

- Kind: structure (error, client)
- An ACM quota has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MaterialType

- Kind: enum
- The kind of certificate material. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `X509_CERTIFICATE` | An X.509 certificate. |

### OtherName

- Kind: structure
- Defines a custom ASN.1 X.400 `GeneralName` using an object identifier (OID) and value. For more information, see NIST's definition of [Object Identifier (OID)](https://csrc.nist.gov/glossary/term/Object_Identifier).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | no |  | Specifies an OID. |
| `Value` | string | no |  | Specifies an OID value. |

### PrevalidationOptions

- Kind: union
- Specifies prevalidation options for domain validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsPrevalidation` | [DnsPrevalidationOptions](shapes-1.md#dnsprevalidationoptions) | no |  | DNS-based prevalidation options. |

### PrevalidationType

- Kind: enum

| Value | Description |
|---|---|
| `DNS_PREVALIDATION` |  |
| `DNS` |  |

### PrivateCaCertificateAuthorityArnPredicate

- Kind: structure
- An AWS Private Certificate Authority (AWS Private CA) certificate authority ARN and how certificates relate to it. ISSUED_BY matches the certificates the certificate authority issued. CA_CERTIFICATE matches the certificate authority's own certificate. Both reflect the inventory as of its last update of each certificate. An ARN the inventory has not collected matches nothing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the AWS Private CA certificate authority. |
| `Relationship` | [PrivateCaCertificateAuthorityRelationship](shapes-1.md#privatecacertificateauthorityrelationship) | yes |  | How a matching certificate relates to the certificate authority. |

### PrivateCaCertificateAuthorityRelationship

- Kind: enum
- How a certificate relates to an AWS Private Certificate Authority (AWS Private CA) certificate authority. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ISSUED_BY` | The certificate authority issued the certificate. |
| `CA_CERTIFICATE` | The certificate is the certificate authority's own certificate. |

### PrivateCaCertificateAuthorityStatus

- Kind: enum
- The status of a certificate authority. For what each value means, see CertificateAuthorityStatus in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `CREATING` |  |
| `PENDING_CERTIFICATE` |  |
| `ACTIVE` |  |
| `DELETED` |  |
| `DISABLED` |  |
| `EXPIRED` |  |
| `FAILED` |  |

### PrivateCaCertificateAuthorityType

- Kind: enum
- Whether a certificate authority is a root or a subordinate. For what each value means, see CertificateAuthorityType in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ROOT` |  |
| `SUBORDINATE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm/service/2015-12-08/acm-2015-12-08.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the data type `CertificateTransparencyLoggingPreference` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Certificate transparency logging opt-out is no longer available.", since "12th June 2026").
- Deprecated: members of the data type `PrevalidationType`: `DNS_PREVALIDATION` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This value is deprecated. Use DNS instead.", since "2026-12-16").

## Related

- [README](README.md)
