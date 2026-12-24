---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm/service/2015-12-08/acm-2015-12-08.json
---

# AWS Certificate Manager operations (acm) (part 1/2)

## Signature / Usage

Operations of `acm` (sdkId `ACM`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddTagsToCertificate`

- Adds one or more tags to an ACM certificate. Tags are labels that you can use to identify and organize your Amazon Web Services resources. Each tag consists of a `key` and an optional `value`. You specify the certificate on input by its Amazon Resource Name (ARN). You specify the tag by using a key-value pair.<br>Note:<br>This action applies only to the `certificate` resource type. For all other ACM resource types, use TagResource instead.<br>You can apply a tag to just one certificate if you want to identify a specific characteristic of that certificate, or you can apply the same tag to multiple certificates if you want to filter for a common relationship among those certificates. Similarly, you can apply the same tag to multiple resources if you want to specify a relationship among those resources. For example, you can add the same tag to an ACM certificate and an Elastic Load Balancing load balancer to indicate that they are both used by the same website. For more information, see [Tagging ACM certificates](https://docs.aws.amazon.com/acm/latest/userguide/tags.html).<br>To remove one or more tags, use the RemoveTagsFromCertificate action. To view all of the tags that have been applied to the certificate, use the ListTagsForCertificate action.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.AddTagsToCertificate`
- CLI: `aws acm add-tags-to-certificate`
- boto3: `add_tags_to_certificate` (client `acm`)
- IAM actions: `acm:AddTagsToCertificate`

Request (`AddTagsToCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | String that contains the ARN of the ACM certificate to which the tag is to be applied. This must be of the form:<br>`arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012`<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes | length 1..50 | The key-value pair that defines the tag. The tag value is optional. |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TagPolicyException`](shapes-2.md#tagpolicyexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAcmeDomainValidation`

- Creates a domain validation for an ACME endpoint. Domain validations authorize the endpoint to issue certificates for specified domain names. You configure prevalidation to prove domain ownership.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.CreateAcmeDomainValidation`
- CLI: `aws acm create-acme-domain-validation`
- boto3: `create_acme_domain_validation` (client `acm`)
- IAM actions: `acm:CreateAcmeDomainValidation`

Request (`CreateAcmeDomainValidationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdempotencyToken` | string | no |  | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `AcmeEndpointArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |
| `DomainName` | string | yes | length 1..253; pattern `^((?!-)[a-z0-9-]{0,62}[a-z0-9]\.)+(?!-)[a-z0-9-]{1,62}[a-z0-9]$` | The domain name to validate. |
| `PrevalidationOptions` | [PrevalidationOptions](shapes-1.md#prevalidationoptions) | yes |  | The prevalidation options for the domain. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | One or more tags to associate with the domain validation. |

Response (`CreateAcmeDomainValidationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcmeDomainValidationArn` | string | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-domain-validation/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the created domain validation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAcmeEndpoint`

- Creates an ACME endpoint, which is a managed ACME server with a unique endpoint URL. After creation, ACME clients can use the endpoint URL to automate certificate issuance using the ACME protocol.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.CreateAcmeEndpoint`
- CLI: `aws acm create-acme-endpoint`
- boto3: `create_acme_endpoint` (client `acm`)
- IAM actions: `acm:CreateAcmeEndpoint`
- Idempotent

Request (`CreateAcmeEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdempotencyToken` | string | no |  | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `AuthorizationBehavior` | [AcmeAuthorizationBehavior](shapes-1.md#acmeauthorizationbehavior) | yes |  | The authorization behavior for the ACME endpoint. |
| `Contact` | [AcmeContact](shapes-1.md#acmecontact) | no | model default `"REQUIRED"` | Specifies whether ACME clients must provide contact information during account registration. |
| `CertificateAuthority` | [CertificateAuthority](shapes-2.md#certificateauthority) | yes |  | The type of certificate authority to use for issuing certificates through this ACME endpoint. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | One or more tags to associate with the ACME endpoint. |
| `CertificateTags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | Tags to apply to certificates issued through this ACME endpoint. |

Response (`CreateAcmeEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcmeEndpointArn` | string | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the created ACME endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAcmeExternalAccountBinding`

- Creates an external account binding (EAB) for an ACME endpoint. An EAB provides credentials that authorize an ACME client to register an account with the endpoint. Each EAB is associated with an IAM role that controls what certificate operations the ACME client can perform.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.CreateAcmeExternalAccountBinding`
- CLI: `aws acm create-acme-external-account-binding`
- boto3: `create_acme_external_account_binding` (client `acm`)
- IAM actions: `acm:CreateAcmeExternalAccountBinding`
- Idempotent

Request (`CreateAcmeExternalAccountBindingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdempotencyToken` | string | no |  | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `AcmeEndpointArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |
| `RoleArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z-]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role to associate with the external account binding. |
| `Expiration` | [Expiration](shapes-2.md#expiration) | no |  | The expiration configuration for the external account binding. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | One or more tags to associate with the external account binding. |

Response (`CreateAcmeExternalAccountBindingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExternalAccountBinding` | [AcmeExternalAccountBinding](shapes-1.md#acmeexternalaccountbinding) |  | The created external account binding. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAcmeDomainValidation`

- Deletes a domain validation. After deletion, the ACME endpoint can no longer issue certificates for the associated domain.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DeleteAcmeDomainValidation`
- CLI: `aws acm delete-acme-domain-validation`
- boto3: `delete_acme_domain_validation` (client `acm`)
- IAM actions: `acm:DeleteAcmeDomainValidation`
- Idempotent

Request (`DeleteAcmeDomainValidationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeDomainValidationArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-domain-validation/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME domain validation to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAcmeEndpoint`

- Deletes an ACME endpoint. After deletion, the endpoint URL is no longer accessible and ACME clients cannot issue certificates through it. Any existing external account bindings and domain validations associated with the endpoint are also deleted.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DeleteAcmeEndpoint`
- CLI: `aws acm delete-acme-endpoint`
- boto3: `delete_acme_endpoint` (client `acm`)
- IAM actions: `acm:DeleteAcmeEndpoint`
- Idempotent

Request (`DeleteAcmeEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeEndpointArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAcmeExternalAccountBinding`

- Deletes an external account binding. Previously fetched credentials for this binding will no longer be usable for account registration. A deleted binding cannot be recovered.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DeleteAcmeExternalAccountBinding`
- CLI: `aws acm delete-acme-external-account-binding`
- boto3: `delete_acme_external_account_binding` (client `acm`)
- IAM actions: `acm:DeleteAcmeExternalAccountBinding`
- Idempotent

Request (`DeleteAcmeExternalAccountBindingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeExternalAccountBindingArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-external-account-binding/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME external account binding to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteCertificate`

- Deletes a certificate and its associated private key. If this action succeeds, the certificate is not available for use by Amazon Web Services services integrated with ACM. Deleting a certificate is eventually consistent. The may be a short delay before the certificate no longer appears in the list that can be displayed by calling the ListCertificates action or be retrieved by calling the GetCertificate action.<br>Note:<br>You cannot delete an ACM certificate that is being used by another Amazon Web Services service. To delete a certificate that is in use, you must first remove the certificate association using the console or the CLI for the associated service.<br>Deleting a certificate issued by a private certificate authority (CA) has no effect on the CA. You will continue to be charged for the CA until it is deleted. For more information, see [Deleting Your Private CA](https://docs.aws.amazon.com/privateca/latest/userguide/PCADeleteCA.html) in the Private Certificate Authority User Guide.<br>You cannot delete a certificate with a `CertificateKeyPairOrigin` of `ACME`. ACM automatically deletes these certificates 1 year after they expire.<br>Deleting a certificate issued by a private certificate authority (CA) has no effect on the CA. You will continue to be charged for the CA until it is deleted. For more information, see [Deleting your private CA](https://docs.aws.amazon.com/privateca/latest/userguide/PCADeleteCA.html) in the Amazon Web Services Private Certificate Authority User Guide.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DeleteCertificate`
- CLI: `aws acm delete-certificate`
- boto3: `delete_certificate` (client `acm`)
- IAM actions: `acm:DeleteCertificate`

Request (`DeleteCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | String that contains the ARN of the ACM certificate to be deleted. This must be of the form:<br>`arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012`<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteMemberCertificate`

- Deletes an AWS Certificate Manager (ACM) certificate in a member account of the caller's organization. ACM applies the rules of its DeleteCertificate operation, including when it cannot delete a certificate. For details, see DeleteCertificate in the AWS Certificate Manager API Reference. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see RenewMemberCertificate.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DeleteMemberCertificate`
- CLI: `aws acm delete-member-certificate`
- boto3: `delete_member_certificate` (client `acm`)
- IAM actions: `acm:DeleteMemberCertificate`

Request (`DeleteMemberCertificateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the certificate to delete. |

Response (`DeleteMemberCertificateOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteMemberCertificate`, lines 5037-5044 of the model file, verbatim): Delete a certificate in a member account

```json
          {
            "title": "Delete a certificate in a member account",
            "documentation": "No AWS resource in account 444455556666 uses the certificate any longer.",
            "input": {
              "CertificateArn": "arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `DeleteMemberCertificate`, lines 5045-5057 of the model file, verbatim): Delete a certificate that is still in use

```json
          {
            "title": "Delete a certificate that is still in use",
            "documentation": "A load balancer in the member account still uses the certificate.",
            "input": {
              "CertificateArn": "arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ConflictException",
              "content": {
                "message": "Certificate arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222 is in use."
              }
            }
          }
```

### `DeleteMemberCertificateAuthority`

- Deletes a private certificate authority (CA) in a member account of the caller's organization. AWS Private Certificate Authority (AWS Private CA) applies the rules of its DeleteCertificateAuthority operation, including which CA states can be deleted and how long a deleted CA can be restored. For details, see DeleteCertificateAuthority in the AWS Private CA API Reference. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see UpdateMemberCertificateAuthority.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DeleteMemberCertificateAuthority`
- CLI: `aws acm delete-member-certificate-authority`
- boto3: `delete_member_certificate_authority` (client `acm`)
- IAM actions: `acm:DeleteMemberCertificateAuthority`

Request (`DeleteMemberCertificateAuthorityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the certificate authority to delete. |
| `PermanentDeletionTimeInDays` | integer | no | range 7..30 | How many days the deleted certificate authority can be restored, 7 to 30. If you omit it, AWS Private Certificate Authority (AWS Private CA) applies its default; see DeleteCertificateAuthority in the AWS Private CA API Reference. |

Response (`DeleteMemberCertificateAuthorityOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteMemberCertificateAuthority`, lines 5097-5105 of the model file, verbatim): Delete a certificate authority in a member account

```json
          {
            "title": "Delete a certificate authority in a member account",
            "documentation": "The certificate authority is DISABLED and can be restored for 7 days.",
            "input": {
              "CertificateAuthorityArn": "arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012",
              "PermanentDeletionTimeInDays": 7
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `DeleteMemberCertificateAuthority`, lines 5106-5118 of the model file, verbatim): Delete a certificate authority that is still active

```json
          {
            "title": "Delete a certificate authority that is still active",
            "documentation": "AWS Private CA rejects the request because the certificate authority is ACTIVE.",
            "input": {
              "CertificateAuthorityArn": "arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ConflictException",
              "content": {
                "message": "The certificate authority is in the ACTIVE state. Disable it before you delete it."
              }
            }
          }
```

### `DescribeAcmeAccount`

- Returns detailed metadata about the specified ACME account, including its status, public key thumbprint, and associated external account binding.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DescribeAcmeAccount`
- CLI: `aws acm describe-acme-account`
- boto3: `describe_acme_account` (client `acm`)
- IAM actions: `acm:DescribeAcmeAccount`
- Read-only

Request (`DescribeAcmeAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeEndpointArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |
| `AccountUrl` | string | yes |  | The URL of the ACME account. |

Response (`DescribeAcmeAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcmeAccount` | [AcmeAccount](shapes-1.md#acmeaccount) |  | The ACME account details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeAcmeDomainValidation`

- Returns detailed metadata about the specified domain validation, including its status, domain scope, and DNS resource records required for validation.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DescribeAcmeDomainValidation`
- CLI: `aws acm describe-acme-domain-validation`
- boto3: `describe_acme_domain_validation` (client `acm`)
- IAM actions: `acm:DescribeAcmeDomainValidation`
- Read-only

Request (`DescribeAcmeDomainValidationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeDomainValidationArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-domain-validation/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME domain validation. |

Response (`DescribeAcmeDomainValidationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcmeDomainValidation` | [AcmeDomainValidation](shapes-2.md#acmedomainvalidation) |  | The ACME domain validation details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeAcmeEndpoint`

- Returns detailed metadata about the specified ACME endpoint, including its status, URL, authorization behavior, and certificate authority configuration.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DescribeAcmeEndpoint`
- CLI: `aws acm describe-acme-endpoint`
- boto3: `describe_acme_endpoint` (client `acm`)
- IAM actions: `acm:DescribeAcmeEndpoint`
- Read-only

Request (`DescribeAcmeEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeEndpointArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |

Response (`DescribeAcmeEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcmeEndpoint` | [AcmeEndpoint](shapes-2.md#acmeendpoint) |  | The ACME endpoint details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeAcmeExternalAccountBinding`

- Returns detailed metadata about the specified external account binding, including the associated IAM role, expiration time, and usage history.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DescribeAcmeExternalAccountBinding`
- CLI: `aws acm describe-acme-external-account-binding`
- boto3: `describe_acme_external_account_binding` (client `acm`)
- IAM actions: `acm:DescribeAcmeExternalAccountBinding`
- Read-only

Request (`DescribeAcmeExternalAccountBindingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeExternalAccountBindingArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-external-account-binding/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME external account binding. |

Response (`DescribeAcmeExternalAccountBindingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExternalAccountBinding` | [AcmeExternalAccountBinding](shapes-1.md#acmeexternalaccountbinding) |  | The external account binding details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeCertificate`

- Returns detailed metadata about the specified ACM certificate.<br>If you have just created a certificate using the `RequestCertificate` action, there is a delay of several seconds before you can retrieve information about it.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.DescribeCertificate`
- CLI: `aws acm describe-certificate`
- boto3: `describe_certificate` (client `acm`)
- IAM actions: `acm:DescribeCertificate`

Request (`DescribeCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the ACM certificate. The ARN must have the following form:<br>`arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012`<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |

Response (`DescribeCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | [CertificateDetail](shapes-2.md#certificatedetail) |  | Metadata about an ACM certificate. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ExportCertificate`

- Exports a private certificate issued by a private certificate authority (CA) or a public certificate for use anywhere. The exported file contains the certificate, the certificate chain, and the encrypted private key associated with the public key that is embedded in the certificate. For security, you must assign a passphrase for the private key when exporting it.<br>For information about exporting and formatting a certificate using the ACM console or CLI, see [Export a private certificate](https://docs.aws.amazon.com/acm/latest/userguide/export-private.html) and [Export a public certificate](https://docs.aws.amazon.com/acm/latest/userguide/export-public-certificate).<br>Note:<br>ACM public certificates created prior to June 17, 2025 cannot be exported.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ExportCertificate`
- CLI: `aws acm export-certificate`
- boto3: `export_certificate` (client `acm`)
- IAM actions: `acm:ExportCertificate`

Request (`ExportCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | An Amazon Resource Name (ARN) of the issued certificate. This must be of the form:<br>`arn:aws:acm:region:account:certificate/12345678-1234-1234-1234-123456789012` |
| `Passphrase` | blob | yes | length 4..128; sensitive | Passphrase to associate with the encrypted exported private key.<br>Note:<br>When creating your passphrase, you can use any ASCII character except #, $, or %.<br>If you want to later decrypt the private key, you must have the passphrase. You can use the following OpenSSL command to decrypt a private key. After entering the command, you are prompted for the passphrase.<br>`openssl rsa -in encrypted_key.pem -out decrypted_key.pem` |

Response (`ExportCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | string | length 1..32768; pattern `^-{5}BEGIN CERTIFICATE-{5}\u000D?\u000A([A-Za-z0-9/+]{64}\u000D?\u000A)*[A-Za-z0-9/+]{1,64}={0,2}\u000D?\u000A-{5}END CERTIFICATE-{5}(\u000D?\u000A)?$` | The base64 PEM-encoded certificate. |
| `CertificateChain` | string | length 1..2097152; pattern `^(-{5}BEGIN CERTIFICATE-{5}\u000D?\u000A([A-Za-z0-9/+]{64}\u000D?\u000A)*[A-Za-z0-9/+]{1,64}={0,2}\u000D?\u000A-{5}END CERTIFICATE-{5}\u000D?\u000A)*-{5}BEGIN CERTIFICATE-{5}\u000D?\u000A([A-Za-z0-9/+]{64}\u000D?\u000A)*[A-Za-z0-9/+]{1,64}={0,2}\u000D?\u000A-{5}END CERTIFICATE-{5}(\u000D?\u000A)?$` | The base64 PEM-encoded certificate chain. This does not include the certificate that you are exporting. |
| `PrivateKey` | string | length 1..524288; pattern `^-{5}BEGIN PRIVATE KEY-{5}\u000D?\u000A([A-Za-z0-9/+]{64}\u000D?\u000A)*[A-Za-z0-9/+]{1,64}={0,2}\u000D?\u000A-{5}END PRIVATE KEY-{5}(\u000D?\u000A)?$`; sensitive | The encrypted private key associated with the public key in the certificate. The key is output in PKCS #8 format and is base64 PEM-encoded. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`RequestInProgressException`](shapes-2.md#requestinprogressexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAccountConfiguration`

- Returns the account configuration options associated with an Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.GetAccountConfiguration`
- CLI: `aws acm get-account-configuration`
- boto3: `get_account_configuration` (client `acm`)
- IAM actions: `acm:GetAccountConfiguration`

Request: none

Response (`GetAccountConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExpiryEvents` | [ExpiryEventsConfiguration](shapes-1.md#expiryeventsconfiguration) |  | Expiration events configuration options associated with the Amazon Web Services account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetAcmeExternalAccountBindingCredentials`

- Retrieves the key ID and MAC key credentials for an external account binding. These credentials are used by ACME clients during account registration to bind to the endpoint.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.GetAcmeExternalAccountBindingCredentials`
- CLI: `aws acm get-acme-external-account-binding-credentials`
- boto3: `get_acme_external_account_binding_credentials` (client `acm`)
- IAM actions: `acm:GetAcmeExternalAccountBindingCredentials`
- Read-only

Request (`GetAcmeExternalAccountBindingCredentialsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeExternalAccountBindingArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-external-account-binding/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME external account binding. |

Response (`GetAcmeExternalAccountBindingCredentialsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string |  | The key identifier for the external account binding credentials. |
| `MacKey` | string | sensitive | The MAC key for the external account binding credentials. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCertificate`

- Retrieves a certificate and its certificate chain. The certificate may be either a public or private certificate issued using the ACM `RequestCertificate` action, or a certificate imported into ACM using the `ImportCertificate` action. The chain consists of the certificate of the issuing CA and the intermediate certificates of any other subordinate CAs. All of the certificates are base64 encoded. You can use [OpenSSL](https://wiki.openssl.org/index.php/Command_Line_Utilities) to decode the certificates and inspect individual fields.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.GetCertificate`
- CLI: `aws acm get-certificate`
- boto3: `get_certificate` (client `acm`)
- IAM actions: `acm:GetCertificate`

Request (`GetCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | String that contains a certificate ARN in the following format:<br>`arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012`<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |

Response (`GetCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | string | length 1..32768; pattern `^-{5}BEGIN CERTIFICATE-{5}\u000D?\u000A([A-Za-z0-9/+]{64}\u000D?\u000A)*[A-Za-z0-9/+]{1,64}={0,2}\u000D?\u000A-{5}END CERTIFICATE-{5}(\u000D?\u000A)?$` | The ACM-issued certificate corresponding to the ARN specified as input. |
| `CertificateChain` | string | length 1..2097152; pattern `^(-{5}BEGIN CERTIFICATE-{5}\u000D?\u000A([A-Za-z0-9/+]{64}\u000D?\u000A)*[A-Za-z0-9/+]{1,64}={0,2}\u000D?\u000A-{5}END CERTIFICATE-{5}\u000D?\u000A)*-{5}BEGIN CERTIFICATE-{5}\u000D?\u000A([A-Za-z0-9/+]{64}\u000D?\u000A)*[A-Za-z0-9/+]{1,64}={0,2}\u000D?\u000A-{5}END CERTIFICATE-{5}(\u000D?\u000A)?$` | Certificates forming the requested certificate's chain of trust. The chain consists of the certificate of the issuing CA and the intermediate certificates of any other subordinate CAs. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`RequestInProgressException`](shapes-2.md#requestinprogressexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetInventoryConfiguration`

- Returns the organization's configuration for Certificate inventory for organizations. The certificate inventory is the set of certificates observed in the organization's accounts. The configuration says which Regions and accounts are collected, how long data is kept, and whether collection is on. It also shows how far setup has progressed, the organization's AWS Certificate Manager (ACM) plan (Essentials or Pro), and whether Certificate actions for organizations are on. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. Before the first PutInventoryConfiguration call, the operation returns ResourceNotFoundException.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.GetInventoryConfiguration`
- CLI: `aws acm get-inventory-configuration`
- boto3: `get_inventory_configuration` (client `acm`)
- IAM actions: `acm:GetInventoryConfiguration`
- Read-only

Request (`GetInventoryConfigurationInput`):

(no members)

Response (`GetInventoryConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Configuration` | [InventoryConfiguration](shapes-2.md#inventoryconfiguration) |  | The organization's inventory configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `GetInventoryConfiguration`, lines 7061-7101 of the model file, verbatim): Get the inventory configuration

```json
          {
            "title": "Get the inventory configuration",
            "documentation": "Collection is on for every Region and for every account except one. Data is kept for 180 days. Expiry notifications go weekly to an Amazon SNS topic, starting 30 days before a certificate expires. The latest notification was delivered.",
            "input": {},
            "output": {
              "Configuration": {
                "RegionalScope": {
                  "Mode": "ALL_REGIONS"
                },
                "AccountScope": {
                  "Mode": "EXCLUDE",
                  "AccountIds": [
                    "444455556666"
                  ]
                },
                "DataRetentionDays": 180,
                "Status": "ENABLED",
                "ProvisioningStatus": "ENABLED",
                "HomeRegion": "us-east-1",
                "LifecycleManagement": {
                  "Status": "ENABLED",
                  "ProvisioningStatus": "ENABLED"
                },
                "ExpiryNotification": {
                  "Enabled": true,
                  "Channel": "SNS",
                  "TopicArn": "arn:aws:sns:us-east-1:111122223333:cert-expiry",
                  "LeadTimeDays": 30,
                  "Frequency": "WEEKLY"
                },
                "LastDeliveryStatus": {
                  "Status": "DELIVERED",
                  "UpdatedAt": 1794819600
                },
                "InventoryTierConfiguration": {
                  "Tier": "PRO",
                  "Status": "ACTIVE"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInventoryConfiguration`, lines 7102-7136 of the model file, verbatim): Get the configuration while the ACM plan is scheduled to end

```json
          {
            "title": "Get the configuration while the ACM plan is scheduled to end",
            "documentation": "The organization is on the Pro plan, and the plan is scheduled to end on December 1, 2026. The plan stays in effect until then. After that, the configuration has no InventoryTierConfiguration.",
            "input": {},
            "output": {
              "Configuration": {
                "RegionalScope": {
                  "Mode": "ALL_REGIONS"
                },
                "AccountScope": {
                  "Mode": "ALL_ACCOUNTS"
                },
                "DataRetentionDays": 90,
                "Status": "ENABLED",
                "ProvisioningStatus": "ENABLED",
                "HomeRegion": "us-east-1",
                "LifecycleManagement": {
                  "Status": "DISABLED",
                  "ProvisioningStatus": "DISABLED"
                },
                "ExpiryNotification": {
                  "Enabled": false,
                  "LeadTimeDays": 7,
                  "Frequency": "ONCE"
                },
                "InventoryTierConfiguration": {
                  "Tier": "PRO",
                  "Status": "ACTIVE",
                  "ScheduledChange": {
                    "EffectiveAt": 1796083200
                  }
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInventoryConfiguration`, lines 7137-7168 of the model file, verbatim): Get the configuration while a new ACM plan is being applied

```json
          {
            "title": "Get the configuration while a new ACM plan is being applied",
            "documentation": "PutInventoryConfiguration requested the Pro plan a few seconds ago. The plan is PENDING until it takes effect, usually within seconds.",
            "input": {},
            "output": {
              "Configuration": {
                "RegionalScope": {
                  "Mode": "ALL_REGIONS"
                },
                "AccountScope": {
                  "Mode": "ALL_ACCOUNTS"
                },
                "DataRetentionDays": 90,
                "Status": "ENABLED",
                "ProvisioningStatus": "ENABLING",
                "HomeRegion": "us-east-1",
                "LifecycleManagement": {
                  "Status": "DISABLED",
                  "ProvisioningStatus": "DISABLED"
                },
                "ExpiryNotification": {
                  "Enabled": false,
                  "LeadTimeDays": 7,
                  "Frequency": "ONCE"
                },
                "InventoryTierConfiguration": {
                  "Tier": "PRO",
                  "Status": "PENDING"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInventoryConfiguration`, lines 7169-7179 of the model file, verbatim): Get the configuration before inventory is set up

```json
          {
            "title": "Get the configuration before inventory is set up",
            "documentation": "The organization has never called PutInventoryConfiguration.",
            "input": {},
            "error": {
              "shapeId": "com.amazonaws.acm#ResourceNotFoundException",
              "content": {
                "message": "Inventory is not set up for this organization. Call PutInventoryConfiguration to turn it on."
              }
            }
          }
```

### `GetInventoryInsights`

- Returns certificate counts from Certificate inventory for organizations, broken down by the requested aggregates. The certificate inventory is the set of certificates observed in the organization's accounts. An aggregate groups the count by one property, such as Region or key algorithm. Every aggregate except EXPIRY_WINDOW is ranked: it lists groups largest first and omits empty groups. The counts are precomputed, so the response and each aggregate result carry their own UpdatedAt, which can be earlier than the request. For a count under any other filter, use SearchInventory, whose TotalCount is computed at query time. Each aggregate is computed on its own, so one aggregate can be FAILED while the others are COMPLETE. Before the first PutInventoryConfiguration call, and while ProvisioningStatus is ENABLING, the counts might not be computed yet. Until they are, CertificateCount is 0 and UpdatedAt is absent. Ranked aggregates are COMPLETE with an empty Groups list. EXPIRY_WINDOW is FAILED until the first daily EXPIRY_WINDOW computation has run. While Status is DISABLED, retained data is served until retention removes it. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. GetInventoryInsights does not return ResourceNotFoundException. Before the first PutInventoryConfiguration call, only the management account can call it; a delegated administrator receives AccessDeniedException. A repeated aggregate returns ValidationException. An entry that selects no aggregate, or more than one, also returns ValidationException.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.GetInventoryInsights`
- CLI: `aws acm get-inventory-insights`
- boto3: `get_inventory_insights` (client `acm`)
- IAM actions: `acm:GetInventoryInsights`
- Read-only

Request (`GetInventoryInsightsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestedAggregates` | list<[InventoryAggregateRequest](shapes-1.md#inventoryaggregaterequest)> | yes | length 0..25 | The aggregates to return, 0 to 25 entries. CertificateCount is always returned and needs no entry, so an empty list returns CertificateCount with an empty Aggregates list. Each aggregate can appear at most once. A repeated aggregate, or an aggregate the service does not support, returns ValidationException. |

Response (`GetInventoryInsightsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateCount` | long |  | The number of certificates in the organization's inventory. |
| `UpdatedAt` | timestamp |  | When CertificateCount was last recomputed, in UTC. Absent when the organization's counts have not been computed yet. |
| `Aggregates` | list<[InventoryAggregateResult](shapes-1.md#inventoryaggregateresult)> | length 0..25 | One result for each requested aggregate, in request order. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetInventoryInsights`, lines 7236-7327 of the model file, verbatim): Summarize certificate expiry, issuance type, and usage across the organization

```json
          {
            "title": "Summarize certificate expiry, issuance type, and usage across the organization",
            "documentation": "The counts are precomputed, so UpdatedAt can be earlier than the request. EXPIRY_WINDOW is computed once a day, so it can be older than the other aggregates. EXPIRY_WINDOW returns all six groups, including the empty 0 to 7 day group. Its counts sum to CertificateCount. ISSUANCE_TYPE and IN_USE list only non-empty groups, largest first.",
            "input": {
              "RequestedAggregates": [
                {
                  "ExpiryWindow": {}
                },
                {
                  "IssuanceType": {}
                },
                {
                  "InUse": {}
                }
              ]
            },
            "output": {
              "CertificateCount": 480,
              "UpdatedAt": 1792522800,
              "Aggregates": [
                {
                  "Aggregate": "EXPIRY_WINDOW",
                  "Status": "COMPLETE",
                  "UpdatedAt": 1792483200,
                  "Groups": [
                    {
                      "Count": 12,
                      "MaxDays": -1
                    },
                    {
                      "Count": 0,
                      "MinDays": 0,
                      "MaxDays": 7
                    },
                    {
                      "Count": 85,
                      "MinDays": 8,
                      "MaxDays": 30
                    },
                    {
                      "Count": 93,
                      "MinDays": 31,
                      "MaxDays": 60
                    },
                    {
                      "Count": 110,
                      "MinDays": 61,
                      "MaxDays": 90
                    },
                    {
                      "Count": 180,
                      "MinDays": 91
                    }
                  ]
                },
                {
                  "Aggregate": "ISSUANCE_TYPE",
                  "Status": "COMPLETE",
                  "UpdatedAt": 1792522800,
                  "Groups": [
                    {
                      "Value": "AMAZON_ISSUED",
                      "Count": 301
                    },
                    {
                      "Value": "IMPORTED",
                      "Count": 122
                    },
                    {
                      "Value": "PRIVATE_CA_ISSUED",
                      "Count": 57
                    }
                  ]
                },
                {
                  "Aggregate": "IN_USE",
                  "Status": "COMPLETE",
                  "UpdatedAt": 1792522800,
                  "Groups": [
                    {
                      "Value": "true",
                      "Count": 352
                    },
                    {
                      "Value": "false",
                      "Count": 128
                    }
                  ]
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInventoryInsights`, lines 7328-7375 of the model file, verbatim): Count certificates by their highest open finding severity

```json
          {
            "title": "Count certificates by their highest open finding severity",
            "documentation": "HIGHEST_FINDING_SEVERITY lists only non-empty groups, largest first, with ties ordered by Value. Twenty certificates have not had their findings evaluated yet. They are counted in NOT_EVALUATED, so the groups sum to CertificateCount.",
            "input": {
              "RequestedAggregates": [
                {
                  "HighestFindingSeverity": {}
                }
              ]
            },
            "output": {
              "CertificateCount": 480,
              "UpdatedAt": 1792522800,
              "Aggregates": [
                {
                  "Aggregate": "HIGHEST_FINDING_SEVERITY",
                  "Status": "COMPLETE",
                  "UpdatedAt": 1792522800,
                  "Groups": [
                    {
                      "Value": "HEALTHY",
                      "Count": 312
                    },
                    {
                      "Value": "NOT_APPLICABLE",
                      "Count": 96
                    },
                    {
                      "Value": "LOW",
                      "Count": 29
                    },
                    {
                      "Value": "NOT_EVALUATED",
                      "Count": 20
                    },
                    {
                      "Value": "HIGH",
                      "Count": 14
                    },
                    {
                      "Value": "CRITICAL",
                      "Count": 9
                    }
                  ]
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInventoryInsights`, lines 7376-7505 of the model file, verbatim): Count certificates by highest open finding severity for each certificate type

```json
          {
            "title": "Count certificates by highest open finding severity for each certificate type",
            "documentation": "GroupBy CERTIFICATE_TYPE adds CertificateTypeGroups, ordered alphabetically by CertificateType value. Each type's severity groups are ranked like Groups. Groups still counts all types together. Four certificates have not had their findings evaluated yet: one IMPORTED, one PRIVATE_TLS, and two PUBLIC_TLS certificates. They are counted in NOT_EVALUATED, both in Groups and in their type's groups, so each type's groups sum to its CertificateCount.",
            "input": {
              "RequestedAggregates": [
                {
                  "HighestFindingSeverity": {
                    "GroupBy": "CERTIFICATE_TYPE"
                  }
                }
              ]
            },
            "output": {
              "CertificateCount": 34,
              "UpdatedAt": 1794769200,
              "Aggregates": [
                {
                  "Aggregate": "HIGHEST_FINDING_SEVERITY",
                  "Status": "COMPLETE",
                  "UpdatedAt": 1794769200,
                  "Groups": [
                    {
                      "Value": "HEALTHY",
                      "Count": 19
                    },
                    {
                      "Value": "HIGH",
                      "Count": 4
                    },
                    {
                      "Value": "NOT_EVALUATED",
                      "Count": 4
                    },
                    {
                      "Value": "NOT_APPLICABLE",
                      "Count": 3
                    },
                    {
                      "Value": "CRITICAL",
                      "Count": 2
                    },
                    {
                      "Value": "LOW",
                      "Count": 2
                    }
                  ],
                  "CertificateTypeGroups": [
                    {
                      "CertificateType": "ACME",
                      "CertificateCount": 2,
                      "Groups": [
                        {
                          "Value": "HEALTHY",
                          "Count": 2
                        }
                      ]
                    },
                    {
                      "CertificateType": "IMPORTED",
                      "CertificateCount": 3,
                      "Groups": [
                        {
                          "Value": "HEALTHY",
                          "Count": 1
                        },
                        {
                          "Value": "HIGH",
                          "Count": 1
                        },
                        {
                          "Value": "NOT_EVALUATED",
                          "Count": 1
                        }
                      ]
                    },
                    {
                      "CertificateType": "OTHER",
                      "CertificateCount": 3,
                      "Groups": [
                        {
                          "Value": "NOT_APPLICABLE",
                          "Count": 3
                        }
                      ]
                    },
                    {
                      "CertificateType": "PRIVATE_TLS",
                      "CertificateCount": 9,
                      "Groups": [
                        {
                          "Value": "HEALTHY",
                          "Count": 6
                        },
                        {
                          "Value": "LOW",
                          "Count": 2
                        },
                        {
                          "Value": "NOT_EVALUATED",
                          "Count": 1
                        }
                      ]
                    },
                    {
                      "CertificateType": "PUBLIC_TLS",
                      "CertificateCount": 17,
                      "Groups": [
                        {
                          "Value": "HEALTHY",
                          "Count": 10
                        },
                        {
                          "Value": "HIGH",
                          "Count": 3
                        },
                        {
                          "Value": "CRITICAL",
                          "Count": 2
                        },
                        {
                          "Value": "NOT_EVALUATED",
                          "Count": 2
                        }
                      ]
                    }
                  ]
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInventoryInsights`, lines 7506-7533 of the model file, verbatim): Read insights before the first EXPIRY_WINDOW computation

```json
          {
            "title": "Read insights before the first EXPIRY_WINDOW computation",
            "documentation": "The inventory was enabled just now, and no counts have been computed, so CertificateCount is 0 and UpdatedAt is absent. The first daily EXPIRY_WINDOW computation has not run, so EXPIRY_WINDOW is FAILED with no Groups and no UpdatedAt. REGION is COMPLETE with an empty Groups list, because no certificate has been counted yet.",
            "input": {
              "RequestedAggregates": [
                {
                  "ExpiryWindow": {}
                },
                {
                  "Region": {}
                }
              ]
            },
            "output": {
              "CertificateCount": 0,
              "Aggregates": [
                {
                  "Aggregate": "EXPIRY_WINDOW",
                  "Status": "FAILED"
                },
                {
                  "Aggregate": "REGION",
                  "Status": "COMPLETE",
                  "Groups": []
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInventoryInsights`, lines 7534-7553 of the model file, verbatim): Request the same aggregate twice

```json
          {
            "title": "Request the same aggregate twice",
            "documentation": "The second entry repeats ISSUANCE_TYPE, so the request is rejected and names the repeated entry.",
            "input": {
              "RequestedAggregates": [
                {
                  "IssuanceType": {}
                },
                {
                  "IssuanceType": {}
                }
              ]
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ValidationException",
              "content": {
                "message": "The request has one or more invalid members: /RequestedAggregates/1 DUPLICATE_VALUE: Must not repeat the ISSUANCE_TYPE aggregate"
              }
            }
          }
```

### `ImportCertificate`

- Imports a certificate into Certificate Manager (ACM) to use with services that are integrated with ACM. Note that [integrated services](https://docs.aws.amazon.com/acm/latest/userguide/acm-services.html) allow only certificate types and keys they support to be associated with their resources. Further, their support differs depending on whether the certificate is imported into IAM or into ACM. For more information, see the documentation for each service. For more information about importing certificates into ACM, see [Importing Certificates](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the Certificate Manager User Guide.<br>Note:<br>ACM does not provide [managed renewal](https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html) for certificates that you import.<br>Note the following guidelines when importing third party certificates:<br>- You must enter the private key that matches the certificate you are importing.<br>- The private key must be unencrypted. You cannot import a private key that is protected by a password or a passphrase.<br>- The private key must be no larger than 5 KB (5,120 bytes).<br>- The certificate, private key, and certificate chain must be PEM-encoded.<br>- The current time must be between the `Not Before` and `Not After` certificate fields.<br>- The `Issuer` field must not be empty.<br>- The OCSP authority URL, if present, must not exceed 1000 characters.<br>- To import a new certificate, omit the `CertificateArn` argument. Include this argument only when you want to replace a previously imported certificate.<br>- When you import a certificate by using the CLI, you must specify the certificate, the certificate chain, and the private key by their file names preceded by `fileb://`. For example, you can specify a certificate saved in the `C:\temp` folder as `fileb://C:\temp\certificate_to_import.pem`. If you are making an HTTP or HTTPS Query request, include these arguments as BLOBs.<br>- When you import a certificate by using an SDK, you must specify the certificate, the certificate chain, and the private key files in the manner required by the programming language you're using.<br>- The cryptographic algorithm of an imported certificate must match the algorithm of the signing CA. For example, if the signing CA key type is RSA, then the certificate key type must also be RSA.<br>This operation returns the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the imported certificate.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ImportCertificate`
- CLI: `aws acm import-certificate`
- boto3: `import_certificate` (client `acm`)
- IAM actions: `acm:AddTagsToCertificate`, `acm:ImportCertificate`

Request (`ImportCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an imported certificate to replace. To import a new certificate, omit this field. |
| `Certificate` | blob | yes | length 1..32768 | The certificate to import. |
| `PrivateKey` | blob | yes | length 1..8192; sensitive | The private key that matches the public key in the certificate. |
| `CertificateChain` | blob | no | length 1..2097152 | The PEM encoded certificate chain. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | One or more resource tags to associate with the imported certificate.<br>Note: You cannot apply tags when reimporting a certificate. |

Response (`ImportCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateArn` | string | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the imported certificate. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TagPolicyException`](shapes-2.md#tagpolicyexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAcmeAccounts`

- Retrieves a list of ACME accounts registered with the specified ACME endpoint. ACME accounts are created when clients use external account binding credentials to register.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListAcmeAccounts`
- CLI: `aws acm list-acme-accounts`
- boto3: `list_acme_accounts` (client `acm`)
- IAM actions: `acm:ListAcmeAccounts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AcmeAccounts`
- Read-only

Request (`ListAcmeAccountsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A token for pagination. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `AcmeEndpointArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |

Response (`ListAcmeAccountsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcmeAccounts` | list<[AcmeAccountSummary](shapes-1.md#acmeaccountsummary)> |  | The list of ACME accounts. |
| `NextToken` | string |  | A token for pagination. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAcmeDomainValidations`

- Retrieves a list of domain validations for the specified ACME endpoint.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListAcmeDomainValidations`
- CLI: `aws acm list-acme-domain-validations`
- boto3: `list_acme_domain_validations` (client `acm`)
- IAM actions: `acm:ListAcmeDomainValidations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AcmeDomainValidations`
- Read-only

Request (`ListAcmeDomainValidationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A token for pagination. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `AcmeEndpointArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |

Response (`ListAcmeDomainValidationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcmeDomainValidations` | list<[AcmeDomainValidationSummary](shapes-2.md#acmedomainvalidationsummary)> |  | The list of domain validations. |
| `NextToken` | string |  | A token for pagination. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAcmeEndpoints`

- Retrieves a list of ACME endpoints in your account. Use this operation to view all configured ACME endpoints and their current status.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListAcmeEndpoints`
- CLI: `aws acm list-acme-endpoints`
- boto3: `list_acme_endpoints` (client `acm`)
- IAM actions: `acm:ListAcmeEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AcmeEndpoints`
- Read-only

Request (`ListAcmeEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A token for pagination. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return. |

Response (`ListAcmeEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AcmeEndpoints` | list<[AcmeEndpointSummary](shapes-2.md#acmeendpointsummary)> |  | The list of ACME endpoints. |
| `NextToken` | string |  | A token for pagination. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAcmeExternalAccountBindings`

- Retrieves a list of external account bindings for the specified ACME endpoint.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListAcmeExternalAccountBindings`
- CLI: `aws acm list-acme-external-account-bindings`
- boto3: `list_acme_external_account_bindings` (client `acm`)
- IAM actions: `acm:ListAcmeExternalAccountBindings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ExternalAccountBindings`
- Read-only

Request (`ListAcmeExternalAccountBindingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A token for pagination. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `AcmeEndpointArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |

Response (`ListAcmeExternalAccountBindingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExternalAccountBindings` | list<[AcmeExternalAccountBindingSummary](shapes-1.md#acmeexternalaccountbindingsummary)> |  | The list of external account bindings. |
| `NextToken` | string |  | A token for pagination. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListCertificateDomainValidations`

- Returns per-domain validation summaries for an ACM certificate. Each summary includes the domain name, the active validation configuration, and the requested validation configuration when a validation method migration is in progress. You can use the results to monitor the progress of an email-to-DNS validation migration and to retrieve the CNAME records required for DNS validation.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListCertificateDomainValidations`
- CLI: `aws acm list-certificate-domain-validations`
- boto3: `list_certificate_domain_validations` (client `acm`)
- IAM actions: `acm:ListCertificateDomainValidations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DomainValidationSummaryList`, pageSize `MaxItems`
- Read-only

Request (`ListCertificateDomainValidationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:certificate/[\w+=,.@-]+` | The Amazon Resource Name (ARN) of the certificate for which to list domain validation summaries. |
| `NextToken` | string | no | length 1..10000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | A token returned by a previous call to `ListCertificateDomainValidations`. If the number of results exceeds `MaxItems`, use this token to retrieve the next page of results. |
| `MaxItems` | integer | no | range 1..1000 | The maximum number of domain validation summaries to return. If you don't specify a value, the default is 1000. |

Response (`ListCertificateDomainValidationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainValidationSummaryList` | list<[DomainValidationSummary](shapes-2.md#domainvalidationsummary)> |  | A list of DomainValidationSummary objects, one for each domain on the certificate. Each object contains the domain name and its active and requested validation configurations. |
| `NextToken` | string | length 1..10000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | If the number of results exceeds `MaxItems`, this token is included in the response. Use this token in a subsequent `ListCertificateDomainValidations` request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListCertificates`

- Retrieves a list of certificate ARNs and domain names. You can request that only certificates that match a specific status be listed. You can also filter by specific attributes of the certificate. Default filtering returns only `RSA_2048` certificates. For more information, see Filters.<br>Note:<br>By default, this action does not return certificates with a `CertificateKeyPairOrigin` of `ACME`. To include ACME certificates, specify `ACME` in the `CertificateKeyPairOrigins` filter.<br>Note:<br>By default, this action does not return certificates with a `RootHierarchyType` of `N2_AMAZON_MANAGED` or `N2_SFG2_AMAZON_MANAGED`. To list only Amazon N2 certificates, specify one or both of these values in the `RootHierarchyTypes` filter.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListCertificates`
- CLI: `aws acm list-certificates`
- boto3: `list_certificates` (client `acm`)
- IAM actions: `acm:ListCertificates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CertificateSummaryList`, pageSize `MaxItems`

Request (`ListCertificatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateStatuses` | list<[CertificateStatus](shapes-1.md#certificatestatus)> | no |  | Filter the certificate list by status value. |
| `CertificateKeyPairOrigins` | list<[CertificateKeyPairOrigin](shapes-1.md#certificatekeypairorigin)> | no | length 1..3 | Filter the certificate list by certificate key pair origin. Specify one or more `CertificateKeyPairOrigin` values. Default filtering returns only certificates with key pair origin of `AWS_MANAGED` and `CUSTOMER_PROVIDED`. |
| `RootHierarchyTypes` | list<[RootHierarchyType](shapes-2.md#roothierarchytype)> | no | length 1..5 | Filter the certificate list by root hierarchy type. Specify one or more `RootHierarchyType` values. By default, this action does not return certificates with a `RootHierarchyType` of `N2_AMAZON_MANAGED` or `N2_SFG2_AMAZON_MANAGED`. To list only Amazon N2 certificates, specify one or both of these values in the `RootHierarchyTypes` filter. |
| `Includes` | [Filters](shapes-1.md#filters) | no |  | Filter the certificate list. For more information, see the Filters structure. |
| `NextToken` | string | no | length 1..10000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | Use this parameter only when paginating results and only in a subsequent request after you receive a response with truncated results. Set it to the value of `NextToken` from the response you just received. |
| `MaxItems` | integer | no | range 1..1000 | Use this parameter when paginating results to specify the maximum number of items to return in the response. If additional items exist beyond the number you specify, the `NextToken` element is sent in the response. Use this `NextToken` value in a subsequent request to retrieve additional items. |
| `SortBy` | [SortBy](shapes-2.md#sortby) | no |  | Specifies the field to sort results by. If you specify `SortBy`, you must also specify `SortOrder`. |
| `SortOrder` | [SortOrder](shapes-2.md#sortorder) | no |  | Specifies the order of sorted results. If you specify `SortOrder`, you must also specify `SortBy`. |

Response (`ListCertificatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..10000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | When the list is truncated, this value is present and contains the value to use for the `NextToken` parameter in a subsequent pagination request. |
| `CertificateSummaryList` | list<[CertificateSummary](shapes-2.md#certificatesummary)> |  | A list of ACM certificates. |

Errors: [`InvalidArgsException`](shapes-1.md#invalidargsexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListInventoryFindings`

- Lists the open findings for one certificate. Returns one page of findings and the total number of findings. A finding says that a certificate series has a problem you can fix, and how severe it is. A series is the set of certificates that one AWS Certificate Manager (ACM) certificate holds across renewals and reimports. A certificate's findings are the open findings of every series in which it is a current certificate. A rule that passes or does not apply produces no finding, so a certificate with no problems returns an empty list. Findings are sorted by severity, highest first, and then by RuleId in alphabetical order. Ties are broken in a fixed order that is unique to each finding, so paging returns every finding at least once. A finding can change while you page, for example when its severity rises. Then it is returned again, with its new values, at the top of a later page. Its FindingId does not change, so you can replace the copy you already have. To read the next page, repeat the request with the NextToken from the previous response. Keep the same CertificateIdentifier and Severity. A NextToken from a request with a different CertificateIdentifier or Severity returns ValidationException. Every response also reports the certificate's HighestFindingSeverity. It is NOT_EVALUATED until the certificate's findings have been evaluated. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. The operation returns ResourceNotFoundException in two cases, each with its own message: - The inventory is not configured: no PutInventoryConfiguration call has run. - The inventory has no certificate with the identifier. Do not match on the message to tell the cases apart. GetInventoryConfiguration says whether the inventory is configured. Before the first PutInventoryConfiguration call, only the management account can call it; a delegated administrator receives AccessDeniedException.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListInventoryFindings`
- CLI: `aws acm list-inventory-findings`
- boto3: `list_inventory_findings` (client `acm`)
- IAM actions: `acm:ListInventoryFindings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Findings`
- Read-only

Request (`ListInventoryFindingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the certificate whose findings to list, as SearchInventory returns it. |
| `Severity` | [FindingSeverity](shapes-1.md#findingseverity) | no |  | Return only findings of this severity. Omit it to return findings of every severity. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of findings to return, 1 to 100. Defaults to 25. |
| `NextToken` | string | no | length 1..2048 | The NextToken from the previous response, to read the next page. |

Response (`ListInventoryFindingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Findings` | list<[InventoryFinding](shapes-2.md#inventoryfinding)> | length ..100 | The findings on this page. They are sorted by severity, highest first, then by RuleId in alphabetical order, then in an order unique to each finding. A later page can start with findings that changed since the first page was returned. A changed finding that sorts before the position the NextToken records is returned again once, with its new values. |
| `HighestFindingSeverity` | [CertificateHealthSeverity](shapes-1.md#certificatehealthseverity) |  | The certificate's health, as SearchInventory reports it. It is the highest severity among the certificate's open findings, HEALTHY, or NOT_APPLICABLE. It is NOT_EVALUATED when the certificate's findings have not been evaluated yet. |
| `NextToken` | string |  | Pass this value as NextToken to read the next page. Absent on the last page. The token is opaque; do not parse or build one. A later page also returns any finding that changed after the first page was returned. |
| `TotalCount` | long |  | How many findings match in total, not only on this page. Counted when each page is read, so it can change between pages if the inventory changes. |
| `TotalCountRelation` | [TotalCountRelation](shapes-2.md#totalcountrelation) |  | Whether TotalCount is exact or a lower bound. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListInventoryFindings`, lines 10313-10361 of the model file, verbatim): List the findings of a certificate

```json
          {
            "title": "List the findings of a certificate",
            "documentation": "ACM has not renewed the exported certificate. The inventory cannot observe where an exported certificate is used.",
            "input": {
              "CertificateIdentifier": "38fdac0e1a578bcf38ca654a0d2722da2dfe9bc6b77d803ee20218f9025d0883"
            },
            "output": {
              "Findings": [
                {
                  "FindingId": "f19cb34e5c046d43568f2d4f8bb233e0ff",
                  "CertificateIdentifier": "38fdac0e1a578bcf38ca654a0d2722da2dfe9bc6b77d803ee20218f9025d0883",
                  "RuleId": "ACM_RENEWAL_OVERDUE",
                  "Severity": "HIGH",
                  "Scope": {
                    "Series": {
                      "CertificateArn": "arn:aws:acm:us-west-2:111122223333:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE11111",
                      "AccountId": "111122223333",
                      "Region": "us-west-2"
                    }
                  },
                  "Expected": "ACM renews the certificate 45 days before it expires.",
                  "Actual": "The certificate expires on 2026-12-13 and has not been renewed.",
                  "Remediation": "Check the certificate's domain validation and renewal status in ACM and resolve what blocks renewal.",
                  "EvaluatedAt": 1794531574
                },
                {
                  "FindingId": "f1164cd0676ee47e5a4a91b3f91c40c0e0",
                  "CertificateIdentifier": "38fdac0e1a578bcf38ca654a0d2722da2dfe9bc6b77d803ee20218f9025d0883",
                  "RuleId": "NO_USAGE_EVIDENCE",
                  "Severity": "LOW",
                  "Scope": {
                    "Series": {
                      "CertificateArn": "arn:aws:acm:us-west-2:111122223333:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE11111",
                      "AccountId": "111122223333",
                      "Region": "us-west-2"
                    }
                  },
                  "Reason": "USAGE_NOT_OBSERVABLE",
                  "Expected": "The certificate is used by at least one resource.",
                  "Actual": "The certificate is exported, so the inventory cannot observe where it is used.",
                  "Remediation": "The certificate may be used outside ACM-integrated services, for example on an EC2 instance or an on-premises server. Confirm where it is used, and delete it if it is no longer needed.",
                  "EvaluatedAt": 1794531574
                }
              ],
              "HighestFindingSeverity": "HIGH",
              "TotalCount": 2,
              "TotalCountRelation": "EXACT"
            }
          },
```

Example from the model (`smithy.api#examples` of `ListInventoryFindings`, lines 10362-10374 of the model file, verbatim): List the findings of a healthy certificate

```json
          {
            "title": "List the findings of a healthy certificate",
            "documentation": "Every rule that applies to the certificate passes.",
            "input": {
              "CertificateIdentifier": "5b2d8e1f4a7c0936d2e5f8b1a4c7d0e3f6a9b2c5d8e1f4a7b0c3d6e9f2a5b8c1"
            },
            "output": {
              "Findings": [],
              "HighestFindingSeverity": "HEALTHY",
              "TotalCount": 0,
              "TotalCountRelation": "EXACT"
            }
          },
```

Example from the model (`smithy.api#examples` of `ListInventoryFindings`, lines 10375-10387 of the model file, verbatim): List the findings of a certificate the inventory has not observed

```json
          {
            "title": "List the findings of a certificate the inventory has not observed",
            "documentation": "No certificate in the organization's inventory has this identifier.",
            "input": {
              "CertificateIdentifier": "9c1e4b7a2d5f8036e9b2c5f8a1d4e7b0c3f6a9d2e5b8c1f4a7d0e3b6c9f2a5d8"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ResourceNotFoundException",
              "content": {
                "message": "No certificate matches the identifier"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ListInventoryFindings`, lines 10388-10402 of the model file, verbatim): Continue with a token from another severity

```json
          {
            "title": "Continue with a token from another severity",
            "documentation": "The NextToken came from a request for HIGH findings, and this request asks for CRITICAL findings.",
            "input": {
              "CertificateIdentifier": "38fdac0e1a578bcf38ca654a0d2722da2dfe9bc6b77d803ee20218f9025d0883",
              "Severity": "CRITICAL",
              "NextToken": "AAEXAMPLENextTokenFindings1111"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ValidationException",
              "content": {
                "message": "/NextToken: A continuation token does not belong to this request"
              }
            }
          }
```

### `ListInventoryRelatedResources`

- Lists the resources that one certificate maps to: AWS Certificate Manager certificates, AWS Private Certificate Authority (AWS Private CA) certificates, and AWS Private CA certificate authorities. Returns one page of related resources and the total number of related resources. Related resources are sorted by ResourceArn, in ascending order. To read the next page, repeat the request with the NextToken from the previous response and the same CertificateIdentifier. A NextToken from a request for a different certificate returns ValidationException. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. The operation returns ResourceNotFoundException before the first PutInventoryConfiguration call. Until then, only the management account can call it; a delegated administrator receives AccessDeniedException. It also returns ResourceNotFoundException when the inventory has no certificate with the identifier.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListInventoryRelatedResources`
- CLI: `aws acm list-inventory-related-resources`
- boto3: `list_inventory_related_resources` (client `acm`)
- IAM actions: `acm:ListInventoryRelatedResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `RelatedResources`
- Read-only

Request (`ListInventoryRelatedResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the certificate whose related resources to list, as SearchInventory returns it. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of related resources to return, 1 to 100. Defaults to 25. |
| `NextToken` | string | no | length 1..2048 | The NextToken from the previous response, to read the next page. |

Response (`ListInventoryRelatedResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RelatedResources` | list<[InventoryRelatedResource](shapes-2.md#inventoryrelatedresource)> | length ..100 | The related resources on this page, sorted by ResourceArn in ascending order. |
| `NextToken` | string |  | Pass this value as NextToken to read the next page. Absent on the last page. |
| `TotalCount` | long |  | How many related resources the certificate has in total, not only on this page. Counted when each page is read, so it can change between pages if the inventory changes. |
| `TotalCountRelation` | [TotalCountRelation](shapes-2.md#totalcountrelation) |  | Whether TotalCount is exact or a lower bound. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListInventoryRelatedResources`, lines 10529-10566 of the model file, verbatim): List the resources a certificate maps to

```json
          {
            "title": "List the resources a certificate maps to",
            "documentation": "The certificate is the one an ACM certificate holds now. The inventory last read the ACM certificate on November 2, 2026.",
            "input": {
              "CertificateIdentifier": "3f8a2c1d9b7e6f504a3c2b1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e91"
            },
            "output": {
              "RelatedResources": [
                {
                  "ResourceType": "ACM_CERTIFICATE",
                  "ResourceArn": "arn:aws:acm:us-west-2:111122223333:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE11111",
                  "IssuanceType": "AMAZON_ISSUED",
                  "AssociationStatus": "CURRENT",
                  "Metadata": {
                    "AcmCertificate": {
                      "UpdatedAt": 1793628000,
                      "DomainName": "www.example.com",
                      "Serial": "0a:1b:2c:3d:4e:5f:60:71:82:93:a4:b5:c6:d7:e8:f9",
                      "NotAfter": 1795132799,
                      "Status": "ISSUED",
                      "Type": "AMAZON_ISSUED",
                      "InUseByCount": 1,
                      "RenewalEligibility": "ELIGIBLE",
                      "Options": {
                        "Export": "DISABLED",
                        "ValidationMethod": "DNS"
                      },
                      "CertificateKeyPairOrigin": "AWS_MANAGED",
                      "CreatedAt": 1763576400,
                      "IssuedAt": 1763597100
                    }
                  }
                }
              ],
              "TotalCount": 1,
              "TotalCountRelation": "EXACT"
            }
          },
```

Example from the model (`smithy.api#examples` of `ListInventoryRelatedResources`, lines 10567-10580 of the model file, verbatim): Continue with a token from another certificate

```json
          {
            "title": "Continue with a token from another certificate",
            "documentation": "The NextToken came from a request for a different certificate.",
            "input": {
              "CertificateIdentifier": "3f8a2c1d9b7e6f504a3c2b1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e91",
              "NextToken": "AAEXAMPLENextTokenRelated11111"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ValidationException",
              "content": {
                "message": "/NextToken: A continuation token does not belong to this request"
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm/service/2015-12-08/acm-2015-12-08.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateAcmeDomainValidation`: `acm:CreateAcmeDomainValidation` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_CreateAcmeDomainValidation.html) | `CreateAcmeEndpoint`: `acm:CreateAcmeEndpoint` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_CreateAcmeEndpoint.html) | `CreateAcmeExternalAccountBinding`: `acm:CreateAcmeExternalAccountBinding` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_CreateAcmeExternalAccountBinding.html) | `DeleteAcmeDomainValidation`: `acm:DeleteAcmeDomainValidation` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_DeleteAcmeDomainValidation.html) | `DeleteAcmeEndpoint`: `acm:DeleteAcmeEndpoint` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_DeleteAcmeEndpoint.html) | `DeleteAcmeExternalAccountBinding`: `acm:DeleteAcmeExternalAccountBinding` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_DeleteAcmeExternalAccountBinding.html) | `DeleteMemberCertificate`: `acm:DeleteMemberCertificate` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_DeleteMemberCertificate.html) | `DeleteMemberCertificateAuthority`: `acm:DeleteMemberCertificateAuthority` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_DeleteMemberCertificateAuthority.html) | `DescribeAcmeAccount`: `acm:DescribeAcmeAccount` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_DescribeAcmeAccount.html) | `DescribeAcmeDomainValidation`: `acm:DescribeAcmeDomainValidation` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_DescribeAcmeDomainValidation.html) | `DescribeAcmeEndpoint`: `acm:DescribeAcmeEndpoint` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_DescribeAcmeEndpoint.html) | `DescribeAcmeExternalAccountBinding`: `acm:DescribeAcmeExternalAccountBinding` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_DescribeAcmeExternalAccountBinding.html) | `GetAcmeExternalAccountBindingCredentials`: `acm:GetAcmeExternalAccountBindingCredentials` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_GetAcmeExternalAccountBindingCredentials.html) | `GetInventoryConfiguration`: `acm:GetInventoryConfiguration` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_GetInventoryConfiguration.html) | `GetInventoryInsights`: `acm:GetInventoryInsights` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_GetInventoryInsights.html) | `ListAcmeAccounts`: `acm:ListAcmeAccounts` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_ListAcmeAccounts.html) | `ListAcmeDomainValidations`: `acm:ListAcmeDomainValidations` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_ListAcmeDomainValidations.html) | `ListAcmeEndpoints`: `acm:ListAcmeEndpoints` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_ListAcmeEndpoints.html) | `ListAcmeExternalAccountBindings`: `acm:ListAcmeExternalAccountBindings` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_ListAcmeExternalAccountBindings.html) | `ListInventoryFindings`: `acm:ListInventoryFindings` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_ListInventoryFindings.html) | `ListInventoryRelatedResources`: `acm:ListInventoryRelatedResources` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_ListInventoryRelatedResources.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/acm/2015-12-08/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
