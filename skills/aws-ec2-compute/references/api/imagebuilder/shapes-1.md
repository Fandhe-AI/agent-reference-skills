---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json
---

# EC2 Image Builder data types (imagebuilder) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `imagebuilder`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json#L760-L770 (shape `ComponentFormat`, lines 760-770 of the model file, verbatim):

```json
    "com.amazonaws.imagebuilder#ComponentFormat": {
      "type": "enum",
      "members": {
        "SHELL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SHELL"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have permissions to perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Ami

- Kind: structure
- Details of an Amazon EC2 AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | no | length 1..1024 | The Amazon Web Services Region of the Amazon EC2 AMI. |
| `image` | string | no | length 1..1024 | The AMI ID of the Amazon EC2 AMI. |
| `name` | string | no | length 1..1024 | The name of the Amazon EC2 AMI. |
| `description` | string | no | length 1..1024 | The description of the Amazon EC2 AMI. Minimum and maximum length are in characters. |
| `state` | [ImageState](shapes-1.md#imagestate) | no |  | The state of the AMI, which includes the status and, if applicable, the reason for that status. |
| `accountId` | string | no | length 1..1024 | The account ID of the owner of the AMI. |

### AmiDistributionConfiguration

- Kind: structure
- Define and configure the output AMIs of the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..127; pattern `^[-_A-Za-z0-9{][-_A-Za-z0-9\s:{}\.]+[-_A-Za-z0-9}]$` | The name of the output AMI. The name must include the `{{ imagebuilder:buildDate }}` dynamic tag so that each build produces a uniquely named AMI. If you don't specify a name, Image Builder names the output AMI with the image name followed by the build timestamp, for example `my-image 2022-10-26T22-30-05.912619Z`. |
| `description` | string | no | length 1..1024 | The description to apply to the distributed AMI. Image Builder sets this as the output AMI's description in each target Region and account. If you don't specify a description, the AMI in the build Region uses the image recipe's description, if the recipe has one. Copies distributed to other Regions and accounts don't receive a default description. |
| `targetAccountIds` | list<string> | no | length 1..1536 | The Amazon Web Services account IDs to distribute the AMI to in this Region. Each listed account receives its own copy of the output AMI. If you don't specify accounts, Image Builder distributes the AMI only to your own account. |
| `amiTags` | map<string, string> | no | length 1..50 | The tags to apply to AMIs distributed to this Region. |
| `kmsKeyId` | string | no | length 1..1024 | The Amazon Resource Name (ARN) that uniquely identifies the KMS key used to encrypt the distributed image. This can be either the Key ARN or the Alias ARN. For more information, see [Key identifiers (KeyId)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) in the Key Management Service Developer Guide. |
| `launchPermission` | [LaunchPermissionConfiguration](shapes-1.md#launchpermissionconfiguration) | no |  | Launch permissions can be used to configure which Amazon Web Services accounts can use the AMI to launch instances. |

### AutoDisablePolicy

- Kind: structure
- Defines the rules by which an image pipeline is automatically disabled when it fails. By default, if the schedule doesn't include an auto-disable policy, Image Builder disables the pipeline after 5 consecutive failed scheduled builds.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `failureCount` | integer | yes | range 1..10 | The number of consecutive scheduled image pipeline executions that must fail before Image Builder automatically disables the pipeline. |

### AutoScalingGroupConfiguration

- Kind: structure
- Identifies the Amazon EC2 Auto Scaling group that Image Builder takes the build instance from, and how long Image Builder waits when the group has no instance available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..1024 | The name of the Auto Scaling group, in the same account and Amazon Web Services Region as the infrastructure configuration. To specify a group, you must have permissions to describe it. |
| `capacityWaitTimeoutSeconds` | integer | no | range 0..3600 | The number of seconds that Image Builder waits for an instance to become available in the group before the build fails. If you set this value to 0 or omit it, the build fails as soon as the group has no instance available. |

### BuildType

- Kind: enum

| Value | Description |
|---|---|
| `USER_INITIATED` |  |
| `SCHEDULED` |  |
| `IMPORT` |  |
| `IMPORT_ISO` |  |

### CallRateLimitExceededException

- Kind: structure (error, client, HTTP 429)
- You have exceeded the permitted request rate for the Amazon EC2 APIs that Image Builder calls on your behalf. Retry with an increasing or variable delay between requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClientException

- Kind: structure (error, client, HTTP 400)
- A generic client error. This error usually indicates that the request failed a validation check, such as when a downstream service rejects a configured value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Component

- Kind: structure
- A detailed view of a component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the component. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the component. |
| `version` | string | no | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the component. |
| `description` | string | no | length 1..1024 | The description of the component. |
| `changeDescription` | string | no | length 1..1024 | Describes what change has been made in this version of the component, or what makes this version different from other versions of the component. |
| `type` | [ComponentType](shapes-1.md#componenttype) | no |  | The component type specifies whether Image Builder uses the component to build the image or only to test it. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The operating system platform of the component. |
| `supportedOsVersions` | list<string> | no | length 1..25 | The operating system (OS) version supported by the component. If the OS information is available, Image Builder performs a prefix match against the base image OS version during image recipe creation. |
| `state` | [ComponentState](shapes-1.md#componentstate) | no |  | Describes the current status of the component. |
| `parameters` | list<[ComponentParameterDetail](shapes-1.md#componentparameterdetail)> | no |  | Contains parameter details for each of the parameters that the component document defined for the component. |
| `owner` | string | no | length 1..1024 | The owner of the component. The value is your account ID for components that you own, the sharing account's ID for shared components, or `Amazon`, `ThirdParty`, or `AWSMarketplace`. |
| `data` | string | no |  | Component data contains the YAML document content for the component. |
| `kmsKeyId` | string | no | length 1..1024 | The KMS key identifier used to encrypt the component. This can be either the Key ARN or the Alias ARN. For more information, see [Key identifiers (KeyId)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) in the Key Management Service Developer Guide. |
| `encrypted` | boolean | no |  | Indicates whether the component data is encrypted at rest. Image Builder encrypts all component data at rest, so this value is always `true`. This field is retained for backward compatibility. |
| `dateCreated` | string | no |  | The date that Image Builder created the component. |
| `tags` | map<string, string> | no | length 1..50 | The tags that apply to the component. |
| `publisher` | string | no | length 1..1024 | Contains the name of the publisher if this is a third-party component. Otherwise, this property is empty. |
| `obfuscate` | boolean | no | model default `false` | Indicates whether component source is hidden from view in the console, and from component detail results for API, CLI, or SDK operations. |
| `productCodes` | list<[ProductCodeListItem](shapes-1.md#productcodelistitem)> | no |  | Contains product codes that are used for billing purposes for Amazon Web Services Marketplace components. |

### ComponentConfiguration

- Kind: structure
- Configuration details of the component. You can specify each component only once in a recipe, regardless of version. Components with a status of `DEPRECATED` or `DISABLED` can't be added to new recipes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `componentArn` | string | yes | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/(?:(?:([0-9]+\|x)\.([0-9]+\|x)\.([0-9]+\|x))\|(?:[0-9]+\.[0-9]+\.[0-9]+/[0-9]+))$` | The Amazon Resource Name (ARN) of the component. You can specify a build version ARN, or a component version ARN whose version segments can use `x` wildcards, for example `1.x.x`. |
| `parameters` | list<[ComponentParameter](shapes-1.md#componentparameter)> | no | length 1.. | A group of parameter settings that Image Builder uses to configure the component for a specific recipe. You must supply a value for every component parameter that has no default value, and you can only supply parameters that the component defines. |

### ComponentFailureContext

- Kind: structure
- Contains details about the component that caused the image creation process to fail. The details identify the first step that failed when the component ran.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `componentArn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):component/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the component build version that failed. |
| `phaseName` | string | no | length 1..1024 | The name of the phase in the component document where the failure occurred, such as `build`, `validate`, or `test`. |
| `stepName` | string | no | length 1..1024 | The name of the step in the component document that failed. |
| `action` | string | no | length 1..1024 | The action that the failed step runs, for example `ExecuteBash`. |
| `errorMessage` | string | no | length 1..384000 | The error message from the step that failed. Image Builder truncates messages that are longer than 1024 characters. The component log in Amazon CloudWatch Logs contains the full output. |

### ComponentFormat

- Kind: enum

| Value | Description |
|---|---|
| `SHELL` |  |

### ComponentParameter

- Kind: structure
- Contains a key/value pair that sets the named component parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256; pattern `^[^\x00]+$` | The name of the component parameter to set. |
| `value` | list<string> | yes |  | Sets the value for the named component parameter. |

### ComponentParameterDetail

- Kind: structure
- Defines a parameter that is used to provide configuration details for the component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256; pattern `^[^\x00]+$` | The name of this input parameter. |
| `type` | string | yes | length 1..20; pattern `^String\|Integer\|Boolean\|StringList$` | The type of input this parameter provides. The currently supported value is "string". |
| `defaultValue` | list<string> | no |  | The default value of this parameter if no input is provided. |
| `description` | string | no | length 1..1024; pattern `^[^\x00]+$` | Describes this parameter. |

### ComponentState

- Kind: structure
- A group of fields that describe the current status of components.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ComponentStatus](shapes-1.md#componentstatus) | no |  | The current state of the component. Components with a status of `DEPRECATED` or `DISABLED` can't be added to new recipes. |
| `reason` | string | no | length 1..1024 | Describes how or why the component changed state. |

### ComponentStatus

- Kind: enum

| Value | Description |
|---|---|
| `DEPRECATED` |  |
| `DISABLED` |  |
| `ACTIVE` |  |

### ComponentSummary

- Kind: structure
- A high-level summary of a component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the component. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the component. |
| `version` | string | no | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the component. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The operating system platform of the component. |
| `supportedOsVersions` | list<string> | no | length 1..25 | The operating system (OS) version that the component supports. If the OS information is available, Image Builder performs a prefix match against the base image OS version during image recipe creation. |
| `state` | [ComponentState](shapes-1.md#componentstate) | no |  | Describes the current status of the component. |
| `type` | [ComponentType](shapes-1.md#componenttype) | no |  | The component type specifies whether Image Builder uses the component to build the image or only to test it. |
| `owner` | string | no | length 1..1024 | The owner of the component. The value is your account ID for components that you own, the sharing account's ID for shared components, or `Amazon`, `ThirdParty`, or `AWSMarketplace`. |
| `description` | string | no | length 1..1024 | The description of the component. |
| `changeDescription` | string | no | length 1..1024 | The change description for this version of the component. |
| `dateCreated` | string | no |  | The date that Image Builder created this version of the component. |
| `tags` | map<string, string> | no | length 1..50 | The tags that apply to the component. |
| `publisher` | string | no | length 1..1024 | Contains the name of the publisher if this is a third-party component. Otherwise, this property is empty. |
| `obfuscate` | boolean | no | model default `false` | Indicates whether component source is hidden from view in the console, and from component detail results for API, CLI, or SDK operations. |

### ComponentType

- Kind: enum

| Value | Description |
|---|---|
| `BUILD` |  |
| `TEST` |  |

### ComponentVersion

- Kind: structure
- The defining characteristics of a specific version of a component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the component.<br>Note:<br>Semantic versioning is included in each object's Amazon Resource Name (ARN), at the level that applies to that object as follows:<br>- Versionless ARNs and Name ARNs do not include specific values in any of the nodes. The nodes are either left off entirely, or they are specified as wildcards, for example: x.x.x.<br>- Version ARNs have only the first three nodes: \<major>.\<minor>.\<patch><br>- Build version ARNs have all four nodes, and point to a specific build for a specific version of an object. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the component. |
| `version` | string | no | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The semantic version of the component.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.<br>Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as 1.0.0, or a date, such as 2021.01.01.<br>Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard must also be wildcards. |
| `description` | string | no | length 1..1024 | The description of the component. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The platform of the component. |
| `supportedOsVersions` | list<string> | no | length 1..25 | The operating system (OS) version supported by the component. If OS information is available, Image Builder performs a prefix match against the base image OS version during image recipe creation. |
| `type` | [ComponentType](shapes-1.md#componenttype) | no |  | The type of the component denotes whether the component is used to build the image or only to test it. |
| `owner` | string | no | length 1..1024 | The owner of the component. The value is your account ID for components that you own, the sharing account's ID for shared components, or `Amazon`, `ThirdParty`, or `AWSMarketplace`. |
| `dateCreated` | string | no |  | The date that the component was created. |
| `status` | [ComponentStatus](shapes-1.md#componentstatus) | no |  | Describes the current status of the component version. |
| `productCodes` | list<[ProductCodeListItem](shapes-1.md#productcodelistitem)> | no |  | Contains product codes that are used for billing purposes for Amazon Web Services Marketplace components. |

### Container

- Kind: structure
- Details of the container images that are output resources of an image build in a given Amazon Web Services Region: the Region, and the URIs of the container images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | no | length 1..1024 | Containers and container images are Region-specific. This is the Region context for the container. |
| `imageUris` | list<string> | no |  | A list of URIs for containers created in the context Region. |

### ContainerRecipeSummary

- Kind: structure
- A summary of a container recipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the container recipe. |
| `containerType` | [ContainerType](shapes-1.md#containertype) | no |  | Specifies the type of container, such as "Docker". |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the container recipe. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The system platform for the container. Container recipes support only the Linux and Windows platforms. |
| `owner` | string | no | length 1..1024 | The owner of the container recipe. |
| `parentImage` | string | no | length 1..1024 | The base image for the container recipe. |
| `dateCreated` | string | no |  | The date when this container recipe was created. |
| `instanceImage` | string | no | length 1..1024 | The base image for a container build and test instance. This can contain an AMI ID or it can specify an Amazon Web Services Systems Manager (SSM) Parameter Store Parameter, prefixed by `ssm:`, followed by the parameter name or ARN.<br>If not specified, Image Builder uses the appropriate ECS-optimized AMI as a base image. |
| `tags` | map<string, string> | no | length 1..50 | Tags that are attached to the container recipe. |

### ContainerRepositoryService

- Kind: enum

| Value | Description |
|---|---|
| `ECR` |  |

### ContainerType

- Kind: enum

| Value | Description |
|---|---|
| `DOCKER` |  |

### CvssScore

- Kind: structure
- A CVSS score for the vulnerability, as published by the vulnerability source. Sources include the National Vulnerability Database (NVD) and the operating system vendor's security feed. A finding can include CVSS scores from multiple sources and CVSS versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseScore` | double | no | range 0.. | The CVSS base score. |
| `scoringVector` | string | no | length 1..1024 | The vector string of the CVSS score. |
| `version` | string | no | length 1..1024 | The CVSS version that generated the score. |
| `source` | string | no | length 1..1024 | The source of the CVSS score. |

### CvssScoreAdjustment

- Kind: structure
- Details about an adjustment that Amazon Inspector made to the CVSS score for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metric` | string | no | length 1..1024 | The metric that Amazon Inspector used to adjust the CVSS score. |
| `reason` | string | no | length 1..1024 | The reason for the CVSS score adjustment. |

### CvssScoreDetails

- Kind: structure
- Details about the source of the score, and the factors that determined the adjustments to create the final score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scoreSource` | string | no | length 1..1024 | The source for the CVSS score. |
| `cvssSource` | string | no | length 1..1024 | The source of the CVSS data that the Amazon Inspector score for the finding is based on, for example NVD or a vendor security feed. |
| `version` | string | no | length 1..1024 | The CVSS version that generated the score. |
| `score` | double | no | range 0.. | The CVSS score. |
| `scoringVector` | string | no | length 1..1024 | A vector that measures the severity of the vulnerability. |
| `adjustments` | list<[CvssScoreAdjustment](shapes-1.md#cvssscoreadjustment)> | no |  | The adjustments that Amazon Inspector applied to the base CVSS score to produce its own score for the finding. The list is empty when Amazon Inspector made no adjustments. |

### DiskImageFormat

- Kind: enum

| Value | Description |
|---|---|
| `VMDK` |  |
| `RAW` |  |
| `VHD` |  |

### DistributionConfigurationSummary

- Kind: structure
- A high-level overview of a distribution configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the distribution configuration. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the distribution configuration. |
| `description` | string | no | length 1..1024 | The description of the distribution configuration. |
| `dateCreated` | string | no |  | The date on which the distribution configuration was created. |
| `dateUpdated` | string | no |  | The date on which the distribution configuration was updated. |
| `tags` | map<string, string> | no | length 1..50 | The tags associated with the distribution configuration. |
| `regions` | list<string> | no |  | A list of the Regions that the distribution configuration distributes images to. |

### DistributionFailureContext

- Kind: structure
- Contains details about a failure that occurred while Image Builder distributed the image or applied configuration to the distributed image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorMessage` | string | no | length 1..384000 | The error message for the distribution failure. |
| `regionFailures` | list<[RegionFailure](shapes-1.md#regionfailure)> | no | length 1..256 | The details about the failure for each Region where the image didn't finish distribution or configuration. |

### DryRunOperationException

- Kind: structure (error, client, HTTP 412)
- The dry run operation of the resource was successful, and no resources or mutations were actually performed due to the dry run flag in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EbsInstanceBlockDeviceSpecification

- Kind: structure
- Amazon EBS-specific block device mapping specifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encrypted` | boolean | no |  | Specifies whether to encrypt the device. |
| `deleteOnTermination` | boolean | no |  | Specifies whether to delete the associated device on termination. |
| `iops` | integer | no | range 100..64000 | The IOPS value for the device. Required only when volumeType is io1 or io2. |
| `kmsKeyId` | string | no | length 1..1024 | The Amazon Resource Name (ARN) that uniquely identifies the KMS key to use when encrypting the device. This can be either the Key ARN or the Alias ARN. For more information, see [Key identifiers (KeyId)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) in the Key Management Service Developer Guide. |
| `snapshotId` | string | no | length 1..1024 | The snapshot that defines the device contents. |
| `volumeSize` | integer | no | range 1..16000 | Overrides the volume size for the device. |
| `volumeType` | [EbsVolumeType](shapes-1.md#ebsvolumetype) | no |  | Overrides the volume type for the device. |
| `throughput` | integer | no | range 125..1000 | For GP3 volumes only – The throughput in MiB/s that the volume supports. |

### EbsVolumeType

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `io1` |  |
| `io2` |  |
| `gp2` |  |
| `gp3` |  |
| `sc1` |  |
| `st1` |  |

### EcrConfiguration

- Kind: structure
- Settings that Image Builder uses to configure the ECR repository and the output container images that Amazon Inspector scans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1..1024 | The name of the container repository where Image Builder pushes the container image for the vulnerability scan. Provide the repository name only (a namespace path is allowed, but not the registry hostname); the repository must already exist in your account. If you don't specify a repository name, Image Builder creates the default repository `image-builder-image-scanning-repository` in your account. |
| `containerTags` | list<string> | no |  | Tags for Image Builder to apply to the output container image that Amazon Inspector scans. Tags can help you identify and manage your scanned images. |

### FastLaunchConfiguration

- Kind: structure
- Defines and configures EC2 Fast Launch for output Windows AMIs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Specifies whether to enable Windows fast launch on the output AMI during distribution. A value of `false` means Image Builder takes no fast-launch action for this configuration. |
| `snapshotConfiguration` | [FastLaunchSnapshotConfiguration](shapes-1.md#fastlaunchsnapshotconfiguration) | no |  | Configuration settings for managing the number of snapshots that are created from pre-provisioned instances for the Windows AMI when Windows fast launch is enabled. |
| `maxParallelLaunches` | integer | no | range 1.. | The maximum number of parallel instances that are launched for creating resources. |
| `launchTemplate` | [FastLaunchLaunchTemplateSpecification](shapes-1.md#fastlaunchlaunchtemplatespecification) | no |  | The launch template that the fast-launch enabled Windows AMI uses when it launches Windows instances to create pre-provisioned snapshots. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The owner account ID for the fast-launch enabled Windows AMI. |

### FastLaunchLaunchTemplateSpecification

- Kind: structure
- Identifies the launch template that the associated Windows AMI uses for launching an instance when Windows fast launch is enabled.<br>Note:<br>You can specify either the `launchTemplateName` or the `launchTemplateId`, but not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `launchTemplateId` | string | no | pattern `^lt-[a-z0-9-_]{17}$` | The ID of the launch template to use for Windows fast launch for a Windows AMI. |
| `launchTemplateName` | string | no | length 1..1024 | The name of the launch template to use for Windows fast launch for a Windows AMI. |
| `launchTemplateVersion` | string | no | length 1..1024 | The version of the launch template to use for Windows fast launch for a Windows AMI. |

### FastLaunchSnapshotConfiguration

- Kind: structure
- Configuration settings for creating and managing pre-provisioned snapshots for a fast-launch enabled Windows AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetResourceCount` | integer | no | range 1..10000 | The number of pre-provisioned snapshots to keep on hand for a fast-launch enabled Windows AMI. |

### Filter

- Kind: structure
- A filter name and value pair that is used to return a more specific list of results from a list operation. Filters can be used to match a set of resources by specific criteria, such as tags, attributes, or IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^[a-zA-Z]{1,1024}$` | The name of the filter. Filter names are case-sensitive.<br>The `name` filter matches the name that you gave the resource when you created it, exactly as you entered it. It doesn't match the name segment of the resource ARN, which Image Builder converts to lowercase with hyphens in place of spaces and underscores. For example, a resource named `My Image` has an ARN that contains `my-image` – filter on `My Image` to find it. |
| `values` | list<string> | no | length 1..10 | The filter values. Filter values are case-sensitive.<br>The `name` filter can use a wildcard: `web*` matches names that begin with `web`, and `*web*` matches names that contain `web`. The wildcard isn't supported in other positions or in other filters. |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- You are not authorized to perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IdempotentParameterMismatchException

- Kind: structure (error, client, HTTP 400)
- You have specified a client token for an operation using parameter values that differ from a previous request that used the same client token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImageConfigurationStep

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATE_LICENSES` |  |
| `UPDATE_LAUNCH_TEMPLATES` |  |
| `PUT_SSM_PARAMETERS` |  |
| `UPDATE_FAST_LAUNCH_CONFIGURATIONS` |  |
| `EXPORT_AMI` |  |

### ImageFailureContext

- Kind: structure
- Contains details about the failure when the image creation process fails. Properties appear in the failure context when the related information is available for the failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageStatus` | [ImageStatus](shapes-1.md#imagestatus) | no |  | The status that the image had when the failure occurred. This indicates the stage of the image creation process where the image failed, for example `BUILDING` or `DISTRIBUTING`. |
| `workflowExecutionId` | string | no | pattern `^wf-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier of the workflow execution that was running when the image failed. |
| `workflowArn` | string | no | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):workflow/(build\|test\|distribution)/[a-z0-9-_]+/[0-9]+\.[0-9]+\.[0-9]+/[0-9]+$` | The Amazon Resource Name (ARN) of the workflow build version that was running when the image failed. |
| `stepExecutionId` | string | no | pattern `^step-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier of the workflow step execution that failed. |
| `failedStep` | string | no | pattern `^[A-Za-z][A-Za-z0-9-_]{1,99}$` | The name of the workflow step that failed, as it appears in the workflow document. |
| `componentFailure` | [ComponentFailureContext](shapes-1.md#componentfailurecontext) | no |  | The details about the component that failed, if the failure occurred while a component was running. |
| `distributionFailure` | [DistributionFailureContext](shapes-1.md#distributionfailurecontext) | no |  | The details about the distribution failure, if the failure occurred while Image Builder distributed or configured the image. |

### ImageLoggingConfiguration

- Kind: structure
- The logging configuration that's defined for the image. Image Builder uses the defined settings to direct execution log output during image creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[a-zA-Z0-9\-_/\.]{1,512}$` | The log group name that Image Builder uses for image creation. If not specified, the log group name defaults to `/aws/imagebuilder/image-name`. |

### ImagePackage

- Kind: structure
- A software package that's installed on an image, as detected by Amazon Web Services Systems Manager Inventory at build time. The list includes packages that shipped with the base image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packageName` | string | no | length 1..1024 | The name of the package that's reported to the operating system package manager. |
| `packageVersion` | string | no | length 1..1024 | The version of the package that's reported to the operating system package manager. |

### ImageRecipeSummary

- Kind: structure
- A summary of an image recipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the image recipe. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the image recipe. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The platform of the image recipe. |
| `owner` | string | no | length 1..1024 | The owner of the image recipe. |
| `parentImage` | string | no | length 1..1024 | The base image of the image recipe. |
| `dateCreated` | string | no |  | The date on which this image recipe was created. |
| `tags` | map<string, string> | no | length 1..50 | The tags of the image recipe. |

### ImageScanFindingsFilter

- Kind: structure
- A name value pair that Image Builder applies to streamline results from the vulnerability scan findings list action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^[a-zA-Z]{1,1024}$` | The name of the image scan finding filter. Filter names are case-sensitive. Valid filter names are:<br>- `imageBuildVersionArn` – Filters findings by the image build version that was scanned.<br>- `imagePipelineArn` – Filters findings by the pipeline that created the scanned image.<br>- `vulnerabilityId` – Filters findings by vulnerability ID, for example a CVE ID.<br>- `severity` – Filters findings by severity level. |
| `values` | list<string> | no | length 1..1 | The filter values. Filter values are case-sensitive. |

### ImageScanState

- Kind: structure
- Shows the vulnerability scan status for a specific image, and the reason for that status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ImageScanStatus](shapes-1.md#imagescanstatus) | no |  | The current state of vulnerability scans for the image. The scan starts as `PENDING` and moves through `SCANNING` and `COLLECTING` to `COMPLETED`. Image Builder sets the status to `ABANDONED` if the image reaches a terminal state before the scan finding collection completes. A scan can also end as `FAILED` or `TIMED_OUT`. |
| `reason` | string | no | length 1..1024 | The reason for the scan status for the image. |

### ImageScanStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SCANNING` |  |
| `COLLECTING` |  |
| `COMPLETED` |  |
| `ABANDONED` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |

### ImageScanningConfiguration

- Kind: structure
- Contains settings for Image Builder image resource and container image scans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageScanningEnabled` | boolean | no |  | Specifies whether Amazon Inspector scans for vulnerabilities when you create a new image. You must also enable image tests. For AMI output, `imageScanningTypes` sets whether Amazon Inspector scans the test instance or the output AMI. For container output, Amazon Inspector scans the container image that Image Builder pushes to the Amazon ECR repository from your `ecrConfiguration` settings.<br>To use container image scans, you must activate Amazon Inspector for Amazon ECR scanning in the account and Amazon Web Services Region where the build runs. Amazon Inspector activation is Regional. The Image Builder `ListImageScanFindings` operation returns the findings of these scans. |
| `ecrConfiguration` | [EcrConfiguration](shapes-1.md#ecrconfiguration) | no |  | Contains Amazon ECR settings for vulnerability scans. |
| `imageScanningTypes` | list<[ImageScanningType](shapes-1.md#imagescanningtype)> | no | length 1..1 | The type of vulnerability scan that Image Builder runs for AMI output when `imageScanningEnabled` is `true`. Specify a single value. If you omit `imageScanningTypes`, Image Builder uses `TEST_INSTANCE_CVE`. The scan types work as follows:<br>- With `TEST_INSTANCE_CVE`, Amazon Inspector scans the test instance during image tests. To use this scan, you must activate Amazon Inspector for Amazon EC2 scanning in the account and Amazon Web Services Region where the build runs. The Image Builder `ListImageScanFindings` operation returns the findings.<br>- With `ON_DEMAND_AMI_CVE`, Amazon Inspector starts an on-demand scan of the output AMI during image tests. To use this scan, you must build from an image recipe, but you do not need to activate Amazon Inspector in your account. The Amazon EC2 [GetImageFindings](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetImageFindings.html) operation returns the findings. |
| `scanResultCondition` | [ScanResultCondition](shapes-1.md#scanresultcondition) | no |  | The condition that the output AMI's scan results must meet for the image to pass. You can set `scanResultCondition` only when `imageScanningTypes` is `ON_DEMAND_AMI_CVE`. If you omit it, Image Builder starts the scan but does not wait for it or use its results to pass or fail the image.<br>When you set `scanResultCondition`, the test phase waits for the scan to finish. Then Image Builder checks the findings against the condition. By default, Image Builder counts only findings that have a fix available. To count every finding, set `fixAvailable` to `false`. If a counted finding exceeds `maximumSeverityLabel`, Image Builder fails the image in the test phase and does not distribute the AMI. |

### ImageScanningType

- Kind: enum

| Value | Description |
|---|---|
| `TEST_INSTANCE_CVE` |  |
| `ON_DEMAND_AMI_CVE` |  |

### ImageSource

- Kind: enum

| Value | Description |
|---|---|
| `AMAZON_MANAGED` |  |
| `AWS_MARKETPLACE` |  |
| `IMPORTED` |  |
| `CUSTOM` |  |

### ImageState

- Kind: structure
- Image status and the reason for that status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ImageStatus](shapes-1.md#imagestatus) | no |  | The status of the image. A new image moves through build, test, and distribution statuses during creation, and ends in the `AVAILABLE`, `FAILED`, or `CANCELLED` state. The `DEPRECATED`, `DISABLED`, and `DELETED` statuses come from later resource management actions. |
| `reason` | string | no | length 1..1024 | The reason for the status of the image. |
| `failureContext` | [ImageFailureContext](shapes-1.md#imagefailurecontext) | no |  | The details about the failure, for images that failed to complete. Image Builder only sets this property when the image status is `FAILED`. |

### ImageStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `CREATING` |  |
| `BUILDING` |  |
| `TESTING` |  |
| `DISTRIBUTING` |  |
| `INTEGRATING` |  |
| `AVAILABLE` |  |
| `CANCELLED` |  |
| `FAILED` |  |
| `DEPRECATED` |  |
| `DELETED` |  |
| `DISABLED` |  |

### ImageSummary

- Kind: structure
- An image summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of the image. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the image. |
| `type` | [ImageType](shapes-1.md#imagetype) | no |  | Specifies whether this image produces an AMI or a container image. |
| `version` | string | no | length 5..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+(?:/[0-9]+)?$` | The version of the image. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The image operating system platform, such as Linux or Windows. |
| `osVersion` | string | no | length 1.. | The operating system version of the instances that launch from this image. For example, Amazon Linux 2, Ubuntu 18, or Microsoft Windows Server 2019. |
| `state` | [ImageState](shapes-1.md#imagestate) | no |  | The state of the image. |
| `owner` | string | no | length 1..1024 | The owner of the image. |
| `dateCreated` | string | no |  | The date on which Image Builder created this image. |
| `outputResources` | [OutputResources](shapes-1.md#outputresources) | no |  | The output resources that Image Builder produced when it created this image. |
| `tags` | map<string, string> | no | length 1..50 | The tags that apply to this image. |
| `buildType` | [BuildType](shapes-1.md#buildtype) | no |  | Indicates the type of build that created this image. The build can be initiated in the following ways:<br>- USER_INITIATED – A manual pipeline build request.<br>- SCHEDULED – A pipeline build initiated by a cron expression in the Image Builder pipeline, or from EventBridge.<br>- IMPORT – A VM import created the image to use as the base image for the recipe.<br>- IMPORT_ISO – An ISO disk import created the image. |
| `imageSource` | [ImageSource](shapes-1.md#imagesource) | no |  | The origin of the base image that Image Builder used to build this image. |
| `deprecationTime` | timestamp | no |  | The time when deprecation occurs for an image resource. This can be a past or future date. |
| `lifecycleExecutionId` | string | no | pattern `^lce-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Identifies the last runtime instance of the lifecycle policy to take action on the image. |
| `loggingConfiguration` | [ImageLoggingConfiguration](shapes-1.md#imageloggingconfiguration) | no |  | The logging configuration that's defined for the image. |

### ImageTestsConfiguration

- Kind: structure
- Configure image tests for your pipeline build. Tests run after building the image, to verify that the AMI or container image is valid before distributing it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageTestsEnabled` | boolean | no |  | Specifies whether tests run after building the image. When enabled, tests run after the image build and before image distribution. Defaults to `true`. |
| `timeoutMinutes` | integer | no | range 60..1440 | The maximum time in minutes that tests are permitted to run. If you don't specify a value, Image Builder stores and returns 720.<br>Note:<br>The timeout property is not currently active. This value is ignored. |

### ImageType

- Kind: enum

| Value | Description |
|---|---|
| `AMI` |  |
| `DOCKER` |  |

### ImageVersion

- Kind: structure
- The defining characteristics of a specific version of an Image Builder image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The Amazon Resource Name (ARN) of a specific version of an Image Builder image.<br>Note:<br>Semantic versioning is included in each object's Amazon Resource Name (ARN), at the level that applies to that object as follows:<br>- Versionless ARNs and Name ARNs do not include specific values in any of the nodes. The nodes are either left off entirely, or they are specified as wildcards, for example: x.x.x.<br>- Version ARNs have only the first three nodes: \<major>.\<minor>.\<patch><br>- Build version ARNs have all four nodes, and point to a specific build for a specific version of an object. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of this specific version of an Image Builder image. |
| `type` | [ImageType](shapes-1.md#imagetype) | no |  | Specifies whether this image produces an AMI or a container image. |
| `version` | string | no | pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The semantic version of the image. This version follows the semantic version syntax.<br>Note:<br>The semantic version has four nodes: \<major>.\<minor>.\<patch>/\<build>. You can assign values for the first three, and can filter on all of them.<br>Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.<br>Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as 1.0.0, or a date, such as 2021.01.01.<br>Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard must also be wildcards. |
| `platform` | [Platform](shapes-1.md#platform) | no |  | The operating system platform of the image version, for example "Windows" or "Linux". |
| `osVersion` | string | no | length 1.. | The operating system version of the image. For example, Amazon Linux 2023 or Microsoft Windows Server 2022. |
| `owner` | string | no | length 1..1024 | The owner of the image version. |
| `dateCreated` | string | no |  | The date on which this specific version of the Image Builder image was created. |
| `buildType` | [BuildType](shapes-1.md#buildtype) | no |  | Indicates the type of build that created this image. The build can be initiated in the following ways:<br>- USER_INITIATED – A manual pipeline build request.<br>- SCHEDULED – A pipeline build initiated by a cron expression in the Image Builder pipeline, or from EventBridge.<br>- IMPORT – A VM import created the image to use as the base image for the recipe.<br>- IMPORT_ISO – An ISO disk import created the image. |
| `imageSource` | [ImageSource](shapes-1.md#imagesource) | no |  | The origin of the base image that Image Builder used to build this image. |

### InspectorScoreDetails

- Kind: structure
- Information about the factors that influenced the score that Amazon Inspector assigned for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `adjustedCvss` | [CvssScoreDetails](shapes-1.md#cvssscoredetails) | no |  | The CVSS score that Amazon Inspector assigned to the finding after applying its adjustments. It includes the score source, CVSS version, scoring vector, and the adjustments applied. |

### InstanceBlockDeviceMapping

- Kind: structure
- Defines block device mappings for the instance used to configure your image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deviceName` | string | no | length 1..1024 | The device to which these mappings apply. |
| `ebs` | [EbsInstanceBlockDeviceSpecification](shapes-1.md#ebsinstanceblockdevicespecification) | no |  | The Amazon EBS-specific configuration for this mapping. |
| `virtualName` | string | no | length 1..1024 | The virtual device name for instance ephemeral devices. |
| `noDevice` | string | no | length 0..0 | Specifies a mapping to remove from the base image. |

### InstanceConfiguration

- Kind: structure
- Defines a custom base AMI and block device mapping configurations of an instance used for building and testing container images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `image` | string | no | length 1..1024 | The base image for a container build and test instance. This can contain an AMI ID or it can specify an Amazon Web Services Systems Manager (SSM) Parameter Store Parameter, prefixed by `ssm:`, followed by the parameter name or ARN.<br>If not specified, Image Builder uses the appropriate ECS-optimized AMI as a base image. |
| `blockDeviceMappings` | list<[InstanceBlockDeviceMapping](shapes-1.md#instanceblockdevicemapping)> | no |  | Defines the block device mappings for the EC2 instance that Image Builder launches to build and test your container image. |

### InstanceMetadataOptions

- Kind: structure
- The instance metadata service (IMDS) settings that Image Builder applies to the EC2 build and test instances it launches. These settings control how software on those instances retrieves instance metadata and IAM role credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `httpTokens` | string | no | pattern `^optional\|required$` | Indicates whether a signed token header is required for instance metadata retrieval requests. The values affect the response as follows:<br>- required – When you retrieve the IAM role credentials, version 2.0 credentials are returned in all cases.<br>- optional – You can include a signed token header in your request to retrieve instance metadata, or you can leave it out. If you include it, version 2.0 credentials are returned for the IAM role. Otherwise, version 1.0 credentials are returned.<br>If you don't set a value, the EC2 launch default applies to the build and test instances. That default depends on the base AMI and any account-level instance metadata defaults. For more information, see [Configure the instance metadata options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html) in the Amazon EC2 User Guide . |
| `httpPutResponseHopLimit` | integer | no | range 1..64 | Limit the number of hops that an instance metadata request can traverse to reach its destination. If you don't set a value, the EC2 launch default for the instance applies. If HTTP tokens are required, container image builds need a minimum of two hops. |

### InvalidPaginationTokenException

- Kind: structure (error, client, HTTP 400)
- You have provided an invalid pagination token in your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterCombinationException

- Kind: structure (error, client, HTTP 400)
- You have specified a combination of parameters that isn't valid. For example, two mutually exclusive parameters, or a parameter without its required companion parameter. Review the error message for details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- The specified parameter is invalid. Review the available parameters for the API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- The value that you provided for the specified parameter is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- The request is malformed or otherwise invalid. Verify the request and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidVersionNumberException

- Kind: structure (error, client, HTTP 400)
- Your version number is out of bounds or does not follow the required syntax.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LatestVersionReferences

- Kind: structure
- A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latestVersionArn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The latest version Amazon Resource Name (ARN) of the Image Builder resource. |
| `latestMajorVersionArn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The latest version Amazon Resource Name (ARN) with the same `major` version of the Image Builder resource. |
| `latestMinorVersionArn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The latest version Amazon Resource Name (ARN) with the same `minor` version of the Image Builder resource. |
| `latestPatchVersionArn` | string | no | pattern `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?\|third-party):(?:image-recipe\|container-recipe\|infrastructure-configuration\|distribution-configuration\|component\|image\|image-pipeline\|lifecycle-policy\|workflow\/(?:build\|test\|distribution))/[a-z0-9-_]+(?:/(?:(?:x\|[0-9]+)\.(?:x\|[0-9]+)\.(?:x\|[0-9]+))(?:/[0-9]+)?)?$` | The latest version Amazon Resource Name (ARN) with the same `patch` version of the Image Builder resource. |

### LaunchPermissionConfiguration

- Kind: structure
- Describes the configuration for a launch permission. The launch permission modification request is sent to the [Amazon EC2 ModifyImageAttribute](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifyImageAttribute.html) API on behalf of the user for each Region they have selected to distribute the AMI. To make an AMI public, set `userGroups` to the value `all`. See the examples for making an AMI public at [Amazon EC2 ModifyImageAttribute](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifyImageAttribute.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userIds` | list<string> | no | length 1..1536 | The Amazon Web Services account IDs to grant launch permission to. Each listed account can use the distributed AMI to launch instances. |
| `userGroups` | list<string> | no |  | The name of the group that you want to grant launch permission to. The only supported value is `all`, which makes the distributed AMI public. |
| `organizationArns` | list<string> | no | length 1..25 | The ARN for an Amazon Web Services Organization that you want to share your AMI with. For more information, see [What is Organizations?](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html). |
| `organizationalUnitArns` | list<string> | no | length 1..25 | The ARN for an Organizations organizational unit (OU) that you want to share your AMI with. For more information about key concepts for Organizations, see [Organizations terminology and concepts](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html). |

### LaunchTemplateConfiguration

- Kind: structure
- Identifies an Amazon EC2 launch template to use for a specific account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `launchTemplateId` | string | yes | pattern `^lt-[a-z0-9-_]{17}$` | Identifies the Amazon EC2 launch template to use. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The account ID that this configuration applies to. |
| `setDefaultVersion` | boolean | no | model default `false` | Specifies whether to make the new launch template version that Image Builder creates the default version of the launch template. If you don't set a value, Image Builder treats it as `true`. |

### LifecycleExecution

- Kind: structure
- Contains metadata from a runtime instance of a lifecycle policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lifecycleExecutionId` | string | no | pattern `^lce-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Identifies the lifecycle policy runtime instance. |
| `lifecyclePolicyArn` | string | no | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws):lifecycle-policy/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the lifecycle policy that ran. |
| `resourcesImpactedSummary` | [LifecycleExecutionResourcesImpactedSummary](shapes-1.md#lifecycleexecutionresourcesimpactedsummary) | no |  | A summary flag that indicates whether the lifecycle execution identified any resources to take lifecycle actions on. |
| `state` | [LifecycleExecutionState](shapes-1.md#lifecycleexecutionstate) | no |  | Runtime state that reports whether the lifecycle execution is in progress, succeeded, or failed. |
| `startTime` | timestamp | no |  | The timestamp when the lifecycle runtime instance started. |
| `endTime` | timestamp | no |  | The timestamp when the lifecycle runtime instance completed. |

### LifecycleExecutionResource

- Kind: structure
- Contains details for a resource that the runtime instance of the lifecycle policy identified for action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 1..1024 | The account that owns the impacted resource. |
| `resourceId` | string | no | length 1..1024 | Identifies the impacted resource. The resource ID depends on the type of resource, as follows.<br>- Image Builder image resources: Amazon Resource Name (ARN)<br>- Distributed AMIs: AMI ID<br>- Container images distributed to an ECR repository: image URI or SHA Digest |
| `state` | [LifecycleExecutionResourceState](shapes-1.md#lifecycleexecutionresourcestate) | no |  | The runtime state of the lifecycle action for this resource. |
| `action` | [LifecycleExecutionResourceAction](shapes-1.md#lifecycleexecutionresourceaction) | no |  | The action to take for the identified resource. |
| `region` | string | no | length 1..1024 | The Amazon Web Services Region where the lifecycle execution resource is stored. |
| `snapshots` | list<[LifecycleExecutionSnapshotResource](shapes-1.md#lifecycleexecutionsnapshotresource)> | no |  | A list of associated resource snapshots for the impacted resource if it’s an AMI. |
| `imageUris` | list<string> | no |  | For an impacted container image, this identifies a list of URIs for associated container images distributed to ECR repositories. |
| `startTime` | timestamp | no |  | The starting timestamp from the lifecycle action that was applied to the resource. |
| `endTime` | timestamp | no |  | The ending timestamp from the lifecycle action that was applied to the resource. |

### LifecycleExecutionResourceAction

- Kind: structure
- The lifecycle policy action that was identified for the impacted resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [LifecycleExecutionResourceActionName](shapes-1.md#lifecycleexecutionresourceactionname) | no |  | The name of the lifecycle action that was identified for the resource. |
| `reason` | string | no | length 1..1024 | The reason why the lifecycle policy action is taken. |

### LifecycleExecutionResourceActionName

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `DELETE` |  |
| `DEPRECATE` |  |
| `DISABLE` |  |

### LifecycleExecutionResourceState

- Kind: structure
- Contains the state of an impacted resource that the runtime instance of the lifecycle policy identified for action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [LifecycleExecutionResourceStatus](shapes-1.md#lifecycleexecutionresourcestatus) | no |  | The runtime status of the lifecycle action taken for the impacted resource. |
| `reason` | string | no | length 1..1024 | Messaging that clarifies the reason for the assigned status. |

### LifecycleExecutionResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `IN_PROGRESS` |  |
| `SKIPPED` |  |
| `SUCCESS` |  |

### LifecycleExecutionResourcesImpactedSummary

- Kind: structure
- Contains an indicator that shows whether the lifecycle execution identified any resources to take lifecycle actions on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hasImpactedResources` | boolean | no | model default `false` | Indicates whether the lifecycle execution identified any resources to take lifecycle actions on. |

### LifecycleExecutionSnapshotResource

- Kind: structure
- Contains the state of an impacted snapshot resource that the runtime instance of the lifecycle policy identified for action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotId` | string | no | length 1..1024 | Identifies the impacted snapshot resource. |
| `state` | [LifecycleExecutionResourceState](shapes-1.md#lifecycleexecutionresourcestate) | no |  | The runtime status of the lifecycle action taken for the snapshot. |

### LifecycleExecutionState

- Kind: structure
- The current state of the runtime instance of the lifecycle policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [LifecycleExecutionStatus](shapes-1.md#lifecycleexecutionstatus) | no |  | The runtime status of the lifecycle execution. |
| `reason` | string | no | length 1..1024 | The reason for the current status. |

### LifecycleExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `CANCELLED` |  |
| `CANCELLING` |  |
| `FAILED` |  |
| `SUCCESS` |  |
| `PENDING` |  |

### LifecyclePolicy

- Kind: structure
- Defines a lifecycle policy resource: its identity, status, execution role, resource type, rules, resource selection, timestamps, and tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws):lifecycle-policy/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the lifecycle policy resource. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the lifecycle policy. |
| `description` | string | no | length 1..1024 | Optional description for the lifecycle policy. |
| `status` | [LifecyclePolicyStatus](shapes-1.md#lifecyclepolicystatus) | no |  | Indicates whether the lifecycle policy resource is enabled. Only enabled policies run on their schedule. Disabling or deleting a policy removes its schedule and cancels any in-flight lifecycle execution. |
| `executionRole` | string | no | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) of the IAM role that Image Builder uses to run the lifecycle policy. This is a custom role that you create. |
| `resourceType` | [LifecyclePolicyResourceType](shapes-1.md#lifecyclepolicyresourcetype) | no |  | The type of resources the lifecycle policy targets. |
| `policyDetails` | list<[LifecyclePolicyDetail](shapes-1.md#lifecyclepolicydetail)> | no | length 1..3 | The list of rules for the lifecycle policy. Each rule pairs an action with a filter and optional exclusion rules. A policy can contain at most one rule per action type. |
| `resourceSelection` | [LifecyclePolicyResourceSelection](shapes-1.md#lifecyclepolicyresourceselection) | no |  | Resource selection criteria used to run the lifecycle policy. |
| `dateCreated` | timestamp | no |  | The timestamp when Image Builder created the lifecycle policy resource. |
| `dateUpdated` | timestamp | no |  | The timestamp when Image Builder updated the lifecycle policy resource. |
| `dateLastRun` | timestamp | no |  | The timestamp for the last time Image Builder ran the lifecycle policy. |
| `tags` | map<string, string> | no | length 1..50 | To help manage your lifecycle policy resources, you can assign your own metadata to each resource in the form of tags. Each tag consists of a key and an optional value, both of which you define. |

### LifecyclePolicyDetail

- Kind: structure
- Defines one lifecycle policy rule: the action to take, the filter that determines which resources the rule applies to, and optional exclusion rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [LifecyclePolicyDetailAction](shapes-1.md#lifecyclepolicydetailaction) | yes |  | Configuration details for the policy action. |
| `filter` | [LifecyclePolicyDetailFilter](shapes-1.md#lifecyclepolicydetailfilter) | yes |  | Specifies the resources that the lifecycle policy applies to. |
| `exclusionRules` | [LifecyclePolicyDetailExclusionRules](shapes-1.md#lifecyclepolicydetailexclusionrules) | no |  | Additional rules to specify resources that should be exempt from policy actions. |

### LifecyclePolicyDetailAction

- Kind: structure
- Contains the action configuration for a lifecycle policy rule: the action to take, and which underlying resources the action extends to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [LifecyclePolicyDetailActionType](shapes-1.md#lifecyclepolicydetailactiontype) | yes |  | Specifies the lifecycle action to take. `DELETE` deletes the image resource and, with `includeResources`, also removes distributed AMIs, snapshots, or container images. `DEPRECATE` and `DISABLE` set the corresponding status on the image resource and, if `includeResources.amis` is set, on its distributed AMIs. |
| `includeResources` | [LifecyclePolicyDetailActionIncludeResources](shapes-1.md#lifecyclepolicydetailactionincluderesources) | no |  | Specifies which underlying resources the action extends to beyond the Image Builder image resource itself: distributed AMIs, their snapshots, or distributed container images. `DELETE` rules can include all three, `DEPRECATE` and `DISABLE` rules can include AMIs only, and you can only include snapshots together with AMIs. |

### LifecyclePolicyDetailActionIncludeResources

- Kind: structure
- Specifies how the lifecycle policy should apply actions to selected resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amis` | boolean | no | model default `false` | Specifies whether the lifecycle action should apply to distributed AMIs. |
| `snapshots` | boolean | no | model default `false` | Specifies whether the lifecycle action should apply to snapshots associated with distributed AMIs. |
| `containers` | boolean | no | model default `false` | Specifies whether the lifecycle action should apply to distributed containers. |

### LifecyclePolicyDetailActionType

- Kind: enum

| Value | Description |
|---|---|
| `DELETE` |  |
| `DEPRECATE` |  |
| `DISABLE` |  |

### LifecyclePolicyDetailExclusionRules

- Kind: structure
- Specifies resources that lifecycle policy actions should not apply to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagMap` | map<string, string> | no | length 1..50 | Contains a list of tags that Image Builder uses to skip lifecycle actions for Image Builder image resources that have them. |
| `amis` | [LifecyclePolicyDetailExclusionRulesAmis](shapes-1.md#lifecyclepolicydetailexclusionrulesamis) | no |  | Lists configuration values that apply to AMIs that Image Builder should exclude from the lifecycle action. |

### LifecyclePolicyDetailExclusionRulesAmis

- Kind: structure
- Defines criteria for AMIs that are excluded from lifecycle actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isPublic` | boolean | no | model default `false` | Configures whether public AMIs are excluded from the lifecycle action. |
| `regions` | list<string> | no |  | Configures Amazon Web Services Regions that are excluded from the lifecycle action. |
| `sharedAccounts` | list<string> | no | length 1..1536 | The lifecycle action doesn't apply to AMIs that are shared with any of the specified Amazon Web Services accounts. |
| `lastLaunched` | [LifecyclePolicyDetailExclusionRulesAmisLastLaunched](shapes-1.md#lifecyclepolicydetailexclusionrulesamislastlaunched) | no |  | Configures Image Builder to exclude AMIs that were launched within the specified time period from lifecycle actions. AMIs with no recorded last-launched time aren't excluded by this rule. |
| `tagMap` | map<string, string> | no | length 1..50 | Lifecycle actions don't apply to AMIs that have any of these tags. Both the key and the value must match. |

### LifecyclePolicyDetailExclusionRulesAmisLastLaunched

- Kind: structure
- Defines criteria to exclude AMIs from lifecycle actions based on the last time they were used to launch an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | integer | yes | range 1..365 | The integer number of units for the time period. For example `6` (months). |
| `unit` | [LifecyclePolicyTimeUnit](shapes-1.md#lifecyclepolicytimeunit) | yes |  | Defines the unit of time that the lifecycle policy uses to calculate elapsed time since the last launch. |

### LifecyclePolicyDetailFilter

- Kind: structure
- Defines filters that the lifecycle policy uses to determine impacted resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [LifecyclePolicyDetailFilterType](shapes-1.md#lifecyclepolicydetailfiltertype) | yes |  | Filter resources based on either `AGE` or `COUNT`. You can only use the count filter with the `DELETE` action type. |
| `value` | integer | yes | range 1..1000 | The number of units for the time period or for the count. For example, a value of `6` might refer to six months or six AMIs.<br>Note:<br>For count-based filters, this value represents the minimum number of resources to keep on hand. If you have fewer resources than this number, the resource is excluded from lifecycle actions. |
| `unit` | [LifecyclePolicyTimeUnit](shapes-1.md#lifecyclepolicytimeunit) | no |  | Defines the unit of time that the lifecycle policy uses to determine impacted resources. This is required for age-based rules. |
| `retainAtLeast` | integer | no | range 1..10 | For age-based filters, this is the number of resources to keep on hand after the lifecycle `DELETE` action is applied. Impacted resources are only deleted if you have more than this number of resources. If you have fewer resources than this number, the impacted resource is not deleted. |

### LifecyclePolicyDetailFilterType

- Kind: enum

| Value | Description |
|---|---|
| `AGE` |  |
| `COUNT` |  |

### LifecyclePolicyResourceSelection

- Kind: structure
- Resource selection criteria for the lifecycle policy. You must provide exactly one selection criteria: either recipes or a tag map, not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recipes` | list<[LifecyclePolicyResourceSelectionRecipe](shapes-1.md#lifecyclepolicyresourceselectionrecipe)> | no | length 1..50 | A list of recipes that are used as selection criteria for the output images that the lifecycle policy applies to. |
| `tagMap` | map<string, string> | no | length 1..50 | A list of tags that are used as selection criteria for the Image Builder image resources that the lifecycle policy applies to. |

### LifecyclePolicyResourceSelectionRecipe

- Kind: structure
- Specifies an Image Builder recipe that the lifecycle policy uses for resource selection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of an Image Builder recipe that the lifecycle policy uses for resource selection. |
| `semanticVersion` | string | yes | pattern `^(?:[0-9]+\|x)\.(?:[0-9]+\|x)\.(?:[0-9]+\|x)$` | The version of the Image Builder recipe specified by the `name` field. |

### LifecyclePolicyResourceType

- Kind: enum

| Value | Description |
|---|---|
| `AMI_IMAGE` |  |
| `CONTAINER_IMAGE` |  |

### LifecyclePolicyStatus

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ENABLED` |  |

### LifecyclePolicySummary

- Kind: structure
- Contains a summary of lifecycle policy resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 0..1024; pattern `^arn:aws(?:-[a-z]+)*:imagebuilder:[a-z]{2,}(?:-[a-z]+)+-[0-9]+:(?:[0-9]{12}\|aws):lifecycle-policy/[a-z0-9-_]+$` | The Amazon Resource Name (ARN) of the lifecycle policy. |
| `name` | string | no | pattern `^[-_A-Za-z-0-9][-_A-Za-z0-9 ]{1,126}[-_A-Za-z-0-9]$` | The name of the lifecycle policy. |
| `description` | string | no | length 1..1024 | Optional description for the lifecycle policy. |
| `status` | [LifecyclePolicyStatus](shapes-1.md#lifecyclepolicystatus) | no |  | The lifecycle policy resource status. |
| `executionRole` | string | no | length 1..2048; pattern `^(?:arn:aws(?:-[a-z]+)*:iam::[0-9]{12}:role/)?[a-zA-Z_0-9+=,.@\-_/]+$` | The name or Amazon Resource Name (ARN) of the IAM role that Image Builder uses to run the lifecycle policy. |
| `resourceType` | [LifecyclePolicyResourceType](shapes-1.md#lifecyclepolicyresourcetype) | no |  | The type of resources the lifecycle policy targets. |
| `dateCreated` | timestamp | no |  | The timestamp when Image Builder created the lifecycle policy resource. |
| `dateUpdated` | timestamp | no |  | The timestamp when Image Builder updated the lifecycle policy resource. |
| `dateLastRun` | timestamp | no |  | The timestamp for the last time Image Builder ran the lifecycle policy. |
| `tags` | map<string, string> | no | length 1..50 | To help manage your lifecycle policy resources, you can assign your own metadata to each resource in the form of tags. Each tag consists of a key and an optional value, both of which you define. |

### LifecyclePolicyTimeUnit

- Kind: enum

| Value | Description |
|---|---|
| `DAYS` |  |
| `WEEKS` |  |
| `MONTHS` |  |
| `YEARS` |  |

### Logging

- Kind: structure
- Logging configuration defines where Image Builder uploads your logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Logs` | [S3Logs](shapes-1.md#s3logs) | no |  | The Amazon S3 logging configuration. |

### MarketplaceResourceType

- Kind: enum

| Value | Description |
|---|---|
| `COMPONENT_DATA` |  |
| `COMPONENT_ARTIFACT` |  |

### MaximumSeverityLabel

- Kind: enum

| Value | Description |
|---|---|
| `INFORMATIONAL` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### OnWorkflowFailure

- Kind: enum

| Value | Description |
|---|---|
| `CONTINUE` |  |
| `ABORT` |  |

### OutputResources

- Kind: structure
- The resources produced by this image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amis` | list<[Ami](shapes-1.md#ami)> | no |  | The Amazon EC2 AMIs created by this image. The list contains one entry per AMI, including copies that distribution created in each target Amazon Web Services Region and account. |
| `containers` | list<[Container](shapes-1.md#container)> | no |  | The container images that Image Builder created when it built this image, stored in the output Amazon ECR repository. |

### Ownership

- Kind: enum

| Value | Description |
|---|---|
| `Self` |  |
| `Shared` |  |
| `Amazon` |  |
| `ThirdParty` |  |
| `AWSMarketplace` |  |

### ParentInstanceConfiguration

- Kind: structure
- Settings for building on an instance that is already running, instead of an instance that Image Builder launches for the build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoScalingGroup` | [AutoScalingGroupConfiguration](shapes-1.md#autoscalinggroupconfiguration) | yes |  | The Amazon EC2 Auto Scaling group that Image Builder takes the build instance from. This is required when you specify `parentInstance`. |

### PipelineExecutionStartCondition

- Kind: enum

| Value | Description |
|---|---|
| `EXPRESSION_MATCH_ONLY` |  |
| `EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE` |  |

### PipelineLoggingConfiguration

- Kind: structure
- The logging configuration that's defined for pipeline execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageLogGroupName` | string | no | length 1..512; pattern `^[a-zA-Z0-9\-_/\.]{1,512}$` | Specifies the CloudWatch Logs log group name for image build logs. The log group name can contain alphanumeric characters, hyphens, underscores, forward slashes, and periods, up to 512 characters. Log group names not starting with `/aws/imagebuilder/` require an `executionRole` with CloudWatch Logs write permissions. If not specified, defaults to `/aws/imagebuilder/image-name`. |
| `pipelineLogGroupName` | string | no | length 1..512; pattern `^[a-zA-Z0-9\-_/\.]{1,512}$` | Specifies the CloudWatch Logs log group name for pipeline execution logs. The log group name can contain alphanumeric characters, hyphens, underscores, forward slashes, and periods, up to 512 characters. Log group names not starting with `/aws/imagebuilder/` require an `executionRole` with CloudWatch Logs write permissions. If not specified, defaults to `/aws/imagebuilder/pipeline/pipeline-name`. |

### PipelineStatus

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ENABLED` |  |

### Platform

- Kind: enum

| Value | Description |
|---|---|
| `Windows` |  |
| `Linux` |  |
| `macOS` |  |

### ProductCodeListItem

- Kind: structure
- Information about a single product code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `productCodeId` | string | yes | pattern `^[A-Za-z0-9]{1,25}$` | For Amazon Web Services Marketplace components, this contains the product code ID that can be stamped onto an EC2 AMI to ensure that components are billed correctly. If this property is empty, it might mean that the component is not published. |
| `productCodeType` | [ProductCodeType](shapes-1.md#productcodetype) | yes |  | The owner of the product code that's billed. If this property is empty, it might mean that the component is not published. |

### ProductCodeType

- Kind: enum

| Value | Description |
|---|---|
| `marketplace` |  |

### RegionFailure

- Kind: structure
- Contains details about a distribution or image configuration failure for a single Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | no | length 1..1024 | The Region where the failure occurred. |
| `status` | [RegionFailureStatus](shapes-1.md#regionfailurestatus) | no |  | The failure status for the Region. Indicates whether the process failed, was canceled, or timed out. |
| `imageConfigurationStep` | [ImageConfigurationStep](shapes-1.md#imageconfigurationstep) | no |  | The image configuration step where the failure occurred. Image Builder sets this property when the failure happened during post-distribution configuration, such as launch template updates or virtual machine (VM) export. This property doesn't appear for failures that occurred while Image Builder copied the image to the Region. |
| `errorMessage` | string | no | length 1..384000 | The error message for the failure in the Region. |
| `targetAccountId` | string | no | pattern `^[0-9]{12}$` | The account ID of the account that the image was distributed to in the Region. |

### RegionFailureStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `CANCELLED` |  |
| `TIMED_OUT` |  |

### RegisterImageOptions

- Kind: structure
- Controls Secure Boot and UEFI data settings for the resulting image during ISO imports. For more information, see [UEFI Secure Boot for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/uefi-secure-boot.html) in the Amazon EC2 User Guide .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secureBootEnabled` | boolean | no |  | Specifies whether Secure Boot is enabled for the output AMI. The default value is `true`. To disable Secure Boot for custom unsigned drivers, set this value to `false`. |
| `uefiData` | string | no | length 0..64000 | A Base64-encoded representation of the non-volatile UEFI variable store. You can specify this parameter only when `secureBootEnabled` is `true` or unspecified. You can inspect and modify the UEFI data by using the [python-uefivars tool on GitHub](https://github.com/awslabs/python-uefivars).<br>For more information, see [UEFI variables for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/uefi-variables.html). |

### Remediation

- Kind: structure
- Information about how to remediate a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendation` | [RemediationRecommendation](shapes-1.md#remediationrecommendation) | no |  | An object that contains information about the recommended course of action to remediate the finding. |

### RemediationRecommendation

- Kind: structure
- Details about the recommended course of action to remediate the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..1024 | The recommended course of action to remediate the finding. |
| `url` | string | no | length 1..1024 | A link to more information about the recommended remediation for this vulnerability. |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- The resource that you are trying to create already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceDependencyException

- Kind: structure (error, client, HTTP 400)
- You have attempted to mutate or delete a resource with a dependency that prohibits this action. See the error message for more details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceInUseException

- Kind: structure (error, client, HTTP 400)
- The resource that you are trying to operate on is currently in use. Review the message details and retry later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- At least one of the resources referenced by your request does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceState

- Kind: structure
- The state to apply to the image resource in a resource state update request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The status to which you want to move the image resource. Set the status to `AVAILABLE` to restore an image that's currently deprecated or disabled. |

### ResourceStateUpdateExclusionRules

- Kind: structure
- Additional rules to specify resources that should be exempt from ad-hoc lifecycle actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amis` | [LifecyclePolicyDetailExclusionRulesAmis](shapes-1.md#lifecyclepolicydetailexclusionrulesamis) | no |  | Defines criteria for AMIs that Image Builder should exclude from the resource state update. |

### ResourceStateUpdateIncludeResources

- Kind: structure
- Specifies which underlying resources the resource state update applies to, in addition to the Image Builder image resource itself: distributed AMIs and their snapshots for AMI images, or distributed container images for container images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amis` | boolean | no | model default `false` | Specifies whether the lifecycle action should apply to distributed AMIs. |
| `snapshots` | boolean | no | model default `false` | Specifies whether the lifecycle action should apply to snapshots associated with distributed AMIs. |
| `containers` | boolean | no | model default `false` | Specifies whether the lifecycle action should apply to distributed containers. |

### ResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `DELETED` |  |
| `DEPRECATED` |  |
| `DISABLED` |  |

### S3ExportConfiguration

- Kind: structure
- Properties that configure exporting the output image to a disk image file in an Amazon S3 bucket, in a format that's compatible with your VMs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleName` | string | yes | length 1..1024 | The name of the role that grants VM Import/Export permission to export images to your S3 bucket. |
| `diskImageFormat` | [DiskImageFormat](shapes-1.md#diskimageformat) | yes |  | Export the updated image to one of the following supported disk image formats:<br>- Virtual Hard Disk (VHD) – Compatible with Citrix Xen and Microsoft Hyper-V virtualization products.<br>- Stream-optimized ESX Virtual Machine Disk (VMDK) – Compatible with VMware ESX and VMware vSphere versions 4, 5, and 6.<br>- Raw – Raw format. |
| `s3Bucket` | string | yes | length 1..1024 | The S3 bucket in which to store the output disk images for your VM. |
| `s3Prefix` | string | no | length 1..1024 | The Amazon S3 path for the bucket where the output disk images for your VM are stored. |

### S3Logs

- Kind: structure
- Amazon S3 logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3BucketName` | string | no | length 1..1024 | The name of an existing Amazon S3 bucket where Image Builder saves build logs. The bucket isn't validated when you create or update the configuration, and Image Builder doesn't create it. The instance profile associated with this infrastructure configuration must have permission to write to the bucket. |
| `s3KeyPrefix` | string | no | length 1..1024 | The Amazon S3 key prefix under which Image Builder writes build and test logs in the bucket. |

### ScanResultCondition

- Kind: structure
- A condition that sets which findings from an on-demand AMI scan fail the image. Image Builder checks the output AMI's findings against this condition during the test phase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maximumSeverityLabel` | [MaximumSeverityLabel](shapes-1.md#maximumseveritylabel) | yes |  | The maximum severity allowed for findings on the output AMI. A finding above this severity fails the image, unless `fixAvailable` excludes it. Valid values are `INFORMATIONAL`, `LOW`, `MEDIUM`, and `HIGH`. A `CRITICAL` finding that counts always fails the image. |
| `fixAvailable` | boolean | no |  | Specifies whether only findings that have a fix available count toward `maximumSeverityLabel`. When `false`, Image Builder counts every finding. The default is `true`. |

### Schedule

- Kind: structure
- A schedule configures when and how often a pipeline will automatically create a new image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduleExpression` | string | no | length 1..1024 | The expression determines how often EC2 Image Builder evaluates your `pipelineExecutionStartCondition`. You can specify a cron expression, or a rate expression such as `rate(1 day)`.<br>For information on how to format a cron expression in Image Builder, see [Use cron expressions in EC2 Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-builder-cron.html). |
| `timezone` | string | no | length 3..100; pattern `^[a-zA-Z0-9]{2,}(?:\/[a-zA-Z0-9-_+]+)*$` | The timezone that applies to the scheduling expression. Specify a value in [IANA timezone format](https://www.joda.org/joda-time/timezones.html), for example `Etc/UTC` or `America/Los_Angeles`. If not specified, this defaults to UTC. |
| `pipelineExecutionStartCondition` | [PipelineExecutionStartCondition](shapes-1.md#pipelineexecutionstartcondition) | no |  | The start condition configures when the pipeline should trigger a new image build, as follows. If no value is set Image Builder defaults to `EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE`.<br>- `EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE` (default) – When you use semantic version filters on the base image or components in your image recipe, EC2 Image Builder builds a new image only when there are new versions of the base image or components in your recipe that match the filter.<br>Note:<br>For semantic version syntax, see [CreateComponent](https://docs.aws.amazon.com/imagebuilder/latest/APIReference/API_CreateComponent.html).<br>- `EXPRESSION_MATCH_ONLY` – This condition builds a new image every time the CRON expression matches the current time.<br>Note:<br>If the recipe references its base image through an Amazon Web Services Systems Manager Parameter Store parameter, a change in the parameter's value also counts as an available dependency update. |
| `autoDisablePolicy` | [AutoDisablePolicy](shapes-1.md#autodisablepolicy) | no |  | The policy that configures when Image Builder should automatically disable a pipeline that is failing. |

### ServiceException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred while Image Builder processed the request. Retrying the request may succeed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded the number of permitted resources or operations for this service. For service quotas, see [EC2 Image Builder endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/imagebuilder.html#limits_imagebuilder).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service is unable to process your request at this time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: the model description of the data type `ComponentConfiguration` says "Configuration details of the component. You can specify each component only once in a recipe, regardless of version. Components with a status of DEPRECATED or DISABLED can't be added to new recipes." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `ComponentState`: the model description of `status` says "The current state of the component. Components with a status of DEPRECATED or DISABLED can't be added to new recipes." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `ImageState`: the model description of `status` says "The status of the image. A new image moves through build, test, and distribution statuses during creation, and ends in the AVAILABLE, FAILED, or CANCELLED state. The DEPRECATED, DISABLED, and DELETED statuses come from later resource management actions." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `ResourceState`: the model description of `status` says "The status to which you want to move the image resource. Set the status to AVAILABLE to restore an image that's currently deprecated or disabled." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
