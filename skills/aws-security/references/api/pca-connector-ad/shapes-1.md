---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/pca-connector-ad/service/2018-05-10/pca-connector-ad-2018-05-10.json
---

# PcaConnectorAd data types (pca-connector-ad)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `pca-connector-ad`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/pca-connector-ad/service/2018-05-10/pca-connector-ad-2018-05-10.json#L2772-L2782 (shape `KeyUsagePropertyType`, lines 2772-2782 of the model file, verbatim):

```json
    "com.amazonaws.pcaconnectorad#KeyUsagePropertyType": {
      "type": "enum",
      "members": {
        "ALL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ALL"
          }
        }
      }
    },
```

## Options / Props

### AccessControlEntry

- Kind: structure
- An access control entry allows or denies Active Directory groups based on their security identifiers (SIDs) from enrolling and/or autoenrolling with the template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupDisplayName` | string | no | length 0..256; pattern `^[\x20-\x7E]+$` | Name of the Active Directory group. This name does not need to match the group name in Active Directory. |
| `GroupSecurityIdentifier` | string | no | length 7..256; pattern `^S-[0-9]-([0-9]+-){1,14}[0-9]+$` | Security identifier (SID) of the group object from Active Directory. The SID starts with "S-". |
| `AccessRights` | [AccessRights](shapes-1.md#accessrights) | no |  | Permissions to allow or deny an Active Directory group to enroll or autoenroll certificates issued against a template. |
| `TemplateArn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |
| `CreatedAt` | timestamp | no |  | The date and time that the Access Control Entry was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the Access Control Entry was updated. |

### AccessControlEntrySummary

- Kind: structure
- Summary of group access control entries that allow or deny Active Directory groups based on their security identifiers (SIDs) from enrolling and/or autofenrolling with the template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupDisplayName` | string | no | length 0..256; pattern `^[\x20-\x7E]+$` | Name of the Active Directory group. This name does not need to match the group name in Active Directory. |
| `GroupSecurityIdentifier` | string | no | length 7..256; pattern `^S-[0-9]-([0-9]+-){1,14}[0-9]+$` | Security identifier (SID) of the group object from Active Directory. The SID starts with "S-". |
| `AccessRights` | [AccessRights](shapes-1.md#accessrights) | no |  | Allow or deny an Active Directory group from enrolling and autoenrolling certificates issued against a template. |
| `TemplateArn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |
| `CreatedAt` | timestamp | no |  | The date and time that the Access Control Entry was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the Access Control Entry was updated. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You can receive this error if you attempt to create a resource share when you don't have the required permissions. This can be caused by insufficient permissions in policies attached to your Amazon Web Services Identity and Access Management (IAM) principal. It can also happen because of restrictions in place from an Amazon Web Services Organizations service control policy (SCP) that affects your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### AccessRight

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### AccessRights

