---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json
---

# Amazon Elastic Container Registry operations (ecr) (part 2/2)

## Signature / Usage

Operations of `ecr` (sdkId `ECR`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `PutImageTagMutability`

- Updates the image tag mutability settings for the specified repository. For more information, see [Image tag mutability](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-tag-mutability.html) in the Amazon Elastic Container Registry User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.PutImageTagMutability`
- CLI: `aws ecr put-image-tag-mutability`
- boto3: `put_image_tag_mutability` (client `ecr`)
- IAM actions: `ecr:PutImageTagMutability`

Request (`PutImageTagMutabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository in which to update the image tag mutability settings. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository in which to update the image tag mutability settings. |
| `imageTagMutability` | [ImageTagMutability](shapes-1.md#imagetagmutability) | yes |  | The tag mutability setting for the repository. If `MUTABLE` is specified, image tags can be overwritten. If `IMMUTABLE` is specified, all image tags within the repository will be immutable which will prevent them from being overwritten. |
| `imageTagMutabilityExclusionFilters` | list<[ImageTagMutabilityExclusionFilter](shapes-1.md#imagetagmutabilityexclusionfilter)> | no | length 1..5 | A list of filters that specify which image tags should be excluded from the image tag mutability setting being applied. |

Response (`PutImageTagMutabilityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `imageTagMutability` | [ImageTagMutability](shapes-1.md#imagetagmutability) |  | The image tag mutability setting for the repository. |
| `imageTagMutabilityExclusionFilters` | list<[ImageTagMutabilityExclusionFilter](shapes-1.md#imagetagmutabilityexclusionfilter)> | length 1..5 | The list of filters that specify which image tags are excluded from the repository's image tag mutability setting. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

### `PutLifecyclePolicy`

- Creates or updates the lifecycle policy for the specified repository. For more information, see [Lifecycle policy template](https://docs.aws.amazon.com/AmazonECR/latest/userguide/LifecyclePolicies.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.PutLifecyclePolicy`
- CLI: `aws ecr put-lifecycle-policy`
- boto3: `put_lifecycle_policy` (client `ecr`)
- IAM actions: `ecr:PutLifecyclePolicy`

Request (`PutLifecyclePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to receive the policy. |
| `lifecyclePolicyText` | string | yes | length 100..30720 | The JSON repository policy text to apply to the repository. |

Response (`PutLifecyclePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `lifecyclePolicyText` | string | length 100..30720 | The JSON repository policy text. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutRegistryPolicy`

- Creates or updates the permissions policy for your registry.<br>A registry policy is used to specify permissions for another Amazon Web Services account and is used when configuring cross-account replication. For more information, see [Registry permissions](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry-permissions.html) in the Amazon Elastic Container Registry User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.PutRegistryPolicy`
- CLI: `aws ecr put-registry-policy`
- boto3: `put_registry_policy` (client `ecr`)
- IAM actions: `ecr:PutRegistryPolicy`

Request (`PutRegistryPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyText` | string | yes | length 0..10240 | The JSON policy text to apply to your registry. The policy text follows the same format as IAM policy text. For more information, see [Registry permissions](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry-permissions.html) in the Amazon Elastic Container Registry User Guide. |

Response (`PutRegistryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `policyText` | string | length 0..10240 | The JSON policy text for your registry. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutRegistryScanningConfiguration`

- Creates or updates the scanning configuration for your private registry.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.PutRegistryScanningConfiguration`
- CLI: `aws ecr put-registry-scanning-configuration`
- boto3: `put_registry_scanning_configuration` (client `ecr`)
- IAM actions: `ecr:PutRegistryScanningConfiguration`

Request (`PutRegistryScanningConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanType` | [ScanType](shapes-1.md#scantype) | no |  | The scanning type to set for the registry.<br>When a registry scanning configuration is not defined, by default the `BASIC` scan type is used. When basic scanning is used, you may specify filters to determine which individual repositories, or all repositories, are scanned when new images are pushed to those repositories. Alternatively, you can do manual scans of images with basic scanning.<br>When the `ENHANCED` scan type is set, Amazon Inspector provides automated vulnerability scanning. You may choose between continuous scanning or scan on push and you may specify filters to determine which individual repositories, or all repositories, are scanned. |
| `rules` | list<[RegistryScanningRule](shapes-1.md#registryscanningrule)> | no | length 0..2 | The scanning rules to use for the registry. A scanning rule is used to determine which repository filters are used and at what frequency scanning will occur. |

Response (`PutRegistryScanningConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryScanningConfiguration` | [RegistryScanningConfiguration](shapes-1.md#registryscanningconfiguration) |  | The scanning configuration for your registry. |

Errors: [`BlockedByOrganizationPolicyException`](shapes-1.md#blockedbyorganizationpolicyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutReplicationConfiguration`

- Creates or updates the replication configuration for a registry. The existing replication configuration for a repository can be retrieved with the DescribeRegistry API action. The first time the PutReplicationConfiguration API is called, a service-linked IAM role is created in your account for the replication process. For more information, see [Using service-linked roles for Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/using-service-linked-roles.html) in the Amazon Elastic Container Registry User Guide. For more information on the custom role for replication, see [Creating an IAM role for replication](https://docs.aws.amazon.com/AmazonECR/latest/userguide/replication-creation-templates.html#roles-creatingrole-user-console).<br>Note:<br>When configuring cross-account replication, the destination account must grant the source account permission to replicate. This permission is controlled using a registry permissions policy. For more information, see PutRegistryPolicy.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.PutReplicationConfiguration`
- CLI: `aws ecr put-replication-configuration`
- boto3: `put_replication_configuration` (client `ecr`)
- IAM actions: `ecr:PutReplicationConfiguration`

Request (`PutReplicationConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `replicationConfiguration` | [ReplicationConfiguration](shapes-1.md#replicationconfiguration) | yes |  | An object representing the replication configuration for a registry. |

Response (`PutReplicationConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `replicationConfiguration` | [ReplicationConfiguration](shapes-1.md#replicationconfiguration) |  | The contents of the replication configuration for the registry. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutSigningConfiguration`

- Creates or updates the registry's signing configuration, which defines rules for automatically signing images with Amazon Web Services Signer.<br>For more information, see [Managed signing](https://docs.aws.amazon.com/AmazonECR/latest/userguide/managed-signing.html) in the Amazon Elastic Container Registry User Guide.<br>Note:<br>To successfully generate a signature, the IAM principal pushing images must have permission to sign payloads with the Amazon Web Services Signer signing profile referenced in the signing configuration.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.PutSigningConfiguration`
- CLI: `aws ecr put-signing-configuration`
- boto3: `put_signing_configuration` (client `ecr`)
- IAM actions: `ecr:PutSigningConfiguration`

Request (`PutSigningConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signingConfiguration` | [SigningConfiguration](shapes-1.md#signingconfiguration) | yes |  | The signing configuration to assign to the registry. |

Response (`PutSigningConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `signingConfiguration` | [SigningConfiguration](shapes-1.md#signingconfiguration) |  | The registry's updated signing configuration. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `RegisterPullTimeUpdateExclusion`

- Adds an IAM principal to the pull time update exclusion list for a registry. Amazon ECR will not record the pull time if an excluded principal pulls an image.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.RegisterPullTimeUpdateExclusion`
- CLI: `aws ecr register-pull-time-update-exclusion`
- boto3: `register_pull_time_update_exclusion` (client `ecr`)
- IAM actions: `ecr:RegisterPullTimeUpdateExclusion`

Request (`RegisterPullTimeUpdateExclusionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalArn` | string | yes | length 0..200; pattern `^arn:aws(-[a-z]+)*:iam::[0-9]{12}:(role\|user)/[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the IAM principal to exclude from having image pull times recorded. |

Response (`RegisterPullTimeUpdateExclusionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `principalArn` | string | length 0..200; pattern `^arn:aws(-[a-z]+)*:iam::[0-9]{12}:(role\|user)/[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the IAM principal that was added to the pull time update exclusion list. |
| `createdAt` | timestamp |  | The date and time, expressed in standard JavaScript date format, when the exclusion was created. |

Errors: [`ExclusionAlreadyExistsException`](shapes-1.md#exclusionalreadyexistsexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `SetRepositoryPolicy`

- Applies a repository policy to the specified repository to control access permissions. For more information, see [Amazon ECR Repository policies](https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policies.html) in the Amazon Elastic Container Registry User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.SetRepositoryPolicy`
- CLI: `aws ecr set-repository-policy`
- boto3: `set_repository_policy` (client `ecr`)
- IAM actions: `ecr:SetRepositoryPolicy`

Request (`SetRepositoryPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to receive the policy. |
| `policyText` | string | yes | length 0..10240 | The JSON repository policy text to apply to the repository. For more information, see [Amazon ECR repository policies](https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policy-examples.html) in the Amazon Elastic Container Registry User Guide. |
| `force` | boolean | no | model default `false` | If the policy you are attempting to set on a repository policy would prevent you from setting another policy in the future, you must force the SetRepositoryPolicy operation. This is intended to prevent accidental repository lock outs. |

Response (`SetRepositoryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `policyText` | string | length 0..10240 | The JSON repository policy text applied to the repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

### `StartImageScan`

- Starts a basic image vulnerability scan.<br>A basic image scan can only be started once per 24 hours on an individual image. This limit includes if an image was scanned on initial push. You can start up to 100,000 basic scans per 24 hours. This limit includes both scans on initial push and scans initiated by the StartImageScan API. For more information, see [Basic scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-basic.html) in the Amazon Elastic Container Registry User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.StartImageScan`
- CLI: `aws ecr start-image-scan`
- boto3: `start_image_scan` (client `ecr`)
- IAM actions: `ecr:StartImageScan`

Request (`StartImageScanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository in which to start an image scan request. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that contains the images to scan. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | yes |  |  |

Response (`StartImageScanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) |  |  |
| `imageScanStatus` | [ImageScanStatus](shapes-1.md#imagescanstatus) |  | The current state of the scan. |

Errors: [`ImageArchivedException`](shapes-1.md#imagearchivedexception), [`ImageNotFoundException`](shapes-1.md#imagenotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedImageTypeException`](shapes-1.md#unsupportedimagetypeexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartLifecyclePolicyPreview`

- Starts a preview of a lifecycle policy for the specified repository. This allows you to see the results before associating the lifecycle policy with the repository.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.StartLifecyclePolicyPreview`
- CLI: `aws ecr start-lifecycle-policy-preview`
- boto3: `start_lifecycle_policy_preview` (client `ecr`)
- IAM actions: `ecr:StartLifecyclePolicyPreview`

Request (`StartLifecyclePolicyPreviewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to be evaluated. |
| `lifecyclePolicyText` | string | no | length 100..30720 | The policy to be evaluated against. If you do not specify a policy, the current policy for the repository is used. |

Response (`StartLifecyclePolicyPreviewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `lifecyclePolicyText` | string | length 100..30720 | The JSON repository policy text. |
| `status` | [LifecyclePolicyPreviewStatus](shapes-1.md#lifecyclepolicypreviewstatus) |  | The status of the lifecycle policy preview request. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LifecyclePolicyNotFoundException`](shapes-1.md#lifecyclepolicynotfoundexception), [`LifecyclePolicyPreviewInProgressException`](shapes-1.md#lifecyclepolicypreviewinprogressexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartReplicationBackfill`

- Starts a replication backfill for a registry. A replication backfill replicates a registry's existing images that match its replication configuration to the specified destination. Use the DescribeReplicationBackfillResults operation to monitor the progress of a replication backfill, and to retrieve its per-image results after it reaches a terminal status.<br>Note:<br>The destination must already be configured in the registry's replication configuration.<br>Note:<br>Only one replication backfill can be in progress for a given destination Region at a time. Starting a replication backfill for a destination Region that already has one in progress fails with a `ReplicationBackfillInProgressException`. In addition, a registry can have at most 10 replication backfills in progress at once. Starting a replication backfill that would exceed this limit fails with a `LimitExceededException`.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.StartReplicationBackfill`
- CLI: `aws ecr start-replication-backfill`
- boto3: `start_replication_backfill` (client `ecr`)
- IAM actions: `ecr:StartReplicationBackfill`

Request (`StartReplicationBackfillRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry from which to start the replication backfill. If you do not specify a registry, the default registry is assumed. |
| `destination` | [ReplicationDestination](shapes-1.md#replicationdestination) | yes |  | The destination Region and registry to which the images are replicated. |

Response (`StartReplicationBackfillResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `replicationBackfillId` | string | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the replication backfill that was started. Use this value to describe or stop the backfill. |
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `destination` | [ReplicationDestination](shapes-1.md#replicationdestination) |  | The destination Region and registry to which the images are replicated. |
| `status` | [ReplicationBackfillStatus](shapes-1.md#replicationbackfillstatus) |  | The current status of the replication backfill. A newly started replication backfill is returned with a status of `PREPARING`. |
| `startedAt` | timestamp |  | The date and time, in JavaScript date format, when the replication backfill was started. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ReplicationBackfillInProgressException`](shapes-1.md#replicationbackfillinprogressexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopReplicationBackfill`

- Stops an in progress replication backfill for a registry. The backfill to stop is identified by the `replicationBackfillId` returned by the StartReplicationBackfill operation.<br>Note:<br>Images that have already been replicated are not affected, and replications that are already in progress continue to completion.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.StopReplicationBackfill`
- CLI: `aws ecr stop-replication-backfill`
- boto3: `stop_replication_backfill` (client `ecr`)
- IAM actions: `ecr:StopReplicationBackfill`

Request (`StopReplicationBackfillRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the replication backfill to stop. If you do not specify a registry, the default registry is assumed. |
| `replicationBackfillId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the replication backfill to stop. |

Response (`StopReplicationBackfillResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `replicationBackfillId` | string | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the replication backfill. |
| `destination` | [ReplicationDestination](shapes-1.md#replicationdestination) |  | The destination Region and registry to which the images are replicated. |
| `status` | [ReplicationBackfillStatus](shapes-1.md#replicationbackfillstatus) |  | The current status of the replication backfill. When you stop a replication backfill, its status is `STOPPED` if the backfill is stopped immediately, or `STOPPING` if there are replications still in progress that must complete before the backfill stops. |
| `startedAt` | timestamp |  | The date and time, in JavaScript date format, when the replication backfill was started. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ReplicationBackfillInvalidStatusException`](shapes-1.md#replicationbackfillinvalidstatusexception), [`ReplicationBackfillNotFoundException`](shapes-1.md#replicationbackfillnotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds specified tags to a resource with the specified ARN. Existing tags on a resource are not changed if they are not specified in the request parameters.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.TagResource`
- CLI: `aws ecr tag-resource`
- boto3: `tag_resource` (client `ecr`)
- IAM actions: `ecr:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the the resource to which to add tags. Currently, the only supported resource is an Amazon ECR repository. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagResource`

- Deletes specified tags from a resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.UntagResource`
- CLI: `aws ecr untag-resource`
- boto3: `untag_resource` (client `ecr`)
- IAM actions: `ecr:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource from which to remove tags. Currently, the only supported resource is an Amazon ECR repository. |
| `tagKeys` | list<string> | yes |  | The keys of the tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UpdateImageStorageClass`

- Transitions an image between storage classes. You can transition images from Amazon ECR standard storage class to Amazon ECR archival storage class for long-term storage, or restore archived images back to Amazon ECR standard.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.UpdateImageStorageClass`
- CLI: `aws ecr update-image-storage-class`
- boto3: `update_image_storage_class` (client `ecr`)
- IAM actions: `ecr:UpdateImageStorageClass`

Request (`UpdateImageStorageClassRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the image to transition. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that contains the image to transition. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | yes |  |  |
| `targetStorageClass` | [TargetStorageClass](shapes-1.md#targetstorageclass) | yes |  | The target storage class for the image. |

Response (`UpdateImageStorageClassResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) |  |  |
| `imageStatus` | [ImageStatus](shapes-1.md#imagestatus) |  | The current status of the image after the call to UpdateImageStorageClass is complete. Valid values are `ACTIVE`, `ARCHIVED`, and `ACTIVATING`. |

Errors: [`ImageNotFoundException`](shapes-1.md#imagenotfoundexception), [`ImageStorageClassUpdateNotSupportedException`](shapes-1.md#imagestorageclassupdatenotsupportedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateImageStorageClass`, lines 11775-11794 of the model file, verbatim): To transition an image to Amazon ECR Archive

```json
          {
            "title": "To transition an image to Amazon ECR Archive",
            "documentation": "This example transitions an image with a specific digest in the hello-repository repository to Amazon ECR Archive storage for long-term archival.",
            "input": {
              "registryId": "724772093679",
              "repositoryName": "hello-repository",
              "imageId": {
                "imageDigest": "sha256:0b1a4e0c81c434fa7928e5c4a2651a521ebabc4ff200c65f7e25b99373efca3b"
              },
              "targetStorageClass": "ARCHIVE"
            },
            "output": {
              "registryId": "724772093679",
              "repositoryName": "hello-repository",
              "imageId": {
                "imageDigest": "sha256:0b1a4e0c81c434fa7928e5c4a2651a521ebabc4ff200c65f7e25b99373efca3b"
              },
              "imageStatus": "ARCHIVED"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateImageStorageClass`, lines 11795-11814 of the model file, verbatim): To restore an archived image to Amazon ECR Standard

```json
          {
            "title": "To restore an archived image to Amazon ECR Standard",
            "documentation": "This example restores an archived image with a specific digest back to Amazon ECR Standard storage.",
            "input": {
              "registryId": "724772093679",
              "repositoryName": "hello-repository",
              "imageId": {
                "imageDigest": "sha256:0b1a4e0c81c434fa7928e5c4a2651a521ebabc4ff200c65f7e25b99373efca3b"
              },
              "targetStorageClass": "STANDARD"
            },
            "output": {
              "registryId": "724772093679",
              "repositoryName": "hello-repository",
              "imageId": {
                "imageDigest": "sha256:0b1a4e0c81c434fa7928e5c4a2651a521ebabc4ff200c65f7e25b99373efca3b"
              },
              "imageStatus": "ACTIVATING"
            }
          }
```

### `UpdatePullThroughCacheRule`

- Updates an existing pull through cache rule.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.UpdatePullThroughCacheRule`
- CLI: `aws ecr update-pull-through-cache-rule`
- boto3: `update_pull_through_cache_rule` (client `ecr`)
- IAM actions: `ecr:UpdatePullThroughCacheRule`, `iam:PassRole`

Request (`UpdatePullThroughCacheRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry associated with the pull through cache rule. If you do not specify a registry, the default registry is assumed. |
| `ecrRepositoryPrefix` | string | yes | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The repository name prefix to use when caching images from the source registry. |
| `credentialArn` | string | no | length 50..612; pattern `^arn:aws(-\w+)*:secretsmanager:[a-zA-Z0-9-:]+:secret:ecr\-pullthroughcache\/[a-zA-Z0-9\/_+=.@-]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that identifies the credentials to authenticate to the upstream registry. You can't use this parameter with the Amazon ECR Public Premium upstream registry. |
| `customRoleArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the IAM role that Amazon ECR assumes to authenticate to the upstream registry. This role must be in the same account as the registry that you are configuring.<br>For an Amazon ECR Public Premium upstream registry, specify this role together with `upstreamRoleArn`. If you specify neither role, Amazon ECR uses its service-linked role. |
| `upstreamRoleArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the IAM role in the `aws` partition that Amazon ECR assumes through `customRoleArn` to authenticate to the Amazon ECR Public Premium upstream registry. You can use this parameter only for the Amazon ECR Public Premium upstream registry, and it requires `customRoleArn`. If you omit both `customRoleArn` and `upstreamRoleArn`, Amazon ECR uses its service-linked role. |

Response (`UpdatePullThroughCacheRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ecrRepositoryPrefix` | string | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The Amazon ECR repository prefix associated with the pull through cache rule. |
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `updatedAt` | timestamp |  | The date and time, in JavaScript date format, when the pull through cache rule was updated. |
| `credentialArn` | string | length 50..612; pattern `^arn:aws(-\w+)*:secretsmanager:[a-zA-Z0-9-:]+:secret:ecr\-pullthroughcache\/[a-zA-Z0-9\/_+=.@-]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret associated with the pull through cache rule. |
| `customRoleArn` | string | length 0..2048 | The ARN of the IAM role associated with the pull through cache rule. |
| `upstreamRoleArn` | string | length 0..2048 | The ARN of the IAM role that Amazon ECR assumes to authenticate to the Amazon ECR Public Premium upstream registry. |
| `upstreamRepositoryPrefix` | string | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The upstream repository prefix associated with the pull through cache rule. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`PullThroughCacheRuleNotFoundException`](shapes-1.md#pullthroughcacherulenotfoundexception), [`SecretNotFoundException`](shapes-1.md#secretnotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnableToAccessSecretException`](shapes-1.md#unabletoaccesssecretexception), [`UnableToDecryptSecretValueException`](shapes-1.md#unabletodecryptsecretvalueexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRepositoryCreationTemplate`

- Updates an existing repository creation template.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.UpdateRepositoryCreationTemplate`
- CLI: `aws ecr update-repository-creation-template`
- boto3: `update_repository_creation_template` (client `ecr`)
- IAM actions: `ecr:CreateRepository`, `ecr:PutLifecyclePolicy`, `ecr:SetRepositoryPolicy`, `ecr:UpdateRepositoryCreationTemplate`, `iam:PassRole`

Request (`UpdateRepositoryCreationTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | string | yes | length 1..256; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The repository namespace prefix that matches an existing repository creation template in the registry. All repositories created using this namespace prefix will have the settings defined in this template applied. For example, a prefix of `prod` would apply to all repositories beginning with `prod/`. This includes a repository named `prod/team1` as well as a repository named `prod/repository1`.<br>To apply a template to all repositories in your registry that don't have an associated creation template, you can use `ROOT` as the prefix. |
| `description` | string | no | length 0..256 | A description for the repository creation template. |
| `encryptionConfiguration` | [EncryptionConfigurationForRepositoryCreationTemplate](shapes-1.md#encryptionconfigurationforrepositorycreationtemplate) | no |  |  |
| `resourceTags` | list<[Tag](shapes-1.md#tag)> | no |  | The metadata to apply to the repository to help you categorize and organize. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `imageTagMutability` | [ImageTagMutability](shapes-1.md#imagetagmutability) | no |  | Updates the tag mutability setting for the repository. If this parameter is omitted, the default setting of `MUTABLE` will be used which will allow image tags to be overwritten. If `IMMUTABLE` is specified, all image tags within the repository will be immutable which will prevent them from being overwritten. |
| `imageTagMutabilityExclusionFilters` | list<[ImageTagMutabilityExclusionFilter](shapes-1.md#imagetagmutabilityexclusionfilter)> | no | length 1..5 | A list of filters that specify which image tags should be excluded from the repository creation template's image tag mutability setting. |
| `repositoryPolicy` | string | no | length 0..10240 | Updates the repository policy created using the template. A repository policy is a permissions policy associated with a repository to control access permissions. |
| `lifecyclePolicy` | string | no | length 0..30720 | Updates the lifecycle policy associated with the specified repository creation template. |
| `appliedFor` | list<[RCTAppliedFor](shapes-1.md#rctappliedfor)> | no |  | Updates the list of enumerable strings representing the Amazon ECR repository creation scenarios that this template will apply towards. The supported scenarios are `PULL_THROUGH_CACHE`, `REPLICATION`, and `CREATE_ON_PUSH` |
| `customRoleArn` | string | no | length 0..2048 | The ARN of the role to be assumed by Amazon ECR. This role must be in the same account as the registry that you are configuring. Amazon ECR will assume your supplied role when the customRoleArn is specified. When this field isn't specified, Amazon ECR will use the service-linked role for the repository creation template. |

Response (`UpdateRepositoryCreationTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryCreationTemplate` | [RepositoryCreationTemplate](shapes-1.md#repositorycreationtemplate) |  | The details of the repository creation template associated with the request. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`TemplateNotFoundException`](shapes-1.md#templatenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UploadLayerPart`

- Uploads an image layer part to Amazon ECR.<br>When an image is pushed, each new image layer is uploaded in parts. The maximum size of each image layer part can be 20971520 bytes (or about 20MB). The UploadLayerPart API is called once per each new image layer part.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.UploadLayerPart`
- CLI: `aws ecr upload-layer-part`
- boto3: `upload_layer_part` (client `ecr`)
- IAM actions: `ecr:UploadLayerPart`

Request (`UploadLayerPartRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry to which you are uploading layer parts. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to which you are uploading layer parts. |
| `uploadId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID from a previous InitiateLayerUpload operation to associate with the layer part upload. |
| `partFirstByte` | long | yes | range 0.. | The position of the first byte of the layer part witin the overall image layer. |
| `partLastByte` | long | yes | range 0.. | The position of the last byte of the layer part within the overall image layer. |
| `layerPartBlob` | blob | yes | length 0..20971520 | The base64-encoded layer part payload. |

Response (`UploadLayerPartResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `uploadId` | string | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID associated with the request. |
| `lastByteReceived` | long | range 0.. | The integer value of the last byte received in the request. |

Errors: [`InvalidLayerPartException`](shapes-1.md#invalidlayerpartexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`KmsException`](shapes-1.md#kmsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UploadNotFoundException`](shapes-1.md#uploadnotfoundexception)

### `ValidatePullThroughCacheRule`

- Validates an existing pull through cache rule for an upstream registry that requires authentication. This will retrieve the contents of the Amazon Web Services Secrets Manager secret, verify the syntax, and then validate that authentication to the upstream registry is successful.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.ValidatePullThroughCacheRule`
- CLI: `aws ecr validate-pull-through-cache-rule`
- boto3: `validate_pull_through_cache_rule` (client `ecr`)
- IAM actions: `ecr:ValidatePullThroughCacheRule`

Request (`ValidatePullThroughCacheRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ecrRepositoryPrefix` | string | yes | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The repository name prefix associated with the pull through cache rule. |
| `registryId` | string | no | pattern `^[0-9]{12}$` | The registry ID associated with the pull through cache rule. If you do not specify a registry, the default registry is assumed. |

Response (`ValidatePullThroughCacheRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ecrRepositoryPrefix` | string | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The Amazon ECR repository prefix associated with the pull through cache rule. |
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `upstreamRegistryUrl` | string |  | The upstream registry URL associated with the pull through cache rule. |
| `credentialArn` | string | length 50..612; pattern `^arn:aws(-\w+)*:secretsmanager:[a-zA-Z0-9-:]+:secret:ecr\-pullthroughcache\/[a-zA-Z0-9\/_+=.@-]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret associated with the pull through cache rule. |
| `customRoleArn` | string | length 0..2048 | The ARN of the IAM role associated with the pull through cache rule. |
| `upstreamRoleArn` | string | length 0..2048 | The ARN of the IAM role that Amazon ECR assumes to authenticate to the Amazon ECR Public Premium upstream registry. |
| `upstreamRepositoryPrefix` | string | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The upstream repository prefix associated with the pull through cache rule. |
| `isValid` | boolean | model default `false` | Whether or not the pull through cache rule was validated. If `true`, Amazon ECR was able to reach the upstream registry and authentication was successful. If `false`, there was an issue and validation failed. The `failure` reason indicates the cause. |
| `failure` | string |  | The reason the validation failed. For more details about possible causes and how to address them, see [Using pull through cache rules](https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html) in the Amazon Elastic Container Registry User Guide. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`PullThroughCacheRuleNotFoundException`](shapes-1.md#pullthroughcacherulenotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ecr/2015-09-21/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
