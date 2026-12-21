---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/acm/service/2015-12-08/acm-2015-12-08.json
---

# AWS Certificate Manager data types (acm) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `acm`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/acm/service/2015-12-08/acm-2015-12-08.json#L12292-L12302 (shape `RecordType`, lines 12292-12302 of the model file, verbatim):

```json
    "com.amazonaws.acm#RecordType": {
      "type": "enum",
      "members": {
        "CNAME": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "CNAME"
          }
        }
      }
    },
```

## Options / Props

### AcmCertificateMetadata

- Kind: structure
- Contains ACM-specific metadata about a certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | no |  | The time at which the certificate was requested. |
| `Exported` | boolean | no |  | Indicates whether the certificate has been exported. |
| `ImportedAt` | timestamp | no |  | The date and time when the certificate was imported. This value exists only when the certificate type is `IMPORTED`. |
| `InUse` | boolean | no |  | Indicates whether the certificate is currently in use by an Amazon Web Services service. |
| `IssuedAt` | timestamp | no |  | The time at which the certificate was issued. This value exists only when the certificate type is `AMAZON_ISSUED`. |
| `RenewalEligibility` | [RenewalEligibility](shapes-2.md#renewaleligibility) | no |  | Specifies whether the certificate is eligible for renewal. At this time, only exported private certificates can be renewed with the RenewCertificate command. |
| `RevokedAt` | timestamp | no |  | The time at which the certificate was revoked. This value exists only when the certificate status is `REVOKED`. |
| `Status` | [CertificateStatus](shapes-1.md#certificatestatus) | no |  | The status of the certificate.<br>A certificate enters status PENDING_VALIDATION upon being requested, unless it fails for any of the reasons given in the troubleshooting topic [Certificate request fails](https://docs.aws.amazon.com/acm/latest/userguide/troubleshooting-failed.html). ACM makes repeated attempts to validate a certificate for 72 hours and then times out. If a certificate shows status FAILED or VALIDATION_TIMED_OUT, delete the request, correct the issue with [DNS validation](https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html) or [Email validation](https://docs.aws.amazon.com/acm/latest/userguide/email-validation.html), and try again. If validation succeeds, the certificate enters status ISSUED. |
| `RenewalStatus` | [RenewalStatus](shapes-2.md#renewalstatus) | no |  | The renewal status of the certificate. |
| `Type` | [CertificateType](shapes-1.md#certificatetype) | no |  | The source of the certificate. For certificates provided by ACM, this value is `AMAZON_ISSUED`. For certificates that you imported with ImportCertificate, this value is `IMPORTED`. ACM does not provide [managed renewal](https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html) for imported certificates. For more information about the differences between certificates that you import and those that ACM provides, see [Importing Certificates](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the Certificate Manager User Guide. |
| `ExportOption` | [CertificateExport](shapes-1.md#certificateexport) | no |  | Indicates whether the certificate can be exported. |
| `ManagedBy` | [CertificateManagedBy](shapes-1.md#certificatemanagedby) | no |  | Identifies the Amazon Web Services service that manages the certificate issued by ACM. |
| `ValidationMethod` | [ValidationMethod](shapes-2.md#validationmethod) | no |  | Specifies the domain validation method. |
| `CertificateKeyPairOrigin` | [CertificateKeyPairOrigin](shapes-1.md#certificatekeypairorigin) | no |  | The origin of the certificate's key pair. |
| `AcmeEndpointArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the ACME endpoint used to issue the certificate. |
| `AcmeAccountId` | string | no | length 36..36 | The ACME account identifier associated with the certificate. |
| `CertificateUsage` | [CertificateUsage](shapes-1.md#certificateusage) | no |  | The Extended Key Usage profile of the certificate. This value exists only for Amazon N2 certificates. If `CertificateUsage` was omitted from the request, this value is `CLIENT_AND_SERVER_AUTH`. |
| `RootHierarchyType` | [RootHierarchyType](shapes-2.md#roothierarchytype) | no |  | The root hierarchy from which the certificate was issued. This value exists only for Amazon N2 certificates, which have a `Type` of `AMAZON_ISSUED`. |

### AcmCertificateMetadataFilter

- Kind: union
- Filters certificates by ACM metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [CertificateStatus](shapes-1.md#certificatestatus) | no |  | Filter by certificate status. |
| `RenewalStatus` | [RenewalStatus](shapes-2.md#renewalstatus) | no |  | Filter by certificate renewal status. |
| `Type` | [CertificateType](shapes-1.md#certificatetype) | no |  | Filter by certificate type. |
| `InUse` | boolean | no |  | Filter by whether the certificate is in use. |
| `Exported` | boolean | no |  | Filter by whether the certificate has been exported. |
| `ExportOption` | [CertificateExport](shapes-1.md#certificateexport) | no |  | Filter by certificate export option. |
| `ManagedBy` | [CertificateManagedBy](shapes-1.md#certificatemanagedby) | no |  | Filter by the entity that manages the certificate. |
| `ValidationMethod` | [ValidationMethod](shapes-2.md#validationmethod) | no |  | Filter by validation method. |
| `CertificateKeyPairOrigin` | [CertificateKeyPairOrigin](shapes-1.md#certificatekeypairorigin) | no |  | Filter by certificate key pair origin. |
| `AcmeEndpointArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | Filter by ACME endpoint ARN. |
| `AcmeAccountId` | string | no | length 36..36 | Filter by ACME account identifier. |
| `RootHierarchyType` | [RootHierarchyType](shapes-2.md#roothierarchytype) | no |  | Filter by root hierarchy type. Specify `N2_AMAZON_MANAGED` or `N2_SFG2_AMAZON_MANAGED` to return Amazon N2 certificates. |

### AcmeDomainValidation

- Kind: structure
- Contains detailed information about an ACME domain validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeDomainValidationArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-domain-validation/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME domain validation. |
| `AcmeEndpointArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |
| `DomainName` | string | no | length 1..253; pattern `^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.)*[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The domain name being validated. |
| `PrevalidationType` | [PrevalidationType](shapes-1.md#prevalidationtype) | no |  | The type of prevalidation used. |
| `PrevalidationDetails` | [PrevalidationDetails](shapes-2.md#prevalidationdetails) | no |  | Details about the prevalidation configuration. |
| `Status` | [AcmeDomainValidationStatus](shapes-1.md#acmedomainvalidationstatus) | no |  | The status of the domain validation. |
| `FailureDetails` | [FailureDetails](shapes-1.md#failuredetails) | no |  | Details about the failure, if the validation failed. |
| `CreatedAt` | timestamp | no |  | The time at which the domain validation was created. |
| `UpdatedAt` | timestamp | no |  | The time at which the domain validation was last updated. |

### AcmeDomainValidationSummary

- Kind: structure
- Contains summary information about an ACME domain validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeDomainValidationArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-domain-validation/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME domain validation. |
| `AcmeEndpointArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |
| `DomainName` | string | no | length 1..253; pattern `^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.)*[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The domain name being validated. |
| `PrevalidationType` | [PrevalidationType](shapes-1.md#prevalidationtype) | no |  | The type of prevalidation used. |
| `PrevalidationDetails` | [PrevalidationDetails](shapes-2.md#prevalidationdetails) | no |  | Details about the prevalidation configuration. |
| `Status` | [AcmeDomainValidationStatus](shapes-1.md#acmedomainvalidationstatus) | no |  | The status of the domain validation. |
| `FailureDetails` | [FailureDetails](shapes-1.md#failuredetails) | no |  | Details about the failure, if the validation failed. |
| `CreatedAt` | timestamp | no |  | The time at which the domain validation was created. |
| `UpdatedAt` | timestamp | no |  | The time at which the domain validation was last updated. |

### AcmeEndpoint

- Kind: structure
- Contains detailed information about an ACME endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeEndpointArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |
| `EndpointUrl` | string | no |  | The URL of the ACME endpoint. |
| `Status` | [AcmeEndpointStatus](shapes-1.md#acmeendpointstatus) | no |  | The status of the ACME endpoint. |
| `FailureReason` | string | no |  | The reason the ACME endpoint failed, if applicable. |
| `AuthorizationBehavior` | [AcmeAuthorizationBehavior](shapes-1.md#acmeauthorizationbehavior) | no |  | The authorization behavior of the ACME endpoint. |
| `Contact` | [AcmeContact](shapes-1.md#acmecontact) | no |  | Whether ACME clients must provide contact information during account registration. |
| `CertificateAuthority` | [CertificateAuthority](shapes-2.md#certificateauthority) | no |  | The certificate authority configuration for the ACME endpoint. |
| `CertificateTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | Tags applied to certificates issued through this ACME endpoint. |
| `CreatedAt` | timestamp | no |  | The time at which the ACME endpoint was created. |
| `UpdatedAt` | timestamp | no |  | The time at which the ACME endpoint was last updated. |

### AcmeEndpointSummary

- Kind: structure
- Contains summary information about an ACME endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeEndpointArn` | string | no | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |
| `EndpointUrl` | string | no |  | The URL of the ACME endpoint. |
| `Status` | [AcmeEndpointStatus](shapes-1.md#acmeendpointstatus) | no |  | The status of the ACME endpoint. |
| `FailureReason` | string | no |  | The reason the ACME endpoint failed, if applicable. |
| `AuthorizationBehavior` | [AcmeAuthorizationBehavior](shapes-1.md#acmeauthorizationbehavior) | no |  | The authorization behavior of the ACME endpoint. |
| `Contact` | [AcmeContact](shapes-1.md#acmecontact) | no |  | Whether ACME clients must provide contact information during account registration. |
| `CertificateAuthority` | [CertificateAuthority](shapes-2.md#certificateauthority) | no |  | The certificate authority configuration for the ACME endpoint. |
| `CertificateTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | Tags applied to certificates issued through this ACME endpoint. |
| `CreatedAt` | timestamp | no |  | The time at which the ACME endpoint was created. |
| `UpdatedAt` | timestamp | no |  | The time at which the ACME endpoint was last updated. |

### CertificateAuthority

- Kind: union
- Defines the certificate authority to use for an ACME endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicCertificateAuthority` | [PublicCertificateAuthority](shapes-2.md#publiccertificateauthority) | no |  | Configuration for using a public certificate authority. |

### CertificateDetail

- Kind: structure
- Contains metadata about an ACM certificate. This structure is returned in the response to a DescribeCertificate request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the certificate. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `DomainName` | string | no | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The fully qualified domain name for the certificate, such as www.example.com or example.com. |
| `SubjectAlternativeNames` | list<string> | no | length 1..100 | One or more domain names (subject alternative names) included in the certificate. This list contains the domain names that are bound to the public key that is contained in the certificate. The subject alternative names include the canonical domain name (CN) of the certificate and additional domain names that can be used to connect to the website. |
| `ManagedBy` | [CertificateManagedBy](shapes-1.md#certificatemanagedby) | no |  | Identifies the Amazon Web Services service that manages the certificate issued by ACM. |
| `DomainValidationOptions` | list<[DomainValidation](shapes-2.md#domainvalidation)> | no | length 1..1000 | Contains information about the initial validation of each domain name that occurs as a result of the RequestCertificate request. This field exists only when the certificate type is `AMAZON_ISSUED`. |
| `Serial` | string | no |  | The serial number of the certificate. |
| `Subject` | string | no |  | The name of the entity that is associated with the public key contained in the certificate. |
| `Issuer` | string | no |  | The name of the certificate authority that issued and signed the certificate. |
| `CreatedAt` | timestamp | no |  | The time at which the certificate was requested. |
| `IssuedAt` | timestamp | no |  | The time at which the certificate was issued. This value exists only when the certificate type is `AMAZON_ISSUED`. |
| `ImportedAt` | timestamp | no |  | The date and time when the certificate was imported. This value exists only when the certificate type is `IMPORTED`. |
| `Status` | [CertificateStatus](shapes-1.md#certificatestatus) | no |  | The status of the certificate.<br>A certificate enters status PENDING_VALIDATION upon being requested, unless it fails for any of the reasons given in the troubleshooting topic [Certificate request fails](https://docs.aws.amazon.com/acm/latest/userguide/troubleshooting-failed.html). ACM makes repeated attempts to validate a certificate for 72 hours and then times out. If a certificate shows status FAILED or VALIDATION_TIMED_OUT, delete the request, correct the issue with [DNS validation](https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html) or [Email validation](https://docs.aws.amazon.com/acm/latest/userguide/email-validation.html), and try again. If validation succeeds, the certificate enters status ISSUED. |
| `RevokedAt` | timestamp | no |  | The time at which the certificate was revoked. This value exists only when the certificate status is `REVOKED`. |
| `RevocationReason` | [RevocationReason](shapes-2.md#revocationreason) | no |  | The reason the certificate was revoked. This value exists only when the certificate status is `REVOKED`. |
| `NotBefore` | timestamp | no |  | The time before which the certificate is not valid. |
| `NotAfter` | timestamp | no |  | The time after which the certificate is not valid. |
| `KeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) | no |  | The algorithm that was used to generate the public-private key pair. |
| `SignatureAlgorithm` | string | no |  | The algorithm that was used to sign the certificate. |
| `InUseBy` | list<string> | no |  | A list of ARNs for the Amazon Web Services resources that are using the certificate. A certificate can be used by multiple Amazon Web Services resources. |
| `FailureReason` | [FailureReason](shapes-1.md#failurereason) | no |  | The reason the certificate request failed. This value exists only when the certificate status is `FAILED`. For more information, see [Certificate Request Failed](https://docs.aws.amazon.com/acm/latest/userguide/troubleshooting.html#troubleshooting-failed) in the Certificate Manager User Guide. |
| `Type` | [CertificateType](shapes-1.md#certificatetype) | no |  | The source of the certificate. For certificates provided by ACM, this value is `AMAZON_ISSUED`. For certificates that you imported with ImportCertificate, this value is `IMPORTED`. ACM does not provide [managed renewal](https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html) for imported certificates. For more information about the differences between certificates that you import and those that ACM provides, see [Importing Certificates](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the Certificate Manager User Guide. |
| `RenewalSummary` | [RenewalSummary](shapes-2.md#renewalsummary) | no |  | Contains information about the status of ACM's [managed renewal](https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html) for the certificate. This field exists only when the certificate type is `AMAZON_ISSUED`. |
| `KeyUsages` | list<[KeyUsage](shapes-1.md#keyusage)> | no |  | A list of Key Usage X.509 v3 extension objects. Each object is a string value that identifies the purpose of the public key contained in the certificate. Possible extension values include DIGITAL_SIGNATURE, KEY_ENCHIPHERMENT, NON_REPUDIATION, and more. |
| `ExtendedKeyUsages` | list<[ExtendedKeyUsage](shapes-1.md#extendedkeyusage)> | no |  | Contains a list of Extended Key Usage X.509 v3 extension objects. Each object specifies a purpose for which the certificate public key can be used and consists of a name and an object identifier (OID). |
| `CertificateAuthorityArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the private certificate authority (CA) that issued the certificate. This has the following format:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |
| `RenewalEligibility` | [RenewalEligibility](shapes-2.md#renewaleligibility) | no |  | Specifies whether the certificate is eligible for renewal. At this time, only exported private certificates can be renewed with the RenewCertificate command. |
| `Options` | [CertificateOptions](shapes-2.md#certificateoptions) | no |  | Contains the certificate options. Certificate transparency logging opt-out is no longer available. ACM records all public certificates other than Amazon N2 certificates in a certificate transparency log. |
| `UpdateSummary` | [UpdateSummary](shapes-2.md#updatesummary) | no |  | Contains information about the most recent update to the certificate. This field exists only when the certificate type is `AMAZON_ISSUED` and a certificate update has been requested. |
| `CertificateKeyPairOrigin` | [CertificateKeyPairOrigin](shapes-1.md#certificatekeypairorigin) | no |  | The origin of the certificate's key pair. |
| `AcmeEndpointArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the ACME endpoint used to issue the certificate. |
| `AcmeAccountId` | string | no | length 36..36 | The ACME account identifier associated with the certificate. |
| `CertificateUsage` | [CertificateUsage](shapes-1.md#certificateusage) | no |  | The Extended Key Usage profile of the certificate. This value exists only for Amazon N2 certificates. If `CertificateUsage` was omitted from the request, this value is `CLIENT_AND_SERVER_AUTH`. |
| `RootHierarchyType` | [RootHierarchyType](shapes-2.md#roothierarchytype) | no |  | The root hierarchy from which the certificate was issued. This value exists only for Amazon N2 certificates, which have a `Type` of `AMAZON_ISSUED`. |

### CertificateFilter

- Kind: union
- Defines a filter for searching certificates by ARN, X.509 attributes, or ACM metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | Filter by certificate ARN. |
| `X509AttributeFilter` | [X509AttributeFilter](shapes-2.md#x509attributefilter) | no |  | Filter by X.509 certificate attributes. |
| `AcmCertificateMetadataFilter` | [AcmCertificateMetadataFilter](shapes-2.md#acmcertificatemetadatafilter) | no |  | Filter by ACM certificate metadata. |

### CertificateFilterStatement

- Kind: union
- A filter statement used to search for certificates. Can contain AND, OR, NOT logical operators or a single filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `And` | list<[CertificateFilterStatement](shapes-2.md#certificatefilterstatement)> | no | length 1..15 | A list of filter statements that must all be true. |
| `Or` | list<[CertificateFilterStatement](shapes-2.md#certificatefilterstatement)> | no | length 1..15 | A list of filter statements where at least one must be true. |
| `Not` | [CertificateFilterStatement](shapes-2.md#certificatefilterstatement) | no |  | A filter statement that must not be true. |
| `Filter` | [CertificateFilter](shapes-2.md#certificatefilter) | no |  | A single certificate filter. |

### CertificateMetadata

- Kind: union
- Contains metadata about a certificate. Currently supports ACM certificate metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmCertificateMetadata` | [AcmCertificateMetadata](shapes-2.md#acmcertificatemetadata) | no |  | Metadata for an ACM certificate. |

### CertificateOptions

- Kind: structure
- Structure that contains options for your certificate. You can use this structure to change the domain validation method or specify whether to export your certificate.<br>ACM records all public certificates other than Amazon N2 certificates in a certificate transparency log. For general information, see [Certificate Transparency Logging](https://docs.aws.amazon.com/acm/latest/userguide/acm-concepts.html#concept-transparency).<br>You can export public ACM certificates to use with Amazon Web Services services as well as outside Amazon Web Services Cloud. For more information, see [Certificate Manager exportable public certificate](https://docs.aws.amazon.com/acm/latest/userguide/acm-exportable-certificates.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateTransparencyLoggingPreference` | [CertificateTransparencyLoggingPreference](shapes-1.md#certificatetransparencyloggingpreference) | no | deprecated: Certificate transparency logging opt-out is no longer available. | This parameter has been deprecated. Certificate transparency logging opt-out is no longer available. ACM records all public certificates other than Amazon N2 certificates in a certificate transparency log. |
| `Export` | [CertificateExport](shapes-1.md#certificateexport) | no |  | You can opt in to allow the export of your certificates by specifying `ENABLED`. You cannot update the value of `Export` after the the certificate is created. |
| `ValidationMethod` | [ValidationMethod](shapes-2.md#validationmethod) | no |  | The domain validation method for the certificate. To migrate from email to DNS validation, specify `DNS`. |

### CertificateSearchResult

- Kind: structure
- Contains information about a certificate returned by the SearchCertificates action. This structure includes the certificate ARN, X.509 attributes, and ACM metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the certificate. |
| `X509Attributes` | [X509Attributes](shapes-2.md#x509attributes) | no |  | X.509 certificate attributes such as subject, issuer, and validity period. |
| `CertificateMetadata` | [CertificateMetadata](shapes-2.md#certificatemetadata) | no |  | ACM-specific metadata about the certificate. |

### CertificateSummary

- Kind: structure
- This structure is returned in the response object of ListCertificates action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | Amazon Resource Name (ARN) of the certificate. This is of the form:<br>`arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012`<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `DomainName` | string | no | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | Fully qualified domain name (FQDN), such as www.example.com or example.com, for the certificate. |
| `SubjectAlternativeNameSummaries` | list<string> | no | length 1..100 | One or more domain names (subject alternative names) included in the certificate. This list contains the domain names that are bound to the public key that is contained in the certificate. The subject alternative names include the canonical domain name (CN) of the certificate and additional domain names that can be used to connect to the website.<br>When called by [ListCertificates](https://docs.aws.amazon.com/acm/latest/APIReference/API_ListCertificates.html), this parameter will only return the first 100 subject alternative names included in the certificate. To display the full list of subject alternative names, use [DescribeCertificate](https://docs.aws.amazon.com/acm/latest/APIReference/API_DescribeCertificate.html). |
| `HasAdditionalSubjectAlternativeNames` | boolean | no |  | When called by [ListCertificates](https://docs.aws.amazon.com/acm/latest/APIReference/API_ListCertificates.html), indicates whether the full list of subject alternative names has been included in the response. If false, the response includes all of the subject alternative names included in the certificate. If true, the response only includes the first 100 subject alternative names included in the certificate. To display the full list of subject alternative names, use [DescribeCertificate](https://docs.aws.amazon.com/acm/latest/APIReference/API_DescribeCertificate.html). |
| `Status` | [CertificateStatus](shapes-1.md#certificatestatus) | no |  | The status of the certificate.<br>A certificate enters status PENDING_VALIDATION upon being requested, unless it fails for any of the reasons given in the troubleshooting topic [Certificate request fails](https://docs.aws.amazon.com/acm/latest/userguide/troubleshooting-failed.html). ACM makes repeated attempts to validate a certificate for 72 hours and then times out. If a certificate shows status FAILED or VALIDATION_TIMED_OUT, delete the request, correct the issue with [DNS validation](https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html) or [Email validation](https://docs.aws.amazon.com/acm/latest/userguide/email-validation.html), and try again. If validation succeeds, the certificate enters status ISSUED. |
| `Type` | [CertificateType](shapes-1.md#certificatetype) | no |  | The source of the certificate. For certificates provided by ACM, this value is `AMAZON_ISSUED`. For certificates that you imported with ImportCertificate, this value is `IMPORTED`. ACM does not provide [managed renewal](https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html) for imported certificates. For more information about the differences between certificates that you import and those that ACM provides, see [Importing Certificates](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the Certificate Manager User Guide. |
| `KeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) | no |  | The algorithm that was used to generate the public-private key pair. |
| `KeyUsages` | list<[KeyUsageName](shapes-1.md#keyusagename)> | no |  | A list of Key Usage X.509 v3 extension objects. Each object is a string value that identifies the purpose of the public key contained in the certificate. Possible extension values include DIGITAL_SIGNATURE, KEY_ENCHIPHERMENT, NON_REPUDIATION, and more. |
| `ExtendedKeyUsages` | list<[ExtendedKeyUsageName](shapes-1.md#extendedkeyusagename)> | no |  | Contains a list of Extended Key Usage X.509 v3 extension objects. Each object specifies a purpose for which the certificate public key can be used and consists of a name and an object identifier (OID). |
| `ExportOption` | [CertificateExport](shapes-1.md#certificateexport) | no |  | Indicates if export is enabled for the certificate. |
| `InUse` | boolean | no |  | Indicates whether the certificate is currently in use by any Amazon Web Services resources. |
| `Exported` | boolean | no |  | Indicates whether the certificate has been exported. |
| `RenewalEligibility` | [RenewalEligibility](shapes-2.md#renewaleligibility) | no |  | Specifies whether the certificate is eligible for renewal. At this time, only exported private certificates can be renewed with the RenewCertificate command. |
| `NotBefore` | timestamp | no |  | The time before which the certificate is not valid. |
| `NotAfter` | timestamp | no |  | The time after which the certificate is not valid. |
| `CreatedAt` | timestamp | no |  | The time at which the certificate was requested. |
| `IssuedAt` | timestamp | no |  | The time at which the certificate was issued. This value exists only when the certificate type is `AMAZON_ISSUED`. |
| `ImportedAt` | timestamp | no |  | The date and time when the certificate was imported. This value exists only when the certificate type is `IMPORTED`. |
| `RevokedAt` | timestamp | no |  | The time at which the certificate was revoked. This value exists only when the certificate status is `REVOKED`. |
| `ManagedBy` | [CertificateManagedBy](shapes-1.md#certificatemanagedby) | no |  | Identifies the Amazon Web Services service that manages the certificate issued by ACM. |
| `CertificateKeyPairOrigin` | [CertificateKeyPairOrigin](shapes-1.md#certificatekeypairorigin) | no |  | The origin of the certificate's key pair. |
| `CertificateUsage` | [CertificateUsage](shapes-1.md#certificateusage) | no |  | The Extended Key Usage profile of the certificate. This value exists only for Amazon N2 certificates. If `CertificateUsage` was omitted from the request, this value is `CLIENT_AND_SERVER_AUTH`. |
| `RootHierarchyType` | [RootHierarchyType](shapes-2.md#roothierarchytype) | no |  | The root hierarchy from which the certificate was issued. This value exists only for Amazon N2 certificates, which have a `Type` of `AMAZON_ISSUED`. |

### DnsPrevalidationDetails

- Kind: structure
- DNS prevalidation details including the resource record for validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainScope` | [DomainScope](shapes-1.md#domainscope) | no |  | The scope of domains covered by this prevalidation. |
| `HostedZoneId` | string | no | length 1..32; pattern `^Z[A-Z0-9]+$` | The Route 53 hosted zone ID for DNS validation. |
| `ResourceRecord` | [ResourceRecord](shapes-2.md#resourcerecord) | no |  | The DNS resource record to create for domain validation. |

### DnsValidationChallenge

- Kind: structure
- Contains the CNAME record that you must add to your DNS configuration to validate domain ownership using DNS validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceRecord` | [ResourceRecord](shapes-2.md#resourcerecord) | no |  | The CNAME record that ACM creates for DNS validation. Add this record to your DNS configuration to prove that you own or control the domain. |

### DomainValidation

- Kind: structure
- Contains information about the validation of each domain name in the certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | A fully qualified domain name (FQDN) in the certificate. For example, `www.example.com` or `example.com`. |
| `ValidationEmails` | list<string> | no |  | A list of email addresses that ACM used to send domain validation emails. |
| `ValidationDomain` | string | no | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The domain name that ACM used to send domain validation emails. |
| `ValidationStatus` | [DomainStatus](shapes-1.md#domainstatus) | no |  | The validation status of the domain name. This can be one of the following values:<br>- `PENDING_VALIDATION`<br>- SUCCESS<br>- FAILED |
| `ResourceRecord` | [ResourceRecord](shapes-2.md#resourcerecord) | no |  | Contains the CNAME record that you add to your DNS database for domain validation. For more information, see [Use DNS to Validate Domain Ownership](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-validate-dns.html).<br>Note:<br>The CNAME information that you need does not include the name of your domain. If you include your domain name in the DNS database CNAME record, validation fails. For example, if the name is `_a79865eb4cd1a6ab990a45779b4e0b96.yourdomain.com`, only `_a79865eb4cd1a6ab990a45779b4e0b96` must be used. |
| `HttpRedirect` | [HttpRedirect](shapes-1.md#httpredirect) | no |  | Contains information for HTTP-based domain validation of certificates requested through Amazon CloudFront and issued by ACM. This field exists only when the certificate type is `AMAZON_ISSUED` and the validation method is `HTTP`. |
| `ValidationMethod` | [ValidationMethod](shapes-2.md#validationmethod) | no |  | Specifies the domain validation method. |

### DomainValidationMethodUpdateSummary

- Kind: structure
- Contains information about a domain validation method migration, including the previous validation method and the target validation method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | [ValidationMethod](shapes-2.md#validationmethod) | no |  | The validation method that the certificate was using before the update. |
| `To` | [ValidationMethod](shapes-2.md#validationmethod) | no |  | The target validation method for the update. |

### DomainValidationSummary

- Kind: structure
- Contains per-domain validation information for a certificate. This structure is returned as a member of the ListCertificateDomainValidations response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The fully qualified domain name (FQDN) in the certificate for which this validation summary applies. |
| `ActiveValidationConfiguration` | [ValidationConfiguration](shapes-2.md#validationconfiguration) | no |  | The validation configuration currently in effect for this domain. This reflects the validation method that ACM is currently using to validate domain ownership (for example, email or DNS). |
| `RequestedValidationConfiguration` | [ValidationConfiguration](shapes-2.md#validationconfiguration) | no |  | The validation configuration for a pending validation method migration. This field is present only when a migration is in progress (for example, from email to DNS validation). It contains the target validation method, the current validation status, and the validation challenge details (such as the CNAME record to add to your DNS configuration). |

### Expiration

- Kind: structure
- Specifies an expiration configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | long | yes | range 1.. | The numeric value of the expiration. |
| `Type` | [TimeType](shapes-2.md#timetype) | yes |  | The time unit for the expiration value. |

### FindingScope

- Kind: union
- What a rule evaluated. Exactly one member is set. Members can be added; clients must accept members they do not know.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Series` | [SeriesFindingContext](shapes-2.md#seriesfindingcontext) | no |  | The ACM certificate ARN, account, and Region of the series the rule evaluated. A series is the set of certificates that one ACM certificate holds across renewals and reimports. |

### InventoryCertificate

- Kind: structure
- One certificate observed in the organization's accounts. This is a record of what was observed, not an AWS resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The certificate's identifier in the inventory. |
| `MaterialType` | [MaterialType](shapes-1.md#materialtype) | yes |  | The kind of certificate. |
| `Validity` | [ValidityWindow](shapes-2.md#validitywindow) | yes |  | When the certificate is valid. |
| `Identity` | [InventoryCertificateIdentity](shapes-1.md#inventorycertificateidentity) | yes |  | Who or what the certificate identifies. |
| `UsageCount` | long | yes |  | How many places the certificate was observed in use, counted when the certificate was last collected. It can lag the TotalCount of ListInventoryUsages. It can also differ from InUseByCount in a related ACM certificate's metadata. InUseByCount is the length of the InUseBy list in ACM when the inventory last read it, not what the inventory observed. |
| `FindingCounts` | [FindingCounts](shapes-1.md#findingcounts) | no |  | Counts of open findings by severity. Absent until findings have been evaluated for this certificate. |
| `X509Details` | [InventoryX509Details](shapes-1.md#inventoryx509details) | no |  | Details of an X.509 certificate. Present when MaterialType is X509_CERTIFICATE. |
| `HighestFindingSeverity` | [CertificateHealthSeverity](shapes-1.md#certificatehealthseverity) | no |  | The certificate's health. CRITICAL to INFORMATIONAL is the highest severity among the open findings of the series in which the certificate is a current certificate. HEALTHY means rules apply and none has an open finding. NOT_APPLICABLE means no rule applies to the certificate. NOT_EVALUATED means its findings have not been evaluated yet. SearchInventory returns it for every certificate. |
| `RelatedResourceCount` | long | no | range 0.. | How many related resources the certificate has. These are the ACM certificates, AWS Private Certificate Authority (AWS Private CA) certificates, and AWS Private CA certificate authorities that ListInventoryRelatedResources lists for it. It is a whole number, 0 or more, with no upper bound. 0 means the certificate has none. It is counted each time the inventory updates the certificate, so it can lag the TotalCount of ListInventoryRelatedResources until the next update. Absent when it has not been counted for this certificate. |

### InventoryConfiguration

- Kind: structure
- The organization's inventory configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionalScope` | [RegionalScope](shapes-2.md#regionalscope) | yes |  | The Regions collected from. |
| `AccountScope` | [AccountScope](shapes-1.md#accountscope) | yes |  | The accounts collected from. |
| `DataRetentionDays` | integer | yes |  | How many days inventory data is kept. |
| `Status` | [InventoryStatus](shapes-1.md#inventorystatus) | yes |  | Whether collection is on. After a DISABLED request while the organization has an ACM plan, Status stays ENABLED until the plan ends at the end of the billing period. |
| `ProvisioningStatus` | [ProvisioningStatus](shapes-2.md#provisioningstatus) | yes |  | How far setup of the current configuration has progressed in the organization's accounts. |
| `ProvisioningStatusReason` | [ProvisioningStatusReason](shapes-2.md#provisioningstatusreason) | no |  | Why setup failed. Present only when ProvisioningStatus is FAILED. |
| `HomeRegion` | string | yes | length 6..32; pattern `^[a-z]{2,4}(-[a-z]+)+-[0-9]+$` | The home Region: the Region where the configuration is managed. It is the Region of the first PutInventoryConfiguration call. |
| `LifecycleManagement` | [LifecycleManagementConfiguration](shapes-2.md#lifecyclemanagementconfiguration) | yes |  | The state of Certificate actions for organizations. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts, such as RenewMemberCertificate. Status is DISABLED until certificate actions are first turned on. |
| `ExpiryNotification` | [InventoryExpiryNotification](shapes-1.md#inventoryexpirynotification) | yes |  | Certificate expiry notifications as stored. Until they are configured, Enabled is false, LeadTimeDays is 7, and Frequency is ONCE. |
| `LastDeliveryStatus` | [InventoryNotificationDeliveryStatus](shapes-1.md#inventorynotificationdeliverystatus) | no |  | The latest verification or delivery outcome for ExpiryNotification. Absent while inventory Status is DISABLED or notifications are off. |
| `InventoryTierConfiguration` | [InventoryTierConfiguration](shapes-1.md#inventorytierconfiguration) | no |  | The organization's ACM plan. Present while the organization has a plan or one is being applied, and while a scheduled change is pending. Absent when the organization has no plan. Only GetInventoryConfiguration returns it. PutInventoryConfiguration never does. |

### InventoryFilterPredicate

- Kind: union
- One condition on a certificate. Set exactly one member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | no | length 1..64; pattern `^[a-z0-9]{1,64}$` | Matches one certificate by its identifier. Used alone, it looks up a single certificate. |
| `MaterialType` | [MaterialType](shapes-1.md#materialtype) | no |  | Matches the certificate's material type. |
| `AccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | Matches certificates with a related resource in this account. An account outside the organization matches nothing. When you combine it with Region, the account and the Region can come from different related resources. |
| `Region` | string | no | length 1..32; pattern `^[a-z]{2,4}(-[a-z]+)+-[0-9]+$` | Matches certificates with a related resource in this Region. When you combine it with AccountId, the account and the Region can come from different related resources. |
| `IssuanceType` | [IssuanceType](shapes-1.md#issuancetype) | no |  | Matches the certificate's X509Details.IssuanceType, not the issuance type of a related resource. |
| `KeyAlgorithm` | [InventoryKeyAlgorithm](shapes-1.md#inventorykeyalgorithm) | no |  | Matches the certificate's key algorithm. |
| `UsageStatus` | [InventoryUsageStatus](shapes-1.md#inventoryusagestatus) | no |  | IN_USE matches certificates observed in use; NOT_IN_USE matches certificates with no observed usages. |
| `Issuer` | string | no | length 1..1024 | Matches the certificate's X509Details.Issuer distinguished name exactly, including case. It does not match a certificate authority ARN. To match part of the name, use IssuerWords. |
| `Domain` | [DomainPredicate](shapes-1.md#domainpredicate) | no |  | Matches the certificate's DNS subject alternative names and subject common name, without regard to case. |
| `NotAfter` | [InventoryTimeRange](shapes-1.md#inventorytimerange) | no |  | Matches certificates whose NotAfter falls in the range. |
| `RelatedResourceType` | [RelatedResourceType](shapes-2.md#relatedresourcetype) | no |  | Matches certificates with a related resource of this type. Usage targets, such as load balancers, are not related resources. |
| `HighestFindingSeverity` | [CertificateHealthSeverity](shapes-1.md#certificatehealthseverity) | no |  | Matches the certificate's HighestFindingSeverity. NOT_EVALUATED matches exactly the certificates whose findings have not been evaluated yet. |
| `AcmCertificateArn` | [AcmCertificateArnPredicate](shapes-1.md#acmcertificatearnpredicate) | no |  | Matches certificates by the ARN of a related ACM certificate. It can match the certificate the ACM certificate holds now, or every certificate it has held. The ARN is compared exactly, case included, as ACM reports it. |
| `PcaCertificateArn` | string | no | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:certificate-authority/[\w+=,.@-]+/certificate/[\w+=,.@-]+$` | Matches the certificate that AWS Private Certificate Authority (AWS Private CA) issued with this certificate ARN. The ARN is compared exactly, case included, as AWS Private CA reports it. |
| `PcaCertificateAuthorityArn` | [PrivateCaCertificateAuthorityArnPredicate](shapes-1.md#privatecacertificateauthorityarnpredicate) | no |  | Matches certificates by the ARN of a related AWS Private CA certificate authority. It can match the certificates the certificate authority issued, or its own certificate. The ARN is compared exactly, case included, as AWS Private CA reports it. |
| `IssuerWords` | string | no | length 1..1024 | Matches certificates whose X509Details.Issuer distinguished name contains every word of the value. Words can be in any order, and case does not matter. Words are split the same way the inventory splits the issuer name: at spaces and at punctuation, such as commas, equals signs, and hyphens. Letters joined by a period, a colon, or an apostrophe stay one word, such as example.com, x:y, or l'exemple. Each Chinese, Japanese, or Korean (CJK) ideograph is a separate word. Each word must match a whole word of the name. For example, amazon rsa and O=Amazon both match CN=Amazon RSA 2048 M03,O=Amazon,C=US, but amaz does not. The value must hold at least one letter or digit, and at most 64 words. The IssuerWords values of one filter can hold at most 512 words in total. Some characters, such as emoji, symbols, and ideographs, each count as one word toward these limits. IssuerWords does not match a certificate authority ARN. |
| `SignatureAlgorithm` | string | no | length 1..128 | Matches the certificate's X509Details.SignatureAlgorithm, such as SHA256WITHRSA. The value is a free string, not a closed list. It is compared in uppercase as a whole value, so sha256WithRSA matches SHA256WITHRSA, but SHA256 matches nothing. Leading and trailing whitespace is ignored. A certificate with no recorded signature algorithm matches no value. |

### InventoryFilterStatement

- Kind: union
- A filter: one predicate, or And, Or, or Not over other statements. Set exactly one member. An And or Or list holds 1 to 15 statements. Statements nest at most 3 levels deep, and a filter holds at most 20 predicates in total. The request's Filter is level 1. Each statement inside an And, Or, or Not is one level deeper. For example, an And of Not statements that each hold a predicate is 3 levels deep.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `And` | list<[InventoryFilterStatement](shapes-2.md#inventoryfilterstatement)> | no | length 1..15 | Matches certificates that match every statement. |
| `Or` | list<[InventoryFilterStatement](shapes-2.md#inventoryfilterstatement)> | no | length 1..15 | Matches certificates that match at least one statement. |
| `Not` | [InventoryFilterStatement](shapes-2.md#inventoryfilterstatement) | no |  | Matches certificates that do not match the statement. |
| `Filter` | [InventoryFilterPredicate](shapes-2.md#inventoryfilterpredicate) | no |  | Matches certificates that match the predicate. |

### InventoryFinding

- Kind: structure
- One open finding: a problem a rule found in what it evaluated. Only open findings are returned, so a finding has no status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | Identifies the finding. It stays the same for the same rule and the same evaluated subject, across evaluations and pages. Use it to recognize a finding that is returned again. It is opaque: do not parse it or build one. |
| `CertificateIdentifier` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the certificate whose findings were requested. |
| `RuleId` | [FindingRuleId](shapes-1.md#findingruleid) | yes |  | The rule that produced the finding. |
| `Severity` | [FindingSeverity](shapes-1.md#findingseverity) | yes |  | How severe the finding is. |
| `Scope` | [FindingScope](shapes-2.md#findingscope) | yes |  | What the rule evaluated. |
| `Reason` | [FindingReason](shapes-1.md#findingreason) | no |  | Why the rule fired, for a rule with more than one cause. FindingReason lists which rules return which reasons. Absent for a rule with one cause. |
| `Expected` | string | no | length 1..1024 | What the rule requires, up to 1,024 characters. Absent when the rule does not describe it. |
| `Actual` | string | no | length 1..1024 | What the rule found, up to 1,024 characters. Absent when the rule does not describe it. |
| `Remediation` | string | no | length 1..1024 | How to resolve the finding, up to 1,024 characters. Absent when the rule does not describe it. |
| `EvaluatedAt` | timestamp | yes |  | When the finding was opened or its content last changed, to the second. A change in severity counts as a change in content. Evaluating an unchanged finding again does not change this time. |

### InventoryRelatedResource

- Kind: structure
- An AWS Certificate Manager or AWS Private Certificate Authority (AWS Private CA) resource that a certificate maps to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [RelatedResourceType](shapes-2.md#relatedresourcetype) | yes |  | The type of the resource. |
| `ResourceArn` | string | yes | length 11..2048; pattern `^arn:[a-z0-9-]+:[a-z0-9-]+:[^:]*:[^:]*:.+$` | The resource's ARN. |
| `IssuanceType` | [IssuanceType](shapes-1.md#issuancetype) | no |  | How AWS Certificate Manager holds the certificate. Present only for ACM_CERTIFICATE. |
| `AssociationStatus` | [InventoryAssociationStatus](shapes-1.md#inventoryassociationstatus) | no |  | Whether the ACM certificate still holds this certificate. Present only for ACM_CERTIFICATE. |
| `Metadata` | [InventoryRelatedResourceMetadata](shapes-2.md#inventoryrelatedresourcemetadata) | no |  | What AWS Certificate Manager (ACM) or AWS Private Certificate Authority (AWS Private CA) reported for the resource named by ResourceArn, when the inventory last read it. The metadata's UpdatedAt says when. It describes that resource, not necessarily this certificate. After a renewal or reimport (AssociationStatus REPLACED), an ACM certificate's metadata describes the certificate it holds now. It is a stored copy, not a live read, and can be as old as the inventory's last read of the resource. Before you act on it, read ACM or AWS Private CA in the owning account. Absent when the inventory holds no read of the resource. Always absent for PCA_CERTIFICATE. |

### InventoryRelatedResourceMetadata

- Kind: union
- Metadata for a related resource. Exactly one member is set. The service sets the member that matches the resource's ResourceType: - AcmCertificate for ACM_CERTIFICATE. - PcaCertificateAuthority for PCA_CERTIFICATE_AUTHORITY. Members can be added; clients must accept members they do not know.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmCertificate` | [AcmMetadataCertificate](shapes-1.md#acmmetadatacertificate) | no |  | Metadata of an ACM_CERTIFICATE, from ACM DescribeCertificate. |
| `PcaCertificateAuthority` | [PrivateCaMetadataCertificateAuthority](shapes-2.md#privatecametadatacertificateauthority) | no |  | Metadata of a PCA_CERTIFICATE_AUTHORITY, from AWS Private Certificate Authority (AWS Private CA) DescribeCertificateAuthority. |

### InventoryUsage

- Kind: structure
- One place where a certificate was observed in use. This is a record of what was observed, not an AWS resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the certificate in use. |
| `Target` | [UsageTarget](shapes-2.md#usagetarget) | yes |  | Where the certificate is used. |
| `LastObservedAt` | timestamp | yes |  | When the certificate was last observed at the target, to the second. |
| `AccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account that holds the target. Absent when it is not known. |
| `Region` | string | no | length 6..32; pattern `^[a-z]{2,4}(-[a-z]+)+-[0-9]+$` | The Region of the target. Absent for a global resource, such as an Amazon CloudFront distribution, and when it is not known. |
| `AgentReported` | [AgentUsageDetail](shapes-1.md#agentusagedetail) | no |  | Detail about a usage that a provider reported. Absent for a usage that AWS Certificate Manager (ACM) reports. |

### LifecycleManagementConfiguration

- Kind: structure
- Whether Certificate actions for organizations are on, and how far their setup has progressed. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts, such as RenewMemberCertificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [LifecycleManagementStatus](shapes-1.md#lifecyclemanagementstatus) | yes |  | Whether Certificate actions for organizations are on. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts, such as RenewMemberCertificate. DISABLED until they are first turned on. |
| `ProvisioningStatus` | [ProvisioningStatus](shapes-2.md#provisioningstatus) | yes |  | How far setup of Certificate actions for organizations has progressed in the organization's member accounts. |
| `ProvisioningStatusReason` | [ProvisioningStatusReason](shapes-2.md#provisioningstatusreason) | no |  | Why setup failed. Present only when ProvisioningStatus is FAILED. |

### PrevalidationDetails

- Kind: union
- Contains details about the prevalidation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsPrevalidation` | [DnsPrevalidationDetails](shapes-2.md#dnsprevalidationdetails) | no |  | DNS-based prevalidation details. |

### PrivateCaCertificateAuthorityUsageMode

- Kind: enum
- What certificates a certificate authority issues. For what each value means, see CertificateAuthorityUsageMode in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `GENERAL_PURPOSE` |  |
| `SHORT_LIVED_CERTIFICATE` |  |

### PrivateCaCrlConfiguration

- Kind: structure
- A certificate authority's certificate revocation list (CRL), as in the CrlConfiguration type of AWS Private Certificate Authority (AWS Private CA). For details, see CrlConfiguration in the AWS Private CA API Reference. AWS Private CA writes CRLs to the Amazon S3 bucket named by S3BucketName in its own CrlConfiguration, which you set with AWS Private CA in the member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether the certificate authority publishes a CRL. |
| `ExpirationInDays` | integer | no | range 1..5000 | How many days a published CRL is valid, 1 to 5,000. |
| `CustomCname` | string | no | length 0..253; pattern `^[-a-zA-Z0-9;/?:@&=+$,%_.!~*()']*$` | A DNS name that certificates name as the CRL distribution point in place of the Amazon S3 bucket's name. |
| `S3ObjectAcl` | [PrivateCaS3ObjectAcl](shapes-2.md#privatecas3objectacl) | no |  | Who can read the CRL object in the Amazon S3 bucket. |
| `CrlDistributionPointExtensionConfiguration` | [PrivateCaCrlDistributionPointExtensionConfiguration](shapes-2.md#privatecacrldistributionpointextensionconfiguration) | no |  | Whether certificates the certificate authority issues name the CRL distribution point. |
| `CrlType` | [PrivateCaCrlType](shapes-2.md#privatecacrltype) | no |  | Whether the certificate authority publishes one complete CRL or partitioned CRLs. |
| `CustomPath` | string | no | length 0..253; pattern `^(/\|[-a-zA-Z0-9;?:@&=+$,%_.!~*()']+(/[-a-zA-Z0-9;?:@&=+$,%_.!~*()']+)*)$` | The path of the CRL in the Amazon S3 bucket. |

### PrivateCaCrlDistributionPointExtensionConfiguration

- Kind: structure
- Whether issued certificates name the CRL distribution point, as in the CrlDistributionPointExtensionConfiguration type of AWS Private Certificate Authority (AWS Private CA).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OmitExtension` | boolean | yes |  | When true, certificates the certificate authority issues leave out the CRL distribution point extension. |

### PrivateCaCrlType

- Kind: enum
- Whether a certificate authority publishes one CRL or several. For what each value means, see CrlType in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `PARTITIONED` |  |

### PrivateCaKeyStorageSecurityStandard

- Kind: enum
- How a certificate authority's private key is stored. For what each value means, see KeyStorageSecurityStandard in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `FIPS_140_2_LEVEL_2_OR_HIGHER` |  |
| `FIPS_140_2_LEVEL_3_OR_HIGHER` |  |
| `CCPC_LEVEL_1_OR_HIGHER` |  |

### PrivateCaMetadataCertificateAuthority

- Kind: structure
- What AWS Private Certificate Authority (AWS Private CA) DescribeCertificateAuthority reported for a certificate authority when the inventory read it. Members keep the names AWS Private CA uses in CertificateAuthority. A member is absent when AWS Private CA did not report it in that read.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdatedAt` | timestamp | yes |  | When the inventory last read this from AWS Private CA, in UTC. This is the inventory's time, not a time AWS Private CA reports. |
| `Status` | [PrivateCaMetadataCertificateAuthorityStatus](shapes-2.md#privatecametadatacertificateauthoritystatus) | no |  | AWS Private CA Status: where the certificate authority is in its lifecycle. Some values might never appear here, because the inventory records only the certificate authorities it tracks. |
| `Type` | [PrivateCaCertificateAuthorityType](shapes-1.md#privatecacertificateauthoritytype) | no |  | AWS Private CA Type: root or subordinate. |
| `UsageMode` | [PrivateCaCertificateAuthorityUsageMode](shapes-2.md#privatecacertificateauthorityusagemode) | no |  | AWS Private CA UsageMode: what certificates the certificate authority issues. |
| `KeyStorageSecurityStandard` | [PrivateCaKeyStorageSecurityStandard](shapes-2.md#privatecakeystoragesecuritystandard) | no |  | AWS Private CA KeyStorageSecurityStandard: how the certificate authority's private key is stored. |
| `Serial` | string | no | length 1..128 | AWS Private CA Serial: the serial number of the certificate authority's certificate, as AWS Private CA reports it. |
| `NotBefore` | timestamp | no |  | AWS Private CA NotBefore: the start of the validity period of the certificate authority's certificate. |
| `NotAfter` | timestamp | no |  | AWS Private CA NotAfter: the end of the validity period of the certificate authority's certificate. |
| `CreatedAt` | timestamp | no |  | AWS Private CA CreatedAt: when the certificate authority was created. |
| `LastStateChangeAt` | timestamp | no |  | AWS Private CA LastStateChangeAt: when the certificate authority's Status last changed. |
| `RestorableUntil` | timestamp | no |  | AWS Private CA RestorableUntil: until when a deleted certificate authority can be restored. Present only when Status is DELETED. |

### PrivateCaMetadataCertificateAuthorityStatus

- Kind: enum
- Where a certificate authority is in its lifecycle. For what each value means, see CertificateAuthorityStatus in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `CREATING` |  |
| `PENDING_CERTIFICATE` |  |
| `ACTIVE` |  |
| `DELETED` |  |
| `DISABLED` |  |
| `EXPIRED` |  |
| `FAILED` |  |

### PrivateCaOcspConfiguration

- Kind: structure
- A certificate authority's Online Certificate Status Protocol (OCSP) support, as in the OcspConfiguration type of AWS Private Certificate Authority (AWS Private CA). For details, see OcspConfiguration in the AWS Private CA API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether the certificate authority answers OCSP requests. |
| `OcspCustomCname` | string | no | length 0..253; pattern `^[-a-zA-Z0-9;/?:@&=+$,%_.!~*()']*$` | A DNS name that certificates name as the OCSP responder in place of the AWS Private CA endpoint. |

### PrivateCaRevocationConfiguration

- Kind: structure
- How a certificate authority publishes revocation information, as in the RevocationConfiguration type of AWS Private Certificate Authority (AWS Private CA). For details, see RevocationConfiguration in the AWS Private CA API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrlConfiguration` | [PrivateCaCrlConfiguration](shapes-2.md#privatecacrlconfiguration) | no |  | The certificate revocation list (CRL) the certificate authority maintains, if any. |
| `OcspConfiguration` | [PrivateCaOcspConfiguration](shapes-2.md#privatecaocspconfiguration) | no |  | The Online Certificate Status Protocol (OCSP) support the certificate authority provides, if any. |

### PrivateCaRevocationReason

- Kind: enum
- Why a certificate is revoked. For what each value means, see RevocationReason in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know.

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

### PrivateCaS3ObjectAcl

- Kind: enum
- Who can read the CRL object in its Amazon S3 bucket. For what each value means, see S3ObjectAcl in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `PUBLIC_READ` |  |
| `BUCKET_OWNER_FULL_CONTROL` |  |

### ProvisioningStatus

- Kind: enum
- How far setup of a feature has progressed across the organization's accounts. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ENABLING` | The feature is being set up in the organization's accounts. |
| `ENABLED` | The feature is set up in every account in scope. |
| `DISABLING` | The feature is being removed from the organization's accounts. |
| `DISABLED` | The feature is not set up. |
| `FAILED` | Setup or removal stopped. ProvisioningStatusReason says why. |

### ProvisioningStatusReason

- Kind: structure
- Why provisioning failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ProvisioningStatusReasonCode](shapes-2.md#provisioningstatusreasoncode) | yes |  | The cause, as a code. |
| `Message` | string | no |  | The cause and what to do about it, for a person to read. |

### ProvisioningStatusReasonCode

- Kind: enum
- The cause of a provisioning failure. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `TRUSTED_ACCESS_DISABLED` | AWS Organizations trusted access for AWS Certificate Manager is turned off. |
| `INTERNAL_FAILURE` | Setup or removal stopped for a reason that has no code of its own. The message describes the cause. For example, a requested opt-in Region is not enabled in the management account or the delegated administrator account. The message then names that account and each Region that is not enabled. After the account enables those Regions, call PutInventoryConfiguration again with Status ENABLED to retry setup. |

### PublicCertificateAuthority

- Kind: structure
- Configuration for a public certificate authority.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedKeyAlgorithms` | list<[PublicKeyAlgorithm](shapes-2.md#publickeyalgorithm)> | no |  | The key algorithms allowed for certificates issued by this certificate authority. |

### PublicKeyAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `RSA_2048` |  |
| `EC_prime256v1` |  |
| `EC_secp384r1` |  |

### RecordType

- Kind: enum

| Value | Description |
|---|---|
| `CNAME` |  |

### RegionalScope

- Kind: structure
- The Regions to collect from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [RegionalScopeMode](shapes-2.md#regionalscopemode) | yes |  | How the Regions list is applied. |
| `Regions` | list<string> | no | length 1..100 | The Regions to include or exclude. Required when Mode is INCLUDE or EXCLUDE, and not allowed when Mode is ALL_REGIONS. |

### RegionalScopeMode

- Kind: enum
- How the Regions list is applied. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ALL_REGIONS` | Collect from every Region. Regions must be absent. |
| `INCLUDE` | Collect only from the listed Regions. |
| `EXCLUDE` | Collect from every Region except the listed ones. |

### RelatedResourceType

- Kind: enum
- The type of an AWS Certificate Manager (ACM) or AWS Private Certificate Authority (AWS Private CA) resource that a certificate maps to. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `ACM_CERTIFICATE` | A certificate in AWS Certificate Manager (ACM). |
| `PCA_CERTIFICATE` | A certificate that AWS Private CA issued. |
| `PCA_CERTIFICATE_AUTHORITY` | A certificate authority in AWS Private CA. |

### RenewalEligibility

- Kind: enum

| Value | Description |
|---|---|
| `ELIGIBLE` |  |
| `INELIGIBLE` |  |

### RenewalStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_AUTO_RENEWAL` |  |
| `PENDING_VALIDATION` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### RenewalSummary

- Kind: structure
- Contains information about the status of ACM's [managed renewal](https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html) for the certificate. This structure exists only when the certificate type is `AMAZON_ISSUED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RenewalStatus` | [RenewalStatus](shapes-2.md#renewalstatus) | yes |  | The status of ACM's [managed renewal](https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html) of the certificate. |
| `DomainValidationOptions` | list<[DomainValidation](shapes-2.md#domainvalidation)> | yes | length 1..1000 | Contains information about the validation of each domain name in the certificate, as it pertains to ACM's [managed renewal](https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html). This is different from the initial validation that occurs as a result of the RequestCertificate request. This field exists only when the certificate type is `AMAZON_ISSUED`. |
| `RenewalStatusReason` | [FailureReason](shapes-1.md#failurereason) | no |  | The reason that a renewal request was unsuccessful. |
| `UpdatedAt` | timestamp | yes |  | The time at which the renewal summary was last updated. |

### RequestInProgressException

- Kind: structure (error, client)
- The certificate request is in process and the certificate in your account has not yet been issued.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceIdentifier

- Kind: structure
- A target without an ARN, named by its type and identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [UsageTargetResourceType](shapes-2.md#usagetargetresourcetype) | yes |  | The type of the target. |
| `Value` | string | yes |  | The target's identifier, such as a host name. |

### ResourceInUseException

- Kind: structure (error, client)
- The certificate is in use by another Amazon Web Services service in the caller's account. Remove the association and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- The specified certificate cannot be found in the caller's account or the caller's account cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceRecord

- Kind: structure
- Contains a DNS record value that you can use to validate ownership or control of a domain. This is used by the DescribeCertificate action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the DNS record to create in your domain. This is supplied by ACM. |
| `Type` | [RecordType](shapes-2.md#recordtype) | yes |  | The type of DNS record. Currently this can be `CNAME`. |
| `Value` | string | yes |  | The value of the CNAME record to add to your DNS database. This is supplied by ACM. |

### RevocationReason

- Kind: enum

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

### RootHierarchyType

- Kind: enum
- The root hierarchy from which a certificate is issued. Valid values:<br>- `N2_AMAZON_MANAGED` – An Amazon N2 certificate that chains to an Amazon N2 root.<br>- `N2_SFG2_AMAZON_MANAGED` – An Amazon N2 certificate that chains to an Amazon N2 root cross-signed by Starfield G2.

| Value | Description |
|---|---|
| `N2_AMAZON_MANAGED` |  |
| `N2_SFG2_AMAZON_MANAGED` |  |

### SearchCertificatesSortBy

- Kind: enum
- The field to sort search results by.

| Value | Description |
|---|---|
| `CREATED_AT` |  |
| `NOT_AFTER` |  |
| `STATUS` |  |
| `RENEWAL_STATUS` |  |
| `EXPORTED` |  |
| `IN_USE` |  |
| `NOT_BEFORE` |  |
| `KEY_ALGORITHM` |  |
| `TYPE` |  |
| `CERTIFICATE_ARN` |  |
| `COMMON_NAME` |  |
| `REVOKED_AT` |  |
| `RENEWAL_ELIGIBILITY` |  |
| `ISSUED_AT` |  |
| `MANAGED_BY` |  |
| `EXPORT_OPTION` |  |
| `VALIDATION_METHOD` |  |
| `IMPORTED_AT` |  |
| `ACME_ENDPOINT_ARN` |  |
| `ACME_ACCOUNT_ID` |  |
| `CERTIFICATE_KEY_PAIR_ORIGIN` |  |

### SearchCertificatesSortOrder

- Kind: enum
- The order to sort search results.

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### SeriesFindingContext

- Kind: structure
- The ACM certificate a finding was evaluated on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the ACM certificate. |
| `AccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account that holds the ACM certificate. |
| `Region` | string | yes | length 6..32; pattern `^[a-z]{2,4}(-[a-z]+)+-[0-9]+$` | The Region of the ACM certificate. |

### ServiceQuotaExceededException

- Kind: structure (error, client)
- A service quota has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SortBy

- Kind: enum

| Value | Description |
|---|---|
| `CREATED_AT` |  |

### SortField

- Kind: enum
- The field search results are sorted by. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `NOT_AFTER` | The end of the validity period. |
| `NOT_BEFORE` | The start of the validity period. |
| `USAGE_COUNT` | The number of observed usages. |
| `SUBJECT` | The subject distinguished name, compared character by character as stored. Certificates without a subject sort last. |
| `HIGHEST_FINDING_SEVERITY` | HighestFindingSeverity, in severity order. Descending order is CRITICAL, HIGH, MEDIUM, LOW, INFORMATIONAL, HEALTHY, NOT_APPLICABLE, then NOT_EVALUATED. Ascending order is the reverse. NOT_EVALUATED ranks below every evaluated severity, so it sorts last when descending and first when ascending. |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### SubjectAlternativeNameFilter

- Kind: union
- Filters certificates by subject alternative name attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsName` | [DnsNameFilter](shapes-1.md#dnsnamefilter) | no |  | Filter by DNS name in subject alternative names. |

### SubjectFilter

- Kind: union
- Filters certificates by subject attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommonName` | [CommonNameFilter](shapes-1.md#commonnamefilter) | no |  | Filter by common name in the subject. |

### Tag

- Kind: structure
- A key-value pair that identifies or specifies metadata about an ACM resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key of the tag. |
| `Value` | string | no | length ..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value of the tag. |

### TagPolicyException

- Kind: structure (error, client)
- A specified tag did not comply with an existing tag policy and was rejected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 400)
- The request was denied because it exceeded a quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `throttlingReasons` | list<[ThrottlingReason](shapes-2.md#throttlingreason)> | no |  | One or more reasons why the request was throttled. |

### ThrottlingReason

- Kind: structure
- A description of why a request was throttled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no |  | A description of why a request was throttled. |
| `resource` | string | no |  | The resource that causes the request to be throttled. |

### TimeType

- Kind: enum

| Value | Description |
|---|---|
| `MINUTES` |  |
| `HOURS` |  |
| `DAYS` |  |

### TimestampRange

- Kind: structure
- Specifies a time range for filtering certificates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Start` | timestamp | no |  | The start of the time range. This value is inclusive. |
| `End` | timestamp | no |  | The end of the time range. This value is inclusive. |

### TooManyTagsException

- Kind: structure (error, client)
- The request contains too many tags. Try the request again with fewer tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TotalCountRelation

- Kind: enum
- Whether a total count is exact or a lower bound. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `EXACT` | The count is exact. |
| `AT_LEAST` | The count is a lower bound: at least this many match. |

### UpdateStatus

- Kind: enum
- The status of a certificate update. Possible values:<br>- `PENDING_DOMAIN_VALIDATION` – The update is waiting for domain validation to complete.<br>- `SUCCESS` – The update completed successfully.<br>- `FAILED` – The update failed.

| Value | Description |
|---|---|
| `PENDING_DOMAIN_VALIDATION` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### UpdateSummary

- Kind: structure
- Contains information about the most recent certificate update, such as a domain validation method migration. This structure is returned as part of the CertificateDetail response from DescribeCertificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [UpdateStatus](shapes-2.md#updatestatus) | no |  | The status of the certificate update. The following are valid values:<br>- `PENDING_DOMAIN_VALIDATION` – The certificate update is waiting for domain ownership validation to complete.<br>- `SUCCESS` – The certificate was updated successfully.<br>- `FAILED` – The certificate update failed. |
| `Type` | [UpdateType](shapes-2.md#updatetype) | no |  | The type of update that was requested for the certificate. The following are valid values:<br>- `DOMAIN_VALIDATION_METHOD` – The update changes the domain validation method for the certificate. |
| `DomainValidationMethodUpdateSummary` | [DomainValidationMethodUpdateSummary](shapes-2.md#domainvalidationmethodupdatesummary) | no |  | Contains information about a domain validation method migration, including the previous and target validation methods. |
| `RequestedAt` | timestamp | no |  | The time at which the certificate update was requested. |
| `UpdatedAt` | timestamp | no |  | The time at which the certificate update status was last changed. |

### UpdateType

- Kind: enum
- The type of certificate update. Valid values:<br>- `DOMAIN_VALIDATION_METHOD` – A change to the domain validation method for the certificate.

| Value | Description |
|---|---|
| `DOMAIN_VALIDATION_METHOD` |  |

### UsageTarget

- Kind: union
- Where a certificate is used. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 11..2048; pattern `^arn:[a-z0-9-]+:[a-z0-9-]+:[^:]*:[^:]*:.+$` | The ARN of the resource the certificate is attached to, such as a load balancer. |
| `ResourceIdentifier` | [ResourceIdentifier](shapes-2.md#resourceidentifier) | no |  | The type and identifier of a target that has no ARN. |

### UsageTargetResourceType

- Kind: enum
- The type of a usage target that has no ARN. Values can be added; clients must accept values they do not know.

| Value | Description |
|---|---|
| `HOST` | A host, named by its host name. |
| `EKS_POD` | A Kubernetes pod in an Amazon EKS cluster. Value is namespace/pod-name/pod-UID. |

### ValidationChallenge

- Kind: union
- Contains the challenge details that you use to prove domain ownership. Only one member is set, depending on the validation method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailValidationChallenge` | [EmailValidationChallenge](shapes-1.md#emailvalidationchallenge) | no |  |  |
| `DnsValidationChallenge` | [DnsValidationChallenge](shapes-2.md#dnsvalidationchallenge) | no |  |  |

### ValidationConfiguration

- Kind: structure
- Contains the validation method, validation status, and validation challenge details for a domain. This structure appears in DomainValidationSummary as both the active and requested validation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValidationMethod` | [ValidationMethod](shapes-2.md#validationmethod) | no |  | The validation method for this configuration. Valid values:<br>- `DNS` – Validation using a CNAME record added to your DNS configuration.<br>- `EMAIL` – Validation using an approval email sent to domain contacts.<br>- `HTTP` – Validation using an HTTP resource placed on your web server. |
| `ValidationChallenge` | [ValidationChallenge](shapes-2.md#validationchallenge) | no |  | The validation challenge details for this configuration. The structure varies by validation method: for DNS validation, contains a `DnsValidationChallenge` with the CNAME record to add; for email validation, contains an `EmailValidationChallenge` with the validation email addresses. |
| `ValidationStatus` | [DomainStatus](shapes-1.md#domainstatus) | no |  | The validation status for this domain. Valid values:<br>- `PENDING_VALIDATION` – The domain is waiting for validation to complete.<br>- `SUCCESS` – Validation completed successfully.<br>- `FAILED` – Validation failed. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The supplied input failed to satisfy constraints of an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationMethod

- Kind: enum

| Value | Description |
|---|---|
| `EMAIL` |  |
| `DNS` |  |
| `HTTP` |  |

### ValidityWindow

- Kind: structure
- When a certificate is valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotBefore` | timestamp | yes |  | The start of the validity period. |
| `NotAfter` | timestamp | yes |  | The end of the validity period. |

### X509AttributeFilter

- Kind: union
- Filters certificates by X.509 attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subject` | [SubjectFilter](shapes-2.md#subjectfilter) | no |  | Filter by certificate subject. |
| `SubjectAlternativeName` | [SubjectAlternativeNameFilter](shapes-2.md#subjectalternativenamefilter) | no |  | Filter by subject alternative names. |
| `ExtendedKeyUsage` | [ExtendedKeyUsageName](shapes-1.md#extendedkeyusagename) | no |  | Filter by extended key usage. |
| `KeyUsage` | [KeyUsageName](shapes-1.md#keyusagename) | no |  | Filter by key usage. |
| `KeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) | no |  | Filter by key algorithm. |
| `SerialNumber` | string | no | length 2..59; pattern `^[0-9a-f]{2}(:[0-9a-f]{2}){1,19}$` | Filter by serial number. |
| `NotAfter` | [TimestampRange](shapes-2.md#timestamprange) | no |  | Filter by certificate expiration date. The start date is inclusive. |
| `NotBefore` | [TimestampRange](shapes-2.md#timestamprange) | no |  | Filter by certificate validity start date. The start date is inclusive. |

### X509Attributes

- Kind: structure
- Contains X.509 certificate attributes extracted from the certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Issuer` | [DistinguishedName](shapes-1.md#distinguishedname) | no |  | The distinguished name of the certificate issuer. |
| `Subject` | [DistinguishedName](shapes-1.md#distinguishedname) | no |  | The distinguished name of the certificate subject. |
| `SubjectAlternativeNames` | list<[GeneralName](shapes-1.md#generalname)> | no |  | One or more domain names (subject alternative names) included in the certificate. This list contains the domain names that are bound to the public key that is contained in the certificate. The subject alternative names include the canonical domain name (CN) of the certificate and additional domain names that can be used to connect to the website. |
| `ExtendedKeyUsages` | list<[ExtendedKeyUsageName](shapes-1.md#extendedkeyusagename)> | no |  | Contains a list of Extended Key Usage X.509 v3 extension objects. Each object specifies a purpose for which the certificate public key can be used and consists of a name and an object identifier (OID). |
| `KeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) | no |  | The algorithm that was used to generate the public-private key pair. |
| `KeyUsages` | list<[KeyUsageName](shapes-1.md#keyusagename)> | no |  | A list of Key Usage X.509 v3 extension objects. Each object is a string value that identifies the purpose of the public key contained in the certificate. Possible extension values include DIGITAL_SIGNATURE, KEY_ENCHIPHERMENT, NON_REPUDIATION, and more. |
| `SerialNumber` | string | no | length 2..59; pattern `^[0-9a-f]{2}(:[0-9a-f]{2}){1,19}$` | The serial number assigned by the certificate authority. |
| `NotAfter` | timestamp | no |  | The time after which the certificate is not valid. |
| `NotBefore` | timestamp | no |  | The time before which the certificate is not valid. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/acm/service/2015-12-08/acm-2015-12-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `CertificateOptions`: `CertificateTransparencyLoggingPreference` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Certificate transparency logging opt-out is no longer available.", since "12th June 2026").

## Related

- [README](README.md)
