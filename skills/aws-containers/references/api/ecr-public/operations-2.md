---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr-public/service/2020-10-30/ecr-public-2020-10-30.json
---

# Amazon Elastic Container Registry Public operations (ecr-public) (part 2/2)

## Signature / Usage

Operations of `ecr-public` (sdkId `ECR PUBLIC`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `SetPremiumRepositoryPolicy`

- Applies a repository policy to the specified premium repository to control access permissions. For more information, see [Amazon ECR repository policies](https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-policies.html) in the Amazon Elastic Container Registry Public User Guide.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.SetPremiumRepositoryPolicy`
- CLI: `aws ecr-public set-premium-repository-policy`
- boto3: `set_premium_repository_policy` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference

Request (`SetPremiumRepositoryPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the premium repository to receive the policy. |
| `policyText` | string | yes | length 0..10240 | The JSON repository policy text to apply to the premium repository. For more information, see [Amazon ECR repository policies](https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-policies.html) in the Amazon Elastic Container Registry Public User Guide. |
| `force` | boolean | no | model default `false` | If the policy that you want to set on a premium repository policy would prevent you from setting another policy in the future, you must force the `SetPremiumRepositoryPolicy` operation. This prevents accidental premium repository lockouts. |

Response (`SetPremiumRepositoryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The premium repository name that's associated with the request. |
| `policyText` | string | length 0..10240 | The JSON repository policy text that's applied to the premium repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `SetPremiumRepositoryPolicy`, lines 6535-6547 of the model file, verbatim): To set the policy of a premium repository

```json
          {
            "title": "To set the policy of a premium repository",
            "documentation": "This example sets a repository policy on the premium repository my-premium-repository.",
            "input": {
              "repositoryName": "my-premium-repository",
              "policyText": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"AllowDescribe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:role/ExampleRole\"},\"Action\":[\"ecr-public:DescribePremiumRepositories\"]}]}"
            },
            "output": {
              "registryId": "123456789012",
              "repositoryName": "my-premium-repository",
              "policyText": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"AllowDescribe\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:role/ExampleRole\"},\"Action\":[\"ecr-public:DescribePremiumRepositories\"]}]}"
            }
          }
```

### `SetRepositoryPolicy`

- Applies a repository policy to the specified public repository to control access permissions. For more information, see [Amazon ECR repository policies](https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-policies.html) in the Amazon Elastic Container Registry Public User Guide.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.SetRepositoryPolicy`
- CLI: `aws ecr-public set-repository-policy`
- boto3: `set_repository_policy` (client `ecr-public`)
- IAM actions: `ecr-public:SetRepositoryPolicy`

Request (`SetRepositoryPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the registry that contains the repository. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to receive the policy. |
| `policyText` | string | yes | length 0..10240 | The JSON repository policy text to apply to the repository. For more information, see [Amazon ECR repository policies](https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-policies.html) in the Amazon Elastic Container Registry Public User Guide. |
| `force` | boolean | no | model default `false` | If the policy that you want to set on a repository policy would prevent you from setting another policy in the future, you must force the `SetRepositoryPolicy` operation. This prevents accidental repository lockouts. |

Response (`SetRepositoryPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name that's associated with the request. |
| `policyText` | string | length 0..10240 | The JSON repository policy text that's applied to the repository. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `SetRepositoryState`

- Sets the state of a premium repository. Use the state to control whether the repository is shown in the Amazon ECR Public Gallery. A premium repository is listed in the Amazon ECR Public Gallery when it's `AVAILABLE` and at least one of its Amazon Web Services Marketplace products is public.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.SetRepositoryState`
- CLI: `aws ecr-public set-repository-state`
- boto3: `set_repository_state` (client `ecr-public`)
- IAM actions: not listed in the Service Authorization Reference

Request (`SetRepositoryStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that's associated with the public registry that contains the repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository to set the state for. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | yes |  | The type of the repository. Currently, you can set the state only for a `PREMIUM` repository. `FREE` isn't supported, and the request fails with `InvalidParameterException`. |
| `state` | [RepositoryState](shapes-1.md#repositorystate) | yes |  | The state to set on the repository. Valid values:<br>- `AVAILABLE`: Entitled buyers can pull from the repository, and it's listed in the Amazon ECR Public Gallery when at least one of its Amazon Web Services Marketplace products is public.<br>- `HIDDEN`: The repository isn't listed in the Amazon ECR Public Gallery. Buyers with an active entitlement can still pull from it.<br>A repository can move from `DRAFT` to `AVAILABLE`, and between `AVAILABLE` and `HIDDEN`. It can't return to `DRAFT`. Other changes fail with `InvalidParameterException`. If you specify the current state, the request succeeds and nothing changes. |

Response (`SetRepositoryStateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name that's associated with the request. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) |  | The type of the repository. |
| `state` | [RepositoryState](shapes-1.md#repositorystate) |  | The state of the repository after the update. Valid values:<br>- `AVAILABLE`: Entitled buyers can pull from the repository, and it's listed in the Amazon ECR Public Gallery when at least one of its Amazon Web Services Marketplace products is public.<br>- `HIDDEN`: The repository isn't listed in the Amazon ECR Public Gallery. Buyers with an active entitlement can still pull from it. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

Example from the model (`smithy.api#examples` of `SetRepositoryState`, lines 6727-6741 of the model file, verbatim): To make a premium repository available

```json
          {
            "title": "To make a premium repository available",
            "documentation": "This example moves the premium repository my-premium-repository from the DRAFT state to the AVAILABLE state.",
            "input": {
              "repositoryName": "my-premium-repository",
              "repositoryType": "PREMIUM",
              "state": "AVAILABLE"
            },
            "output": {
              "registryId": "123456789012",
              "repositoryName": "my-premium-repository",
              "repositoryType": "PREMIUM",
              "state": "AVAILABLE"
            }
          }
```

### `TagResource`

- Associates the specified tags to a resource with the specified `resourceArn`. If existing tags on a resource aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags associated with that resource are also deleted.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.TagResource`
- CLI: `aws ecr-public tag-resource`
- boto3: `tag_resource` (client `ecr-public`)
- IAM actions: `ecr-public:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the resource to add tags to. Currently, the supported resource is an Amazon ECR Public repository. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `UntagResource`

- Deletes specified tags from a resource.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.UntagResource`
- CLI: `aws ecr-public untag-resource`
- boto3: `untag_resource` (client `ecr-public`)
- IAM actions: `ecr-public:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the resource to delete tags from. Currently, the supported resource is an Amazon ECR Public repository. |
| `tagKeys` | list<string> | yes | length 0..200 | The keys of the tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception)

### `UploadLayerPart`

- Uploads an image layer part to Amazon ECR.<br>When an image is pushed, each new image layer is uploaded in parts. The maximum size of each image layer part can be 20971520 bytes (about 20MB). The UploadLayerPart API is called once for each new image layer part.<br>Note:<br>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the `docker` CLI to pull, tag, and push images.
- HTTP: `POST /` with `X-Amz-Target: SpencerFrontendService.UploadLayerPart`
- CLI: `aws ecr-public upload-layer-part`
- boto3: `upload_layer_part` (client `ecr-public`)
- IAM actions: `ecr-public:UploadLayerPart`

Request (`UploadLayerPartRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryId` | string | no | length 2..50 | The Amazon Web Services account ID, or registry alias, that's associated with the registry that you're uploading layer parts to. If you do not specify a registry, the default public registry is assumed. |
| `repositoryName` | string | yes | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The name of the repository that you're uploading layer parts to. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) | no |  | The type of the repository. If you don't specify a type, Amazon ECR uses `FREE`. Valid values:<br>- `FREE`: A free repository.<br>- `PREMIUM`: A premium repository that holds paid content. |
| `uploadId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID from a previous `InitiateLayerUpload` operation to associate with the layer part upload. |
| `partFirstByte` | long | yes | range 0.. | The position of the first byte of the layer part witin the overall image layer. |
| `partLastByte` | long | yes | range 0.. | The position of the last byte of the layer part within the overall image layer. |
| `layerPartBlob` | blob | yes | length 0..20971520 | The base64-encoded layer part payload. |

Response (`UploadLayerPartResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryId` | string | pattern `^[0-9]{12}$` | The registry ID that's associated with the request. |
| `repositoryName` | string | length 2..205; pattern `^[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*$` | The repository name that's associated with the request. |
| `repositoryType` | [RepositoryType](shapes-1.md#repositorytype) |  | The type of the repository. |
| `uploadId` | string | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The upload ID that's associated with the request. |
| `lastByteReceived` | long | range 0.. | The integer value of the last byte that's received in the request. |

Errors: [`InvalidLayerPartException`](shapes-1.md#invalidlayerpartexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RegistryNotFoundException`](shapes-1.md#registrynotfoundexception), [`RepositoryNotFoundException`](shapes-1.md#repositorynotfoundexception), [`ServerException`](shapes-1.md#serverexception), [`UnsupportedCommandException`](shapes-1.md#unsupportedcommandexception), [`UploadNotFoundException`](shapes-1.md#uploadnotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr-public/service/2020-10-30/ecr-public-2020-10-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr-public.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ecr-public/2020-10-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 18 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr-public/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
