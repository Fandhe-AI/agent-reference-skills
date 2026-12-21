---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json
---

# EC2 Image Builder operations (imagebuilder) (part 2/4)

## Signature / Usage

Operations of `imagebuilder` (sdkId `imagebuilder`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetComponent`

- Retrieves a component object.
- HTTP: `GET /GetComponent` (success 200)
- CLI: `aws imagebuilder get-component`
- boto3: `get_component` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetComponent`

Request (`GetComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `componentBuildVersionArn` | string | query `componentBuildVersionArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/(?:(?:([0-9]+\|x)\.([0-9]+\|x)\.([0-9]+\|x))\|(?:[0-9]+\.[0-9]+\.[0-9]+/[0-9]+))$` | The Amazon Resource Name (ARN) of the component that you want to get. You can specify a build version ARN, or a component version ARN. The version can use the `x` wildcard in trailing positions, for example `1.0.x` or `1.x.x`. Version ARNs resolve to the latest available matching component build version. |

Response (`GetComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `component` | [Component](shapes-1.md#component) | body |  | The component object specified in the request. |
| `latestVersionReferences` | [LatestVersionReferences](shapes-1.md#latestversionreferences) | body |  | A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetComponent`, lines 5145-5176 of the model file, verbatim): Get the details of a component build version

```json
          {
            "title": "Get the details of a component build version",
            "documentation": "The following example retrieves a component build version. The data field in the response contains the YAML document that defines the component.",
            "input": {
              "componentBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/1"
            },
            "output": {
              "requestId": "f5401098-035f-4be2-9eee-784c388ed04b",
              "component": {
                "arn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/1",
                "name": "my-example-component",
                "version": "1.0.0",
                "description": "Installs the latest version of my application",
                "changeDescription": "Initial version",
                "type": "BUILD",
                "platform": "Linux",
                "state": {
                  "status": "ACTIVE"
                },
                "owner": "111122223333",
                "data": "name: InstallMyApp\ndescription: Installs my application\nschemaVersion: 1.0\nphases:\n  - name: build\n    steps:\n      - name: InstallApp\n        action: ExecuteBash\n        inputs:\n          commands:\n            - sudo yum -y install my-app\n",
                "encrypted": true,
                "dateCreated": "2026-09-09T18:31:30.404Z"
              },
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0"
              }
            }
          }
```

### `GetComponentPolicy`

- Retrieves a component policy.
- HTTP: `GET /GetComponentPolicy` (success 200)
- CLI: `aws imagebuilder get-component-policy`
- boto3: `get_component_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetComponentPolicy`

Request (`GetComponentPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `componentArn` | string | query `componentArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the component whose policy you want to retrieve. |

Response (`GetComponentPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `policy` | string | body | length 1..30000 | The component policy. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetComponentPolicy`, lines 5216-5226 of the model file, verbatim): Get the resource policy for a component

```json
          {
            "title": "Get the resource policy for a component",
            "documentation": "The following example retrieves the resource policy that's applied to a component that the owner shared with another account.",
            "input": {
              "componentArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1"
            },
            "output": {
              "requestId": "cb458998-6e6f-442a-9325-78c730b80895",
              "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetComponent\", \"imagebuilder:ListComponents\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1\"]}]}"
            }
          }
```

### `GetContainerRecipe`

- Retrieves a container recipe.
- HTTP: `GET /GetContainerRecipe` (success 200)
- CLI: `aws imagebuilder get-container-recipe`
- boto3: `get_container_recipe` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetContainerRecipe`

Request (`GetContainerRecipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `containerRecipeArn` | string | query `containerRecipeArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):container-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the container recipe to retrieve. |

Response (`GetContainerRecipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `containerRecipe` | [ContainerRecipe](shapes-2.md#containerrecipe) | body |  | The container recipe object that is returned. |
| `latestVersionReferences` | [LatestVersionReferences](shapes-1.md#latestversionreferences) | body |  | A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetContainerRecipe`, lines 5344-5381 of the model file, verbatim): Get the details of a container recipe

```json
          {
            "title": "Get the details of a container recipe",
            "documentation": "The following example retrieves the details of the specified container recipe.",
            "input": {
              "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.0.0"
            },
            "output": {
              "requestId": "15b03ca7-050f-46d4-945e-00232cff6b19",
              "containerRecipe": {
                "arn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.0.0",
                "containerType": "DOCKER",
                "name": "my-example-container-recipe",
                "description": "A container recipe that installs my application on Amazon Linux",
                "platform": "Linux",
                "owner": "111122223333",
                "version": "1.0.0",
                "components": [
                  {
                    "componentArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-container-component/1.0.0/1"
                  }
                ],
                "dockerfileTemplateData": "FROM {{{ imagebuilder:parentImage }}}\n{{{ imagebuilder:environments }}}\n{{{ imagebuilder:components }}}\n",
                "encrypted": true,
                "parentImage": "amazonlinux:latest",
                "dateCreated": "2026-09-09T19:32:53.983Z",
                "targetRepository": {
                  "service": "ECR",
                  "repositoryName": "my-example-container-repo"
                }
              },
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.0.0"
              }
            }
          }
```

### `GetContainerRecipePolicy`

- Retrieves the policy for a container recipe.
- HTTP: `GET /GetContainerRecipePolicy` (success 200)
- CLI: `aws imagebuilder get-container-recipe-policy`
- boto3: `get_container_recipe_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetContainerRecipePolicy`

Request (`GetContainerRecipePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `containerRecipeArn` | string | query `containerRecipeArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):container-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the container recipe for the policy being requested. |

Response (`GetContainerRecipePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `policy` | string | body | length 1..30000 | The resource policy for the container recipe, as a JSON policy document. If no policy has been applied, the response contains an empty JSON object (`{}`). |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetContainerRecipePolicy`, lines 5421-5431 of the model file, verbatim): Get the policy attached to a container recipe

```json
          {
            "title": "Get the policy attached to a container recipe",
            "documentation": "The following example retrieves the resource policy for a container recipe that you shared with another AWS account. The policy property contains the resource-based policy document as a JSON-encoded string.",
            "input": {
              "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0"
            },
            "output": {
              "requestId": "1b8334a0-5ae7-4c3c-8092-5d589dab7a2b",
              "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Sid\": \"AllowSharedAccountContainerRecipeAccess\", \"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetContainerRecipe\", \"imagebuilder:ListContainerRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0\"}]}"
            }
          }
```

### `GetDistributionConfiguration`

- Retrieves a distribution configuration.
- HTTP: `GET /GetDistributionConfiguration` (success 200)
- CLI: `aws imagebuilder get-distribution-configuration`
- boto3: `get_distribution_configuration` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetDistributionConfiguration`

Request (`GetDistributionConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `distributionConfigurationArn` | string | query `distributionConfigurationArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):distribution-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the distribution configuration that you want to retrieve. |

Response (`GetDistributionConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `distributionConfiguration` | [DistributionConfiguration](shapes-2.md#distributionconfiguration) | body |  | The distribution configuration object. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetDistributionConfiguration`, lines 5549-5579 of the model file, verbatim): Get the details of a distribution configuration

```json
          {
            "title": "Get the details of a distribution configuration",
            "documentation": "The following example retrieves a distribution configuration that distributes the output AMI to two Regions.",
            "input": {
              "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution"
            },
            "output": {
              "requestId": "2d0a8dc0-99d5-4d7a-af7a-d1aeafd71c2e",
              "distributionConfiguration": {
                "arn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution",
                "name": "my-example-distribution",
                "description": "Copies the output AMI to a second Region",
                "distributions": [
                  {
                    "region": "us-west-2",
                    "amiDistributionConfiguration": {
                      "name": "my-example-image-{{ imagebuilder:buildDate }}"
                    }
                  },
                  {
                    "region": "us-east-1",
                    "amiDistributionConfiguration": {
                      "name": "my-example-image-{{ imagebuilder:buildDate }}"
                    }
                  }
                ],
                "dateCreated": "2026-09-09T19:37:37.231Z",
                "timeoutMinutes": 720
              }
            }
          }
```

### `GetImage`

- Retrieves an image.
- HTTP: `GET /GetImage` (success 200)
- CLI: `aws imagebuilder get-image`
- boto3: `get_image` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetImage`

Request (`GetImageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageBuildVersionArn` | string | query `imageBuildVersionArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/(?:(?:([0-9]+\|x)\.([0-9]+\|x)\.([0-9]+\|x))\|(?:[0-9]+\.[0-9]+\.[0-9]+/[0-9]+))$` | The Amazon Resource Name (ARN) of the image that you want to get. You can specify a full build version ARN, or a version ARN with or without wildcards (`x.x.x`, `1.x.x`, or `1.0.x`). A version or wildcard ARN resolves to the latest matching build version that has reached `AVAILABLE` status. Builds that were later deprecated, disabled, or deleted don't resolve. To get an image in any other state, such as a failed or in-progress build, specify the full build version ARN. |

Response (`GetImageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `image` | [Image](shapes-2.md#image) | body |  | The image object. |
| `latestVersionReferences` | [LatestVersionReferences](shapes-1.md#latestversionreferences) | body |  | A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetImage`, lines 5655-5677 of the model file, verbatim): Check the status of an image build

```json
          {
            "title": "Check the status of an image build",
            "documentation": "The following example retrieves an image build version to check its status while the build is running. The response is shortened to show a subset of the fields that Image Builder returns.",
            "input": {
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            },
            "output": {
              "requestId": "4be892f0-e1d1-47f9-8bc1-d08ec5dec640",
              "image": {
                "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
                "type": "AMI",
                "name": "my-example-recipe",
                "version": "1.0.0/1",
                "platform": "Linux",
                "enhancedImageMetadataEnabled": true,
                "state": {
                  "status": "BUILDING"
                },
                "sourcePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
                "dateCreated": "2026-09-03T05:44:21.121Z"
              }
            }
          }
```

### `GetImagePipeline`

- Retrieves an image pipeline.
- HTTP: `GET /GetImagePipeline` (success 200)
- CLI: `aws imagebuilder get-image-pipeline`
- boto3: `get_image_pipeline` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetImagePipeline`

Request (`GetImagePipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imagePipelineArn` | string | query `imagePipelineArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-pipeline/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the image pipeline that you want to retrieve. |

Response (`GetImagePipelineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imagePipeline` | [ImagePipeline](shapes-2.md#imagepipeline) | body |  | The image pipeline object. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetImagePipeline`, lines 5755-5784 of the model file, verbatim): Get the details of an image pipeline

```json
          {
            "title": "Get the details of an image pipeline",
            "documentation": "The following example retrieves an image pipeline that builds a new image every Sunday, including the image tests configuration and schedule start condition defaults that Image Builder applied at creation.",
            "input": {
              "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
            },
            "output": {
              "requestId": "b7e58d62-36dc-43a5-87ff-546e04cdabf1",
              "imagePipeline": {
                "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
                "name": "my-example-pipeline",
                "description": "Builds an Amazon Linux 2023 image every Sunday",
                "platform": "Linux",
                "enhancedImageMetadataEnabled": true,
                "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
                "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
                "imageTestsConfiguration": {
                  "imageTestsEnabled": true,
                  "timeoutMinutes": 720
                },
                "schedule": {
                  "scheduleExpression": "cron(0 0 ? * SUN *)",
                  "pipelineExecutionStartCondition": "EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE"
                },
                "status": "ENABLED",
                "dateCreated": "2026-09-09T19:38:26.574Z",
                "dateUpdated": "2026-09-09T19:38:26.574Z"
              }
            }
          }
```

### `GetImagePolicy`

- Retrieves an image policy.
- HTTP: `GET /GetImagePolicy` (success 200)
- CLI: `aws imagebuilder get-image-policy`
- boto3: `get_image_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetImagePolicy`

Request (`GetImagePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageArn` | string | query `imageArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image whose policy you want to retrieve. |

Response (`GetImagePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `policy` | string | body | length 1..30000 | The resource policy for the image, as a JSON policy document. If the image has no policy applied, the response contains an empty JSON object (`{}`). |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetImagePolicy`, lines 5860-5870 of the model file, verbatim): Retrieve the resource policy for an image

```json
          {
            "title": "Retrieve the resource policy for an image",
            "documentation": "The following example retrieves the resource policy for an image build version that was shared with account 444455556666.",
            "input": {
              "imageArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            },
            "output": {
              "requestId": "bc0c8348-c0d9-452a-af20-2640430df585",
              "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImage\", \"imagebuilder:ListImages\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1\"]}]}"
            }
          }
```

### `GetImageRecipe`

- Retrieves an image recipe.
- HTTP: `GET /GetImageRecipe` (success 200)
- CLI: `aws imagebuilder get-image-recipe`
- boto3: `get_image_recipe` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetImageRecipe`

Request (`GetImageRecipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageRecipeArn` | string | query `imageRecipeArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the image recipe that you want to retrieve. You can use the `x` wildcard in trailing version positions to retrieve the latest matching version, for example `x.x.x` or `1.x.x`. |

Response (`GetImageRecipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imageRecipe` | [ImageRecipe](shapes-2.md#imagerecipe) | body |  | The image recipe object. |
| `latestVersionReferences` | [LatestVersionReferences](shapes-1.md#latestversionreferences) | body |  | A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetImageRecipe`, lines 5946-5977 of the model file, verbatim): Get the details of an image recipe

```json
          {
            "title": "Get the details of an image recipe",
            "documentation": "The following example retrieves the full definition of an image recipe, including the components it applies and the base image it builds on.",
            "input": {
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-app-recipe/1.0.0"
            },
            "output": {
              "requestId": "adb3ff9a-df84-4b4e-8ecf-11d38281ead7",
              "imageRecipe": {
                "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-app-recipe/1.0.0",
                "name": "my-example-app-recipe",
                "description": "An image recipe that installs my application on Amazon Linux 2023",
                "platform": "Linux",
                "owner": "111122223333",
                "version": "1.0.0",
                "components": [
                  {
                    "componentArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-app/1.0.0/1"
                  }
                ],
                "parentImage": "arn:aws:imagebuilder:us-west-2:aws:image/amazon-linux-2023-x86/x.x.x",
                "dateCreated": "2026-09-09T19:30:21.183Z",
                "workingDirectory": "/tmp"
              },
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-app-recipe/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-app-recipe/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-app-recipe/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-app-recipe/1.0.0"
              }
            }
          }
```

### `GetImageRecipePolicy`

- Retrieves an image recipe policy.
- HTTP: `GET /GetImageRecipePolicy` (success 200)
- CLI: `aws imagebuilder get-image-recipe-policy`
- boto3: `get_image_recipe_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetImageRecipePolicy`

Request (`GetImageRecipePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageRecipeArn` | string | query `imageRecipeArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the image recipe whose policy you want to retrieve. |

Response (`GetImageRecipePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `policy` | string | body | length 1..30000 | The resource policy for the image recipe, as a JSON policy document. If no policy has been applied, the response contains an empty JSON object (`{}`). |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetImageRecipePolicy`, lines 6017-6027 of the model file, verbatim): Get the resource policy for an image recipe

```json
          {
            "title": "Get the resource policy for an image recipe",
            "documentation": "The following example retrieves the resource policy that's applied to the specified image recipe.",
            "input": {
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0"
            },
            "output": {
              "requestId": "0cf42efc-4b2c-4ba3-b6e3-542a796fffaf",
              "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImageRecipe\", \"imagebuilder:ListImageRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0\"}]}"
            }
          }
```

### `GetInfrastructureConfiguration`

- Retrieves an infrastructure configuration.
- HTTP: `GET /GetInfrastructureConfiguration` (success 200)
- CLI: `aws imagebuilder get-infrastructure-configuration`
- boto3: `get_infrastructure_configuration` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetInfrastructureConfiguration`

Request (`GetInfrastructureConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `infrastructureConfigurationArn` | string | query `infrastructureConfigurationArn` | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):infrastructure-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the infrastructure configuration that you want to retrieve. |

Response (`GetInfrastructureConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `infrastructureConfiguration` | [InfrastructureConfiguration](shapes-2.md#infrastructureconfiguration) | body |  | The infrastructure configuration object. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetInfrastructureConfiguration`, lines 6187-6218 of the model file, verbatim): Get the details of an infrastructure configuration

```json
          {
            "title": "Get the details of an infrastructure configuration",
            "documentation": "The following example retrieves an infrastructure configuration that specifies the instance types, instance profile, and instance metadata options that Image Builder uses for build and test instances.",
            "input": {
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure-configuration"
            },
            "output": {
              "requestId": "7ba25cd0-0735-4f44-bc67-2f231e96503f",
              "infrastructureConfiguration": {
                "arn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure-configuration",
                "name": "my-example-infrastructure-configuration",
                "description": "Infrastructure configuration for my application image builds",
                "instanceTypes": [
                  "m5.large",
                  "m5.xlarge"
                ],
                "instanceProfileName": "EC2InstanceProfileForImageBuilder",
                "terminateInstanceOnFailure": true,
                "dateCreated": "2026-09-09T19:36:48.933Z",
                "resourceTags": {
                  "CostCenter": "12345"
                },
                "instanceMetadataOptions": {
                  "httpTokens": "required",
                  "httpPutResponseHopLimit": 2
                },
                "tags": {
                  "Environment": "test"
                }
              }
            }
          }
```

### `GetLifecycleExecution`

- Retrieves runtime information for a lifecycle execution – a single run of lifecycle actions that a lifecycle policy or a StartResourceStateUpdate request started.
- HTTP: `GET /GetLifecycleExecution` (success 200)
- CLI: `aws imagebuilder get-lifecycle-execution`
- boto3: `get_lifecycle_execution` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetLifecycleExecution`

Request (`GetLifecycleExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `lifecycleExecutionId` | string | query `lifecycleExecutionId` | yes | pattern `^lce-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier for a runtime instance of the lifecycle policy. |

Response (`GetLifecycleExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lifecycleExecution` | [LifecycleExecution](shapes-1.md#lifecycleexecution) | body |  | Runtime details for the specified runtime instance of the lifecycle policy. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetLifecycleExecution`, lines 6296-6314 of the model file, verbatim): Get the details of a lifecycle execution

```json
          {
            "title": "Get the details of a lifecycle execution",
            "documentation": "The following example retrieves the runtime status of the specified lifecycle execution. If the execution was started by StartResourceStateUpdate rather than a lifecycle policy run, the response doesn't include the lifecyclePolicyArn field.",
            "input": {
              "lifecycleExecutionId": "lce-401aefc3-a829-46f6-8fc2-91497988a503"
            },
            "output": {
              "lifecycleExecution": {
                "lifecycleExecutionId": "lce-401aefc3-a829-46f6-8fc2-91497988a503",
                "resourcesImpactedSummary": {
                  "hasImpactedResources": false
                },
                "state": {
                  "status": "IN_PROGRESS"
                },
                "startTime": "2026-09-09T21:42:29Z"
              }
            }
          }
```

### `GetLifecyclePolicy`

- Retrieves details for the specified image lifecycle policy.
- HTTP: `GET /GetLifecyclePolicy` (success 200)
- CLI: `aws imagebuilder get-lifecycle-policy`
- boto3: `get_lifecycle_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetLifecyclePolicy`

Request (`GetLifecyclePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `lifecyclePolicyArn` | string | query `lifecyclePolicyArn` | yes | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws):lifecycle-policy/[a-z0-9-_]+$` | Specifies the Amazon Resource Name (ARN) of the image lifecycle policy resource to get. |

Response (`GetLifecyclePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lifecyclePolicy` | [LifecyclePolicy](shapes-1.md#lifecyclepolicy) | body |  | The details of the lifecycle policy that the request retrieved. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetLifecyclePolicy`, lines 6384-6423 of the model file, verbatim): Get the details of a lifecycle policy

```json
          {
            "title": "Get the details of a lifecycle policy",
            "documentation": "The following example retrieves the full definition of the specified lifecycle policy.",
            "input": {
              "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-lifecycle-policy"
            },
            "output": {
              "lifecyclePolicy": {
                "arn": "arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-lifecycle-policy",
                "name": "my-example-lifecycle-policy",
                "description": "Deletes AMIs and snapshots for builds older than six months, keeping at least the five most recent",
                "status": "ENABLED",
                "executionRole": "arn:aws:iam::111122223333:role/my-example-lifecycle-role",
                "resourceType": "AMI_IMAGE",
                "policyDetails": [
                  {
                    "action": {
                      "type": "DELETE",
                      "includeResources": {
                        "amis": true,
                        "snapshots": true
                      }
                    },
                    "filter": {
                      "type": "AGE",
                      "value": 6,
                      "unit": "MONTHS",
                      "retainAtLeast": 5
                    }
                  }
                ],
                "resourceSelection": {
                  "tagMap": {
                    "Environment": "my-example-environment"
                  }
                },
                "dateCreated": "2026-09-09T19:34:38Z"
              }
            }
          }
```

### `GetMarketplaceResource`

- Verifies the subscription and performs resource dependency checks on the requested Amazon Web Services Marketplace resource. The caller must be entitled to the resource. For Amazon Web Services Marketplace components, the response contains fields to download the components and their artifacts.
- HTTP: `POST /GetMarketplaceResource` (success 200)
- CLI: `aws imagebuilder get-marketplace-resource`
- boto3: `get_marketplace_resource` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetMarketplaceResource`

Request (`GetMarketplaceResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceType` | [MarketplaceResourceType](shapes-1.md#marketplaceresourcetype) | body | yes |  | Specifies which type of Amazon Web Services Marketplace resource Image Builder retrieves. |
| `resourceArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) that uniquely identifies an Amazon Web Services Marketplace resource. |
| `resourceLocation` | string | body | no | length 0..1024; pattern `^s3://[^/]+/.+[^/]$` | The Amazon S3 location of the component artifact to retrieve, in `s3://bucket/key` form. |

Response (`GetMarketplaceResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) for the Amazon Web Services Marketplace resource that was requested. |
| `url` | string | body | length 1..1024 | A time-limited presigned URL for downloading the component artifact from Amazon S3. |
| `data` | string | body | length 1..1024 | Returns obfuscated data that contains the YAML content of the component. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetWorkflow`

- Retrieves a workflow resource object.
- HTTP: `GET /GetWorkflow` (success 200)
- CLI: `aws imagebuilder get-workflow`
- boto3: `get_workflow` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetWorkflow`

Request (`GetWorkflowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowBuildVersionArn` | string | query `workflowBuildVersionArn` | yes | pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/(?:(?:([0-9]+\|x)\.([0-9]+\|x)\.([0-9]+\|x))\|(?:[0-9]+\.[0-9]+\.[0-9]+/[0-9]+))$` | The Amazon Resource Name (ARN) of the workflow resource that you want to get. You can specify a build version ARN, or a version ARN with or without wildcards (`x`) in its version segments. Image Builder resolves version and wildcard ARNs to the most recent matching build version. |

Response (`GetWorkflowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workflow` | [Workflow](shapes-2.md#workflow) | body |  | The workflow resource specified in the request. |
| `latestVersionReferences` | [LatestVersionReferences](shapes-1.md#latestversionreferences) | body |  | A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetWorkflow`, lines 6584-6618 of the model file, verbatim): Get the details of a workflow build version

```json
          {
            "title": "Get the details of a workflow build version",
            "documentation": "The following example retrieves a workflow build version. The response includes the YAML workflow document in the data field and the parameters that Image Builder extracted from it when the workflow was created.",
            "input": {
              "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0/1"
            },
            "output": {
              "workflow": {
                "arn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0/1",
                "name": "my-example-workflow",
                "version": "1.0.0",
                "description": "Builds an AMI, and then waits for an external action before the workflow completes",
                "changeDescription": "Initial version",
                "type": "BUILD",
                "owner": "111122223333",
                "data": "name: my-example-workflow\ndescription: Workflow to build an AMI, then wait for an external action before it completes\nschemaVersion: 1.0\n\nparameters:\n  - name: waitForActionAtEnd\n    type: boolean\n    default: true\n\nsteps:\n  - name: LaunchBuildInstance\n    action: LaunchInstance\n    onFailure: Abort\n    inputs:\n      waitFor: \"ssmAgent\"\n\n  - name: ApplyBuildComponents\n    action: ExecuteComponents\n    onFailure: Abort\n    inputs:\n      instanceId.$: \"$.stepOutputs.LaunchBuildInstance.instanceId\"\n\n  - name: CreateOutputAMI\n    action: CreateImage\n    onFailure: Abort\n    inputs:\n      instanceId.$: \"$.stepOutputs.LaunchBuildInstance.instanceId\"\n\n  - name: TerminateBuildInstance\n    action: TerminateInstance\n    onFailure: Continue\n    inputs:\n      instanceId.$: \"$.stepOutputs.LaunchBuildInstance.instanceId\"\n\n  - name: WaitForActionAtEnd\n    action: WaitForAction\n    if:\n      booleanEquals: true\n      value: \"$.parameters.waitForActionAtEnd\"\n",
                "dateCreated": "2026-09-09T19:55:55.731Z",
                "parameters": [
                  {
                    "name": "waitForActionAtEnd",
                    "type": "boolean",
                    "defaultValue": [
                      "true"
                    ]
                  }
                ]
              },
              "latestVersionReferences": {
                "latestVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/x.x.x",
                "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.x.x",
                "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.x",
                "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0"
              }
            }
          }
```

### `GetWorkflowExecution`

- Retrieves runtime information for a specific runtime instance of the workflow.
- HTTP: `GET /GetWorkflowExecution` (success 200)
- CLI: `aws imagebuilder get-workflow-execution`
- boto3: `get_workflow_execution` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetWorkflowExecution`

Request (`GetWorkflowExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workflowExecutionId` | string | query `workflowExecutionId` | yes | pattern `^wf-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Use the unique identifier for a runtime instance of the workflow to get runtime details. |

Response (`GetWorkflowExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `workflowBuildVersionArn` | string | body | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the build version for the Image Builder workflow resource that defines the specified runtime instance of the workflow. |
| `workflowExecutionId` | string | body | pattern `^wf-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image build version that owns the specified runtime instance of the workflow. |
| `type` | [WorkflowType](shapes-2.md#workflowtype) | body |  | The type of workflow that Image Builder ran for the specified runtime instance of the workflow. |
| `status` | [WorkflowExecutionStatus](shapes-2.md#workflowexecutionstatus) | body |  | The current runtime status for the specified runtime instance of the workflow. `COMPLETED`, `FAILED`, `ROLLBACK_COMPLETED`, `CANCELLED`, and `SKIPPED` are terminal states. |
| `message` | string | body | length 0..500 | The output message from the specified runtime instance of the workflow, if applicable. |
| `totalStepCount` | integer | body | model default `0` | The total number of steps that the workflow document defines for this runtime instance of the workflow. Image Builder sets this count before any steps run. The sum of succeeded, skipped, and failed steps only reaches this total if every step finishes in one of those states. |
| `totalStepsSucceeded` | integer | body | model default `0` | A runtime count for the number of steps that ran successfully in the specified runtime instance of the workflow. |
| `totalStepsFailed` | integer | body | model default `0` | A runtime count for the number of steps that failed in the specified runtime instance of the workflow. |
| `totalStepsSkipped` | integer | body | model default `0` | A runtime count for the number of steps that were skipped in the specified runtime instance of the workflow. |
| `startTime` | string | body |  | The timestamp when the specified runtime instance of the workflow started. |
| `endTime` | string | body |  | The timestamp when the specified runtime instance of the workflow finished. |
| `parallelGroup` | string | body | length 1..100; pattern `^[A-Za-z0-9][A-Za-z0-9-_+#]{0,99}$` | The name of the parallel group that this runtime instance of the workflow ran in, if configured. Parallel groups apply only to test workflows. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetWorkflowExecution`, lines 6658-6678 of the model file, verbatim): Get the runtime details for a workflow execution

```json
          {
            "title": "Get the runtime details for a workflow execution",
            "documentation": "The following example retrieves runtime status and step counts for the build workflow that ran for an image build version, using the workflow execution ID returned by ListWorkflowExecutions.",
            "input": {
              "workflowExecutionId": "wf-165b1cb6-3a62-4618-a021-94ddcbe32908"
            },
            "output": {
              "requestId": "cd69c813-51c3-4261-8e59-382a1af96f73",
              "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:aws:workflow/build/build-image/1.0.3/1",
              "workflowExecutionId": "wf-165b1cb6-3a62-4618-a021-94ddcbe32908",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
              "type": "BUILD",
              "status": "COMPLETED",
              "totalStepCount": 7,
              "totalStepsSucceeded": 5,
              "totalStepsFailed": 0,
              "totalStepsSkipped": 2,
              "startTime": "2026-09-09T19:12:23.175Z",
              "endTime": "2026-09-09T19:19:06.158Z"
            }
          }
```

### `GetWorkflowStepExecution`

- Retrieves runtime information for a specific runtime instance of the workflow step.
- HTTP: `GET /GetWorkflowStepExecution` (success 200)
- CLI: `aws imagebuilder get-workflow-step-execution`
- boto3: `get_workflow_step_execution` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetWorkflowStepExecution`

Request (`GetWorkflowStepExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `stepExecutionId` | string | query `stepExecutionId` | yes | pattern `^step-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier for the runtime instance of the workflow step that you want to get runtime details for. To get the identifiers for the steps that ran in a workflow, call ListWorkflowStepExecutions. |

Response (`GetWorkflowStepExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `stepExecutionId` | string | body | pattern `^step-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier for the runtime instance of the workflow step that you specified in the request. |
| `workflowBuildVersionArn` | string | body | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the build version for the Image Builder workflow resource that defines this workflow step. |
| `workflowExecutionId` | string | body | pattern `^wf-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image build version that owns the specified runtime instance of the workflow step. |
| `name` | string | body | pattern `^[A-Za-z][A-Za-z0-9-_]{1,99}$` | The name of the specified runtime instance of the workflow step. |
| `description` | string | body | length 0..500 | Describes the specified workflow step. |
| `action` | string | body | pattern `^[A-Za-z][A-Za-z0-9-_]{1,99}$` | The name of the action that the specified step performs. |
| `status` | [WorkflowStepExecutionStatus](shapes-2.md#workflowstepexecutionstatus) | body |  | The current status for the specified runtime instance of the workflow step. |
| `rollbackStatus` | [WorkflowStepExecutionRollbackStatus](shapes-2.md#workflowstepexecutionrollbackstatus) | body |  | Reports on the rollback status of the specified runtime instance of the workflow step, if applicable. Rollback runs when the workflow execution fails, and undoes the work that completed steps performed. |
| `message` | string | body | length 0..500 | The output message from the specified runtime instance of the workflow step, if applicable. |
| `inputs` | string | body |  | Input parameters that Image Builder provided for the specified runtime instance of the workflow step, as a JSON-encoded string. |
| `outputs` | string | body |  | The output values that the specified runtime instance of the workflow step produced, as a JSON-encoded string. For example, a step that launches an instance outputs the instance ID. If the step failed, this field contains the error message. |
| `startTime` | string | body |  | The timestamp when the specified runtime instance of the workflow step started. |
| `endTime` | string | body |  | The timestamp when the specified runtime instance of the workflow step finished. |
| `onFailure` | string | body | length 1..1024 | The action that the workflow takes if this step fails, as configured in the workflow document. `Abort` fails the workflow and rolls back completed steps. `Continue` proceeds to the next step. If the step doesn't set a value, it defaults to `Abort`. |
| `timeoutSeconds` | integer | body | range 0..43200 | The maximum duration in seconds for this step to complete its action. If the workflow document doesn't set a timeout for the step, Image Builder applies the default timeout for the step's action. This field returns that value. |
| `attemptNumber` | integer | body | range 1.. | The current attempt number for the specified runtime instance of the workflow step. The first run is attempt one. The number increases by one for each retry. |
| `maxAttempts` | integer | body | range 1.. | The maximum number of attempts allowed for the specified runtime instance of the workflow step, based on the retry configuration in the workflow document. If the step doesn't configure retries, the maximum is one attempt. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `GetWorkflowStepExecution`, lines 6866-6888 of the model file, verbatim): Get the runtime details of a workflow step

```json
          {
            "title": "Get the runtime details of a workflow step",
            "documentation": "The following example retrieves runtime details for the step that launched the build instance during an image build, with the step's input parameters and output values returned as JSON-encoded strings.",
            "input": {
              "stepExecutionId": "step-2e6fef0d-657c-4b7e-8706-ff24da9afa01"
            },
            "output": {
              "requestId": "9ba63d27-9568-4ea3-bfed-6b1ad4c09200",
              "stepExecutionId": "step-2e6fef0d-657c-4b7e-8706-ff24da9afa01",
              "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:aws:workflow/build/build-image/1.0.3/1",
              "workflowExecutionId": "wf-165b1cb6-3a62-4618-a021-94ddcbe32908",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
              "name": "LaunchBuildInstance",
              "action": "LaunchInstance",
              "status": "COMPLETED",
              "inputs": "{\"waitFor\": \"ssmAgent\"}",
              "outputs": "{\"instanceId\": \"i-1234567890abcdef0\"}",
              "startTime": "2026-09-09T19:12:23.418Z",
              "endTime": "2026-09-09T19:14:50.822Z",
              "onFailure": "Abort",
              "timeoutSeconds": 4500
            }
          }
```

### `ImportComponent`

- Imports a component and transforms its data into a component document. For the `SHELL` format, Image Builder wraps your script in a component document with a single step that runs the script.
- HTTP: `PUT /ImportComponent` (success 200)
- CLI: `aws imagebuilder import-component`
- boto3: `import_component` (client `imagebuilder`)
- IAM actions: `imagebuilder:ImportComponent`, `imagebuilder:TagResource`

Request (`ImportComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the component. Image Builder generates the component ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. If a component with the same name and semantic version already exists in your account in the same Amazon Web Services Region, the request creates a new build version for it. If the content is also identical to the latest build version, the request fails because the component already exists. |
| `semanticVersion` | string | body | yes | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The semantic version of the component. This version follows the semantic version syntax.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.<br>Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as 1.0.0, or a date, such as 2021.01.01. |
| `description` | string | body | no | length 1..1024 | The description of the component. Describes the contents of the component. |
| `changeDescription` | string | body | no | length 1..1024 | The change description of the component. This description indicates the change that has been made in this version, or what makes this version different from other versions of the component. |
| `type` | [ComponentType](shapes-1.md#componenttype) | body | yes |  | The type of the component denotes whether the component is used to build the image, or only to test it. |
| `format` | [ComponentFormat](shapes-1.md#componentformat) | body | yes |  | The format of the resource that you want to import as a component. |
| `platform` | [Platform](shapes-1.md#platform) | body | yes |  | The platform of the component. |
| `data` | string | body | no | length 1..1024 | The data of the component. For the `SHELL` format, this is the plain script content. You must specify exactly one of the `data` or `uri` properties. For scripts that exceed the inline length constraint, use the `uri` property. |
| `uri` | string | body | no |  | The uri of the component. Must be an Amazon S3 URL and you must have permission to access the Amazon S3 bucket. If you use Amazon S3, you can specify component content up to your service quota. Either `data` or `uri` can be used to specify the data within the component. |
| `kmsKeyId` | string | body | no | length 1..1024 | The Amazon Resource Name (ARN) of the KMS key that is used to encrypt this component. This can be either the Key ARN or the Alias ARN. For more information, see [Key identifiers (KeyId)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) in the Key Management Service Developer Guide. If you don't specify a key, Image Builder encrypts the component data with a KMS key that Image Builder owns. |
| `tags` | map<string, string> | body | no | length 1..50 | The tags of the component. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`ImportComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `componentBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the imported component. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidVersionNumberException`](shapes-1.md#invalidversionnumberexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ImportComponent`, lines 8474-8492 of the model file, verbatim): Import a component from a shell script

```json
          {
            "title": "Import a component from a shell script",
            "documentation": "The following example imports a plain shell script as a Linux build component.",
            "input": {
              "name": "my-example-imported-component",
              "semanticVersion": "1.0.0",
              "description": "Installs my application from an imported shell script",
              "type": "BUILD",
              "format": "SHELL",
              "platform": "Linux",
              "data": "sudo yum update -y\nsudo yum -y install my-app\n",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE88888"
            },
            "output": {
              "requestId": "e62cb87f-e291-4fb2-9305-54a7878c3b99",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE88888",
              "componentBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-imported-component/1.0.0/1"
            }
          }
```

### `ImportDiskImage`

- Imports a Windows operating system image from a verified Microsoft ISO disk file. The following disk images are supported:<br>- Windows 11 Enterprise<br>The response returns as soon as Image Builder creates the new image resource in the `PENDING` state. The conversion from ISO file to AMI then runs asynchronously on an EC2 instance that Image Builder launches with the specified infrastructure configuration.
- HTTP: `PUT /ImportDiskImage` (success 200)
- CLI: `aws imagebuilder import-disk-image`
- boto3: `import_disk_image` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetInfrastructureConfiguration`, `imagebuilder:ImportDiskImage`, `imagebuilder:TagResource`, `iam:PassRole`

Request (`ImportDiskImageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the image resource that's created from the import. Image Builder generates the image ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. If an image with the same name and semantic version already exists in your account in the same Amazon Web Services Region, the import creates a new build version for it. |
| `semanticVersion` | string | body | yes | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The semantic version to attach to the image that's created during the import process. This version follows the semantic version syntax. |
| `description` | string | body | no | length 1..1024 | The description for your disk image import. |
| `platform` | string | body | yes | length 1..1024 | The operating system platform for the imported image. Allowed values include the following: `Windows`. |
| `osVersion` | string | body | yes | length 1.. | The operating system version for the imported image. The only supported value is `Microsoft Windows 11`. |
| `executionRole` | string | body | no | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform workflow actions to import an image from a Microsoft ISO file. If you don't provide a role, Image Builder uses the Image Builder service-linked role in your account, and creates it if it doesn't exist. |
| `infrastructureConfigurationArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):infrastructure-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the infrastructure configuration resource that's used for launching the EC2 instance on which the ISO image is built. |
| `uri` | string | body | yes |  | The `uri` of the ISO disk file that's stored in Amazon S3, in `s3://bucket/key` format. The key must end with the `.iso`, `.ISO`, or `.Iso` extension, and the bucket must be owned by the account that makes the request. |
| `loggingConfiguration` | [ImageLoggingConfiguration](shapes-1.md#imageloggingconfiguration) | body | no |  | The CloudWatch Logs log group where Image Builder sends the import logs. If you specify a log group name outside of the `/aws/imagebuilder/` namespace, you must also provide an `executionRole` that has permission to write to that log group. |
| `tags` | map<string, string> | body | no | length 1..50 | Tags that are attached to image resources created from the import. |
| `registerImageOptions` | [RegisterImageOptions](shapes-1.md#registerimageoptions) | body | no |  | Configures Secure Boot and UEFI settings for the imported image. |
| `windowsConfiguration` | [WindowsConfiguration](shapes-2.md#windowsconfiguration) | body | no |  | Specifies Windows settings for ISO imports. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`ImportDiskImageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `imageBuildVersionArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the Image Builder image resource that this request created. The AMI doesn't exist yet when the response returns. The import runs asynchronously, and the output AMI appears in the image's output resources when the import completes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ImportDiskImage`, lines 8642-8658 of the model file, verbatim): Import a Windows 11 ISO disk image

```json
          {
            "title": "Import a Windows 11 ISO disk image",
            "documentation": "The following example starts an image build that converts a Windows 11 ISO disk file stored in Amazon S3 into an AMI; the imageBuildVersionArn in the response identifies the Image Builder image resource that tracks the build, not the output AMI.",
            "input": {
              "name": "my-example-imported-image",
              "semanticVersion": "1.0.0",
              "platform": "Windows",
              "osVersion": "Microsoft Windows 11",
              "uri": "s3://amzn-s3-demo-bucket/Win11_23H2_English_x64.iso",
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE12345"
            },
            "output": {
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE12345",
              "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-imported-image/1.0.0/1"
            }
          }
```

### `ImportVmImage`

- Creates an Image Builder image resource from an Amazon EC2 VM import task. The response returns as soon as Image Builder creates the image resource in the `PENDING` state. Image Builder then monitors the import task asynchronously. When the task completes, Image Builder records the AMI that it produced as the new image's output resource and marks the image `AVAILABLE`. You can then use the imported image as the base image for your recipes.<br>To create the VM import task, use the Amazon EC2 API [ImportImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ImportImage.html) operation, or the [import-image](https://docs.aws.amazon.com/cli/latest/reference/ec2/import-image.html) CLI command.
- HTTP: `PUT /ImportVmImage` (success 200)
- CLI: `aws imagebuilder import-vm-image`
- boto3: `import_vm_image` (client `imagebuilder`)
- IAM actions: `imagebuilder:ImportVmImage`, `imagebuilder:TagResource`

Request (`ImportVmImageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..1024 | The name of the base image that is created by the import process. Image Builder generates the image ARN from a normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. If an image with the same name and semantic version already exists in your account in the same Amazon Web Services Region, the import creates a new build version for it. |
| `semanticVersion` | string | body | yes | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The semantic version to attach to the base image that was created during the import process. This version follows the semantic version syntax.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.<br>Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as 1.0.0, or a date, such as 2021.01.01. |
| `description` | string | body | no | length 1..1024 | The description for the base image that is created by the import process. |
| `platform` | [Platform](shapes-1.md#platform) | body | yes |  | The operating system platform for the imported VM. |
| `osVersion` | string | body | no | length 1.. | The operating system version for the imported VM. |
| `vmImportTaskId` | string | body | yes | length 1..1024 | The `importTaskId` (API) or `ImportTaskId` (CLI) from the Amazon EC2 VM import process. The import task doesn't need to be complete when you call ImportVmImage - Image Builder monitors the task and finishes creating the image when the task completes. |
| `loggingConfiguration` | [ImageLoggingConfiguration](shapes-1.md#imageloggingconfiguration) | body | no |  | The CloudWatch Logs log group where Image Builder sends the import logs. For ImportVmImage, the log group name must be within the `/aws/imagebuilder/` namespace. |
| `tags` | map<string, string> | body | no | length 1..50 | Tags that are attached to the import resources. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`ImportVmImageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imageArn` | string | body |  | The Amazon Resource Name (ARN) of the Image Builder image resource that this request created. Image Builder records the AMI from the VM import task in the image's output resources after the task completes. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ImportVmImage`, lines 8803-8819 of the model file, verbatim): Import a virtual machine as an Image Builder image

```json
          {
            "title": "Import a virtual machine as an Image Builder image",
            "documentation": "The following example registers the output of an EC2 VM Import/Export task (import-ami) as a new Image Builder image, so you can use the imported virtual machine as a base image.",
            "input": {
              "name": "my-example-imported-image",
              "semanticVersion": "1.0.0",
              "platform": "Linux",
              "osVersion": "Amazon Linux 2",
              "vmImportTaskId": "import-ami-1234567890abcdef0",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE00000"
            },
            "output": {
              "requestId": "f8a1d0ce-42b7-4d6a-9b12-3c84a02e5f19",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE00000",
              "imageArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-imported-image/1.0.0/1"
            }
          }
```

### `ListComponentBuildVersions`

- Returns a list of component build versions for the specified component version ARN. You can only list build versions for components that your account owns. Deprecated build versions aren't included in the results.
- HTTP: `POST /ListComponentBuildVersions` (success 200)
- CLI: `aws imagebuilder list-component-build-versions`
- boto3: `list_component_build_versions` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListComponentBuildVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `componentSummaryList`, pageSize `maxResults`

Request (`ListComponentBuildVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `componentVersionArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+$` | The component version ARN whose build versions you want to list. The ARN must specify an exact version, without a build number suffix. If you don't specify an ARN, Image Builder returns build versions for the components that your account owns.<br>If the ARN that you specify doesn't exist, Image Builder returns an empty list rather than a `ResourceNotFoundException` error. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListComponentBuildVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `componentSummaryList` | list<[ComponentSummary](shapes-1.md#componentsummary)> | body |  | The list of component summaries. Each summary represents one build version of the specified component version, or of the components that your account owns if you didn't specify an ARN. Deprecated build versions aren't included. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListComponentBuildVersions`, lines 10382-10433 of the model file, verbatim): List the build versions of a component

```json
          {
            "title": "List the build versions of a component",
            "documentation": "The following example lists the build versions that exist for version 1.0.0 of the specified component. The list returns the most recent build version first.",
            "input": {
              "componentVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0"
            },
            "output": {
              "componentSummaryList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/2",
                  "name": "my-example-component",
                  "version": "1.0.0",
                  "platform": "Linux",
                  "supportedOsVersions": [
                    "Amazon Linux 2023"
                  ],
                  "state": {
                    "status": "ACTIVE"
                  },
                  "type": "BUILD",
                  "owner": "111122223333",
                  "description": "Installs the latest version of my application",
                  "changeDescription": "Updated the install command to use dnf",
                  "dateCreated": "2026-09-09T18:35:23.098Z",
                  "tags": {
                    "Environment": "Production"
                  }
                },
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/1",
                  "name": "my-example-component",
                  "version": "1.0.0",
                  "platform": "Linux",
                  "supportedOsVersions": [
                    "Amazon Linux 2023"
                  ],
                  "state": {
                    "status": "ACTIVE"
                  },
                  "type": "BUILD",
                  "owner": "111122223333",
                  "description": "Installs the latest version of my application",
                  "changeDescription": "Initial version",
                  "dateCreated": "2026-09-09T18:35:20.731Z",
                  "tags": {
                    "Environment": "Production"
                  }
                }
              ],
              "requestId": "1d8693f0-26e1-42d7-ba35-d95ace1ce7e0"
            }
          }
```

### `ListComponents`

- Returns the list of components that you have access to. By default, the response doesn't include components in the `DEPRECATED` state. To list deprecated components, use the `status` filter with the value `DEPRECATED`.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard must also be wildcards.
- HTTP: `POST /ListComponents` (success 200)
- CLI: `aws imagebuilder list-components`
- boto3: `list_components` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListComponents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `componentVersionList`, pageSize `maxResults`

Request (`ListComponentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `owner` | [Ownership](shapes-1.md#ownership) | body | no |  | Filters results based on the type of owner for the component. By default, this request returns a list of components that your account owns. To see results for other types of owners, you can specify components that Amazon manages, components from the Amazon Web Services Marketplace, third party components, or components that other accounts have shared with you. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | Use the following filters to streamline results:<br>- `description`<br>- `name`<br>- `platform`<br>- `productCodes`<br>- `status`<br>- `supportedOsVersion`<br>- `type`<br>- `version` |
| `byName` | boolean | body | no | model default `false` | Specifies whether to return one entry per component name, with all versions of each component aggregated. Defaults to `false`, which returns one entry per component version. You can't combine this option with the `version` filter. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListComponentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `componentVersionList` | list<[ComponentVersion](shapes-1.md#componentversion)> | body |  | The list of component semantic versions.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListComponents`, lines 10534-10589 of the model file, verbatim): List components that you own

```json
          {
            "title": "List components that you own",
            "documentation": "The following example lists the component versions that your account owns, filtered to components for the Linux platform.",
            "input": {
              "owner": "Self",
              "filters": [
                {
                  "name": "platform",
                  "values": [
                    "Linux"
                  ]
                }
              ]
            },
            "output": {
              "componentVersionList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0",
                  "name": "my-example-component",
                  "version": "1.0.0",
                  "description": "Installs my example application",
                  "platform": "Linux",
                  "supportedOsVersions": [
                    "Amazon Linux 2023"
                  ],
                  "type": "BUILD",
                  "owner": "111122223333",
                  "dateCreated": "2026-09-09T18:31:49.661Z",
                  "status": "ACTIVE"
                },
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-imported-component/1.0.0",
                  "name": "my-example-imported-component",
                  "version": "1.0.0",
                  "description": "Installs my application from an imported shell script",
                  "platform": "Linux",
                  "type": "BUILD",
                  "owner": "111122223333",
                  "dateCreated": "2026-09-09T18:31:21.941Z",
                  "status": "ACTIVE"
                },
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-test-component/1.0.0",
                  "name": "my-example-test-component",
                  "version": "1.0.0",
                  "description": "Verifies that my example application is installed",
                  "platform": "Linux",
                  "type": "TEST",
                  "owner": "111122223333",
                  "dateCreated": "2026-09-09T18:31:52.888Z",
                  "status": "ACTIVE"
                }
              ],
              "requestId": "fc51d989-ca0a-4ac7-9ca6-fb7786e70955"
            }
          }
```

### `ListContainerRecipes`

- Returns a list of container recipes.
- HTTP: `POST /ListContainerRecipes` (success 200)
- CLI: `aws imagebuilder list-container-recipes`
- boto3: `list_container_recipes` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListContainerRecipes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `containerRecipeSummaryList`, pageSize `maxResults`

Request (`ListContainerRecipesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `owner` | [Ownership](shapes-1.md#ownership) | body | no |  | Returns container recipes belonging to the specified owner, that have been shared with you. You can omit this field to return container recipes belonging to your account. For container recipes, the valid owner values are `Self`, `Shared`, and `Amazon`. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | Use the following filters to streamline results:<br>- `containerType`<br>- `name`<br>- `parentImage`<br>- `platform` |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListContainerRecipesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `containerRecipeSummaryList` | list<[ContainerRecipeSummary](shapes-1.md#containerrecipesummary)> | body |  | The list of container recipes returned for the request. |
| `nextToken` | string | body | length 1..1024 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListContainerRecipes`, lines 10703-10723 of the model file, verbatim): List the container recipes you own

```json
          {
            "title": "List the container recipes you own",
            "documentation": "The following example lists the container recipes that you own.",
            "input": {
              "owner": "Self"
            },
            "output": {
              "requestId": "883e6f0e-8883-4c1a-9710-791afb74be0d",
              "containerRecipeSummaryList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe/1.0.0",
                  "containerType": "DOCKER",
                  "name": "my-example-container-recipe",
                  "platform": "Linux",
                  "owner": "111122223333",
                  "parentImage": "amazonlinux:latest",
                  "dateCreated": "2026-09-09T19:31:26.363Z"
                }
              ]
            }
          }
```

### `ListDistributionConfigurations`

- Returns a list of distribution configurations.
- HTTP: `POST /ListDistributionConfigurations` (success 200)
- CLI: `aws imagebuilder list-distribution-configurations`
- boto3: `list_distribution_configurations` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListDistributionConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `distributionConfigurationSummaryList`, pageSize `maxResults`

Request (`ListDistributionConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | You can filter on `name` to streamline results. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListDistributionConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `distributionConfigurationSummaryList` | list<[DistributionConfigurationSummary](shapes-1.md#distributionconfigurationsummary)> | body |  | The list of distributions. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListDistributionConfigurations`, lines 10830-10857 of the model file, verbatim): List distribution configurations that match a name filter

```json
          {
            "title": "List distribution configurations that match a name filter",
            "documentation": "The following example lists the distribution configurations whose name matches the filter value.",
            "input": {
              "filters": [
                {
                  "name": "name",
                  "values": [
                    "my-example-distribution-configuration"
                  ]
                }
              ]
            },
            "output": {
              "requestId": "1057325c-6b4a-4e16-ac6e-12f1d8fcc6f9",
              "distributionConfigurationSummaryList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution-configuration",
                  "name": "my-example-distribution-configuration",
                  "description": "Distributes AMIs to us-west-2",
                  "dateCreated": "2026-09-09T21:09:02.581Z",
                  "regions": [
                    "us-west-2"
                  ]
                }
              ]
            }
          }
```

### `ListImageBuildVersions`

- Returns a list of image build versions.
- HTTP: `POST /ListImageBuildVersions` (success 200)
- CLI: `aws imagebuilder list-image-build-versions`
- boto3: `list_image_build_versions` (client `imagebuilder`)
- IAM actions: `imagebuilder:ListImageBuildVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `imageSummaryList`, pageSize `maxResults`

Request (`ListImageBuildVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imageVersionArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+$` | The Amazon Resource Name (ARN) of the image version whose build versions you want to retrieve. The ARN must specify an exact version (`<major>.<minor>.<patch>`) - wildcards aren't allowed. This parameter is optional. If you don't specify it, Image Builder returns build versions for all of the images in your account.<br>If the ARN that you specify doesn't exist, Image Builder returns an empty list rather than a `ResourceNotFoundException` error. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no | length 1..10 | Use the following filters to streamline results:<br>- `name`<br>- `osVersion`<br>- `platform`<br>- `type`<br>- `version` |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the maximum, with a `nextToken` to continue paging. |
| `nextToken` | string | body | no | length 1..65535 | A token to specify where to start paginating. Use the `nextToken` value from a previously truncated response. |

Response (`ListImageBuildVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `imageSummaryList` | list<[ImageSummary](shapes-1.md#imagesummary)> | body |  | The list of image build versions. |
| `nextToken` | string | body | length 1..65535 | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListImageBuildVersions`, lines 10958-10993 of the model file, verbatim): List the build versions of an image

```json
          {
            "title": "List the build versions of an image",
            "documentation": "The following example lists the build versions that exist for version 1.0.0 of the specified image, with the output AMI that each build produced.",
            "input": {
              "imageVersionArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0"
            },
            "output": {
              "requestId": "b4808907-dcad-4951-ada5-dd151e93135a",
              "imageSummaryList": [
                {
                  "arn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
                  "name": "my-example-recipe",
                  "type": "AMI",
                  "version": "1.0.0/1",
                  "platform": "Linux",
                  "osVersion": "Amazon Linux 2023",
                  "state": {
                    "status": "AVAILABLE"
                  },
                  "owner": "111122223333",
                  "dateCreated": "2026-09-09T19:12:18.677Z",
                  "outputResources": {
                    "amis": [
                      {
                        "region": "us-west-2",
                        "image": "ami-1234567890abcdef0",
                        "name": "my-example-recipe 2026-09-09T19-19-08.103311Z",
                        "accountId": "111122223333"
                      }
                    ]
                  },
                  "buildType": "USER_INITIATED"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `GetImage`: the model description of `imageBuildVersionArn` says "The Amazon Resource Name (ARN) of the image that you want to get. You can specify a full build version ARN, or a version ARN with or without wildcards (x.x.x, 1.x.x, or 1.0.x). A version or wildcard ARN resolves to the latest matching build version that has reached AVAILABLE status. Builds that were later deprecated, disabled, or deleted don't resolve. To get an image in any other state, such as a failed or in-progress build, specify the full build version ARN." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the operation `ListComponentBuildVersions` says "Returns a list of component build versions for the specified component version ARN. You can only list build versions for components that your account owns. Deprecated build versions aren't included in the results." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `ListComponentBuildVersions`: the model description of `componentSummaryList` says "The list of component summaries. Each summary represents one build version of the specified component version, or of the components that your account owns if you didn't specify an ARN. Deprecated build versions aren't included." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the operation `ListComponents` says "Returns the list of components that you have access to. By default, the response doesn't include components in the DEPRECATED state. To list deprecated components, use the status filter with the value DEPRECATED." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_imagebuilder.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/imagebuilder/2019-12-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/imagebuilder/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
