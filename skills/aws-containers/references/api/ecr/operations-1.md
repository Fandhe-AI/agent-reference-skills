---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json
---

# Amazon Elastic Container Registry operations (ecr) (part 1/2)

## Signature / Usage

Operations of `ecr` (sdkId `ECR`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `BatchCheckLayerAvailability`

- Checks the availability of one or more image layers in a repository.<br>When an image is pushed to a repository, each image layer is checked to verify if it has been uploaded before. If it has been uploaded, then the image layer is skipped.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.BatchCheckLayerAvailability`
- CLI: `aws ecr batch-check-layer-availability`
- boto3: `batch_check_layer_availability` (client `ecr`)
- IAM actions: `ecr:BatchCheckLayerAvailability`

Request (`BatchCheckLayerAvailabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the image layers to check. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that is associated with the image layers to check. |
| `layerDigests` | list<string> | yes | length 1..100 | The digests of the image layers to check. |

Response (`BatchCheckLayerAvailabilityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `layers` | list<[Layer](shapes-1.md#layer)> |  | A list of image layer objects corresponding to the image layer references in the request. |
| `failures` | list<[LayerFailure](shapes-1.md#layerfailure)> |  | Any failures associated with the call. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

### `BatchDeleteImage`

- Deletes a list of specified images within a repository. Images are specified with either an `imageTag` or `imageDigest`.<br>You can remove a tag from an image by specifying the image's tag in your request. When you remove the last tag from an image, the image is deleted from your repository.<br>You can completely delete an image (and all of its tags) by specifying the image's digest in your request.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.BatchDeleteImage`
- CLI: `aws ecr batch-delete-image`
- boto3: `batch_delete_image` (client `ecr`)
- IAM actions: `ecr:BatchDeleteImage`

Request (`BatchDeleteImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the image to delete. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository that contains the image to delete. |
| `imageIds` | list<[ImageIdentifier](shapes-1.md#imageidentifier)> | yes | length 1..100 | A list of image ID references that correspond to images to delete. The format of the `imageIds` reference is `imageTag=tag` or `imageDigest=digest`. |

Response (`BatchDeleteImageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `imageIds` | list<[ImageIdentifier](shapes-1.md#imageidentifier)> | length 1..100 | The image IDs of the deleted images. |
| `failures` | list<[ImageFailure](shapes-1.md#imagefailure)> |  | Any failures associated with the call. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

Example from the model (`smithy.api#examples` of `BatchDeleteImage`, lines 2977-3000 of the model file, verbatim): To delete multiple images

```json
          {
            "title": "To delete multiple images",
            "documentation": "This example deletes images with the tags precise and trusty in a repository called ubuntu in the default registry for an account.",
            "input": {
              "repositoryName": "ubuntu",
              "imageIds": [
                {
                  "imageTag": "precise"
                },
                {
                  "imageTag": "trusty"
                }
              ]
            },
            "output": {
              "failures": [],
              "imageIds": [
                {
                  "imageTag": "precise",
                  "imageDigest": "sha256:examplee6d1e504117a17000003d3753086354a38375961f2e665416ef4b1b2f"
                }
              ]
            }
          }
```

### `BatchGetImage`

- Gets detailed information for an image. Images are specified with either an `imageTag` or `imageDigest`.<br>When an image is pulled, the BatchGetImage API is called once to retrieve the image manifest.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.BatchGetImage`
- CLI: `aws ecr batch-get-image`
- boto3: `batch_get_image` (client `ecr`)
- IAM actions: `ecr:BatchGetImage`, `ecr:BatchImportUpstreamImage`, `ecr:CreateRepository`, `ecr:TagResource`

Request (`BatchGetImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the images to describe. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository that contains the images to describe. |
| `imageIds` | list<[ImageIdentifier](shapes-1.md#imageidentifier)> | yes | length 1..100 | A list of image ID references that correspond to images to describe. The format of the `imageIds` reference is `imageTag=tag` or `imageDigest=digest`. |
| `acceptedMediaTypes` | list<string> | no | length 1..100 | The accepted media types for the request.<br>Valid values: `application/vnd.docker.distribution.manifest.v1+json` \| `application/vnd.docker.distribution.manifest.v2+json` \| `application/vnd.oci.image.manifest.v1+json` |

Response (`BatchGetImageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `images` | list<[Image](shapes-1.md#image)> |  | A list of image objects corresponding to the image references in the request. |
| `failures` | list<[ImageFailure](shapes-1.md#imagefailure)> |  | Any failures associated with the call. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnableToGetUpstreamImageException`](shapes-1.md#unabletogetupstreamimageexception)

Example from the model (`smithy.api#examples` of `BatchGetImage`, lines 3081-3106 of the model file, verbatim): To obtain multiple images in a single request

```json
          {
            "title": "To obtain multiple images in a single request",
            "documentation": "This example obtains information for an image with a specified image digest ID from the repository named ubuntu in the current account.",
            "input": {
              "repositoryName": "ubuntu",
              "imageIds": [
                {
                  "imageTag": "precise"
                }
              ]
            },
            "output": {
              "images": [
                {
                  "imageManifest": "{\n \"schemaVersion\": 1,\n \"name\": \"ubuntu\",\n \"tag\": \"precise\",\n...",
                  "repositoryName": "ubuntu",
                  "registryId": "244698725403",
                  "imageId": {
                    "imageTag": "precise",
                    "imageDigest": "sha256:example76bdff6d83a09ba2a818f0d00000063724a9ac3ba5019c56f74ebf42a"
                  }
                }
              ],
              "failures": []
            }
          }
```

### `BatchGetRepositoryScanningConfiguration`

- Gets the scanning configuration for one or more repositories.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.BatchGetRepositoryScanningConfiguration`
- CLI: `aws ecr batch-get-repository-scanning-configuration`
- boto3: `batch_get_repository_scanning_configuration` (client `ecr`)
- IAM actions: `ecr:BatchGetRepositoryScanningConfiguration`

Request (`BatchGetRepositoryScanningConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryNames` | list<string> | yes | length 1..25 | One or more repository names to get the scanning configuration for. |

Response (`BatchGetRepositoryScanningConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `scanningConfigurations` | list<[RepositoryScanningConfiguration](shapes-1.md#repositoryscanningconfiguration)> |  | The scanning configuration for the requested repositories. |
| `failures` | list<[RepositoryScanningConfigurationFailure](shapes-1.md#repositoryscanningconfigurationfailure)> |  | Any failures associated with the call. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `CompleteLayerUpload`

- Informs Amazon ECR that the image layer upload has completed for a specified registry, repository name, and upload ID. You can optionally provide a `sha256` digest of the image layer for data validation purposes.<br>When an image is pushed, the CompleteLayerUpload API is called once per each new image layer to verify that the upload has completed.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.CompleteLayerUpload`
- CLI: `aws ecr complete-layer-upload`
- boto3: `complete_layer_upload` (client `ecr`)
- IAM actions: `ecr:CompleteLayerUpload`

Request (`CompleteLayerUploadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry to which to upload layers. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to associate with the image layer. |
| `uploadId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID from a previous InitiateLayerUpload operation to associate with the image layer. |
| `layerDigests` | list<string> | yes | length 1..100 | The `sha256` digest of the image layer. |

Response (`CompleteLayerUploadResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `uploadId` | string | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID associated with the layer. |
| `layerDigest` | string | pattern `^[a-zA-Z0-9-_+.]+:[a-fA-F0-9]+$` | The `sha256` digest of the image layer. |

Errors: [`EmptyUploadException`](shapes-1.md#emptyuploadexception), [`InvalidLayerException`](shapes-1.md#invalidlayerexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`KmsException`](shapes-1.md#kmsexception), [`LayerAlreadyExistsException`](shapes-1.md#layeralreadyexistsexception), [`LayerPartTooSmallException`](shapes-1.md#layerparttoosmallexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UploadNotFoundException`](shapes-1.md#uploadnotfoundexception)

### `CreatePullThroughCacheRule`

- Creates a pull through cache rule. A pull through cache rule provides a way to cache images from an upstream registry source in your Amazon ECR private registry. For more information, see [Using pull through cache rules](https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html) in the Amazon Elastic Container Registry User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.CreatePullThroughCacheRule`
- CLI: `aws ecr create-pull-through-cache-rule`
- boto3: `create_pull_through_cache_rule` (client `ecr`)
- IAM actions: `ecr:CreatePullThroughCacheRule`, `iam:PassRole`

Request (`CreatePullThroughCacheRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ecrRepositoryPrefix` | string | yes | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The repository name prefix to use when caching images from the source registry.<br>Important:<br>There is always an assumed `/` applied to the end of the prefix. If you specify `ecr-public` as the prefix, Amazon ECR treats that as `ecr-public/`. |
| `upstreamRegistryUrl` | string | yes |  | The registry URL of the upstream public registry to use as the source for the pull through cache rule. The following is the syntax to use for each supported upstream registry.<br>- Amazon ECR (`ecr`) – `<accountId>.dkr.ecr.<region>.amazonaws.com`<br>- Amazon ECR Public (`ecr-public`) – `public.ecr.aws`<br>- Amazon ECR Public Premium (`ecr-public-premium`) – `ecr-premium.aws.com`, the registry endpoint for Amazon ECR Public Premium images<br>- Docker Hub (`docker-hub`) – `registry-1.docker.io`<br>- GitHub Container Registry (`github-container-registry`) – `ghcr.io`<br>- GitLab Container Registry (`gitlab-container-registry`) – `registry.gitlab.com`<br>- Kubernetes (`k8s`) – `registry.k8s.io`<br>- Microsoft Azure Container Registry (`azure-container-registry`) – `<custom>.azurecr.io`<br>- Quay (`quay`) – `quay.io` |
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry to create the pull through cache rule for. If you do not specify a registry, the default registry is assumed. |
| `upstreamRegistry` | [UpstreamRegistry](shapes-1.md#upstreamregistry) | no |  | The name of the upstream registry. |
| `credentialArn` | string | no | length 50..612; pattern `^arn:aws(-\w+)*:secretsmanager:[a-zA-Z0-9-:]+:secret:ecr\-pullthroughcache\/[a-zA-Z0-9\/_+=.@-]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that identifies the credentials to authenticate to the upstream registry. You can't use this parameter with the Amazon ECR Public Premium upstream registry. |
| `customRoleArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the IAM role that Amazon ECR assumes to authenticate to the upstream registry. This role must be in the same account as the registry that you are configuring.<br>For an Amazon ECR Public Premium upstream registry, specify this role together with `upstreamRoleArn`. If you specify neither role, Amazon ECR uses its service-linked role. |
| `upstreamRoleArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the IAM role in the `aws` partition that Amazon ECR assumes through `customRoleArn` to authenticate to the Amazon ECR Public Premium upstream registry. You can use this parameter only for the Amazon ECR Public Premium upstream registry, and it requires `customRoleArn`. |
| `upstreamRepositoryPrefix` | string | no | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The repository name prefix of the upstream registry to match with the upstream repository name. When this field isn't specified, Amazon ECR will use the `ROOT`. |

Response (`CreatePullThroughCacheRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ecrRepositoryPrefix` | string | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The Amazon ECR repository prefix associated with the pull through cache rule. |
| `upstreamRegistryUrl` | string |  | The upstream registry URL associated with the pull through cache rule. |
| `createdAt` | timestamp |  | The date and time, in JavaScript date format, when the pull through cache rule was created. |
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `upstreamRegistry` | [UpstreamRegistry](shapes-1.md#upstreamregistry) |  | The name of the upstream registry associated with the pull through cache rule. |
| `credentialArn` | string | length 50..612; pattern `^arn:aws(-\w+)*:secretsmanager:[a-zA-Z0-9-:]+:secret:ecr\-pullthroughcache\/[a-zA-Z0-9\/_+=.@-]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret associated with the pull through cache rule. |
| `customRoleArn` | string | length 0..2048 | The ARN of the IAM role associated with the pull through cache rule. |
| `upstreamRoleArn` | string | length 0..2048 | The ARN of the IAM role that Amazon ECR assumes to authenticate to the Amazon ECR Public Premium upstream registry. |
| `upstreamRepositoryPrefix` | string | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The upstream repository prefix associated with the pull through cache rule. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PullThroughCacheRuleAlreadyExistsException`](shapes-1.md#pullthroughcacherulealreadyexistsexception), [`SecretNotFoundException`](shapes-1.md#secretnotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnableToAccessSecretException`](shapes-1.md#unabletoaccesssecretexception), [`UnableToDecryptSecretValueException`](shapes-1.md#unabletodecryptsecretvalueexception), [`UnsupportedUpstreamRegistryException`](shapes-1.md#unsupportedupstreamregistryexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRepository`

- Creates a repository. For more information, see [Amazon ECR repositories](https://docs.aws.amazon.com/AmazonECR/latest/userguide/Repositories.html) in the Amazon Elastic Container Registry User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.CreateRepository`
- CLI: `aws ecr create-repository`
- boto3: `create_repository` (client `ecr`)
- IAM actions: `ecr:CreateRepository`, `ecr:TagResource`

Request (`CreateRepositoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry to create the repository. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name to use for the repository. The repository name may be specified on its own (such as `nginx-web-app`) or it can be prepended with a namespace to group the repository into a category (such as `project-a/nginx-web-app`).<br>The repository name must start with a letter and can only contain lowercase letters, numbers, hyphens, underscores, and forward slashes. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no |  | The metadata that you apply to the repository to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `imageTagMutability` | [ImageTagMutability](shapes-1.md#imagetagmutability) | no |  | The tag mutability setting for the repository. If this parameter is omitted, the default setting of `MUTABLE` will be used which will allow image tags to be overwritten. If `IMMUTABLE` is specified, all image tags within the repository will be immutable which will prevent them from being overwritten. |
| `imageTagMutabilityExclusionFilters` | list<[ImageTagMutabilityExclusionFilter](shapes-1.md#imagetagmutabilityexclusionfilter)> | no | length 1..5 | A list of filters that specify which image tags should be excluded from the repository's image tag mutability setting. |
| `imageScanningConfiguration` | [ImageScanningConfiguration](shapes-1.md#imagescanningconfiguration) | no |  | Important:<br>The `imageScanningConfiguration` parameter is being deprecated, in favor of specifying the image scanning configuration at the registry level. For more information, see `PutRegistryScanningConfiguration`.<br>The image scanning configuration for the repository. This determines whether images are scanned for known vulnerabilities after being pushed to the repository. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration for the repository. This determines how the contents of your repository are encrypted at rest. |

Response (`CreateRepositoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repository` | [Repository](shapes-1.md#repository) |  | The repository that was created. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`KmsException`](shapes-1.md#kmsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryAlreadyExistsException`](shapes-1.md#repositoryalreadyexistsexception), [`ServerException`](shapes-1.md#serverexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

Example from the model (`smithy.api#examples` of `CreateRepository`, lines 3561-3574 of the model file, verbatim): To create a new repository

```json
          {
            "title": "To create a new repository",
            "documentation": "This example creates a repository called nginx-web-app inside the project-a namespace in the default registry for an account.",
            "input": {
              "repositoryName": "project-a/nginx-web-app"
            },
            "output": {
              "repository": {
                "registryId": "012345678901",
                "repositoryName": "project-a/nginx-web-app",
                "repositoryArn": "arn:aws:ecr:us-west-2:012345678901:repository/project-a/nginx-web-app"
              }
            }
          }
```

### `CreateRepositoryCreationTemplate`

- Creates a repository creation template. This template is used to define the settings for repositories created by Amazon ECR on your behalf. For example, repositories created through pull through cache actions. For more information, see [Private repository creation templates](https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-creation-templates.html) in the Amazon Elastic Container Registry User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.CreateRepositoryCreationTemplate`
- CLI: `aws ecr create-repository-creation-template`
- boto3: `create_repository_creation_template` (client `ecr`)
- IAM actions: `ecr:CreateRepository`, `ecr:CreateRepositoryCreationTemplate`, `ecr:PutLifecyclePolicy`, `ecr:SetRepositoryPolicy`, `iam:PassRole`

Request (`CreateRepositoryCreationTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | string | yes | length 1..256; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The repository namespace prefix to associate with the template. All repositories created using this namespace prefix will have the settings defined in this template applied. For example, a prefix of `prod` would apply to all repositories beginning with `prod/`. Similarly, a prefix of `prod/team` would apply to all repositories beginning with `prod/team/`.<br>To apply a template to all repositories in your registry that don't have an associated creation template, you can use `ROOT` as the prefix.<br>Important:<br>There is always an assumed `/` applied to the end of the prefix. If you specify `ecr-public` as the prefix, Amazon ECR treats that as `ecr-public/`. When using a pull through cache rule, the repository prefix you specify during rule creation is what you should specify as your repository creation template prefix as well. |
| `description` | string | no | length 0..256 | A description for the repository creation template. |
| `encryptionConfiguration` | [EncryptionConfigurationForRepositoryCreationTemplate](shapes-1.md#encryptionconfigurationforrepositorycreationtemplate) | no |  | The encryption configuration to use for repositories created using the template. |
| `resourceTags` | list<[Tag](shapes-1.md#tag)> | no |  | The metadata to apply to the repository to help you categorize and organize. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `imageTagMutability` | [ImageTagMutability](shapes-1.md#imagetagmutability) | no |  | The tag mutability setting for the repository. If this parameter is omitted, the default setting of `MUTABLE` will be used which will allow image tags to be overwritten. If `IMMUTABLE` is specified, all image tags within the repository will be immutable which will prevent them from being overwritten. |
| `imageTagMutabilityExclusionFilters` | list<[ImageTagMutabilityExclusionFilter](shapes-1.md#imagetagmutabilityexclusionfilter)> | no | length 1..5 | A list of filters that specify which image tags should be excluded from the repository creation template's image tag mutability setting. |
| `repositoryPolicy` | string | no | length 0..10240 | The repository policy to apply to repositories created using the template. A repository policy is a permissions policy associated with a repository to control access permissions. |
| `lifecyclePolicy` | string | no | length 0..30720 | The lifecycle policy to use for repositories created using the template. |
| `appliedFor` | list<[RCTAppliedFor](shapes-1.md#rctappliedfor)> | yes |  | A list of enumerable strings representing the Amazon ECR repository creation scenarios that this template will apply towards. The supported scenarios are `PULL_THROUGH_CACHE`, `REPLICATION`, and `CREATE_ON_PUSH` |
| `customRoleArn` | string | no | length 0..2048 | The ARN of the role to be assumed by Amazon ECR. This role must be in the same account as the registry that you are configuring. Amazon ECR will assume your supplied role when the customRoleArn is specified. When this field isn't specified, Amazon ECR will use the service-linked role for the repository creation template. |

Response (`CreateRepositoryCreationTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryCreationTemplate` | [RepositoryCreationTemplate](shapes-1.md#repositorycreationtemplate) |  | The details of the repository creation template associated with the request. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServerException`](shapes-1.md#serverexception), [`TemplateAlreadyExistsException`](shapes-1.md#templatealreadyexistsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLifecyclePolicy`

- Deletes the lifecycle policy associated with the specified repository.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DeleteLifecyclePolicy`
- CLI: `aws ecr delete-lifecycle-policy`
- boto3: `delete_lifecycle_policy` (client `ecr`)
- IAM actions: `ecr:DeleteLifecyclePolicy`

Request (`DeleteLifecyclePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository. |

Response (`DeleteLifecyclePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `lifecyclePolicyText` | string | length 100..30720 | The JSON lifecycle policy text. |
| `lastEvaluatedAt` | timestamp |  | The time stamp of the last time that the lifecycle policy was run. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LifecyclePolicyNotFoundException`](shapes-1.md#lifecyclepolicynotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePullThroughCacheRule`

- Deletes a pull through cache rule.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DeletePullThroughCacheRule`
- CLI: `aws ecr delete-pull-through-cache-rule`
- boto3: `delete_pull_through_cache_rule` (client `ecr`)
- IAM actions: `ecr:DeletePullThroughCacheRule`

Request (`DeletePullThroughCacheRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ecrRepositoryPrefix` | string | yes | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The Amazon ECR repository prefix associated with the pull through cache rule to delete. |
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the pull through cache rule. If you do not specify a registry, the default registry is assumed. |

Response (`DeletePullThroughCacheRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ecrRepositoryPrefix` | string | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The Amazon ECR repository prefix associated with the request. |
| `upstreamRegistryUrl` | string |  | The upstream registry URL associated with the pull through cache rule. |
| `createdAt` | timestamp |  | The timestamp associated with the pull through cache rule. |
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `credentialArn` | string | length 50..612; pattern `^arn:aws(-\w+)*:secretsmanager:[a-zA-Z0-9-:]+:secret:ecr\-pullthroughcache\/[a-zA-Z0-9\/_+=.@-]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret associated with the pull through cache rule. |
| `customRoleArn` | string | length 0..2048 | The ARN of the IAM role associated with the pull through cache rule. |
| `upstreamRoleArn` | string | length 0..2048 | The ARN of the IAM role that Amazon ECR assumes to authenticate to the Amazon ECR Public Premium upstream registry. |
| `upstreamRepositoryPrefix` | string | length 2..30; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The upstream repository prefix associated with the pull through cache rule. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`PullThroughCacheRuleNotFoundException`](shapes-1.md#pullthroughcacherulenotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRegistryPolicy`

- Deletes the registry permissions policy.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DeleteRegistryPolicy`
- CLI: `aws ecr delete-registry-policy`
- boto3: `delete_registry_policy` (client `ecr`)
- IAM actions: `ecr:DeleteRegistryPolicy`

Request (`DeleteRegistryPolicyRequest`):

(no members)

Response (`DeleteRegistryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `policyText` | string | length 0..10240 | The contents of the registry permissions policy that was deleted. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RegistryPolicyNotFoundException`](shapes-1.md#registrypolicynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRepository`

- Deletes a repository. If the repository isn't empty, you must either delete the contents of the repository or use the `force` option to delete the repository and have Amazon ECR delete all of its contents on your behalf.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DeleteRepository`
- CLI: `aws ecr delete-repository`
- boto3: `delete_repository` (client `ecr`)
- IAM actions: `ecr:DeleteRepository`

Request (`DeleteRepositoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository to delete. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to delete. |
| `force` | boolean | no | model default `false` | If true, deleting the repository force deletes the contents of the repository. If false, the repository must be empty before attempting to delete it. |

Response (`DeleteRepositoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repository` | [Repository](shapes-1.md#repository) |  | The repository that was deleted. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`KmsException`](shapes-1.md#kmsexception), [`RepositoryNotEmptyException`](shapes-1.md#repositorynotemptyexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

Example from the model (`smithy.api#examples` of `DeleteRepository`, lines 4179-4193 of the model file, verbatim): To force delete a repository

```json
          {
            "title": "To force delete a repository",
            "documentation": "This example force deletes a repository named ubuntu in the default registry for an account. The force parameter is required if the repository contains images.",
            "input": {
              "repositoryName": "ubuntu",
              "force": true
            },
            "output": {
              "repository": {
                "registryId": "012345678901",
                "repositoryName": "ubuntu",
                "repositoryArn": "arn:aws:ecr:us-west-2:012345678901:repository/ubuntu"
              }
            }
          }
```

### `DeleteRepositoryCreationTemplate`

- Deletes a repository creation template.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DeleteRepositoryCreationTemplate`
- CLI: `aws ecr delete-repository-creation-template`
- boto3: `delete_repository_creation_template` (client `ecr`)
- IAM actions: `ecr:DeleteRepositoryCreationTemplate`

Request (`DeleteRepositoryCreationTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | string | yes | length 1..256; pattern `^([a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*\/?\|ROOT)$` | The repository namespace prefix associated with the repository creation template. |

Response (`DeleteRepositoryCreationTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryCreationTemplate` | [RepositoryCreationTemplate](shapes-1.md#repositorycreationtemplate) |  | The details of the repository creation template that was deleted. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`TemplateNotFoundException`](shapes-1.md#templatenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRepositoryPolicy`

- Deletes the repository policy associated with the specified repository.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DeleteRepositoryPolicy`
- CLI: `aws ecr delete-repository-policy`
- boto3: `delete_repository_policy` (client `ecr`)
- IAM actions: `ecr:DeleteRepositoryPolicy`

Request (`DeleteRepositoryPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository policy to delete. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that is associated with the repository policy to delete. |

Response (`DeleteRepositoryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `policyText` | string | length 0..10240 | The JSON repository policy that was deleted from the repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`RepositoryPolicyNotFoundException`](shapes-1.md#repositorypolicynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

Example from the model (`smithy.api#examples` of `DeleteRepositoryPolicy`, lines 4283-4294 of the model file, verbatim): To delete the policy associated with a repository

```json
          {
            "title": "To delete the policy associated with a repository",
            "documentation": "This example deletes the policy associated with the repository named ubuntu in the current account.",
            "input": {
              "repositoryName": "ubuntu"
            },
            "output": {
              "policyText": "{ ... }",
              "repositoryName": "ubuntu",
              "registryId": "012345678901"
            }
          }
```

### `DeleteSigningConfiguration`

- Deletes the registry's signing configuration. Images pushed after deletion of the signing configuration will no longer be automatically signed.<br>For more information, see [Managed signing](https://docs.aws.amazon.com/AmazonECR/latest/userguide/managed-signing.html) in the Amazon Elastic Container Registry User Guide.<br>Note:<br>Deleting the signing configuration does not affect existing image signatures.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DeleteSigningConfiguration`
- CLI: `aws ecr delete-signing-configuration`
- boto3: `delete_signing_configuration` (client `ecr`)
- IAM actions: `ecr:DeleteSigningConfiguration`

Request (`DeleteSigningConfigurationRequest`):

(no members)

Response (`DeleteSigningConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry. |
| `signingConfiguration` | [SigningConfiguration](shapes-1.md#signingconfiguration) |  | The registry's deleted signing configuration. |

Errors: [`ServerException`](shapes-1.md#serverexception), [`SigningConfigurationNotFoundException`](shapes-1.md#signingconfigurationnotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeregisterPullTimeUpdateExclusion`

- Removes a principal from the pull time update exclusion list for a registry. Once removed, Amazon ECR will resume updating the pull time if the specified principal pulls an image.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DeregisterPullTimeUpdateExclusion`
- CLI: `aws ecr deregister-pull-time-update-exclusion`
- boto3: `deregister_pull_time_update_exclusion` (client `ecr`)
- IAM actions: `ecr:DeregisterPullTimeUpdateExclusion`

Request (`DeregisterPullTimeUpdateExclusionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalArn` | string | yes | length 0..200; pattern `^arn:aws(-[a-z]+)*:iam::[0-9]{12}:(role\|user)/[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the IAM principal to remove from the pull time update exclusion list. |

Response (`DeregisterPullTimeUpdateExclusionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `principalArn` | string | length 0..200; pattern `^arn:aws(-[a-z]+)*:iam::[0-9]{12}:(role\|user)/[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the IAM principal that was removed from the pull time update exclusion list. |

Errors: [`ExclusionNotFoundException`](shapes-1.md#exclusionnotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeregisterPullTimeUpdateExclusion`, lines 4465-4474 of the model file, verbatim): To remove a principal from the pull time exclusion list

```json
          {
            "title": "To remove a principal from the pull time exclusion list",
            "documentation": "This example removes an IAM role from the pull time update exclusion list. Amazon ECR will resume recording image pull timestamps for this principal.",
            "input": {
              "principalArn": "arn:aws:iam::012345678910:role/ECRAccess"
            },
            "output": {
              "principalArn": "arn:aws:iam::012345678910:role/ECRAccess"
            }
          }
```

### `DescribeImageReplicationStatus`

- Returns the replication status for a specified image.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DescribeImageReplicationStatus`
- CLI: `aws ecr describe-image-replication-status`
- boto3: `describe_image_replication_status` (client `ecr`)
- IAM actions: `ecr:DescribeImageReplicationStatus`

Request (`DescribeImageReplicationStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that the image is in. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | yes |  |  |
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry. If you do not specify a registry, the default registry is assumed. |

Response (`DescribeImageReplicationStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) |  |  |
| `replicationStatuses` | list<[ImageReplicationStatus](shapes-1.md#imagereplicationstatus)> |  | The replication status details for the images in the specified repository. |

Errors: [`ImageNotFoundException`](shapes-1.md#imagenotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeImageScanFindings`

- Returns the scan findings for the specified image.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DescribeImageScanFindings`
- CLI: `aws ecr describe-image-scan-findings`
- boto3: `describe_image_scan_findings` (client `ecr`)
- IAM actions: `ecr:DescribeImageScanFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`DescribeImageScanFindingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository in which to describe the image scan findings for. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository for the image for which to describe the scan findings. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | yes |  |  |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `DescribeImageScanFindings` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of image scan results returned by `DescribeImageScanFindings` in paginated output. When this parameter is used, `DescribeImageScanFindings` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeImageScanFindings` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter is not used, then `DescribeImageScanFindings` returns up to 100 results and a `nextToken` value, if applicable. |

Response (`DescribeImageScanFindingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) |  |  |
| `imageScanStatus` | [ImageScanStatus](shapes-1.md#imagescanstatus) |  | The current state of the scan. |
| `imageScanFindings` | [ImageScanFindings](shapes-2.md#imagescanfindings) |  | The information contained in the image scan findings. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeImageScanFindings` request. When the results of a `DescribeImageScanFindings` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`ImageNotFoundException`](shapes-1.md#imagenotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ScanNotFoundException`](shapes-1.md#scannotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeImageSigningStatus`

- Returns the signing status for a specified image. If the image matched signing rules that reference different signing profiles, a status is returned for each profile.<br>For more information, see [Managed signing](https://docs.aws.amazon.com/AmazonECR/latest/userguide/managed-signing.html) in the Amazon Elastic Container Registry User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DescribeImageSigningStatus`
- CLI: `aws ecr describe-image-signing-status`
- boto3: `describe_image_signing_status` (client `ecr`)
- IAM actions: `ecr:DescribeImageSigningStatus`

Request (`DescribeImageSigningStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that contains the image. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | yes |  | An object containing identifying information for an image. |
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed. |

Response (`DescribeImageSigningStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) |  | An object with identifying information for the image. |
| `registryId` | string | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry. |
| `signingStatuses` | list<[ImageSigningStatus](shapes-1.md#imagesigningstatus)> |  | A list of signing statuses for the specified image. Each status corresponds to a signing profile. |

Errors: [`ImageNotFoundException`](shapes-1.md#imagenotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeImages`

- Returns metadata about the images in a repository.<br>Note:<br>Starting with Docker version 1.9, the Docker client compresses image layers before pushing them to a V2 Docker registry. The output of the `docker images` command shows the uncompressed image size. Therefore, Docker might return a larger image than the image shown in the Amazon Web Services Management Console.<br>Important:<br>The new version of Amazon ECR Basic Scanning doesn't use the ImageDetail$imageScanFindingsSummary and ImageDetail$imageScanStatus attributes from the API response to return scan results. Use the DescribeImageScanFindings API instead. For more information about Amazon Web Services native basic scanning, see [Scan images for software vulnerabilities in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DescribeImages`
- CLI: `aws ecr describe-images`
- boto3: `describe_images` (client `ecr`)
- IAM actions: `ecr:DescribeImages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageDetails`, pageSize `maxResults`

Request (`DescribeImagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository in which to describe images. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository that contains the images to describe. |
| `imageIds` | list<[ImageIdentifier](shapes-1.md#imageidentifier)> | no | length 1..100 | The list of image IDs for the requested repository. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `DescribeImages` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return. This option cannot be used when you specify images with `imageIds`. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of repository results returned by `DescribeImages` in paginated output. When this parameter is used, `DescribeImages` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeImages` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter is not used, then `DescribeImages` returns up to 100 results and a `nextToken` value, if applicable. This option cannot be used when you specify images with `imageIds`. |
| `filter` | [DescribeImagesFilter](shapes-1.md#describeimagesfilter) | no |  | The filter key and value with which to filter your `DescribeImages` results. |

Response (`DescribeImagesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `imageDetails` | list<[ImageDetail](shapes-1.md#imagedetail)> |  | A list of ImageDetail objects that contain data about the image. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeImages` request. When the results of a `DescribeImages` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ImageNotFoundException`](shapes-1.md#imagenotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

### `DescribePullThroughCacheRules`

- Returns the pull through cache rules for a registry.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DescribePullThroughCacheRules`
- CLI: `aws ecr describe-pull-through-cache-rules`
- boto3: `describe_pull_through_cache_rules` (client `ecr`)
- IAM actions: `ecr:DescribePullThroughCacheRules`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `pullThroughCacheRules`, pageSize `maxResults`

Request (`DescribePullThroughCacheRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry to return the pull through cache rules for. If you do not specify a registry, the default registry is assumed. |
| `ecrRepositoryPrefixes` | list<string> | no | length 1..100 | The Amazon ECR repository prefixes associated with the pull through cache rules to return. If no repository prefix value is specified, all pull through cache rules are returned. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `DescribePullThroughCacheRulesRequest` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of pull through cache rules returned by `DescribePullThroughCacheRulesRequest` in paginated output. When this parameter is used, `DescribePullThroughCacheRulesRequest` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribePullThroughCacheRulesRequest` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter is not used, then `DescribePullThroughCacheRulesRequest` returns up to 100 results and a `nextToken` value, if applicable. |

Response (`DescribePullThroughCacheRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullThroughCacheRules` | list<[PullThroughCacheRule](shapes-1.md#pullthroughcacherule)> |  | The details of the pull through cache rules. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribePullThroughCacheRulesRequest` request. When the results of a `DescribePullThroughCacheRulesRequest` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`PullThroughCacheRuleNotFoundException`](shapes-1.md#pullthroughcacherulenotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRegistry`

- Describes the settings for a registry. The replication configuration for a repository can be created or updated with the PutReplicationConfiguration API action.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DescribeRegistry`
- CLI: `aws ecr describe-registry`
- boto3: `describe_registry` (client `ecr`)
- IAM actions: `ecr:DescribeRegistry`

Request (`DescribeRegistryRequest`):

(no members)

Response (`DescribeRegistryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `replicationConfiguration` | [ReplicationConfiguration](shapes-1.md#replicationconfiguration) |  | The replication configuration for the registry. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeReplicationBackfillResults`

- Returns the status, progress, and per-image results for a replication backfill. The backfill to describe is identified by the `replicationBackfillId` returned by the StartReplicationBackfill operation.<br>Note:<br>The per-image results are available only after the replication backfill reaches a terminal status.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DescribeReplicationBackfillResults`
- CLI: `aws ecr describe-replication-backfill-results`
- boto3: `describe_replication_backfill_results` (client `ecr`)
- IAM actions: `ecr:DescribeReplicationBackfillResults`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `results`, pageSize `maxResults`

Request (`DescribeReplicationBackfillResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the replication backfill to describe. If you do not specify a registry, the default registry is assumed. |
| `replicationBackfillId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the replication backfill to describe. |
| `resultStatusFilter` | [ReplicationBackfillResultStatus](shapes-1.md#replicationbackfillresultstatus) | no |  | The status used to filter the returned results. Each result has a status of `COMPLETE` or `FAILED`. If you omit this parameter, results with both statuses are returned. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of replication backfill results returned by `DescribeReplicationBackfillResults` in paginated output. When this parameter is used, `DescribeReplicationBackfillResults` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeReplicationBackfillResults` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter is not used, then `DescribeReplicationBackfillResults` returns up to 100 results and a `nextToken` value, if applicable. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `DescribeReplicationBackfillResults` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`DescribeReplicationBackfillResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `replicationBackfillId` | string | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the replication backfill. |
| `destination` | [ReplicationDestination](shapes-1.md#replicationdestination) |  | The destination Region and registry to which the images are replicated. |
| `status` | [ReplicationBackfillStatus](shapes-1.md#replicationbackfillstatus) |  | The current status of the replication backfill. |
| `failureCode` | string |  | The failure code for a replication backfill that has failed. |
| `progress` | [ReplicationBackfillProgress](shapes-1.md#replicationbackfillprogress) |  | The progress of the replication backfill, including the total, completed, and failed replication counts. This value is `null` until the replication backfill finishes preparing the set of images to replicate. It is therefore `null` while the replication backfill is `PREPARING`, and remains `null` if the replication backfill is stopped before preparation completes. |
| `results` | list<[ReplicationBackfillResult](shapes-1.md#replicationbackfillresult)> |  | The per-image results for the replication backfill. Results are available only after the replication backfill reaches a terminal status. |
| `startedAt` | timestamp |  | The date and time, in JavaScript date format, when the replication backfill was started. |
| `endedAt` | timestamp |  | The date and time, in JavaScript date format, when the replication backfill ended. This value is `null` while the replication backfill is still in progress. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeReplicationBackfillResults` request. When the results of a `DescribeReplicationBackfillResults` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ReplicationBackfillNotFoundException`](shapes-1.md#replicationbackfillnotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRepositories`

- Describes image repositories in a registry.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DescribeRepositories`
- CLI: `aws ecr describe-repositories`
- boto3: `describe_repositories` (client `ecr`)
- IAM actions: `ecr:DescribeRepositories`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `repositories`, pageSize `maxResults`

Request (`DescribeRepositoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repositories to be described. If you do not specify a registry, the default registry is assumed. |
| `repositoryNames` | list<string> | no | length 1..100 | A list of repositories to describe. If this parameter is omitted, then all repositories in a registry are described. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `DescribeRepositories` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return. This option cannot be used when you specify repositories with `repositoryNames`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of repository results returned by `DescribeRepositories` in paginated output. When this parameter is used, `DescribeRepositories` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeRepositories` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter is not used, then `DescribeRepositories` returns up to 100 results and a `nextToken` value, if applicable. This option cannot be used when you specify repositories with `repositoryNames`. |

Response (`DescribeRepositoriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositories` | list<[Repository](shapes-1.md#repository)> |  | A list of repository objects corresponding to valid repositories. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeRepositories` request. When the results of a `DescribeRepositories` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeRepositories`, lines 5232-5249 of the model file, verbatim): To describe all repositories in the current account

```json
          {
            "title": "To describe all repositories in the current account",
            "documentation": "The following example obtains a list and description of all repositories in the default registry to which the current user has access.",
            "output": {
              "repositories": [
                {
                  "registryId": "012345678910",
                  "repositoryName": "ubuntu",
                  "repositoryArn": "arn:aws:ecr:us-west-2:012345678910:repository/ubuntu"
                },
                {
                  "registryId": "012345678910",
                  "repositoryName": "test",
                  "repositoryArn": "arn:aws:ecr:us-west-2:012345678910:repository/test"
                }
              ]
            }
          }
```

### `DescribeRepositoryCreationTemplates`

- Returns details about the repository creation templates in a registry. The `prefixes` request parameter can be used to return the details for a specific repository creation template.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.DescribeRepositoryCreationTemplates`
- CLI: `aws ecr describe-repository-creation-templates`
- boto3: `describe_repository_creation_templates` (client `ecr`)
- IAM actions: `ecr:DescribeRepositoryCreationTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `repositoryCreationTemplates`, pageSize `maxResults`

Request (`DescribeRepositoryCreationTemplatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefixes` | list<string> | no |  | The repository namespace prefixes associated with the repository creation templates to describe. If this value is not specified, all repository creation templates are returned. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `DescribeRepositoryCreationTemplates` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of repository results returned by `DescribeRepositoryCreationTemplatesRequest` in paginated output. When this parameter is used, `DescribeRepositoryCreationTemplatesRequest` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeRepositoryCreationTemplatesRequest` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter is not used, then `DescribeRepositoryCreationTemplatesRequest` returns up to 100 results and a `nextToken` value, if applicable. |

Response (`DescribeRepositoryCreationTemplatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryCreationTemplates` | list<[RepositoryCreationTemplate](shapes-1.md#repositorycreationtemplate)> |  | The details of the repository creation templates. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeRepositoryCreationTemplates` request. When the results of a `DescribeRepositoryCreationTemplates` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccountSetting`

- Retrieves the account setting value for the specified setting name.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.GetAccountSetting`
- CLI: `aws ecr get-account-setting`
- boto3: `get_account_setting` (client `ecr`)
- IAM actions: `ecr:GetAccountSetting`

Request (`GetAccountSettingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64 | The name of the account setting, such as `BASIC_SCAN_TYPE_VERSION`, `REGISTRY_POLICY_SCOPE`, or `BLOB_MOUNTING`. |

Response (`GetAccountSettingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `name` | string | length 1..64 | Retrieves the name of the account setting. |
| `value` | string | length 1..64 | The setting value for the setting name. Valid value for basic scan type: `AWS_NATIVE`. Valid values for registry policy scope: `V2`. Valid values for blob mounting: `ENABLED` or `DISABLED`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAuthorizationToken`

- Retrieves an authorization token. An authorization token represents your IAM authentication credentials and can be used to access any Amazon ECR registry that your IAM principal has access to. The authorization token is valid for 12 hours.<br>The `authorizationToken` returned is a base64 encoded string that can be decoded and used in a `docker login` command to authenticate to a registry. The CLI offers an `get-login-password` command that simplifies the login process. For more information, see [Registry authentication](https://docs.aws.amazon.com/AmazonECR/latest/userguide/Registries.html#registry_auth) in the Amazon Elastic Container Registry User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.GetAuthorizationToken`
- CLI: `aws ecr get-authorization-token`
- boto3: `get_authorization_token` (client `ecr`)
- IAM actions: `ecr:GetAuthorizationToken`

Request (`GetAuthorizationTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryIds` | list<string> | no | length 1..10; deprecated: This field is deprecated. The returned authorization token can be used to access any Amazon ECR registry that the IAM principal has access to, specifying a registry ID doesn't change the permissions scope of the authorization token. | A list of Amazon Web Services account IDs that are associated with the registries for which to get AuthorizationData objects. If you do not specify a registry, the default registry is assumed. |

Response (`GetAuthorizationTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `authorizationData` | list<[AuthorizationData](shapes-1.md#authorizationdata)> |  | A list of authorization token data objects that correspond to the `registryIds` values in the request.<br>Note:<br>The size of the authorization token returned by Amazon ECR is not fixed. We recommend that you don't make assumptions about the maximum size. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception)

### `GetDownloadUrlForLayer`

- Retrieves the pre-signed Amazon S3 download URL corresponding to an image layer. You can only get URLs for image layers that are referenced in an image.<br>When an image is pulled, the GetDownloadUrlForLayer API is called once per image layer that is not already cached.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.GetDownloadUrlForLayer`
- CLI: `aws ecr get-download-url-for-layer`
- boto3: `get_download_url_for_layer` (client `ecr`)
- IAM actions: `ecr:BatchImportUpstreamImage`, `ecr:GetDownloadUrlForLayer`

Request (`GetDownloadUrlForLayerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the image layer to download. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that is associated with the image layer to download. |
| `layerDigest` | string | yes | pattern `^[a-zA-Z0-9-_+.]+:[a-fA-F0-9]+$` | The digest of the image layer to download. |

Response (`GetDownloadUrlForLayerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `downloadUrl` | string |  | The pre-signed Amazon S3 download URL for the requested layer. |
| `layerDigest` | string | pattern `^[a-zA-Z0-9-_+.]+:[a-fA-F0-9]+$` | The digest of the image layer to download. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LayerInaccessibleException`](shapes-1.md#layerinaccessibleexception), [`LayersNotFoundException`](shapes-1.md#layersnotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnableToGetUpstreamLayerException`](shapes-1.md#unabletogetupstreamlayerexception)

### `GetLifecyclePolicy`

- Retrieves the lifecycle policy for the specified repository.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.GetLifecyclePolicy`
- CLI: `aws ecr get-lifecycle-policy`
- boto3: `get_lifecycle_policy` (client `ecr`)
- IAM actions: `ecr:GetLifecyclePolicy`

Request (`GetLifecyclePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository. |

Response (`GetLifecyclePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `lifecyclePolicyText` | string | length 100..30720 | The JSON lifecycle policy text. |
| `lastEvaluatedAt` | timestamp |  | The time stamp of the last time that the lifecycle policy was run. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LifecyclePolicyNotFoundException`](shapes-1.md#lifecyclepolicynotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLifecyclePolicyPreview`

- Retrieves the results of the lifecycle policy preview request for the specified repository.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.GetLifecyclePolicyPreview`
- CLI: `aws ecr get-lifecycle-policy-preview`
- boto3: `get_lifecycle_policy_preview` (client `ecr`)
- IAM actions: `ecr:GetLifecyclePolicyPreview`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `previewResults`, pageSize `maxResults`

Request (`GetLifecyclePolicyPreviewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository. |
| `imageIds` | list<[ImageIdentifier](shapes-1.md#imageidentifier)> | no | length 1..100 | The list of imageIDs to be included. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `GetLifecyclePolicyPreviewRequest` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return. This option cannot be used when you specify images with `imageIds`. |
| `maxResults` | integer | no | range 1..100 | The maximum number of repository results returned by `GetLifecyclePolicyPreviewRequest` in paginated output. When this parameter is used, `GetLifecyclePolicyPreviewRequest` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `GetLifecyclePolicyPreviewRequest` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter is not used, then `GetLifecyclePolicyPreviewRequest` returns up to 100 results and a `nextToken` value, if applicable. This option cannot be used when you specify images with `imageIds`. |
| `filter` | [LifecyclePolicyPreviewFilter](shapes-1.md#lifecyclepolicypreviewfilter) | no |  | An optional parameter that filters results based on image tag status and all tags, if tagged. |

Response (`GetLifecyclePolicyPreviewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `lifecyclePolicyText` | string | length 100..30720 | The JSON lifecycle policy text. |
| `status` | [LifecyclePolicyPreviewStatus](shapes-1.md#lifecyclepolicypreviewstatus) |  | The status of the lifecycle policy preview request. |
| `nextToken` | string |  | The `nextToken` value to include in a future `GetLifecyclePolicyPreview` request. When the results of a `GetLifecyclePolicyPreview` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `previewResults` | list<[LifecyclePolicyPreviewResult](shapes-1.md#lifecyclepolicypreviewresult)> |  | The results of the lifecycle policy preview request. |
| `summary` | [LifecyclePolicyPreviewSummary](shapes-1.md#lifecyclepolicypreviewsummary) |  | The list of images that is returned as a result of the action. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LifecyclePolicyPreviewNotFoundException`](shapes-1.md#lifecyclepolicypreviewnotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRegistryPolicy`

- Retrieves the permissions policy for a registry.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.GetRegistryPolicy`
- CLI: `aws ecr get-registry-policy`
- boto3: `get_registry_policy` (client `ecr`)
- IAM actions: `ecr:GetRegistryPolicy`

Request (`GetRegistryPolicyRequest`):

(no members)

Response (`GetRegistryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `policyText` | string | length 0..10240 | The JSON text of the permissions policy for a registry. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RegistryPolicyNotFoundException`](shapes-1.md#registrypolicynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRegistryScanningConfiguration`

- Retrieves the scanning configuration for a registry.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.GetRegistryScanningConfiguration`
- CLI: `aws ecr get-registry-scanning-configuration`
- boto3: `get_registry_scanning_configuration` (client `ecr`)
- IAM actions: `ecr:GetRegistryScanningConfiguration`

Request (`GetRegistryScanningConfigurationRequest`):

(no members)

Response (`GetRegistryScanningConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `scanningConfiguration` | [RegistryScanningConfiguration](shapes-1.md#registryscanningconfiguration) |  | The scanning configuration for the registry. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRepositoryPolicy`

- Retrieves the repository policy for the specified repository.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.GetRepositoryPolicy`
- CLI: `aws ecr get-repository-policy`
- boto3: `get_repository_policy` (client `ecr`)
- IAM actions: `ecr:GetRepositoryPolicy`

Request (`GetRepositoryPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository with the policy to retrieve. |

Response (`GetRepositoryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `policyText` | string | length 0..10240 | The JSON repository policy text associated with the repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`RepositoryPolicyNotFoundException`](shapes-1.md#repositorypolicynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

Example from the model (`smithy.api#examples` of `GetRepositoryPolicy`, lines 6293-6304 of the model file, verbatim): To get the current policy for a repository

```json
          {
            "title": "To get the current policy for a repository",
            "documentation": "This example obtains the repository policy for the repository named ubuntu.",
            "input": {
              "repositoryName": "ubuntu"
            },
            "output": {
              "policyText": "{\n  \"Version\" : \"2008-10-17\",\n  \"Statement\" : [ {\n    \"Sid\" : \"new statement\",\n    \"Effect\" : \"Allow\",\n    \"Principal\" : {\n     \"AWS\" : \"arn:aws:iam::012345678901:role/CodeDeployDemo\"\n    },\n\"Action\" : [ \"ecr:GetDownloadUrlForLayer\", \"ecr:BatchGetImage\", \"ecr:BatchCheckLayerAvailability\" ]\n } ]\n}",
              "repositoryName": "ubuntu",
              "registryId": "012345678901"
            }
          }
```

### `GetSigningConfiguration`

- Retrieves the registry's signing configuration, which defines rules for automatically signing images using Amazon Web Services Signer.<br>For more information, see [Managed signing](https://docs.aws.amazon.com/AmazonECR/latest/userguide/managed-signing.html) in the Amazon Elastic Container Registry User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.GetSigningConfiguration`
- CLI: `aws ecr get-signing-configuration`
- boto3: `get_signing_configuration` (client `ecr`)
- IAM actions: `ecr:GetSigningConfiguration`

Request (`GetSigningConfigurationRequest`):

(no members)

Response (`GetSigningConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry. |
| `signingConfiguration` | [SigningConfiguration](shapes-1.md#signingconfiguration) |  | The registry's signing configuration. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`SigningConfigurationNotFoundException`](shapes-1.md#signingconfigurationnotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `InitiateLayerUpload`

- Notifies Amazon ECR that you intend to upload an image layer.<br>When an image is pushed, the InitiateLayerUpload API is called once per image layer that has not already been uploaded. Whether or not an image layer has been uploaded is determined by the BatchCheckLayerAvailability API action.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.InitiateLayerUpload`
- CLI: `aws ecr initiate-layer-upload`
- boto3: `initiate_layer_upload` (client `ecr`)
- IAM actions: `ecr:InitiateLayerUpload`

Request (`InitiateLayerUploadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry to which you intend to upload layers. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to which you intend to upload layers. |

Response (`InitiateLayerUploadResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `uploadId` | string | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID for the layer upload. This parameter is passed to further UploadLayerPart and CompleteLayerUpload operations. |
| `partSize` | long | range 0.. | The size, in bytes, that Amazon ECR expects future layer part uploads to be. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`KmsException`](shapes-1.md#kmsexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

### `ListImageReferrers`

- Lists the artifacts associated with a specified subject image.<br>Note:<br>The IAM principal invoking this operation must have the `ecr:BatchGetImage` permission.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.ListImageReferrers`
- CLI: `aws ecr list-image-referrers`
- boto3: `list_image_referrers` (client `ecr`)
- IAM actions: `ecr:BatchGetImage`, `ecr:BatchImportUpstreamImage`, `ecr:CreateRepository`

Request (`ListImageReferrersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository in which to list image referrers. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that contains the subject image. |
| `subjectId` | [SubjectIdentifier](shapes-1.md#subjectidentifier) | yes |  | An object containing the image digest of the subject image for which to retrieve associated artifacts. |
| `filter` | [ListImageReferrersFilter](shapes-1.md#listimagereferrersfilter) | no |  | The filter key and value with which to filter your `ListImageReferrers` results. If no filter is specified, only artifacts with `ACTIVE` status are returned. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `ListImageReferrers` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | range 1..50 | The maximum number of image referrer results returned by `ListImageReferrers` in paginated output. When this parameter is used, `ListImageReferrers` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListImageReferrers` request with the returned `nextToken` value. This value can be between 1 and 50. If this parameter is not used, then `ListImageReferrers` returns up to 20 results and a `nextToken` value, if applicable. |

Response (`ListImageReferrersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `referrers` | list<[ImageReferrer](shapes-1.md#imagereferrer)> |  | The list of artifacts associated with the subject image. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListImageReferrers` request. When the results of a `ListImageReferrers` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnableToListUpstreamImageReferrersException`](shapes-1.md#unabletolistupstreamimagereferrersexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListImageReferrers`, lines 7924-7963 of the model file, verbatim): To list both active and archived artifacts

```json
          {
            "title": "To list both active and archived artifacts",
            "documentation": "This example lists all artifacts including those that have been archived, by specifying the artifactStatus filter as ANY.",
            "input": {
              "repositoryName": "sample-repo",
              "subjectId": {
                "imageDigest": "sha256:943e640159415616581703a53fa4ed87e96740655fd67daf2d2146a35337bce5"
              },
              "filter": {
                "artifactStatus": "ANY"
              }
            },
            "output": {
              "referrers": [
                {
                  "digest": "sha256:270c60be5b6ed41e6e7c505ac0c4e2577748affc14147bcba76b533604dc7a07",
                  "mediaType": "application/vnd.oci.image.manifest.v1+json",
                  "artifactType": "application/vnd.dev.sigstore.bundle.v0.3+json",
                  "size": 888,
                  "annotations": {
                    "dev.sigstore.bundle.predicateType": "https://sigstore.dev/cosign/sign/v1",
                    "dev.sigstore.bundle.content": "dsse-envelope",
                    "org.opencontainers.image.created": "2025-11-17T22:00:33Z"
                  },
                  "artifactStatus": "ACTIVE"
                },
                {
                  "digest": "sha256:5a1c89f2b3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0",
                  "mediaType": "application/vnd.oci.image.manifest.v1+json",
                  "artifactType": "application/vnd.dev.sigstore.bundle.v0.2+json",
                  "size": 856,
                  "annotations": {
                    "dev.sigstore.bundle.predicateType": "https://sigstore.dev/cosign/sign/v1",
                    "org.opencontainers.image.created": "2025-10-15T14:30:00Z"
                  },
                  "artifactStatus": "ARCHIVED"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListImageReferrers`, lines 7964-7989 of the model file, verbatim): To list artifacts associated with a subject image

```json
          {
            "title": "To list artifacts associated with a subject image",
            "documentation": "This example lists all artifacts (such as Sigstore signatures) that reference a specific container image in the sample-repo repository.",
            "input": {
              "repositoryName": "sample-repo",
              "subjectId": {
                "imageDigest": "sha256:943e640159415616581703a53fa4ed87e96740655fd67daf2d2146a35337bce5"
              }
            },
            "output": {
              "referrers": [
                {
                  "digest": "sha256:270c60be5b6ed41e6e7c505ac0c4e2577748affc14147bcba76b533604dc7a07",
                  "mediaType": "application/vnd.oci.image.manifest.v1+json",
                  "artifactType": "application/vnd.dev.sigstore.bundle.v0.3+json",
                  "size": 888,
                  "annotations": {
                    "dev.sigstore.bundle.predicateType": "https://sigstore.dev/cosign/sign/v1",
                    "dev.sigstore.bundle.content": "dsse-envelope",
                    "org.opencontainers.image.created": "2025-11-17T22:00:33Z"
                  },
                  "artifactStatus": "ACTIVE"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListImageReferrers`, lines 7990-8020 of the model file, verbatim): To list artifacts of a specific type

```json
          {
            "title": "To list artifacts of a specific type",
            "documentation": "This example lists only Sigstore bundle artifacts associated with a subject image by filtering on the artifact type.",
            "input": {
              "repositoryName": "sample-repo",
              "subjectId": {
                "imageDigest": "sha256:943e640159415616581703a53fa4ed87e96740655fd67daf2d2146a35337bce5"
              },
              "filter": {
                "artifactTypes": [
                  "application/vnd.dev.sigstore.bundle.v0.3+json"
                ]
              }
            },
            "output": {
              "referrers": [
                {
                  "digest": "sha256:270c60be5b6ed41e6e7c505ac0c4e2577748affc14147bcba76b533604dc7a07",
                  "mediaType": "application/vnd.oci.image.manifest.v1+json",
                  "artifactType": "application/vnd.dev.sigstore.bundle.v0.3+json",
                  "size": 888,
                  "annotations": {
                    "dev.sigstore.bundle.predicateType": "https://sigstore.dev/cosign/sign/v1",
                    "dev.sigstore.bundle.content": "dsse-envelope",
                    "org.opencontainers.image.created": "2025-11-17T22:00:33Z"
                  },
                  "artifactStatus": "ACTIVE"
                }
              ]
            }
          }
```

### `ListImages`

- Lists all the image IDs for the specified repository.<br>You can filter images based on whether or not they are tagged by using the `tagStatus` filter and specifying either `TAGGED`, `UNTAGGED` or `ANY`. For example, you can filter your results to return only `UNTAGGED` images and then pipe that result to a BatchDeleteImage operation to delete them. Or, you can filter your results to return only `TAGGED` images to list all of the tags in your repository.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.ListImages`
- CLI: `aws ecr list-images`
- boto3: `list_images` (client `ecr`)
- IAM actions: `ecr:ListImages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageIds`, pageSize `maxResults`

Request (`ListImagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository in which to list images. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository with image IDs to be listed. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `ListImages` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of image results returned by `ListImages` in paginated output. When this parameter is used, `ListImages` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListImages` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter is not used, then `ListImages` returns up to 100 results and a `nextToken` value, if applicable. |
| `filter` | [ListImagesFilter](shapes-1.md#listimagesfilter) | no |  | The filter key and value with which to filter your `ListImages` results. |

Response (`ListImagesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `imageIds` | list<[ImageIdentifier](shapes-1.md#imageidentifier)> | length 1..100 | The list of image IDs for the requested repository. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListImages` request. When the results of a `ListImages` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

Example from the model (`smithy.api#examples` of `ListImages`, lines 8132-8146 of the model file, verbatim): To list all images in a repository

```json
          {
            "title": "To list all images in a repository",
            "documentation": "This example lists all of the images in the repository named ubuntu in the default registry in the current account. ",
            "input": {
              "repositoryName": "ubuntu"
            },
            "output": {
              "imageIds": [
                {
                  "imageTag": "precise",
                  "imageDigest": "sha256:764f63476bdff6d83a09ba2a818f0d35757063724a9ac3ba5019c56f74ebf42a"
                }
              ]
            }
          }
```

### `ListPullTimeUpdateExclusions`

- Lists the IAM principals that are excluded from having their image pull times recorded.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.ListPullTimeUpdateExclusions`
- CLI: `aws ecr list-pull-time-update-exclusions`
- boto3: `list_pull_time_update_exclusions` (client `ecr`)
- IAM actions: `ecr:ListPullTimeUpdateExclusions`

Request (`ListPullTimeUpdateExclusionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of pull time update exclusion results returned by `ListPullTimeUpdateExclusions` in paginated output. When this parameter is used, `ListPullTimeUpdateExclusions` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListPullTimeUpdateExclusions` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter is not used, then `ListPullTimeUpdateExclusions` returns up to 100 results and a `nextToken` value, if applicable. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `ListPullTimeUpdateExclusions` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListPullTimeUpdateExclusionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullTimeUpdateExclusions` | list<string> | length 0..100 | The list of IAM principal ARNs that are excluded from having their image pull times recorded. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListPullTimeUpdateExclusions` request. When the results of a `ListPullTimeUpdateExclusions` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListPullTimeUpdateExclusions`, lines 8275-8283 of the model file, verbatim): To list all pull time update exclusions

```json
          {
            "title": "To list all pull time update exclusions",
            "documentation": "This example lists all IAM principals that are excluded from having their image pull timestamps recorded in the registry.",
            "output": {
              "pullTimeUpdateExclusions": [
                "arn:aws:iam::012345678910:role/ECRAccess"
              ]
            }
          },
```

### `ListReplicationBackfills`

- Lists the replication backfills for a registry, including their status and progress.<br>Note:<br>Replication backfills that have reached a terminal status are retained for 90 days after they end, after which they are no longer returned.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.ListReplicationBackfills`
- CLI: `aws ecr list-replication-backfills`
- boto3: `list_replication_backfills` (client `ecr`)
- IAM actions: `ecr:ListReplicationBackfills`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `backfills`, pageSize `maxResults`

Request (`ListReplicationBackfillsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry for which to list replication backfills. If you do not specify a registry, the default registry is assumed. |
| `maxResults` | integer | no | range 1..50 | The maximum number of replication backfill results returned by `ListReplicationBackfills` in paginated output. When this parameter is used, `ListReplicationBackfills` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListReplicationBackfills` request with the returned `nextToken` value. This value can be between 1 and 50. If this parameter is not used, then `ListReplicationBackfills` returns up to 25 results and a `nextToken` value, if applicable. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `ListReplicationBackfills` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is `null` when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListReplicationBackfillsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `backfills` | list<[ReplicationBackfillSummary](shapes-1.md#replicationbackfillsummary)> |  | A list of the replication backfills for the registry. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListReplicationBackfills` request. When the results of a `ListReplicationBackfills` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- List the tags for an Amazon ECR resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.ListTagsForResource`
- CLI: `aws ecr list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `ecr`)
- IAM actions: `ecr:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. Currently, the only supported resource is an Amazon ECR repository. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> |  | The tags for the resource. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

### `PutAccountSetting`

- Allows you to change the basic scan type version or registry policy scope.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.PutAccountSetting`
- CLI: `aws ecr put-account-setting`
- boto3: `put_account_setting` (client `ecr`)
- IAM actions: `ecr:PutAccountSetting`

Request (`PutAccountSettingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64 | The name of the account setting, such as `BASIC_SCAN_TYPE_VERSION`, `REGISTRY_POLICY_SCOPE`, or `BLOB_MOUNTING`. |
| `value` | string | yes |  | Setting value that is specified. Valid value for basic scan type: `AWS_NATIVE`. Valid values for registry policy scope: `V2`. Valid values for blob mounting: `ENABLED` or `DISABLED`. |

Response (`PutAccountSettingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `name` | string | length 1..64 | Retrieves the name of the account setting. |
| `value` | string |  | Retrieves the value of the specified account setting. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutImage`

- Creates or updates the image manifest and tags associated with an image.<br>When an image is pushed and all new image layers have been uploaded, the PutImage API is called once to create or update the image manifest and the tags associated with the image.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.PutImage`
- CLI: `aws ecr put-image`
- boto3: `put_image` (client `ecr`)
- IAM actions: `ecr:PutImage`

Request (`PutImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository in which to put the image. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository in which to put the image. |
| `imageManifest` | string | yes | length 1..4194304 | The image manifest corresponding to the image to be uploaded. |
| `imageManifestMediaType` | string | no |  | The media type of the image manifest. If you push an image manifest that does not contain the `mediaType` field, you must specify the `imageManifestMediaType` in the request. |
| `imageTag` | string | no | length 1..300 | The tag to associate with the image. This parameter is optional. |
| `imageDigest` | string | no |  | The image digest of the image manifest corresponding to the image. |

Response (`PutImageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `image` | [Image](shapes-1.md#image) |  | Details of the image uploaded. |

Errors: [`ImageAlreadyExistsException`](shapes-1.md#imagealreadyexistsexception), [`ImageDigestDoesNotMatchException`](shapes-1.md#imagedigestdoesnotmatchexception), [`ImageTagAlreadyExistsException`](shapes-1.md#imagetagalreadyexistsexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`KmsException`](shapes-1.md#kmsexception), [`LayersNotFoundException`](shapes-1.md#layersnotfoundexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ReferencedImagesNotFoundException`](shapes-1.md#referencedimagesnotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception)

### `PutImageScanningConfiguration`

- Important:<br>The `PutImageScanningConfiguration` API is being deprecated, in favor of specifying the image scanning configuration at the registry level. For more information, see PutRegistryScanningConfiguration.<br>Updates the image scanning configuration for the specified repository.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerRegistry_V20150921.PutImageScanningConfiguration`
- CLI: `aws ecr put-image-scanning-configuration`
- boto3: `put_image_scanning_configuration` (client `ecr`)
- IAM actions: `ecr:PutImageScanningConfiguration`

Request (`PutImageScanningConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the registry that contains the repository in which to update the image scanning configuration setting. If you do not specify a registry, the default registry is assumed. |
| `repositoryName` | string | yes | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository in which to update the image scanning configuration setting. |
| `imageScanningConfiguration` | [ImageScanningConfiguration](shapes-1.md#imagescanningconfiguration) | yes |  | The image scanning configuration for the repository. This setting determines whether images are scanned for known vulnerabilities after being pushed to the repository. |

Response (`PutImageScanningConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID associated with the request. |
| `repositoryName` | string | length 2..256; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name associated with the request. |
| `imageScanningConfiguration` | [ImageScanningConfiguration](shapes-1.md#imagescanningconfiguration) |  | The image scanning configuration setting for the repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `CreateRepository`: the model description of `imageScanningConfiguration` says "The imageScanningConfiguration parameter is being deprecated, in favor of specifying the image scanning configuration at the registry level. For more information, see PutRegistryScanningConfiguration." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: input members of the operation `GetAuthorizationToken`: `registryIds` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated. The returned authorization token can be used to access any Amazon ECR registry that the IAM principal has access to, specifying a registry ID doesn't change the permissions scope of the authorization token.").
- Mentions deprecation: the model description of the operation `PutImageScanningConfiguration` says "The PutImageScanningConfiguration API is being deprecated, in favor of specifying the image scanning configuration at the registry level. For more information, see PutRegistryScanningConfiguration." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ecr/2015-09-21/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
