---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ecr-public/service/2020-10-30/ecr-public-2020-10-30.json
---

# Amazon Elastic Container Registry Public data types (ecr-public)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ecr-public`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ecr-public/service/2020-10-30/ecr-public-2020-10-30.json#L2628-L2639 (shape `EmptyUploadException`, lines 2628-2639 of the model file, verbatim):

```json
    "com.amazonaws.ecrpublic#EmptyUploadException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.ecrpublic#ExceptionMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The specified layer upload doesn't contain any layer parts.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AssociatedRepository

- Kind: structure
- An object that identifies a repository that's associated with another repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the associated repository. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the associated repository. |

### AssociationAlreadyExistsException

- Kind: structure (error, client)
- One of the specified repositories is already associated with another repository. A repository can have only one associated repository. Use `DisassociateRepositories` to remove the existing association, then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### AssociationNotFoundException

- Kind: structure (error, client)
- The specified repositories aren't associated. Check the repository names and types, and use `DescribePremiumRepositories` or `DescribeRepositories` to check the current association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### AuthorizationData

- Kind: structure
- An authorization token data object that corresponds to a public registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationToken` | string | no | pattern `^\S+$` | A base64-encoded string that contains authorization data for a public Amazon ECR registry. When the string is decoded, it's presented in the format `user:password` for public registry authentication using `docker login`. |
| `expiresAt` | timestamp | no |  | The Unix time in seconds and milliseconds when the authorization token expires. Authorization tokens are valid for 12 hours. |

### ConflictException

- Kind: structure (error, client)
- Another operation is in progress on the same resource. Wait and then retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### ContainerImageDetails

- Kind: structure
- An object that contains details about the container image involved in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `architecture` | string | no |  | The architecture of the image. |
| `author` | string | no |  | The image author. |
| `imageHash` | string | no |  | The digest of the image. |
| `imageTags` | list<string> | no |  | The image tags that are associated with the image. |
| `platform` | string | no | length 0..1024 | The platform of the image. |
| `pushedAt` | timestamp | no |  | The date and time the image was pushed. |
| `registry` | string | no | pattern `^[0-9]{12}$` | The registry that the image is in. |
| `repositoryName` | string | no | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that the image is in. |

### CvssScore

- Kind: structure
- Contains a CVSS score for a finding, including the base score, scoring vector, CVSS version, and the source of the score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseScore` | double | no | model default `0` | The base CVSS score that's used for the finding. |
| `scoringVector` | string | no |  | The vector string of the CVSS score. |
| `source` | string | no |  | The source of the CVSS score. |
| `version` | string | no |  | The version of CVSS that's used for the score. |

### CvssScoreAdjustment

- Kind: structure
- Details about an adjustment that Amazon Inspector made to the CVSS score of a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metric` | string | no |  | The metric that was used to adjust the CVSS score. |
| `reason` | string | no |  | The reason that the CVSS score was adjusted. |

### CvssScoreDetails

