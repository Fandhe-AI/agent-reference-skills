# Amazon Elastic Container Registry API (ecr)

| Name | Description | Path |
|---|---|---|
| `BatchCheckLayerAvailability` | Checks the availability of one or more image layers in a repository. | [operations-1.md](operations-1.md#batchchecklayeravailability) |
| `BatchDeleteImage` | Deletes a list of specified images within a repository. | [operations-1.md](operations-1.md#batchdeleteimage) |
| `BatchGetImage` | Gets detailed information for an image. | [operations-1.md](operations-1.md#batchgetimage) |
| `BatchGetRepositoryScanningConfiguration` | Gets the scanning configuration for one or more repositories. | [operations-1.md](operations-1.md#batchgetrepositoryscanningconfiguration) |
| `CompleteLayerUpload` | Informs Amazon ECR that the image layer upload has completed for a specified registry, repository name, and upload ID. | [operations-1.md](operations-1.md#completelayerupload) |
| `CreatePullThroughCacheRule` | Creates a pull through cache rule. | [operations-1.md](operations-1.md#createpullthroughcacherule) |
| `CreateRepository` | Creates a repository. | [operations-1.md](operations-1.md#createrepository) |
| `CreateRepositoryCreationTemplate` | Creates a repository creation template. | [operations-1.md](operations-1.md#createrepositorycreationtemplate) |
| `DeleteLifecyclePolicy` | Deletes the lifecycle policy associated with the specified repository. | [operations-1.md](operations-1.md#deletelifecyclepolicy) |
| `DeletePullThroughCacheRule` | Deletes a pull through cache rule. | [operations-1.md](operations-1.md#deletepullthroughcacherule) |
| `DeleteRegistryPolicy` | Deletes the registry permissions policy. | [operations-1.md](operations-1.md#deleteregistrypolicy) |
| `DeleteRepository` | Deletes a repository. | [operations-1.md](operations-1.md#deleterepository) |
| `DeleteRepositoryCreationTemplate` | Deletes a repository creation template. | [operations-1.md](operations-1.md#deleterepositorycreationtemplate) |
| `DeleteRepositoryPolicy` | Deletes the repository policy associated with the specified repository. | [operations-1.md](operations-1.md#deleterepositorypolicy) |
| `DeleteSigningConfiguration` | Deletes the registry's signing configuration. | [operations-1.md](operations-1.md#deletesigningconfiguration) |
| `DeregisterPullTimeUpdateExclusion` | Removes a principal from the pull time update exclusion list for a registry. | [operations-1.md](operations-1.md#deregisterpulltimeupdateexclusion) |
| `DescribeImageReplicationStatus` | Returns the replication status for a specified image. | [operations-1.md](operations-1.md#describeimagereplicationstatus) |
| `DescribeImageScanFindings` | Returns the scan findings for the specified image. | [operations-1.md](operations-1.md#describeimagescanfindings) |
| `DescribeImageSigningStatus` | Returns the signing status for a specified image. | [operations-1.md](operations-1.md#describeimagesigningstatus) |
| `DescribeImages` | Returns metadata about the images in a repository. | [operations-1.md](operations-1.md#describeimages) |
| `DescribePullThroughCacheRules` | Returns the pull through cache rules for a registry. | [operations-1.md](operations-1.md#describepullthroughcacherules) |
| `DescribeRegistry` | Describes the settings for a registry. | [operations-1.md](operations-1.md#describeregistry) |
| `DescribeReplicationBackfillResults` | Returns the status, progress, and per-image results for a replication backfill. | [operations-1.md](operations-1.md#describereplicationbackfillresults) |
| `DescribeRepositories` | Describes image repositories in a registry. | [operations-1.md](operations-1.md#describerepositories) |
| `DescribeRepositoryCreationTemplates` | Returns details about the repository creation templates in a registry. | [operations-1.md](operations-1.md#describerepositorycreationtemplates) |
| `GetAccountSetting` | Retrieves the account setting value for the specified setting name. | [operations-1.md](operations-1.md#getaccountsetting) |
| `GetAuthorizationToken` | Retrieves an authorization token. | [operations-1.md](operations-1.md#getauthorizationtoken) |
| `GetDownloadUrlForLayer` | Retrieves the pre-signed Amazon S3 download URL corresponding to an image layer. | [operations-1.md](operations-1.md#getdownloadurlforlayer) |
| `GetLifecyclePolicy` | Retrieves the lifecycle policy for the specified repository. | [operations-1.md](operations-1.md#getlifecyclepolicy) |
| `GetLifecyclePolicyPreview` | Retrieves the results of the lifecycle policy preview request for the specified repository. | [operations-1.md](operations-1.md#getlifecyclepolicypreview) |
| `GetRegistryPolicy` | Retrieves the permissions policy for a registry. | [operations-1.md](operations-1.md#getregistrypolicy) |
| `GetRegistryScanningConfiguration` | Retrieves the scanning configuration for a registry. | [operations-1.md](operations-1.md#getregistryscanningconfiguration) |
| `GetRepositoryPolicy` | Retrieves the repository policy for the specified repository. | [operations-1.md](operations-1.md#getrepositorypolicy) |
| `GetSigningConfiguration` | Retrieves the registry's signing configuration, which defines rules for automatically signing images using Amazon Web ... | [operations-1.md](operations-1.md#getsigningconfiguration) |
| `InitiateLayerUpload` | Notifies Amazon ECR that you intend to upload an image layer. | [operations-1.md](operations-1.md#initiatelayerupload) |
| `ListImageReferrers` | Lists the artifacts associated with a specified subject image. | [operations-1.md](operations-1.md#listimagereferrers) |
| `ListImages` | Lists all the image IDs for the specified repository. | [operations-1.md](operations-1.md#listimages) |
| `ListPullTimeUpdateExclusions` | Lists the IAM principals that are excluded from having their image pull times recorded. | [operations-1.md](operations-1.md#listpulltimeupdateexclusions) |
| `ListReplicationBackfills` | Lists the replication backfills for a registry, including their status and progress. | [operations-1.md](operations-1.md#listreplicationbackfills) |
| `ListTagsForResource` | List the tags for an Amazon ECR resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutAccountSetting` | Allows you to change the basic scan type version or registry policy scope. | [operations-1.md](operations-1.md#putaccountsetting) |
| `PutImage` | Creates or updates the image manifest and tags associated with an image. | [operations-1.md](operations-1.md#putimage) |
| `PutImageScanningConfiguration` | Updates the image scanning configuration for the specified repository. | [operations-1.md](operations-1.md#putimagescanningconfiguration) |
| `PutImageTagMutability` | Updates the image tag mutability settings for the specified repository. | [operations-2.md](operations-2.md#putimagetagmutability) |
| `PutLifecyclePolicy` | Creates or updates the lifecycle policy for the specified repository. | [operations-2.md](operations-2.md#putlifecyclepolicy) |
| `PutRegistryPolicy` | Creates or updates the permissions policy for your registry. | [operations-2.md](operations-2.md#putregistrypolicy) |
| `PutRegistryScanningConfiguration` | Creates or updates the scanning configuration for your private registry. | [operations-2.md](operations-2.md#putregistryscanningconfiguration) |
| `PutReplicationConfiguration` | Creates or updates the replication configuration for a registry. | [operations-2.md](operations-2.md#putreplicationconfiguration) |
| `PutSigningConfiguration` | Creates or updates the registry's signing configuration, which defines rules for automatically signing images with ... | [operations-2.md](operations-2.md#putsigningconfiguration) |
| `RegisterPullTimeUpdateExclusion` | Adds an IAM principal to the pull time update exclusion list for a registry. | [operations-2.md](operations-2.md#registerpulltimeupdateexclusion) |
| `SetRepositoryPolicy` | Applies a repository policy to the specified repository to control access permissions. | [operations-2.md](operations-2.md#setrepositorypolicy) |
| `StartImageScan` | Starts a basic image vulnerability scan. | [operations-2.md](operations-2.md#startimagescan) |
| `StartLifecyclePolicyPreview` | Starts a preview of a lifecycle policy for the specified repository. | [operations-2.md](operations-2.md#startlifecyclepolicypreview) |
| `StartReplicationBackfill` | Starts a replication backfill for a registry. | [operations-2.md](operations-2.md#startreplicationbackfill) |
| `StopReplicationBackfill` | Stops an in progress replication backfill for a registry. | [operations-2.md](operations-2.md#stopreplicationbackfill) |
| `TagResource` | Adds specified tags to a resource with the specified ARN. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Deletes specified tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateImageStorageClass` | Transitions an image between storage classes. | [operations-2.md](operations-2.md#updateimagestorageclass) |
| `UpdatePullThroughCacheRule` | Updates an existing pull through cache rule. | [operations-2.md](operations-2.md#updatepullthroughcacherule) |
| `UpdateRepositoryCreationTemplate` | Updates an existing repository creation template. | [operations-2.md](operations-2.md#updaterepositorycreationtemplate) |
| `UploadLayerPart` | Uploads an image layer part to Amazon ECR. | [operations-2.md](operations-2.md#uploadlayerpart) |
| `ValidatePullThroughCacheRule` | Validates an existing pull through cache rule for an upstream registry that requires authentication. | [operations-2.md](operations-2.md#validatepullthroughcacherule) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `ecr`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `ecr`. | [shapes-2.md](shapes-2.md) |
