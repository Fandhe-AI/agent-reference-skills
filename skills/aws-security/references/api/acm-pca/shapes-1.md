---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm-pca/service/2017-08-22/acm-pca-2017-08-22.json
---

# AWS Certificate Manager Private Certificate Authority data types (acm-pca)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `acm-pca`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm-pca/service/2017-08-22/acm-pca-2017-08-22.json#L4810-L4820 (shape `PolicyQualifierId`, lines 4810-4820 of the model file, verbatim):

```json
    "com.amazonaws.acmpca#PolicyQualifierId": {
      "type": "enum",
      "members": {
        "CPS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "CPS"
          }
        }
      }
    },
```

## Options / Props

### ASN1Subject

- Kind: structure
- Contains information about the certificate subject. The `Subject` field in the certificate identifies the entity that owns or controls the public key in the certificate. The entity can be a user, computer, device, or service. The `Subject`must contain an X.500 distinguished name (DN). A DN is a sequence of relative distinguished names (RDNs). The RDNs are separated by commas in the certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Country` | string | no | length 2..2; pattern `^[A-Za-z]{2}$` | Two-digit code that specifies the country in which the certificate subject located. |
| `Organization` | string | no | length 0..64 | Legal name of the organization with which the certificate subject is affiliated. |
| `OrganizationalUnit` | string | no | length 0..64 | A subdivision or unit of the organization (such as sales or finance) with which the certificate subject is affiliated. |
| `DistinguishedNameQualifier` | string | no | length 0..64; pattern `^[a-zA-Z0-9'()+-.?:/= ]*$` | Disambiguating information for the certificate subject. |
| `State` | string | no | length 0..128 | State in which the subject of the certificate is located. |
| `CommonName` | string | no | length 0..64 | For CA and end-entity certificates in a private PKI, the common name (CN) can be any string within the length limit.<br>Note: In publicly trusted certificates, the common name must be a fully qualified domain name (FQDN) associated with the certificate subject. |
| `SerialNumber` | string | no | length 0..64; pattern `^[a-zA-Z0-9'()+-.?:/= ]*$` | The certificate serial number. |
| `Locality` | string | no | length 0..128 | The locality (such as a city or town) in which the certificate subject is located. |
| `Title` | string | no | length 0..64 | A title such as Mr. or Ms., which is pre-pended to the name to refer formally to the certificate subject. |
| `Surname` | string | no | length 0..40 | Family name. In the US and the UK, for example, the surname of an individual is ordered last. In Asian cultures the surname is typically ordered first. |
| `GivenName` | string | no | length 0..16 | First name. |
| `Initials` | string | no | length 0..5 | Concatenation that typically contains the first letter of the GivenName, the first letter of the middle name if one exists, and the first letter of the Surname. |
| `Pseudonym` | string | no | length 0..128 | Typically a shortened version of a longer GivenName. For example, Jonathan is often shortened to John. Elizabeth is often shortened to Beth, Liz, or Eliza. |
| `GenerationQualifier` | string | no | length 0..3 | Typically a qualifier appended to the name of an individual. Examples include Jr. for junior, Sr. for senior, and III for third. |
| `CustomAttributes` | list<[CustomAttribute](shapes-1.md#customattribute)> | no | length 1..150 | Contains a sequence of one or more X.500 relative distinguished names (RDNs), each of which consists of an object identifier (OID) and a value. For more information, see NIST’s definition of [Object Identifier (OID)](https://csrc.nist.gov/glossary/term/Object_Identifier).<br>Note:<br>Custom attributes cannot be used in combination with standard attributes. |

### AccessDescription

- Kind: structure
- Provides access information used by the `authorityInfoAccess` and `subjectInfoAccess` extensions described in [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessMethod` | [AccessMethod](shapes-1.md#accessmethod) | yes |  | The type and format of `AccessDescription` information. |
| `AccessLocation` | [GeneralName](shapes-1.md#generalname) | yes |  | The location of `AccessDescription` information. |

### AccessMethod

- Kind: structure
- Describes the type and format of extension access. Only one of `CustomObjectIdentifier` or `AccessMethodType` may be provided. Providing both results in `InvalidArgsException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomObjectIdentifier` | string | no | length 0..64; pattern `^([0-2])\.([0-9]\|([0-3][0-9]))((\.([0-9]+)){0,126})$` | An object identifier (OID) specifying the `AccessMethod`. The OID must satisfy the regular expression shown below. For more information, see NIST's definition of [Object Identifier (OID)](https://csrc.nist.gov/glossary/term/Object_Identifier). |
| `AccessMethodType` | [AccessMethodType](shapes-1.md#accessmethodtype) | no |  | Specifies the `AccessMethod`. |

### AccessMethodType

- Kind: enum

| Value | Description |
|---|---|
| `CA_REPOSITORY` |  |
| `RESOURCE_PKI_MANIFEST` |  |
| `RESOURCE_PKI_NOTIFY` |  |

### ActionType

- Kind: enum

| Value | Description |
|---|---|
| `IssueCertificate` |  |
| `GetCertificate` |  |
| `ListPermissions` |  |
| `CreateCertificateAuthorityAssociation` |  |
| `DescribeCertificateAuthority` |  |
| `GetCertificateAuthorityCertificate` |  |
| `DeleteCertificateAuthorityAssociation` |  |

### ApiPassthrough

- Kind: structure
- Contains X.509 certificate information to be placed in an issued certificate. An `APIPassthrough` or `APICSRPassthrough` template variant must be selected, or else this parameter is ignored.<br>If conflicting or duplicate certificate information is supplied from other sources, Amazon Web Services Private CA applies [order of operation rules](https://docs.aws.amazon.com/privateca/latest/userguide/UsingTemplates.html#template-order-of-operations) to determine what information is used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Extensions` | [Extensions](shapes-1.md#extensions) | no |  | Specifies X.509 extension information for a certificate. |
| `Subject` | [ASN1Subject](shapes-1.md#asn1subject) | no |  |  |

### Association

- Kind: structure
- Represents an association between a service-affiliated private certificate authority (CA) and an Amazon Web Services resource. The affiliated Amazon Web Services service uses the private CA to issue certificates for the associated resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | no | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the service-affiliated private CA. |
| `AssociatedResourceArn` | string | no | length 5..256; pattern `^arn:[a-z0-9][a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:([0-9]{0,12}\|o-[a-z0-9]{10,32}):.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services resource associated with the private CA. |
| `CreatedAt` | timestamp | no |  | The date and time at which the association was created. |

### AuditReportResponseFormat

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `CSV` |  |

### AuditReportStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### BatchCreateCertificateAuthorityReplicaRequestEntry

- Kind: structure
- Describes a replica to create in a [BatchCreateCertificateAuthorityReplica](https://docs.aws.amazon.com/privateca/latest/APIReference/API_BatchCreateCertificateAuthorityReplica.html) request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicaRegion` | string | yes | length 1..64; pattern `^([a-z]+-){2,3}\d+$` | The Amazon Web Services Region in which to create the replica. Specify a Region other than the Region of the primary CA. If the Region is an opt-in Region, you must enable it for your account first. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | The key-value pairs to attach to the replica. You can attach up to 50 tags to a private CA. Amazon Web Services Private CA doesn't copy the tags of the primary CA to the replica. |
| `IdempotencyToken` | string | yes | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive string that ensures the `BatchCreateCertificateAuthorityReplica` request for this Region completes no more than one time. If this token matches a previous request, Amazon Web Services Private CA returns the same replica instead of creating another one. |

### CertificateAuthority

- Kind: structure
- Contains information about your private certificate authority (CA). Your private CA can issue and revoke X.509 digital certificates. Digital certificates verify that the entity named in the certificate Subject field owns or controls the public key contained in the Subject Public Key Info field. Call the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action to create your private CA. You must then call the [GetCertificateAuthorityCsr](https://docs.aws.amazon.com/privateca/latest/APIReference/API_GetCertificateAuthorityCsr.html) action to retrieve a private CA certificate signing request (CSR). Sign the CSR with your Amazon Web Services Private CA-hosted or on-premises root or subordinate CA certificate. Call the [ImportCertificateAuthorityCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ImportCertificateAuthorityCertificate.html) action to import the signed certificate into Certificate Manager (ACM).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | Amazon Resource Name (ARN) for your private certificate authority (CA). The format is `arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. |
| `OwnerAccount` | string | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the certificate authority. |
| `CreatedAt` | timestamp | no |  | Date and time at which your private CA was created. |
| `LastStateChangeAt` | timestamp | no |  | Date and time at which your private CA was last updated. |
| `Type` | [CertificateAuthorityType](shapes-1.md#certificateauthoritytype) | no |  | Type of your private CA. |
| `Serial` | string | no |  | Serial number of your private CA. |
| `Status` | [CertificateAuthorityStatus](shapes-1.md#certificateauthoritystatus) | no |  | Status of your private CA. |
| `NotBefore` | timestamp | no |  | Date and time before which your private CA certificate is not valid. |
| `NotAfter` | timestamp | no |  | Date and time after which your private CA certificate is not valid. |
| `FailureReason` | [FailureReason](shapes-1.md#failurereason) | no |  | Reason the request to create your private CA failed. |
| `CertificateAuthorityConfiguration` | [CertificateAuthorityConfiguration](shapes-1.md#certificateauthorityconfiguration) | no |  | Your private CA configuration. |
| `RevocationConfiguration` | [RevocationConfiguration](shapes-1.md#revocationconfiguration) | no |  | Information about the Online Certificate Status Protocol (OCSP) configuration or certificate revocation list (CRL) created and maintained by your private CA. |
| `RestorableUntil` | timestamp | no |  | The period during which a deleted CA can be restored. For more information, see the `PermanentDeletionTimeInDays` parameter of the [DeleteCertificateAuthorityRequest](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeleteCertificateAuthorityRequest.html) action. |
| `KeyStorageSecurityStandard` | [KeyStorageSecurityStandard](shapes-1.md#keystoragesecuritystandard) | no |  | Defines a cryptographic key management compliance standard for handling and protecting CA keys.<br>Default: FIPS_140_2_LEVEL_3_OR_HIGHER<br>Note:<br>Starting January 26, 2023, Amazon Web Services Private CA protects all CA private keys in non-China regions using hardware security modules (HSMs) that comply with FIPS PUB 140-2 Level 3.<br>For information about security standard support in different Amazon Web Services Regions, see [Storage and security compliance of Amazon Web Services Private CA private keys](https://docs.aws.amazon.com/privateca/latest/userguide/data-protection.html#private-keys). |
| `UsageMode` | [CertificateAuthorityUsageMode](shapes-1.md#certificateauthorityusagemode) | no |  | Specifies whether the CA issues general-purpose certificates that typically require a revocation mechanism, short-lived certificates that might omit revocation because they expire quickly, or certificates that only an affiliated Amazon Web Services service can issue. Short-lived certificate validity is limited to seven days. For `SERVICE_AFFILIATED`, you must also specify `ServiceAffiliation`.<br>You can't change the usage mode after you create the CA.<br>The default value is GENERAL_PURPOSE. |
| `ServiceAffiliation` | [ServiceAffiliation](shapes-1.md#serviceaffiliation) | no |  | Service-affiliation details for the CA. Present only when the CA is service-affiliated. |
| `MultiRegionConfiguration` | [MultiRegionConfiguration](shapes-1.md#multiregionconfiguration) | no |  | The multi-Region configuration of the private CA. This field is present only when the private CA is the primary or a replica of a multi-Region CA. |

### CertificateAuthorityConfiguration

- Kind: structure
- Contains configuration information for your private certificate authority (CA). This includes information about the class of public key algorithm and the key pair that your private CA creates when it issues a certificate. It also includes the signature algorithm that it uses when issuing certificates, and its X.500 distinguished name. You must specify this information when you call the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) | yes |  | Type of the public key algorithm and size, in bits, of the key pair that your CA creates when it issues a certificate. When you create a subordinate CA, you must use a key algorithm supported by the parent CA. |
| `SigningAlgorithm` | [SigningAlgorithm](shapes-1.md#signingalgorithm) | yes |  | Name of the algorithm your private CA uses to sign certificate requests.<br>This parameter should not be confused with the `SigningAlgorithm` parameter of the `IssueCertificate` API action, which is used to sign certificates when they are issued. |
| `Subject` | [ASN1Subject](shapes-1.md#asn1subject) | yes |  | Structure that contains X.500 distinguished name information for your private CA. |
| `CsrExtensions` | [CsrExtensions](shapes-1.md#csrextensions) | no |  | Specifies information to be added to the extension section of the certificate signing request (CSR). |

### CertificateAuthorityStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `PENDING_CERTIFICATE` |  |
| `ACTIVE` |  |
| `DELETED` |  |
| `DISABLED` |  |
| `EXPIRED` |  |
| `FAILED` |  |

### CertificateAuthorityType

- Kind: enum

| Value | Description |
|---|---|
| `ROOT` |  |
| `SUBORDINATE` |  |

### CertificateAuthorityUsageMode

- Kind: enum

| Value | Description |
|---|---|
| `GENERAL_PURPOSE` |  |
| `SHORT_LIVED_CERTIFICATE` |  |
| `SERVICE_AFFILIATED` | Only the Amazon Web Services service that the CA is affiliated with can issue certificates from it, on behalf of its resources. |

### CertificateMismatchException

- Kind: structure (error, client)
- The certificate authority certificate you are importing does not comply with conditions specified in the certificate that signed it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConcurrentModificationException

- Kind: structure (error, client)
- A previous update to your private CA is still ongoing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConflictException

- Kind: structure (error, client)
- The request was rejected because it conflicts with the current state of the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource involved in the conflict. |

### CrlConfiguration

- Kind: structure
- Contains configuration information for a certificate revocation list (CRL). Your private certificate authority (CA) creates base CRLs. Delta CRLs are not supported. You can enable CRLs for your new or an existing private CA by setting the Enabled parameter to `true`. Your private CA writes CRLs to an S3 bucket that you specify in the S3BucketName parameter. You can hide the name of your bucket by specifying a value for the CustomCname parameter. Your private CA by default copies the CNAME or the S3 bucket name to the CRL Distribution Points extension of each certificate it issues. If you want to configure this default behavior to be something different, you can set the CrlDistributionPointExtensionConfiguration parameter. Your S3 bucket policy must give write permission to Amazon Web Services Private CA.<br>Amazon Web Services Private CA assets that are stored in Amazon S3 can be protected with encryption. For more information, see [Encrypting Your CRLs](https://docs.aws.amazon.com/privateca/latest/userguide/crl-planning.html#crl-encryption).<br>Your private CA uses the value in the ExpirationInDays parameter to calculate the nextUpdate field in the CRL. The CRL is refreshed prior to a certificate's expiration date or when a certificate is revoked. When a certificate is revoked, it appears in the CRL until the certificate expires, and then in one additional CRL after expiration, and it always appears in the audit report.<br>A CRL is typically updated approximately 30 minutes after a certificate is revoked. If for any reason a CRL update fails, Amazon Web Services Private CA makes further attempts every 15 minutes.<br>CRLs contain the following fields:<br>- Version: The current version number defined in RFC 5280 is V2. The integer value is 0x1.<br>- Signature Algorithm: The name of the algorithm used to sign the CRL.<br>- Issuer: The X.500 distinguished name of your private CA that issued the CRL.<br>- Last Update: The issue date and time of this CRL.<br>- Next Update: The day and time by which the next CRL will be issued.<br>- Revoked Certificates: List of revoked certificates. Each list item contains the following information.<br>- Serial Number: The serial number, in hexadecimal format, of the revoked certificate.<br>- Revocation Date: Date and time the certificate was revoked.<br>- CRL Entry Extensions: Optional extensions for the CRL entry.<br>- X509v3 CRL Reason Code: Reason the certificate was revoked.<br>- CRL Extensions: Optional extensions for the CRL.<br>- X509v3 Authority Key Identifier: Identifies the public key associated with the private key used to sign the certificate.<br>- X509v3 CRL Number:: Decimal sequence number for the CRL.<br>- Signature Algorithm: Algorithm used by your private CA to sign the CRL.<br>- Signature Value: Signature computed over the CRL.<br>Certificate revocation lists created by Amazon Web Services Private CA are DER-encoded. You can use the following OpenSSL command to list a CRL.<br>`openssl crl -inform DER -text -in crl_path -noout`<br>For more information, see [Planning a certificate revocation list (CRL)](https://docs.aws.amazon.com/privateca/latest/userguide/crl-planning.html) in the Amazon Web Services Private Certificate Authority User Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Boolean value that specifies whether certificate revocation lists (CRLs) are enabled. You can use this value to enable certificate revocation for a new CA when you call the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action or for an existing CA when you call the [UpdateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_UpdateCertificateAuthority.html) action. |
| `ExpirationInDays` | integer | no | range 1..5000 | Validity period of the CRL in days. |
| `CustomCname` | string | no | length 0..253; pattern `^[-a-zA-Z0-9;/?:@&=+$,%_.!~*()']*$` | Name inserted into the certificate CRL Distribution Points extension that enables the use of an alias for the CRL distribution point. Use this value if you don't want the name of your S3 bucket to be public.<br>Note:<br>The content of a Canonical Name (CNAME) record must conform to [RFC2396](https://www.ietf.org/rfc/rfc2396.txt) restrictions on the use of special characters in URIs. Additionally, the value of the CNAME must not include a protocol prefix such as "http://" or "https://". |
| `S3BucketName` | string | no | length 3..255; pattern `^[-a-zA-Z0-9._/]+$` | Name of the S3 bucket that contains the CRL. If you do not provide a value for the CustomCname argument, the name of your S3 bucket is placed into the CRL Distribution Points extension of the issued certificate. You can change the name of your bucket by calling the [UpdateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_UpdateCertificateAuthority.html) operation. You must specify a [bucket policy](https://docs.aws.amazon.com/privateca/latest/userguide/crl-planning.html#s3-policies) that allows Amazon Web Services Private CA to write the CRL to your bucket.<br>Note:<br>The `S3BucketName` parameter must conform to the [S3 bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html). |
| `S3ObjectAcl` | [S3ObjectAcl](shapes-1.md#s3objectacl) | no |  | Determines whether the CRL will be publicly readable or privately held in the CRL Amazon S3 bucket. If you choose PUBLIC_READ, the CRL will be accessible over the public internet. If you choose BUCKET_OWNER_FULL_CONTROL, only the owner of the CRL S3 bucket can access the CRL, and your PKI clients may need an alternative method of access.<br>If no value is specified, the default is `PUBLIC_READ`.<br>Note: This default can cause CA creation to fail in some circumstances. If you have have enabled the Block Public Access (BPA) feature in your S3 account, then you must specify the value of this parameter as `BUCKET_OWNER_FULL_CONTROL`, and not doing so results in an error. If you have disabled BPA in S3, then you can specify either `BUCKET_OWNER_FULL_CONTROL` or `PUBLIC_READ` as the value.<br>For more information, see [Blocking public access to the S3 bucket](https://docs.aws.amazon.com/privateca/latest/userguide/crl-planning.html#s3-bpa). |
| `CrlDistributionPointExtensionConfiguration` | [CrlDistributionPointExtensionConfiguration](shapes-1.md#crldistributionpointextensionconfiguration) | no |  | Configures the behavior of the CRL Distribution Point extension for certificates issued by your certificate authority. If this field is not provided, then the CRl Distribution Point Extension will be present and contain the default CRL URL. |
| `CrlType` | [CrlType](shapes-1.md#crltype) | no |  | Specifies whether to create a complete or partitioned CRL. This setting determines the maximum number of certificates that the certificate authority can issue and revoke. For more information, see [Amazon Web Services Private CA quotas](https://docs.aws.amazon.com/general/latest/gr/pca.html#limits_pca).<br>- `COMPLETE` - The default setting. Amazon Web Services Private CA maintains a single CRL ﬁle for all unexpired certiﬁcates issued by a CA that have been revoked for any reason. Each certiﬁcate that Amazon Web Services Private CA issues is bound to a speciﬁc CRL through its CRL distribution point (CDP) extension, deﬁned in [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280#section-4.2.1.9).<br>- `PARTITIONED` - Compared to complete CRLs, partitioned CRLs dramatically increase the number of certiﬁcates your private CA can issue.<br>Important:<br>When using partitioned CRLs, you must validate that the CRL's associated issuing distribution point (IDP) URI matches the certiﬁcate's CDP URI to ensure the right CRL has been fetched. Amazon Web Services Private CA marks the IDP extension as critical, which your client must be able to process. |
| `CustomPath` | string | no | length 0..253; pattern `^(/\|[-a-zA-Z0-9;?:@&=+$,%_.!~*()']+(/[-a-zA-Z0-9;?:@&=+$,%_.!~*()']+)*)$` | Designates a custom ﬁle path in S3 for CRL(s). For example, `http://<CustomName>/ <CustomPath>/<CrlPartition_GUID>.crl`. |

### CrlDistributionPointExtensionConfiguration

- Kind: structure
- Contains configuration information for the default behavior of the CRL Distribution Point (CDP) extension in certificates issued by your CA. This extension contains a link to download the CRL, so you can check whether a certificate has been revoked. To choose whether you want this extension omitted or not in certificates issued by your CA, you can set the OmitExtension parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OmitExtension` | boolean | yes |  | Configures whether the CRL Distribution Point extension should be populated with the default URL to the CRL. If set to `true`, then the CDP extension will not be present in any certificates issued by that CA unless otherwise specified through CSR or API passthrough.<br>Note:<br>Only set this if you have another way to distribute the CRL Distribution Points for certificates issued by your CA, such as the Matter Distributed Compliance Ledger<br>This configuration cannot be enabled with a custom CNAME set. |

### CrlType

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `PARTITIONED` |  |

### CsrExtensions

- Kind: structure
- Describes the certificate extensions to be added to the certificate signing request (CSR).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyUsage` | [KeyUsage](shapes-1.md#keyusage) | no |  | Indicates the purpose of the certificate and of the key contained in the certificate. |
| `SubjectInformationAccess` | list<[AccessDescription](shapes-1.md#accessdescription)> | no |  | For CA certificates, provides a path to additional information pertaining to the CA, such as revocation and policy. For more information, see [Subject Information Access](https://datatracker.ietf.org/doc/html/rfc5280#section-4.2.2.2) in RFC 5280. |

### CustomAttribute

- Kind: structure
- Defines the X.500 relative distinguished name (RDN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | yes | length 0..64; pattern `^([0-2])\.([0-9]\|([0-3][0-9]))((\.([0-9]+)){0,126})$` | Specifies the object identifier (OID) of the attribute type of the relative distinguished name (RDN). |
| `Value` | string | yes | length 1..256 | Specifies the attribute value of relative distinguished name (RDN). |

### CustomExtension

- Kind: structure
- Specifies the X.509 extension information for a certificate.<br>Extensions present in `CustomExtensions` follow the `ApiPassthrough` [template rules](https://docs.aws.amazon.com/privateca/latest/userguide/UsingTemplates.html#template-order-of-operations).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectIdentifier` | string | yes | length 0..64; pattern `^([0-2])\.([0-9]\|([0-3][0-9]))((\.([0-9]+)){0,126})$` | Specifies the object identifier (OID) of the X.509 extension. For more information, see the [Global OID reference database.](https://oidref.com/2.5.29) |
| `Value` | string | yes | length 1..4096; pattern `^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==\|[A-Za-z0-9+/]{3}=)?$` | Specifies the base64-encoded value of the X.509 extension. |
| `Critical` | boolean | no |  | Specifies the critical flag of the X.509 extension. |

### EdiPartyName

- Kind: structure
- Describes an Electronic Data Interchange (EDI) entity as described in as defined in [Subject Alternative Name](https://datatracker.ietf.org/doc/html/rfc5280) in RFC 5280.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartyName` | string | yes | length 0..256 | Specifies the party name. |
| `NameAssigner` | string | no | length 0..256 | Specifies the name assigner. |

### ExtendedKeyUsage

- Kind: structure
- Specifies additional purposes for which the certified public key may be used other than basic purposes indicated in the `KeyUsage` extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExtendedKeyUsageType` | [ExtendedKeyUsageType](shapes-1.md#extendedkeyusagetype) | no |  | Specifies a standard `ExtendedKeyUsage` as defined as in [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280#section-4.2.1.12). |
| `ExtendedKeyUsageObjectIdentifier` | string | no | length 0..64; pattern `^([0-2])\.([0-9]\|([0-3][0-9]))((\.([0-9]+)){0,126})$` | Specifies a custom `ExtendedKeyUsage` with an object identifier (OID). |

### ExtendedKeyUsageType

- Kind: enum

| Value | Description |
|---|---|
| `SERVER_AUTH` |  |
| `CLIENT_AUTH` |  |
| `CODE_SIGNING` |  |
| `EMAIL_PROTECTION` |  |
| `TIME_STAMPING` |  |
| `OCSP_SIGNING` |  |
| `SMART_CARD_LOGIN` |  |
| `DOCUMENT_SIGNING` |  |
| `CERTIFICATE_TRANSPARENCY` |  |

### Extensions

- Kind: structure
- Contains X.509 extension information for a certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificatePolicies` | list<[PolicyInformation](shapes-1.md#policyinformation)> | no | length 1..20 | Contains a sequence of one or more policy information terms, each of which consists of an object identifier (OID) and optional qualifiers. For more information, see NIST's definition of [Object Identifier (OID)](https://csrc.nist.gov/glossary/term/Object_Identifier).<br>In an end-entity certificate, these terms indicate the policy under which the certificate was issued and the purposes for which it may be used. In a CA certificate, these terms limit the set of policies for certification paths that include this certificate. |
| `ExtendedKeyUsage` | list<[ExtendedKeyUsage](shapes-1.md#extendedkeyusage)> | no | length 1..20 | Specifies additional purposes for which the certified public key may be used other than basic purposes indicated in the `KeyUsage` extension. |
| `KeyUsage` | [KeyUsage](shapes-1.md#keyusage) | no |  |  |
| `SubjectAlternativeNames` | list<[GeneralName](shapes-1.md#generalname)> | no | length 1..150 | The subject alternative name extension allows identities to be bound to the subject of the certificate. These identities may be included in addition to or in place of the identity in the subject field of the certificate. |
| `CustomExtensions` | list<[CustomExtension](shapes-1.md#customextension)> | no | length 1..150 | Contains a sequence of one or more X.509 extensions, each of which consists of an object identifier (OID), a base64-encoded value, and the critical flag. For more information, see the [Global OID reference database.](https://oidref.com/2.5.29) |

### FailedReplica

- Kind: structure
- Describes a replica Region where a [BatchCreateCertificateAuthorityReplica](https://docs.aws.amazon.com/privateca/latest/APIReference/API_BatchCreateCertificateAuthorityReplica.html) request failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | yes | length 1..64; pattern `^([a-z]+-){2,3}\d+$` | The replica Region where the request failed. |
| `FailureReason` | [ReplicaFailureReason](shapes-1.md#replicafailurereason) | yes |  | The reason Amazon Web Services Private CA could not create the replica. Valid values:<br>- `CONFLICT` – The Region already has a replica of the CA. You don't need to retry this Region.<br>- `INVALID_TAG` – A tag for the replica is not valid. Fix the tag, and then retry the Region.<br>- `LIMIT_EXCEEDED` – The Region is at its quota for CAs. Delete a CA in the Region or request a quota increase, and then retry the Region.<br>- `OTHER` – The request failed for another reason. For details, see `Message`.<br>- `REQUEST_IN_PROGRESS` – An earlier request with the same idempotency token hasn't finished. Retry the Region later.<br>- `REQUEST_TIMED_OUT` – The request for the Region didn't finish in time. Retry the Region. |
| `Message` | string | yes |  | A description of the failure. |

### FailureReason

- Kind: enum

| Value | Description |
|---|---|
| `REQUEST_TIMED_OUT` |  |
| `UNSUPPORTED_ALGORITHM` |  |
| `OTHER` |  |

### GeneralName

- Kind: structure
- Describes an ASN.1 X.400 `GeneralName` as defined in [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280). Only one of the following naming options should be provided. Providing more than one option results in an `InvalidArgsException` error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OtherName` | [OtherName](shapes-1.md#othername) | no |  | Represents `GeneralName` using an `OtherName` object. |
| `Rfc822Name` | string | no | length 0..256 | Represents `GeneralName` as an [RFC 822](https://datatracker.ietf.org/doc/html/rfc822) email address. |
| `DnsName` | string | no | length 0..253 | Represents `GeneralName` as a DNS name. |
| `DirectoryName` | [ASN1Subject](shapes-1.md#asn1subject) | no |  |  |
| `EdiPartyName` | [EdiPartyName](shapes-1.md#edipartyname) | no |  | Represents `GeneralName` as an `EdiPartyName` object. |
| `UniformResourceIdentifier` | string | no | length 0..253 | Represents `GeneralName` as a URI. |
| `IpAddress` | string | no | length 0..39 | Represents `GeneralName` as an IPv4 or IPv6 address. |
| `RegisteredId` | string | no | length 0..64; pattern `^([0-2])\.([0-9]\|([0-3][0-9]))((\.([0-9]+)){0,126})$` | Represents `GeneralName` as an object identifier (OID). |

### InvalidArgsException

- Kind: structure (error, client)
- One or more of the specified arguments was not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidArnException

- Kind: structure (error, client)
- The requested Amazon Resource Name (ARN) does not refer to an existing resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client)
- The token specified in the `NextToken` argument is not valid. Use the token returned from your previous call to [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidPolicyException

- Kind: structure (error, client)
- The resource policy is invalid or is missing a required statement. For general information about IAM policy and statement structure, see [Overview of JSON Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#access_policies-json).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client)
- The request action cannot be performed or is prohibited.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidStateException

- Kind: structure (error, client)
- The state of the private CA does not allow this action to occur.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidTagException

- Kind: structure (error, client)
- The tag associated with the CA is not valid. The invalid argument is contained in the message field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IssueCertificateReturnValue

- Kind: enum

| Value | Description |
|---|---|
| `ARN` |  |
| `CERTIFICATE` |  |

### KeyAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `RSA_2048` |  |
| `RSA_3072` |  |
| `RSA_4096` |  |
| `EC_prime256v1` |  |
| `EC_secp384r1` |  |
| `EC_secp521r1` |  |
| `ML_DSA_44` |  |
| `ML_DSA_65` |  |
| `ML_DSA_87` |  |
| `SM2` |  |

### KeyStorageSecurityStandard

- Kind: enum

| Value | Description |
|---|---|
| `FIPS_140_2_LEVEL_2_OR_HIGHER` |  |
| `FIPS_140_2_LEVEL_3_OR_HIGHER` |  |
| `CCPC_LEVEL_1_OR_HIGHER` |  |

### KeyUsage

- Kind: structure
- Defines one or more purposes for which the key contained in the certificate can be used. Default value for each option is false.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DigitalSignature` | boolean | no | model default `false` | Key can be used for digital signing. |
| `NonRepudiation` | boolean | no | model default `false` | Key can be used for non-repudiation. |
| `KeyEncipherment` | boolean | no | model default `false` | Key can be used to encipher data. |
| `DataEncipherment` | boolean | no | model default `false` | Key can be used to encipher data. |
| `KeyAgreement` | boolean | no | model default `false` | Key can be used in a key-agreement protocol. |
| `KeyCertSign` | boolean | no | model default `false` | Key can be used to sign certificates. |
| `CRLSign` | boolean | no | model default `false` | Key can be used to sign CRLs. |
| `EncipherOnly` | boolean | no | model default `false` | Key can be used only to encipher data. |
| `DecipherOnly` | boolean | no | model default `false` | Key can be used only to decipher data. |

### LimitExceededException

- Kind: structure (error, client)
- An Amazon Web Services Private CA quota has been exceeded. See the exception message returned to determine the quota that was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LockoutPreventedException

- Kind: structure (error, client)
- The current action was prevented because it would lock the caller out from performing subsequent actions. Verify that the specified parameters would not result in the caller being denied access to the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MalformedCSRException

- Kind: structure (error, client)
- The certificate signing request is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MalformedCertificateException

- Kind: structure (error, client)
- One or more fields in the certificate are invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MultiRegionConfiguration

- Kind: structure
- Contains information about the role of a private CA in a multi-Region CA.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionType` | [MultiRegionType](shapes-1.md#multiregiontype) | no |  | Whether the private CA is the primary (`PRIMARY`) or a replica (`REPLICA`) of a multi-Region CA. |

### MultiRegionType

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `REPLICA` |  |

### OcspConfiguration

- Kind: structure
- Contains information to enable and configure Online Certificate Status Protocol (OCSP) for validating certificate revocation status.<br>When you revoke a certificate, OCSP responses may take up to 60 minutes to reflect the new status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Flag enabling use of the Online Certificate Status Protocol (OCSP) for validating certificate revocation status. |
| `OcspCustomCname` | string | no | length 0..253; pattern `^[-a-zA-Z0-9;/?:@&=+$,%_.!~*()']*$` | By default, Amazon Web Services Private CA injects an Amazon Web Services domain into certificates being validated by the Online Certificate Status Protocol (OCSP). A customer can alternatively use this object to define a CNAME specifying a customized OCSP domain.<br>Note:<br>The content of a Canonical Name (CNAME) record must conform to [RFC2396](https://www.ietf.org/rfc/rfc2396.txt) restrictions on the use of special characters in URIs. Additionally, the value of the CNAME must not include a protocol prefix such as "http://" or "https://".<br>For more information, see [Customizing Online Certificate Status Protocol (OCSP)](https://docs.aws.amazon.com/privateca/latest/userguide/ocsp-customize.html) in the Amazon Web Services Private Certificate Authority User Guide. |

### OtherName

- Kind: structure
- Defines a custom ASN.1 X.400 `GeneralName` using an object identifier (OID) and value. The OID must satisfy the regular expression shown below. For more information, see NIST's definition of [Object Identifier (OID)](https://csrc.nist.gov/glossary/term/Object_Identifier).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeId` | string | yes | length 0..64; pattern `^([0-2])\.([0-9]\|([0-3][0-9]))((\.([0-9]+)){0,126})$` | Specifies an OID. |
| `Value` | string | yes | length 0..256 | Specifies an OID value. |

### Permission

- Kind: structure
- Permissions designate which private CA actions can be performed by an Amazon Web Services service or entity. In order for ACM to automatically renew private certificates, you must give the ACM service principal all available permissions (`IssueCertificate`, `GetCertificate`, and `ListPermissions`). Permissions can be assigned with the [CreatePermission](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreatePermission.html) action, removed with the [DeletePermission](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeletePermission.html) action, and listed with the [ListPermissions](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListPermissions.html) action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | no | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Number (ARN) of the private CA from which the permission was issued. |
| `CreatedAt` | timestamp | no |  | The time at which the permission was created. |
| `Principal` | string | no | length 0..128; pattern `^[^*]+$` | The Amazon Web Services service or entity that holds the permission. At this time, the only valid principal is `acm.amazonaws.com`. |
| `SourceAccount` | string | no | length 12..12; pattern `^[0-9]+$` | The ID of the account that assigned the permission. |
| `Actions` | list<[ActionType](shapes-1.md#actiontype)> | no | length 1..4 | The private CA actions that can be performed by the designated Amazon Web Services service. |
| `Policy` | string | no | length 1..81920; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The name of the policy that is associated with the permission. |

### PermissionAlreadyExistsException

- Kind: structure (error, client)
- The designated permission has already been given to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PolicyInformation

- Kind: structure
- Defines the X.509 `CertificatePolicies` extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertPolicyId` | string | yes | length 0..64; pattern `^([0-2])\.([0-9]\|([0-3][0-9]))((\.([0-9]+)){0,126})$` | Specifies the object identifier (OID) of the certificate policy under which the certificate was issued. For more information, see NIST's definition of [Object Identifier (OID)](https://csrc.nist.gov/glossary/term/Object_Identifier). |
| `PolicyQualifiers` | list<[PolicyQualifierInfo](shapes-1.md#policyqualifierinfo)> | no | length 1..20 | Modifies the given `CertPolicyId` with a qualifier. Amazon Web Services Private CA supports the certification practice statement (CPS) qualifier. |

### PolicyQualifierId

- Kind: enum

| Value | Description |
|---|---|
| `CPS` |  |

### PolicyQualifierInfo

- Kind: structure
- Modifies the `CertPolicyId` of a `PolicyInformation` object with a qualifier. Amazon Web Services Private CA supports the certification practice statement (CPS) qualifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyQualifierId` | [PolicyQualifierId](shapes-1.md#policyqualifierid) | yes |  | Identifies the qualifier modifying a `CertPolicyId`. |
| `Qualifier` | [Qualifier](shapes-1.md#qualifier) | yes |  | Defines the qualifier type. Amazon Web Services Private CA supports the use of a URI for a CPS qualifier in this field. |

### Qualifier

- Kind: structure
- Defines a `PolicyInformation` qualifier. Amazon Web Services Private CA supports the [certification practice statement (CPS) qualifier](https://datatracker.ietf.org/doc/html/rfc5280#section-4.2.1.4) defined in RFC 5280.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CpsUri` | string | yes | length 0..256 | Contains a pointer to a certification practice statement (CPS) published by the CA. |

### Replica

- Kind: structure
- Contains information about a replica of a multi-Region private certificate authority (CA).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the replica. |
| `Region` | string | no | length 1..64; pattern `^([a-z]+-){2,3}\d+$` | The Amazon Web Services Region of the replica. |
| `Status` | [CertificateAuthorityStatus](shapes-1.md#certificateauthoritystatus) | no |  | The status of the replica. Valid values:<br>- `CREATING` – Amazon Web Services Private CA is creating the replica.<br>- `ACTIVE` – The replica is active.<br>- `DISABLED` – The replica is disabled.<br>- `FAILED` – Amazon Web Services Private CA could not create the replica. For the cause, see `FailureReason`. |
| `FailureReason` | [FailureReason](shapes-1.md#failurereason) | no |  | The reason Amazon Web Services Private CA could not create the replica. |

### ReplicaFailureReason

- Kind: enum

| Value | Description |
|---|---|
| `REQUEST_TIMED_OUT` |  |
| `LIMIT_EXCEEDED` |  |
| `INVALID_TAG` |  |
| `CONFLICT` |  |
| `REQUEST_IN_PROGRESS` |  |
| `OTHER` |  |

### RequestAlreadyProcessedException

- Kind: structure (error, client)
- Your request has already been completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RequestFailedException

- Kind: structure (error, client)
- The request has failed for an unspecified reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RequestInProgressException

- Kind: structure (error, client)
- Your request is already in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceInUseException

- Kind: structure (error, client)
- The requested resource can not be deleted or modified because it is currently in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- A resource such as a private CA, S3 bucket, certificate, audit report, or policy cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceOwner

- Kind: enum

| Value | Description |
|---|---|
| `SELF` |  |
| `OTHER_ACCOUNTS` |  |

### RevocationConfiguration

- Kind: structure
- Certificate revocation information used by the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) and [UpdateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_UpdateCertificateAuthority.html) actions. Your private certificate authority (CA) can configure Online Certificate Status Protocol (OCSP) support and/or maintain a certificate revocation list (CRL). OCSP returns validation information about certificates as requested by clients, and a CRL contains an updated list of certificates revoked by your CA. For more information, see [RevokeCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_RevokeCertificate.html) and [Setting up a certificate revocation method](https://docs.aws.amazon.com/privateca/latest/userguide/revocation-setup.html) in the Amazon Web Services Private Certificate Authority User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrlConfiguration` | [CrlConfiguration](shapes-1.md#crlconfiguration) | no |  | Configuration of the certificate revocation list (CRL), if any, maintained by your private CA. A CRL is typically updated approximately 30 minutes after a certificate is revoked. If for any reason a CRL update fails, Amazon Web Services Private CA makes further attempts every 15 minutes. |
| `OcspConfiguration` | [OcspConfiguration](shapes-1.md#ocspconfiguration) | no |  | Configuration of Online Certificate Status Protocol (OCSP) support, if any, maintained by your private CA. When you revoke a certificate, OCSP responses may take up to 60 minutes to reflect the new status. |

### RevocationReason

- Kind: enum

| Value | Description |
|---|---|
| `UNSPECIFIED` |  |
| `KEY_COMPROMISE` |  |
| `CERTIFICATE_AUTHORITY_COMPROMISE` |  |
| `AFFILIATION_CHANGED` |  |
| `SUPERSEDED` |  |
| `CESSATION_OF_OPERATION` |  |
| `PRIVILEGE_WITHDRAWN` |  |
| `A_A_COMPROMISE` |  |

### S3ObjectAcl

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC_READ` |  |
| `BUCKET_OWNER_FULL_CONTROL` |  |

### ServiceAffiliation

- Kind: structure
- Contains service-affiliation details, such as the affiliated Amazon Web Services service code, for a service-affiliated private certificate authority (CA). Only the Amazon Web Services service that the CA is affiliated with can issue certificates from it. This field is present only for service-affiliated CAs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceAffiliationCode` | string | yes | length 1..128; pattern `^[A-Z][A-Z0-9_]*$` | A code identifying the Amazon Web Services service that the private CA is affiliated with. |

### SigningAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `SHA256WITHECDSA` |  |
| `SHA384WITHECDSA` |  |
| `SHA512WITHECDSA` |  |
| `SHA256WITHRSA` |  |
| `SHA384WITHRSA` |  |
| `SHA512WITHRSA` |  |
| `SHA256WITHRSA_PSS` |  |
| `SHA384WITHRSA_PSS` |  |
| `SHA512WITHRSA_PSS` |  |
| `SM3WITHSM2` |  |
| `ML_DSA_44` |  |
| `ML_DSA_65` |  |
| `ML_DSA_87` |  |

### Tag

- Kind: structure
- Tags are labels that you can use to identify and organize your private CAs. Each tag consists of a key and an optional value. You can associate up to 50 tags with a private CA. To add one or more tags to a private CA, call the [TagCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_TagCertificateAuthority.html) action. To remove a tag, call the [UntagCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_UntagCertificateAuthority.html) action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Key (name) of the tag. |
| `Value` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Value of the tag. |

### TooManyTagsException

- Kind: structure (error, client)
- You can associate up to 50 tags with a private CA. Exception information is contained in the exception message field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Validity

- Kind: structure
- Validity specifies the period of time during which a certificate is valid. Validity can be expressed as an explicit date and time when the validity of a certificate starts or expires, or as a span of time after issuance, stated in days, months, or years. For more information, see [Validity](https://tools.ietf.org/html/rfc5280#section-4.1.2.5) in RFC 5280.<br>Amazon Web Services Private CA API consumes the `Validity` data type differently in two distinct parameters of the `IssueCertificate` action. The required parameter `IssueCertificate`:`Validity` specifies the end of a certificate's validity period. The optional parameter `IssueCertificate`:`ValidityNotBefore` specifies a customized starting time for the validity period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | long | yes | range 1.. | A long integer interpreted according to the value of `Type`, below. |
| `Type` | [ValidityPeriodType](shapes-1.md#validityperiodtype) | yes |  | Determines how Amazon Web Services Private CA interprets the `Value` parameter, an integer. Supported validity types include those listed below. Type definitions with values include a sample input value and the resulting output.<br>`END_DATE`: The specific date and time when the certificate will expire, expressed using UTCTime (YYMMDDHHMMSS) or GeneralizedTime (YYYYMMDDHHMMSS) format. When UTCTime is used, if the year field (YY) is greater than or equal to 50, the year is interpreted as 19YY. If the year field is less than 50, the year is interpreted as 20YY.<br>- Sample input value: 491231235959 (UTCTime format)<br>- Output expiration date/time: 12/31/2049 23:59:59<br>`ABSOLUTE`: The specific date and time when the validity of a certificate will start or expire, expressed in seconds since the Unix Epoch.<br>- Sample input value: 2524608000<br>- Output expiration date/time: 01/01/2050 00:00:00<br>`DAYS`, `MONTHS`, `YEARS`: The relative time from the moment of issuance until the certificate will expire, expressed in days, months, or years.<br>Example if `DAYS`, issued on 10/12/2020 at 12:34:54 UTC:<br>- Sample input value: 90<br>- Output expiration date: 01/10/2021 12:34:54 UTC<br>The minimum validity duration for a certificate using relative time (`DAYS`) is one day. The minimum validity for a certificate using absolute time (`ABSOLUTE` or `END_DATE`) is one second. |

### ValidityPeriodType

- Kind: enum

| Value | Description |
|---|---|
| `END_DATE` |  |
| `ABSOLUTE` |  |
| `DAYS` |  |
| `MONTHS` |  |
| `YEARS` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm-pca/service/2017-08-22/acm-pca-2017-08-22.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Corrected from the official docs: the model documentation of `CertificateAuthority` says "You must then call the GetCertificateAuthorityCertificate action to retrieve a private CA certificate signing request (CSR)."; the operation that returns the CSR is `GetCertificateAuthorityCsr`, while `GetCertificateAuthorityCertificate` retrieves the certificate and certificate chain of the CA (https://docs.aws.amazon.com/privateca/latest/APIReference/API_GetCertificateAuthorityCertificate.html, retrieved 2026-12-13). The API Reference page of `CertificateAuthority` repeats the model text. The AWS Private CA API Reference (GetCertificateAuthorityCsr) (https://docs.aws.amazon.com/privateca/latest/APIReference/API_GetCertificateAuthorityCsr.html, retrieved 2026-12-13) states "Retrieves the certificate signing request (CSR) for your private certificate authority (CA).". The page shows the corrected text "Contains information about your private certificate authority (CA). Your private CA can issue and revoke X.509 digital certificates. Digital certificates verify that the entity named in the certificate Subject field owns or controls the public key contained in the Subject Public Key Info field. Call the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action to create your private CA. You must then call the [GetCertificateAuthorityCsr](https://docs.aws.amazon.com/privateca/latest/APIReference/API_GetCertificateAuthorityCsr.html) action to retrieve a private CA certificate signing request (CSR). Sign the CSR with your Amazon Web Services Private CA-hosted or on-premises root or subordinate CA certificate. Call the [ImportCertificateAuthorityCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ImportCertificateAuthorityCertificate.html) action to import the signed certificate into Certificate Manager (ACM)." instead of the model text.
- Corrected from the official docs: the model documentation of `CertificateAuthority.Arn` says "The format is 12345678-1234-1234-1234-123456789012"; `12345678-1234-1234-1234-123456789012` is only the CA ID at the end of the ARN and does not match the member's own `smithy.api#pattern`; the AWS Private CA API Reference page of `DescribeCertificateAuthority` (https://docs.aws.amazon.com/privateca/latest/APIReference/API_DescribeCertificateAuthority.html, retrieved 2026-12-13) also requires `CertificateAuthorityArn` to be of the form `arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. The API Reference page of `CertificateAuthority` repeats the model text. The Service Authorization Reference (AWS Private Certificate Authority, resource type `certificate-authority`) (https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsprivatecertificateauthority.html, retrieved 2026-12-01) states "arn:${Partition}:acm-pca:${Region}:${Account}:certificate-authority/${CertificateAuthorityId}". The table shows the corrected text "Amazon Resource Name (ARN) for your private certificate authority (CA). The format is `arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`." instead of the model text.
- Corrected from the official docs: the model documentation of `KeyUsage.DataEncipherment` says "Key can be used to decipher data."; data encipherment is the use of the subject public key to encipher data. The statement is from the API Reference of the sibling service AWS Private CA Connector for Active Directory, whose `KeyUsageFlags` carries the same X.509 key usage; in this model the sibling members `KeyEncipherment` and `EncipherOnly` also describe encipherment, and the API Reference page of `KeyUsage` (https://docs.aws.amazon.com/privateca/latest/APIReference/API_KeyUsage.html, retrieved 2026-12-13) repeats the model text. The AWS Private CA Connector for Active Directory API Reference (KeyUsageFlags, `DataEncipherment`) (https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_KeyUsageFlags.html, retrieved 2026-12-13) states "DataEncipherment is asserted when the subject public key is used for directly enciphering raw user data without the use of an intermediate symmetric cipher.". The table shows the corrected text "Key can be used to encipher data." instead of the model text.
- Corrected from the official docs: the model documentation of `Validity.Type` says "Output expiration date: 01/10/2020 12:34:54 UTC"; the example expiration date is earlier than its issue date (10/12/2020 12:34:54 UTC); the year is computed from the rule stated in the same text (the relative time from the moment of issuance): 90 days after the issue date is 01/10/2021 12:34:54 UTC, reading the dates as month/day/year as the `END_DATE` sample 12/31/2049 in the same text shows. The API Reference page of `Validity` repeats the model text. The AWS Private CA API Reference (Validity, `Type`) (https://docs.aws.amazon.com/privateca/latest/APIReference/API_Validity.html, retrieved 2026-12-13) states "`DAYS`, `MONTHS`, `YEARS`: The relative time from the moment of issuance until the certificate will expire, expressed in days, months, or years.". The table shows the corrected text "Determines how Amazon Web Services Private CA interprets the `Value` parameter, an integer. Supported validity types include those listed below. Type definitions with values include a sample input value and the resulting output.<br>`END_DATE`: The specific date and time when the certificate will expire, expressed using UTCTime (YYMMDDHHMMSS) or GeneralizedTime (YYYYMMDDHHMMSS) format. When UTCTime is used, if the year field (YY) is greater than or equal to 50, the year is interpreted as 19YY. If the year field is less than 50, the year is interpreted as 20YY.<br>- Sample input value: 491231235959 (UTCTime format)<br>- Output expiration date/time: 12/31/2049 23:59:59<br>`ABSOLUTE`: The specific date and time when the validity of a certificate will start or expire, expressed in seconds since the Unix Epoch.<br>- Sample input value: 2524608000<br>- Output expiration date/time: 01/01/2050 00:00:00<br>`DAYS`, `MONTHS`, `YEARS`: The relative time from the moment of issuance until the certificate will expire, expressed in days, months, or years.<br>Example if `DAYS`, issued on 10/12/2020 at 12:34:54 UTC:<br>- Sample input value: 90<br>- Output expiration date: 01/10/2021 12:34:54 UTC<br>The minimum validity duration for a certificate using relative time (`DAYS`) is one day. The minimum validity for a certificate using absolute time (`ABSOLUTE` or `END_DATE`) is one second." instead of the model text.

## Related

- [README](README.md)
