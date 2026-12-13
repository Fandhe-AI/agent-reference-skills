---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json
---

# Amazon Elastic Container Registry data types (ecr) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ecr`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json#L7199-L7209 (shape `ImageTagMutabilityExclusionFilterType`, lines 7199-7209 of the model file, verbatim):

```json
    "com.amazonaws.ecr#ImageTagMutabilityExclusionFilterType": {
      "type": "enum",
      "members": {
        "WILDCARD": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "WILDCARD"
          }
        }
      }
    },
```

## Options / Props

### ArtifactStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ARCHIVED` |  |
| `ACTIVATING` |  |

### ArtifactStatusFilter

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ARCHIVED` |  |
| `ACTIVATING` |  |
| `ANY` |  |

### Attribute

- Kind: structure
- This data type is used in the ImageScanFinding data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The attribute key. |
| `value` | string | no | length 1..256 | The value assigned to the attribute key. |

### AuthorizationData

- Kind: structure
- An object representing authorization data for an Amazon ECR registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationToken` | string | no | pattern `^\S+$` | A base64-encoded string that contains authorization data for the specified Amazon ECR registry. When the string is decoded, it is presented in the format `user:password` for private registry authentication using `docker login`. |
| `expiresAt` | timestamp | no |  | The Unix time in seconds and milliseconds when the authorization token expires. Authorization tokens are valid for 12 hours. |
| `proxyEndpoint` | string | no |  | The registry URL to use for this authorization token in a `docker login` command. The Amazon ECR registry URL format is `https://aws_account_id.dkr.ecr.region.amazonaws.com`. For example, `https://012345678910.dkr.ecr.us-east-1.amazonaws.com`.. |

### AwsEcrContainerImageDetails

- Kind: structure
- The image details of the Amazon ECR container image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `architecture` | string | no |  | The architecture of the Amazon ECR container image. |
| `author` | string | no |  | The image author of the Amazon ECR container image. |
| `imageHash` | string | no |  | The image hash of the Amazon ECR container image. |
| `imageTags` | list<string> | no |  | The image tags attached to the Amazon ECR container image. |
| `platform` | string | no |  | The platform of the Amazon ECR container image. |
| `pushedAt` | timestamp | no |  | The date and time the Amazon ECR container image was pushed. |
| `lastInUseAt` | timestamp | no |  | The most recent date and time a cluster was running the image. |
| `inUseCount` | long | no | range 0.. | The number of Amazon ECS or Amazon EKS clusters currently running the image. |
| `registry` | string | no | pattern `^[0-9]{12}$` | The registry the Amazon ECR container image belongs to. |
| `repositoryName` | string | no | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository the Amazon ECR container image resides in. |

### BlockedByOrganizationPolicyException

- Kind: structure (error, client)
- The operation did not succeed because the account is managed by a organization policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CvssScore

- Kind: structure
- The CVSS score for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseScore` | double | no | model default `0` | The base CVSS score used for the finding. |
| `scoringVector` | string | no |  | The vector string of the CVSS score. |
| `source` | string | no |  | The source of the CVSS score. |
| `version` | string | no |  | The version of CVSS used for the score. |

### CvssScoreAdjustment

- Kind: structure
- Details on adjustments Amazon Inspector made to the CVSS score for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metric` | string | no |  | The metric used to adjust the CVSS score. |
| `reason` | string | no |  | The reason the CVSS score has been adjustment. |

### CvssScoreDetails