- Kind: structure
- Contains the CVSS score that Amazon Inspector used for a finding, including its scoring vector, version, source, and any adjustments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `adjustments` | list<[CvssScoreAdjustment](shapes-1.md#cvssscoreadjustment)> | no |  | An object that contains details about the adjustments to the CVSS score. |
| `score` | double | no | model default `0` | The CVSS score. |
| `scoreSource` | string | no |  | The source of the CVSS data. |
| `scoringVector` | string | no |  | The vector for the CVSS score. |
| `version` | string | no |  | The CVSS version that's used in scoring. |

### DeletionNotAllowedException

- Kind: structure (error, client)
- You can't delete this image directly because the premium repository is no longer in the `DRAFT` state. To remove the image, use `SetImageStatus` to deprecate it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### EmptyUploadException

- Kind: structure (error, client)
- The specified layer upload doesn't contain any layer parts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EntitledImageDetail

- Kind: structure
- An object that describes an image in a premium repository that you're entitled to. It's returned by a `DescribeEntitledImages` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository where this image belongs. |
| `imageDigest` | string | no |  | The `sha256` digest of the image manifest. |
| `imageTags` | list<string> | no |  | The list of tags that's associated with this image. |
| `imageSizeInBytes` | long | no |  | The size, in bytes, of the image in the repository. If the image is a manifest list, this is the max size of all manifests in the list. |
| `imagePushedAt` | timestamp | no |  | The date and time that the image was pushed to the repository. |
| `imageManifestMediaType` | string | no |  | The media type of the image manifest. |
| `artifactMediaType` | string | no |  | The artifact media type of the image. |
| `imageStatus` | [ImageStatus](shapes-1.md#imagestatus) | no |  | The status of the image. Valid values:<br>- `ACTIVE`: The image isn't scheduled for deletion.<br>- `DEPRECATED`: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted. |
| `scheduledDeletionAt` | timestamp | no |  | The date and time that the deprecated image is scheduled for deletion. This is the time of the `SetImageStatus` request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is `DEPRECATED`. |

### EntitledImageTagDetail

- Kind: structure
- An object that represents the image tag details for an image in a premium repository that you're entitled to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageTag` | string | no | length 1..300 | The tag that's associated with the image. |
| `createdAt` | timestamp | no |  | The time stamp that indicates when the image tag was created. |
| `imageDetail` | [ReferencedImageDetail](shapes-1.md#referencedimagedetail) | no |  | An object that describes the details of the image. |

### EntitledRepository

- Kind: structure
- An object that describes a premium repository that you're entitled to through an Amazon Web Services Marketplace purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryAlias` | string | no | length 2..50; pattern `^[a-z][a-z0-9]+(?:[._-][a-z0-9]+)*$` | The registry alias of the publisher that owns the premium repository. |
| `repositoryName` | string | no | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository. |
| `repositoryArn` | string | no | length 1..2048 | The ARN of the premium repository. This ARN doesn't contain an account ID. It has the format `arn:aws:ecr-public:::entitled-repository/registry-alias/repository-name`. |
| `repositoryUri` | string | no |  | The URI of the premium repository. Use this URI to pull images from the repository. |
| `state` | [RepositoryState](shapes-1.md#repositorystate) | no |  | The state of the premium repository. Valid values:<br>- `AVAILABLE`: The repository is shown in the Amazon ECR Public Gallery, and you can pull from it.<br>- `HIDDEN`: The repository isn't shown in the Amazon ECR Public Gallery, but because you have an active entitlement, you can still pull from it. |
| `entitledViaProductId` | string | no | length 1..255; pattern `^[A-Za-z0-9_-]+$` | The ID of the Amazon Web Services Marketplace product that gives you access to the premium repository. |
| `registryDisplayName` | string | no | length 0..100 | The display name of the publisher's registry. This value can be empty. |

### EntitlementNotFoundException

- Kind: structure (error, client)
- You don't have an active Amazon Web Services Marketplace entitlement for the specified premium repository, the repository doesn't exist, or the repository isn't available yet. Check the registry alias and repository name, and use `DescribeEntitledRepositories` to list the premium repositories that you're entitled to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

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
- An object that represents an Amazon ECR image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | length 2..50 | The Amazon Web Services account ID that's associated with the registry containing the image. |
| `repositoryName` | string | no | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that's associated with the image. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | no |  | An object that contains the image tag and image digest associated with an image. |
| `imageManifest` | string | no | length 1..4194304 | The image manifest that's associated with the image. |
| `imageManifestMediaType` | string | no |  | The manifest media type of the image. |
| `subjectManifestDigest` | string | no |  | The digest of the manifest that this image refers to as its subject. |

### ImageAlreadyExistsException

- Kind: structure (error, client)
- The specified image has already been pushed, and there were no changes to the manifest or image tag after the last push.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImageDetail

- Kind: structure
- An object that describes an image that's returned by a `DescribeImages` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry where this image belongs. |
| `repositoryName` | string | no | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository where this image belongs. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. |
| `imageDigest` | string | no |  | The `sha256` digest of the image manifest. |
| `imageTags` | list<string> | no |  | The list of tags that's associated with this image. |
| `imageSizeInBytes` | long | no |  | The size, in bytes, of the image in the repository.<br>If the image is a manifest list, this is the max size of all manifests in the list.<br>Note:<br>Beginning with Docker version 1.9, the Docker client compresses image layers before pushing them to a V2 Docker registry. The output of the `docker images` command shows the uncompressed image size, so it might return a larger image size than the image sizes that are returned by `DescribeImages`. |
| `imagePushedAt` | timestamp | no |  | The date and time, expressed in standard JavaScript date format, that the current image was pushed to the repository at. |
| `imageManifestMediaType` | string | no |  | The media type of the image manifest. |
| `artifactMediaType` | string | no |  | The artifact media type of the image. |
| `subjectManifestDigest` | string | no |  | The digest of the manifest that this image refers to as its subject. |
| `imageStatus` | [ImageStatus](shapes-1.md#imagestatus) | no |  | The status of the image. Valid values:<br>- `ACTIVE`: The image isn't scheduled for deletion.<br>- `DEPRECATED`: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted. |
| `scheduledDeletionAt` | timestamp | no |  | The date and time that the deprecated image is scheduled for deletion. This is the time of the `SetImageStatus` request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is `DEPRECATED`. |

### ImageDigestDoesNotMatchException

- Kind: structure (error, client)
- The specified image digest doesn't match the digest that Amazon ECR calculated for the image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImageFailure

- Kind: structure
- An object that represents an Amazon ECR image failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | no |  | The image ID that's associated with the failure. |
| `failureCode` | [ImageFailureCode](shapes-1.md#imagefailurecode) | no |  | The code that's associated with the failure. |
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
| `ImageNotEligibleForDeletion` |  |

### ImageIdentifier

- Kind: structure
- An object with identifying information for an Amazon ECR image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageDigest` | string | no |  | The `sha256` digest of the image manifest. |
| `imageTag` | string | no | length 1..300 | The tag that's used for the image. |

### ImageNotFoundException

- Kind: structure (error, client)
- The image requested doesn't exist in the specified repository. Check the image tag or digest. To list the images in a repository, use `DescribeImages` or `DescribeImageTags`, or for a premium repository that you're entitled to, `DescribeEntitledImages` or `DescribeEntitledImageTags`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### ImageScanFinding

- Kind: structure
- Contains the details of one vulnerability found in an image, including its severity, score, affected packages, and remediation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the image. |
| `findingId` | string | no | length 0..100 | The ID of the finding. |
| `description` | string | no | length 0..1024 | The description of the finding. |
| `firstObservedAt` | timestamp | no |  | The date and time that the finding was first observed. |
| `lastObservedAt` | timestamp | no |  | The date and time that the finding was last observed. |
| `packageVulnerabilityDetails` | [PackageVulnerabilityDetails](shapes-1.md#packagevulnerabilitydetails) | no |  | An object that contains the details of a package vulnerability finding. |
| `remediation` | [Remediation](shapes-1.md#remediation) | no |  | An object that contains the details about how to remediate a finding. |
| `resources` | list<[Resource](shapes-1.md#resource)> | no |  | Contains information about the resources involved in a finding. |
| `score` | double | no | model default `0` | The Amazon Inspector score that's assigned to the finding. |
| `scoreDetails` | [ScoreDetails](shapes-1.md#scoredetails) | no |  | An object that contains the details of the Amazon Inspector score. |
| `severity` | string | no |  | The severity of the finding. |
| `status` | string | no |  | The status of the finding. |
| `title` | string | no | length 0..1024 | The title of the finding. |
| `type` | string | no |  | The type of the finding. |
| `updatedAt` | timestamp | no |  | The date and time the finding was last updated. |
| `fixAvailable` | string | no |  | Details on whether a fix is available through a version update. This value can be `YES`, `NO`, or `PARTIAL`. A `PARTIAL` fix means that some, but not all, of the packages identified in the finding have fixes available through updated versions. |
| `exploitAvailable` | string | no |  | If a finding discovered in your environment has an exploit available. This value can be `YES` or `NO`. |

### ImageScanFindings

- Kind: structure
- Contains the results of an image scan, including the findings, the counts of findings by severity, and when the scan completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageScanCompletedAt` | timestamp | no |  | The time when the last image scan was completed. |
| `vulnerabilitySourceUpdatedAt` | timestamp | no |  | The time when the vulnerability data was last scanned. |
| `findingSeverityCounts` | map<[FindingSeverity](shapes-1.md#findingseverity), integer> | no |  | The image vulnerability counts, sorted by severity. |
| `findings` | list<[ImageScanFinding](shapes-1.md#imagescanfinding)> | no |  | The findings from the image scan. |

### ImageScanStatus

- Kind: structure
- Contains the current status of an image scan and a description of that status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ScanStatus](shapes-1.md#scanstatus) | no |  | The current state of the image scan. Valid values:<br>- `ACTIVE`: The scan is complete and the findings are available. Amazon ECR keeps the findings up to date as new vulnerabilities are published.<br>- `PENDING`: The scan is in progress, and the findings aren't available yet.<br>- `COMPLETE`: The scan completed successfully.<br>- `FAILED`: The scan failed.<br>- `UNSUPPORTED_IMAGE`: The image can't be scanned because its media type, operating system, or package manager isn't supported.<br>- `FINDINGS_UNAVAILABLE`: The findings aren't available for the image.<br>- `SCAN_ELIGIBILITY_EXPIRED`: The image is no longer eligible for scanning, so its findings aren't updated. |
| `description` | string | no |  | The description of the image scan status. |

### ImageStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DEPRECATED` |  |

### ImageTagAlreadyExistsException

- Kind: structure (error, client)
- The specified image is tagged with a tag that already exists. The repository is configured for tag immutability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImageTagDetail

- Kind: structure
- An object that represents the image tag details for an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageTag` | string | no | length 1..300 | The tag that's associated with the image. |
| `createdAt` | timestamp | no |  | The time stamp that indicates when the image tag was created. |
| `imageDetail` | [ReferencedImageDetail](shapes-1.md#referencedimagedetail) | no |  | An object that describes the details of an image. |

### InvalidLayerException

- Kind: structure (error, client)
- The layer digest calculation performed by Amazon ECR when the image layer doesn't match the digest specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidLayerPartException

- Kind: structure (error, client)
- The layer part size isn't valid, or the first byte specified isn't consecutive to the last byte of a previous layer part upload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the layer part. |
| `repositoryName` | string | no | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository. |
| `uploadId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID that's associated with the layer part. |
| `lastValidByteReceived` | long | no | range 0.. | The position of the last byte of the layer part. |
| `message` | string | no |  |  |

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
| `message` | string | no |  | The error message associated with the exception. |

### Layer

- Kind: structure
- An object that represents an Amazon ECR image layer.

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
| `message` | string | no |  |  |

### LayerAvailability

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `UNAVAILABLE` |  |

### LayerFailure

- Kind: structure
- An object that represents an Amazon ECR image layer failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `layerDigest` | string | no | length 0..1000 | The layer digest that's associated with the failure. |
| `failureCode` | [LayerFailureCode](shapes-1.md#layerfailurecode) | no |  | The failure code that's associated with the failure. |
| `failureReason` | string | no |  | The reason for the failure. |

### LayerFailureCode

- Kind: enum

| Value | Description |
|---|---|
| `InvalidLayerDigest` |  |
| `MissingLayerDigest` |  |

### LayerPartTooSmallException

- Kind: structure (error, client)
- Layer parts must be at least 5 MiB in size.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LayersNotFoundException

- Kind: structure (error, client)
- The specified layers can't be found, or the specified layer isn't valid for this repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client)
- The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see [Amazon ECR Public service quotas](https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html) in the Amazon Elastic Container Registry Public User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### PackageVulnerabilityDetails

- Kind: structure
- Contains the details of a package vulnerability, including its ID, CVSS scores, vendor severity, and the packages it affects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cvss` | list<[CvssScore](shapes-1.md#cvssscore)> | no |  | An object that contains details about the CVSS score of a finding. |
| `referenceUrls` | list<string> | no |  | One or more URLs that contain details about this vulnerability type. |
| `relatedVulnerabilities` | list<string> | no |  | One or more vulnerabilities related to the one identified in this finding. |
| `source` | string | no |  | The source of the vulnerability information. |
| `sourceUrl` | string | no |  | A URL to the source of the vulnerability information. |
| `vendorCreatedAt` | timestamp | no |  | The date and time that this vulnerability was first added to the vendor's database. |
| `vendorSeverity` | string | no |  | The severity the vendor has given to this vulnerability type. |
| `vendorUpdatedAt` | timestamp | no |  | The date and time the vendor last updated this vulnerability in their database. |
| `vulnerabilityId` | string | no | length 0..128 | The ID given to this vulnerability. |
| `vulnerablePackages` | list<[VulnerablePackage](shapes-1.md#vulnerablepackage)> | no |  | The packages impacted by this vulnerability. |

### PremiumRepository

- Kind: structure
- An object that represents a premium repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryArn` | string | no | length 1..2048 | The ARN for the premium repository. The ARN has the format `arn:aws:ecr-public::012345678910:premium-repository/repository-name`. |
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. |
| `repositoryName` | string | no | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository. |
| `repositoryUri` | string | no |  | The URI of the premium repository. You can use this URI for image `push` and `pull` operations. |
| `createdAt` | timestamp | no |  | The date and time, in JavaScript date format, when the premium repository was created. |
| `marketplaceProducts` | list<string> | no | length 1..5 | The Amazon Web Services Marketplace product IDs for the premium repository. |
| `associatedRepositories` | list<[AssociatedRepository](shapes-1.md#associatedrepository)> | no | length 0..1 | The repositories that are associated with the premium repository. |
| `state` | [RepositoryState](shapes-1.md#repositorystate) | no |  | The state of the premium repository. A premium repository in the `DRAFT` state is only accessible to you. A premium repository in the `AVAILABLE` state is listed in the Amazon ECR Public Gallery when at least one of its Amazon Web Services Marketplace products is public. A premium repository in the `HIDDEN` state isn't listed in the Amazon ECR Public Gallery, but buyers with an active entitlement can still pull from it. |

### PublisherReport

- Kind: structure
- An object that describes a publisher report for a public registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the report. Use this ID with `GetDownloadUrlForPublisherReport` to download the report. |
| `reportType` | [PublisherReportType](shapes-1.md#publisherreporttype) | yes |  | The type of the report. Valid values:<br>- `SUMMARY`: The number of pulls and version checks for each image.<br>- `TRENDS`: The same counts for each image, broken down by the country, cloud provider, client, domain and company of the puller. |
| `granularity` | [PublisherReportGranularity](shapes-1.md#publisherreportgranularity) | yes |  | The time period that the report covers. Valid values:<br>- `WEEKLY`: Each report covers one week, from Monday to Sunday.<br>- `MONTHLY`: Each report covers one calendar month. |
| `period` | [PublisherReportPeriod](shapes-1.md#publisherreportperiod) | yes |  | The first and last dates of the time period that the report covers. |
| `sizeInBytes` | long | yes |  | The size of the compressed report file, in bytes. |
| `createdAt` | timestamp | yes |  | The date and time that the report was created. |

### PublisherReportGranularity

- Kind: enum

| Value | Description |
|---|---|
| `WEEKLY` |  |
| `MONTHLY` |  |

### PublisherReportNotFoundException

- Kind: structure (error, client)
- The specified publisher report can't be found. Check the report ID, and use `ListPublisherReports` to list the available reports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### PublisherReportPeriod

- Kind: structure
- The first and last dates of the time period that a publisher report covers. Both dates are included in the period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startDate` | string | yes | length 10..10; pattern `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` | The first date of the period, in UTC, in the format `YYYY-MM-DD`. For example, `2026-10-01`. |
| `endDate` | string | yes | length 10..10; pattern `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` | The last date of the period, in UTC, in the format `YYYY-MM-DD`. For example, `2026-10-31`. |

### PublisherReportType

- Kind: enum

| Value | Description |
|---|---|
| `SUMMARY` |  |
| `TRENDS` |  |

### Recommendation

- Kind: structure
- Contains the recommended action to remediate a finding and a URL with more information about it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no |  | The URL address to the CVE remediation recommendations. |
| `text` | string | no |  | The recommended course of action to remediate the finding. |

### ReferencedImageDetail

- Kind: structure
- An object that describes the image tag details that are returned by a `DescribeImageTags` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageDigest` | string | no |  | The `sha256` digest of the image manifest. |
| `imageSizeInBytes` | long | no |  | The size, in bytes, of the image in the repository.<br>If the image is a manifest list, this is the max size of all manifests in the list.<br>Note:<br>Beginning with Docker version 1.9, the Docker client compresses image layers before pushing them to a V2 Docker registry. The output of the `docker images` command shows the uncompressed image size, so it might return a larger image size than the image sizes that are returned by `DescribeImages`. |
| `imagePushedAt` | timestamp | no |  | The date and time, expressed in standard JavaScript date format, which the current image tag was pushed to the repository at. |
| `imageManifestMediaType` | string | no |  | The media type of the image manifest. |
| `artifactMediaType` | string | no |  | The artifact media type of the image. |
| `imageStatus` | [ImageStatus](shapes-1.md#imagestatus) | no |  | The status of the image. Valid values:<br>- `ACTIVE`: The image isn't scheduled for deletion.<br>- `DEPRECATED`: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted. |
| `scheduledDeletionAt` | timestamp | no |  | The date and time that the deprecated image is scheduled for deletion. This is the time of the `SetImageStatus` request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is `DEPRECATED`. |

### ReferencedImagesNotFoundException

- Kind: structure (error, client)
- The manifest list is referencing an image that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Registry

- Kind: structure
- The details of a public registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | yes | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the registry. If you do not specify a registry, the default public registry is assumed. |
| `registryArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the public registry. |
| `registryUri` | string | yes |  | The URI of a public registry. The URI contains a universal prefix and the registry alias. |
| `verified` | boolean | yes |  | Indicates whether the account is a verified Amazon Web Services Marketplace vendor. If an account is verified, each public repository receives a verified account badge on the Amazon ECR Public Gallery. |
| `aliases` | list<[RegistryAlias](shapes-1.md#registryalias)> | yes |  | An array of objects that represents the aliases for a public registry. |
| `premiumStatus` | [RegistryPremiumStatus](shapes-1.md#registrypremiumstatus) | no |  | Indicates whether the registry is enabled for premium repositories. |
| `premiumRegistryUri` | string | no |  | The URI of the endpoint for the premium repositories in the registry. |

### RegistryAlias

- Kind: structure
- An object representing the aliases for a public registry. A public registry is given an alias when it's created. However, a custom alias can be set using the Amazon ECR console. For more information, see [Public registries](https://docs.aws.amazon.com/AmazonECR/latest/public/public-registries.html) in the Amazon Elastic Container Registry Public User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 2..50; pattern `^[a-z][a-z0-9]+(?:[._-][a-z0-9]+)*$` | The name of the registry alias. |
| `status` | [RegistryAliasStatus](shapes-1.md#registryaliasstatus) | yes |  | The status of the registry alias. |
| `primaryRegistryAlias` | boolean | yes | model default `false` | Indicates whether the registry alias is the primary alias for the registry. If true, the alias is the primary registry alias and is displayed in both the repository URL and the image URI used in the `docker pull` commands on the Amazon ECR Public Gallery.<br>Note:<br>A registry alias that isn't the primary registry alias can be used in the repository URI in a `docker pull` command. |
| `defaultRegistryAlias` | boolean | yes | model default `false` | Indicates whether the registry alias is the default alias for the registry. When the first public repository is created, your public registry is assigned a default registry alias. |

### RegistryAliasStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PENDING` |  |
| `REJECTED` |  |

### RegistryCatalogData

- Kind: structure
- The metadata for a public registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | no | length 0..100 | The display name for a public registry. This appears on the Amazon ECR Public Gallery.<br>Important:<br>Only accounts that have the verified account badge can have a registry display name. |
| `description` | string | no | length 0..1024 | The description of the public registry. |
| `logoUrl` | string | no | length 0..2048 | The URL of the logo for the public registry. |

### RegistryNotFoundException

- Kind: structure (error, client)
- The registry doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RegistryPremiumStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Remediation

- Kind: structure
- Contains details about how to remediate a finding, including the recommended action and a URL with more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendation` | [Recommendation](shapes-1.md#recommendation) | no |  | An object that contains information about the recommended course of action to remediate the finding. |

### Repository

- Kind: structure
- An object representing a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryArn` | string | no | length 1..2048 | The Amazon Resource Name (ARN) that identifies the repository. The ARN contains the `arn:aws:ecr` namespace, followed by the region of the repository, Amazon Web Services account ID of the repository owner, repository namespace, and repository name. For example, `arn:aws:ecr:region:012345678910:repository/test`. |
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the repository. |
| `repositoryName` | string | no | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository. |
| `repositoryUri` | string | no |  | The URI for the repository. You can use this URI for container image `push` and `pull` operations. |
| `createdAt` | timestamp | no |  | The date and time, in JavaScript date format, when the repository was created. |
| `associatedRepositories` | list<[AssociatedRepository](shapes-1.md#associatedrepository)> | no | length 0..1 | The repositories that are associated with this repository. |

### RepositoryAlreadyExistsException

- Kind: structure (error, client)
- The specified repository already exists in the specified registry. Choose a different repository name, or use the existing repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### RepositoryArtifactType

- Kind: enum

| Value | Description |
|---|---|
| `IMAGE` |  |
| `HELM` |  |

### RepositoryBadge

- Kind: enum

| Value | Description |
|---|---|
| `FIPS` |  |
| `STIG` |  |
| `SIGNED` |  |
| `SBOM` |  |
| `CIS` |  |

### RepositoryCatalogData

- Kind: structure
- The catalog data for a repository. This data is publicly visible in the Amazon ECR Public Gallery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..1024 | The short description of the repository. |
| `architectures` | list<string> | no | length 0..50 | The architecture tags that are associated with the repository.<br>Note:<br>Only supported operating system tags appear publicly in the Amazon ECR Public Gallery. For more information, see `RepositoryCatalogDataInput`. |
| `operatingSystems` | list<string> | no | length 0..50 | The operating system tags that are associated with the repository.<br>Note:<br>Only supported operating system tags appear publicly in the Amazon ECR Public Gallery. For more information, see `RepositoryCatalogDataInput`. |
| `logoUrl` | string | no | length 0..2048 | The URL that contains the logo that's associated with the repository. |
| `aboutText` | string | no | length 0..25600 | The longform description of the contents of the repository. This text appears in the repository details on the Amazon ECR Public Gallery. |
| `usageText` | string | no | length 0..25600 | The longform usage details of the contents of the repository. The usage text provides context for users of the repository. |
| `marketplaceCertified` | boolean | no |  | Indicates whether the repository is certified by Amazon Web Services Marketplace. |
| `categories` | list<[RepositoryCategory](shapes-1.md#repositorycategory)> | no | length 0..3 | The categories that the repository belongs to in the Amazon ECR Public Gallery. |
| `badges` | list<[RepositoryBadge](shapes-1.md#repositorybadge)> | no | length 0..5 | The badges that apply to the repository, such as `FIPS` or `SBOM`. |
| `artifactTypes` | list<[RepositoryArtifactType](shapes-1.md#repositoryartifacttype)> | no | length 0..2 | The types of artifacts that the repository contains, such as `IMAGE` or `HELM`. |

### RepositoryCatalogDataInput

- Kind: structure
- An object that contains the catalog data for a repository. This data is publicly visible in the Amazon ECR Public Gallery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..1024 | A short description of the contents of the repository. This text appears in both the image details and also when searching for repositories on the Amazon ECR Public Gallery. |
| `architectures` | list<string> | no | length 0..50 | The system architecture that the images in the repository are compatible with. On the Amazon ECR Public Gallery, the following supported architectures appear as badges on the repository and are used as search filters.<br>Note:<br>If an unsupported tag is added to your repository catalog data, it's associated with the repository and can be retrieved using the API but isn't discoverable in the Amazon ECR Public Gallery.<br>- `ARM`<br>- `ARM 64`<br>- `x86`<br>- `x86-64` |
| `operatingSystems` | list<string> | no | length 0..50 | The operating systems that the images in the repository are compatible with. On the Amazon ECR Public Gallery, the following supported operating systems appear as badges on the repository and are used as search filters.<br>Note:<br>If an unsupported tag is added to your repository catalog data, it's associated with the repository and can be retrieved using the API but isn't discoverable in the Amazon ECR Public Gallery.<br>- `Linux`<br>- `Windows` |
| `logoImageBlob` | blob | no | length 0..512000 | The base64-encoded repository logo payload.<br>Note:<br>The repository logo is only publicly visible in the Amazon ECR Public Gallery for verified accounts. |
| `aboutText` | string | no | length 0..25600 | A detailed description of the contents of the repository. It's publicly visible in the Amazon ECR Public Gallery. The text must be in markdown format. |
| `usageText` | string | no | length 0..25600 | Detailed information about how to use the contents of the repository. It's publicly visible in the Amazon ECR Public Gallery. The usage text provides context, support information, and additional usage details for users of the repository. The text must be in markdown format. |
| `categories` | list<[RepositoryCategory](shapes-1.md#repositorycategory)> | no | length 0..3 | The categories that the repository belongs to in the Amazon ECR Public Gallery. You can specify up to three categories, and each category can only be specified once. |

### RepositoryCatalogDataNotFoundException

- Kind: structure (error, client)
- The repository catalog data doesn't exist. Use `PutRepositoryCatalogData` or `PutPremiumRepositoryCatalogData` to set the catalog data for the repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### RepositoryCategory

- Kind: enum

| Value | Description |
|---|---|
| `BASE_IMAGES` |  |
| `APPLICATION_RUNTIMES` |  |
| `DATABASES` |  |
| `AI_ML` |  |
| `NETWORKING` |  |
| `SECURITY` |  |
| `MONITORING` |  |
| `CI_CD_TOOLS` |  |
| `KUBERNETES_EXTENSIONS` |  |
| `WEB_SERVERS` |  |
| `STREAMING` |  |

### RepositoryNotEmptyException

- Kind: structure (error, client)
- The specified repository contains images. Remove the images from the repository, then try again. For a free repository, you can also delete the repository and its images with the `force` parameter of `DeleteRepository`. `DeletePremiumRepository` doesn't support `force`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### RepositoryNotFoundException

- Kind: structure (error, client)
- The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### RepositoryPolicyNotFoundException

- Kind: structure (error, client)
- The specified repository and registry combination doesn't have an associated repository policy. Use `SetRepositoryPolicy` or `SetPremiumRepositoryPolicy` to set a policy on the repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### RepositoryState

- Kind: enum

| Value | Description |
|---|---|
| `DRAFT` |  |
| `AVAILABLE` |  |
| `HIDDEN` |  |

### RepositoryType

- Kind: enum

| Value | Description |
|---|---|
| `FREE` |  |
| `PREMIUM` |  |

### Resource

- Kind: structure
- Contains the type of the resource involved in a finding and details about it, such as the container image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `details` | [ResourceDetails](shapes-1.md#resourcedetails) | no |  | An object that contains details about the resource involved in a finding. |
| `type` | string | no |  | The type of resource. |

### ResourceDetails

- Kind: structure
- Contains details about the resource involved in a finding. For an image scan finding, this is the container image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerImage` | [ContainerImageDetails](shapes-1.md#containerimagedetails) | no |  | An object that contains details about the container image involved in the finding. |

### ScanNotFoundException

- Kind: structure (error, client)
- The specified image scan can't be found. Make sure that the image has been scanned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### ScanStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `UNSUPPORTED_IMAGE` |  |
| `ACTIVE` |  |
| `COMPLETE` |  |
| `PENDING` |  |
| `SCAN_ELIGIBILITY_EXPIRED` |  |
| `FINDINGS_UNAVAILABLE` |  |

### ScoreDetails

- Kind: structure
- Contains the CVSS score details, including the scoring vector, version, and any adjustments, that Amazon Inspector used to score a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cvss` | [CvssScoreDetails](shapes-1.md#cvssscoredetails) | no |  | An object that contains details about the CVSS score given to a finding. |

### ServerException

- Kind: structure (error, server)
- These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### Tag

- Kind: structure
- The metadata that you apply to a resource to help you categorize and organize them. Each tag consists of a key and an optional value. You define both. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | One part of a key-value pair that make up a tag. A `key` is a general label that acts like a category for more specific tag values. |
| `Value` | string | no | length 0..256 | The optional part of a key-value pair that make up a tag. A `value` acts as a descriptor within a tag category (key). |

### TooManyTagsException

- Kind: structure (error, client)
- The list of tags on the repository is over the limit. A repository can have up to 50 tags. Remove tags with `UntagResource`, or specify fewer tags, then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### UnsupportedCommandException

- Kind: structure (error, client)
- The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### UploadNotFoundException

- Kind: structure (error, client)
- The upload can't be found, or the specified upload ID isn't valid for this repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client)
- There was an error validating the request. Check the request parameters and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message associated with the exception. |

### VulnerablePackage

- Kind: structure
- Contains information about a vulnerable package in the image, including its name, version, architecture, and source layer, and the version that fixes the vulnerability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arch` | string | no |  | The architecture of the vulnerable package. |
| `epoch` | integer | no |  | The epoch of the vulnerable package. |
| `filePath` | string | no | length 0..1024 | The file path of the vulnerable package. |
| `name` | string | no | length 0..1024 | The name of the vulnerable package. |
| `packageManager` | string | no |  | The package manager of the vulnerable package. |
| `release` | string | no | length 0..1024 | The release of the vulnerable package. |
| `sourceLayerHash` | string | no | length 0..71 | The source layer hash of the vulnerable package. |
| `version` | string | no |  | The version of the vulnerable package. |
| `fixedInVersion` | string | no | length 0..1024 | The version of the package that contains the vulnerability fix. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ecr-public/service/2020-10-30/ecr-public-2020-10-30.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `EntitledImageDetail`: the model description of `imageStatus` says "DEPRECATED: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted."; the model description of `scheduledDeletionAt` says "The date and time that the deprecated image is scheduled for deletion. This is the time of the SetImageStatus request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is DEPRECATED." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `ImageDetail`: the model description of `imageStatus` says "DEPRECATED: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted."; the model description of `scheduledDeletionAt` says "The date and time that the deprecated image is scheduled for deletion. This is the time of the SetImageStatus request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is DEPRECATED." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `ReferencedImageDetail`: the model description of `imageStatus` says "DEPRECATED: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted."; the model description of `scheduledDeletionAt` says "The date and time that the deprecated image is scheduled for deletion. This is the time of the SetImageStatus request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is DEPRECATED." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
