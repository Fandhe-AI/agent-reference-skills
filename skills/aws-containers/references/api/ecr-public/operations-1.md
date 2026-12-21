---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr-public/service/2020-10-30/ecr-public-2020-10-30.json
---

# Amazon Elastic Container Registry Public operations (ecr-public) (part 1/2)

## Signature / Usage

Operations of `ecr-public` (sdkId `ECR PUBLIC`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateRepositories`

- Associates a repository with another repository of a different type in the same public registry, so that the Amazon ECR Public Gallery shows them side by side. One repository must be `FREE` and the other must be `PREMIUM`. Both repositories must already exist, and each repository can have at most one associated repository.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.AssociateRepositories`
- CLI: `aws ecr-public associate-repositories`
- boto3: `associate_repositories` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference

Request (`AssociateRepositoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the repositories to associate. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the source repository. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | yes |  | The type of the source repository. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |
| `associatedRepositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to associate with the source repository. |
| `associatedRepositoryType` | [RepositoryType](shapes-1.md#repositorytype) | yes |  | The type of the repository to associate with the source repository. This must be different from the type of the source repository. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |

Response (`AssociateRepositoriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the source repository. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) |  | The type of the source repository. |
| `associatedRepositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that's associated with the source repository. |
| `associatedRepositoryType` | [RepositoryType](shapes-1.md#repositorytype) |  | The type of the repository that's associated with the source repository. |

Errors: [`AssociationAlreadyExistsException`](shapes-1.md#associationalreadyexistsexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `AssociateRepositories`, lines 105-121 of the model file, verbatim): To associate a free repository with a premium repository

```json
          {
            "title": "To associate a free repository with a premium repository",
            "documentation": "This example associates the free repository my-free-repository with the premium repository my-premium-repository in your default registry.",
            "input": {
              "repositoryName": "my-premium-repository",
              "repositoryType": "PREMIUM",
              "associatedRepositoryName": "my-free-repository",
              "associatedRepositoryType": "FREE"
            },
            "output": {
              "registryId": "123456789012",
              "repositoryName": "my-premium-repository",
              "repositoryType": "PREMIUM",
              "associatedRepositoryName": "my-free-repository",
              "associatedRepositoryType": "FREE"
            }
          }
```

### `BatchCheckLayerAvailability`

- Checks the availability of one or more image layers that are within a repository in a public registry. When an image is pushed to a repository, each image layer is checked to verify if it has been uploaded before. If it has been uploaded, then the image layer is skipped.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.BatchCheckLayerAvailability`
- CLI: `aws ecr-public batch-check-layer-availability`
- boto3: `batch_check_layer_availability` (client `ecr-public`)
- IAM actions: `ecr-public:BatchCheckLayerAvailability`

Request (`BatchCheckLayerAvailabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | length 2..50 | The Amazon Web Services account ID, or registry alias, associated with the public registry that contains the image layers to check. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that's associated with the image layers to check. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. If you don't specify a type, Amazon ECR uses `FREE`. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |
| `layerDigests` | list<string> | yes | length 1..100 | The digests of the image layers to check. |

Response (`BatchCheckLayerAvailabilityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `layers` | list<[Layer](shapes-1.md#layer)> |  | A list of image layer objects that correspond to the image layer references in the request. |
| `failures` | list<[LayerFailure](shapes-1.md#layerfailure)> |  | Any failures associated with the call. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RegistryNotFoundException`](shapes-1.md#registrynotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `BatchDeleteImage`

- Deletes a list of specified images that are within a repository in a public registry. Images are specified with either an `imageTag` or `imageDigest`.<br>You can remove a tag from an image by specifying the image's tag in your request. When you remove the last tag from an image, the image is deleted from your repository.<br>You can completely delete an image (and all of its tags) by specifying the digest of the image in your request.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.BatchDeleteImage`
- CLI: `aws ecr-public batch-delete-image`
- boto3: `batch_delete_image` (client `ecr-public`)
- IAM actions: `ecr-public:BatchDeleteImage`

Request (`BatchDeleteImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | length 2..50 | The Amazon Web Services account ID, or registry alias, that's associated with the registry that contains the image to delete. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository in a public registry that contains the image to delete. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. If you don't specify a type, Amazon ECR uses `FREE`. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |
| `imageIds` | list<[ImageIdentifier](shapes-1.md#imageidentifier)> | yes | length 1..100 | A list of image ID references that correspond to images to delete. The format of the `imageIds` reference is `imageTag=tag` or `imageDigest=digest`. |

Response (`BatchDeleteImageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `imageIds` | list<[ImageIdentifier](shapes-1.md#imageidentifier)> | length 1..100 | The image IDs of the deleted images. |
| `failures` | list<[ImageFailure](shapes-1.md#imagefailure)> |  | Any failures associated with the call. |

Errors: [`DeletionNotAllowedException`](shapes-1.md#deletionnotallowedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `CompleteLayerUpload`

- Informs Amazon ECR that the image layer upload is complete for a specified public registry, repository name, and upload ID. You can optionally provide a `sha256` digest of the image layer for data validation purposes.<br>When an image is pushed, the CompleteLayerUpload API is called once for each new image layer to verify that the upload is complete.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.CompleteLayerUpload`
- CLI: `aws ecr-public complete-layer-upload`
- boto3: `complete_layer_upload` (client `ecr-public`)
- IAM actions: `ecr-public:CompleteLayerUpload`

Request (`CompleteLayerUploadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | length 2..50 | The Amazon Web Services account ID, or registry alias, associated with the registry where layers are uploaded. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository in a public registry to associate with the image layer. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. If you don't specify a type, Amazon ECR uses `FREE`. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |
| `uploadId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID from a previous `InitiateLayerUpload` operation to associate with the image layer. |
| `layerDigests` | list<string> | yes | length 1..100 | The `sha256` digest of the image layer. |

Response (`CompleteLayerUploadResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The public registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name that's associated with the request. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) |  | The type of the repository. |
| `uploadId` | string | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID that's associated with the layer. |
| `layerDigest` | string | pattern `^[a-zA-Z0-9-_+.]+:[a-fA-F0-9]+$` | The `sha256` digest of the image layer. |

Errors: [`EmptyUploadException`](shapes-1.md#emptyuploadexception), [`InvalidLayerException`](shapes-1.md#invalidlayerexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LayerAlreadyExistsException`](shapes-1.md#layeralreadyexistsexception), [`LayerPartTooSmallException`](shapes-1.md#layerparttoosmallexception), [`RegistryNotFoundException`](shapes-1.md#registrynotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception), [`UploadNotFoundException`](shapes-1.md#uploadnotfoundexception)

### `CreatePremiumRepository`

- Creates a premium repository in a public registry for paid content that's sold through Amazon Web Services Marketplace. Your registry must be verified and have an approved custom registry alias; otherwise, the request fails with `ValidationException`. The repository starts in the `DRAFT` state, and you make it available with `SetRepositoryState`.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.CreatePremiumRepository`
- CLI: `aws ecr-public create-premium-repository`
- boto3: `create_premium_repository` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreatePremiumRepositoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name to use for the premium repository. You can specify the name on its own (for example `nginx-web-app`) or prepend a namespace to group the repository into a category (for example `project-a/nginx-web-app`). You can give a premium repository the same name as a free repository in the same registry. |
| `catalogData` | [RepositoryCatalogDataInput](shapes-1.md#repositorycatalogdatainput) | no |  | The details about the premium repository that are publicly visible in the Amazon ECR Public Gallery. A premium repository is listed in the Amazon ECR Public Gallery when it's `AVAILABLE` and at least one of its Amazon Web Services Marketplace products is public. |
| `marketplaceProducts` | list<string> | yes | length 1..5 | The list of Amazon Web Services Marketplace product IDs for the premium repository. You can specify from one to five product IDs. Your account must own each product, and each product must have an Amazon ECR Public Premium delivery option. You can't specify the same product ID more than once. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The metadata that you apply to the premium repository to help categorize and organize your repositories. Each tag consists of a key and an optional value. You define both of them. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |

Response (`CreatePremiumRepositoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `premiumRepository` | [PremiumRepository](shapes-1.md#premiumrepository) |  | The premium repository that was created. |
| `catalogData` | [RepositoryCatalogData](shapes-1.md#repositorycatalogdata) |  | The catalog data for the premium repository that was created. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryAlreadyExistsException`](shapes-1.md#repositoryalreadyexistsexception), [`ServerException`](shapes-1.md#serverexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreatePremiumRepository`, lines 744-794 of the model file, verbatim): To create a premium repository

```json
          {
            "title": "To create a premium repository",
            "documentation": "This example creates a premium repository called my-premium-repository and links it to one AWS Marketplace product. The new repository starts in the DRAFT state.",
            "input": {
              "repositoryName": "my-premium-repository",
              "marketplaceProducts": [
                "prod-ad8EXAMPLE651"
              ],
              "catalogData": {
                "description": "Hardened base image with premium support",
                "architectures": [
                  "x86-64",
                  "ARM 64"
                ],
                "operatingSystems": [
                  "Linux"
                ],
                "categories": [
                  "BASE_IMAGES",
                  "SECURITY"
                ]
              }
            },
            "output": {
              "premiumRepository": {
                "repositoryArn": "arn:aws:ecr-public::123456789012:premium-repository/my-premium-repository",
                "registryId": "123456789012",
                "repositoryName": "my-premium-repository",
                "repositoryUri": "ecr-premium.aws.com/example-alias/my-premium-repository",
                "createdAt": "2026-11-03T00:00:00Z",
                "marketplaceProducts": [
                  "prod-ad8EXAMPLE651"
                ],
                "state": "DRAFT"
              },
              "catalogData": {
                "description": "Hardened base image with premium support",
                "architectures": [
                  "x86-64",
                  "ARM 64"
                ],
                "operatingSystems": [
                  "Linux"
                ],
                "categories": [
                  "BASE_IMAGES",
                  "SECURITY"
                ]
              }
            }
          }
```

### `CreateRepository`

- Creates a repository in a public registry. For more information, see [Public repositories](https://docs.aws.amazon.com/AmazonECR/latest/public/public-repositories.html) in the Amazon Elastic Container Registry Public User Guide.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.CreateRepository`
- CLI: `aws ecr-public create-repository`
- boto3: `create_repository` (client `ecr-public`)
- IAM actions: `ecr-public:CreateRepository`, `ecr-public:TagResource`

Request (`CreateRepositoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name to use for the repository. This appears publicly in the Amazon ECR Public Gallery. The repository name can be specified on its own (for example `nginx-web-app`) or prepended with a namespace to group the repository into a category (for example `project-a/nginx-web-app`). |
| `catalogData` | [RepositoryCatalogDataInput](shapes-1.md#repositorycatalogdatainput) | no |  | The details about the repository that are publicly visible in the Amazon ECR Public Gallery. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The metadata that you apply to each repository to help categorize and organize your repositories. Each tag consists of a key and an optional value. You define both of them. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |

Response (`CreateRepositoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repository` | [Repository](shapes-1.md#repository) |  | The repository that was created. |
| `catalogData` | [RepositoryCatalogData](shapes-1.md#repositorycatalogdata) |  | The catalog data for the repository that was created. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryAlreadyExistsException`](shapes-1.md#repositoryalreadyexistsexception), [`ServerException`](shapes-1.md#serverexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `DeletePremiumRepository`

- Deletes a premium repository in a public registry. The repository must be empty before you can delete it. While the repository is in the `DRAFT` state, you can remove images with `BatchDeleteImage`; after it leaves the `DRAFT` state, deprecate images with `SetImageStatus`.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DeletePremiumRepository`
- CLI: `aws ecr-public delete-premium-repository`
- boto3: `delete_premium_repository` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeletePremiumRepositoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the premium repository to delete. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository to delete. |

Response (`DeletePremiumRepositoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `premiumRepository` | [PremiumRepository](shapes-1.md#premiumrepository) |  | The premium repository that was deleted. Only the `registryId`, `repositoryName`, `repositoryArn`, `repositoryUri`, and `createdAt` fields are returned. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotEmptyException`](shapes-1.md#repositorynotemptyexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `DeletePremiumRepository`, lines 1081-1096 of the model file, verbatim): To delete an empty premium repository

```json
          {
            "title": "To delete an empty premium repository",
            "documentation": "This example deletes the empty premium repository my-premium-repository in your default registry.",
            "input": {
              "repositoryName": "my-premium-repository"
            },
            "output": {
              "premiumRepository": {
                "repositoryArn": "arn:aws:ecr-public::123456789012:premium-repository/my-premium-repository",
                "registryId": "123456789012",
                "repositoryName": "my-premium-repository",
                "repositoryUri": "ecr-premium.aws.com/example-alias/my-premium-repository",
                "createdAt": "2026-11-03T00:00:00Z"
              }
            }
          }
```

### `DeletePremiumRepositoryPolicy`

- Deletes the repository policy that's associated with the specified premium repository.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DeletePremiumRepositoryPolicy`
- CLI: `aws ecr-public delete-premium-repository-policy`
- boto3: `delete_premium_repository_policy` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeletePremiumRepositoryPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the premium repository policy to delete. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository that's associated with the repository policy to delete. |

Response (`DeletePremiumRepositoryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The premium repository name that's associated with the request. |
| `policyText` | string | length 0..10240 | The JSON repository policy that was deleted from the premium repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`RepositoryPolicyNotFoundException`](shapes-1.md#repositorypolicynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `DeletePremiumRepositoryPolicy`, lines 1131-1142 of the model file, verbatim): To delete the policy of a premium repository

```json
          {
            "title": "To delete the policy of a premium repository",
            "documentation": "This example deletes the repository policy of the premium repository my-premium-repository. The response returns the policy that was deleted.",
            "input": {
              "repositoryName": "my-premium-repository"
            },
            "output": {
              "registryId": "123456789012",
              "repositoryName": "my-premium-repository",
              "policyText": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"AllowDescribe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:role/ExampleRole\"},\"Action\":[\"ecr-public:DescribePremiumRepositories\"]}]}"
            }
          }
```

### `DeleteRepository`

- Deletes a repository in a public registry. If the repository contains images, you must either manually delete all images in the repository or use the `force` option. This option deletes all images on your behalf before deleting the repository.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DeleteRepository`
- CLI: `aws ecr-public delete-repository`
- boto3: `delete_repository` (client `ecr-public`)
- IAM actions: `ecr-public:DeleteRepository`

Request (`DeleteRepositoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the repository to delete. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to delete. |
| `force` | boolean | no | model default `false` | The force option can be used to delete a repository that contains images. If the force option is not used, the repository must be empty prior to deletion. |

Response (`DeleteRepositoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repository` | [Repository](shapes-1.md#repository) |  | The repository that was deleted. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotEmptyException`](shapes-1.md#repositorynotemptyexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `DeleteRepositoryPolicy`

- Deletes the repository policy that's associated with the specified repository.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DeleteRepositoryPolicy`
- CLI: `aws ecr-public delete-repository-policy`
- boto3: `delete_repository_policy` (client `ecr-public`)
- IAM actions: `ecr-public:DeleteRepositoryPolicy`

Request (`DeleteRepositoryPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the repository policy to delete. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that's associated with the repository policy to delete. |

Response (`DeleteRepositoryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name that's associated with the request. |
| `policyText` | string | length 0..10240 | The JSON repository policy that was deleted from the repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`RepositoryPolicyNotFoundException`](shapes-1.md#repositorypolicynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `DescribeEntitledImageTags`

- Returns the image tag details for a premium repository that you're entitled to through an Amazon Web Services Marketplace purchase.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DescribeEntitledImageTags`
- CLI: `aws ecr-public describe-entitled-image-tags`
- boto3: `describe_entitled_image_tags` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageTagDetails`, pageSize `maxResults`
- Read-only

Request (`DescribeEntitledImageTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository that contains the image tags to describe. |
| `registryAlias` | string | yes | length 2..50; pattern `^[a-z][a-z0-9]+(?:[._-][a-z0-9]+)*$` | The registry alias of the publisher that owns the premium repository. The alias is the first part of the premium repository URI. |
| `nextToken` | string | no |  | The `nextToken` value that's returned from a previous paginated `DescribeEntitledImageTags` request where you used `maxResults` and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. If there are no more results to return, this value is `null`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of results that `DescribeEntitledImageTags` returns in paginated output. When you use this parameter, `DescribeEntitledImageTags` returns only `maxResults` results in a single page along with a `nextToken` response element. To see the remaining results, send another `DescribeEntitledImageTags` request with the returned `nextToken` value. You can specify a value between 1 and 1000. If you don't use this parameter, `DescribeEntitledImageTags` returns up to 100 results and a `nextToken` value, if applicable. |

Response (`DescribeEntitledImageTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository that's associated with the request. |
| `registryAlias` | string | length 2..50; pattern `^[a-z][a-z0-9]+(?:[._-][a-z0-9]+)*$` | The registry alias that's associated with the request. |
| `imageTagDetails` | list<[EntitledImageTagDetail](shapes-1.md#entitledimagetagdetail)> | length 0..1000 | The image tag details for the images in the premium repository. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeEntitledImageTags` request. When the results of a `DescribeEntitledImageTags` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`. |

Errors: [`EntitlementNotFoundException`](shapes-1.md#entitlementnotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `DescribeEntitledImageTags`, lines 1427-1452 of the model file, verbatim): To describe the image tags in an entitled premium repository

```json
          {
            "title": "To describe the image tags in an entitled premium repository",
            "documentation": "This example describes the image tags in the premium repository my-premium-repository, which you're entitled to through an AWS Marketplace purchase.",
            "input": {
              "registryAlias": "example-alias",
              "repositoryName": "my-premium-repository"
            },
            "output": {
              "registryAlias": "example-alias",
              "repositoryName": "my-premium-repository",
              "imageTagDetails": [
                {
                  "imageTag": "1.0",
                  "createdAt": "2026-11-03T00:00:00Z",
                  "imageDetail": {
                    "imageDigest": "sha256:f5c12bd3e4b8b1a2a3a5d5d0e6c4b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d7c6",
                    "imageSizeInBytes": 31637045,
                    "imagePushedAt": "2026-11-03T00:00:00Z",
                    "imageManifestMediaType": "application/vnd.oci.image.manifest.v1+json",
                    "artifactMediaType": "application/vnd.oci.image.config.v1+json",
                    "imageStatus": "ACTIVE"
                  }
                }
              ]
            }
          }
```

### `DescribeEntitledImages`

- Returns metadata about the images in a premium repository that you're entitled to through an Amazon Web Services Marketplace purchase.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DescribeEntitledImages`
- CLI: `aws ecr-public describe-entitled-images`
- boto3: `describe_entitled_images` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageDetails`, pageSize `maxResults`
- Read-only

Request (`DescribeEntitledImagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository that contains the images to describe. |
| `registryAlias` | string | yes | length 2..50; pattern `^[a-z][a-z0-9]+(?:[._-][a-z0-9]+)*$` | The registry alias of the publisher that owns the premium repository. The alias is the first part of the premium repository URI. |
| `imageIds` | list<[ImageIdentifier](shapes-1.md#imageidentifier)> | no | length 1..100 | The list of image IDs for the requested premium repository. If you specify images with `imageIds`, you can't use `maxResults` or `nextToken`. |
| `nextToken` | string | no |  | The `nextToken` value that's returned from a previous paginated `DescribeEntitledImages` request where you used `maxResults` and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. If there are no more results to return, this value is `null`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of results that `DescribeEntitledImages` returns in paginated output. When you use this parameter, `DescribeEntitledImages` returns only `maxResults` results in a single page along with a `nextToken` response element. To see the remaining results, send another `DescribeEntitledImages` request with the returned `nextToken` value. You can specify a value between 1 and 1000. If you don't use this parameter, `DescribeEntitledImages` returns up to 100 results and a `nextToken` value, if applicable. |

Response (`DescribeEntitledImagesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository that's associated with the request. |
| `registryAlias` | string | length 2..50; pattern `^[a-z][a-z0-9]+(?:[._-][a-z0-9]+)*$` | The registry alias that's associated with the request. |
| `imageDetails` | list<[EntitledImageDetail](shapes-1.md#entitledimagedetail)> | length 0..1000 | A list of `EntitledImageDetail` objects that contain data about the images. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeEntitledImages` request. When the results of a `DescribeEntitledImages` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`. |

Errors: [`EntitlementNotFoundException`](shapes-1.md#entitlementnotfoundexception), [`ImageNotFoundException`](shapes-1.md#imagenotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `DescribeEntitledImages`, lines 1561-1587 of the model file, verbatim): To describe the images in an entitled premium repository

```json
          {
            "title": "To describe the images in an entitled premium repository",
            "documentation": "This example describes the images in the premium repository my-premium-repository, which you're entitled to through an AWS Marketplace purchase.",
            "input": {
              "registryAlias": "example-alias",
              "repositoryName": "my-premium-repository"
            },
            "output": {
              "registryAlias": "example-alias",
              "repositoryName": "my-premium-repository",
              "imageDetails": [
                {
                  "repositoryName": "my-premium-repository",
                  "imageDigest": "sha256:f5c12bd3e4b8b1a2a3a5d5d0e6c4b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d7c6",
                  "imageTags": [
                    "1.0",
                    "latest"
                  ],
                  "imageSizeInBytes": 31637045,
                  "imagePushedAt": "2026-11-03T00:00:00Z",
                  "imageManifestMediaType": "application/vnd.oci.image.manifest.v1+json",
                  "artifactMediaType": "application/vnd.oci.image.config.v1+json",
                  "imageStatus": "ACTIVE"
                }
              ]
            }
          }
```

### `DescribeEntitledRepositories`

- Returns the premium repositories that you're entitled to through your active Amazon Web Services Marketplace purchases. Amazon ECR looks up your purchases by calling the Amazon Web Services Marketplace `SearchAgreements` operation on your behalf, so you need permission for the `aws-marketplace:SearchAgreements` action in addition to `ecr-public:DescribeEntitledRepositories`.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DescribeEntitledRepositories`
- CLI: `aws ecr-public describe-entitled-repositories`
- boto3: `describe_entitled_repositories` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `aws-marketplace:SearchAgreements`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `repositories`, pageSize `maxResults`
- Read-only

Request (`DescribeEntitledRepositoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | The `nextToken` value that's returned from a previous paginated `DescribeEntitledRepositories` request. Pagination continues from the end of the previous results. A `nextToken` is valid only for the account that received it. If the request fails with `InvalidParameterException` because the token no longer matches, start again without a `nextToken`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of results that `DescribeEntitledRepositories` returns in paginated output. You can specify a value between 1 and 1000. If you don't use this parameter, `DescribeEntitledRepositories` returns up to 100 results. A page can contain fewer than `maxResults` results, or none, and still return a `nextToken`. Keep sending requests until `nextToken` is `null`. |

Response (`DescribeEntitledRepositoriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositories` | list<[EntitledRepository](shapes-1.md#entitledrepository)> | length 0..1000 | A list of premium repositories that you're entitled to. Each entry is a repository and product pair. A repository that you can access through more than one product appears once for each product, and the same pair can appear on more than one page. Group entries by `repositoryArn`. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeEntitledRepositories` request. When the results of a `DescribeEntitledRepositories` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `DescribeEntitledRepositories`, lines 1696-1712 of the model file, verbatim): To list the premium repositories you're entitled to

```json
          {
            "title": "To list the premium repositories you're entitled to",
            "documentation": "This example lists the premium repositories that you're entitled to through active AWS Marketplace purchases.",
            "output": {
              "repositories": [
                {
                  "registryAlias": "example-alias",
                  "repositoryName": "my-premium-repository",
                  "repositoryArn": "arn:aws:ecr-public:::entitled-repository/example-alias/my-premium-repository",
                  "repositoryUri": "ecr-premium.aws.com/example-alias/my-premium-repository",
                  "state": "AVAILABLE",
                  "entitledViaProductId": "prod-ad8EXAMPLE651",
                  "registryDisplayName": "Example Publisher"
                }
              ]
            }
          }
```

### `DescribeImageScanFindings`

- Returns the scan status and vulnerability findings for an image in a premium repository. Images in premium repositories are scanned automatically when they're pushed, and are rescanned as new vulnerabilities are published. Image scanning isn't currently supported for free repositories.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DescribeImageScanFindings`
- CLI: `aws ecr-public describe-image-scan-findings`
- boto3: `describe_image_scan_findings` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageScanFindings.findings`, pageSize `maxResults`
- Read-only

Request (`DescribeImageScanFindingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the repository where the image is. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository that contains the image to describe scan findings for. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. Currently, image scanning is supported only for premium repositories, so you must specify `PREMIUM`. If you don't specify a type, Amazon ECR uses `FREE`, and the request fails with `ValidationException`. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | yes |  | The image ID of the image to describe scan findings for. |
| `nextToken` | string | no |  | The `nextToken` value that's returned from a previous paginated `DescribeImageScanFindings` request where you used `maxResults` and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. If there are no more results to return, this value is `null`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results that `DescribeImageScanFindings` returns in paginated output. When you use this parameter, `DescribeImageScanFindings` returns only `maxResults` results in a single page along with a `nextToken` response element. To see the remaining results, send another `DescribeImageScanFindings` request with the returned `nextToken` value. You can specify a value between 1 and 100. If you don't use this parameter, `DescribeImageScanFindings` returns up to 100 results and a `nextToken` value, if applicable. |

Response (`DescribeImageScanFindingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name that's associated with the request. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) |  | The image ID that's associated with the request. |
| `imageScanStatus` | [ImageScanStatus](shapes-1.md#imagescanstatus) |  | The current state of the scan. |
| `imageScanFindings` | [ImageScanFindings](shapes-1.md#imagescanfindings) |  | The information about the last completed image scan. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeImageScanFindings` request. When the results of a `DescribeImageScanFindings` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`. |

Errors: [`ImageNotFoundException`](shapes-1.md#imagenotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ScanNotFoundException`](shapes-1.md#scannotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DescribeImageScanFindings`, lines 1795-1859 of the model file, verbatim): To describe the scan findings for an image in a premium repository

```json
          {
            "title": "To describe the scan findings for an image in a premium repository",
            "documentation": "This example describes the vulnerability scan findings for an image in the premium repository my-premium-repository.",
            "input": {
              "repositoryName": "my-premium-repository",
              "repositoryType": "PREMIUM",
              "imageId": {
                "imageDigest": "sha256:f5c12bd3e4b8b1a2a3a5d5d0e6c4b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d7c6"
              }
            },
            "output": {
              "registryId": "123456789012",
              "repositoryName": "my-premium-repository",
              "imageId": {
                "imageDigest": "sha256:f5c12bd3e4b8b1a2a3a5d5d0e6c4b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d7c6"
              },
              "imageScanStatus": {
                "status": "ACTIVE",
                "description": "Continuous scan is selected for image."
              },
              "imageScanFindings": {
                "imageScanCompletedAt": "2026-11-04T00:00:00Z",
                "vulnerabilitySourceUpdatedAt": "2026-11-04T00:00:00Z",
                "findingSeverityCounts": {
                  "HIGH": 1
                },
                "findings": [
                  {
                    "awsAccountId": "123456789012",
                    "findingId": "EXAMPLE1234567890abcdef",
                    "title": "CVE-2026-12345 - openssl",
                    "description": "An example vulnerability in the openssl package.",
                    "severity": "HIGH",
                    "status": "ACTIVE",
                    "type": "PACKAGE_VULNERABILITY",
                    "score": 7.5,
                    "firstObservedAt": "2026-11-04T00:00:00Z",
                    "lastObservedAt": "2026-11-04T00:00:00Z",
                    "updatedAt": "2026-11-04T00:00:00Z",
                    "fixAvailable": "YES",
                    "exploitAvailable": "NO",
                    "packageVulnerabilityDetails": {
                      "vulnerabilityId": "CVE-2026-12345",
                      "source": "NVD",
                      "vendorSeverity": "HIGH",
                      "vulnerablePackages": [
                        {
                          "name": "openssl",
                          "version": "3.0.1",
                          "arch": "x86_64",
                          "packageManager": "OS",
                          "fixedInVersion": "3.0.2"
                        }
                      ]
                    },
                    "remediation": {
                      "recommendation": {
                        "text": "Upgrade openssl to version 3.0.2 or later."
                      }
                    }
                  }
                ]
              }
            }
          }
```

### `DescribeImageTags`

- Returns the image tag details for a repository in a public registry.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DescribeImageTags`
- CLI: `aws ecr-public describe-image-tags`
- boto3: `describe_image_tags` (client `ecr-public`)
- IAM actions: `ecr-public:DescribeImageTags`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageTagDetails`, pageSize `maxResults`

Request (`DescribeImageTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the repository where images are described. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that contains the image tag details to describe. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. If you don't specify a type, Amazon ECR uses `FREE`. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |
| `nextToken` | string | no |  | The `nextToken` value that's returned from a previous paginated `DescribeImageTags` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. If there are no more results to return, this value is `null`. If you specify images with `imageIds`, you can't use this option. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of repository results that's returned by `DescribeImageTags` in paginated output. When this parameter is used, `DescribeImageTags` only returns `maxResults` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `DescribeImageTags` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter isn't used, then `DescribeImageTags` returns up to 100 results and a `nextToken` value, if applicable. If you specify images with `imageIds`, you can't use this option. |

Response (`DescribeImageTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `imageTagDetails` | list<[ImageTagDetail](shapes-1.md#imagetagdetail)> |  | The image tag details for the images in the requested repository. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeImageTags` request. When the results of a `DescribeImageTags` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `DescribeImages`

- Returns metadata that's related to the images in a repository in a public registry.<br>Note:<br>Beginning with Docker version 1.9, the Docker client compresses image layers before pushing them to a V2 Docker registry. The output of the `docker images` command shows the uncompressed image size. Therefore, it might return a larger image size than the image sizes that are returned by `DescribeImages`.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DescribeImages`
- CLI: `aws ecr-public describe-images`
- boto3: `describe_images` (client `ecr-public`)
- IAM actions: `ecr-public:DescribeImages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageDetails`, pageSize `maxResults`

Request (`DescribeImagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the repository where images are described. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository that contains the images to describe. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. If you don't specify a type, Amazon ECR uses `FREE`. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |
| `imageIds` | list<[ImageIdentifier](shapes-1.md#imageidentifier)> | no | length 1..100 | The list of image IDs for the requested repository. |
| `nextToken` | string | no |  | The `nextToken` value that's returned from a previous paginated `DescribeImages` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. If there are no more results to return, this value is `null`. If you specify images with `imageIds`, you can't use this option. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of repository results that's returned by `DescribeImages` in paginated output. When this parameter is used, `DescribeImages` only returns `maxResults` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `DescribeImages` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter isn't used, then `DescribeImages` returns up to 100 results and a `nextToken` value, if applicable. If you specify images with `imageIds`, you can't use this option. |

Response (`DescribeImagesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `imageDetails` | list<[ImageDetail](shapes-1.md#imagedetail)> |  | A list of `ImageDetail` objects that contain data about the image. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeImages` request. When the results of a `DescribeImages` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`. |

Errors: [`ImageNotFoundException`](shapes-1.md#imagenotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `DescribePremiumRepositories`

- Describes the premium repositories in a public registry, including their Amazon Web Services Marketplace products, associated repositories, and state. Repositories in the `DRAFT`, `AVAILABLE`, and `HIDDEN` states are returned.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DescribePremiumRepositories`
- CLI: `aws ecr-public describe-premium-repositories`
- boto3: `describe_premium_repositories` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `repositories`, pageSize `maxResults`
- Read-only

Request (`DescribePremiumRepositoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the premium repositories to describe. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryNames` | list<string> | no | length 1..100 | The names of the premium repositories to describe. If this parameter isn't specified, all premium repositories in the registry are described. If you specify repository names, you can't use `maxResults` or `nextToken`. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of results that `DescribePremiumRepositories` returns in paginated output. When you use this parameter, `DescribePremiumRepositories` returns only `maxResults` results in a single page along with a `nextToken` response element. To see the remaining results, send another `DescribePremiumRepositories` request with the returned `nextToken` value. You can specify a value between 1 and 1000. If you don't use this parameter, `DescribePremiumRepositories` returns up to 100 results and a `nextToken` value, if applicable. |
| `nextToken` | string | no |  | The `nextToken` value that's returned from a previous paginated `DescribePremiumRepositories` request where you used `maxResults` and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. If there are no more results to return, this value is `null`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`DescribePremiumRepositoriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositories` | list<[PremiumRepository](shapes-1.md#premiumrepository)> | length 0..1000 | A list of premium repository objects that describe the premium repositories. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribePremiumRepositories` request. When the results of a `DescribePremiumRepositories` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `DescribePremiumRepositories`, lines 2254-2279 of the model file, verbatim): To describe the premium repositories in a registry

```json
          {
            "title": "To describe the premium repositories in a registry",
            "documentation": "This example describes all of the premium repositories in your default registry.",
            "output": {
              "repositories": [
                {
                  "repositoryArn": "arn:aws:ecr-public::123456789012:premium-repository/my-premium-repository",
                  "registryId": "123456789012",
                  "repositoryName": "my-premium-repository",
                  "repositoryUri": "ecr-premium.aws.com/example-alias/my-premium-repository",
                  "createdAt": "2026-11-03T00:00:00Z",
                  "marketplaceProducts": [
                    "prod-ad8EXAMPLE651",
                    "prod-9f2EXAMPLE108"
                  ],
                  "associatedRepositories": [
                    {
                      "repositoryName": "my-free-repository",
                      "repositoryType": "FREE"
                    }
                  ],
                  "state": "AVAILABLE"
                }
              ]
            }
          }
```

### `DescribeRegistries`

- Returns details for a public registry.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DescribeRegistries`
- CLI: `aws ecr-public describe-registries`
- boto3: `describe_registries` (client `ecr-public`)
- IAM actions: `ecr-public:DescribeRegistries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `registries`, pageSize `maxResults`

Request (`DescribeRegistriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | The `nextToken` value that's returned from a previous paginated `DescribeRegistries` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. If there are no more results to return, this value is `null`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of repository results that's returned by `DescribeRegistries` in paginated output. When this parameter is used, `DescribeRegistries` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeRegistries` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter isn't used, then `DescribeRegistries` returns up to 100 results and a `nextToken` value, if applicable. |

Response (`DescribeRegistriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registries` | list<[Registry](shapes-1.md#registry)> |  | An object that contains the details for a public registry. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeRepositories` request. If the results of a `DescribeRepositories` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results, this value is `null`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `DescribeRepositories`

- Describes repositories that are in a public registry.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DescribeRepositories`
- CLI: `aws ecr-public describe-repositories`
- boto3: `describe_repositories` (client `ecr-public`)
- IAM actions: `ecr-public:DescribeRepositories`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `repositories`, pageSize `maxResults`

Request (`DescribeRepositoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the registry that contains the repositories to be described. If you do not specify a registry, the default public registry is assumed. |
| `repositoryNames` | list<string> | no | length 1..100 | A list of repositories to describe. If this parameter is omitted, then all repositories in a registry are described. |
| `nextToken` | string | no |  | The `nextToken` value that's returned from a previous paginated `DescribeRepositories` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. If there are no more results to return, this value is `null`. If you specify repositories with `repositoryNames`, you can't use this option.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of repository results that's returned by `DescribeRepositories` in paginated output. When this parameter is used, `DescribeRepositories` only returns `maxResults` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `DescribeRepositories` request with the returned `nextToken` value. This value can be between 1 and 1000. If this parameter isn't used, then `DescribeRepositories` returns up to 100 results and a `nextToken` value, if applicable. If you specify repositories with `repositoryNames`, you can't use this option. |

Response (`DescribeRepositoriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositories` | list<[Repository](shapes-1.md#repository)> |  | A list of repository objects corresponding to valid repositories. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeRepositories` request. When the results of a `DescribeRepositories` request exceed `maxResults`, this value can be used to retrieve the next page of results. If there are no more results to return, this value is `null`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `DisassociateRepositories`

- Removes the association between two repositories in a public registry. One repository must be `FREE` and the other must be `PREMIUM`.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.DisassociateRepositories`
- CLI: `aws ecr-public disassociate-repositories`
- boto3: `disassociate_repositories` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DisassociateRepositoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the repositories to disassociate. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the source repository. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | yes |  | The type of the source repository. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |
| `associatedRepositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to disassociate from the source repository. |
| `associatedRepositoryType` | [RepositoryType](shapes-1.md#repositorytype) | yes |  | The type of the repository to disassociate from the source repository. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |

Response (`DisassociateRepositoriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the source repository. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) |  | The type of the source repository. |
| `associatedRepositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that was disassociated from the source repository. |
| `associatedRepositoryType` | [RepositoryType](shapes-1.md#repositorytype) |  | The type of the repository that was disassociated from the source repository. |

Errors: [`AssociationNotFoundException`](shapes-1.md#associationnotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `DisassociateRepositories`, lines 2528-2544 of the model file, verbatim): To disassociate a free repository from a premium repository

```json
          {
            "title": "To disassociate a free repository from a premium repository",
            "documentation": "This example removes the association between the premium repository my-premium-repository and the free repository my-free-repository.",
            "input": {
              "repositoryName": "my-premium-repository",
              "repositoryType": "PREMIUM",
              "associatedRepositoryName": "my-free-repository",
              "associatedRepositoryType": "FREE"
            },
            "output": {
              "registryId": "123456789012",
              "repositoryName": "my-premium-repository",
              "repositoryType": "PREMIUM",
              "associatedRepositoryName": "my-free-repository",
              "associatedRepositoryType": "FREE"
            }
          }
```

### `GetAuthorizationToken`

- Retrieves an authorization token. An authorization token represents your IAM authentication credentials. You can use it to access any Amazon ECR registry that your IAM principal has access to. The authorization token is valid for 12 hours. This API requires the `ecr-public:GetAuthorizationToken` and `sts:GetServiceBearerToken` permissions.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.GetAuthorizationToken`
- CLI: `aws ecr-public get-authorization-token`
- boto3: `get_authorization_token` (client `ecr-public`)
- IAM actions: `ecr-public:GetAuthorizationToken`, `sts:GetServiceBearerToken`

Request (`GetAuthorizationTokenRequest`):

(no members)

Response (`GetAuthorizationTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `authorizationData` | [AuthorizationData](shapes-1.md#authorizationdata) |  | An authorization token data object that corresponds to a public registry. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `GetDownloadUrlForPublisherReport`

- Returns a URL that you can use to download a publisher report as a compressed CSV file. You can download only reports for your own account. Use `ListPublisherReports` to get the report IDs.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.GetDownloadUrlForPublisherReport`
- CLI: `aws ecr-public get-download-url-for-publisher-report`
- boto3: `get_download_url_for_publisher_report` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetDownloadUrlForPublisherReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the publisher report to download. |

Response (`GetDownloadUrlForPublisherReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reportId` | string | length 1..64; pattern `^[a-z0-9]+$` | The ID of the publisher report. |
| `downloadUrl` | string |  | The URL that you can use to download the publisher report. The URL is valid for up to one hour and can expire sooner. If the download fails, call `GetDownloadUrlForPublisherReport` again. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PublisherReportNotFoundException`](shapes-1.md#publisherreportnotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `GetDownloadUrlForPublisherReport`, lines 3008-3018 of the model file, verbatim): To get a download URL for a publisher report

```json
          {
            "title": "To get a download URL for a publisher report",
            "documentation": "This example returns a URL that you can use to download a publisher report.",
            "input": {
              "reportId": "k3x9q0m2v7b1n8z4c6w5ta"
            },
            "output": {
              "reportId": "k3x9q0m2v7b1n8z4c6w5ta",
              "downloadUrl": "https://example-bucket.s3.us-east-1.amazonaws.com/123456789012/reports/SUMMARY/MONTHLY/2026-10-01/k3x9q0m2v7b1n8z4c6w5ta.csv.gz?X-Amz-Expires=3600&X-Amz-Signature=EXAMPLE"
            }
          }
```

### `GetPremiumRepositoryCatalogData`

- Retrieves the catalog data that's associated with a premium repository.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.GetPremiumRepositoryCatalogData`
- CLI: `aws ecr-public get-premium-repository-catalog-data`
- boto3: `get_premium_repository_catalog_data` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetPremiumRepositoryCatalogDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository to retrieve the catalog data for. |

Response (`GetPremiumRepositoryCatalogDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The premium repository name that's associated with the request. |
| `catalogData` | [RepositoryCatalogData](shapes-1.md#repositorycatalogdata) |  | The catalog data that's associated with the premium repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryCatalogDataNotFoundException`](shapes-1.md#repositorycatalogdatanotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `GetPremiumRepositoryCatalogData`, lines 3091-3115 of the model file, verbatim): To get the catalog data for a premium repository

```json
          {
            "title": "To get the catalog data for a premium repository",
            "documentation": "This example gets the catalog data for the premium repository my-premium-repository.",
            "input": {
              "repositoryName": "my-premium-repository"
            },
            "output": {
              "registryId": "123456789012",
              "repositoryName": "my-premium-repository",
              "catalogData": {
                "description": "Hardened base image with premium support",
                "architectures": [
                  "x86-64",
                  "ARM 64"
                ],
                "operatingSystems": [
                  "Linux"
                ],
                "categories": [
                  "BASE_IMAGES",
                  "SECURITY"
                ]
              }
            }
          }
```

### `GetPremiumRepositoryPolicy`

- Retrieves the repository policy for the specified premium repository.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.GetPremiumRepositoryPolicy`
- CLI: `aws ecr-public get-premium-repository-policy`
- boto3: `get_premium_repository_policy` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetPremiumRepositoryPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository with the policy to retrieve. |

Response (`GetPremiumRepositoryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The premium repository name that's associated with the request. |
| `policyText` | string | length 0..10240 | The repository policy text that's associated with the premium repository. The policy text is in JSON format. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`RepositoryPolicyNotFoundException`](shapes-1.md#repositorypolicynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `GetPremiumRepositoryPolicy`, lines 3198-3209 of the model file, verbatim): To get the policy of a premium repository

```json
          {
            "title": "To get the policy of a premium repository",
            "documentation": "This example gets the repository policy of the premium repository my-premium-repository.",
            "input": {
              "repositoryName": "my-premium-repository"
            },
            "output": {
              "registryId": "123456789012",
              "repositoryName": "my-premium-repository",
              "policyText": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"AllowDescribe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:role/ExampleRole\"},\"Action\":[\"ecr-public:DescribePremiumRepositories\"]}]}"
            }
          }
```

### `GetRegistryCatalogData`

- Retrieves catalog metadata for a public registry.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.GetRegistryCatalogData`
- CLI: `aws ecr-public get-registry-catalog-data`
- boto3: `get_registry_catalog_data` (client `ecr-public`)
- IAM actions: `ecr-public:GetRegistryCatalogData`

Request (`GetRegistryCatalogDataRequest`):

(no members)

Response (`GetRegistryCatalogDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryCatalogData` | [RegistryCatalogData](shapes-1.md#registrycatalogdata) |  | The catalog metadata for the public registry. |

Errors: [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `GetRepositoryCatalogData`

- Retrieve catalog metadata for a repository in a public registry. This metadata is displayed publicly in the Amazon ECR Public Gallery.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.GetRepositoryCatalogData`
- CLI: `aws ecr-public get-repository-catalog-data`
- boto3: `get_repository_catalog_data` (client `ecr-public`)
- IAM actions: `ecr-public:GetRepositoryCatalogData`

Request (`GetRepositoryCatalogDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the registry that contains the repositories to be described. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to retrieve the catalog metadata for. |

Response (`GetRepositoryCatalogDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `catalogData` | [RepositoryCatalogData](shapes-1.md#repositorycatalogdata) |  | The catalog metadata for the repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryCatalogDataNotFoundException`](shapes-1.md#repositorycatalogdatanotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `GetRepositoryPolicy`

- Retrieves the repository policy for the specified repository.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.GetRepositoryPolicy`
- CLI: `aws ecr-public get-repository-policy`
- boto3: `get_repository_policy` (client `ecr-public`)
- IAM actions: `ecr-public:GetRepositoryPolicy`

Request (`GetRepositoryPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the repository. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository with the policy to retrieve. |

Response (`GetRepositoryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name that's associated with the request. |
| `policyText` | string | length 0..10240 | The repository policy text that's associated with the repository. The policy text will be in JSON format. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`RepositoryPolicyNotFoundException`](shapes-1.md#repositorypolicynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `InitiateLayerUpload`

- Notifies Amazon ECR that you intend to upload an image layer.<br>When an image is pushed, the InitiateLayerUpload API is called once for each image layer that hasn't already been uploaded. Whether an image layer uploads is determined by the BatchCheckLayerAvailability API action.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.InitiateLayerUpload`
- CLI: `aws ecr-public initiate-layer-upload`
- boto3: `initiate_layer_upload` (client `ecr-public`)
- IAM actions: `ecr-public:InitiateLayerUpload`

Request (`InitiateLayerUploadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | length 2..50 | The Amazon Web Services account ID, or registry alias, that's associated with the registry to which you intend to upload layers. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that you want to upload layers to. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. If you don't specify a type, Amazon ECR uses `FREE`. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |

Response (`InitiateLayerUploadResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `uploadId` | string | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID for the layer upload. This parameter is passed to further `UploadLayerPart` and `CompleteLayerUpload` operations. |
| `partSize` | long | range 0.. | The size, in bytes, that Amazon ECR expects future layer part uploads to be. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RegistryNotFoundException`](shapes-1.md#registrynotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `ListPublisherReports`

- Lists the publisher reports for your public registry that were created in the last 365 days. Each report is a compressed CSV file. Reports include images in your premium repositories and in free repositories that are associated with a premium repository.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.ListPublisherReports`
- CLI: `aws ecr-public list-publisher-reports`
- boto3: `list_publisher_reports` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `reports`, pageSize `maxResults`
- Read-only

Request (`ListPublisherReportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportType` | [PublisherReportType](shapes-1.md#publisherreporttype) | no |  | The type of report to list. If you don't specify a type, reports of all types are listed. Valid values:<br>- `SUMMARY`: The number of pulls and version checks for each image.<br>- `TRENDS`: The same counts for each image, broken down by the country, cloud provider, client, domain and company of the puller. |
| `granularity` | [PublisherReportGranularity](shapes-1.md#publisherreportgranularity) | no |  | The time period that each report covers. If you don't specify a granularity, reports of all granularities are listed. Valid values:<br>- `WEEKLY`: Each report covers one week, from Monday to Sunday.<br>- `MONTHLY`: Each report covers one calendar month. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of results that `ListPublisherReports` returns in paginated output. When you use this parameter, `ListPublisherReports` returns only `maxResults` results in a single page along with a `nextToken` response element. To see the remaining results, send another `ListPublisherReports` request with the returned `nextToken` value. You can specify a value between 1 and 1000. If you don't use this parameter, `ListPublisherReports` returns up to 100 results and a `nextToken` value, if applicable. A page can contain fewer than `maxResults` reports, so use `nextToken` to check for more. |
| `nextToken` | string | no |  | The `nextToken` value that's returned from a previous paginated `ListPublisherReports` request. Pagination continues from the end of the previous results. You must specify the same `reportType` and `granularity` values as the request that returned the token; otherwise, the request fails with `InvalidParameterException`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListPublisherReportsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reports` | list<[PublisherReport](shapes-1.md#publisherreport)> |  | A list of publisher reports. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListPublisherReports` request. When the results of a `ListPublisherReports` request exceed `maxResults`, you can use this value to retrieve the next page of results. If there are no more results to return, this value is `null`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `ListPublisherReports`, lines 4380-4402 of the model file, verbatim): To list the monthly summary reports for a registry

```json
          {
            "title": "To list the monthly summary reports for a registry",
            "documentation": "This example lists the monthly summary publisher reports that are available for your public registry.",
            "input": {
              "reportType": "SUMMARY",
              "granularity": "MONTHLY"
            },
            "output": {
              "reports": [
                {
                  "reportId": "k3x9q0m2v7b1n8z4c6w5ta",
                  "reportType": "SUMMARY",
                  "granularity": "MONTHLY",
                  "period": {
                    "startDate": "2026-10-01",
                    "endDate": "2026-10-31"
                  },
                  "sizeInBytes": 20480,
                  "createdAt": "2026-11-01T00:00:00Z"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- List the tags for an Amazon ECR Public resource.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.ListTagsForResource`
- CLI: `aws ecr-public list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `ecr-public`)
- IAM actions: `ecr-public:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) that identifies the resource to list the tags for. Currently, the supported resource is an Amazon ECR Public repository. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The tags for the resource. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `PutImage`

- Creates or updates the image manifest and tags that are associated with an image.<br>When an image is pushed and all new image layers have been uploaded, the PutImage API is called once to create or update the image manifest and the tags that are associated with the image.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.PutImage`
- CLI: `aws ecr-public put-image`
- boto3: `put_image` (client `ecr-public`)
- IAM actions: `ecr-public:PutImage`

Request (`PutImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | length 2..50 | The Amazon Web Services account ID, or registry alias, that's associated with the public registry that contains the repository where the image is put. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository where the image is put. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. If you don't specify a type, Amazon ECR uses `FREE`. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |
| `imageManifest` | string | yes | length 1..4194304 | The image manifest that corresponds to the image to be uploaded. |
| `imageManifestMediaType` | string | no |  | The media type of the image manifest. If you push an image manifest that doesn't contain the `mediaType` field, you must specify the `imageManifestMediaType` in the request. |
| `imageTag` | string | no | length 1..300 | The tag to associate with the image. This parameter is optional. |
| `imageDigest` | string | no |  | The image digest of the image manifest that corresponds to the image. |

Response (`PutImageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `image` | [Image](shapes-1.md#image) |  | Details of the image uploaded. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ImageAlreadyExistsException`](shapes-1.md#imagealreadyexistsexception), [`ImageDigestDoesNotMatchException`](shapes-1.md#imagedigestdoesnotmatchexception), [`ImageTagAlreadyExistsException`](shapes-1.md#imagetagalreadyexistsexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LayersNotFoundException`](shapes-1.md#layersnotfoundexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ReferencedImagesNotFoundException`](shapes-1.md#referencedimagesnotfoundexception), [`RegistryNotFoundException`](shapes-1.md#registrynotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutPremiumRepositoryCatalogData`

- Updates the catalog data for a premium repository. Fields that you include replace the stored values, and fields that you leave out aren't changed. A premium repository is listed in the Amazon ECR Public Gallery when it's `AVAILABLE` and at least one of its Amazon Web Services Marketplace products is public.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.PutPremiumRepositoryCatalogData`
- CLI: `aws ecr-public put-premium-repository-catalog-data`
- boto3: `put_premium_repository_catalog_data` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PutPremiumRepositoryCatalogDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository to create or update the catalog data for. |
| `catalogData` | [RepositoryCatalogDataInput](shapes-1.md#repositorycatalogdatainput) | yes |  | An object that contains the catalog data to update for the premium repository. Fields that you leave out aren't changed. To remove the logo, specify an empty `logoImageBlob`. |

Response (`PutPremiumRepositoryCatalogDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The premium repository name that's associated with the request. |
| `catalogData` | [RepositoryCatalogData](shapes-1.md#repositorycatalogdata) |  | The full catalog data of the premium repository after the update. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `PutPremiumRepositoryCatalogData`, lines 5056-5094 of the model file, verbatim): To set the catalog data for a premium repository

```json
          {
            "title": "To set the catalog data for a premium repository",
            "documentation": "This example sets the catalog data for the premium repository my-premium-repository. The new catalog data replaces the existing catalog data.",
            "input": {
              "repositoryName": "my-premium-repository",
              "catalogData": {
                "description": "Hardened base image with premium support",
                "architectures": [
                  "x86-64",
                  "ARM 64"
                ],
                "operatingSystems": [
                  "Linux"
                ],
                "categories": [
                  "BASE_IMAGES",
                  "SECURITY"
                ]
              }
            },
            "output": {
              "registryId": "123456789012",
              "repositoryName": "my-premium-repository",
              "catalogData": {
                "description": "Hardened base image with premium support",
                "architectures": [
                  "x86-64",
                  "ARM 64"
                ],
                "operatingSystems": [
                  "Linux"
                ],
                "categories": [
                  "BASE_IMAGES",
                  "SECURITY"
                ]
              }
            }
          }
```

### `PutPremiumRepositoryProducts`

- Replaces the list of Amazon Web Services Marketplace products for a premium repository. You must specify the full list of products, from one to five. To add a product, include it with the existing products.<br>You can remove a product only while the repository is in the `DRAFT` state. After the repository leaves the `DRAFT` state, you can only add products. A request that leaves out an existing product fails with `InvalidParameterException`.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.PutPremiumRepositoryProducts`
- CLI: `aws ecr-public put-premium-repository-products`
- boto3: `put_premium_repository_products` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PutPremiumRepositoryProductsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository to set the products for. |
| `marketplaceProducts` | list<string> | yes | length 1..5 | The full list of Amazon Web Services Marketplace product IDs for the premium repository. This list replaces the existing list. You can specify from one to five product IDs. Your account must own each product, and each product must have an Amazon ECR Public Premium delivery option. You can't specify the same product ID more than once. |

Response (`PutPremiumRepositoryProductsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The premium repository name that's associated with the request. |
| `marketplaceProducts` | list<string> | length 1..5 | The list of Amazon Web Services Marketplace product IDs that's now set on the premium repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `PutPremiumRepositoryProducts`, lines 5180-5198 of the model file, verbatim): To add a product to a premium repository

```json
          {
            "title": "To add a product to a premium repository",
            "documentation": "This example adds the AWS Marketplace product prod-9f2EXAMPLE108 to the premium repository my-premium-repository. You must provide the full list of products, so the request also includes the existing product prod-ad8EXAMPLE651.",
            "input": {
              "repositoryName": "my-premium-repository",
              "marketplaceProducts": [
                "prod-ad8EXAMPLE651",
                "prod-9f2EXAMPLE108"
              ]
            },
            "output": {
              "registryId": "123456789012",
              "repositoryName": "my-premium-repository",
              "marketplaceProducts": [
                "prod-ad8EXAMPLE651",
                "prod-9f2EXAMPLE108"
              ]
            }
          }
```

### `PutRegistryCatalogData`

- Create or update the catalog data for a public registry.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.PutRegistryCatalogData`
- CLI: `aws ecr-public put-registry-catalog-data`
- boto3: `put_registry_catalog_data` (client `ecr-public`)
- IAM actions: `ecr-public:PutRegistryCatalogData`

Request (`PutRegistryCatalogDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | no | length 0..100 | The display name for a public registry. The display name is shown as the repository author in the Amazon ECR Public Gallery.<br>Note:<br>The registry display name is only publicly visible in the Amazon ECR Public Gallery for verified accounts. |
| `description` | string | no | length 0..1024 | A description of the public registry. This description is shown in the Amazon ECR Public Gallery. |
| `logoImageBlob` | blob | no | length 0..512000 | The base64-encoded logo image for the public registry. This logo is shown in the Amazon ECR Public Gallery. |

Response (`PutRegistryCatalogDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryCatalogData` | [RegistryCatalogData](shapes-1.md#registrycatalogdata) |  | The catalog data for the public registry. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `PutRepositoryCatalogData`

- Creates or updates the catalog data for a repository in a public registry.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.PutRepositoryCatalogData`
- CLI: `aws ecr-public put-repository-catalog-data`
- boto3: `put_repository_catalog_data` (client `ecr-public`)
- IAM actions: `ecr-public:PutRepositoryCatalogData`

Request (`PutRepositoryCatalogDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry the repository is in. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to create or update the catalog data for. |
| `catalogData` | [RepositoryCatalogDataInput](shapes-1.md#repositorycatalogdatainput) | yes |  | An object containing the catalog data for a repository. This data is publicly visible in the Amazon ECR Public Gallery. |

Response (`PutRepositoryCatalogDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `catalogData` | [RepositoryCatalogData](shapes-1.md#repositorycatalogdata) |  | The catalog data for the repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `SetImageStatus`

- Sets the status of an image in a premium repository to `ACTIVE` or `DEPRECATED`. When you deprecate an image, Amazon ECR deletes it after the deprecation period ends. You can't use this operation while the repository is in the `DRAFT` state.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.SetImageStatus`
- CLI: `aws ecr-public set-image-status`
- boto3: `set_image_status` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference

Request (`SetImageStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the image. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that contains the image. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | yes |  | The type of the repository. You can set the image status only in a `PREMIUM` repository. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) | yes |  | The image ID of the image to set the status for. If you specify a tag, the tag is resolved to the digest of the image that it currently points to, and the status is set on that image. |
| `status` | [ImageStatus](shapes-1.md#imagestatus) | yes |  | The status to set on the image. Valid values:<br>- `ACTIVE`: Cancels a pending deletion. You can do this only before the scheduled deletion time.<br>- `DEPRECATED`: Schedules the image for deletion after the deprecation period.<br>After the scheduled deletion time, you can't change the status of the image.<br>If the image is part of a manifest list, Amazon ECR requires that a manifest list is deleted before the images that it references. To deprecate an image that a manifest list references, deprecate the manifest list first, with a scheduled deletion time before the image's. You can't set a manifest list to `ACTIVE` while it references deprecated images. Requests that break these rules fail with `ValidationException`. |
| `deprecationPeriodDays` | integer | no | range 90..365 | The number of days that Amazon ECR waits before it deletes the deprecated image. You can specify a value between 90 and 365. This parameter is required when you set `status` to `DEPRECATED`. Don't specify it when you set `status` to `ACTIVE`. |

Response (`SetImageStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name that's associated with the request. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) |  | The type of the repository. |
| `imageId` | [ImageIdentifier](shapes-1.md#imageidentifier) |  | The image ID of the image that the status was set on. |
| `status` | [ImageStatus](shapes-1.md#imagestatus) |  | The status of the image. Valid values:<br>- `ACTIVE`: The image isn't scheduled for deletion.<br>- `DEPRECATED`: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted. |
| `scheduledDeletionAt` | timestamp |  | The date and time that the deprecated image is scheduled for deletion. This is the time of the `SetImageStatus` request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is `DEPRECATED`. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ImageNotFoundException`](shapes-1.md#imagenotfoundexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `SetImageStatus`, lines 6396-6417 of the model file, verbatim): To deprecate an image in a premium repository

```json
          {
            "title": "To deprecate an image in a premium repository",
            "documentation": "This example deprecates an image in the premium repository my-premium-repository with a 90-day deprecation period. Amazon ECR deletes the image within 24 hours after the scheduled deletion time.",
            "input": {
              "repositoryName": "my-premium-repository",
              "repositoryType": "PREMIUM",
              "imageId": {
                "imageDigest": "sha256:f5c12bd3e4b8b1a2a3a5d5d0e6c4b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d7c6"
              },
              "status": "DEPRECATED",
              "deprecationPeriodDays": 90
            },
            "output": {
              "repositoryName": "my-premium-repository",
              "repositoryType": "PREMIUM",
              "imageId": {
                "imageDigest": "sha256:f5c12bd3e4b8b1a2a3a5d5d0e6c4b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d7c6"
              },
              "status": "DEPRECATED",
              "scheduledDeletionAt": "2027-02-01T17:42:10Z"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr-public/service/2020-10-30/ecr-public-2020-10-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: the model description of the operation `SetImageStatus` says "Sets the status of an image in a premium repository to ACTIVE or DEPRECATED. When you deprecate an image, Amazon ECR deletes it after the deprecation period ends. You can't use this operation while the repository is in the DRAFT state." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: input members of the operation `SetImageStatus`: the model description of `status` says "DEPRECATED: Schedules the image for deletion after the deprecation period." and "If the image is part of a manifest list, Amazon ECR requires that a manifest list is deleted before the images that it references. To deprecate an image that a manifest list references, deprecate the manifest list first, with a scheduled deletion time before the image's. You can't set a manifest list to ACTIVE while it references deprecated images. Requests that break these rules fail with ValidationException." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `SetImageStatus`: the model description of `status` says "DEPRECATED: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted."; the model description of `scheduledDeletionAt` says "The date and time that the deprecated image is scheduled for deletion. This is the time of the SetImageStatus request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is DEPRECATED." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr-public.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ecr-public/2020-10-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 18 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr-public/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