- Kind: structure
- Information about the CVSS score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `adjustments` | list<[CvssScoreAdjustment](shapes-1.md#cvssscoreadjustment)> | no |  | An object that contains details about adjustment Amazon Inspector made to the CVSS score. |
| `score` | double | no | model default `0` | The CVSS score. |
| `scoreSource` | string | no |  | The source for the CVSS score. |
| `scoringVector` | string | no |  | The vector for the CVSS score. |
| `version` | string | no |  | The CVSS version used in scoring. |

### DeleteReplication

- Kind: structure
- The delete replication configuration for a replication rule. When delete replication is enabled, the service replicates image deletions and image tag removals in the source registry to the replication destinations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Specifies whether delete replication is enabled. If set to `true`, the service replicates image deletions and image tag removals from the source registry to each replication destination. If set to `false`, the service does not replicate image deletions or image tag removals. |

### DescribeImagesFilter

- Kind: structure
- An object representing a filter on a DescribeImages operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagStatus` | [TagStatus](shapes-1.md#tagstatus) | no |  | The tag status with which to filter your DescribeImages results. You can filter results based on whether they are `TAGGED` or `UNTAGGED`. |
| `imageStatus` | [ImageStatusFilter](shapes-1.md#imagestatusfilter) | no |  | The image status with which to filter your DescribeImages results. Valid values are `ACTIVE`, `ARCHIVED`, and `ACTIVATING`. If not specified, only images with `ACTIVE` status are returned. |

### EmptyUploadException

- Kind: structure (error, client)
- The specified layer upload does not contain any layer parts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### EncryptionConfiguration

- Kind: structure
- The encryption configuration for the repository. This determines how the contents of your repository are encrypted at rest.<br>By default, when no encryption configuration is set or the `AES256` encryption type is used, Amazon ECR uses server-side encryption with Amazon S3-managed encryption keys which encrypts your data at rest using an AES256 encryption algorithm. This does not require any action on your part.<br>For more control over the encryption of the contents of your repository, you can use server-side encryption with Key Management Service key stored in Key Management Service (KMS) to encrypt your images. For more information, see [Amazon ECR encryption at rest](https://docs.aws.amazon.com/AmazonECR/latest/userguide/encryption-at-rest.html) in the Amazon Elastic Container Registry User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | yes |  | The encryption type to use.<br>If you use the `KMS` encryption type, the contents of the repository will be encrypted using server-side encryption with Key Management Service key stored in KMS. When you use KMS to encrypt your data, you can either use the default Amazon Web Services managed KMS key for Amazon ECR, or specify your own KMS key, which you already created.<br>If you use the `KMS_DSSE` encryption type, the contents of the repository will be encrypted with two layers of encryption using server-side encryption with the KMS Management Service key stored in KMS. Similar to the `KMS` encryption type, you can either use the default Amazon Web Services managed KMS key for Amazon ECR, or specify your own KMS key, which you've already created.<br>If you use the `AES256` encryption type, Amazon ECR uses server-side encryption with Amazon S3-managed encryption keys which encrypts the images in the repository using an AES256 encryption algorithm.<br>For more information, see [Amazon ECR encryption at rest](https://docs.aws.amazon.com/AmazonECR/latest/userguide/encryption-at-rest.html) in the Amazon Elastic Container Registry User Guide. |
| `kmsKey` | string | no | length 1..2048 | If you use the `KMS` encryption type, specify the KMS key to use for encryption. The alias, key ID, or full ARN of the KMS key can be specified. The key must exist in the same Region as the repository. If no key is specified, the default Amazon Web Services managed KMS key for Amazon ECR will be used. |

### EncryptionConfigurationForRepositoryCreationTemplate

- Kind: structure
- The encryption configuration to associate with the repository creation template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | yes |  | The encryption type to use.<br>If you use the `KMS` encryption type, the contents of the repository will be encrypted using server-side encryption with Key Management Service key stored in KMS. When you use KMS to encrypt your data, you can either use the default Amazon Web Services managed KMS key for Amazon ECR, or specify your own KMS key, which you already created. For more information, see [Protecting data using server-side encryption with an KMS key stored in Key Management Service (SSE-KMS)](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingKMSEncryption.html) in the Amazon Simple Storage Service Console Developer Guide.<br>If you use the `AES256` encryption type, Amazon ECR uses server-side encryption with Amazon S3-managed encryption keys which encrypts the images in the repository using an AES256 encryption algorithm. For more information, see [Protecting data using server-side encryption with Amazon S3-managed encryption keys (SSE-S3)](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingServerSideEncryption.html) in the Amazon Simple Storage Service Console Developer Guide. |
| `kmsKey` | string | no | length 0..2048; pattern `^$\|arn:aws[a-z0-9-]*:kms:[a-z0-9-]+:[0-9]{12}:key\/[a-z0-9-]+$` | If you use the `KMS` encryption type, specify the KMS key to use for encryption. The full ARN of the KMS key must be specified. The key must exist in the same Region as the repository. If no key is specified, the default Amazon Web Services managed KMS key for Amazon ECR will be used. |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `AES256` |  |
| `KMS` |  |
| `KMS_DSSE` |  |

### ExclusionAlreadyExistsException

- Kind: structure (error, client)
- The specified pull time update exclusion already exists for the registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ExclusionNotFoundException

- Kind: structure (error, client)
- The specified pull time update exclusion was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### FindingSeverity

- Kind: enum

| Value | Description |
|---|---|
| `INFORMATIONAL` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `CRITICAL` |  |
| `UNDEFINED` |  |

### Image

- Kind: structure
- An object representing an Amazon ECR image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry containing the image. |
| `repositoryName` | string | no | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository associated with the image. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | no |  | An object containing the image tag and image digest associated with an image. |
| `imageManifest` | string | no | length 1..4194304 | The image manifest associated with the image. |
| `imageManifestMediaType` | string | no |  | The manifest media type of the image. |

### ImageActionType

- Kind: enum

| Value | Description |
|---|---|
| `EXPIRE` |  |
| `TRANSITION` |  |

### ImageAlreadyExistsException

- Kind: structure (error, client)
- The specified image has already been pushed, and there were no changes to the manifest or image tag after the last push.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### ImageArchivedException

- Kind: structure (error, client)
- The specified image is archived and cannot be scanned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImageDetail

- Kind: structure
- An object that describes an image returned by a DescribeImages operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry to which this image belongs. |
| `repositoryName` | string | no | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to which this image belongs. |
| `imageDigest` | string | no |  | The `sha256` digest of the image manifest. |
| `imageTags` | list<string> | no |  | The list of tags associated with this image. |
| `imageSizeInBytes` | long | no |  | The size, in bytes, of the image in the repository.<br>If the image is a manifest list, this will be the max size of all manifests in the list.<br>Note:<br>Starting with Docker version 1.9, the Docker client compresses image layers before pushing them to a V2 Docker registry. The output of the `docker images` command shows the uncompressed image size. Therefore, Docker might return a larger image than the image shown in the Amazon Web Services Management Console. |
| `imagePushedAt` | timestamp | no |  | The date and time, expressed in standard JavaScript date format, at which the current image was pushed to the repository. |
| `imageScanStatus` | [ImageScanStatus](shapes-1.md#imagescanstatus) | no |  | The current state of the scan. |
| `imageScanFindingsSummary` | [ImageScanFindingsSummary](shapes-1.md#imagescanfindingssummary) | no |  | A summary of the last completed image scan. |
| `imageManifestMediaType` | string | no |  | The media type of the image manifest. |
| `artifactMediaType` | string | no |  | The artifact media type of the image. |
| `lastRecordedPullTime` | timestamp | no |  | The date and time, expressed in standard JavaScript date format, when Amazon ECR recorded the last image pull.<br>Note:<br>Amazon ECR refreshes the last image pull timestamp at least once every 24 hours. For example, if you pull an image once a day then the `lastRecordedPullTime` timestamp will indicate the exact time that the image was last pulled. However, if you pull an image once an hour, because Amazon ECR refreshes the `lastRecordedPullTime` timestamp at least once every 24 hours, the result may not be the exact time that the image was last pulled. |
| `subjectManifestDigest` | string | no |  | The digest of the subject manifest for images that are referrers. |
| `imageStatus` | [ImageStatus](shapes-1.md#imagestatus) | no |  | The current status of the image. |
| `lastArchivedAt` | timestamp | no |  | The date and time, expressed in standard JavaScript date format, when the image was last transitioned to Amazon ECR archive. |
| `lastActivatedAt` | timestamp | no |  | The date and time, expressed in standard JavaScript date format, when the image was last restored from Amazon ECR archive to Amazon ECR standard. |

### ImageDigestDoesNotMatchException

- Kind: structure (error, client)
- The specified image digest does not match the digest that Amazon ECR calculated for the image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImageFailure

- Kind: structure
- An object representing an Amazon ECR image failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | no |  | The image ID associated with the failure. |
| `failureCode` | [ImageFailureCode](shapes-1.md#imagefailurecode) | no |  | The code associated with the failure. |
| `failureReason` | string | no |  | The reason for the failure. |

### ImageFailureCode

- Kind: enum

| Value | Description |
|---|---|
| `InvalidImageDigest` |  |
| `InvalidImageTag` |  |
| `ImageTagDoesNotMatchDigest` |  |
| `ImageNotFound` |  |
| `MissingDigestAndTag` |  |
| `ImageReferencedByManifestList` |  |
| `KmsError` |  |
| `UpstreamAccessDenied` |  |
| `UpstreamTooManyRequests` |  |
| `UpstreamUnavailable` |  |
| `ImageInaccessible` |  |

### ImageIdentifier

- Kind: structure
- An object with identifying information for an image in an Amazon ECR repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageDigest` | string | no |  | The `sha256` digest of the image manifest. |
| `imageTag` | string | no | length 1..300 | The tag used for the image. |

### ImageNotFoundException

- Kind: structure (error, client)
- The image requested does not exist in the specified repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImageReferrer

- Kind: structure
- An object representing an artifact associated with a subject image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `digest` | string | yes |  | The digest of the artifact manifest. |
| `mediaType` | string | yes |  | The media type of the artifact manifest. |
| `artifactType` | string | no | length 1..255 | A string identifying the type of artifact. |
| `size` | long | yes |  | The size, in bytes, of the artifact. |
| `annotations` | map<string, string> | no |  | A map of annotations associated with the artifact. |
| `artifactStatus` | [ArtifactStatus](shapes-1.md#artifactstatus) | no |  | The status of the artifact. Valid values are `ACTIVE`, `ARCHIVED`, or `ACTIVATING`. |

### ImageReplicationStatus

- Kind: structure
- The status of the replication process for an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | no | length 2..25; pattern `^[0-9a-z-]{2,25}$` | The destination Region for the image replication. |
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry to which the image belongs. |
| `status` | [ReplicationStatus](shapes-1.md#replicationstatus) | no |  | The image replication status. |
| `failureCode` | string | no |  | The failure code for a replication that has failed. |

### ImageScanFinding

- Kind: structure
- Contains information about an image scan finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name associated with the finding, usually a CVE number. |
| `description` | string | no |  | The description of the finding. |
| `uri` | string | no |  | A link containing additional details about the security vulnerability. |
| `severity` | [FindingSeverity](shapes-1.md#findingseverity) | no |  | The finding severity. |
| `attributes` | list<[Attribute](shapes-1.md#attribute)> | no | length 0..50 | A collection of attributes of the host from which the finding is generated. |

### ImageScanFindingsSummary

- Kind: structure
- A summary of the last completed image scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageScanCompletedAt` | timestamp | no |  | The time of the last completed image scan. |
| `vulnerabilitySourceUpdatedAt` | timestamp | no |  | The time when the vulnerability data was last scanned. |
| `findingSeverityCounts` | map<[FindingSeverity](shapes-1.md#findingseverity), integer> | no |  | The image vulnerability counts, sorted by severity. |

### ImageScanStatus

- Kind: structure
- The current status of an image scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ScanStatus](shapes-1.md#scanstatus) | no |  | The current state of an image scan. |
| `description` | string | no |  | The description of the image scan status. |

### ImageScanningConfiguration

- Kind: structure
- The image scanning configuration for a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanOnPush` | boolean | no | model default `false` | The setting that determines whether images are scanned after being pushed to a repository. If set to `true`, images will be scanned after being pushed. If this parameter is not specified, it will default to `false` and images will not be scanned unless a scan is manually started with the [API_StartImageScan](https://docs.aws.amazon.com/AmazonECR/latest/APIReference/API_StartImageScan.html) API. |

### ImageSigningStatus

- Kind: structure
- The signing status for an image. Each status corresponds to a signing profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signingProfileArn` | string | no | length 0..200; pattern `^arn:aws(-[a-z]+)*:signer:[a-z0-9-]+:[0-9]{12}:\/signing-profiles\/[a-zA-Z0-9_]{2,}$` | The ARN of the Amazon Web Services Signer signing profile used to sign the image. |
| `failureCode` | string | no |  | The failure code, which is only present if `status` is `FAILED`. |
| `failureReason` | string | no |  | A description of why signing the image failed. This field is only present if `status` is `FAILED`. |
| `status` | [SigningStatus](shapes-1.md#signingstatus) | no |  | The image's signing status. Possible values are:<br>- `IN_PROGRESS` - Signing is currently in progress.<br>- `COMPLETE` - The signature was successfully generated.<br>- `FAILED` - Signing failed. See `failureCode` and `failureReason` for details. |

### ImageStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ARCHIVED` |  |
| `ACTIVATING` |  |

### ImageStatusFilter

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ARCHIVED` |  |
| `ACTIVATING` |  |
| `ANY` |  |

### ImageStorageClassUpdateNotSupportedException

- Kind: structure (error, client)
- The requested image storage class update is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImageTagAlreadyExistsException

- Kind: structure (error, client)
- The specified image is tagged with a tag that already exists. The repository is configured for tag immutability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImageTagMutability

- Kind: enum

| Value | Description |
|---|---|
| `MUTABLE` |  |
| `IMMUTABLE` |  |
| `IMMUTABLE_WITH_EXCLUSION` |  |
| `MUTABLE_WITH_EXCLUSION` |  |

### ImageTagMutabilityExclusionFilter

- Kind: structure
- A filter that specifies which image tags should be excluded from the repository's image tag mutability setting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterType` | [ImageTagMutabilityExclusionFilterType](shapes-1.md#imagetagmutabilityexclusionfiltertype) | yes |  | The type of filter to apply for excluding image tags from mutability settings. |
| `filter` | string | yes | length 1..128; pattern `^[0-9a-zA-Z._*-]{1,128}$` | The filter value used to match image tags for exclusion from mutability settings. |

### ImageTagMutabilityExclusionFilterType

- Kind: enum

| Value | Description |
|---|---|
| `WILDCARD` |  |

### InvalidLayerException

- Kind: structure (error, client)
- The layer digest calculation performed by Amazon ECR upon receipt of the image layer does not match the digest specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### InvalidLayerPartException

- Kind: structure (error, client)
- The layer part size is not valid, or the first byte specified is not consecutive to the last byte of a previous layer part upload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The registry ID associated with the exception. |
| `repositoryName` | string | no | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the exception. |
| `uploadId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID associated with the exception. |
| `lastValidByteReceived` | long | no | range 0.. | The last valid byte received from the layer part upload that is associated with the exception. |
| `message` | string | no |  | The error message associated with the exception. |

### InvalidParameterException

- Kind: structure (error, client)
- The specified parameter is invalid. Review the available parameters for the API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### InvalidTagParameterException

- Kind: structure (error, client)
- An invalid parameter has been specified. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsException

- Kind: structure (error, client)
- The operation failed due to a KMS exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `kmsError` | string | no |  | The error code returned by KMS. |

### Layer

- Kind: structure
- An object representing an Amazon ECR image layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `layerDigest` | string | no | pattern `^[a-zA-Z0-9-_+.]+:[a-fA-F0-9]+$` | The `sha256` digest of the image layer. |
| `layerAvailability` | [LayerAvailability](shapes-1.md#layeravailability) | no |  | The availability status of the image layer. |
| `layerSize` | long | no |  | The size, in bytes, of the image layer. |
| `mediaType` | string | no |  | The media type of the layer, such as `application/vnd.docker.image.rootfs.diff.tar.gzip` or `application/vnd.oci.image.layer.v1.tar+gzip`. |

### LayerAlreadyExistsException

- Kind: structure (error, client)
- The image layer already exists in the associated repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### LayerAvailability

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `UNAVAILABLE` |  |
| `ARCHIVED` |  |

### LayerFailure

- Kind: structure
- An object representing an Amazon ECR image layer failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `layerDigest` | string | no | length 0..1000 | The layer digest associated with the failure. |
| `failureCode` | [LayerFailureCode](shapes-1.md#layerfailurecode) | no |  | The failure code associated with the failure. |
| `failureReason` | string | no |  | The reason for the failure. |

### LayerFailureCode

- Kind: enum

| Value | Description |
|---|---|
| `InvalidLayerDigest` |  |
| `MissingLayerDigest` |  |

### LayerInaccessibleException

- Kind: structure (error, client)
- The specified layer is not available because it is not associated with an image. Unassociated image layers may be cleaned up at any time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### LayerPartTooSmallException

- Kind: structure (error, client)
- Layer parts must be at least 5 MiB in size.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### LayersNotFoundException

- Kind: structure (error, client)
- The specified layers could not be found, or the specified layer is not valid for this repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### LifecyclePolicyNotFoundException

- Kind: structure (error, client)
- The lifecycle policy could not be found, and no policy is set to the repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LifecyclePolicyPreviewFilter

- Kind: structure
- The filter for the lifecycle policy preview.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagStatus` | [TagStatus](shapes-1.md#tagstatus) | no |  | The tag status of the image. |

### LifecyclePolicyPreviewInProgressException

- Kind: structure (error, client)
- The previous lifecycle policy preview request has not completed. Wait and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LifecyclePolicyPreviewNotFoundException

- Kind: structure (error, client)
- There is no dry run for this repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LifecyclePolicyPreviewResult

- Kind: structure
- The result of the lifecycle policy preview.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageTags` | list<string> | no |  | The list of tags associated with this image. |
| `imageDigest` | string | no |  | The `sha256` digest of the image manifest. |
| `imagePushedAt` | timestamp | no |  | The date and time, expressed in standard JavaScript date format, at which the current image was pushed to the repository. |
| `action` | [LifecyclePolicyRuleAction](shapes-1.md#lifecyclepolicyruleaction) | no |  | The type of action to be taken. |
| `appliedRulePriority` | integer | no | range 1.. | The priority of the applied rule. |
| `storageClass` | [LifecyclePolicyStorageClass](shapes-1.md#lifecyclepolicystorageclass) | no |  | The storage class of the image. |

### LifecyclePolicyPreviewStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `EXPIRED` |  |
| `FAILED` |  |

### LifecyclePolicyPreviewSummary

- Kind: structure
- The summary of the lifecycle policy preview request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expiringImageTotalCount` | integer | no | range 0.. | The number of expiring images. |
| `transitioningImageTotalCounts` | list<[TransitioningImageTotalCount](shapes-1.md#transitioningimagetotalcount)> | no |  | The total count of images that will be transitioned to each storage class. This field is only present if at least one image will be transitoned in the summary. |

### LifecyclePolicyRuleAction

- Kind: structure
- The type of action to be taken.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ImageActionType](shapes-1.md#imageactiontype) | no |  | The type of action to be taken. |
| `targetStorageClass` | [LifecyclePolicyTargetStorageClass](shapes-1.md#lifecyclepolicytargetstorageclass) | no |  | The target storage class for the action. This is only present when the `type` is `TRANSITION.` |

### LifecyclePolicyStorageClass

- Kind: enum

| Value | Description |
|---|---|
| `ARCHIVE` |  |
| `STANDARD` |  |

### LifecyclePolicyTargetStorageClass

- Kind: enum

| Value | Description |
|---|---|
| `ARCHIVE` |  |

### LimitExceededException

- Kind: structure (error, client)
- The operation did not succeed because it would have exceeded a service limit for your account. For more information, see [Amazon ECR service quotas](https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html) in the Amazon Elastic Container Registry User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### ListImageReferrersFilter

- Kind: structure
- An object representing a filter on a ListImageReferrers operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `artifactTypes` | list<string> | no | length 0..5 | The artifact types with which to filter your ListImageReferrers results. |
| `artifactStatus` | [ArtifactStatusFilter](shapes-1.md#artifactstatusfilter) | no |  | The artifact status with which to filter your ListImageReferrers results. Valid values are `ACTIVE`, `ARCHIVED`, `ACTIVATING`, or `ANY`. If not specified, only artifacts with `ACTIVE` status are returned. |

### ListImagesFilter

- Kind: structure
- An object representing a filter on a ListImages operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagStatus` | [TagStatus](shapes-1.md#tagstatus) | no |  | The tag status with which to filter your ListImages results. |
| `imageStatus` | [ImageStatusFilter](shapes-1.md#imagestatusfilter) | no |  | The image status with which to filter your ListImages results. Valid values are `ACTIVE`, `ARCHIVED`, and `ACTIVATING`. If not specified, only images with `ACTIVE` status are returned. |

### PullThroughCacheRule

- Kind: structure
- The details of a pull through cache rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ecrRepositoryPrefix` | string | no | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The Amazon ECR repository prefix associated with the pull through cache rule. |
| `upstreamRegistryUrl` | string | no |  | The upstream registry URL associated with the pull through cache rule. |
| `createdAt` | timestamp | no |  | The date and time the pull through cache was created. |
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry the pull through cache rule is associated with. |
| `credentialArn` | string | no | length 50..612; pattern `^arn:aws(-\w+)*:secretsmanager:[a-zA-Z0-9-:]+:secret:ecr\-pullthroughcache\/[a-zA-Z0-9\/_+=.@-]+$` | The ARN of the Secrets Manager secret associated with the pull through cache rule. |
| `customRoleArn` | string | no | length 0..2048 | The ARN of the IAM role associated with the pull through cache rule. |
| `upstreamRoleArn` | string | no | length 0..2048 | The ARN of the IAM role that Amazon ECR assumes to authenticate to the Amazon ECR Public Premium upstream registry. |
| `upstreamRepositoryPrefix` | string | no | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The upstream repository prefix associated with the pull through cache rule. |
| `upstreamRegistry` | [UpstreamRegistry](shapes-1.md#upstreamregistry) | no |  | The name of the upstream source registry associated with the pull through cache rule. |
| `updatedAt` | timestamp | no |  | The date and time, in JavaScript date format, when the pull through cache rule was last updated. |

### PullThroughCacheRuleAlreadyExistsException

- Kind: structure (error, client)
- A pull through cache rule with these settings already exists for the private registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PullThroughCacheRuleNotFoundException

- Kind: structure (error, client)
- The pull through cache rule was not found. Specify a valid pull through cache rule and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RCTAppliedFor

- Kind: enum

| Value | Description |
|---|---|
| `REPLICATION` |  |
| `PULL_THROUGH_CACHE` |  |
| `CREATE_ON_PUSH` |  |

### Recommendation

- Kind: structure
- Details about the recommended course of action to remediate the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no |  | The URL address to the CVE remediation recommendations. |
| `text` | string | no |  | The recommended course of action to remediate the finding. |

### ReferencedImagesNotFoundException

- Kind: structure (error, client)
- The manifest list is referencing an image that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RegistryPolicyNotFoundException

- Kind: structure (error, client)
- The registry doesn't have an associated registry policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RegistryScanningConfiguration

- Kind: structure
- The scanning configuration for a private registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanType` | [ScanType](shapes-1.md#scantype) | no |  | The type of scanning configured for the registry. |
| `rules` | list<[RegistryScanningRule](shapes-1.md#registryscanningrule)> | no | length 0..2 | The scanning rules associated with the registry. |

### RegistryScanningRule

- Kind: structure
- The details of a scanning rule for a private registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanFrequency` | [ScanFrequency](shapes-1.md#scanfrequency) | yes |  | The frequency that scans are performed at for a private registry. When the `ENHANCED` scan type is specified, the supported scan frequencies are `CONTINUOUS_SCAN` and `SCAN_ON_PUSH`. When the `BASIC` scan type is specified, the `SCAN_ON_PUSH` scan frequency is supported. If scan on push is not specified, then the `MANUAL` scan frequency is set by default. |
| `repositoryFilters` | list<[ScanningRepositoryFilter](shapes-1.md#scanningrepositoryfilter)> | yes | length 0..100 | The repository filters associated with the scanning configuration for a private registry. |

### Remediation

- Kind: structure
- Information on how to remediate a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendation` | [Recommendation](shapes-1.md#recommendation) | no |  | An object that contains information about the recommended course of action to remediate the finding. |

### ReplicationBackfillInProgressException

- Kind: structure (error, client)
- A replication backfill is already in progress for the specified destination Region. This occurs because only one replication backfill can be in progress for a given destination Region at a time. Wait for the in progress backfill to reach a terminal status, or stop it with the StopReplicationBackfill operation, before starting another one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### ReplicationBackfillInvalidStatusException

- Kind: structure (error, client)
- The requested operation can't be performed on the replication backfill because it is not in a valid status for that operation. For example, you can't stop a replication backfill that has already reached a terminal status. Use the DescribeReplicationBackfillResults operation to check the current status before retrying.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### ReplicationBackfillNotFoundException

- Kind: structure (error, client)
- The specified replication backfill could not be found. Check the specified replication backfill ID and ensure that you are operating on the correct registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### ReplicationBackfillProgress

- Kind: structure
- An object representing the progress of a replication backfill, including the total, completed, and failed replication counts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalReplicationCount` | integer | yes | range 0.. | The total number of replications that the backfill will perform. Each image and tag combination is counted as a single replication. |
| `completedReplicationCount` | integer | yes | range 0.. | The number of replications that have completed successfully. |
| `failedReplicationCount` | integer | yes | range 0.. | The number of replications that have failed. |
| `failureCodes` | list<string> | yes |  | The distinct failure codes for the replications that have failed. Each failure code appears at most once, regardless of how many replications failed with that code. |

### ReplicationBackfillResult

- Kind: structure
- An object representing the result of a single replication during a replication backfill. Each image and tag combination is replicated as a single replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that contains the image. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | yes |  | An object with identifying information for the image. |
| `status` | [ReplicationBackfillResultStatus](shapes-1.md#replicationbackfillresultstatus) | yes |  | The replication status of the image. |
| `failureCode` | string | no |  | The failure code for a replication that has failed. |
| `subImageFailureCodes` | list<string> | no |  | The distinct failure codes for the images referenced by a manifest list that failed to replicate. Each failure code appears at most once, regardless of how many referenced images failed with that code. This field is present only when the image is a manifest list. |

### ReplicationBackfillResultStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `FAILED` |  |

### ReplicationBackfillStatus

- Kind: enum

| Value | Description |
|---|---|
| `PREPARING` |  |
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `FAILED` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### ReplicationBackfillSummary

- Kind: structure
- An object representing a summary of a replication backfill, including its status, destination, progress, and start and end times.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `replicationBackfillId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the replication backfill. |
| `destination` | [ReplicationDestination](shapes-1.md#replicationdestination) | yes |  | The destination Region and registry to which the images are replicated. |
| `status` | [ReplicationBackfillStatus](shapes-1.md#replicationbackfillstatus) | yes |  | The current status of the replication backfill. |
| `failureCode` | string | no |  | The failure code for a replication backfill that has failed. |
| `progress` | [ReplicationBackfillProgress](shapes-1.md#replicationbackfillprogress) | no |  | The progress of the replication backfill, including the total, completed, and failed replication counts. This value is `null` until the replication backfill finishes preparing the set of images to replicate. It is therefore `null` while the replication backfill is `PREPARING`, and remains `null` if the replication backfill is stopped before preparation completes. |
| `startedAt` | timestamp | yes |  | The date and time, in JavaScript date format, when the replication backfill was started. |
| `endedAt` | timestamp | no |  | The date and time, in JavaScript date format, when the replication backfill ended. This value is `null` while the replication backfill is still in progress. |

### ReplicationConfiguration

- Kind: structure
- The replication configuration for a registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rules` | list<[ReplicationRule](shapes-1.md#replicationrule)> | yes | length 0..25 | An array of objects representing the replication destinations and repository filters for a replication configuration. |

### ReplicationDestination

- Kind: structure
- An array of objects representing the destination for a replication rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | yes | length 2..25; pattern `^[0-9a-z-]{2,25}$` | The Region to replicate to. |
| `registryId` | string | yes | pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the Amazon ECR private registry to replicate to. When configuring cross-Region replication within your own registry, specify your own account ID. |

### ReplicationRule

- Kind: structure
- An array of objects representing the replication destinations and repository filters for a replication configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinations` | list<[ReplicationDestination](shapes-1.md#replicationdestination)> | yes | length 0..100 | An array of objects representing the destination for a replication rule. |
| `repositoryFilters` | list<[RepositoryFilter](shapes-1.md#repositoryfilter)> | no | length 1..100 | An array of objects representing the filters for a replication rule. Specifying a repository filter for a replication rule provides a method for controlling which repositories in a private registry are replicated. |
| `deleteReplication` | [DeleteReplication](shapes-1.md#deletereplication) | no |  | The delete replication settings for the replication rule. When delete replication is enabled, the service replicates image deletions and image tag removals from the source registry to the replication destinations. If you do not specify this parameter, the service does not replicate image deletions or image tag removals for the replication rule. |

### ReplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `FAILED` |  |

### Repository

- Kind: structure
- An object representing a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryArn` | string | no |  | The Amazon Resource Name (ARN) that identifies the repository. The ARN contains the `arn:aws:ecr` namespace, followed by the region of the repository, Amazon Web Services account ID of the repository owner, and repository name. For example, `arn:aws:ecr:region:012345678910:repository/repository-name`. |
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository. |
| `repositoryName` | string | no | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository. |
| `repositoryUri` | string | no |  | The URI for the repository. You can use this URI for container image `push` and `pull` operations. |
| `createdAt` | timestamp | no |  | The date and time, in JavaScript date format, when the repository was created. |
| `imageTagMutability` | [ImageTagMutability](shapes-1.md#imagetagmutability) | no |  | The tag mutability setting for the repository. |
| `imageTagMutabilityExclusionFilters` | list<[ImageTagMutabilityExclusionFilter](shapes-1.md#imagetagmutabilityexclusionfilter)> | no | length 1..5 | A list of filters that specify which image tags are excluded from the repository's image tag mutability setting. |
| `imageScanningConfiguration` | [ImageScanningConfiguration](shapes-1.md#imagescanningconfiguration) | no |  |  |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration for the repository. This determines how the contents of your repository are encrypted at rest. |

### RepositoryAlreadyExistsException

- Kind: structure (error, client)
- The specified repository already exists in the specified registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### RepositoryCreationTemplate

- Kind: structure
- The details of the repository creation template associated with the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | string | no | length 1..256; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The repository namespace prefix associated with the repository creation template. |
| `description` | string | no | length 0..256 | The description associated with the repository creation template. |
| `encryptionConfiguration` | [EncryptionConfigurationForRepositoryCreationTemplate](shapes-1.md#encryptionconfigurationforrepositorycreationtemplate) | no |  | The encryption configuration associated with the repository creation template. |
| `resourceTags` | list<[Tag](shapes-1.md#tag)> | no |  | The metadata to apply to the repository to help you categorize and organize. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `imageTagMutability` | [ImageTagMutability](shapes-1.md#imagetagmutability) | no |  | The tag mutability setting for the repository. If this parameter is omitted, the default setting of `MUTABLE` will be used which will allow image tags to be overwritten. If `IMMUTABLE` is specified, all image tags within the repository will be immutable which will prevent them from being overwritten. |
| `imageTagMutabilityExclusionFilters` | list<[ImageTagMutabilityExclusionFilter](shapes-1.md#imagetagmutabilityexclusionfilter)> | no | length 1..5 | A list of filters that specify which image tags are excluded from the repository creation template's image tag mutability setting. |
| `repositoryPolicy` | string | no | length 0..10240 | The repository policy to apply to repositories created using the template. A repository policy is a permissions policy associated with a repository to control access permissions. |
| `lifecyclePolicy` | string | no | length 0..30720 | The lifecycle policy to use for repositories created using the template. |
| `appliedFor` | list<[RCTAppliedFor](shapes-1.md#rctappliedfor)> | no |  | A list of enumerable Strings representing the repository creation scenarios that this template will apply towards. The supported scenarios are PULL_THROUGH_CACHE, REPLICATION, and CREATE_ON_PUSH |
| `customRoleArn` | string | no | length 0..2048 | The ARN of the role to be assumed by Amazon ECR. Amazon ECR will assume your supplied role when the customRoleArn is specified. When this field isn't specified, Amazon ECR will use the service-linked role for the repository creation template. |
| `createdAt` | timestamp | no |  | The date and time, in JavaScript date format, when the repository creation template was created. |
| `updatedAt` | timestamp | no |  | The date and time, in JavaScript date format, when the repository creation template was last updated. |

### RepositoryFilter

- Kind: structure
- The filter settings used with image replication. Specifying a repository filter to a replication rule provides a method for controlling which repositories in a private registry are replicated. If no filters are added, the contents of all repositories are replicated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | string | yes | length 2..256; pattern `^(?:[a-z0-9]+(?:[._-][a-z0-9]*)*/)*[a-z0-9]*(?:[._-][a-z0-9]*)*$` | The repository filter details. When the `PREFIX_MATCH` filter type is specified, this value is required and should be the repository name prefix to configure replication for. |
| `filterType` | [RepositoryFilterType](shapes-1.md#repositoryfiltertype) | yes |  | The repository filter type. The only supported value is `PREFIX_MATCH`, which is a repository name prefix specified with the `filter` parameter. |

### RepositoryFilterType

- Kind: enum

| Value | Description |
|---|---|
| `PREFIX_MATCH` |  |

### RepositoryNotEmptyException

- Kind: structure (error, client)
- The specified repository contains images. To delete a repository that contains images, you must force the deletion with the `force` parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### RepositoryNotFoundException

- Kind: structure (error, client)
- The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### RepositoryPolicyNotFoundException

- Kind: structure (error, client)
- The specified repository and registry combination does not have an associated repository policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### RepositoryScanningConfiguration

- Kind: structure
- The details of the scanning configuration for a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryArn` | string | no |  | The ARN of the repository. |
| `repositoryName` | string | no | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository. |
| `scanOnPush` | boolean | no | model default `false` | Whether or not scan on push is configured for the repository. |
| `scanFrequency` | [ScanFrequency](shapes-1.md#scanfrequency) | no |  | The scan frequency for the repository. |
| `appliedScanFilters` | list<[ScanningRepositoryFilter](shapes-1.md#scanningrepositoryfilter)> | no | length 0..100 | The scan filters applied to the repository. |

### RepositoryScanningConfigurationFailure

- Kind: structure
- The details about any failures associated with the scanning configuration of a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository. |
| `failureCode` | [ScanningConfigurationFailureCode](shapes-1.md#scanningconfigurationfailurecode) | no |  | The failure code. |
| `failureReason` | string | no |  | The reason for the failure. |

### Resource

- Kind: structure
- Details about the resource involved in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `details` | [ResourceDetails](shapes-1.md#resourcedetails) | no |  | An object that contains details about the resource involved in a finding. |
| `id` | string | no |  | The ID of the resource. |
| `tags` | map<string, string> | no |  | The tags attached to the resource. |
| `type` | string | no |  | The type of resource. |

### ResourceDetails

- Kind: structure
- Contains details about the resource involved in the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsEcrContainerImage` | [AwsEcrContainerImageDetails](shapes-1.md#awsecrcontainerimagedetails) | no |  | An object that contains details about the Amazon ECR container image involved in the finding. |

### ScanFrequency

- Kind: enum

| Value | Description |
|---|---|
| `SCAN_ON_PUSH` |  |
| `CONTINUOUS_SCAN` |  |
| `MANUAL` |  |

### ScanNotFoundException

- Kind: structure (error, client)
- The specified image scan could not be found. Ensure that image scanning is enabled on the repository and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ScanStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `FAILED` |  |
| `UNSUPPORTED_IMAGE` |  |
| `ACTIVE` |  |
| `PENDING` |  |
| `SCAN_ELIGIBILITY_EXPIRED` |  |
| `FINDINGS_UNAVAILABLE` |  |
| `LIMIT_EXCEEDED` |  |
| `IMAGE_ARCHIVED` |  |
| `IMAGE_SIZE_EXCEEDED` |  |

### ScanType

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `ENHANCED` |  |

### ScanningConfigurationFailureCode

- Kind: enum

| Value | Description |
|---|---|
| `REPOSITORY_NOT_FOUND` |  |

### ScanningRepositoryFilter

- Kind: structure
- The details of a scanning repository filter. For more information on how to use filters, see [Using filters](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html#image-scanning-filters) in the Amazon Elastic Container Registry User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | string | yes | length 1..255; pattern `^[a-z0-9*](?:[._\-/a-z0-9*]?[a-z0-9*]+)*$` | The filter to use when scanning. |
| `filterType` | [ScanningRepositoryFilterType](shapes-1.md#scanningrepositoryfiltertype) | yes |  | The type associated with the filter. |

### ScanningRepositoryFilterType

- Kind: enum

| Value | Description |
|---|---|
| `WILDCARD` |  |

### ScoreDetails

- Kind: structure
- Information about the Amazon Inspector score given to a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cvss` | [CvssScoreDetails](shapes-1.md#cvssscoredetails) | no |  | An object that contains details about the CVSS score given to a finding. |

### SecretNotFoundException

- Kind: structure (error, client)
- The ARN of the secret specified in the pull through cache rule was not found. Update the pull through cache rule with a valid secret ARN and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServerException

- Kind: structure (error, server)
- These errors are usually caused by a server-side issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### SigningConfiguration

- Kind: structure
- The signing configuration for a registry, which specifies rules for automatically signing images when pushed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rules` | list<[SigningRule](shapes-1.md#signingrule)> | yes | length 0..10 | A list of signing rules. Each rule defines a signing profile and optional repository filters that determine which images are automatically signed. Maximum of 10 rules. |

### SigningConfigurationNotFoundException

- Kind: structure (error, client)
- The specified signing configuration was not found. This occurs when attempting to retrieve or delete a signing configuration that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### SigningRepositoryFilter

- Kind: structure
- A repository filter used to determine which repositories have their images automatically signed on push. Each filter consists of a filter type and filter value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | string | yes | length 1..256; pattern `^(?:[a-z0-9*]+(?:[._-][a-z0-9*]+)*/)*[a-z0-9*]+(?:[._-][a-z0-9*]+)*$` | The filter value used to match repository names. When using `WILDCARD_MATCH`, the `*` character matches any sequence of characters.<br>Examples:<br>- `myapp/*` - Matches all repositories starting with `myapp/`<br>- `*/production` - Matches all repositories ending with `/production`<br>- `*prod*` - Matches all repositories containing `prod` |
| `filterType` | [SigningRepositoryFilterType](shapes-1.md#signingrepositoryfiltertype) | yes |  | The type of filter to apply. Currently, only `WILDCARD_MATCH` is supported, which uses wildcard patterns to match repository names. |

### SigningRepositoryFilterType

- Kind: enum
- The type of filter to use when determining which repositories should have their images automatically signed.

| Value | Description |
|---|---|
| `WILDCARD_MATCH` |  |

### SigningRule

- Kind: structure
- A signing rule that specifies a signing profile and optional repository filters. When an image is pushed to a matching repository, a signing job is created using the specified profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signingProfileArn` | string | yes | length 0..200; pattern `^arn:aws(-[a-z]+)*:signer:[a-z0-9-]+:[0-9]{12}:\/signing-profiles\/[a-zA-Z0-9_]{2,}$` | The ARN of the Amazon Web Services Signer signing profile to use for signing images that match this rule. For more information about signing profiles, see [Signing profiles](https://docs.aws.amazon.com/signer/latest/developerguide/signing-profiles.html) in the Amazon Web Services Signer Developer Guide. |
| `repositoryFilters` | list<[SigningRepositoryFilter](shapes-1.md#signingrepositoryfilter)> | no | length 1..100 | A list of repository filters that determine which repositories have their images signed on push. If no filters are specified, all images pushed to the registry are signed using the rule's signing profile. Maximum of 100 filters per rule. |

### SigningStatus

- Kind: enum
- The image signing status. Possible values include `IN_PROGRESS`, `COMPLETE`, and `FAILED`.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `FAILED` |  |

### SubjectIdentifier

- Kind: structure
- An object that identifies an image subject.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageDigest` | string | yes |  | The digest of the image. |

### Tag

- Kind: structure
- The metadata to apply to a resource to help you categorize and organize them. Each tag consists of a key and a value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes |  | One part of a key-value pair that make up a tag. A `key` is a general label that acts like a category for more specific tag values. |
| `Value` | string | yes |  | A `value` acts as a descriptor within a tag category (key). |

### TagStatus

- Kind: enum

| Value | Description |
|---|---|
| `TAGGED` |  |
| `UNTAGGED` |  |
| `ANY` |  |

### TargetStorageClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `ARCHIVE` |  |

### TemplateAlreadyExistsException

- Kind: structure (error, client)
- The repository creation template already exists. Specify a unique prefix and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TemplateNotFoundException

- Kind: structure (error, client)
- The specified repository creation template can't be found. Verify the registry ID and prefix and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyTagsException

- Kind: structure (error, client)
- The list of tags on the repository is over the limit. The maximum number of tags that can be applied to a repository is 50.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TransitioningImageTotalCount

- Kind: structure
- The total count of images transitioning to a storage class.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetStorageClass` | [LifecyclePolicyTargetStorageClass](shapes-1.md#lifecyclepolicytargetstorageclass) | no |  | The target storage class. |
| `imageTotalCount` | integer | no | range 0.. | The total number of images transitioning to the storage class. |

### UnableToAccessSecretException

- Kind: structure (error, client)
- The secret is unable to be accessed. Verify the resource permissions for the secret and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnableToDecryptSecretValueException

- Kind: structure (error, client)
- The secret is accessible but is unable to be decrypted. Verify the resource permisisons and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnableToGetUpstreamImageException

- Kind: structure (error, client)
- The image or images were unable to be pulled using the pull through cache rule. This is usually caused because of an issue with the Secrets Manager secret containing the credentials for the upstream registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnableToGetUpstreamLayerException

- Kind: structure (error, client)
- There was an issue getting the upstream layer matching the pull through cache rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnableToListUpstreamImageReferrersException

- Kind: structure (error, client)
- The referrer or referrers were unable to be listed using the pull through cache rule. This is usually caused because of an issue with the Secrets Manager secret containing the credentials for the upstream registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedImageTypeException

- Kind: structure (error, client)
- The image is of a type that cannot be scanned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedUpstreamRegistryException

- Kind: structure (error, client)
- The specified upstream registry isn't supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UploadNotFoundException

- Kind: structure (error, client)
- The upload could not be found, or the specified upload ID is not valid for this repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### UpstreamRegistry

- Kind: enum

| Value | Description |
|---|---|
| `ecr` |  |
| `ecr-public` |  |
| `ecr-public-premium` |  |
| `quay` |  |
| `k8s` |  |
| `docker-hub` |  |
| `github-container-registry` |  |
| `azure-container-registry` |  |
| `gitlab-container-registry` |  |
| `chainguard` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- There was an exception validating this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### VulnerablePackage

- Kind: structure
- Information on the vulnerable package identified by a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arch` | string | no |  | The architecture of the vulnerable package. |
| `epoch` | integer | no |  | The epoch of the vulnerable package. |
| `filePath` | string | no |  | The file path of the vulnerable package. |
| `name` | string | no |  | The name of the vulnerable package. |
| `packageManager` | string | no |  | The package manager of the vulnerable package. |
| `release` | string | no |  | The release of the vulnerable package. |
| `sourceLayerHash` | string | no |  | The source layer hash of the vulnerable package. |
| `version` | string | no |  | The version of the vulnerable package. |
| `fixedInVersion` | string | no |  | The version of the package that contains the vulnerability fix. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