- Kind: structure
- Allow or deny permissions for an Active Directory group to enroll or autoenroll certificates for a template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enroll` | [AccessRight](shapes-1.md#accessright) | no |  | Allow or deny an Active Directory group from enrolling certificates issued against a template. |
| `AutoEnroll` | [AccessRight](shapes-1.md#accessright) | no |  | Allow or deny an Active Directory group from autoenrolling certificates issued against a template. The Active Directory group must be allowed to enroll to allow autoenrollment |

### ApplicationPolicies

- Kind: structure
- Application policies describe what the certificate can be used for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Critical` | boolean | no |  | Marks the application policy extension as critical. |
| `Policies` | list<[ApplicationPolicy](shapes-1.md#applicationpolicy)> | yes | length 1..100 | Application policies describe what the certificate can be used for. |

### ApplicationPolicy

- Kind: union
- Application policies describe what the certificate can be used for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyType` | [ApplicationPolicyType](shapes-1.md#applicationpolicytype) | no |  | The type of application policy |
| `PolicyObjectIdentifier` | string | no | length 1..64; pattern `^([0-2])\.([0-9]\|([0-3][0-9]))(\.([0-9]+)){0,126}$` | The object identifier (OID) of an application policy. |

### ApplicationPolicyType

- Kind: enum

| Value | Description |
|---|---|
| `ALL_APPLICATION_POLICIES` |  |
| `ANY_PURPOSE` |  |
| `ATTESTATION_IDENTITY_KEY_CERTIFICATE` |  |
| `CERTIFICATE_REQUEST_AGENT` |  |
| `CLIENT_AUTHENTICATION` |  |
| `CODE_SIGNING` |  |
| `CTL_USAGE` |  |
| `DIGITAL_RIGHTS` |  |
| `DIRECTORY_SERVICE_EMAIL_REPLICATION` |  |
| `DISALLOWED_LIST` |  |
| `DNS_SERVER_TRUST` |  |
| `DOCUMENT_ENCRYPTION` |  |
| `DOCUMENT_SIGNING` |  |
| `DYNAMIC_CODE_GENERATOR` |  |
| `EARLY_LAUNCH_ANTIMALWARE_DRIVER` |  |
| `EMBEDDED_WINDOWS_SYSTEM_COMPONENT_VERIFICATION` |  |
| `ENCLAVE` |  |
| `ENCRYPTING_FILE_SYSTEM` |  |
| `ENDORSEMENT_KEY_CERTIFICATE` |  |
| `FILE_RECOVERY` |  |
| `HAL_EXTENSION` |  |
| `IP_SECURITY_END_SYSTEM` |  |
| `IP_SECURITY_IKE_INTERMEDIATE` |  |
| `IP_SECURITY_TUNNEL_TERMINATION` |  |
| `IP_SECURITY_USER` |  |
| `ISOLATED_USER_MODE` |  |
| `KDC_AUTHENTICATION` |  |
| `KERNEL_MODE_CODE_SIGNING` |  |
| `KEY_PACK_LICENSES` |  |
| `KEY_RECOVERY` |  |
| `KEY_RECOVERY_AGENT` |  |
| `LICENSE_SERVER_VERIFICATION` |  |
| `LIFETIME_SIGNING` |  |
| `MICROSOFT_PUBLISHER` |  |
| `MICROSOFT_TIME_STAMPING` |  |
| `MICROSOFT_TRUST_LIST_SIGNING` |  |
| `OCSP_SIGNING` |  |
| `OEM_WINDOWS_SYSTEM_COMPONENT_VERIFICATION` |  |
| `PLATFORM_CERTIFICATE` |  |
| `PREVIEW_BUILD_SIGNING` |  |
| `PRIVATE_KEY_ARCHIVAL` |  |
| `PROTECTED_PROCESS_LIGHT_VERIFICATION` |  |
| `PROTECTED_PROCESS_VERIFICATION` |  |
| `QUALIFIED_SUBORDINATION` |  |
| `REVOKED_LIST_SIGNER` |  |
| `ROOT_PROGRAM_AUTO_UPDATE_CA_REVOCATION` |  |
| `ROOT_PROGRAM_AUTO_UPDATE_END_REVOCATION` |  |
| `ROOT_PROGRAM_NO_OSCP_FAILOVER_TO_CRL` |  |
| `ROOT_LIST_SIGNER` |  |
| `SECURE_EMAIL` |  |
| `SERVER_AUTHENTICATION` |  |
| `SMART_CARD_LOGIN` |  |
| `SPC_ENCRYPTED_DIGEST_RETRY_COUNT` |  |
| `SPC_RELAXED_PE_MARKER_CHECK` |  |
| `TIME_STAMPING` |  |
| `WINDOWS_HARDWARE_DRIVER_ATTESTED_VERIFICATION` |  |
| `WINDOWS_HARDWARE_DRIVER_EXTENDED_VERIFICATION` |  |
| `WINDOWS_HARDWARE_DRIVER_VERIFICATION` |  |
| `WINDOWS_HELLO_RECOVERY_KEY_ENCRYPTION` |  |
| `WINDOWS_KITS_COMPONENT` |  |
| `WINDOWS_RT_VERIFICATION` |  |
| `WINDOWS_SOFTWARE_EXTENSION_VERIFICATION` |  |
| `WINDOWS_STORE` |  |
| `WINDOWS_SYSTEM_COMPONENT_VERIFICATION` |  |
| `WINDOWS_TCB_COMPONENT` |  |
| `WINDOWS_THIRD_PARTY_APPLICATION_COMPONENT` |  |
| `WINDOWS_UPDATE` |  |

### CertificateValidity

- Kind: structure
- Information describing the end of the validity period of the certificate. This parameter sets the “Not After” date for the certificate. Certificate validity is the period of time during which a certificate is valid. Validity can be expressed as an explicit date and time when the certificate expires, or as a span of time after issuance, stated in days, months, or years. For more information, see Validity in RFC 5280. This value is unaffected when ValidityNotBefore is also specified. For example, if Validity is set to 20 days in the future, the certificate will expire 20 days from issuance time regardless of the ValidityNotBefore value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValidityPeriod` | [ValidityPeriod](shapes-1.md#validityperiod) | yes |  | Information describing the end of the validity period of the certificate. This parameter sets the “Not After” date for the certificate. Certificate validity is the period of time during which a certificate is valid. Validity can be expressed as an explicit date and time when the certificate expires, or as a span of time after issuance, stated in days, months, or years. For more information, see Validity in RFC 5280. This value is unaffected when ValidityNotBefore is also specified. For example, if Validity is set to 20 days in the future, the certificate will expire 20 days from issuance time regardless of the ValidityNotBefore value. |
| `RenewalPeriod` | [ValidityPeriod](shapes-1.md#validityperiod) | yes |  | Renewal period is the period of time before certificate expiration when a new certificate will be requested. |

### ClientCompatibilityV2

- Kind: enum

| Value | Description |
|---|---|
| `WINDOWS_SERVER_2003` |  |
| `WINDOWS_SERVER_2008` |  |
| `WINDOWS_SERVER_2008_R2` |  |
| `WINDOWS_SERVER_2012` |  |
| `WINDOWS_SERVER_2012_R2` |  |
| `WINDOWS_SERVER_2016` |  |

### ClientCompatibilityV3

- Kind: enum

| Value | Description |
|---|---|
| `WINDOWS_SERVER_2008` |  |
| `WINDOWS_SERVER_2008_R2` |  |
| `WINDOWS_SERVER_2012` |  |
| `WINDOWS_SERVER_2012_R2` |  |
| `WINDOWS_SERVER_2016` |  |

### ClientCompatibilityV4

- Kind: enum

| Value | Description |
|---|---|
| `WINDOWS_SERVER_2012` |  |
| `WINDOWS_SERVER_2012_R2` |  |
| `WINDOWS_SERVER_2016` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This request cannot be completed for one of the following reasons because the requested resource was being concurrently modified by another request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | The identifier of the Amazon Web Services resource. |
| `ResourceType` | string | yes |  | The resource type, which can be one of `Connector`, `Template`, `TemplateGroupAccessControlEntry`, `ServicePrincipalName`, or `DirectoryRegistration`. |

### Connector

- Kind: structure
- Amazon Web Services Private CA Connector for Active Directory is a service that links your Active Directory with Amazon Web Services Private CA. The connector brokers the exchange of certificates from Amazon Web Services Private CA to domain-joined users and machines managed with Active Directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |
| `CertificateAuthorityArn` | string | no | length 5..200; pattern `^arn:[\w-]+:acm-pca:[\w-]+:[0-9]+:certificate-authority\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the certificate authority being used. |
| `CertificateEnrollmentPolicyServerEndpoint` | string | no |  | Certificate enrollment endpoint for Active Directory domain-joined objects reach out to when requesting certificates. |
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the Active Directory. |
| `VpcInformation` | [VpcInformation](shapes-1.md#vpcinformation) | no |  | Information of the VPC and security group(s) used with the connector. |
| `Status` | [ConnectorStatus](shapes-1.md#connectorstatus) | no |  | Status of the connector. Status can be creating, active, deleting, or failed. |
| `StatusReason` | [ConnectorStatusReason](shapes-1.md#connectorstatusreason) | no |  | Additional information about the connector status if the status is failed. |
| `CreatedAt` | timestamp | no |  | The date and time that the connector was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the connector was updated. |

### ConnectorStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### ConnectorStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `CA_CERTIFICATE_REGISTRATION_FAILED` |  |
| `DIRECTORY_ACCESS_DENIED` |  |
| `INTERNAL_FAILURE` |  |
| `INSUFFICIENT_FREE_ADDRESSES` |  |
| `INVALID_SUBNET_IP_PROTOCOL` |  |
| `PRIVATECA_ACCESS_DENIED` |  |
| `PRIVATECA_RESOURCE_NOT_FOUND` |  |
| `SECURITY_GROUP_NOT_IN_VPC` |  |
| `VPC_ACCESS_DENIED` |  |
| `VPC_ENDPOINT_LIMIT_EXCEEDED` |  |
| `VPC_RESOURCE_NOT_FOUND` |  |

### ConnectorSummary

- Kind: structure
- Summary description of the Amazon Web Services Private CA AD connectors belonging to an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |
| `CertificateAuthorityArn` | string | no | length 5..200; pattern `^arn:[\w-]+:acm-pca:[\w-]+:[0-9]+:certificate-authority\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the certificate authority being used. |
| `CertificateEnrollmentPolicyServerEndpoint` | string | no |  | Certificate enrollment endpoint for Active Directory domain-joined objects to request certificates. |
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the Active Directory. |
| `VpcInformation` | [VpcInformation](shapes-1.md#vpcinformation) | no |  | Information of the VPC and security group(s) used with the connector. |
| `Status` | [ConnectorStatus](shapes-1.md#connectorstatus) | no |  | Status of the connector. Status can be creating, active, deleting, or failed. |
| `StatusReason` | [ConnectorStatusReason](shapes-1.md#connectorstatusreason) | no |  | Additional information about the connector status if the status is failed. |
| `CreatedAt` | timestamp | no |  | The date and time that the connector was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the connector was updated. |

### DirectoryRegistration

- Kind: structure
- The directory registration represents the authorization of the connector service with a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called CreateDirectoryRegistration. |
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the Active Directory. |
| `Status` | [DirectoryRegistrationStatus](shapes-1.md#directoryregistrationstatus) | no |  | Status of the directory registration. |
| `StatusReason` | [DirectoryRegistrationStatusReason](shapes-1.md#directoryregistrationstatusreason) | no |  | Additional information about the directory registration status if the status is failed. |
| `CreatedAt` | timestamp | no |  | The date and time that the directory registration was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the directory registration was updated. |

### DirectoryRegistrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### DirectoryRegistrationStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `DIRECTORY_ACCESS_DENIED` |  |
| `DIRECTORY_RESOURCE_NOT_FOUND` |  |
| `DIRECTORY_NOT_ACTIVE` |  |
| `DIRECTORY_NOT_REACHABLE` |  |
| `DIRECTORY_TYPE_NOT_SUPPORTED` |  |
| `INTERNAL_FAILURE` |  |

### DirectoryRegistrationSummary

- Kind: structure
- The directory registration represents the authorization of the connector service with the Active Directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration.html). |
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the Active Directory. |
| `Status` | [DirectoryRegistrationStatus](shapes-1.md#directoryregistrationstatus) | no |  | Status of the directory registration. |
| `StatusReason` | [DirectoryRegistrationStatusReason](shapes-1.md#directoryregistrationstatusreason) | no |  | Additional information about the directory registration status if the status is failed. |
| `CreatedAt` | timestamp | no |  | The date and time that the directory registration was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the directory registration was updated. |

### EnrollmentFlagsV2

- Kind: structure
- Template configurations for v2 template schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeSymmetricAlgorithms` | boolean | no |  | Include symmetric algorithms allowed by the subject. |
| `UserInteractionRequired` | boolean | no |  | Require user interaction when the subject is enrolled and the private key associated with the certificate is used. |
| `RemoveInvalidCertificateFromPersonalStore` | boolean | no |  | Delete expired or revoked certificates instead of archiving them. |
| `NoSecurityExtension` | boolean | no |  | This flag instructs the CA to not include the security extension szOID_NTDS_CA_SECURITY_EXT (OID:1.3.6.1.4.1.311.25.2), as specified in [MS-WCCE] sections 2.2.2.7.7.4 and 3.2.2.6.2.1.4.5.9, in the issued certificate. This addresses a Windows Kerberos elevation-of-privilege vulnerability. |
| `EnableKeyReuseOnNtTokenKeysetStorageFull` | boolean | no |  | Allow renewal using the same key. |

### EnrollmentFlagsV3

- Kind: structure
- Template configurations for v3 template schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeSymmetricAlgorithms` | boolean | no |  | Include symmetric algorithms allowed by the subject. |
| `UserInteractionRequired` | boolean | no |  | Require user interaction when the subject is enrolled and the private key associated with the certificate is used. |
| `RemoveInvalidCertificateFromPersonalStore` | boolean | no |  | Delete expired or revoked certificates instead of archiving them. |
| `NoSecurityExtension` | boolean | no |  | This flag instructs the CA to not include the security extension szOID_NTDS_CA_SECURITY_EXT (OID:1.3.6.1.4.1.311.25.2), as specified in [MS-WCCE] sections 2.2.2.7.7.4 and 3.2.2.6.2.1.4.5.9, in the issued certificate. This addresses a Windows Kerberos elevation-of-privilege vulnerability. |
| `EnableKeyReuseOnNtTokenKeysetStorageFull` | boolean | no |  | Allow renewal using the same key. |

### EnrollmentFlagsV4

- Kind: structure
- Template configurations for v4 template schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeSymmetricAlgorithms` | boolean | no |  | Include symmetric algorithms allowed by the subject. |
| `UserInteractionRequired` | boolean | no |  | Require user interaction when the subject is enrolled and the private key associated with the certificate is used. |
| `RemoveInvalidCertificateFromPersonalStore` | boolean | no |  | Delete expired or revoked certificates instead of archiving them. |
| `NoSecurityExtension` | boolean | no |  | This flag instructs the CA to not include the security extension szOID_NTDS_CA_SECURITY_EXT (OID:1.3.6.1.4.1.311.25.2), as specified in [MS-WCCE] sections 2.2.2.7.7.4 and 3.2.2.6.2.1.4.5.9, in the issued certificate. This addresses a Windows Kerberos elevation-of-privilege vulnerability. |
| `EnableKeyReuseOnNtTokenKeysetStorageFull` | boolean | no |  | Allow renewal using the same key. |

### ExtensionsV2

- Kind: structure
- Certificate extensions for v2 template schema

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyUsage` | [KeyUsage](shapes-1.md#keyusage) | yes |  | The key usage extension defines the purpose (e.g., encipherment, signature, certificate signing) of the key contained in the certificate. |
| `ApplicationPolicies` | [ApplicationPolicies](shapes-1.md#applicationpolicies) | no |  | Application policies specify what the certificate is used for and its purpose. |

### ExtensionsV3

- Kind: structure
- Certificate extensions for v3 template schema

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyUsage` | [KeyUsage](shapes-1.md#keyusage) | yes |  | The key usage extension defines the purpose (e.g., encipherment, signature, certificate signing) of the key contained in the certificate. |
| `ApplicationPolicies` | [ApplicationPolicies](shapes-1.md#applicationpolicies) | no |  | Application policies specify what the certificate is used for and its purpose. |

### ExtensionsV4

- Kind: structure
- Certificate extensions for v4 template schema

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyUsage` | [KeyUsage](shapes-1.md#keyusage) | yes |  | The key usage extension defines the purpose (e.g., encipherment, signature) of the key contained in the certificate. |
| `ApplicationPolicies` | [ApplicationPolicies](shapes-1.md#applicationpolicies) | no |  | Application policies specify what the certificate is used for and its purpose. |

### GeneralFlagsV2

- Kind: structure
- General flags for v2 template schema that defines if the template is for a machine or a user and if the template can be issued using autoenrollment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoEnrollment` | boolean | no |  | Allows certificate issuance using autoenrollment. Set to TRUE to allow autoenrollment. |
| `MachineType` | boolean | no |  | Defines if the template is for machines or users. Set to TRUE if the template is for machines. Set to FALSE if the template is for users. |

### GeneralFlagsV3

- Kind: structure
- General flags for v3 template schema that defines if the template is for a machine or a user and if the template can be issued using autoenrollment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoEnrollment` | boolean | no |  | Allows certificate issuance using autoenrollment. Set to TRUE to allow autoenrollment. |
| `MachineType` | boolean | no |  | Defines if the template is for machines or users. Set to TRUE if the template is for machines. Set to FALSE if the template is for users |

### GeneralFlagsV4

- Kind: structure
- General flags for v4 template schema that defines if the template is for a machine or a user and if the template can be issued using autoenrollment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoEnrollment` | boolean | no |  | Allows certificate issuance using autoenrollment. Set to TRUE to allow autoenrollment. |
| `MachineType` | boolean | no |  | Defines if the template is for machines or users. Set to TRUE if the template is for machines. Set to FALSE if the template is for users |

### HashAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `SHA256` |  |
| `SHA384` |  |
| `SHA512` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure with an internal server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUALSTACK` |  |

### KeySpec

- Kind: enum

| Value | Description |
|---|---|
| `KEY_EXCHANGE` |  |
| `SIGNATURE` |  |

### KeyUsage

- Kind: structure
- The key usage extension defines the purpose (e.g., encipherment, signature) of the key contained in the certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Critical` | boolean | no |  | Sets the key usage extension to critical. |
| `UsageFlags` | [KeyUsageFlags](shapes-1.md#keyusageflags) | yes |  | The key usage flags represent the purpose (e.g., encipherment, signature) of the key contained in the certificate. |

### KeyUsageFlags

- Kind: structure
- The key usage flags represent the purpose (e.g., encipherment, signature) of the key contained in the certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DigitalSignature` | boolean | no |  | The digitalSignature is asserted when the subject public key is used for verifying digital signatures. |
| `NonRepudiation` | boolean | no |  | NonRepudiation is asserted when the subject public key is used to verify digital signatures. |
| `KeyEncipherment` | boolean | no |  | KeyEncipherment is asserted when the subject public key is used for enciphering private or secret keys, i.e., for key transport. |
| `DataEncipherment` | boolean | no |  | DataEncipherment is asserted when the subject public key is used for directly enciphering raw user data without the use of an intermediate symmetric cipher. |
| `KeyAgreement` | boolean | no |  | KeyAgreement is asserted when the subject public key is used for key agreement. |

### KeyUsageProperty

- Kind: union
- The key usage property defines the purpose of the private key contained in the certificate. You can specify specific purposes using property flags or all by using property type ALL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyType` | [KeyUsagePropertyType](shapes-1.md#keyusagepropertytype) | no |  | You can specify all key usages using property type ALL. You can use property type or property flags but not both. |
| `PropertyFlags` | [KeyUsagePropertyFlags](shapes-1.md#keyusagepropertyflags) | no |  | You can specify key usage for encryption, key agreement, and signature. You can use property flags or property type but not both. |

### KeyUsagePropertyFlags

- Kind: structure
- Specifies key usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Decrypt` | boolean | no |  | Allows key for encryption and decryption. |
| `KeyAgreement` | boolean | no |  | Allows key exchange without encryption. |
| `Sign` | boolean | no |  | Allow key use for digital signature. |

### KeyUsagePropertyType

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |

### PrivateKeyAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `RSA` |  |
| `ECDH_P256` |  |
| `ECDH_P384` |  |
| `ECDH_P521` |  |

### PrivateKeyAttributesV2

- Kind: structure
- Defines the attributes of the private key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimalKeyLength` | integer | yes | range 1.. | Set the minimum key length of the private key. |
| `KeySpec` | [KeySpec](shapes-1.md#keyspec) | yes |  | Defines the purpose of the private key. Set it to "KEY_EXCHANGE" or "SIGNATURE" value. |
| `CryptoProviders` | list<string> | no | length 1..100 | Defines the cryptographic providers used to generate the private key. |

### PrivateKeyAttributesV3

- Kind: structure
- Defines the attributes of the private key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimalKeyLength` | integer | yes | range 1.. | Set the minimum key length of the private key. |
| `KeySpec` | [KeySpec](shapes-1.md#keyspec) | yes |  | Defines the purpose of the private key. Set it to "KEY_EXCHANGE" or "SIGNATURE" value. |
| `CryptoProviders` | list<string> | no | length 1..100 | Defines the cryptographic providers used to generate the private key. |
| `KeyUsageProperty` | [KeyUsageProperty](shapes-1.md#keyusageproperty) | yes |  | The key usage property defines the purpose of the private key contained in the certificate. You can specify specific purposes using property flags or all by using property type ALL. |
| `Algorithm` | [PrivateKeyAlgorithm](shapes-1.md#privatekeyalgorithm) | yes |  | Defines the algorithm used to generate the private key. |

### PrivateKeyAttributesV4

- Kind: structure
- Defines the attributes of the private key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimalKeyLength` | integer | yes | range 1.. | Set the minimum key length of the private key. |
| `KeySpec` | [KeySpec](shapes-1.md#keyspec) | yes |  | Defines the purpose of the private key. Set it to "KEY_EXCHANGE" or "SIGNATURE" value. |
| `CryptoProviders` | list<string> | no | length 1..100 | Defines the cryptographic providers used to generate the private key. |
| `KeyUsageProperty` | [KeyUsageProperty](shapes-1.md#keyusageproperty) | no |  | The key usage property defines the purpose of the private key contained in the certificate. You can specify specific purposes using property flags or all by using property type ALL. |
| `Algorithm` | [PrivateKeyAlgorithm](shapes-1.md#privatekeyalgorithm) | no |  | Defines the algorithm used to generate the private key. |

### PrivateKeyFlagsV2

- Kind: structure
- Private key flags for v2 templates specify the client compatibility, if the private key can be exported, and if user input is required when using a private key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportableKey` | boolean | no |  | Allows the private key to be exported. |
| `StrongKeyProtectionRequired` | boolean | no |  | Require user input when using the private key for enrollment. |
| `ClientVersion` | [ClientCompatibilityV2](shapes-1.md#clientcompatibilityv2) | yes |  | Defines the minimum client compatibility. |

### PrivateKeyFlagsV3

- Kind: structure
- Private key flags for v3 templates specify the client compatibility, if the private key can be exported, if user input is required when using a private key, and if an alternate signature algorithm should be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportableKey` | boolean | no |  | Allows the private key to be exported. |
| `StrongKeyProtectionRequired` | boolean | no |  | Requirer user input when using the private key for enrollment. |
| `RequireAlternateSignatureAlgorithm` | boolean | no |  | Reguires the PKCS #1 v2.1 signature format for certificates. You should verify that your CA, objects, and applications can accept this signature format. |
| `ClientVersion` | [ClientCompatibilityV3](shapes-1.md#clientcompatibilityv3) | yes |  | Defines the minimum client compatibility. |

### PrivateKeyFlagsV4

- Kind: structure
- Private key flags for v4 templates specify the client compatibility, if the private key can be exported, if user input is required when using a private key, if an alternate signature algorithm should be used, and if certificates are renewed using the same private key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportableKey` | boolean | no |  | Allows the private key to be exported. |
| `StrongKeyProtectionRequired` | boolean | no |  | Require user input when using the private key for enrollment. |
| `RequireAlternateSignatureAlgorithm` | boolean | no |  | Requires the PKCS #1 v2.1 signature format for certificates. You should verify that your CA, objects, and applications can accept this signature format. |
| `RequireSameKeyRenewal` | boolean | no |  | Renew certificate using the same private key. |
| `UseLegacyProvider` | boolean | no |  | Specifies the cryptographic service provider category used to generate private keys. Set to TRUE to use Legacy Cryptographic Service Providers and FALSE to use Key Storage Providers. |
| `ClientVersion` | [ClientCompatibilityV4](shapes-1.md#clientcompatibilityv4) | yes |  | Defines the minimum client compatibility. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | The identifier of the Amazon Web Services resource. |
| `ResourceType` | string | yes |  | The resource type, which can be one of `Connector`, `Template`, `TemplateGroupAccessControlEntry`, `ServicePrincipalName`, or `DirectoryRegistration`. |

### ServicePrincipalName

- Kind: structure
- The service principal name that the connector uses to authenticate with Active Directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryRegistrationArn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration.html). |
| `ConnectorArn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector.html](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |
| `Status` | [ServicePrincipalNameStatus](shapes-1.md#serviceprincipalnamestatus) | no |  | The status of a service principal name. |
| `StatusReason` | [ServicePrincipalNameStatusReason](shapes-1.md#serviceprincipalnamestatusreason) | no |  | Additional information for the status of a service principal name if the status is failed. |
| `CreatedAt` | timestamp | no |  | The date and time that the service principal name was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the service principal name was updated. |

### ServicePrincipalNameStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### ServicePrincipalNameStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `DIRECTORY_ACCESS_DENIED` |  |
| `DIRECTORY_NOT_REACHABLE` |  |
| `DIRECTORY_RESOURCE_NOT_FOUND` |  |
| `SPN_EXISTS_ON_DIFFERENT_AD_OBJECT` |  |
| `SPN_LIMIT_EXCEEDED` |  |
| `INTERNAL_FAILURE` |  |
| `DIRECTORY_NOT_ACTIVE` |  |

### ServicePrincipalNameSummary

- Kind: structure
- The service principal name that the connector uses to authenticate with Active Directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryRegistrationArn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration.html). |
| `ConnectorArn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |
| `Status` | [ServicePrincipalNameStatus](shapes-1.md#serviceprincipalnamestatus) | no |  | The status of a service principal name. |
| `StatusReason` | [ServicePrincipalNameStatusReason](shapes-1.md#serviceprincipalnamestatusreason) | no |  | Additional information for the status of a service principal name if the status is failed. |
| `CreatedAt` | timestamp | no |  | The date and time that the service principal name was created. |
| `UpdatedAt` | timestamp | no |  | Time when the service principal name was updated. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | The identifier of the Amazon Web Services resource. |
| `ResourceType` | string | yes |  | The resource type, which can be one of `Connector`, `Template`, `TemplateGroupAccessControlEntry`, `ServicePrincipalName`, or `DirectoryRegistration`. |
| `ServiceCode` | string | yes |  | Identifies the originating service. |
| `QuotaCode` | string | yes |  | The code associated with the service quota. |

### SubjectNameFlagsV2

- Kind: structure
- Information to include in the subject name and alternate subject name of the certificate. The subject name can be common name, directory path, DNS as common name, or left blank. You can optionally include email to the subject name for user templates. If you leave the subject name blank then you must set a subject alternate name. The subject alternate name (SAN) can include globally unique identifier (GUID), DNS, domain DNS, email, service principal name (SPN), and user principal name (UPN). You can leave the SAN blank. If you leave the SAN blank, then you must set a subject name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SanRequireDomainDns` | boolean | no |  | Include the domain DNS in the subject alternate name. |
| `SanRequireSpn` | boolean | no |  | Include the service principal name (SPN) in the subject alternate name. |
| `SanRequireDirectoryGuid` | boolean | no |  | Include the globally unique identifier (GUID) in the subject alternate name. |
| `SanRequireUpn` | boolean | no |  | Include the user principal name (UPN) in the subject alternate name. |
| `SanRequireEmail` | boolean | no |  | Include the subject's email in the subject alternate name. |
| `SanRequireDns` | boolean | no |  | Include the DNS in the subject alternate name. |
| `RequireDnsAsCn` | boolean | no |  | Include the DNS as common name in the subject name. |
| `RequireEmail` | boolean | no |  | Include the subject's email in the subject name. |
| `RequireCommonName` | boolean | no |  | Include the common name in the subject name. |
| `RequireDirectoryPath` | boolean | no |  | Include the directory path in the subject name. |

### SubjectNameFlagsV3

- Kind: structure
- Information to include in the subject name and alternate subject name of the certificate. The subject name can be common name, directory path, DNS as common name, or left blank. You can optionally include email to the subject name for user templates. If you leave the subject name blank then you must set a subject alternate name. The subject alternate name (SAN) can include globally unique identifier (GUID), DNS, domain DNS, email, service principal name (SPN), and user principal name (UPN). You can leave the SAN blank. If you leave the SAN blank, then you must set a subject name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SanRequireDomainDns` | boolean | no |  | Include the domain DNS in the subject alternate name. |
| `SanRequireSpn` | boolean | no |  | Include the service principal name (SPN) in the subject alternate name. |
| `SanRequireDirectoryGuid` | boolean | no |  | Include the globally unique identifier (GUID) in the subject alternate name. |
| `SanRequireUpn` | boolean | no |  | Include the user principal name (UPN) in the subject alternate name. |
| `SanRequireEmail` | boolean | no |  | Include the subject's email in the subject alternate name. |
| `SanRequireDns` | boolean | no |  | Include the DNS in the subject alternate name. |
| `RequireDnsAsCn` | boolean | no |  | Include the DNS as common name in the subject name. |
| `RequireEmail` | boolean | no |  | Include the subject's email in the subject name. |
| `RequireCommonName` | boolean | no |  | Include the common name in the subject name. |
| `RequireDirectoryPath` | boolean | no |  | Include the directory path in the subject name. |

### SubjectNameFlagsV4

- Kind: structure
- Information to include in the subject name and alternate subject name of the certificate. The subject name can be common name, directory path, DNS as common name, or left blank. You can optionally include email to the subject name for user templates. If you leave the subject name blank then you must set a subject alternate name. The subject alternate name (SAN) can include globally unique identifier (GUID), DNS, domain DNS, email, service principal name (SPN), and user principal name (UPN). You can leave the SAN blank. If you leave the SAN blank, then you must set a subject name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SanRequireDomainDns` | boolean | no |  | Include the domain DNS in the subject alternate name. |
| `SanRequireSpn` | boolean | no |  | Include the service principal name (SPN) in the subject alternate name. |
| `SanRequireDirectoryGuid` | boolean | no |  | Include the globally unique identifier (GUID) in the subject alternate name. |
| `SanRequireUpn` | boolean | no |  | Include the user principal name (UPN) in the subject alternate name. |
| `SanRequireEmail` | boolean | no |  | Include the subject's email in the subject alternate name. |
| `SanRequireDns` | boolean | no |  | Include the DNS in the subject alternate name. |
| `RequireDnsAsCn` | boolean | no |  | Include the DNS as common name in the subject name. |
| `RequireEmail` | boolean | no |  | Include the subject's email in the subject name. |
| `RequireCommonName` | boolean | no |  | Include the common name in the subject name. |
| `RequireDirectoryPath` | boolean | no |  | Include the directory path in the subject name. |

### Template

- Kind: structure
- An Active Directory compatible certificate template. Connectors issue certificates against these templates based on the requestor's Active Directory group membership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |
| `ConnectorArn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |
| `Definition` | [TemplateDefinition](shapes-1.md#templatedefinition) | no |  | Template configuration to define the information included in certificates. Define certificate validity and renewal periods, certificate request handling and enrollment options, key usage extensions, application policies, and cryptography settings. |
| `Name` | string | no | length 1..64; pattern `^(?!^\s+$)((?![\x5c'\x2b,;<=>#\x22])([\x20-\x7E]))+$` | Name of the templates. Template names must be unique. |
| `ObjectIdentifier` | string | no | length 1..64; pattern `^([0-2])\.([0-9]\|([0-3][0-9]))(\.([0-9]+)){0,126}$` | Object identifier of a template. |
| `PolicySchema` | integer | no |  | The template schema version. Template schema versions can be v2, v3, or v4. The template configuration options change based on the template schema version. |
| `Status` | [TemplateStatus](shapes-1.md#templatestatus) | no |  | Status of the template. Status can be creating, active, deleting, or failed. |
| `Revision` | [TemplateRevision](shapes-1.md#templaterevision) | no |  | The version of the template. Template updates will increment the minor revision. Re-enrolling all certificate holders will increment the major revision. |
| `CreatedAt` | timestamp | no |  | The date and time that the template was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the template was updated. |

### TemplateDefinition

- Kind: union
- Template configuration to define the information included in certificates. Define certificate validity and renewal periods, certificate request handling and enrollment options, key usage extensions, application policies, and cryptography settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateV2` | [TemplateV2](shapes-1.md#templatev2) | no |  | Template configuration to define the information included in certificates. Define certificate validity and renewal periods, certificate request handling and enrollment options, key usage extensions, application policies, and cryptography settings. |
| `TemplateV3` | [TemplateV3](shapes-1.md#templatev3) | no |  | Template configuration to define the information included in certificates. Define certificate validity and renewal periods, certificate request handling and enrollment options, key usage extensions, application policies, and cryptography settings. |
| `TemplateV4` | [TemplateV4](shapes-1.md#templatev4) | no |  | Template configuration to define the information included in certificates. Define certificate validity and renewal periods, certificate request handling and enrollment options, key usage extensions, application policies, and cryptography settings. |

### TemplateRevision

- Kind: structure
- The revision version of the template. Template updates will increment the minor revision. Re-enrolling all certificate holders will increment the major revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MajorRevision` | integer | yes |  | The revision version of the template. Re-enrolling all certificate holders will increment the major revision. |
| `MinorRevision` | integer | yes |  | The revision version of the template. Re-enrolling all certificate holders will increment the major revision. |

### TemplateStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |

### TemplateSummary

- Kind: structure
- An Active Directory compatible certificate template. Connectors issue certificates against these templates based on the requestor's Active Directory group membership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |
| `ConnectorArn` | string | no | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |
| `Definition` | [TemplateDefinition](shapes-1.md#templatedefinition) | no |  | Template configuration to define the information included in certificates. Define certificate validity and renewal periods, certificate request handling and enrollment options, key usage extensions, application policies, and cryptography settings. |
| `Name` | string | no | length 1..64; pattern `^(?!^\s+$)((?![\x5c'\x2b,;<=>#\x22])([\x20-\x7E]))+$` | Name of the template. The template name must be unique. |
| `ObjectIdentifier` | string | no | length 1..64; pattern `^([0-2])\.([0-9]\|([0-3][0-9]))(\.([0-9]+)){0,126}$` | Object identifier of a template. |
| `PolicySchema` | integer | no |  | The template schema version. Template schema versions can be v2, v3, or v4. The template configuration options change based on the template schema version. |
| `Status` | [TemplateStatus](shapes-1.md#templatestatus) | no |  | Status of the template. Status can be creating, active, deleting, or failed. |
| `Revision` | [TemplateRevision](shapes-1.md#templaterevision) | no |  | The revision version of the template. Template updates will increment the minor revision. Re-enrolling all certificate holders will increment the major revision. |
| `CreatedAt` | timestamp | no |  | The date and time that the template was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the template was updated. |

### TemplateV2

- Kind: structure
- v2 template schema that uses Legacy Cryptographic Providers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateValidity` | [CertificateValidity](shapes-1.md#certificatevalidity) | yes |  | Certificate validity describes the validity and renewal periods of a certificate. |
| `SupersededTemplates` | list<string> | no | length 1..100 | List of templates in Active Directory that are superseded by this template. |
| `PrivateKeyAttributes` | [PrivateKeyAttributesV2](shapes-1.md#privatekeyattributesv2) | yes |  | Private key attributes allow you to specify the minimal key length, key spec, and cryptographic providers for the private key of a certificate for v2 templates. V2 templates allow you to use Legacy Cryptographic Service Providers. |
| `PrivateKeyFlags` | [PrivateKeyFlagsV2](shapes-1.md#privatekeyflagsv2) | yes |  | Private key flags for v2 templates specify the client compatibility, if the private key can be exported, and if user input is required when using a private key. |
| `EnrollmentFlags` | [EnrollmentFlagsV2](shapes-1.md#enrollmentflagsv2) | yes |  | Enrollment flags describe the enrollment settings for certificates such as using the existing private key and deleting expired or revoked certificates. |
| `SubjectNameFlags` | [SubjectNameFlagsV2](shapes-1.md#subjectnameflagsv2) | yes |  | Subject name flags describe the subject name and subject alternate name that is included in a certificate. |
| `GeneralFlags` | [GeneralFlagsV2](shapes-1.md#generalflagsv2) | yes |  | General flags describe whether the template is used for computers or users and if the template can be used with autoenrollment. |
| `Extensions` | [ExtensionsV2](shapes-1.md#extensionsv2) | yes |  | Extensions describe the key usage extensions and application policies for a template. |

### TemplateV3

- Kind: structure
- v3 template schema that uses Key Storage Providers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateValidity` | [CertificateValidity](shapes-1.md#certificatevalidity) | yes |  | Certificate validity describes the validity and renewal periods of a certificate. |
| `SupersededTemplates` | list<string> | no | length 1..100 | List of templates in Active Directory that are superseded by this template. |
| `PrivateKeyAttributes` | [PrivateKeyAttributesV3](shapes-1.md#privatekeyattributesv3) | yes |  | Private key attributes allow you to specify the algorithm, minimal key length, key spec, key usage, and cryptographic providers for the private key of a certificate for v3 templates. V3 templates allow you to use Key Storage Providers. |
| `PrivateKeyFlags` | [PrivateKeyFlagsV3](shapes-1.md#privatekeyflagsv3) | yes |  | Private key flags for v3 templates specify the client compatibility, if the private key can be exported, if user input is required when using a private key, and if an alternate signature algorithm should be used. |
| `EnrollmentFlags` | [EnrollmentFlagsV3](shapes-1.md#enrollmentflagsv3) | yes |  | Enrollment flags describe the enrollment settings for certificates such as using the existing private key and deleting expired or revoked certificates. |
| `SubjectNameFlags` | [SubjectNameFlagsV3](shapes-1.md#subjectnameflagsv3) | yes |  | Subject name flags describe the subject name and subject alternate name that is included in a certificate. |
| `GeneralFlags` | [GeneralFlagsV3](shapes-1.md#generalflagsv3) | yes |  | General flags describe whether the template is used for computers or users and if the template can be used with autoenrollment. |
| `HashAlgorithm` | [HashAlgorithm](shapes-1.md#hashalgorithm) | yes |  | Specifies the hash algorithm used to hash the private key. |
| `Extensions` | [ExtensionsV3](shapes-1.md#extensionsv3) | yes |  | Extensions describe the key usage extensions and application policies for a template. |

### TemplateV4

- Kind: structure
- v4 template schema that can use either Legacy Cryptographic Providers or Key Storage Providers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateValidity` | [CertificateValidity](shapes-1.md#certificatevalidity) | yes |  | Certificate validity describes the validity and renewal periods of a certificate. |
| `SupersededTemplates` | list<string> | no | length 1..100 | List of templates in Active Directory that are superseded by this template. |
| `PrivateKeyAttributes` | [PrivateKeyAttributesV4](shapes-1.md#privatekeyattributesv4) | yes |  | Private key attributes allow you to specify the minimal key length, key spec, key usage, and cryptographic providers for the private key of a certificate for v4 templates. V4 templates allow you to use either Key Storage Providers or Legacy Cryptographic Service Providers. You specify the cryptography provider category in private key flags. |
| `PrivateKeyFlags` | [PrivateKeyFlagsV4](shapes-1.md#privatekeyflagsv4) | yes |  | Private key flags for v4 templates specify the client compatibility, if the private key can be exported, if user input is required when using a private key, if an alternate signature algorithm should be used, and if certificates are renewed using the same private key. |
| `EnrollmentFlags` | [EnrollmentFlagsV4](shapes-1.md#enrollmentflagsv4) | yes |  | Enrollment flags describe the enrollment settings for certificates using the existing private key and deleting expired or revoked certificates. |
| `SubjectNameFlags` | [SubjectNameFlagsV4](shapes-1.md#subjectnameflagsv4) | yes |  | Subject name flags describe the subject name and subject alternate name that is included in a certificate. |
| `GeneralFlags` | [GeneralFlagsV4](shapes-1.md#generalflagsv4) | yes |  | General flags describe whether the template is used for computers or users and if the template can be used with autoenrollment. |
| `HashAlgorithm` | [HashAlgorithm](shapes-1.md#hashalgorithm) | no |  | Specifies the hash algorithm used to hash the private key. Hash algorithm can only be specified when using Key Storage Providers. |
| `Extensions` | [ExtensionsV4](shapes-1.md#extensionsv4) | yes |  | Extensions describe the key usage extensions and application policies for a template. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The limit on the number of requests per second was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ServiceCode` | string | no |  | Identifies the originating service. |
| `QuotaCode` | string | no |  | The code associated with the quota. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- An input validation error occurred. For example, invalid characters in a template name, or if a pagination token is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason for the validation error. This won't be return for every validation exception. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `FIELD_VALIDATION_FAILED` |  |
| `INVALID_PERMISSION` |  |
| `INVALID_CA_SUBJECT` |  |
| `INVALID_STATE` |  |
| `MISMATCHED_CONNECTOR` |  |
| `MISMATCHED_VPC` |  |
| `NO_CLIENT_TOKEN` |  |
| `UNKNOWN_OPERATION` |  |
| `OTHER` |  |

### ValidityPeriod

- Kind: structure
- Information describing the end of the validity period of the certificate. This parameter sets the “Not After” date for the certificate. Certificate validity is the period of time during which a certificate is valid. Validity can be expressed as an explicit date and time when the certificate expires, or as a span of time after issuance, stated in hours, days, months, or years. For more information, see Validity in RFC 5280. This value is unaffected when ValidityNotBefore is also specified. For example, if Validity is set to 20 days in the future, the certificate will expire 20 days from issuance time regardless of the ValidityNotBefore value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeriodType` | [ValidityPeriodType](shapes-1.md#validityperiodtype) | yes |  | The unit of time. You can select hours, days, weeks, months, and years. |
| `Period` | long | yes | range 1..8766000 | The numeric value for the validity period. |

### ValidityPeriodType

- Kind: enum

| Value | Description |
|---|---|
| `HOURS` |  |
| `DAYS` |  |
| `WEEKS` |  |
| `MONTHS` |  |
| `YEARS` |  |

### VpcInformation

- Kind: structure
- Information about your VPC and security groups used with the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The VPC IP address type. |
| `SecurityGroupIds` | list<string> | yes | length 1..4 | The security groups used with the connector. You can use a maximum of 4 security groups with a connector. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/pca-connector-ad/service/2018-05-10/pca-connector-ad-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
