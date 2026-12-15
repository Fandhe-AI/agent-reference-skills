---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json
---

# EC2 Image Builder data types (imagebuilder) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `imagebuilder`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json#L16966-L16976 (shape `WorkflowStatus`, lines 16966-16976 of the model file, verbatim):

```json
    "com.amazonaws.imagebuilder#WorkflowStatus": {
      "type": "enum",
      "members": {
        "DEPRECATED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "DEPRECATED"
          }
        }
      }
    },
```

## Options / Props

### AccountAggregation

- Kind: structure
- Contains counts of vulnerability findings from image scans that run when you create new Image Builder images, or build new versions of existing images. The vulnerability counts are grouped by severity level. The counts are aggregated across resources to create the final tally for the account that owns them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 1..1024 | Identifies the account that owns the aggregated resource findings. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | Counts by severity level for medium severity and higher level findings, plus a total for all of the findings. |

### AdditionalInstanceConfiguration

- Kind: structure
- In addition to your infrastructure configuration, these settings provide an extra layer of control over your build instances. You can also specify commands to run on launch for all of your build instances.<br>Image Builder does not automatically install the Systems Manager agent on Windows instances. If your base image includes the Systems Manager agent, then the AMI that you create will also include the agent. For Linux instances, if the base image does not already include the Systems Manager agent, Image Builder installs it. For Linux instances where Image Builder installs the Systems Manager agent, you can choose whether to keep it for the AMI that you create.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemsManagerAgent` | [SystemsManagerAgent](shapes-2.md#systemsmanageragent) | no |  | The Systems Manager agent settings for your build instance. This setting applies to Linux and macOS build instances only. Requests that set it for a recipe with a Windows base image are rejected. |
| `userDataOverride` | string | no | length 1..21847; pattern `^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==\|[A-Za-z0-9+/]{3}=)?$` | Use this property to provide commands or a command script to run when you launch your build instance.<br>The userDataOverride property replaces any commands that Image Builder might have added to ensure that Systems Manager is installed on your Linux build instance. If you override the user data, make sure that you add commands to install Systems Manager, if it is not pre-installed on your base image.<br>Note:<br>The user data is always base 64 encoded. For example, the following commands are encoded as `IyEvYmluL2Jhc2gKbWtkaXIgLXAgL3Zhci9iYi8KdG91Y2ggL3Zhcg==`:<br>#!/bin/bash<br>mkdir -p /var/bb/<br>touch /var |

### ContainerDistributionConfiguration

- Kind: structure
- Defines how the output container image is distributed in a specific Amazon Web Services Region: the target repository, the image tags to apply to the distributed image, and an optional description.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 1..1024 | The description of the container distribution configuration. |
| `containerTags` | list<string> | no |  | Tags that Image Builder applies to the distributed container image in the target repository. These are repository image tags, not resource tags. |
| `targetRepository` | [TargetContainerRepository](shapes-2.md#targetcontainerrepository) | yes |  | The destination repository for the container distribution configuration. |

### ContainerRecipe

- Kind: structure
- Defines how Image Builder builds and tests a container image: the base image, components to apply, the Dockerfile template, the build and test instance configuration, and the target repository for the output image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the container recipe.<br>Note:<br>Semantic versioning is included in each object's Amazon Resource Name (ARN), at the level that applies to that object as follows:<br>- Versionless ARNs and Name ARNs do not include specific values in any of the nodes. The nodes are either left off entirely, or they are specified as wildcards, for example: x.x.x.<br>- Version ARNs have only the first three nodes: \<major>.\<minor>.\<patch><br>- Build version ARNs have all four nodes, and point to a specific build for a specific version of an object. |
| `containerType` | [ContainerType](shapes-1.md#containertype) | no |  | Specifies the type of container, such as Docker. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the container recipe. |
| `description` | string | no | length 1..1024 | The description of the container recipe. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The system platform for the container. Container recipes support only the Linux and Windows platforms. |
| `owner` | string | no | length 1..1024 | The owner of the container recipe. |
| `version` | string | no | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The semantic version of the container recipe.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.<br>Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as 1.0.0, or a date, such as 2021.01.01.<br>Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard must also be wildcards. |
| `components` | list<[ComponentConfiguration](shapes-1.md#componentconfiguration)> | no | length 1.. | Build and test components that are included in the container recipe. A recipe can contain a maximum of 20 build and test components in any combination, by default. This maximum is an adjustable quota. For more information, see [EC2 Image Builder endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/imagebuilder.html) in the Amazon Web Services General Reference. |
| `instanceConfiguration` | [InstanceConfiguration](shapes-1.md#instanceconfiguration) | no |  | A group of options that can be used to configure an instance for building and testing container images. |
| `dockerfileTemplateData` | string | no |  | The Dockerfile template that Image Builder uses to build the container image. The template can include contextual variables that Image Builder replaces with build information at build time. For the contextual variables that the template can include, see [Create a new version of a container recipe](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-container-recipes.html) in the EC2 Image Builder User Guide. |
| `kmsKeyId` | string | no | length 1..1024 | The KMS key that Image Builder uses to encrypt the recipe's Dockerfile template data at rest. This can be either the Key ARN or the Alias ARN. For more information, see [Key identifiers (KeyId)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) in the Key Management Service Developer Guide. If you don't specify a key, Image Builder encrypts the template data with a KMS key that Image Builder owns. This key isn't used to encrypt the output container image. |
| `encrypted` | boolean | no |  | Specifies whether the recipe's Dockerfile template data is encrypted at rest. Image Builder encrypts all Dockerfile template data at rest, so this value is always `true`. This field is retained for backward compatibility, and doesn't describe encryption of the output container image. |
| `parentImage` | string | no | length 1..1024 | The base image for customizations specified in the container recipe. This can contain an Image Builder image resource ARN or a container image URI, for example `amazonlinux:latest`. |
| `dateCreated` | string | no |  | The date when this container recipe was created. |
| `tags` | map<string, string> | no | length 1..50 | Tags that are attached to the container recipe. |
| `workingDirectory` | string | no | length 1..1024 | The working directory for use during build and test workflows. |
| `targetRepository` | [TargetContainerRepository](shapes-2.md#targetcontainerrepository) | no |  | The destination repository for the container image. |

### Distribution

- Kind: structure
- Defines the settings for a specific Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | yes | length 1..1024 | The target Region. |
| `amiDistributionConfiguration` | [AmiDistributionConfiguration](shapes-1.md#amidistributionconfiguration) | no |  | The specific AMI settings; for example, launch permissions or AMI tags. |
| `containerDistributionConfiguration` | [ContainerDistributionConfiguration](shapes-2.md#containerdistributionconfiguration) | no |  | Container distribution settings for encryption, licensing, and sharing in a specific Region. |
| `licenseConfigurationArns` | list<string> | no | length 1..50 | The License Manager Configuration to associate with the AMI in the specified Region. |
| `launchTemplateConfigurations` | list<[LaunchTemplateConfiguration](shapes-1.md#launchtemplateconfiguration)> | no | length 1..100 | A group of launchTemplateConfiguration settings that apply to image distribution for specified accounts. |
| `s3ExportConfiguration` | [S3ExportConfiguration](shapes-1.md#s3exportconfiguration) | no |  | Configure export settings to deliver disk images created from your image build, using a file format that is compatible with your VMs in that Region. |
| `fastLaunchConfigurations` | list<[FastLaunchConfiguration](shapes-1.md#fastlaunchconfiguration)> | no | length 1..1000 | The Windows faster-launching configurations to use for AMI distribution. |
| `ssmParameterConfigurations` | list<[SsmParameterConfiguration](shapes-2.md#ssmparameterconfiguration)> | no |  | Contains settings to update Amazon Web Services Systems Manager (SSM) Parameter Store Parameters with output AMI IDs from the build by target Region. |

### DistributionConfiguration

- Kind: structure
- Defines how Image Builder distributes the output of an image build. You can configure:<br>- The Regions to distribute the image to.<br>- The Region-specific settings to apply, such as output AMI names, launch permissions for other Amazon Web Services accounts, and target container repositories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the distribution configuration. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the distribution configuration. |
| `description` | string | no | length 1..1024 | The description of the distribution configuration. |
| `distributions` | list<[Distribution](shapes-2.md#distribution)> | no |  | The distribution objects that apply Region-specific settings for the deployment of the image to targeted Regions. |
| `timeoutMinutes` | integer | yes | range 30..720 | A property that Image Builder doesn't use. You can't set this property when you create or update a distribution configuration, and it has no effect on distribution behavior. |
| `dateCreated` | string | no |  | The date on which this distribution configuration was created. |
| `dateUpdated` | string | no |  | The date on which this distribution configuration was last updated. |
| `tags` | map<string, string> | no | length 1..50 | The tags of the distribution configuration. |

### Image

- Kind: structure
- An Image Builder image resource that keeps track of all of the settings used to create, configure, and distribute output for that image. An image that Image Builder built from a recipe contains exactly one recipe – either a container recipe (`containerRecipe`), which creates a container image, or an image recipe (`imageRecipe`), which creates an AMI. Imported images don't contain a recipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the image.<br>Note:<br>Semantic versioning is included in each object's Amazon Resource Name (ARN), at the level that applies to that object as follows:<br>- Versionless ARNs and Name ARNs do not include specific values in any of the nodes. The nodes are either left off entirely, or they are specified as wildcards, for example: x.x.x.<br>- Version ARNs have only the first three nodes: \<major>.\<minor>.\<patch><br>- Build version ARNs have all four nodes, and point to a specific build for a specific version of an object. |
| `type` | [ImageType](shapes-1.md#imagetype) | no |  | Specifies whether this image produces an AMI or a container image. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the image. |
| `version` | string | no | length 5..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+(?:/[0-9]+)?$` | The semantic version of the image.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.<br>Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as 1.0.0, or a date, such as 2021.01.01.<br>Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard must also be wildcards. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The image operating system platform, such as Linux or Windows. |
| `enhancedImageMetadataEnabled` | boolean | no |  | Indicates whether Image Builder collects additional information about the image, such as the operating system (OS) version and package list. |
| `osVersion` | string | no | length 1.. | The operating system version for instances that launch from this image. For example, Amazon Linux 2, Ubuntu 18, or Microsoft Windows Server 2019. |
| `state` | [ImageState](shapes-1.md#imagestate) | no |  | The state of the image. |
| `imageRecipe` | [ImageRecipe](shapes-2.md#imagerecipe) | no |  | For images that distribute an AMI, this is the image recipe that Image Builder used to create the image. For container images, this is empty. |
| `containerRecipe` | [ContainerRecipe](shapes-2.md#containerrecipe) | no |  | For container images, this is the container recipe that Image Builder used to create the image. For images that distribute an AMI, this is empty. |
| `sourcePipelineName` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the image pipeline that created this image. Image Builder doesn't return this field for new images. Use `sourcePipelineArn` instead. |
| `sourcePipelineArn` | string | no |  | The Amazon Resource Name (ARN) of the image pipeline that created this image. This field is only present for images that a pipeline execution created. |
| `infrastructureConfiguration` | [InfrastructureConfiguration](shapes-2.md#infrastructureconfiguration) | no |  | The infrastructure that Image Builder used to create this image. |
| `distributionConfiguration` | [DistributionConfiguration](shapes-2.md#distributionconfiguration) | no |  | The distribution configuration that Image Builder used to create this image. |
| `imageTestsConfiguration` | [ImageTestsConfiguration](shapes-1.md#imagetestsconfiguration) | no |  | The image test settings that Image Builder used when it created this image. |
| `dateCreated` | string | no |  | The date on which Image Builder created this image. |
| `outputResources` | [OutputResources](shapes-1.md#outputresources) | no |  | The output resources that Image Builder produces for this image. |
| `tags` | map<string, string> | no | length 1..50 | The tags that apply to this image. |
| `buildType` | [BuildType](shapes-1.md#buildtype) | no |  | Indicates the type of build that created this image. The build can be initiated in the following ways:<br>- USER_INITIATED – A manual pipeline build request.<br>- SCHEDULED – A pipeline build initiated by a cron expression in the Image Builder pipeline, or from EventBridge.<br>- IMPORT – A VM import created the image to use as the base image for the recipe.<br>- IMPORT_ISO – An ISO disk import created the image. |
| `imageSource` | [ImageSource](shapes-1.md#imagesource) | no |  | The origin of the base image that Image Builder used to build this image. |
| `scanState` | [ImageScanState](shapes-1.md#imagescanstate) | no |  | Contains information about the current state of scans for this image. |
| `imageScanningConfiguration` | [ImageScanningConfiguration](shapes-1.md#imagescanningconfiguration) | no |  | The settings that determine whether and how Amazon Inspector scans this image. |
| `deprecationTime` | timestamp | no |  | The time when deprecation occurs for an image resource. This can be a past or future date. |
| `lifecycleExecutionId` | string | no | pattern `^lce-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Identifies the last runtime instance of the lifecycle policy to take action on the image. |
| `executionRole` | string | no | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform workflow actions. |
| `workflows` | list<[WorkflowConfiguration](shapes-2.md#workflowconfiguration)> | no |  | The build, test, and distribution workflow configurations that are associated with the image. |
| `loggingConfiguration` | [ImageLoggingConfiguration](shapes-1.md#imageloggingconfiguration) | no |  | The logging configuration that's defined for the image. Image Builder uses the defined settings to direct execution log output during image creation. |

### ImageAggregation

- Kind: structure
- Contains vulnerability counts for a specific image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageBuildVersionArn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) that identifies the image for this aggregation. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | Counts by severity level for medium severity and higher level findings, plus a total for all of the findings for the specified image. |

### ImagePipeline

- Kind: structure
- Defines the automation configuration for building, testing, and distributing images. A pipeline references the resources that its builds use, such as the recipe and infrastructure configuration. It also holds the settings that control its builds, such as the schedule and custom workflows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the image pipeline. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the image pipeline. |
| `description` | string | no | length 1..1024 | The description of the image pipeline. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The platform of the image pipeline, inherited from the recipe that the pipeline uses. |
| `enhancedImageMetadataEnabled` | boolean | no |  | Specifies whether to collect additional information about the image being created, including the operating system (OS) version and package list. Defaults to `true`. |
| `imageRecipeArn` | string | no |  | The Amazon Resource Name (ARN) of the image recipe associated with this image pipeline. |
| `containerRecipeArn` | string | no |  | The Amazon Resource Name (ARN) of the container recipe that is used for this pipeline. |
| `infrastructureConfigurationArn` | string | no |  | The Amazon Resource Name (ARN) of the infrastructure configuration associated with this image pipeline. |
| `distributionConfigurationArn` | string | no |  | The Amazon Resource Name (ARN) of the distribution configuration associated with this image pipeline. |
| `imageTestsConfiguration` | [ImageTestsConfiguration](shapes-1.md#imagetestsconfiguration) | no |  | The image tests configuration of the image pipeline. |
| `schedule` | [Schedule](shapes-1.md#schedule) | no |  | The schedule of the image pipeline. |
| `status` | [PipelineStatus](shapes-1.md#pipelinestatus) | no |  | The status of the image pipeline. A disabled pipeline doesn't run on its schedule, but you can still start builds manually. Image Builder can also disable a pipeline automatically when consecutive scheduled builds fail. |
| `dateCreated` | string | no |  | The date on which this image pipeline was created. |
| `dateUpdated` | string | no |  | The date on which this image pipeline was last updated. |
| `dateLastRun` | string | no |  | The date on which this image pipeline was last run. |
| `lastRunStatus` | [ImageStatus](shapes-1.md#imagestatus) | no |  | The status of the last image that this pipeline built, such as `BUILDING`, `TESTING`, `FAILED`, or `AVAILABLE`. |
| `dateNextRun` | string | no |  | The next date when the pipeline is scheduled to run. |
| `tags` | map<string, string> | no | length 1..50 | The tags of this image pipeline. |
| `imageScanningConfiguration` | [ImageScanningConfiguration](shapes-1.md#imagescanningconfiguration) | no |  | The settings that determine whether and how Amazon Inspector scans the images that the pipeline creates. |
| `imageTags` | map<string, string> | no | length 1..50 | The tags that Image Builder applies to the Image Builder image resource that this pipeline's scheduled executions create. These tags don't apply to the output AMI. Builds that you start manually use the tags from the [StartImagePipelineExecution](https://docs.aws.amazon.com/imagebuilder/latest/APIReference/API_StartImagePipelineExecution.html) request instead. |
| `executionRole` | string | no | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform workflow actions. |
| `workflows` | list<[WorkflowConfiguration](shapes-2.md#workflowconfiguration)> | no |  | Contains the workflows that run for the image pipeline. |
| `loggingConfiguration` | [PipelineLoggingConfiguration](shapes-1.md#pipelineloggingconfiguration) | no |  | The CloudWatch Logs configuration for the pipeline: the log group for image build logs and the log group for pipeline execution logs. |
| `consecutiveFailures` | integer | no | range 0.. | Image Builder tracks the number of consecutive failures for scheduled pipeline executions and takes one of the following actions each time it runs on a schedule:<br>- If the pipeline execution is successful, the number of consecutive failures resets to zero.<br>- If the pipeline execution fails, Image Builder increments the number of consecutive failures. If the failure count reaches the limit defined in the AutoDisablePolicy, Image Builder disables the pipeline.<br>The consecutive failure count is also reset to zero under the following conditions:<br>- The pipeline runs manually and succeeds.<br>- The pipeline configuration is updated.<br>If the pipeline runs manually and fails, the count remains the same. The next scheduled run continues to increment where it left off before. |

### ImagePipelineAggregation

- Kind: structure
- Contains vulnerability counts for a specific image pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imagePipelineArn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-pipeline/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) that identifies the image pipeline for this aggregation. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | Counts by severity level for medium severity and higher level findings, plus a total for all of the findings for the specified image pipeline. |

### ImageRecipe

- Kind: structure
- An image recipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the image recipe. |
| `type` | [ImageType](shapes-1.md#imagetype) | no |  | The output image type. For an image recipe, this is always AMI. Container images are built from container recipes, a separate resource. This field isn't currently returned in responses. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the image recipe. |
| `description` | string | no | length 1..1024 | The description of the image recipe. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The platform of the image recipe. |
| `owner` | string | no | length 1..1024 | The owner of the image recipe. |
| `version` | string | no | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the image recipe. |
| `components` | list<[ComponentConfiguration](shapes-1.md#componentconfiguration)> | no | length 1.. | The components that are included in the image recipe. A recipe can contain a maximum of 20 build and test components in any combination, by default. This maximum is an adjustable quota. For more information, see [EC2 Image Builder endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/imagebuilder.html) in the Amazon Web Services General Reference. |
| `parentImage` | string | no | length 1..1024 | The base image for customizations specified in the image recipe. You can specify the parent image using one of the following options:<br>- AMI ID<br>- Image Builder image Amazon Resource Name (ARN)<br>- Amazon Web Services Systems Manager (SSM) Parameter Store Parameter, prefixed by `ssm:`, followed by the parameter name or ARN.<br>- Amazon Web Services Marketplace product ID |
| `blockDeviceMappings` | list<[InstanceBlockDeviceMapping](shapes-1.md#instanceblockdevicemapping)> | no |  | The block device mappings to apply when creating images from this recipe. |
| `dateCreated` | string | no |  | The date on which this image recipe was created. |
| `tags` | map<string, string> | no | length 1..50 | The tags of the image recipe. |
| `workingDirectory` | string | no | length 1..1024 | The working directory used during build and test workflows. If you don't specify a working directory, Image Builder uses `/tmp` for Linux and macOS build instances, and `C:/` for Windows build instances. |
| `additionalInstanceConfiguration` | [AdditionalInstanceConfiguration](shapes-2.md#additionalinstanceconfiguration) | no |  | Before you create a new AMI, Image Builder launches temporary Amazon EC2 instances to build and test your image configuration. Instance configuration adds a layer of control over those instances. You can define settings and add scripts to run when Image Builder launches your build instance. |
| `amiTags` | map<string, string> | no | length 1..50 | Tags that are applied to the AMI that Image Builder creates during the Build phase prior to image distribution. |
| `amiWatermarks` | list<string> | no | length 1..5 | The AMI watermark names attached to the output AMI from this recipe. AMI watermarks are lineage markers that automatically propagate to derivative AMIs when the source AMI is copied or distributed. |

### ImageScanFinding

- Kind: structure
- Contains details about a vulnerability scan finding that Amazon Inspector generated for an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccountId` | string | no | length 1..1024 | The Amazon Web Services account ID that's associated with the finding. |
| `imageBuildVersionArn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image build version that's associated with the finding. |
| `imagePipelineArn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws):image-pipeline/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the image pipeline that's associated with the finding. |
| `type` | string | no | length 1..1024 | The type of the finding. Image Builder looks for findings of the type `PACKAGE_VULNERABILITY` that apply to output images, and excludes other types. |
| `description` | string | no | length 1..1024 | The description of the finding. |
| `title` | string | no | length 1..1024 | The title of the finding. |
| `remediation` | [Remediation](shapes-1.md#remediation) | no |  | An object that contains the details about how to remediate the finding. |
| `severity` | string | no | length 1..1024 | The severity of the finding. For more information, see [Severity levels for Amazon Inspector findings](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-severity.html) in the Amazon Inspector User Guide. |
| `firstObservedAt` | timestamp | no |  | The date and time when the finding was first observed. |
| `updatedAt` | timestamp | no |  | The timestamp when the finding was last updated. |
| `inspectorScore` | double | no | range 0.. | The score that Amazon Inspector assigned for the finding. |
| `inspectorScoreDetails` | [InspectorScoreDetails](shapes-1.md#inspectorscoredetails) | no |  | An object that contains details of the Amazon Inspector score. |
| `packageVulnerabilityDetails` | [PackageVulnerabilityDetails](shapes-2.md#packagevulnerabilitydetails) | no |  | An object that contains the details of a package vulnerability finding. |
| `fixAvailable` | string | no | length 1..1024 | Details about whether a fix is available for any of the packages that are identified in the finding through a version update. Valid values include:<br>- `YES` – A fix is available for all of the packages identified in the finding.<br>- `NO` – No fix is available.<br>- `PARTIAL` – A fix is available for some, but not all, of the packages identified in the finding. |

### ImageScanFindingAggregation

- Kind: structure
- This returns exactly one type of aggregation, based on the filter that Image Builder applies in its API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountAggregation` | [AccountAggregation](shapes-2.md#accountaggregation) | no |  | Returns an object that contains severity counts based on an account ID. |
| `imageAggregation` | [ImageAggregation](shapes-2.md#imageaggregation) | no |  | Returns an object that contains severity counts based on the Amazon Resource Name (ARN) for a specific image. |
| `imagePipelineAggregation` | [ImagePipelineAggregation](shapes-2.md#imagepipelineaggregation) | no |  | Returns an object that contains severity counts based on an image pipeline ARN. |
| `vulnerabilityIdAggregation` | [VulnerabilityIdAggregation](shapes-2.md#vulnerabilityidaggregation) | no |  | Returns an object that contains severity counts based on vulnerability ID. |

### InfrastructureConfiguration

- Kind: structure
- Details of the infrastructure configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the infrastructure configuration. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the infrastructure configuration. |
| `description` | string | no | length 1..1024 | The description of the infrastructure configuration. |
| `instanceTypes` | list<string> | no |  | The instance types of the infrastructure configuration. |
| `instanceProfileName` | string | no | length 1..256; pattern `^[\w+=,.@-]+$` | The instance profile of the infrastructure configuration. |
| `securityGroupIds` | list<string> | no |  | The security group IDs of the infrastructure configuration. |
| `subnetId` | string | no | length 1..1024 | The subnet ID of the infrastructure configuration. |
| `logging` | [Logging](shapes-1.md#logging) | no |  | The logging configuration of the infrastructure configuration. When you configure S3 logs, Image Builder writes logs from the build and test process to the specified bucket under the key prefix. |
| `keyPair` | string | no | length 1..1024 | The Amazon EC2 key pair of the infrastructure configuration. |
| `terminateInstanceOnFailure` | boolean | no |  | Indicates whether Image Builder terminates the build and test instances when the image build fails. When `false`, Image Builder retains the instance so that you can debug it. |
| `snsTopicArn` | string | no | length 1..1024 | The Amazon Resource Name (ARN) of the SNS topic to which Image Builder sends image build event notifications. Specify a standard topic. Image Builder doesn't support FIFO topics.<br>Note:<br>EC2 Image Builder can't send notifications to SNS topics that are encrypted using keys from other accounts. If your SNS topic is encrypted, the key must be owned by the same account that owns your Image Builder resources. |
| `dateCreated` | string | no |  | The date on which the infrastructure configuration was created. |
| `dateUpdated` | string | no |  | The date on which the infrastructure configuration was last updated. |
| `resourceTags` | map<string, string> | no | length 1..30 | The metadata tags assigned to the Amazon EC2 build and test instances that Image Builder launches during image creation. |
| `instanceMetadataOptions` | [InstanceMetadataOptions](shapes-1.md#instancemetadataoptions) | no |  | The instance metadata option settings for the infrastructure configuration. |
| `tags` | map<string, string> | no | length 1..50 | The tags of the infrastructure configuration. |
| `placement` | [Placement](shapes-2.md#placement) | no |  | The instance placement settings that define where the build and test instances that Image Builder launches during image creation run. These settings don't affect instances that you launch from the output image. |
| `terminateInstanceOnCompletion` | boolean | no |  | Specifies whether Image Builder terminates build and test instances when image creation ends without a failure. |
| `parentInstance` | [ParentInstanceConfiguration](shapes-1.md#parentinstanceconfiguration) | no |  | The Amazon EC2 Auto Scaling group that Image Builder takes the build instance from, instead of launching a new instance. This applies only to the build phase. |

### InfrastructureConfigurationSummary

- Kind: structure
- Contains a high-level summary of an infrastructure configuration, including the environment settings that Image Builder uses to build and test images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the infrastructure configuration. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the infrastructure configuration. |
| `description` | string | no | length 1..1024 | The description of the infrastructure configuration. |
| `dateCreated` | string | no |  | The date on which the infrastructure configuration was created. |
| `dateUpdated` | string | no |  | The date on which the infrastructure configuration was last updated. |
| `resourceTags` | map<string, string> | no | length 1..30 | The metadata tags assigned to the Amazon EC2 build and test instances that Image Builder launches during image creation. |
| `tags` | map<string, string> | no | length 1..50 | The tags of the infrastructure configuration. |
| `instanceTypes` | list<string> | no |  | The instance types of the infrastructure configuration. |
| `instanceProfileName` | string | no | length 1..256; pattern `^[\w+=,.@-]+$` | The instance profile of the infrastructure configuration. |
| `placement` | [Placement](shapes-2.md#placement) | no |  | The instance placement settings that define where the build and test instances that Image Builder launches during image creation run. These settings don't affect instances that you launch from the output image. |

### PackageVulnerabilityDetails

- Kind: structure
- Information about package vulnerability findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vulnerabilityId` | string | yes |  | A unique identifier for this vulnerability. |
| `vulnerablePackages` | list<[VulnerablePackage](shapes-2.md#vulnerablepackage)> | no |  | The packages that this vulnerability impacts. |
| `source` | string | no | length 1..1024 | The source of the vulnerability information. |
| `cvss` | list<[CvssScore](shapes-1.md#cvssscore)> | no |  | The CVSS scores for the vulnerability in this finding, as published by the vulnerability sources. Sources include NVD and the operating system vendor, and scores can span CVSS versions. |
| `relatedVulnerabilities` | list<string> | no |  | Vulnerabilities that are often related to the findings for the package. |
| `sourceUrl` | string | no | length 1..1024 | A link to the source of the vulnerability information. |
| `vendorSeverity` | string | no | length 1..1024 | The severity that the vendor assigned to this vulnerability type. |
| `vendorCreatedAt` | timestamp | no |  | The date and time when this vulnerability was first added to the vendor's database. |
| `vendorUpdatedAt` | timestamp | no |  | The date and time when the vendor last updated this vulnerability in their database. |
| `referenceUrls` | list<string> | no | length 1.. | Links to web pages that contain details about the vulnerabilities that Amazon Inspector identified for the package. |

### Placement

- Kind: structure
- By default, EC2 instances run on shared tenancy hardware. This means that multiple Amazon Web Services accounts might share the same physical hardware. When you use dedicated hardware, the physical server that hosts your instances is dedicated to your Amazon Web Services account. Instance placement settings contain the details for the physical hardware where instances that Image Builder launches during image creation will run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availabilityZone` | string | no | length 1..1024 | The Availability Zone where your build and test instances will launch. |
| `tenancy` | [TenancyType](shapes-2.md#tenancytype) | no |  | The tenancy of the instance. An instance with a tenancy of `dedicated` runs on single-tenant hardware. An instance with a tenancy of `host` runs on a Dedicated Host.<br>If tenancy is set to `host`, then you can optionally specify one target for placement – either host ID or host resource group ARN. If automatic placement is enabled for your host, and you don't specify any placement target, Amazon EC2 will try to find an available host for your build and test instances. |
| `hostId` | string | no | length 1..1024 | The ID of the Dedicated Host on which build and test instances run. This only applies if `tenancy` is `host`. |
| `hostResourceGroupArn` | string | no | length 1..1024 | The Amazon Resource Name (ARN) of the host resource group in which to launch build and test instances. This only applies if `tenancy` is `host`. |

### SeverityCounts

- Kind: structure
- Includes counts by severity level for medium severity and higher level findings, plus a total for all of the findings for the specified filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `all` | long | no |  | The total number of findings across all severity levels for the specified filter. |
| `critical` | long | no |  | The number of critical severity findings for the specified filter. |
| `high` | long | no |  | The number of high severity findings for the specified filter. |
| `medium` | long | no |  | The number of medium severity findings for the specified filter. |

### SsmParameterConfiguration

- Kind: structure
- Configuration for a single Parameter in the Amazon Web Services Systems Manager (SSM) Parameter Store in a given Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amiAccountId` | string | no | pattern `^[0-9]{12}$` | Specify the account that will own the Parameter in a given Region. During distribution, this account must be specified in distribution settings as a target account for the Region. |
| `parameterName` | string | yes | length 1..1011; pattern `^[a-zA-Z0-9_.\-\/]+$` | This is the name of the Parameter in the target Region or account. The image distribution creates the Parameter if it doesn't already exist. Otherwise, it updates the parameter. |
| `dataType` | [SsmParameterDataType](shapes-2.md#ssmparameterdatatype) | no |  | The type of value the parameter contains. We recommend the `aws:ec2:image` data type. |

### SsmParameterDataType

- Kind: enum

| Value | Description |
|---|---|
| `text` |  |
| `aws:ec2:image` |  |

### SystemsManagerAgent

- Kind: structure
- Contains settings for the Systems Manager agent on your build instance. This setting applies to Linux and macOS build instances only. Requests that set it for a recipe with a Windows base image are rejected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uninstallAfterBuild` | boolean | no |  | Specifies whether the Systems Manager agent is removed from your final build image before Image Builder creates the new AMI. If `true`, the agent is removed. If `false`, the agent is kept, so that it's included in the AMI. If you don't set this property, Image Builder removes the agent only if Image Builder installed the agent during the build. An agent that was pre-installed on the base image is kept. |

### TargetContainerRepository

- Kind: structure
- The container repository where the output container image is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | [ContainerRepositoryService](shapes-1.md#containerrepositoryservice) | yes |  | Specifies the service in which this image was registered. |
| `repositoryName` | string | yes | length 1..1024 | The name of the container repository where the output container image is stored. Provide the repository name only (a namespace path such as `team-a/my-repo` is allowed, but not the registry hostname). |

### TenancyType

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `dedicated` |  |
| `host` |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- You have attempted too many requests for the specific operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### VulnerabilityIdAggregation

- Kind: structure
- Includes counts of image and pipeline resource findings by vulnerability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vulnerabilityId` | string | no | length 1..1024 | The vulnerability Id for this set of counts. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | Counts by severity level for medium severity and higher level findings, plus a total for all of the findings for the specified vulnerability. |

### VulnerablePackage

- Kind: structure
- Information about a vulnerable package that Amazon Inspector identifies in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..1024 | The name of the vulnerable package. |
| `version` | string | no | length 1..1024 | The version of the vulnerable package. |
| `sourceLayerHash` | string | no |  | The source layer hash of the vulnerable package. |
| `epoch` | integer | no |  | The epoch of the vulnerable package. |
| `release` | string | no | length 1..1024 | The release of the vulnerable package. |
| `arch` | string | no |  | The architecture of the vulnerable package. |
| `packageManager` | string | no | length 1..1024 | The package manager of the vulnerable package. |
| `filePath` | string | no | length 1..1024 | The file path of the vulnerable package. |
| `fixedInVersion` | string | no | length 1..1024 | The version of the package that contains the vulnerability fix. |
| `remediation` | string | no | length 1..1024 | The code to run in your environment to update packages with a fix available. |

### WindowsConfiguration

- Kind: structure
- Windows-specific configuration settings for an ISO import, including the edition to install from a multi-edition Windows ISO file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageIndex` | long | yes | range 1..4294967295 | The 1-based index that specifies which Windows edition to install from a multi-edition Windows ISO file. A Windows ISO can contain a `.wim` file with multiple image indexes, each representing a different edition. |

### Workflow

- Kind: structure
- Defines a process that Image Builder runs during the build, test, or distribution stage of the image creation process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the workflow resource. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the workflow resource. |
| `version` | string | no | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The workflow resource version. Workflow resources are immutable. To make a change, you can clone a workflow or create a new version. |
| `description` | string | no | length 1..1024 | The description of the workflow. |
| `changeDescription` | string | no | length 1..1024 | Describes what change has been made in this version of the workflow, or what makes this version different from other versions of the workflow. |
| `type` | [WorkflowType](shapes-2.md#workflowtype) | no |  | The image creation stage that the workflow applies to. |
| `state` | [WorkflowState](shapes-2.md#workflowstate) | no |  | Describes the current status of the workflow and the reason for that status. |
| `owner` | string | no | length 1..1024 | The owner of the workflow resource. |
| `data` | string | no |  | Contains the YAML document content for the workflow. |
| `kmsKeyId` | string | no | length 1..1024 | The KMS key identifier used to encrypt the workflow resource. This can be either the Key ARN or the Alias ARN. For more information, see [Key identifiers (KeyId)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) in the Key Management Service Developer Guide. |
| `dateCreated` | string | no |  | The timestamp when Image Builder created the workflow resource. |
| `tags` | map<string, string> | no | length 1..50 | The tags that apply to the workflow resource. |
| `parameters` | list<[WorkflowParameterDetail](shapes-2.md#workflowparameterdetail)> | no |  | An array of input parameters that the image workflow uses to control actions or configure settings. |

### WorkflowConfiguration

- Kind: structure
- Contains control settings and configurable inputs for a workflow resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowArn` | string | yes | pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/(?:(?:([0-9]+\|x)\.([0-9]+\|x)\.([0-9]+\|x))\|(?:[0-9]+\.[0-9]+\.[0-9]+/[0-9]+))$` | The Amazon Resource Name (ARN) of the workflow resource. |
| `parameters` | list<[WorkflowParameter](shapes-2.md#workflowparameter)> | no | length 1.. | Contains parameter values for each of the parameters that the workflow document defined for the workflow resource. |
| `parallelGroup` | string | no | length 1..100; pattern `^[A-Za-z0-9][A-Za-z0-9-_+#]{0,99}$` | Test workflows are defined within named runtime groups called parallel groups. The parallel group is the named group that contains this test workflow. Test workflows within a parallel group can run at the same time. Image Builder starts up to five test workflows in the group at the same time, and starts additional workflows as others complete, until all workflows in the group have completed. This field only applies for test workflows. |
| `onFailure` | [OnWorkflowFailure](shapes-1.md#onworkflowfailure) | no |  | The action to take if the workflow fails. With `CONTINUE`, a failed workflow is logged and image creation proceeds to the next workflow. If you don't set a value, the image build fails when the workflow fails. You can only set this property for test workflows. |

### WorkflowExecutionMetadata

- Kind: structure
- Metadata that includes details and status from this runtime instance of the workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowBuildVersionArn` | string | no | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the workflow resource build version that ran. |
| `workflowExecutionId` | string | no | pattern `^wf-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Unique identifier that Image Builder assigns to keep track of runtime resources each time it runs a workflow. |
| `type` | [WorkflowType](shapes-2.md#workflowtype) | no |  | Indicates what type of workflow that Image Builder ran for this runtime instance of the workflow. |
| `status` | [WorkflowExecutionStatus](shapes-2.md#workflowexecutionstatus) | no |  | The current runtime status for this workflow. |
| `message` | string | no | length 0..500 | The runtime output message from the workflow, if applicable. |
| `totalStepCount` | integer | no | model default `0` | The total number of steps that the workflow document defines for this runtime instance of the workflow. Image Builder sets this count before any steps run. The sum of succeeded, skipped, and failed steps only reaches this total if every step finishes in one of those states. |
| `totalStepsSucceeded` | integer | no | model default `0` | A runtime count for the number of steps in the workflow that ran successfully. |
| `totalStepsFailed` | integer | no | model default `0` | A runtime count for the number of steps in the workflow that failed. |
| `totalStepsSkipped` | integer | no | model default `0` | A runtime count for the number of steps in the workflow that were skipped. |
| `startTime` | string | no |  | The timestamp when the runtime instance of this workflow started. |
| `endTime` | string | no |  | The timestamp when this runtime instance of the workflow finished. |
| `parallelGroup` | string | no | length 1..100; pattern `^[A-Za-z0-9][A-Za-z0-9-_+#]{0,99}$` | The name of the test group that included the test workflow resource at runtime. |
| `retried` | boolean | no |  | Indicates whether a retry of the image build superseded this runtime instance of the workflow. When you retry a failed image build, Image Builder sets this flag to `true` on the original workflow executions that the retry re-ran. |

### WorkflowExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SKIPPED` |  |
| `RUNNING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `ROLLBACK_IN_PROGRESS` |  |
| `ROLLBACK_COMPLETED` |  |
| `CANCELLED` |  |

### WorkflowParameter

- Kind: structure
- Contains a key/value pair that sets the named workflow parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[^\x00]+$` | The name of the workflow parameter to set. |
| `value` | list<string> | yes |  | Sets the value for the named workflow parameter. |

### WorkflowParameterDetail

- Kind: structure
- Defines a parameter that's used to provide configuration details for the workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[^\x00]+$` | The name of this input parameter. |
| `type` | string | yes | length 1..20; pattern `^string\|integer\|boolean\|stringList$` | The type of input this parameter provides. Supported values are `string`, `integer`, `boolean`, and `stringList`. |
| `defaultValue` | list<string> | no |  | The default value of this parameter if no input is provided. |
| `description` | string | no | length 0..1024; pattern `^[^\x00]+$` | Describes this parameter. |

### WorkflowState

- Kind: structure
- A group of fields that describe the current status of the workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [WorkflowStatus](shapes-2.md#workflowstatus) | no |  | The current state of the workflow. |
| `reason` | string | no | length 1..1024 | Describes how or why the workflow changed state. |

### WorkflowStatus

- Kind: enum

| Value | Description |
|---|---|
| `DEPRECATED` |  |

### WorkflowStepActionType

- Kind: enum

| Value | Description |
|---|---|
| `RESUME` |  |
| `STOP` |  |

### WorkflowStepExecution

- Kind: structure
- Contains runtime details for a workflow step that has paused at a `WaitForAction` step, and is waiting for you to send an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stepExecutionId` | string | no | pattern `^step-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Uniquely identifies the workflow step that ran for the associated image build version. |
| `imageBuildVersionArn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the image build version that ran the workflow. |
| `workflowExecutionId` | string | no | pattern `^wf-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Uniquely identifies the runtime instance of the workflow that contains the workflow step that ran for the associated image build version. |
| `workflowBuildVersionArn` | string | no | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the workflow resource that ran. |
| `name` | string | no | pattern `^[A-Za-z][A-Za-z0-9-_]{1,99}$` | The name of the workflow step. |
| `action` | string | no | pattern `^[A-Za-z][A-Za-z0-9-_]{1,99}$` | The name of the step action. |
| `startTime` | string | no |  | The timestamp when the workflow step started. |

### WorkflowStepExecutionRollbackStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `COMPLETED` |  |
| `SKIPPED` |  |
| `FAILED` |  |

### WorkflowStepExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SKIPPED` |  |
| `RUNNING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `CANCELLED` |  |

### WorkflowStepMetadata

- Kind: structure
- Runtime details and status for the workflow step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stepExecutionId` | string | no | pattern `^step-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | A unique identifier for the workflow step, assigned at runtime. |
| `name` | string | no | pattern `^[A-Za-z][A-Za-z0-9-_]{1,99}$` | The name of the workflow step. |
| `description` | string | no | length 0..500 | Description of the workflow step. |
| `action` | string | no | pattern `^[A-Za-z][A-Za-z0-9-_]{1,99}$` | The step action name. |
| `status` | [WorkflowStepExecutionStatus](shapes-2.md#workflowstepexecutionstatus) | no |  | Runtime status for the workflow step. |
| `rollbackStatus` | [WorkflowStepExecutionRollbackStatus](shapes-2.md#workflowstepexecutionrollbackstatus) | no |  | Reports on the rollback status of the step, if applicable. |
| `message` | string | no | length 0..500 | Detailed output message that the workflow step provides at runtime. |
| `inputs` | string | no |  | Input parameters that Image Builder provides for the workflow step, as a JSON-encoded string. |
| `outputs` | string | no |  | The output values that the workflow step produced for this runtime instance of the workflow, as a JSON-encoded string. For example, a step that launches an instance outputs the instance ID. If the step failed, this field contains the error message. |
| `startTime` | string | no |  | The timestamp when the workflow step started. |
| `endTime` | string | no |  | The timestamp when the workflow step finished. |
| `attemptNumber` | integer | no | range 1.. | The current attempt number for the workflow step. The first run is attempt one. The number increases by one for each retry. |
| `maxAttempts` | integer | no | range 1.. | The maximum number of attempts allowed for the workflow step, based on the retry configuration in the workflow document. If the step doesn't configure retries, the maximum is one attempt. |

### WorkflowSummary

- Kind: structure
- Contains metadata about the workflow resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the workflow resource. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the workflow. |
| `version` | string | no | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the workflow. |
| `description` | string | no | length 1..1024 | Describes the workflow. |
| `changeDescription` | string | no | length 1..1024 | The change description for the current version of the workflow resource. |
| `type` | [WorkflowType](shapes-2.md#workflowtype) | no |  | The image creation stage that this workflow applies to. |
| `owner` | string | no | length 1..1024 | The owner of the workflow resource. |
| `state` | [WorkflowState](shapes-2.md#workflowstate) | no |  | Describes the current state of the workflow resource. |
| `dateCreated` | string | no |  | The original creation date of the workflow resource. |
| `tags` | map<string, string> | no | length 1..50 | Contains a list of tags that are defined for the workflow. |

### WorkflowType

- Kind: enum

| Value | Description |
|---|---|
| `BUILD` |  |
| `TEST` |  |
| `DISTRIBUTION` |  |

### WorkflowVersion

- Kind: structure
- Contains details about this version of the workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The Amazon Resource Name (ARN) of the workflow resource. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the workflow. |
| `version` | string | no | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The semantic version of the workflow resource. The format includes three nodes: \<major>.\<minor>.\<patch>. |
| `description` | string | no | length 1..1024 | Describes the workflow. |
| `type` | [WorkflowType](shapes-2.md#workflowtype) | no |  | The image creation stage that this workflow applies to. |
| `owner` | string | no | length 1..1024 | The owner of the workflow resource. |
| `dateCreated` | string | no |  | The timestamp when Image Builder created the workflow version. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
