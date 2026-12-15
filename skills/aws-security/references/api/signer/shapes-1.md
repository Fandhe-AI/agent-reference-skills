---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signer/service/2017-08-25/signer-2017-08-25.json
---

# AWS Signer data types (signer)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `signer`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signer/service/2017-08-25/signer-2017-08-25.json#L239-L249 (shape `Category`, lines 239-249 of the model file, verbatim):

```json
    "com.amazonaws.signer#Category": {
      "type": "enum",
      "members": {
        "AWSIoT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "AWSIoT"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request contains invalid parameters for the ARN or tags. This exception also occurs when you call a tagging API on a cancelled signing profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### Category

- Kind: enum

| Value | Description |
|---|---|
| `AWSIoT` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The resource encountered a conflicting state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### Destination

- Kind: structure
- Points to an `S3Destination` object that contains information about your S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Destination](shapes-1.md#s3destination) | no |  | The `S3Destination` object. |

### EncryptionAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `RSA` |  |
| `ECDSA` |  |

### EncryptionAlgorithmOptions

- Kind: structure
- The encryption algorithm options that are available to a code-signing job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedValues` | list<[EncryptionAlgorithm](shapes-1.md#encryptionalgorithm)> | yes |  | The set of accepted encryption algorithms that are allowed in a code-signing job. |
| `defaultValue` | [EncryptionAlgorithm](shapes-1.md#encryptionalgorithm) | yes |  | The default encryption algorithm that is used by a code-signing job. |

### HashAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `SHA1` |  |
| `SHA256` |  |

### HashAlgorithmOptions

- Kind: structure
- The hash algorithms that are available to a code-signing job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedValues` | list<[HashAlgorithm](shapes-1.md#hashalgorithm)> | yes |  | The set of accepted hash algorithms allowed in a code-signing job. |
| `defaultValue` | [HashAlgorithm](shapes-1.md#hashalgorithm) | yes |  | The default hash algorithm that is used in a code-signing job. |

### ImageFormat

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `JSONEmbedded` |  |
| `JSONDetached` |  |

### InternalServiceErrorException

- Kind: structure (error, server, HTTP 500)
- An internal error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The signing profile was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### Permission

- Kind: structure
- A cross-account permission for a signing profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | string | no |  | An AWS Signer action permitted as part of cross-account permissions. |
| `principal` | string | no |  | The AWS principal that has been granted a cross-account permission. |
| `statementId` | string | no |  | A unique identifier for a cross-account permission statement. |
| `profileVersion` | string | no | length 10..10; pattern `^[a-zA-Z0-9]{10}$` | The signing profile version that a permission applies to. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- A specified resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### S3Destination

- Kind: structure
- The name and prefix of the Amazon S3 bucket where AWS Signer saves your signed objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | no |  | Name of the S3 bucket. |
| `prefix` | string | no |  | An S3 prefix that you can use to limit responses to those that begin with the specified prefix. |

### S3SignedObject

- Kind: structure
- The Amazon S3 bucket name and key where Signer saved your signed code image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | no |  | Name of the S3 bucket. |
| `key` | string | no |  | Key name that uniquely identifies a signed code image in your bucket. |

### S3Source

- Kind: structure
- Information about the Amazon S3 bucket where you saved your unsigned code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes |  | Name of the S3 bucket. |
| `key` | string | yes |  | Key name of the bucket object that contains your unsigned code. |
| `version` | string | yes |  | Version of your source image in your version enabled S3 bucket. |

### ServiceLimitExceededException

- Kind: structure (error, client, HTTP 402)
- The client is making a request that exceeds service limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### SignatureValidityPeriod

- Kind: structure
- The validity period for a signing job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | integer | no | model default `0` | The numerical value of the time unit for signature validity. |
| `type` | [ValidityType](shapes-1.md#validitytype) | no |  | The time unit for signature validity. |

### SignedObject

- Kind: structure
- Points to an `S3SignedObject` object that contains information about your signed code image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3SignedObject](shapes-1.md#s3signedobject) | no |  | The `S3SignedObject`. |

### SigningConfiguration

- Kind: structure
- The configuration of a signing operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionAlgorithmOptions` | [EncryptionAlgorithmOptions](shapes-1.md#encryptionalgorithmoptions) | yes |  | The encryption algorithm options that are available for a code-signing job. |
| `hashAlgorithmOptions` | [HashAlgorithmOptions](shapes-1.md#hashalgorithmoptions) | yes |  | The hash algorithm options that are available for a code-signing job. |

### SigningConfigurationOverrides

- Kind: structure
- A signing configuration that overrides the default encryption or hash algorithm of a signing job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionAlgorithm` | [EncryptionAlgorithm](shapes-1.md#encryptionalgorithm) | no |  | A specified override of the default encryption algorithm that is used in a code-signing job. |
| `hashAlgorithm` | [HashAlgorithm](shapes-1.md#hashalgorithm) | no |  | A specified override of the default hash algorithm that is used in a code-signing job. |

### SigningImageFormat

- Kind: structure
- The image format of a AWS Signer platform or profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `supportedFormats` | list<[ImageFormat](shapes-1.md#imageformat)> | yes |  | The supported formats of a signing image. |
| `defaultFormat` | [ImageFormat](shapes-1.md#imageformat) | yes |  | The default format of a signing image. |

### SigningJob

- Kind: structure
- Contains information about a signing job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | no |  | The ID of the signing job. |
| `source` | [Source](shapes-1.md#source) | no |  | A `Source` that contains information about a signing job's code image source. |
| `signedObject` | [SignedObject](shapes-1.md#signedobject) | no |  | A `SignedObject` structure that contains information about a signing job's signed code image. |
| `signingMaterial` | [SigningMaterial](shapes-1.md#signingmaterial) | no |  | A `SigningMaterial` object that contains the Amazon Resource Name (ARN) of the certificate used for the signing job. |
| `createdAt` | timestamp | no |  | The date and time that the signing job was created. |
| `status` | [SigningStatus](shapes-1.md#signingstatus) | no |  | The status of the signing job. |
| `isRevoked` | boolean | no | model default `false` | Indicates whether the signing job is revoked. |
| `profileName` | string | no | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The name of the signing profile that created a signing job. |
| `profileVersion` | string | no | length 10..10; pattern `^[a-zA-Z0-9]{10}$` | The version of the signing profile that created a signing job. |
| `platformId` | string | no |  | The unique identifier for a signing platform. |
| `platformDisplayName` | string | no |  | The name of a signing platform. |
| `signatureExpiresAt` | timestamp | no |  | The time when the signature of a signing job expires. |
| `jobOwner` | string | no | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID of the job owner. |
| `jobInvoker` | string | no | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID of the job invoker. |

### SigningJobRevocationRecord

- Kind: structure
- Revocation information for a signing job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no |  | A caller-supplied reason for revocation. |
| `revokedAt` | timestamp | no |  | The time of revocation. |
| `revokedBy` | string | no |  | The identity of the revoker. |

### SigningMaterial

- Kind: structure
- The ACM certificate that is used to sign your code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateArn` | string | yes |  | The Amazon Resource Name (ARN) of the certificates that is used to sign your code. |

### SigningPlatform

- Kind: structure
- Contains information about the signing configurations and parameters that are used to perform a code-signing job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `platformId` | string | no |  | The ID of a signing platform. |
| `displayName` | string | no |  | The display name of a signing platform. |
| `partner` | string | no |  | Any partner entities linked to a signing platform. |
| `target` | string | no |  | The types of targets that can be signed by a signing platform. |
| `category` | [Category](shapes-1.md#category) | no |  | The category of a signing platform. |
| `signingConfiguration` | [SigningConfiguration](shapes-1.md#signingconfiguration) | no |  | The configuration of a signing platform. This includes the designated hash algorithm and encryption algorithm of a signing platform. |
| `signingImageFormat` | [SigningImageFormat](shapes-1.md#signingimageformat) | no |  |  |
| `maxSizeInMB` | integer | no | model default `0` | The maximum size (in MB) of code that can be signed by a signing platform. |
| `revocationSupported` | boolean | no | model default `false` | Indicates whether revocation is supported for the platform. |

### SigningPlatformOverrides

- Kind: structure
- Any overrides that are applied to the signing configuration of a signing platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signingConfiguration` | [SigningConfigurationOverrides](shapes-1.md#signingconfigurationoverrides) | no |  | A signing configuration that overrides the default encryption or hash algorithm of a signing job. |
| `signingImageFormat` | [ImageFormat](shapes-1.md#imageformat) | no |  | A signed image is a JSON object. When overriding the default signing platform configuration, a customer can select either of two signing formats, `JSONEmbedded` or `JSONDetached`. (A third format value, `JSON`, is reserved for future use.) With `JSONEmbedded`, the signing image has the payload embedded in it. With `JSONDetached`, the payload is not be embedded in the signing image. |

### SigningProfile

- Kind: structure
- Contains information about the ACM certificates and signing configuration parameters that can be used by a given code signing user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileName` | string | no | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The name of the signing profile. |
| `profileVersion` | string | no | length 10..10; pattern `^[a-zA-Z0-9]{10}$` | The version of a signing profile. |
| `profileVersionArn` | string | no | length 20..2048 | The ARN of a signing profile, including the profile version. |
| `signingMaterial` | [SigningMaterial](shapes-1.md#signingmaterial) | no |  | The ACM certificate that is available for use by a signing profile. |
| `signatureValidityPeriod` | [SignatureValidityPeriod](shapes-1.md#signaturevalidityperiod) | no |  | The validity period for a signing job created using this signing profile. |
| `platformId` | string | no |  | The ID of a platform that is available for use by a signing profile. |
| `platformDisplayName` | string | no |  | The name of the signing platform. |
| `signingParameters` | map<string, string> | no |  | The parameters that are available for use by a Signer user. |
| `status` | [SigningProfileStatus](shapes-1.md#signingprofilestatus) | no |  | The status of a signing profile. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) for the signing profile. |
| `tags` | map<string, string> | no | length 1..200 | A list of tags associated with the signing profile. |

### SigningProfileRevocationRecord

- Kind: structure
- Revocation information for a signing profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revocationEffectiveFrom` | timestamp | no |  | The time when revocation becomes effective. |
| `revokedAt` | timestamp | no |  | The time when the signing profile was revoked. |
| `revokedBy` | string | no |  | The identity of the revoker. |

### SigningProfileStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Canceled` |  |
| `Revoked` |  |

### SigningStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Failed` |  |
| `Succeeded` |  |

### Source

- Kind: structure
- An `S3Source` object that contains information about the S3 bucket where you saved your unsigned code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Source](shapes-1.md#s3source) | no |  | The `S3Source` object. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Deprecated: Instead of this error, TooManyRequestsException should be used.
- The request was denied due to request throttling.<br>Instead of this error, `TooManyRequestsException` should be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The allowed number of job-signing requests has been exceeded.<br>This error supersedes the error `ThrottlingException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- You signing certificate could not be validated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### ValidityType

- Kind: enum

| Value | Description |
|---|---|
| `DAYS` |  |
| `MONTHS` |  |
| `YEARS` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signer/service/2017-08-25/signer-2017-08-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: the data type `ThrottlingException` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Instead of this error, TooManyRequestsException should be used.").

## Related

- [README](README.md)
