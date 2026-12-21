---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json
---

# EC2 Image Builder operations (imagebuilder) (part 4/4)

## Signature / Usage

Operations of `imagebuilder` (sdkId `imagebuilder`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `StartResourceStateUpdate`

- Begins an ad-hoc state change for the specified image build version. This is a one-time operation - if you schedule the update, it runs only once. If the request includes underlying resources, or schedules the update far enough in the future, Image Builder runs the update as an asynchronous lifecycle execution and returns its identifier. Otherwise, for target states other than `DELETED`, the state change applies immediately. If a request that starts a lifecycle execution arrives while the image already has one in progress, Image Builder rejects it.
- HTTP: `PUT /StartResourceStateUpdate` (success 200)
- CLI: `aws imagebuilder start-resource-state-update`
- boto3: `start_resource_state_update` (client `imagebuilder`)
- IAM actions: `imagebuilder:StartResourceStateUpdate`, `iam:PassRole`

Request (`StartResourceStateUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image build version to update. The image must be in one of these terminal states: `AVAILABLE`, `DEPRECATED`, `DISABLED`, `FAILED`, or `CANCELLED`. Images with `FAILED` or `CANCELLED` status can transition only to `DELETED`. |
| `state` | [ResourceState](shapes-1.md#resourcestate) | body | yes |  | Specifies the lifecycle action to take for this request. For AMI-based images, valid values are `AVAILABLE`, `DEPRECATED`, `DISABLED`, and `DELETED`. For container-based images, only `DELETED` is supported. |
| `executionRole` | string | body | no | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) of the IAM role that's used to update image state. You must provide this property together with `includeResources`. Neither is valid without the other. |
| `includeResources` | [ResourceStateUpdateIncludeResources](shapes-1.md#resourcestateupdateincluderesources) | body | no |  | Specifies which underlying resources to update, in addition to the Image Builder image resource itself. Snapshots and containers are only valid for the `DELETED` state. To set an image to `DELETED`, you must include its underlying resources. To delete only the Image Builder image record, use the DeleteImage operation instead. |
| `exclusionRules` | [ResourceStateUpdateExclusionRules](shapes-1.md#resourcestateupdateexclusionrules) | body | no |  | Rules that Image Builder evaluates against each of the image's AMIs. Matching AMIs and their snapshots are skipped. Exclusion rules only take effect when the request includes AMIs. If the target state is `DELETED` and any resource was skipped, the Image Builder image resource itself is also retained. For the `DEPRECATED` and `DISABLED` target states, Image Builder updates the image resource's state regardless of exclusions. |
| `updateAt` | timestamp | body | no |  | The timestamp that indicates when resources are updated by a lifecycle action. This property is valid only when the target status is `DEPRECATED`, and the value must be a future time. If you don't specify a value, Image Builder begins the state update right away. For a scheduled deprecation, included AMIs get their EC2 deprecation time set immediately, and Image Builder schedules the image resource to transition to `DEPRECATED` at that time. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`StartResourceStateUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lifecycleExecutionId` | string | body | pattern `^lce-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Identifies the lifecycle execution that performs the resource state update. Image Builder only returns this field when it started a lifecycle execution for the update. Use it with GetLifecycleExecution to track progress. |
| `resourceArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The requested Amazon Resource Name (ARN) of the Image Builder resource for the asynchronous update. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `StartResourceStateUpdate`, lines 15278-15297 of the model file, verbatim): Schedule an image build version for deprecation

```json
          {
            "title": "Schedule an image build version for deprecation",
            "documentation": "The following example schedules the specified image build version and its AMI to move to the DEPRECATED state at the requested future time. It returns the ID of the lifecycle execution that applies the update.",
            "input": {
              "resourceArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
              "state": {
                "status": "DEPRECATED"
              },
              "executionRole": "arn:aws:iam::111122223333:role/my-example-state-update-role",
              "includeResources": {
                "amis": true
              },
              "updateAt": "2026-09-11T21:20:00Z",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE24680"
            },
            "output": {
              "lifecycleExecutionId": "lce-401aefc3-a829-46f6-8fc2-91497988a503",
              "resourceArn": "arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
            }
          }
```

### `TagResource`

- Adds a tag to a resource.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws imagebuilder tag-resource`
- boto3: `tag_resource` (client `imagebuilder`)
- IAM actions: `imagebuilder:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the resource that you want to tag. |
| `tags` | map<string, string> | body | yes | length 1..50 | The tags to apply to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 15459-15470 of the model file, verbatim): Add tags to a component build version

```json
          {
            "title": "Add tags to a component build version",
            "documentation": "The following example adds two tags to a component build version.",
            "input": {
              "resourceArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-tagged-component/1.0.0/1",
              "tags": {
                "Environment": "Production",
                "CostCenter": "12345"
              }
            },
            "output": {}
          }
```

### `UntagResource`

- Removes a tag from a resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws imagebuilder untag-resource`
- boto3: `untag_resource` (client `imagebuilder`)
- IAM actions: `imagebuilder:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the resource that you want to untag. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 15626-15636 of the model file, verbatim): Remove a tag from a resource

```json
          {
            "title": "Remove a tag from a resource",
            "documentation": "The following example removes the CostCenter tag key from the specified component build version.",
            "input": {
              "resourceArn": "arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-tagged-component/1.0.0/1",
              "tagKeys": [
                "CostCenter"
              ]
            },
            "output": {}
          }
```

### `UpdateDistributionConfiguration`

- Updates a distribution configuration. Distribution configurations define and configure the outputs for your images, including the target Regions, accounts, and settings for each Region.<br>Note:<br>This operation doesn't support selective updates. The request replaces the entire distribution configuration, so include every setting that you want to keep. Any optional property that you omit is removed or reset to its default.
- HTTP: `PUT /UpdateDistributionConfiguration` (success 200)
- CLI: `aws imagebuilder update-distribution-configuration`
- boto3: `update_distribution_configuration` (client `imagebuilder`)
- IAM actions: `imagebuilder:UpdateDistributionConfiguration`, `iam:PassRole`

Request (`UpdateDistributionConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `distributionConfigurationArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):distribution-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the distribution configuration that you want to update. |
| `description` | string | body | no | length 1..1024 | The description of the distribution configuration. |
| `distributions` | list<[Distribution](shapes-2.md#distribution)> | body | yes |  | The distribution settings for the configuration. Each entry defines how output images are distributed in one target Amazon Web Services Region. A Region can appear at most once in the list. This list replaces the configuration's existing distributions entirely. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`UpdateDistributionConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `distributionConfigurationArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):distribution-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the distribution configuration that was updated by this request. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `UpdateDistributionConfiguration`, lines 15716-15735 of the model file, verbatim): Update a distribution configuration

```json
          {
            "title": "Update a distribution configuration",
            "documentation": "The following example replaces the distribution settings for the specified configuration with a single distribution that names the output AMI with the build date.",
            "input": {
              "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution",
              "distributions": [
                {
                  "region": "us-west-2",
                  "amiDistributionConfiguration": {
                    "name": "my-example-image-{{ imagebuilder:buildDate }}"
                  }
                }
              ],
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLEccccc"
            },
            "output": {
              "requestId": "97d5c3e8-93d6-424c-90e0-bab18b20bf54",
              "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution"
            }
          }
```

### `UpdateImagePipeline`

- Updates an image pipeline. Use image pipelines to automate the creation and distribution of images. You must specify exactly one recipe for your image, using either a `containerRecipeArn` or an `imageRecipeArn`. The recipe must be the same type, image or container, as the pipeline's current recipe.<br>Note:<br>This operation doesn't support selective updates. The request replaces the entire pipeline configuration, so include every setting that you want to keep. Any optional property that you omit is removed or reset to its default.
- HTTP: `PUT /UpdateImagePipeline` (success 200)
- CLI: `aws imagebuilder update-image-pipeline`
- boto3: `update_image_pipeline` (client `imagebuilder`)
- IAM actions: `imagebuilder:GetContainerRecipe`, `imagebuilder:GetDistributionConfiguration`, `imagebuilder:GetImageRecipe`, `imagebuilder:GetInfrastructureConfiguration`, `imagebuilder:GetWorkflow`, `imagebuilder:TagResource`, `imagebuilder:UpdateImagePipeline`, `iam:PassRole`

Request (`UpdateImagePipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `imagePipelineArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-pipeline/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the image pipeline that you want to update. |
| `description` | string | body | no | length 1..1024 | The description of the image pipeline. |
| `imageRecipeArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the image recipe that configures images created by this image pipeline. You must specify either this property or `containerRecipeArn`, but not both. |
| `containerRecipeArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):container-recipe/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the container recipe that is used to configure images created by this container pipeline. You must specify either this property or `imageRecipeArn`, but not both. |
| `infrastructureConfigurationArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):infrastructure-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the infrastructure configuration that Image Builder uses to build images created by this image pipeline. |
| `distributionConfigurationArn` | string | body | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):distribution-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the distribution configuration that Image Builder uses to configure and distribute images created by this image pipeline. |
| `imageTestsConfiguration` | [ImageTestsConfiguration](shapes-1.md#imagetestsconfiguration) | body | no |  | Specifies the test settings that Image Builder applies to images that this pipeline creates. If you don't provide test settings, Image Builder stores a default configuration with image tests enabled. |
| `enhancedImageMetadataEnabled` | boolean | body | no |  | Specifies whether to collect additional information about the image being created, including the operating system (OS) version and package list. Defaults to `true`. |
| `schedule` | [Schedule](shapes-1.md#schedule) | body | no |  | The schedule of the image pipeline. Because the update replaces the entire configuration, omitting this property removes any existing schedule. The pipeline then runs only when you call StartImagePipelineExecution. |
| `status` | [PipelineStatus](shapes-1.md#pipelinestatus) | body | no |  | The status of the image pipeline. Defaults to `ENABLED` when omitted. To keep a pipeline disabled, include this property set to `DISABLED` in your update request. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `imageScanningConfiguration` | [ImageScanningConfiguration](shapes-1.md#imagescanningconfiguration) | body | no |  | The updated settings that determine whether and how Amazon Inspector scans the images that this pipeline creates. |
| `workflows` | list<[WorkflowConfiguration](shapes-2.md#workflowconfiguration)> | body | no |  | The array of workflow configuration objects for builds that this pipeline starts. If you specify workflows, they replace the default workflows that Image Builder otherwise runs for the pipeline's builds. For example, if your list doesn't include a test workflow, the pipeline's builds don't run one. You must also specify `executionRole` when you provide workflows. |
| `loggingConfiguration` | [PipelineLoggingConfiguration](shapes-1.md#pipelineloggingconfiguration) | body | no |  | Specifies the logging configuration for the image pipeline. Use this to define custom CloudWatch Logs log groups for your pipeline execution logs and image build logs. The service manages log groups with names starting with `/aws/imagebuilder/` using the service-linked role. For custom log group names outside of this prefix, you must also provide an `executionRole`. |
| `executionRole` | string | body | no | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform workflow actions. If you omit this property, the pipeline reverts to the Image Builder service-linked role. |
| `imageTags` | map<string, string> | body | no | length 1..50 | The tags that Image Builder applies to the Image Builder image resource that this pipeline's scheduled executions create. These tags don't apply to the output AMI. To tag output AMIs, use `amiTags` in the pipeline's distribution configuration. |

Response (`UpdateImagePipelineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `imagePipelineArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-pipeline/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the image pipeline that was updated by this request. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `UpdateImagePipeline`, lines 15843-15861 of the model file, verbatim): Update an image pipeline

```json
          {
            "title": "Update an image pipeline",
            "documentation": "The following example changes the pipeline's schedule to build every day at 6:00 AM UTC.",
            "input": {
              "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
              "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
              "schedule": {
                "scheduleExpression": "cron(0 6 * * ? *)",
                "pipelineExecutionStartCondition": "EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE"
              },
              "status": "ENABLED",
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLEddddd"
            },
            "output": {
              "requestId": "7a414b2d-e462-4850-ae7a-fe25a1223e0f",
              "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
            }
          }
```

### `UpdateInfrastructureConfiguration`

- Updates an infrastructure configuration. An infrastructure configuration defines the environment in which Image Builder builds and tests your image.<br>Note:<br>This operation doesn't support selective updates. The request replaces the entire infrastructure configuration, so include every setting that you want to keep. Any optional property that you omit is removed or reset to its default.
- HTTP: `PUT /UpdateInfrastructureConfiguration` (success 200)
- CLI: `aws imagebuilder update-infrastructure-configuration`
- boto3: `update_infrastructure_configuration` (client `imagebuilder`)
- IAM actions: `imagebuilder:UpdateInfrastructureConfiguration`, `iam:GetInstanceProfile`, `iam:PassRole`

Request (`UpdateInfrastructureConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `infrastructureConfigurationArn` | string | body | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):infrastructure-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the infrastructure configuration that you want to update. |
| `description` | string | body | no | length 1..1024 | The description of the infrastructure configuration. |
| `instanceTypes` | list<string> | body | no |  | The instance types of the infrastructure configuration. You can specify one or more instance types to use for this build. Image Builder picks one of these instance types based on availability. If you don't specify instance types, Image Builder selects compatible instance types automatically. If you specify a Dedicated Host, Image Builder uses only instance types that the host supports. |
| `instanceProfileName` | string | body | yes | length 1..256; pattern `^[\w+=,.@-]+$` | The instance profile to associate with the instance used to customize your Amazon EC2 AMI. The instance profile must exist in your account. |
| `securityGroupIds` | list<string> | body | no |  | The security group IDs to associate with the instance used to customize your Amazon EC2 AMI. |
| `subnetId` | string | body | no | length 1..1024 | The subnet ID in which to place the instance used to customize your Amazon EC2 AMI. If you specify `subnetId`, you must also specify one or more security group IDs in `securityGroupIds`. Otherwise, the request fails. |
| `logging` | [Logging](shapes-1.md#logging) | body | no |  | The logging configuration of the infrastructure configuration. When you configure S3 logs, Image Builder writes logs from the build and test process to the specified bucket under the key prefix. |
| `keyPair` | string | body | no | length 1..1024 | The key pair of the infrastructure configuration. You can use this to log on to and debug the instance used to create your image. |
| `terminateInstanceOnFailure` | boolean | body | no |  | Specifies whether to terminate the instance on failure. Set to false if you want Image Builder to retain the instance used to configure your AMI if the build or test phase of your workflow fails. Defaults to `true`. |
| `terminateInstanceOnCompletion` | boolean | body | no |  | Specifies whether Image Builder terminates build and test instances when image creation ends without a failure (success, cancellation, or expiration). Defaults to `true`. |
| `snsTopicArn` | string | body | no | pattern `^arn:aws[^:]*:sns:[^:]+:[0-9]{12}:[a-zA-Z0-9-_]{1,256}$` | The Amazon Resource Name (ARN) of the SNS topic to which Image Builder sends image build event notifications. Specify a standard topic. Image Builder doesn't support FIFO topics. Image Builder validates the topic when you create or update the configuration. You must have permission to publish to the topic.<br>Note:<br>EC2 Image Builder can't send notifications to SNS topics that are encrypted using keys from other accounts. If your SNS topic is encrypted, the key must be owned by the same account that owns your Image Builder resources. |
| `resourceTags` | map<string, string> | body | no | length 1..30 | The metadata tags to assign to the Amazon EC2 instance that Image Builder launches during the build process. Tags are formatted as key value pairs. Tag keys can't begin with `aws:` or match one of the following reserved keys: `CreatedBy`, `Ec2ImageBuilderArn`, `Name`, or `Tags`. |
| `instanceMetadataOptions` | [InstanceMetadataOptions](shapes-1.md#instancemetadataoptions) | body | no |  | The instance metadata service (IMDS) settings that Image Builder applies to the EC2 build and test instances it launches during image creation. If you don't set these options, the EC2 launch defaults for the instance apply. For more information about instance metadata options, see one of the following links:<br>- [Configure the instance metadata options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html) in the Amazon EC2 User Guide for Linux instances.<br>- [Configure the instance metadata options](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/configuring-instance-metadata-options.html) in the Amazon EC2 Windows Guide for Windows instances. |
| `placement` | [Placement](shapes-2.md#placement) | body | no |  | The instance placement settings that define where the build and test instances that Image Builder launches during image creation run. These settings don't affect instances that you launch from the output image. |
| `parentInstance` | [ParentInstanceConfiguration](shapes-1.md#parentinstanceconfiguration) | body | no |  | The Amazon EC2 Auto Scaling group that Image Builder takes the build instance from, instead of launching a new instance. This applies only to the build phase.<br>To use this feature, the execution role for the build must have permissions to describe the Auto Scaling group, tag the instance while it's still in the group, and detach it from the group. For more information, see [Build on an instance from an Auto Scaling group](https://docs.aws.amazon.com/imagebuilder/latest/userguide/infra-config-parent-instance.html) in the EC2 Image Builder User Guide. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`UpdateInfrastructureConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | body | length 1..1024 | The request ID that uniquely identifies this request. |
| `clientToken` | string | body | length 1..64 | The client token that uniquely identifies the request. |
| `infrastructureConfigurationArn` | string | body | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):infrastructure-configuration/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the infrastructure configuration that was updated by this request. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `UpdateInfrastructureConfiguration`, lines 16041-16059 of the model file, verbatim): Update an infrastructure configuration

```json
          {
            "title": "Update an infrastructure configuration",
            "documentation": "The following example updates an infrastructure configuration to use larger instance types and to keep the build instance running when the image build fails.",
            "input": {
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
              "description": "An infrastructure configuration for Amazon Linux builds",
              "instanceProfileName": "EC2InstanceProfileForImageBuilder",
              "instanceTypes": [
                "t3.large",
                "t3.xlarge"
              ],
              "terminateInstanceOnFailure": false,
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLEbbbbb"
            },
            "output": {
              "requestId": "ffe990d5-7720-4061-a8d6-da6a7c4a6a3e",
              "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure"
            }
          }
```

### `UpdateLifecyclePolicy`

- Updates the specified lifecycle policy. The `resourceType` must match the existing policy's value.<br>Note:<br>This operation doesn't support selective updates. The request replaces the entire lifecycle policy configuration, so include every setting that you want to keep. Any optional property that you omit is removed or reset to its default.
- HTTP: `PUT /UpdateLifecyclePolicy` (success 200)
- CLI: `aws imagebuilder update-lifecycle-policy`
- boto3: `update_lifecycle_policy` (client `imagebuilder`)
- IAM actions: `imagebuilder:UpdateLifecyclePolicy`, `iam:PassRole`

Request (`UpdateLifecyclePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `lifecyclePolicyArn` | string | body | yes | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws):lifecycle-policy/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the lifecycle policy resource. |
| `description` | string | body | no | length 1..1024 | Optional description for the lifecycle policy. Because the update replaces the entire configuration, omitting this property removes any existing description. |
| `status` | [LifecyclePolicyStatus](shapes-1.md#lifecyclepolicystatus) | body | no |  | Indicates whether the lifecycle policy resource is enabled. Defaults to `ENABLED` when omitted, so updating a disabled policy without setting this property re-enables it. |
| `executionRole` | string | body | yes | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to run lifecycle actions. |
| `resourceType` | [LifecyclePolicyResourceType](shapes-1.md#lifecyclepolicyresourcetype) | body | yes |  | The type of image resource that the lifecycle policy applies to. The value must match the policy's existing resource type. You can't change the resource type of an existing lifecycle policy. |
| `policyDetails` | list<[LifecyclePolicyDetail](shapes-1.md#lifecyclepolicydetail)> | body | yes | length 1..3 | The configuration details for a lifecycle policy resource. |
| `resourceSelection` | [LifecyclePolicyResourceSelection](shapes-1.md#lifecyclepolicyresourceselection) | body | yes |  | Selection criteria for resources that the lifecycle policy applies to. You must specify exactly one selection criteria: either recipes or a tag map, not both. |
| `clientToken` | string | body | yes | length 1..64 | A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |

Response (`UpdateLifecyclePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lifecyclePolicyArn` | string | body | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws):lifecycle-policy/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the image lifecycle policy resource that was updated. |

Errors: [`CallRateLimitExceededException`](shapes-1.md#callratelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `UpdateLifecyclePolicy`, lines 16242-16278 of the model file, verbatim): Update a lifecycle policy

```json
          {
            "title": "Update a lifecycle policy",
            "documentation": "The following example updates a lifecycle policy to delete AMI images and their associated snapshots after 12 months, retaining the 3 most recent images.",
            "input": {
              "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-policy",
              "description": "Deletes AMI images and their snapshots after 12 months, retaining the 3 most recent",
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
                    "value": 12,
                    "unit": "MONTHS",
                    "retainAtLeast": 3
                  }
                }
              ],
              "resourceSelection": {
                "tagMap": {
                  "environment": "production"
                }
              },
              "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLEaaaaa"
            },
            "output": {
              "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-policy"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `StartResourceStateUpdate`: the model description of `resourceArn` says "The Amazon Resource Name (ARN) of the image build version to update. The image must be in one of these terminal states: AVAILABLE, DEPRECATED, DISABLED, FAILED, or CANCELLED. Images with FAILED or CANCELLED status can transition only to DELETED."; the model description of `state` says "Specifies the lifecycle action to take for this request. For AMI-based images, valid values are AVAILABLE, DEPRECATED, DISABLED, and DELETED. For container-based images, only DELETED is supported."; the model description of `exclusionRules` says "Rules that Image Builder evaluates against each of the image's AMIs. Matching AMIs and their snapshots are skipped. Exclusion rules only take effect when the request includes AMIs. If the target state is DELETED and any resource was skipped, the Image Builder image resource itself is also retained. For the DEPRECATED and DISABLED target states, Image Builder updates the image resource's state regardless of exclusions."; the model description of `updateAt` says "The timestamp that indicates when resources are updated by a lifecycle action. This property is valid only when the target status is DEPRECATED, and the value must be a future time. If you don't specify a value, Image Builder begins the state update right away. For a scheduled deprecation, included AMIs get their EC2 deprecation time set immediately, and Image Builder schedules the image resource to transition to DEPRECATED at that time." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_imagebuilder.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/imagebuilder/2019-12-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/imagebuilder/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
