---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm-pca/service/2017-08-22/acm-pca-2017-08-22.json
---

# AWS Certificate Manager Private Certificate Authority operations (acm-pca)

## Signature / Usage

Operations of `acm-pca` (sdkId `ACM PCA`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchCreateCertificateAuthorityReplica`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: ACMPrivateCA.BatchCreateCertificateAuthorityReplica
```

## Options / Props

### `BatchCreateCertificateAuthorityReplica`

- Creates replicas of an `ACTIVE` multi-Region private certificate authority (CA) in up to 20 Amazon Web Services Regions. Call this operation in the Region of the primary CA. Each replica has the same Amazon Resource Name (ARN) as the primary CA, except for the Region, and counts against the CA quota of its Region.<br>If the request is not valid, for example because the primary CA is not `ACTIVE`, the operation returns an error and creates no replicas.<br>Amazon Web Services Private CA processes each Region independently and lists the results under `Successful` or `Failed`. For more information about failure reasons, see `FailedReplica`.<br>To use this operation, you must have the `acm-pca:CreateCertificateAuthorityReplica` permission on the primary CA, and the `acm-pca:CreateCertificateAuthority` permission in each replica Region. If you tag the replicas, you must also have the `acm-pca:TagCertificateAuthority` permission in each replica Region. Amazon Web Services Private CA checks `acm-pca:CreateCertificateAuthorityReplica` once for each replica. If any replica is denied, the whole request is denied and Amazon Web Services Private CA creates no replicas.<br>Amazon Web Services Private CA creates replicas asynchronously. To check the status of each replica, use the `ListCertificateAuthorityReplicas` operation.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.BatchCreateCertificateAuthorityReplica`
- CLI: `aws acm-pca batch-create-certificate-authority-replica`
- boto3: `batch_create_certificate_authority_replica` (client `acm-pca`)
- IAM actions: `acm-pca:CreateCertificateAuthorityReplica`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `acm-pca:CreateCertificateAuthority`, `acm-pca:TagCertificateAuthority`
- Idempotent

Request (`BatchCreateCertificateAuthorityReplicaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the primary CA to replicate. This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111` |
| `Replicas` | list<[BatchCreateCertificateAuthorityReplicaRequestEntry](shapes-1.md#batchcreatecertificateauthorityreplicarequestentry)> | yes | length 1..20 | The replicas to create, one entry for each replica Region. You can specify up to 20 entries. |

Response (`BatchCreateCertificateAuthorityReplicaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[Replica](shapes-1.md#replica)> |  | The replicas that Amazon Web Services Private CA started to create. A new replica has the status `CREATING`. If you retry an entry with the same idempotency token, Amazon Web Services Private CA returns the replica from the original request. |
| `Failed` | list<[FailedReplica](shapes-1.md#failedreplica)> |  | The replica Regions where the request failed, with the reason for each failure. |

Errors: [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateCertificateAuthority`

- Creates a root or subordinate private certificate authority (CA). You must specify the CA configuration, an optional configuration for Online Certificate Status Protocol (OCSP) and/or a certificate revocation list (CRL), the CA type, and an optional idempotency token to avoid accidental creation of multiple CAs. The CA configuration specifies the name of the algorithm and key size to be used to create the CA private key, the type of signing algorithm that the CA uses, and X.500 subject information. The OCSP configuration can optionally specify a custom URL for the OCSP responder. The CRL configuration specifies the CRL expiration period in days (the validity period of the CRL), the Amazon S3 bucket that will contain the CRL, and a CNAME alias for the S3 bucket that is included in certificates issued by the CA. If successful, this action returns the Amazon Resource Name (ARN) of the CA.<br>Note:<br>Both Amazon Web Services Private CA and the IAM principal must have permission to write to the S3 bucket that you specify. If the IAM principal making the call does not have permission to write to the bucket, then an exception is thrown. For more information, see [Access policies for CRLs in Amazon S3](https://docs.aws.amazon.com/privateca/latest/userguide/crl-planning.html#s3-policies).<br>Amazon Web Services Private CA assets that are stored in Amazon S3 can be protected with encryption. For more information, see [Encrypting Your CRLs](https://docs.aws.amazon.com/privateca/latest/userguide/crl-planning.html#crl-encryption).
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.CreateCertificateAuthority`
- CLI: `aws acm-pca create-certificate-authority`
- boto3: `create_certificate_authority` (client `acm-pca`)
- IAM actions: `acm-pca:CreateCertificateAuthority`, `acm-pca:TagCertificateAuthority`
- Idempotent

Request (`CreateCertificateAuthorityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityConfiguration` | [CertificateAuthorityConfiguration](shapes-1.md#certificateauthorityconfiguration) | yes |  | Name and bit size of the private key algorithm, the name of the signing algorithm, and X.500 certificate subject information. |
| `RevocationConfiguration` | [RevocationConfiguration](shapes-1.md#revocationconfiguration) | no |  | Contains information to enable support for Online Certificate Status Protocol (OCSP), certificate revocation list (CRL), both protocols, or neither. By default, both certificate validation mechanisms are disabled.<br>The following requirements apply to revocation configurations.<br>- A configuration disabling CRLs or OCSP must contain only the `Enabled=False` parameter, and will fail if other parameters such as `CustomCname` or `ExpirationInDays` are included.<br>- In a CRL configuration, the `S3BucketName` parameter must conform to [Amazon S3 bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html).<br>- A configuration containing a custom Canonical Name (CNAME) parameter for CRLs or OCSP must conform to [RFC2396](https://www.ietf.org/rfc/rfc2396.txt) restrictions on the use of special characters in a CNAME.<br>- In a CRL or OCSP configuration, the value of a CNAME parameter must not include a protocol prefix such as "http://" or "https://".<br>For more information, see the [OcspConfiguration](https://docs.aws.amazon.com/privateca/latest/APIReference/API_OcspConfiguration.html) and [CrlConfiguration](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CrlConfiguration.html) types. |
| `CertificateAuthorityType` | [CertificateAuthorityType](shapes-1.md#certificateauthoritytype) | yes |  | The type of the certificate authority. |
| `IdempotencyToken` | string | no | length 1..36; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | Custom string that can be used to distinguish between calls to the CreateCertificateAuthority action. Idempotency tokens for CreateCertificateAuthority time out after five minutes. Therefore, if you call CreateCertificateAuthority multiple times with the same idempotency token within five minutes, Amazon Web Services Private CA recognizes that you are requesting only certificate authority and will issue only one. If you change the idempotency token for each call, Amazon Web Services Private CA recognizes that you are requesting multiple certificate authorities. |
| `KeyStorageSecurityStandard` | [KeyStorageSecurityStandard](shapes-1.md#keystoragesecuritystandard) | no |  | Specifies a cryptographic key management compliance standard for handling and protecting CA keys.<br>Default: FIPS_140_2_LEVEL_3_OR_HIGHER<br>Note:<br>Some Amazon Web Services Regions don't support the default value. When you create a CA in these Regions, you must use `CCPC_LEVEL_1_OR_HIGHER` for the `KeyStorageSecurityStandard` parameter. If you don't, the operation returns an `InvalidArgsException` with this message: "A certificate authority cannot be created in this region with the specified security standard."<br>For information about security standard support in different Amazon Web Services Regions, see [Storage and security compliance of Amazon Web Services Private CA private keys](https://docs.aws.amazon.com/privateca/latest/userguide/data-protection.html#private-keys). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that will be attached to the new private CA. You can associate up to 50 tags with a private CA. For information using tags with IAM to manage permissions, see [Controlling Access Using IAM Tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_iam-tags.html). |
| `UsageMode` | [CertificateAuthorityUsageMode](shapes-1.md#certificateauthorityusagemode) | no |  | Specifies whether the CA issues general-purpose certificates that typically require a revocation mechanism, short-lived certificates that might omit revocation because they expire quickly, or certificates that only an affiliated Amazon Web Services service can issue. Short-lived certificate validity is limited to seven days. For `SERVICE_AFFILIATED`, you must also specify `ServiceAffiliation`.<br>You can't change the usage mode after you create the CA.<br>The default value is GENERAL_PURPOSE. |
| `ServiceAffiliation` | [ServiceAffiliation](shapes-1.md#serviceaffiliation) | no |  | Specifies the Amazon Web Services service that can issue certificates from the new private CA. Specify this parameter when you set `UsageMode` to `SERVICE_AFFILIATED`. You can't change the service affiliation after you create the CA. |

Response (`CreateCertificateAuthorityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateAuthorityArn` | string | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | If successful, the Amazon Resource Name (ARN) of the certificate authority (CA). This is of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. |

Errors: [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`InvalidPolicyException`](shapes-1.md#invalidpolicyexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateCertificateAuthorityAssociation`

- Associates an Amazon Web Services resource with a service-affiliated private certificate authority (CA), authorizing the affiliated Amazon Web Services service to use the CA to issue certificates for that resource. The association is identified by the private CA and the Amazon Resource Name (ARN) of the associated resource. This operation is idempotent; associating a resource that is already associated with the private CA succeeds.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.CreateCertificateAuthorityAssociation`
- CLI: `aws acm-pca create-certificate-authority-association`
- boto3: `create_certificate_authority_association` (client `acm-pca`)
- IAM actions: `acm-pca:CreateCertificateAuthorityAssociation`
- Idempotent

Request (`CreateCertificateAuthorityAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the service-affiliated private CA to associate the resource with. |
| `AssociatedResourceArn` | string | yes | length 5..256; pattern `^arn:[a-z0-9][a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:([0-9]{0,12}\|o-[a-z0-9]{10,32}):.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services resource to associate with the private CA. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateCertificateAuthorityAuditReport`

- Creates an audit report that lists every time that your CA private key is used to issue a certificate. The [IssueCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_IssueCertificate.html) and [RevokeCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_RevokeCertificate.html) actions use the private key.<br>To save the audit report to your designated Amazon S3 bucket, you must create a bucket policy that grants Amazon Web Services Private CA permission to access and write to it. For an example policy, see [Prepare an Amazon S3 bucket for audit reports](https://docs.aws.amazon.com/privateca/latest/userguide/PcaAuditReport.html#s3-access).<br>Amazon Web Services Private CA assets that are stored in Amazon S3 can be protected with encryption. For more information, see [Encrypting Your Audit Reports](https://docs.aws.amazon.com/privateca/latest/userguide/PcaAuditReport.html#audit-report-encryption).<br>Note:<br>You can generate a maximum of one report every 30 minutes.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.CreateCertificateAuthorityAuditReport`
- CLI: `aws acm-pca create-certificate-authority-audit-report`
- boto3: `create_certificate_authority_audit_report` (client `acm-pca`)
- IAM actions: `acm-pca:CreateCertificateAuthorityAuditReport`
- Idempotent

Request (`CreateCertificateAuthorityAuditReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the CA to be audited. This is of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. |
| `S3BucketName` | string | yes | length 3..63 | The name of the S3 bucket that will contain the audit report. |
| `AuditReportResponseFormat` | [AuditReportResponseFormat](shapes-1.md#auditreportresponseformat) | yes |  | The format in which to create the report. This can be either JSON or CSV. |

Response (`CreateCertificateAuthorityAuditReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuditReportId` | string | length 36..36; pattern `^[a-z0-9]{8}-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{12}$` | An alphanumeric string that contains a report identifier. |
| `S3Key` | string | length 0..1024 | The key that uniquely identifies the report file in your S3 bucket. |

Errors: [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`RequestInProgressException`](shapes-1.md#requestinprogressexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateCertificateAuthorityReplica`

- Creates a replica of an `ACTIVE` multi-Region private certificate authority (CA) in the Amazon Web Services Region that you specify. Call this operation in the Region of the primary CA. The replica has the same Amazon Resource Name (ARN) as the primary CA, except for the Region, and counts against the CA quota of its Region. If the Region already has a replica, the operation returns a `ConflictException`.<br>Amazon Web Services Private CA creates the replica in its Region with your credentials. To use this operation, you must also have the `acm-pca:CreateCertificateAuthority` permission in the replica Region, and the `acm-pca:TagCertificateAuthority` permission there if you tag the replica.<br>Amazon Web Services Private CA creates replicas asynchronously. To check the status of the replica, use the `ListCertificateAuthorityReplicas` operation.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.CreateCertificateAuthorityReplica`
- CLI: `aws acm-pca create-certificate-authority-replica`
- boto3: `create_certificate_authority_replica` (client `acm-pca`)
- IAM actions: `acm-pca:CreateCertificateAuthorityReplica`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `acm-pca:CreateCertificateAuthority`, `acm-pca:TagCertificateAuthority`
- Idempotent

Request (`CreateCertificateAuthorityReplicaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the primary CA to replicate. This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111` |
| `ReplicaRegion` | string | yes | length 1..64; pattern `^([a-z]+-){2,3}\d+$` | The Amazon Web Services Region in which to create the replica. Specify a Region other than the Region of the primary CA. If the Region is an opt-in Region, you must enable it for your account first. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | The key-value pairs to attach to the replica. You can attach up to 50 tags to a private CA. Amazon Web Services Private CA doesn't copy the tags of the primary CA to the replica. |
| `IdempotencyToken` | string | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive string that ensures the request completes no more than one time. If this token matches a previous request, Amazon Web Services Private CA returns the same replica instead of creating another one.<br>If you don't specify an idempotency token, the Amazon Web Services SDK generates one for you. |

Response (`CreateCertificateAuthorityReplicaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Replica` | [Replica](shapes-1.md#replica) |  | The replica that Amazon Web Services Private CA started to create. A new replica has the status `CREATING`. If you retry the request with the same idempotency token, Amazon Web Services Private CA returns the replica from the original request. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RequestInProgressException`](shapes-1.md#requestinprogressexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreatePermission`

- Grants one or more permissions on a private CA to the Certificate Manager (ACM) service principal (`acm.amazonaws.com`). These permissions allow ACM to issue and renew ACM certificates that reside in the same Amazon Web Services account as the CA.<br>You can list current permissions with the [ListPermissions](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListPermissions.html) action and revoke them with the [DeletePermission](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeletePermission.html) action.<br>About Permissions<br>- If the private CA and the certificates it issues reside in the same account, you can use `CreatePermission` to grant permissions for ACM to carry out automatic certificate renewals.<br>- For automatic certificate renewal to succeed, the ACM service principal needs permissions to create, retrieve, and list certificates.<br>- If the private CA and the ACM certificates reside in different accounts, then permissions cannot be used to enable automatic renewals. Instead, the ACM certificate owner must set up a resource-based policy to enable cross-account issuance and renewals. For more information, see [Using a Resource Based Policy with Amazon Web Services Private CA](https://docs.aws.amazon.com/privateca/latest/userguide/pca-rbp.html).
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.CreatePermission`
- CLI: `aws acm-pca create-permission`
- boto3: `create_permission` (client `acm-pca`)
- IAM actions: `acm-pca:CreatePermission`

Request (`CreatePermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the CA that grants the permissions. You can find the ARN by calling the [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html) action. This must have the following form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. |
| `Principal` | string | yes | length 0..128; pattern `^[^*]+$` | The Amazon Web Services service or identity that receives the permission. At this time, the only valid principal is `acm.amazonaws.com`. |
| `SourceAccount` | string | no | length 12..12; pattern `^[0-9]+$` | The ID of the calling account. |
| `Actions` | list<[ActionType](shapes-1.md#actiontype)> | yes | length 1..4 | The actions that the specified Amazon Web Services service principal can use. These include `IssueCertificate`, `GetCertificate`, and `ListPermissions`. |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PermissionAlreadyExistsException`](shapes-1.md#permissionalreadyexistsexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteCertificateAuthority`

- Deletes a private certificate authority (CA). You must provide the Amazon Resource Name (ARN) of the private CA that you want to delete. You can find the ARN by calling the [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html) action.<br>Note:<br>Deleting a CA will invalidate other CAs and certificates below it in your CA hierarchy.<br>Before you can delete a CA that you have created and activated, you must disable it. To do this, call the [UpdateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_UpdateCertificateAuthority.html) action and set the `Status` parameter to `DISABLED`.<br>Additionally, you can delete a CA if you are waiting for it to be created (that is, the status of the CA is `CREATING`). You can also delete it if the CA has been created but you haven't yet imported the signed certificate into Amazon Web Services Private CA (that is, the status of the CA is `PENDING_CERTIFICATE`).<br>When you successfully call [DeleteCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeleteCertificateAuthority.html), the CA's status changes to `DELETED`. However, the CA won't be permanently deleted until the restoration period has passed. By default, if you do not set the `PermanentDeletionTimeInDays` parameter, the CA remains restorable for 30 days. You can set the parameter from 7 to 30 days. The [DescribeCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DescribeCertificateAuthority.html) action returns the time remaining in the restoration window of a private CA in the `DELETED` state. To restore an eligible CA, call the [RestoreCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_RestoreCertificateAuthority.html) action.<br>Important:<br>A private CA can be deleted if it is in the `PENDING_CERTIFICATE`, `CREATING`, `EXPIRED`, `DISABLED`, or `FAILED` state. To delete a CA in the `ACTIVE` state, you must first disable it, or else the delete request results in an exception. If you are deleting a private CA in the `PENDING_CERTIFICATE` or `DISABLED` state, you can set the length of its restoration period to 7-30 days. The default is 30. During this time, the status is set to `DELETED` and the CA can be restored. A private CA deleted in the `CREATING` or `FAILED` state has no assigned restoration period and cannot be restored.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.DeleteCertificateAuthority`
- CLI: `aws acm-pca delete-certificate-authority`
- boto3: `delete_certificate_authority` (client `acm-pca`)
- IAM actions: `acm-pca:DeleteCertificateAuthority`

Request (`DeleteCertificateAuthorityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) that was returned when you called [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html). This must have the following form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. |
| `PermanentDeletionTimeInDays` | integer | no | range 7..30 | The number of days to make a CA restorable after it has been deleted. This can be anywhere from 7 to 30 days, with 30 being the default. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteCertificateAuthorityAssociation`

- Removes the association between an Amazon Web Services resource and a service-affiliated private certificate authority (CA). After the association is removed, the affiliated Amazon Web Services service can no longer use the CA to issue certificates for that resource. This operation is idempotent; removing an association that does not exist succeeds.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.DeleteCertificateAuthorityAssociation`
- CLI: `aws acm-pca delete-certificate-authority-association`
- boto3: `delete_certificate_authority_association` (client `acm-pca`)
- IAM actions: `acm-pca:DeleteCertificateAuthorityAssociation`
- Idempotent

Request (`DeleteCertificateAuthorityAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the service-affiliated private CA whose association you want to remove. |
| `AssociatedResourceArn` | string | yes | length 5..256; pattern `^arn:[a-z0-9][a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:([0-9]{0,12}\|o-[a-z0-9]{10,32}):.+$` | The Amazon Resource Name (ARN) of the associated Amazon Web Services resource to remove. |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeletePermission`

- Revokes permissions on a private CA granted to the Certificate Manager (ACM) service principal (acm.amazonaws.com).<br>These permissions allow ACM to issue and renew ACM certificates that reside in the same Amazon Web Services account as the CA. If you revoke these permissions, ACM will no longer renew the affected certificates automatically.<br>Permissions can be granted with the [CreatePermission](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreatePermission.html) action and listed with the [ListPermissions](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListPermissions.html) action.<br>About Permissions<br>- If the private CA and the certificates it issues reside in the same account, you can use `CreatePermission` to grant permissions for ACM to carry out automatic certificate renewals.<br>- For automatic certificate renewal to succeed, the ACM service principal needs permissions to create, retrieve, and list certificates.<br>- If the private CA and the ACM certificates reside in different accounts, then permissions cannot be used to enable automatic renewals. Instead, the ACM certificate owner must set up a resource-based policy to enable cross-account issuance and renewals. For more information, see [Using a Resource Based Policy with Amazon Web Services Private CA](https://docs.aws.amazon.com/privateca/latest/userguide/pca-rbp.html).
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.DeletePermission`
- CLI: `aws acm-pca delete-permission`
- boto3: `delete_permission` (client `acm-pca`)
- IAM actions: `acm-pca:DeletePermission`

Request (`DeletePermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Number (ARN) of the private CA that issued the permissions. You can find the CA's ARN by calling the [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html) action. This must have the following form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. |
| `Principal` | string | yes | length 0..128; pattern `^[^*]+$` | The Amazon Web Services service or identity that will have its CA permissions revoked. At this time, the only valid service principal is `acm.amazonaws.com` |
| `SourceAccount` | string | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account that calls this action. |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeletePolicy`

- Deletes the resource-based policy attached to a private CA. Deletion will remove any access that the policy has granted. If there is no policy attached to the private CA, this action will return successful.<br>If you delete a policy that was applied through Amazon Web Services Resource Access Manager (RAM), the CA will be removed from all shares in which it was included.<br>The Certificate Manager Service Linked Role that the policy supports is not affected when you delete the policy.<br>The current policy can be shown with [GetPolicy](https://docs.aws.amazon.com/privateca/latest/APIReference/API_GetPolicy.html) and updated with [PutPolicy](https://docs.aws.amazon.com/privateca/latest/APIReference/API_PutPolicy.html).<br>About Policies<br>- A policy grants access on a private CA to an Amazon Web Services customer account, to Amazon Web Services Organizations, or to an Amazon Web Services Organizations unit. Policies are under the control of a CA administrator. For more information, see [Using a Resource Based Policy with Amazon Web Services Private CA](https://docs.aws.amazon.com/privateca/latest/userguide/pca-rbp.html).<br>- A policy permits a user of Certificate Manager (ACM) to issue ACM certificates signed by a CA in another account.<br>- For ACM to manage automatic renewal of these certificates, the ACM user must configure a Service Linked Role (SLR). The SLR allows the ACM service to assume the identity of the user, subject to confirmation against the Amazon Web Services Private CA policy. For more information, see [Using a Service Linked Role with ACM](https://docs.aws.amazon.com/acm/latest/userguide/acm-slr.html).<br>- Updates made in Amazon Web Services Resource Manager (RAM) are reflected in policies. For more information, see [Attach a Policy for Cross-Account Access](https://docs.aws.amazon.com/privateca/latest/userguide/pca-ram.html).
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.DeletePolicy`
- CLI: `aws acm-pca delete-policy`
- boto3: `delete_policy` (client `acm-pca`)
- IAM actions: `acm-pca:DeletePolicy`

Request (`DeletePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Number (ARN) of the private CA that will have its policy deleted. You can find the CA's ARN by calling the [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html) action. The ARN value must have the form `arn:aws:acm-pca:region:account:certificate-authority/01234567-89ab-cdef-0123-0123456789ab`. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LockoutPreventedException`](shapes-1.md#lockoutpreventedexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeCertificateAuthority`

- Lists information about your private certificate authority (CA) or one that has been shared with you. You specify the private CA on input by its ARN (Amazon Resource Name). The output contains the status of your CA. This can be any of the following:<br>- `CREATING` - Amazon Web Services Private CA is creating your private certificate authority.<br>- `PENDING_CERTIFICATE` - The certificate is pending. You must use your Amazon Web Services Private CA-hosted or on-premises root or subordinate CA to sign your private CA CSR and then import it into Amazon Web Services Private CA.<br>- `ACTIVE` - Your private CA is active.<br>- `DISABLED` - Your private CA has been disabled.<br>- `EXPIRED` - Your private CA certificate has expired.<br>- `FAILED` - Your private CA has failed. Your CA can fail because of problems such a network outage or back-end Amazon Web Services failure or other errors. A failed CA can never return to the pending state. You must create a new CA.<br>- `DELETED` - Your private CA is within the restoration period, after which it is permanently deleted. The length of time remaining in the CA's restoration period is also included in this action's output.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.DescribeCertificateAuthority`
- CLI: `aws acm-pca describe-certificate-authority`
- boto3: `describe_certificate_authority` (client `acm-pca`)
- IAM actions: `acm-pca:DescribeCertificateAuthority`

Request (`DescribeCertificateAuthorityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) that was returned when you called [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html). This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. |

Response (`DescribeCertificateAuthorityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateAuthority` | [CertificateAuthority](shapes-1.md#certificateauthority) |  | A [CertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CertificateAuthority.html) structure that contains information about your private CA. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeCertificateAuthorityAuditReport`

- Lists information about a specific audit report created by calling the [CreateCertificateAuthorityAuditReport](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthorityAuditReport.html) action. Audit information is created every time the certificate authority (CA) private key is used. The private key is used when you call the [IssueCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_IssueCertificate.html) action or the [RevokeCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_RevokeCertificate.html) action.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.DescribeCertificateAuthorityAuditReport`
- CLI: `aws acm-pca describe-certificate-authority-audit-report`
- boto3: `describe_certificate_authority_audit_report` (client `acm-pca`)
- IAM actions: `acm-pca:DescribeCertificateAuthorityAuditReport`

Request (`DescribeCertificateAuthorityAuditReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the private CA. This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. |
| `AuditReportId` | string | yes | length 36..36; pattern `^[a-z0-9]{8}-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{12}$` | The report ID returned by calling the [CreateCertificateAuthorityAuditReport](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthorityAuditReport.html) action. |

Response (`DescribeCertificateAuthorityAuditReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuditReportStatus` | [AuditReportStatus](shapes-1.md#auditreportstatus) |  | Specifies whether report creation is in progress, has succeeded, or has failed. |
| `S3BucketName` | string | length 3..63 | Name of the S3 bucket that contains the report. |
| `S3Key` | string | length 0..1024 | S3 key that uniquely identifies the report file in your S3 bucket. |
| `CreatedAt` | timestamp |  | The date and time at which the report was created. |

Errors: [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCertificate`

- Retrieves a certificate from your private CA or one that has been shared with you. The ARN of the certificate is returned when you call the [IssueCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_IssueCertificate.html) action. You must specify both the ARN of your private CA and the ARN of the issued certificate when calling the GetCertificate action. You can retrieve the certificate if it is in the ISSUED, EXPIRED, or REVOKED state. You can call the [CreateCertificateAuthorityAuditReport](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthorityAuditReport.html) action to create a report that contains information about all of the certificates issued and revoked by your private CA.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.GetCertificate`
- CLI: `aws acm-pca get-certificate`
- boto3: `get_certificate` (client `acm-pca`)
- IAM actions: `acm-pca:GetCertificate`

Request (`GetCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) that was returned when you called [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html). This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. |
| `CertificateArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the issued certificate. The ARN contains the certificate serial number and must be in the following form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012/certificate/286535153982981100925020015808220737245` |

Response (`GetCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | string |  | The base64 PEM-encoded certificate specified by the `CertificateArn` parameter. |
| `CertificateChain` | string |  | The base64 PEM-encoded certificate chain that chains up to the root CA certificate that you used to sign your private CA certificate. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`RequestInProgressException`](shapes-1.md#requestinprogressexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCertificateAuthorityCertificate`

- Retrieves the certificate and certificate chain for your private certificate authority (CA) or one that has been shared with you. Both the certificate and the chain are base64 PEM-encoded. The chain does not include the CA certificate. Each certificate in the chain signs the one before it.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.GetCertificateAuthorityCertificate`
- CLI: `aws acm-pca get-certificate-authority-certificate`
- boto3: `get_certificate_authority_certificate` (client `acm-pca`)
- IAM actions: `acm-pca:GetCertificateAuthorityCertificate`

Request (`GetCertificateAuthorityCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of your private CA. This is of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012`. |

Response (`GetCertificateAuthorityCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | string |  | Base64-encoded certificate authority (CA) certificate. |
| `CertificateChain` | string |  | Base64-encoded certificate chain that includes any intermediate certificates and chains up to root certificate that you used to sign your private CA certificate. The chain does not include your private CA certificate. If this is a root CA, the value will be null. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCertificateAuthorityCsr`

- Retrieves the certificate signing request (CSR) for your private certificate authority (CA). The CSR is created when you call the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action. Sign the CSR with your Amazon Web Services Private CA-hosted or on-premises root or subordinate CA. Then import the signed certificate back into Amazon Web Services Private CA by calling the [ImportCertificateAuthorityCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ImportCertificateAuthorityCertificate.html) action. The CSR is returned as a base64 PEM-encoded string.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.GetCertificateAuthorityCsr`
- CLI: `aws acm-pca get-certificate-authority-csr`
- boto3: `get_certificate_authority_csr` (client `acm-pca`)
- IAM actions: `acm-pca:GetCertificateAuthorityCsr`

Request (`GetCertificateAuthorityCsrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) that was returned when you called the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action. This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |

Response (`GetCertificateAuthorityCsrResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Csr` | string |  | The base64 PEM-encoded certificate signing request (CSR) for your private CA certificate. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`RequestInProgressException`](shapes-1.md#requestinprogressexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetPolicy`

- Retrieves the resource-based policy attached to a private CA. If either the private CA resource or the policy cannot be found, this action returns a `ResourceNotFoundException`.<br>The policy can be attached or updated with [PutPolicy](https://docs.aws.amazon.com/privateca/latest/APIReference/API_PutPolicy.html) and removed with [DeletePolicy](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeletePolicy.html).<br>About Policies<br>- A policy grants access on a private CA to an Amazon Web Services customer account, to Amazon Web Services Organizations, or to an Amazon Web Services Organizations unit. Policies are under the control of a CA administrator. For more information, see [Using a Resource Based Policy with Amazon Web Services Private CA](https://docs.aws.amazon.com/privateca/latest/userguide/pca-rbp.html).<br>- A policy permits a user of Certificate Manager (ACM) to issue ACM certificates signed by a CA in another account.<br>- For ACM to manage automatic renewal of these certificates, the ACM user must configure a Service Linked Role (SLR). The SLR allows the ACM service to assume the identity of the user, subject to confirmation against the Amazon Web Services Private CA policy. For more information, see [Using a Service Linked Role with ACM](https://docs.aws.amazon.com/acm/latest/userguide/acm-slr.html).<br>- Updates made in Amazon Web Services Resource Manager (RAM) are reflected in policies. For more information, see [Attach a Policy for Cross-Account Access](https://docs.aws.amazon.com/privateca/latest/userguide/pca-ram.html).
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.GetPolicy`
- CLI: `aws acm-pca get-policy`
- boto3: `get_policy` (client `acm-pca`)
- IAM actions: `acm-pca:GetPolicy`

Request (`GetPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Number (ARN) of the private CA that will have its policy retrieved. You can find the CA's ARN by calling the ListCertificateAuthorities action. |

Response (`GetPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | string | length 1..81920; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The policy attached to the private CA as a JSON document. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ImportCertificateAuthorityCertificate`

- Imports a signed private CA certificate into Amazon Web Services Private CA. This action is used when you are using a chain of trust whose root is located outside Amazon Web Services Private CA. Before you can call this action, the following preparations must in place:<br>- In Amazon Web Services Private CA, call the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action to create the private CA that you plan to back with the imported certificate.<br>- Call the [GetCertificateAuthorityCsr](https://docs.aws.amazon.com/privateca/latest/APIReference/API_GetCertificateAuthorityCsr.html) action to generate a certificate signing request (CSR).<br>- Sign the CSR using a root or intermediate CA hosted by either an on-premises PKI hierarchy or by a commercial CA.<br>- Create a certificate chain and copy the signed certificate and the certificate chain to your working directory.<br>Amazon Web Services Private CA supports three scenarios for installing a CA certificate:<br>- Installing a certificate for a root CA hosted by Amazon Web Services Private CA.<br>- Installing a subordinate CA certificate whose parent authority is hosted by Amazon Web Services Private CA.<br>- Installing a subordinate CA certificate whose parent authority is externally hosted.<br>The following additional requirements apply when you import a CA certificate.<br>- Only a self-signed certificate can be imported as a root CA.<br>- A self-signed certificate cannot be imported as a subordinate CA.<br>- Your certificate chain must not include the private CA certificate that you are importing.<br>- Your root CA must be the last certificate in your chain. The subordinate certificate, if any, that your root CA signed must be next to last. The subordinate certificate signed by the preceding subordinate CA must come next, and so on until your chain is built.<br>- The chain must be PEM-encoded.<br>- The maximum allowed size of a certificate is 32 KB.<br>- The maximum allowed size of a certificate chain is 2 MB.<br>Enforcement of Critical Constraints<br>Amazon Web Services Private CA allows the following extensions to be marked critical in the imported CA certificate or chain.<br>- Authority key identifier<br>- Basic constraints (must be marked critical)<br>- Certificate policies<br>- Extended key usage<br>- Inhibit anyPolicy<br>- Issuer alternative name<br>- Key usage<br>- Name constraints<br>- Policy mappings<br>- Subject alternative name<br>- Subject directory attributes<br>- Subject key identifier<br>- Subject information access<br>Amazon Web Services Private CA rejects the following extensions when they are marked critical in an imported CA certificate or chain.<br>- Authority information access<br>- CRL distribution points<br>- Freshest CRL<br>- Policy constraints<br>Amazon Web Services Private Certificate Authority will also reject any other extension marked as critical not contained on the preceding list of allowed extensions.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.ImportCertificateAuthorityCertificate`
- CLI: `aws acm-pca import-certificate-authority-certificate`
- boto3: `import_certificate_authority_certificate` (client `acm-pca`)
- IAM actions: `acm-pca:ImportCertificateAuthorityCertificate`

Request (`ImportCertificateAuthorityCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) that was returned when you called [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html). This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |
| `Certificate` | blob | yes | length 1..32768 | The PEM-encoded certificate for a private CA. This may be a self-signed certificate in the case of a root CA, or it may be signed by another CA that you control. |
| `CertificateChain` | blob | no | length 0..2097152 | A PEM-encoded file that contains all of your certificates, other than the certificate you're importing, chaining up to your root CA. Your Amazon Web Services Private CA-hosted or on-premises root certificate is the last in the chain, and each certificate in the chain signs the one preceding.<br>This parameter must be supplied when you import a subordinate CA. When you import a root CA, there is no chain. |

Response: none

Errors: [`CertificateMismatchException`](shapes-1.md#certificatemismatchexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`MalformedCertificateException`](shapes-1.md#malformedcertificateexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`RequestInProgressException`](shapes-1.md#requestinprogressexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `IssueCertificate`

- Uses your private certificate authority (CA), or one that has been shared with you, to issue a client certificate. This action returns the Amazon Resource Name (ARN) of the certificate. You can retrieve the certificate by calling the [GetCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_GetCertificate.html) action and specifying the ARN.<br>Note:<br>You cannot use the ACM ListCertificateAuthorities action to retrieve the ARNs of the certificates that you issue by using Amazon Web Services Private CA.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.IssueCertificate`
- CLI: `aws acm-pca issue-certificate`
- boto3: `issue_certificate` (client `acm-pca`)
- IAM actions: `acm-pca:GetCertificate`, `acm-pca:IssueCertificate`
- Idempotent

Request (`IssueCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiPassthrough` | [ApiPassthrough](shapes-1.md#apipassthrough) | no |  | Specifies X.509 certificate information to be included in the issued certificate. An `APIPassthrough` or `APICSRPassthrough` template variant must be selected, or else this parameter is ignored. For more information about using these templates, see [Understanding Certificate Templates](https://docs.aws.amazon.com/privateca/latest/userguide/UsingTemplates.html).<br>If conflicting or duplicate certificate information is supplied during certificate issuance, Amazon Web Services Private CA applies [order of operation rules](https://docs.aws.amazon.com/privateca/latest/userguide/UsingTemplates.html#template-order-of-operations) to determine what information is used. |
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) that was returned when you called [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html). This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |
| `Csr` | blob | yes | length 1..32768 | The certificate signing request (CSR) for the certificate you want to issue. As an example, you can use the following OpenSSL command to create the CSR and a 2048 bit RSA private key.<br>`openssl req -new -newkey rsa:2048 -days 365 -keyout private/test_cert_priv_key.pem -out csr/test_cert_.csr`<br>If you have a configuration file, you can then use the following OpenSSL command. The `usr_cert` block in the configuration file contains your X509 version 3 extensions.<br>`openssl req -new -config openssl_rsa.cnf -extensions usr_cert -newkey rsa:2048 -days 365 -keyout private/test_cert_priv_key.pem -out csr/test_cert_.csr`<br>Note: A CSR must provide either a subject name or a subject alternative name or the request will be rejected. |
| `SigningAlgorithm` | [SigningAlgorithm](shapes-1.md#signingalgorithm) | yes |  | The name of the algorithm that will be used to sign the certificate to be issued.<br>This parameter should not be confused with the `SigningAlgorithm` parameter used to sign a CSR in the `CreateCertificateAuthority` action.<br>Note:<br>The specified signing algorithm family (RSA or ECDSA) must match the algorithm family of the CA's secret key. |
| `TemplateArn` | string | no | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | Specifies a custom configuration template to use when issuing a certificate. If this parameter is not provided, Amazon Web Services Private CA defaults to the `EndEntityCertificate/V1` template. For CA certificates, you should choose the shortest path length that meets your needs. The path length is indicated by the PathLenN portion of the ARN, where N is the [CA depth](https://docs.aws.amazon.com/privateca/latest/userguide/PcaTerms.html#terms-cadepth).<br>Note: The CA depth configured on a subordinate CA certificate must not exceed the limit set by its parents in the CA hierarchy.<br>For a list of `TemplateArn` values supported by Amazon Web Services Private CA, see [Understanding Certificate Templates](https://docs.aws.amazon.com/privateca/latest/userguide/UsingTemplates.html). |
| `Validity` | [Validity](shapes-1.md#validity) | yes |  | Information describing the end of the validity period of the certificate. This parameter sets the “Not After” date for the certificate.<br>Certificate validity is the period of time during which a certificate is valid. Validity can be expressed as an explicit date and time when the certificate expires, or as a span of time after issuance, stated in days, months, or years. For more information, see [Validity](https://datatracker.ietf.org/doc/html/rfc5280#section-4.1.2.5) in RFC 5280.<br>This value is unaffected when `ValidityNotBefore` is also specified. For example, if `Validity` is set to 20 days in the future, the certificate will expire 20 days from issuance time regardless of the `ValidityNotBefore` value.<br>The end of the validity period configured on a certificate must not exceed the limit set on its parents in the CA hierarchy. |
| `ValidityNotBefore` | [Validity](shapes-1.md#validity) | no |  | Information describing the start of the validity period of the certificate. This parameter sets the “Not Before" date for the certificate.<br>By default, when issuing a certificate, Amazon Web Services Private CA sets the "Not Before" date to the issuance time minus 60 minutes. This compensates for clock inconsistencies across computer systems. The `ValidityNotBefore` parameter can be used to customize the “Not Before” value.<br>Unlike the `Validity` parameter, the `ValidityNotBefore` parameter is optional.<br>The `ValidityNotBefore` value is expressed as an explicit date and time, using the `Validity` type value `ABSOLUTE`. For more information, see [Validity](https://docs.aws.amazon.com/privateca/latest/APIReference/API_Validity.html) in this API reference and [Validity](https://datatracker.ietf.org/doc/html/rfc5280#section-4.1.2.5) in RFC 5280. |
| `IdempotencyToken` | string | no | length 1..36; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | Alphanumeric string that can be used to distinguish between calls to the IssueCertificate action. Idempotency tokens for IssueCertificate time out after five minutes. Therefore, if you call IssueCertificate multiple times with the same idempotency token within five minutes, Amazon Web Services Private CA recognizes that you are requesting only one certificate and will issue only one. If you change the idempotency token for each call, Amazon Web Services Private CA recognizes that you are requesting multiple certificates. |
| `ReturnValues` | [IssueCertificateReturnValue](shapes-1.md#issuecertificatereturnvalue) | no |  | Specifies what the response contains. With `ARN`, the default, the response contains only the ARN of the issued certificate. With `CERTIFICATE`, the response also contains the issued certificate and its certificate chain. To use `CERTIFICATE`, you must have the `acm-pca:GetCertificate` permission on the private CA. |

Response (`IssueCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateArn` | string | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the issued certificate and the certificate serial number. This is of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012/certificate/286535153982981100925020015808220737245` |
| `Certificate` | string |  | The base64 PEM-encoded issued certificate. This field is present only when the `ReturnValues` parameter is `CERTIFICATE`. |
| `CertificateChain` | string |  | The base64 PEM-encoded certificate chain that chains up to the root CA certificate. This field is present only when the `ReturnValues` parameter is `CERTIFICATE`. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedCSRException`](shapes-1.md#malformedcsrexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`RequestInProgressException`](shapes-1.md#requestinprogressexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListCertificateAuthorities`

- Lists the private certificate authorities that you created by using the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.ListCertificateAuthorities`
- CLI: `aws acm-pca list-certificate-authorities`
- boto3: `list_certificate_authorities` (client `acm-pca`)
- IAM actions: `acm-pca:ListCertificateAuthorities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CertificateAuthorities`, pageSize `MaxResults`

Request (`ListCertificateAuthoritiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | Use this parameter when paginating results to specify the maximum number of items to return in the response on each page. If additional items exist beyond the number you specify, the `NextToken` element is sent in the response. Use this `NextToken` value in a subsequent request to retrieve additional items.<br>Although the maximum value is 1000, the action only returns a maximum of 100 items. |
| `NextToken` | string | no | length 1..43739 | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |
| `ResourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | no |  | Use this parameter to filter the returned set of certificate authorities based on their owner. The default is SELF. |

Response (`ListCertificateAuthoritiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..43739 | When the list is truncated, this value is present and should be used for the `NextToken` parameter in a subsequent pagination request. |
| `CertificateAuthorities` | list<[CertificateAuthority](shapes-1.md#certificateauthority)> |  | Summary information about each certificate authority you have created. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListCertificateAuthorityAssociations`

- Lists the resource associations for a service-affiliated private certificate authority (CA). Each entry pairs the private CA with an associated Amazon Web Services resource. The results can be paginated.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.ListCertificateAuthorityAssociations`
- CLI: `aws acm-pca list-certificate-authority-associations`
- boto3: `list_certificate_authority_associations` (client `acm-pca`)
- IAM actions: `acm-pca:ListCertificateAuthorityAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Associations`, pageSize `MaxResults`
- Read-only

Request (`ListCertificateAuthorityAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | Use this parameter when paginating results to specify the maximum number of associations to return in the response on each page. If additional associations exist beyond the number you specify, the `NextToken` element is sent in the response. Use this `NextToken` value in a subsequent request to retrieve additional associations. |
| `NextToken` | string | no | length 1..43739 | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the service-affiliated private CA whose associations you want to list. |

Response (`ListCertificateAuthorityAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..43739 | When the list is truncated, this value is present and should be used for the `NextToken` parameter in a subsequent pagination request. |
| `Associations` | list<[Association](shapes-1.md#association)> |  | Summary information about each Amazon Web Services resource associated with the private CA. |
| `ServiceAffiliation` | [ServiceAffiliation](shapes-1.md#serviceaffiliation) |  | Service-affiliation details for the CA whose associations are listed. Present only when the CA is service-affiliated. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListCertificateAuthorityReplicas`

- Lists the replicas of a multi-Region private certificate authority (CA). Call this operation in the Region of the primary CA, and specify the ARN of the primary CA. The response does not include deleted replicas. We recommend using pagination to ensure that the operation returns quickly and successfully. To retrieve additional replicas, use the `NextToken` value from the response in a subsequent request.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.ListCertificateAuthorityReplicas`
- CLI: `aws acm-pca list-certificate-authority-replicas`
- boto3: `list_certificate_authority_replicas` (client `acm-pca`)
- IAM actions: `acm-pca:ListCertificateAuthorityReplicas`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Replicas`, pageSize `MaxResults`
- Read-only

Request (`ListCertificateAuthorityReplicasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of replicas to return on each page. If more replicas exist, the response includes a `NextToken` value that you can use in a subsequent request to retrieve them. |
| `NextToken` | string | no | length 1..43739 | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the primary CA whose replicas you want to list. This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111` |

Response (`ListCertificateAuthorityReplicasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..43739 | When the list is truncated, the response includes this value. To retrieve the next page, pass it as the `NextToken` parameter in a subsequent request. |
| `Replicas` | list<[Replica](shapes-1.md#replica)> |  | Summary information about each replica of the primary CA. |

Errors: [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListPermissions`

- List all permissions on a private CA, if any, granted to the Certificate Manager (ACM) service principal (acm.amazonaws.com).<br>These permissions allow ACM to issue and renew ACM certificates that reside in the same Amazon Web Services account as the CA.<br>Permissions can be granted with the [CreatePermission](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreatePermission.html) action and revoked with the [DeletePermission](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeletePermission.html) action.<br>About Permissions<br>- If the private CA and the certificates it issues reside in the same account, you can use `CreatePermission` to grant permissions for ACM to carry out automatic certificate renewals.<br>- For automatic certificate renewal to succeed, the ACM service principal needs permissions to create, retrieve, and list certificates.<br>- If the private CA and the ACM certificates reside in different accounts, then permissions cannot be used to enable automatic renewals. Instead, the ACM certificate owner must set up a resource-based policy to enable cross-account issuance and renewals. For more information, see [Using a Resource Based Policy with Amazon Web Services Private CA](https://docs.aws.amazon.com/privateca/latest/userguide/pca-rbp.html).
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.ListPermissions`
- CLI: `aws acm-pca list-permissions`
- boto3: `list_permissions` (client `acm-pca`)
- IAM actions: `acm-pca:ListPermissions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Permissions`, pageSize `MaxResults`

Request (`ListPermissionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | When paginating results, use this parameter to specify the maximum number of items to return in the response. If additional items exist beyond the number you specify, the NextToken element is sent in the response. Use this NextToken value in a subsequent request to retrieve additional items. |
| `NextToken` | string | no | length 1..43739 | When paginating results, use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of NextToken from the response you just received. |
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Number (ARN) of the private CA to inspect. You can find the ARN by calling the [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html) action. This must be of the form: `arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` You can get a private CA's ARN by running the [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html) action. |

Response (`ListPermissionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..43739 | When the list is truncated, this value is present and should be used for the NextToken parameter in a subsequent pagination request. |
| `Permissions` | list<[Permission](shapes-1.md#permission)> | length 0.. | Summary information about each permission assigned by the specified private CA, including the action enabled, the policy provided, and the time of creation. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTags`

- Lists the tags, if any, that are associated with your private CA or one that has been shared with you. Tags are labels that you can use to identify and organize your CAs. Each tag consists of a key and an optional value. Call the [TagCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_TagCertificateAuthority.html) action to add one or more tags to your CA. Call the [UntagCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_UntagCertificateAuthority.html) action to remove tags.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.ListTags`
- CLI: `aws acm-pca list-tags`
- boto3: `list_tags` (client `acm-pca`)
- IAM actions: `acm-pca:ListTags`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `MaxResults`

Request (`ListTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | Use this parameter when paginating results to specify the maximum number of items to return in the response. If additional items exist beyond the number you specify, the NextToken element is sent in the response. Use this NextToken value in a subsequent request to retrieve additional items. |
| `NextToken` | string | no | length 1..43739 | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of NextToken from the response you just received. |
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) that was returned when you called the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action. This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |

Response (`ListTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..43739 | When the list is truncated, this value is present and should be used for the NextToken parameter in a subsequent pagination request. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 1..50 | The tags associated with your private CA. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutPolicy`

- Attaches a resource-based policy to a private CA.<br>A policy can also be applied by sharing a private CA through Amazon Web Services Resource Access Manager (RAM). For more information, see [Attach a Policy for Cross-Account Access](https://docs.aws.amazon.com/privateca/latest/userguide/pca-ram.html).<br>The policy can be displayed with [GetPolicy](https://docs.aws.amazon.com/privateca/latest/APIReference/API_GetPolicy.html) and removed with [DeletePolicy](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeletePolicy.html).<br>About Policies<br>- A policy grants access on a private CA to an Amazon Web Services customer account, to Amazon Web Services Organizations, or to an Amazon Web Services Organizations unit. Policies are under the control of a CA administrator. For more information, see [Using a Resource Based Policy with Amazon Web Services Private CA](https://docs.aws.amazon.com/privateca/latest/userguide/pca-rbp.html).<br>- A policy permits a user of Certificate Manager (ACM) to issue ACM certificates signed by a CA in another account.<br>- For ACM to manage automatic renewal of these certificates, the ACM user must configure a Service Linked Role (SLR). The SLR allows the ACM service to assume the identity of the user, subject to confirmation against the Amazon Web Services Private CA policy. For more information, see [Using a Service Linked Role with ACM](https://docs.aws.amazon.com/acm/latest/userguide/acm-slr.html).<br>- Updates made in Amazon Web Services Resource Manager (RAM) are reflected in policies. For more information, see [Attach a Policy for Cross-Account Access](https://docs.aws.amazon.com/privateca/latest/userguide/pca-ram.html).
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.PutPolicy`
- CLI: `aws acm-pca put-policy`
- boto3: `put_policy` (client `acm-pca`)
- IAM actions: `acm-pca:PutPolicy`

Request (`PutPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Number (ARN) of the private CA to associate with the policy. The ARN of the CA can be found by calling the [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html) action. |
| `Policy` | string | yes | length 1..81920; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The JSON-formatted IAM policy to attach to the specified private CA resource. If this policy does not contain all required statements or if it includes any statement that is not allowed, the `PutPolicy` action returns an `InvalidPolicyException`. For information about IAM policy and statement structure, see [Overview of JSON Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#access_policies-json). |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidPolicyException`](shapes-1.md#invalidpolicyexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LockoutPreventedException`](shapes-1.md#lockoutpreventedexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RestoreCertificateAuthority`

- Restores a certificate authority (CA) that is in the `DELETED` state. You can restore a CA during the period that you defined in the PermanentDeletionTimeInDays parameter of the [DeleteCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeleteCertificateAuthority.html) action. Currently, you can specify 7 to 30 days. If you did not specify a PermanentDeletionTimeInDays value, by default you can restore the CA at any time in a 30 day period. You can check the time remaining in the restoration period of a private CA in the `DELETED` state by calling the [DescribeCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DescribeCertificateAuthority.html) or [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html) actions. The status of a restored CA is set to its pre-deletion status when the RestoreCertificateAuthority action returns. To change its status to `ACTIVE`, call the [UpdateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_UpdateCertificateAuthority.html) action. If the private CA was in the `PENDING_CERTIFICATE` state at deletion, you must use the [ImportCertificateAuthorityCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ImportCertificateAuthorityCertificate.html) action to import a certificate authority into the private CA before it can be activated. You cannot restore a CA after the restoration period has ended.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.RestoreCertificateAuthority`
- CLI: `aws acm-pca restore-certificate-authority`
- boto3: `restore_certificate_authority` (client `acm-pca`)
- IAM actions: `acm-pca:RestoreCertificateAuthority`

Request (`RestoreCertificateAuthorityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) that was returned when you called the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action. This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RevokeCertificate`

- Revokes a certificate that was issued inside Amazon Web Services Private CA. If you enable a certificate revocation list (CRL) when you create or update your private CA, information about the revoked certificates will be included in the CRL. Amazon Web Services Private CA writes the CRL to an S3 bucket that you specify. A CRL is typically updated approximately 30 minutes after a certificate is revoked. If for any reason the CRL update fails, Amazon Web Services Private CA attempts makes further attempts every 15 minutes. With Amazon CloudWatch, you can create alarms for the metrics `CRLGenerated` and `MisconfiguredCRLBucket`. For more information, see [Supported CloudWatch Metrics](https://docs.aws.amazon.com/privateca/latest/userguide/PcaCloudWatch.html).<br>Note:<br>Both Amazon Web Services Private CA and the IAM principal must have permission to write to the S3 bucket that you specify. If the IAM principal making the call does not have permission to write to the bucket, then an exception is thrown. For more information, see [Access policies for CRLs in Amazon S3](https://docs.aws.amazon.com/privateca/latest/userguide/crl-planning.html#s3-policies).<br>Amazon Web Services Private CA also writes revocation information to the audit report. For more information, see [CreateCertificateAuthorityAuditReport](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthorityAuditReport.html).<br>Note:<br>You cannot revoke a root CA self-signed certificate.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.RevokeCertificate`
- CLI: `aws acm-pca revoke-certificate`
- boto3: `revoke_certificate` (client `acm-pca`)
- IAM actions: `acm-pca:RevokeCertificate`

Request (`RevokeCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | Amazon Resource Name (ARN) of the private CA that issued the certificate to be revoked. This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |
| `CertificateSerial` | string | yes | length 0..128 | Serial number of the certificate to be revoked. This must be in hexadecimal format. You can retrieve the serial number by calling [GetCertificate](https://docs.aws.amazon.com/privateca/latest/APIReference/API_GetCertificate.html) with the Amazon Resource Name (ARN) of the certificate you want and the ARN of your private CA. The GetCertificate action retrieves the certificate in the PEM format. You can use the following OpenSSL command to list the certificate in text format and copy the hexadecimal serial number.<br>`openssl x509 -in file_path -text -noout`<br>You can also copy the serial number from the console or use the [DescribeCertificate](https://docs.aws.amazon.com/acm/latest/APIReference/API_DescribeCertificate.html) action in the Certificate Manager API Reference. |
| `RevocationReason` | [RevocationReason](shapes-1.md#revocationreason) | yes |  | Specifies why you revoked the certificate. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RequestAlreadyProcessedException`](shapes-1.md#requestalreadyprocessedexception), [`RequestFailedException`](shapes-1.md#requestfailedexception), [`RequestInProgressException`](shapes-1.md#requestinprogressexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagCertificateAuthority`

- Adds one or more tags to your private CA. Tags are labels that you can use to identify and organize your Amazon Web Services resources. Each tag consists of a key and an optional value. You specify the private CA on input by its Amazon Resource Name (ARN). You specify the tag by using a key-value pair. You can apply a tag to just one private CA if you want to identify a specific characteristic of that CA, or you can apply the same tag to multiple private CAs if you want to filter for a common relationship among those CAs. To remove one or more tags, use the [UntagCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_UntagCertificateAuthority.html) action. Call the [ListTags](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListTags.html) action to see what tags are associated with your CA.<br>Note:<br>To attach tags to a private CA during the creation procedure, a CA administrator must first associate an inline IAM policy with the `CreateCertificateAuthority` action and explicitly allow tagging. For more information, see [Attaching tags to a CA at the time of creation](https://docs.aws.amazon.com/privateca/latest/userguide/auth-InlinePolicies.html#policy-tag-ca).
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.TagCertificateAuthority`
- CLI: `aws acm-pca tag-certificate-authority`
- boto3: `tag_certificate_authority` (client `acm-pca`)
- IAM actions: `acm-pca:TagCertificateAuthority`

Request (`TagCertificateAuthorityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) that was returned when you called [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html). This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1..50 | List of tags to be associated with the CA. |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagCertificateAuthority`

- Remove one or more tags from your private CA. A tag consists of a key-value pair. If you do not specify the value portion of the tag when calling this action, the tag will be removed regardless of value. If you specify a value, the tag is removed only if it is associated with the specified value. To add tags to a private CA, use the [TagCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_TagCertificateAuthority.html). Call the [ListTags](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListTags.html) action to see what tags are associated with your CA.
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.UntagCertificateAuthority`
- CLI: `aws acm-pca untag-certificate-authority`
- boto3: `untag_certificate_authority` (client `acm-pca`)
- IAM actions: `acm-pca:UntagCertificateAuthority`

Request (`UntagCertificateAuthorityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) that was returned when you called [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html). This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1..50 | List of tags to be removed from the CA. |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateCertificateAuthority`

- Updates the status or configuration of a private certificate authority (CA). Your private CA must be in the `ACTIVE` or `DISABLED` state before you can update it. You can disable a private CA that is in the `ACTIVE` state or make a CA that is in the `DISABLED` state active again.<br>Note:<br>Both Amazon Web Services Private CA and the IAM principal must have permission to write to the S3 bucket that you specify. If the IAM principal making the call does not have permission to write to the bucket, then an exception is thrown. For more information, see [Access policies for CRLs in Amazon S3](https://docs.aws.amazon.com/privateca/latest/userguide/crl-planning.html#s3-policies).
- HTTP: `POST /` with `X-Amz-Target: ACMPrivateCA.UpdateCertificateAuthority`
- CLI: `aws acm-pca update-certificate-authority`
- boto3: `update_certificate_authority` (client `acm-pca`)
- IAM actions: `acm-pca:UpdateCertificateAuthority`

Request (`UpdateCertificateAuthorityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | Amazon Resource Name (ARN) of the private CA that issued the certificate to be revoked. This must be of the form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |
| `RevocationConfiguration` | [RevocationConfiguration](shapes-1.md#revocationconfiguration) | no |  | Contains information to enable support for Online Certificate Status Protocol (OCSP), certificate revocation list (CRL), both protocols, or neither. If you don't supply this parameter, existing capibilites remain unchanged. For more information, see the [OcspConfiguration](https://docs.aws.amazon.com/privateca/latest/APIReference/API_OcspConfiguration.html) and [CrlConfiguration](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CrlConfiguration.html) types.<br>The following requirements apply to revocation configurations.<br>- A configuration disabling CRLs or OCSP must contain only the `Enabled=False` parameter, and will fail if other parameters such as `CustomCname` or `ExpirationInDays` are included.<br>- In a CRL configuration, the `S3BucketName` parameter must conform to [Amazon S3 bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html).<br>- A configuration containing a custom Canonical Name (CNAME) parameter for CRLs or OCSP must conform to [RFC2396](https://www.ietf.org/rfc/rfc2396.txt) restrictions on the use of special characters in a CNAME.<br>- In a CRL or OCSP configuration, the value of a CNAME parameter must not include a protocol prefix such as "http://" or "https://".<br>Important:<br>If you update the `S3BucketName` of [CrlConfiguration](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CrlConfiguration.html), you can break revocation for existing certificates. In other words, if you call [UpdateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_UpdateCertificateAuthority.html) to update the CRL configuration's S3 bucket name, Amazon Web Services Private CA only writes CRLs to the new S3 bucket. Certificates issued prior to this point will have the old S3 bucket name in your CRL Distribution Point (CDP) extension, essentially breaking revocation. If you must update the S3 bucket, you'll need to reissue old certificates to keep the revocation working. Alternatively, you can use a [CustomCname](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CrlConfiguration.html#privateca-Type-CrlConfiguration-CustomCname) in your CRL configuration if you might need to change the S3 bucket name in the future. |
| `Status` | [CertificateAuthorityStatus](shapes-1.md#certificateauthoritystatus) | no |  | Status of your private CA. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidPolicyException`](shapes-1.md#invalidpolicyexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm-pca/service/2017-08-22/acm-pca-2017-08-22.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm-pca.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/acm-pca/2017-08-22/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `DeleteCertificateAuthority` says "call the UpdateCertificateAuthority action and set the CertificateAuthorityStatus parameter to DISABLED."; the request member of `UpdateCertificateAuthority` that sets the status is `Status` (`UpdateCertificateAuthorityRequest.Status` in the same model); `CertificateAuthorityStatus` is the name of its type. The API Reference page of `DeleteCertificateAuthority` (https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeleteCertificateAuthority.html, retrieved 2026-12-13) repeats the model text. The AWS Private CA API Reference (UpdateCertificateAuthority, request parameter `Status`) (https://docs.aws.amazon.com/privateca/latest/APIReference/API_UpdateCertificateAuthority.html, retrieved 2026-12-13) states "Status of your private CA. Type: String Valid Values: `CREATING | PENDING_CERTIFICATE | ACTIVE | DELETED | DISABLED | EXPIRED | FAILED`". The page shows the corrected text "Deletes a private certificate authority (CA). You must provide the Amazon Resource Name (ARN) of the private CA that you want to delete. You can find the ARN by calling the [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html) action.<br>Note:<br>Deleting a CA will invalidate other CAs and certificates below it in your CA hierarchy.<br>Before you can delete a CA that you have created and activated, you must disable it. To do this, call the [UpdateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_UpdateCertificateAuthority.html) action and set the `Status` parameter to `DISABLED`.<br>Additionally, you can delete a CA if you are waiting for it to be created (that is, the status of the CA is `CREATING`). You can also delete it if the CA has been created but you haven't yet imported the signed certificate into Amazon Web Services Private CA (that is, the status of the CA is `PENDING_CERTIFICATE`).<br>When you successfully call [DeleteCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeleteCertificateAuthority.html), the CA's status changes to `DELETED`. However, the CA won't be permanently deleted until the restoration period has passed. By default, if you do not set the `PermanentDeletionTimeInDays` parameter, the CA remains restorable for 30 days. You can set the parameter from 7 to 30 days. The [DescribeCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_DescribeCertificateAuthority.html) action returns the time remaining in the restoration window of a private CA in the `DELETED` state. To restore an eligible CA, call the [RestoreCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_RestoreCertificateAuthority.html) action.<br>Important:<br>A private CA can be deleted if it is in the `PENDING_CERTIFICATE`, `CREATING`, `EXPIRED`, `DISABLED`, or `FAILED` state. To delete a CA in the `ACTIVE` state, you must first disable it, or else the delete request results in an exception. If you are deleting a private CA in the `PENDING_CERTIFICATE` or `DISABLED` state, you can set the length of its restoration period to 7-30 days. The default is 30. During this time, the status is set to `DELETED` and the CA can be restored. A private CA deleted in the `CREATING` or `FAILED` state has no assigned restoration period and cannot be restored." instead of the model text.
- Corrected from the official docs: the model documentation of `PutPolicyRequest.Policy` says "The path and file name of a JSON-formatted IAM policy to attach to the specified private CA resource."; the member carries the JSON policy text itself; reading it from a file is the AWS CLI `file://` prefix used in the same guide (`--policy file:///[path]/policyN.json`), and the `GetPolicy` response member `Policy` is the policy attached to the private CA as a JSON document (https://docs.aws.amazon.com/privateca/latest/APIReference/API_GetPolicy.html, retrieved 2026-12-13). The API Reference page of `PutPolicy` repeats the model text. The AWS Private CA User Guide (Resource-based policies) (https://docs.aws.amazon.com/privateca/latest/userguide/pca-rbp.html, retrieved 2026-12-13) states "The JSON of each of the following policies is formatted as a file for readability, but can also be supplied as an inline CLI arguments.". The table shows the corrected text "The JSON-formatted IAM policy to attach to the specified private CA resource. If this policy does not contain all required statements or if it includes any statement that is not allowed, the `PutPolicy` action returns an `InvalidPolicyException`. For information about IAM policy and statement structure, see [Overview of JSON Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#access_policies-json)." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm-pca/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
