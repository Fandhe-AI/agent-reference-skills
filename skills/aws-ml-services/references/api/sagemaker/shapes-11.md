---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 11/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L16482-L16495 (shape `CollectionConfig`, lines 16482-16495 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#CollectionConfig": {
      "type": "union",
      "members": {
        "VectorConfig": {
          "target": "com.amazonaws.sagemaker#VectorConfig",
          "traits": {
            "smithy.api#documentation": "<p>Configuration for your vector collection type.</p> <ul> <li> <p> <code>Dimension</code>: The number of elements in your vector.</p> </li> </ul>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Configuration for your collection.</p>"
      }
    },
```

## Options / Props

### AdditionalInferenceSpecificationDefinition

- Kind: structure
- A structure of additional Inference Specification. Additional Inference Specification specifies details about inference jobs that can be run with models based on this model package

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A unique name to identify the additional inference specification. The name must be unique within the list of your additional inference specifications for a particular model package. |
| `Description` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A description of the additional Inference specification |
| `Containers` | list<[ModelPackageContainerDefinition](shapes-9.md#modelpackagecontainerdefinition)> | yes | length 1..15 | The Amazon ECR registry path of the Docker image that contains the inference code. |
| `SupportedTransformInstanceTypes` | list<[TransformInstanceType](shapes-11.md#transforminstancetype)> | no | length 1.. | A list of the instance types on which a transformation job can be run or on which an endpoint can be deployed. |
| `SupportedRealtimeInferenceInstanceTypes` | list<[ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype)> | no |  | A list of the instance types that are used to generate inferences in real-time. |
| `SupportedContentTypes` | list<string> | no |  | The supported MIME types for the input data. |
| `SupportedResponseMIMETypes` | list<string> | no |  | The supported MIME types for the output data. |

### AlgorithmValidationProfile

- Kind: structure
- Defines a training job and a batch transform job that SageMaker runs to validate your algorithm.<br>The data provided in the validation profile is made available to your buyers on Amazon Web Services Marketplace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the profile for the algorithm. The name must have 1 to 63 characters. Valid characters are a-z, A-Z, 0-9, and - (hyphen). |
| `TrainingJobDefinition` | [TrainingJobDefinition](shapes-10.md#trainingjobdefinition) | yes |  | The `TrainingJobDefinition` object that describes the training job that SageMaker runs to validate your algorithm. |
| `TransformJobDefinition` | [TransformJobDefinition](shapes-11.md#transformjobdefinition) | no |  | The `TransformJobDefinition` object that describes the transform job that SageMaker runs to validate your algorithm. |

### AlgorithmValidationSpecification

- Kind: structure
- Specifies configurations for one or more training jobs that SageMaker runs to test the algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValidationRole` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The IAM roles that SageMaker uses to run the training jobs. |
| `ValidationProfiles` | list<[AlgorithmValidationProfile](shapes-11.md#algorithmvalidationprofile)> | yes | length 1..1 | An array of `AlgorithmValidationProfile` objects, each of which specifies a training job and batch transform job that SageMaker runs to validate your algorithm. |

### AssociationSummary

- Kind: structure
- Lists a summary of the properties of an association. An association is an entity that links other lineage or experiment entities. An example would be an association between a training job and a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The ARN of the source. |
| `DestinationArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The Amazon Resource Name (ARN) of the destination. |
| `SourceType` | string | no | length 0..256 | The source type. |
| `DestinationType` | string | no | length 0..256 | The destination type. |
| `AssociationType` | [AssociationEdgeType](shapes-1.md#associationedgetype) | no |  | The type of the association. |
| `SourceName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the source. |
| `DestinationName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the destination. |
| `CreationTime` | timestamp | no |  | When the association was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |

### BatchDescribeModelPackageSummary

- Kind: structure
- Provides summary information about the model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The group name for the model package |
| `ModelPackageVersion` | integer | no | range 1.. | The version number of a versioned model. |
| `ModelPackageArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package. |
| `ModelPackageDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The description of the model package. |
| `CreationTime` | timestamp | yes |  | The creation time of the mortgage package summary. |
| `InferenceSpecification` | [InferenceSpecification](shapes-11.md#inferencespecification) | yes |  |  |
| `ModelPackageStatus` | [ModelPackageStatus](shapes-6.md#modelpackagestatus) | yes |  | The status of the mortgage package. |
| `ModelApprovalStatus` | [ModelApprovalStatus](shapes-6.md#modelapprovalstatus) | no |  | The approval status of the model. |
| `ModelPackageRegistrationType` | [ModelPackageRegistrationType](shapes-6.md#modelpackageregistrationtype) | no |  | The package registration type of the model package summary. |

### ClusterNodeSummary

- Kind: structure
- Lists a summary of the properties of an instance (also called a node interchangeably) of a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group in which the instance is. |
| `InstanceId` | string | yes |  | The ID of the instance. |
| `NodeLogicalId` | string | no |  | A unique identifier for the node that persists throughout its lifecycle, from provisioning request to termination. This identifier can be used to track the node even before it has an assigned `InstanceId`. This field is only included when `IncludeNodeLogicalIds` is set to `True` in the `ListClusterNodes` request. |
| `InstanceType` | [ClusterInstanceType](shapes-2.md#clusterinstancetype) | yes |  | The type of the instance. |
| `LaunchTime` | timestamp | yes |  | The time when the instance is launched. |
| `LastSoftwareUpdateTime` | timestamp | no |  | The time when SageMaker last updated the software of the instances in the cluster. |
| `InstanceStatus` | [ClusterInstanceStatusDetails](shapes-2.md#clusterinstancestatusdetails) | yes |  | The status of the instance. |
| `UltraServerInfo` | [UltraServerInfo](shapes-11.md#ultraserverinfo) | no |  | Contains information about the UltraServer. |
| `PrivateDnsHostname` | string | no | pattern `^ip-((25[0-5]\|(2[0-4]\|1\d\|[1-9]\|)\d)-?\b){4}\..*$` | The private DNS hostname of the SageMaker HyperPod cluster node. |
| `CurrentImageReleaseVersion` | string | no | length ..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the HyperPod-managed AMI currently running on the node. |
| `ImageVersionStatus` | [ClusterImageVersionStatus](shapes-2.md#clusterimageversionstatus) | no |  | The status of the image version for the cluster node. |

### CollectionConfig

- Kind: union
- Configuration for your collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VectorConfig` | [VectorConfig](shapes-11.md#vectorconfig) | no |  | Configuration for your vector collection type.<br>- `Dimension`: The number of elements in your vector. |

### DomainSettings

- Kind: structure
- A collection of settings that apply to the `SageMaker Domain`. These settings are specified through the `CreateDomain` API call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | no | length 0..3 | The security groups for the Amazon Virtual Private Cloud that the `Domain` uses for communication between Domain-level apps and user apps. |
| `RStudioServerProDomainSettings` | [RStudioServerProDomainSettings](shapes-9.md#rstudioserverprodomainsettings) | no |  | A collection of settings that configure the `RStudioServerPro` Domain-level app. |
| `ExecutionRoleIdentityConfig` | [ExecutionRoleIdentityConfig](shapes-4.md#executionroleidentityconfig) | no |  | The configuration for attaching a SageMaker AI user profile name to the execution role as a [sts:SourceIdentity key](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html). |
| `TrustedIdentityPropagationSettings` | [TrustedIdentityPropagationSettings](shapes-11.md#trustedidentitypropagationsettings) | no |  | The Trusted Identity Propagation (TIP) settings for the SageMaker domain. These settings determine how user identities from IAM Identity Center are propagated through the domain to TIP enabled Amazon Web Services services. |
| `DockerSettings` | [DockerSettings](shapes-4.md#dockersettings) | no |  | A collection of settings that configure the domain's Docker interaction. |
| `AmazonQSettings` | [AmazonQSettings](shapes-4.md#amazonqsettings) | no |  | A collection of settings that configure the Amazon Q experience within the domain. The `AuthMode` that you use to create the domain must be `SSO`. |
| `UnifiedStudioSettings` | [UnifiedStudioSettings](shapes-11.md#unifiedstudiosettings) | no |  | The settings that apply to an SageMaker AI domain when you use it in Amazon SageMaker Unified Studio. |
| `IpAddressType` | [IPAddressType](shapes-4.md#ipaddresstype) | no |  | The IP address type for the domain. Specify `ipv4` for IPv4-only connectivity or `dualstack` for both IPv4 and IPv6 connectivity. When you specify `dualstack`, the subnet must support IPv6 CIDR blocks. If not specified, defaults to `ipv4`. |

### DomainSettingsForUpdate

- Kind: structure
- A collection of `Domain` configuration settings to update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RStudioServerProDomainSettingsForUpdate` | [RStudioServerProDomainSettingsForUpdate](shapes-9.md#rstudioserverprodomainsettingsforupdate) | no |  | A collection of `RStudioServerPro` Domain-level app settings to update. A single `RStudioServerPro` application is created for a domain. |
| `ExecutionRoleIdentityConfig` | [ExecutionRoleIdentityConfig](shapes-4.md#executionroleidentityconfig) | no |  | The configuration for attaching a SageMaker AI user profile name to the execution role as a [sts:SourceIdentity key](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html). This configuration can only be modified if there are no apps in the `InService` or `Pending` state. |
| `SecurityGroupIds` | list<string> | no | length 0..3 | The security groups for the Amazon Virtual Private Cloud that the `Domain` uses for communication between Domain-level apps and user apps. |
| `TrustedIdentityPropagationSettings` | [TrustedIdentityPropagationSettings](shapes-11.md#trustedidentitypropagationsettings) | no |  | The Trusted Identity Propagation (TIP) settings for the SageMaker domain. These settings determine how user identities from IAM Identity Center are propagated through the domain to TIP enabled Amazon Web Services services. |
| `DockerSettings` | [DockerSettings](shapes-4.md#dockersettings) | no |  | A collection of settings that configure the domain's Docker interaction. |
| `AmazonQSettings` | [AmazonQSettings](shapes-4.md#amazonqsettings) | no |  | A collection of settings that configure the Amazon Q experience within the domain. |
| `UnifiedStudioSettings` | [UnifiedStudioSettings](shapes-11.md#unifiedstudiosettings) | no |  | The settings that apply to an SageMaker AI domain when you use it in Amazon SageMaker Unified Studio. |
| `IpAddressType` | [IPAddressType](shapes-4.md#ipaddresstype) | no |  | The IP address type for the domain. Specify `ipv4` for IPv4-only connectivity or `dualstack` for both IPv4 and IPv6 connectivity. When you specify `dualstack`, the subnet must support IPv6 CIDR blocks. |

### Experiment

- Kind: structure
- The properties of an experiment as returned by the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API. For information about experiments, see the [CreateExperiment](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateExperiment.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment. |
| `ExperimentArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment/` | The Amazon Resource Name (ARN) of the experiment. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment as displayed. If `DisplayName` isn't specified, `ExperimentName` is displayed. |
| `Source` | [ExperimentSource](shapes-4.md#experimentsource) | no |  |  |
| `Description` | string | no | length 0..3072; pattern `.*` | The description of the experiment. |
| `CreationTime` | timestamp | no |  | When the experiment was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  | Who created the experiment. |
| `LastModifiedTime` | timestamp | no |  | When the experiment was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The list of tags that are associated with the experiment. You can use [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API to search on the tags. |

### FeatureDefinition

- Kind: structure
- A list of features. You must include `FeatureName` and `FeatureType`. Valid feature `FeatureType`s are `Integral`, `Fractional` and `String`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of a feature. The type must be a string. `FeatureName` cannot be any of the following: `is_deleted`, `write_time`, `api_invocation_time`.<br>The name:<br>- Must start with an alphanumeric character.<br>- Can only include alphanumeric characters, underscores, and hyphens. Spaces are not allowed. |
| `FeatureType` | [FeatureType](shapes-4.md#featuretype) | yes |  | The value type of a feature. Valid values are Integral, Fractional, or String. |
| `CollectionType` | [CollectionType](shapes-3.md#collectiontype) | no |  | A grouping of elements where each element within the collection must have the same feature type (`String`, `Integral`, or `Fractional`).<br>- `List`: An ordered collection of elements.<br>- `Set`: An unordered collection of unique elements.<br>- `Vector`: A specialized list that represents a fixed-size array of elements. The vector dimension is determined by you. Must have elements with fractional feature types. |
| `CollectionConfig` | [CollectionConfig](shapes-11.md#collectionconfig) | no |  | Configuration for your collection. |

### FeatureGroup

- Kind: structure
- Amazon SageMaker Feature Store stores features in a collection called Feature Group. A Feature Group can be visualized as a table which has rows, with a unique identifier for each row where each column in the table is a feature. In principle, a Feature Group is composed of features and values per features.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/` | The Amazon Resource Name (ARN) of a `FeatureGroup`. |
| `FeatureGroupName` | string | no | length 1..64; pattern `^[a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63}$` | The name of the `FeatureGroup`. |
| `RecordIdentifierFeatureName` | string | no | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of the `Feature` whose value uniquely identifies a `Record` defined in the `FeatureGroup` `FeatureDefinitions`. |
| `EventTimeFeatureName` | string | no | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of the feature that stores the `EventTime` of a Record in a `FeatureGroup`.<br>A `EventTime` is point in time when a new event occurs that corresponds to the creation or update of a `Record` in `FeatureGroup`. All `Records` in the `FeatureGroup` must have a corresponding `EventTime`. |
| `FeatureDefinitions` | list<[FeatureDefinition](shapes-11.md#featuredefinition)> | no | length 1..2500 | A list of `Feature`s. Each `Feature` must include a `FeatureName` and a `FeatureType`.<br>Valid `FeatureType`s are `Integral`, `Fractional` and `String`.<br>`FeatureName`s cannot be any of the following: `is_deleted`, `write_time`, `api_invocation_time`.<br>You can create up to 2,500 `FeatureDefinition`s per `FeatureGroup`. |
| `CreationTime` | timestamp | no |  | The time a `FeatureGroup` was created. |
| `LastModifiedTime` | timestamp | no |  | A timestamp indicating the last time you updated the feature group. |
| `OnlineStoreConfig` | [OnlineStoreConfig](shapes-11.md#onlinestoreconfig) | no |  |  |
| `OfflineStoreConfig` | [OfflineStoreConfig](shapes-10.md#offlinestoreconfig) | no |  |  |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM execution role used to create the feature group. |
| `FeatureGroupStatus` | [FeatureGroupStatus](shapes-4.md#featuregroupstatus) | no |  | A `FeatureGroup` status. |
| `OfflineStoreStatus` | [OfflineStoreStatus](shapes-7.md#offlinestorestatus) | no |  |  |
| `LastUpdateStatus` | [LastUpdateStatus](shapes-5.md#lastupdatestatus) | no |  | A value that indicates whether the feature group was updated successfully. |
| `FailureReason` | string | no | length 0..1024 | The reason that the `FeatureGroup` failed to be replicated in the `OfflineStore`. This is failure may be due to a failure to create a `FeatureGroup` in or delete a `FeatureGroup` from the `OfflineStore`. |
| `Description` | string | no | length 0..128 | A free form description of a `FeatureGroup`. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Tags used to define a `FeatureGroup`. |

### HubContent

- Kind: structure
- Contains information about a hub content resource, including its name, version, type, associated documents, dependencies, and status, as returned by a search result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubContentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub content. |
| `HubContentArn` | string | yes | length 0..255; pattern `.*` | The Amazon Resource Name (ARN) of the hub content. |
| `HubContentVersion` | string | yes | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The version of the hub content. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The type of hub content. |
| `DocumentSchemaVersion` | string | yes | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The document schema version for the hub content. |
| `HubName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub that contains the content. |
| `HubArn` | string | yes | length 0..255; pattern `.*` | The Amazon Resource Name (ARN) of the hub that contains the content. |
| `HubContentDisplayName` | string | no | length 0..255; pattern `.*` | The display name of the hub content. |
| `HubContentDescription` | string | no | length 0..1023; pattern `.*` | A description of the hub content. |
| `HubContentMarkdown` | string | no | length 0..170391 | A string that provides a description of the hub content. This string can include links, tables, and standard markdown formatting. |
| `HubContentDocument` | string | no | length 0..327680; pattern `.*` | The hub content document that describes information about the hub content such as type, associated containers, scripts, and more. |
| `SageMakerPublicHubContentArn` | string | no | length 0..255; pattern `^arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:aws:hub-content\/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}\/Model\/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The Amazon Resource Name (ARN) of the public hub content. |
| `ReferenceMinVersion` | string | no | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The minimum version of the hub content. |
| `SupportStatus` | [HubContentSupportStatus](shapes-4.md#hubcontentsupportstatus) | no |  | The support status of the hub content. |
| `HubContentSearchKeywords` | list<string> | no | length 0..50 | The searchable keywords for the hub content. |
| `HubContentDependencies` | list<[HubContentDependency](shapes-4.md#hubcontentdependency)> | no | length 0..50 | The location of any dependencies that the hub content has, such as scripts, model artifacts, datasets, or notebooks. |
| `HubContentStatus` | [HubContentStatus](shapes-4.md#hubcontentstatus) | yes |  | The status of the hub content. |
| `FailureReason` | string | no | length 0..1024 | The failure reason if importing hub content failed. |
| `CreationTime` | timestamp | yes |  | The date and time that hub content was created. |
| `LastModifiedTime` | timestamp | no |  | The last modified time of the hub content. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  | Information about the user who created the hub content. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  | Information about the user who last modified the hub content. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Any tags associated with the hub content. |

### HumanLoopConfig

- Kind: structure
- Describes the work to be performed by human workers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkteamArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workteam/` | Amazon Resource Name (ARN) of a team of workers. To learn more about the types of workforces and work teams you can create and use with Amazon A2I, see [Create and Manage Workforces](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-workforce-management.html). |
| `HumanTaskUiArn` | string | yes | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:human-task-ui/` | The Amazon Resource Name (ARN) of the human task user interface.<br>You can use standard HTML and Crowd HTML Elements to create a custom worker task template. You use this template to create a human task UI.<br>To learn how to create a custom HTML template, see [Create Custom Worker Task Template](https://docs.aws.amazon.com/sagemaker/latest/dg/a2i-custom-templates.html).<br>To learn how to create a human task UI, which is a worker task template that can be used in a flow definition, see [Create and Delete a Worker Task Templates](https://docs.aws.amazon.com/sagemaker/latest/dg/a2i-worker-template-console.html). |
| `TaskTitle` | string | yes | length 1..128; pattern `^[\t\n\r -\uD7FF\uE000-\uFFFD]*$` | A title for the human worker task. |
| `TaskDescription` | string | yes | length 1..255; pattern `^.+$` | A description for the human worker task. |
| `TaskCount` | integer | yes | range 1..3 | The number of distinct workers who will perform the same task on each object. For example, if `TaskCount` is set to `3` for an image classification labeling job, three workers will classify each input image. Increasing `TaskCount` can improve label accuracy. |
| `TaskAvailabilityLifetimeInSeconds` | integer | no | range 1.. | The length of time that a task remains available for review by human workers. |
| `TaskTimeLimitInSeconds` | integer | no | range 30.. | The amount of time that a worker has to complete a task. The default value is 3,600 seconds (1 hour). |
| `TaskKeywords` | list<string> | no | length 1..5 | Keywords used to describe the task so that workers can discover the task. |
| `PublicWorkforceTaskPrice` | [PublicWorkforceTaskPrice](shapes-11.md#publicworkforcetaskprice) | no |  |  |

### HumanTaskConfig

- Kind: structure
- Information required for human workers to complete a labeling task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkteamArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workteam/` | The Amazon Resource Name (ARN) of the work team assigned to complete the tasks. |
| `UiConfig` | [UiConfig](shapes-11.md#uiconfig) | yes |  | Information about the user interface that workers use to complete the labeling task. |
| `PreHumanTaskLambdaArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:lambda:[a-z0-9\-]*:[0-9]{12}:function:` | The Amazon Resource Name (ARN) of a Lambda function that is run before a data object is sent to a human worker. Use this function to provide input to a custom labeling job.<br>For [built-in task types](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-task-types.html), use one of the following Amazon SageMaker Ground Truth Lambda function ARNs for `PreHumanTaskLambdaArn`. For custom labeling workflows, see [Pre-annotation Lambda](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-custom-templates-step3.html#sms-custom-templates-step3-prelambda).<br>Bounding box - Finds the most similar boxes from different workers based on the Jaccard index of the boxes.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-BoundingBox`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-BoundingBox`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-BoundingBox`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-BoundingBox`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-BoundingBox`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-BoundingBox`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-BoundingBox`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-BoundingBox`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-BoundingBox`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-BoundingBox`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-BoundingBox`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-BoundingBox`<br>Image classification - Uses a variant of the Expectation Maximization approach to estimate the true class of an image based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-ImageMultiClass`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-ImageMultiClass`<br>Multi-label image classification - Uses a variant of the Expectation Maximization approach to estimate the true classes of an image based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-ImageMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-ImageMultiClassMultiLabel`<br>Semantic segmentation - Treats each pixel in an image as a multi-class classification and treats pixel annotations from workers as "votes" for the correct label.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-SemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-SemanticSegmentation`<br>Text classification - Uses a variant of the Expectation Maximization approach to estimate the true class of text based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-TextMultiClass`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-TextMultiClass`<br>Multi-label text classification - Uses a variant of the Expectation Maximization approach to estimate the true classes of text based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-TextMultiClassMultiLabel`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-TextMultiClassMultiLabel`<br>Named entity recognition - Groups similar selections and calculates aggregate boundaries, resolving to most-assigned label.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-NamedEntityRecognition`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-NamedEntityRecognition`<br>Video Classification - Use this task type when you need workers to classify videos using predefined labels that you specify. Workers are shown videos and are asked to choose one label for each video.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-VideoMultiClass`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-VideoMultiClass`<br>Video Frame Object Detection - Use this task type to have workers identify and locate objects in a sequence of video frames (images extracted from a video) using bounding boxes. For example, you can use this task to ask workers to identify and localize various objects in a series of video frames, such as cars, bikes, and pedestrians.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-VideoObjectDetection`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-VideoObjectDetection`<br>Video Frame Object Tracking - Use this task type to have workers track the movement of objects in a sequence of video frames (images extracted from a video) using bounding boxes. For example, you can use this task to ask workers to track the movement of objects, such as cars, bikes, and pedestrians.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-VideoObjectTracking`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-VideoObjectTracking`<br>3D Point Cloud Modalities<br>Use the following pre-annotation lambdas for 3D point cloud labeling modality tasks. See [3D Point Cloud Task types](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-point-cloud-task-types.html) to learn more.<br>3D Point Cloud Object Detection - Use this task type when you want workers to classify objects in a 3D point cloud by drawing 3D cuboids around objects. For example, you can use this task type to ask workers to identify different types of objects in a point cloud, such as cars, bikes, and pedestrians.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-3DPointCloudObjectDetection`<br>3D Point Cloud Object Tracking - Use this task type when you want workers to draw 3D cuboids around objects that appear in a sequence of 3D point cloud frames. For example, you can use this task type to ask workers to track the movement of vehicles across multiple point cloud frames.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-3DPointCloudObjectTracking`<br>3D Point Cloud Semantic Segmentation - Use this task type when you want workers to create a point-level semantic segmentation masks by painting objects in a 3D point cloud using different colors where each color is assigned to one of the classes you specify.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-3DPointCloudSemanticSegmentation`<br>Use the following ARNs for Label Verification and Adjustment Jobs<br>Use label verification and adjustment jobs to review and adjust labels. To learn more, see [Verify and Adjust Labels](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-verification-data.html).<br>Bounding box verification - Uses a variant of the Expectation Maximization approach to estimate the true class of verification judgement for bounding box labels based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-VerificationBoundingBox`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-VerificationBoundingBox`<br>Bounding box adjustment - Finds the most similar boxes from different workers based on the Jaccard index of the adjusted annotations.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-AdjustmentBoundingBox`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-AdjustmentBoundingBox`<br>Semantic segmentation verification - Uses a variant of the Expectation Maximization approach to estimate the true class of verification judgment for semantic segmentation labels based on annotations from individual workers.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-VerificationSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-VerificationSemanticSegmentation`<br>Semantic segmentation adjustment - Treats each pixel in an image as a multi-class classification and treats pixel adjusted annotations from workers as "votes" for the correct label.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-AdjustmentSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-AdjustmentSemanticSegmentation`<br>Video Frame Object Detection Adjustment - Use this task type when you want workers to adjust bounding boxes that workers have added to video frames to classify and localize objects in a sequence of video frames.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-AdjustmentVideoObjectDetection`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-AdjustmentVideoObjectDetection`<br>Video Frame Object Tracking Adjustment - Use this task type when you want workers to adjust bounding boxes that workers have added to video frames to track object movement across a sequence of video frames.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-AdjustmentVideoObjectTracking`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-AdjustmentVideoObjectTracking`<br>3D point cloud object detection adjustment - Adjust 3D cuboids in a point cloud frame.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-Adjustment3DPointCloudObjectDetection`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-Adjustment3DPointCloudObjectDetection`<br>3D point cloud object tracking adjustment - Adjust 3D cuboids across a sequence of point cloud frames.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-Adjustment3DPointCloudObjectTracking`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-Adjustment3DPointCloudObjectTracking`<br>3D point cloud semantic segmentation adjustment - Adjust semantic segmentation masks in a 3D point cloud.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-Adjustment3DPointCloudSemanticSegmentation`<br>Generative AI/Custom - Direct passthrough of input data without any transformation.<br>- `arn:aws:lambda:us-east-1:432418664414:function:PRE-PassThrough`<br>- `arn:aws:lambda:us-east-2:266458841044:function:PRE-PassThrough`<br>- `arn:aws:lambda:us-west-2:081040173940:function:PRE-PassThrough`<br>- `arn:aws:lambda:ca-central-1:918755190332:function:PRE-PassThrough`<br>- `arn:aws:lambda:eu-west-1:568282634449:function:PRE-PassThrough`<br>- `arn:aws:lambda:eu-west-2:487402164563:function:PRE-PassThrough`<br>- `arn:aws:lambda:eu-central-1:203001061592:function:PRE-PassThrough`<br>- `arn:aws:lambda:ap-northeast-1:477331159723:function:PRE-PassThrough`<br>- `arn:aws:lambda:ap-northeast-2:845288260483:function:PRE-PassThrough`<br>- `arn:aws:lambda:ap-south-1:565803892007:function:PRE-PassThrough`<br>- `arn:aws:lambda:ap-southeast-1:377565633583:function:PRE-PassThrough`<br>- `arn:aws:lambda:ap-southeast-2:454466003867:function:PRE-PassThrough` |
| `TaskKeywords` | list<string> | no | length 1..5 | Keywords used to describe the task so that workers on Amazon Mechanical Turk can discover the task. |
| `TaskTitle` | string | yes | length 1..128; pattern `^[\t\n\r -\uD7FF\uE000-\uFFFD]*$` | A title for the task for your human workers. |
| `TaskDescription` | string | yes | length 1..255; pattern `^.+$` | A description of the task for your human workers. |
| `NumberOfHumanWorkersPerDataObject` | integer | yes | range 1..9 | The number of human workers that will label an object. |
| `TaskTimeLimitInSeconds` | integer | yes | range 30.. | The amount of time that a worker has to complete a task.<br>If you create a custom labeling job, the maximum value for this parameter is 8 hours (28,800 seconds).<br>If you create a labeling job using a [built-in task type](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-task-types.html) the maximum for this parameter depends on the task type you use:<br>- For [image](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-label-images.html) and [text](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-label-text.html) labeling jobs, the maximum is 8 hours (28,800 seconds).<br>- For [3D point cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-point-cloud.html) and [video frame](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-video.html) labeling jobs, the maximum is 30 days (2952,000 seconds) for non-AL mode. For most users, the maximum is also 30 days. |
| `TaskAvailabilityLifetimeInSeconds` | integer | no | range 60.. | The length of time that a task remains available for labeling by human workers. The default and maximum values for this parameter depend on the type of workforce you use.<br>- If you choose the Amazon Mechanical Turk workforce, the maximum is 12 hours (43,200 seconds). The default is 6 hours (21,600 seconds).<br>- If you choose a private or vendor workforce, the default value is 30 days (2592,000 seconds) for non-AL mode. For most users, the maximum is also 30 days. |
| `MaxConcurrentTaskCount` | integer | no | range 1..5000 | Defines the maximum number of data objects that can be labeled by human workers at the same time. Also referred to as batch size. Each object may have more than one worker at one time. The default value is 1000 objects. To increase the maximum value to 5000 objects, contact Amazon Web Services Support. |
| `AnnotationConsolidationConfig` | [AnnotationConsolidationConfig](shapes-1.md#annotationconsolidationconfig) | no |  | Configures how labels are consolidated across human workers. |
| `PublicWorkforceTaskPrice` | [PublicWorkforceTaskPrice](shapes-11.md#publicworkforcetaskprice) | no |  | The price that you pay for each task performed by an Amazon Mechanical Turk worker. |

### HyperParameterTuningJobConfig

- Kind: structure
- Configures a hyperparameter tuning job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Strategy` | [HyperParameterTuningJobStrategyType](shapes-4.md#hyperparametertuningjobstrategytype) | yes |  | Specifies how hyperparameter tuning chooses the combinations of hyperparameter values to use for the training job it launches. For information about search strategies, see [How Hyperparameter Tuning Works](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-how-it-works.html). |
| `StrategyConfig` | [HyperParameterTuningJobStrategyConfig](shapes-4.md#hyperparametertuningjobstrategyconfig) | no |  | The configuration for the `Hyperband` optimization strategy. This parameter should be provided only if `Hyperband` is selected as the strategy for `HyperParameterTuningJobConfig`. |
| `HyperParameterTuningJobObjective` | [HyperParameterTuningJobObjective](shapes-4.md#hyperparametertuningjobobjective) | no |  | The [HyperParameterTuningJobObjective](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobObjective.html) specifies the objective metric used to evaluate the performance of training jobs launched by this tuning job. |
| `ResourceLimits` | [ResourceLimits](shapes-8.md#resourcelimits) | yes |  | The [ResourceLimits](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ResourceLimits.html) object that specifies the maximum number of training and parallel training jobs that can be used for this hyperparameter tuning job. |
| `ParameterRanges` | [ParameterRanges](shapes-7.md#parameterranges) | no |  | The [ParameterRanges](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ParameterRanges.html) object that specifies the ranges of hyperparameters that this tuning job searches over to find the optimal configuration for the highest model performance against your chosen objective metric. |
| `TrainingJobEarlyStoppingType` | [TrainingJobEarlyStoppingType](shapes-10.md#trainingjobearlystoppingtype) | no |  | Specifies whether to use early stopping for training jobs launched by the hyperparameter tuning job. Because the `Hyperband` strategy has its own advanced internal early stopping mechanism, `TrainingJobEarlyStoppingType` must be `OFF` to use `Hyperband`. This parameter can take on one of the following values (the default value is `OFF`):<br>OFF<br>Training jobs launched by the hyperparameter tuning job do not use early stopping.<br>AUTO<br>SageMaker stops training jobs launched by the hyperparameter tuning job when they are unlikely to perform better than previously completed training jobs. For more information, see [Stop Training Jobs Early](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-early-stopping.html). |
| `TuningJobCompletionCriteria` | [TuningJobCompletionCriteria](shapes-11.md#tuningjobcompletioncriteria) | no |  | The tuning job's completion criteria. |
| `RandomSeed` | integer | no | range 0.. | A value used to initialize a pseudo-random number generator. Setting a random seed and using the same seed later for the same tuning job will allow hyperparameter optimization to find more a consistent hyperparameter configuration between the two runs. |

### InferenceSpecification

- Kind: structure
- Defines how to perform inference generation after a training job is run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Containers` | list<[ModelPackageContainerDefinition](shapes-9.md#modelpackagecontainerdefinition)> | yes | length 1..15 | The Amazon ECR registry path of the Docker image that contains the inference code. |
| `SupportedTransformInstanceTypes` | list<[TransformInstanceType](shapes-11.md#transforminstancetype)> | no | length 1.. | A list of the instance types on which a transformation job can be run or on which an endpoint can be deployed.<br>This parameter is required for unversioned models, and optional for versioned models. |
| `SupportedRealtimeInferenceInstanceTypes` | list<[ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype)> | no |  | A list of the instance types that are used to generate inferences in real-time.<br>This parameter is required for unversioned models, and optional for versioned models. |
| `SupportedContentTypes` | list<string> | no |  | The supported MIME types for the input data. |
| `SupportedResponseMIMETypes` | list<string> | no |  | The supported MIME types for the output data. |

### ModelCard

- Kind: structure
- An Amazon SageMaker Model Card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the model card. |
| `ModelCardName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The unique name of the model card. |
| `ModelCardVersion` | integer | no |  | The version of the model card. |
| `Content` | string | no | length 0..100000; pattern `.*`; sensitive | The content of the model card. Content uses the [model card JSON schema](https://docs.aws.amazon.com/sagemaker/latest/dg/model-cards.html#model-cards-json-schema) and provided as a string. |
| `ModelCardStatus` | [ModelCardStatus](shapes-6.md#modelcardstatus) | no |  | The approval status of the model card within your organization. Different organizations might have different criteria for model card review and approval.<br>- `Draft`: The model card is a work in progress.<br>- `PendingReview`: The model card is pending review.<br>- `Approved`: The model card is approved.<br>- `Archived`: The model card is archived. No more updates should be made to the model card, but it can still be exported. |
| `SecurityConfig` | [ModelCardSecurityConfig](shapes-6.md#modelcardsecurityconfig) | no |  | The security configuration used to protect model card data. |
| `CreationTime` | timestamp | no |  | The date and time that the model card was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `LastModifiedTime` | timestamp | no |  | The date and time that the model card was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Key-value pairs used to manage metadata for the model card. |
| `ModelId` | string | no |  | The unique name (ID) of the model. |
| `RiskRating` | string | no |  | The risk rating of the model. Different organizations might have different criteria for model card risk ratings. For more information, see [Risk ratings](https://docs.aws.amazon.com/sagemaker/latest/dg/model-cards-risk-rating.html). |
| `ModelPackageGroupName` | string | no |  | The model package group that contains the model package. Only relevant for model cards created for model packages in the Amazon SageMaker Model Registry. |

### ModelDashboardModelCard

- Kind: structure
- The model card for a model displayed in the Amazon SageMaker Model Dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) for a model card. |
| `ModelCardName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a model card. |
| `ModelCardVersion` | integer | no |  | The model card version. |
| `ModelCardStatus` | [ModelCardStatus](shapes-6.md#modelcardstatus) | no |  | The model card status. |
| `SecurityConfig` | [ModelCardSecurityConfig](shapes-6.md#modelcardsecurityconfig) | no |  | The KMS Key ID (`KMSKeyId`) for encryption of model card information. |
| `CreationTime` | timestamp | no |  | A timestamp that indicates when the model card was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `LastModifiedTime` | timestamp | no |  | A timestamp that indicates when the model card was last updated. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The tags associated with a model card. |
| `ModelId` | string | no |  | For models created in SageMaker, this is the model ARN. For models created outside of SageMaker, this is a user-customized string. |
| `RiskRating` | string | no |  | A model card's risk rating. Can be low, medium, or high. |

### ModelPackage

- Kind: structure
- A container for your trained model that can be deployed for SageMaker inference. This can include inference code, artifacts, and metadata. The model package type can be one of the following.<br>- Versioned model: A part of a model package group in Model Registry.<br>- Unversioned model: Not part of a model package group and used in Amazon Web Services Marketplace.<br>For more information, see [`CreateModelPackage`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateModelPackage.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model package. The name can be as follows:<br>- For a versioned model, the name is automatically generated by SageMaker Model Registry and follows the format '`ModelPackageGroupName/ModelPackageVersion`'.<br>- For an unversioned model, you must provide the name. |
| `ModelPackageGroupName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The model group to which the model belongs. |
| `ModelPackageVersion` | integer | no | range 1.. | The version number of a versioned model. |
| `ModelPackageRegistrationType` | [ModelPackageRegistrationType](shapes-6.md#modelpackageregistrationtype) | no |  | The package registration type of the model package. |
| `ModelPackageArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package. |
| `ModelPackageDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The description of the model package. |
| `CreationTime` | timestamp | no |  | The time that the model package was created. |
| `InferenceSpecification` | [InferenceSpecification](shapes-11.md#inferencespecification) | no |  | Defines how to perform inference generation after a training job is run. |
| `SourceAlgorithmSpecification` | [SourceAlgorithmSpecification](shapes-9.md#sourcealgorithmspecification) | no |  | A list of algorithms that were used to create a model package. |
| `ValidationSpecification` | [ModelPackageValidationSpecification](shapes-11.md#modelpackagevalidationspecification) | no |  | Specifies batch transform jobs that SageMaker runs to validate your model package. |
| `ModelPackageStatus` | [ModelPackageStatus](shapes-6.md#modelpackagestatus) | no |  | The status of the model package. This can be one of the following values.<br>- `PENDING` - The model package is pending being created.<br>- `IN_PROGRESS` - The model package is in the process of being created.<br>- `COMPLETED` - The model package was successfully created.<br>- `FAILED` - The model package failed.<br>- `DELETING` - The model package is in the process of being deleted. |
| `ModelPackageStatusDetails` | [ModelPackageStatusDetails](shapes-6.md#modelpackagestatusdetails) | no |  | Specifies the validation and image scan statuses of the model package. |
| `CertifyForMarketplace` | boolean | no |  | Whether the model package is to be certified to be listed on Amazon Web Services Marketplace. For information about listing model packages on Amazon Web Services Marketplace, see [List Your Algorithm or Model Package on Amazon Web Services Marketplace](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-mkt-list.html). |
| `ModelApprovalStatus` | [ModelApprovalStatus](shapes-6.md#modelapprovalstatus) | no |  | The approval status of the model. This can be one of the following values.<br>- `APPROVED` - The model is approved<br>- `REJECTED` - The model is rejected.<br>- `PENDING_MANUAL_APPROVAL` - The model is waiting for manual approval. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  | Information about the user who created or modified an experiment, trial, trial component, lineage group, or project. |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) | no |  | Metadata properties of the tracking entity, trial, or trial component. |
| `ModelMetrics` | [ModelMetrics](shapes-6.md#modelmetrics) | no |  | Metrics for the model. |
| `LastModifiedTime` | timestamp | no |  | The last time the model package was modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  | Information about the user who created or modified an experiment, trial, trial component, lineage group, or project. |
| `ApprovalDescription` | string | no | length 0..1024; pattern `.*` | A description provided when the model approval is set. |
| `Domain` | string | no |  | The machine learning domain of your model package and its components. Common machine learning domains include computer vision and natural language processing. |
| `Task` | string | no |  | The machine learning task your model package accomplishes. Common machine learning tasks include object detection and image classification. |
| `SamplePayloadUrl` | string | no |  | The Amazon Simple Storage Service path where the sample payload are stored. This path must point to a single gzip compressed tar archive (.tar.gz suffix). |
| `AdditionalInferenceSpecifications` | list<[AdditionalInferenceSpecificationDefinition](shapes-11.md#additionalinferencespecificationdefinition)> | no | length 1..15 | An array of additional Inference Specification objects. |
| `SourceUri` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{N}\p{P}]{0,1024}$` | The URI of the source for the model package. |
| `SecurityConfig` | [ModelPackageSecurityConfig](shapes-6.md#modelpackagesecurityconfig) | no |  |  |
| `ModelCard` | [ModelPackageModelCard](shapes-6.md#modelpackagemodelcard) | no |  |  |
| `ModelLifeCycle` | [ModelLifeCycle](shapes-6.md#modellifecycle) | no |  | A structure describing the current state of the model in its life cycle. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of the tags associated with the model package. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide. |
| `CustomerMetadataProperties` | map<string, string> | no | length 1..50 | The metadata properties for the model package. |
| `DriftCheckBaselines` | [DriftCheckBaselines](shapes-6.md#driftcheckbaselines) | no |  | Represents the drift check baselines that can be used when the model monitor is set using the model package. |
| `SkipModelValidation` | [SkipModelValidation](shapes-9.md#skipmodelvalidation) | no |  | Indicates if you want to skip model validation. |

### ModelPackageGroup

- Kind: structure
- A group of versioned models in the Model Registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageGroupName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model group. |
| `ModelPackageGroupArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package-group/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model group. |
| `ModelPackageGroupDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The description for the model group. |
| `CreationTime` | timestamp | no |  | The time that the model group was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `ModelPackageGroupStatus` | [ModelPackageGroupStatus](shapes-6.md#modelpackagegroupstatus) | no |  | The status of the model group. This can be one of the following values.<br>- `PENDING` - The model group is pending being created.<br>- `IN_PROGRESS` - The model group is in the process of being created.<br>- `COMPLETED` - The model group was successfully created.<br>- `FAILED` - The model group failed.<br>- `DELETING` - The model group is in the process of being deleted.<br>- `DELETE_FAILED` - SageMaker failed to delete the model group. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of the tags associated with the model group. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide. |

### ModelPackageValidationProfile

- Kind: structure
- Contains data, such as the inputs and targeted instance types that are used in the process of validating the model package.<br>The data provided in the validation profile is made available to your buyers on Amazon Web Services Marketplace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the profile for the model package. |
| `TransformJobDefinition` | [TransformJobDefinition](shapes-11.md#transformjobdefinition) | yes |  | The `TransformJobDefinition` object that describes the transform job used for the validation of the model package. |

### ModelPackageValidationSpecification

- Kind: structure
- Specifies batch transform jobs that SageMaker runs to validate your model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValidationRole` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The IAM roles to be used for the validation of the model package. |
| `ValidationProfiles` | list<[ModelPackageValidationProfile](shapes-11.md#modelpackagevalidationprofile)> | yes | length 0..1 | An array of `ModelPackageValidationProfile` objects, each of which specifies a batch transform job that SageMaker runs to validate your model package. |

### OnlineStoreConfig

- Kind: structure
- Use this to specify the Amazon Web Services Key Management Service (KMS) Key ID, or `KMSKeyId`, for at rest data encryption. You can turn `OnlineStore` on or off by specifying the `EnableOnlineStore` flag at General Assembly.<br>The default value is `False`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityConfig` | [OnlineStoreSecurityConfig](shapes-7.md#onlinestoresecurityconfig) | no |  | Use to specify KMS Key ID (`KMSKeyId`) for at-rest encryption of your `OnlineStore`. |
| `EnableOnlineStore` | boolean | no |  | Turn `OnlineStore` off by specifying `False` for the `EnableOnlineStore` flag. Turn `OnlineStore` on by specifying `True` for the `EnableOnlineStore` flag.<br>The default value is `False`. |
| `TtlDuration` | [TtlDuration](shapes-11.md#ttlduration) | no |  | Time to live duration, where the record is hard deleted after the expiration time is reached; `ExpiresAt` = `EventTime` + `TtlDuration`. For information on HardDelete, see the [DeleteRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_DeleteRecord.html) API in the Amazon SageMaker API Reference guide. |
| `StorageType` | [StorageType](shapes-10.md#storagetype) | no |  | Option for different tiers of low latency storage for real-time data retrieval.<br>- `Standard`: A managed low latency data store for feature groups.<br>- `Standard_V2`: A managed low latency data store for feature groups that supports partial updates to individual features using the [UpdateRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_UpdateRecord.html) operation. Choose this storage type at feature group creation time if your use case requires updating specific feature values without rewriting the entire record.<br>- `InMemory`: A managed data store for feature groups that supports very low latency retrieval. |

### OnlineStoreConfigUpdate

- Kind: structure
- Updates the feature group online store configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TtlDuration` | [TtlDuration](shapes-11.md#ttlduration) | no |  | Time to live duration, where the record is hard deleted after the expiration time is reached; `ExpiresAt` = `EventTime` + `TtlDuration`. For information on HardDelete, see the [DeleteRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_DeleteRecord.html) API in the Amazon SageMaker API Reference guide. |
| `StorageType` | [StorageType](shapes-10.md#storagetype) | no |  | The online store storage type to migrate the feature group to. Use this parameter to migrate an existing feature group from `Standard` to `Standard_V2` storage format, enabling support for the [UpdateRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_UpdateRecord.html) operation. Migration is a one-way operation and cannot be reversed. |

### PendingDeploymentSummary

- Kind: structure
- The summary of an in-progress deployment when an endpoint is creating or updating with a new endpoint configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint configuration used in the deployment. |
| `ProductionVariants` | list<[PendingProductionVariantSummary](shapes-11.md#pendingproductionvariantsummary)> | no | length 1.. | An array of [PendingProductionVariantSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_PendingProductionVariantSummary.html) objects, one for each model hosted behind this endpoint for the in-progress deployment. |
| `StartTime` | timestamp | no |  | The start time of the deployment. |
| `ShadowProductionVariants` | list<[PendingProductionVariantSummary](shapes-11.md#pendingproductionvariantsummary)> | no | length 1.. | An array of [PendingProductionVariantSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_PendingProductionVariantSummary.html) objects, one for each model hosted behind this endpoint in shadow mode with production traffic replicated from the model specified on `ProductionVariants` for the in-progress deployment. |

### PendingProductionVariantSummary

- Kind: structure
- The production variant summary for a deployment when an endpoint is creating or updating with the [CreateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpoint.html) or [UpdateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpoint.html) operations. Describes the `VariantStatus`, weight and capacity for a production variant associated with an endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VariantName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the variant. |
| `DeployedImages` | list<[DeployedImage](shapes-3.md#deployedimage)> | no |  | An array of `DeployedImage` objects that specify the Amazon EC2 Container Registry paths of the inference images deployed on instances of this `ProductionVariant`. |
| `CurrentWeight` | float | no | range 0.. | The weight associated with the variant. |
| `DesiredWeight` | float | no | range 0.. | The requested weight for the variant in this deployment, as specified in the endpoint configuration for the endpoint. The value is taken from the request to the [CreateEndpointConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpointConfig.html) operation. |
| `CurrentInstanceCount` | integer | no | range 0.. | The number of instances associated with the variant. |
| `DesiredInstanceCount` | integer | no | range 0.. | The number of instances requested in this deployment, as specified in the endpoint configuration for the endpoint. The value is taken from the request to the [CreateEndpointConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpointConfig.html) operation. |
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | no |  | The type of instances associated with the variant. |
| `InstancePools` | list<[InstancePoolSummary](shapes-8.md#instancepoolsummary)> | no | length 1.. | A list of instance pools for the production variant. Each pool indicates the instance type and the current number of instances of that type. |
| `AcceleratorType` | [ProductionVariantAcceleratorType](shapes-8.md#productionvariantacceleratortype) | no |  | This parameter is no longer supported. Elastic Inference (EI) is no longer available.<br>This parameter was used to specify the size of the EI instance to use for the production variant. |
| `VariantStatus` | list<[ProductionVariantStatus](shapes-11.md#productionvariantstatus)> | no | length 0..5 | The endpoint variant status which describes the current deployment stage status or operational status. |
| `CurrentServerlessConfig` | [ProductionVariantServerlessConfig](shapes-8.md#productionvariantserverlessconfig) | no |  | The serverless configuration for the endpoint. |
| `DesiredServerlessConfig` | [ProductionVariantServerlessConfig](shapes-8.md#productionvariantserverlessconfig) | no |  | The serverless configuration requested for this deployment, as specified in the endpoint configuration for the endpoint. |
| `ManagedInstanceScaling` | [ProductionVariantManagedInstanceScaling](shapes-8.md#productionvariantmanagedinstancescaling) | no |  | Settings that control the range in the number of instances that the endpoint provisions as it scales up or down to accommodate traffic. |
| `RoutingConfig` | [ProductionVariantRoutingConfig](shapes-9.md#productionvariantroutingconfig) | no |  | Settings that control how the endpoint routes incoming traffic to the instances that the endpoint hosts. |
| `AcceleratorPartitionLayouts` | list<[AcceleratorPartitionLayout](shapes-1.md#acceleratorpartitionlayout)> | no | length ..32 | The accelerator partition layout that SageMaker is applying to this production variant. On NVIDIA GPUs, the profiles are Multi-Instance GPU (MIG) profiles. SageMaker returns the accelerator partition layout as you provided it in the pending deployment configuration, without normalization. |

### Pipeline

- Kind: structure
- A SageMaker Model Building Pipeline instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the pipeline. |
| `PipelineName` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the pipeline. |
| `PipelineDisplayName` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The display name of the pipeline. |
| `PipelineDescription` | string | no | length 0..3072; pattern `.*` | The description of the pipeline. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the role that created the pipeline. |
| `PipelineStatus` | [PipelineStatus](shapes-7.md#pipelinestatus) | no |  | The status of the pipeline. |
| `CreationTime` | timestamp | no |  | The creation time of the pipeline. |
| `LastModifiedTime` | timestamp | no |  | The time that the pipeline was last modified. |
| `LastRunTime` | timestamp | no |  | The time when the pipeline was last run. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `ParallelismConfiguration` | [ParallelismConfiguration](shapes-7.md#parallelismconfiguration) | no |  | The parallelism configuration applied to the pipeline. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags that apply to the pipeline. |

### PipelineExecution

- Kind: structure
- An execution of a pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the pipeline that was executed. |
| `PipelineExecutionArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |
| `PipelineExecutionDisplayName` | string | no | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the pipeline execution. |
| `PipelineExecutionStatus` | [PipelineExecutionStatus](shapes-7.md#pipelineexecutionstatus) | no |  | The status of the pipeline status. |
| `PipelineExecutionDescription` | string | no | length 0..3072; pattern `.*` | The description of the pipeline execution. |
| `PipelineExperimentConfig` | [PipelineExperimentConfig](shapes-7.md#pipelineexperimentconfig) | no |  |  |
| `FailureReason` | string | no | length 0..1300; pattern `.*` | If the execution failed, a message describing why. |
| `CreationTime` | timestamp | no |  | The creation time of the pipeline execution. |
| `LastModifiedTime` | timestamp | no |  | The time that the pipeline execution was last modified. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `ParallelismConfiguration` | [ParallelismConfiguration](shapes-7.md#parallelismconfiguration) | no |  | The parallelism configuration applied to the pipeline execution. |
| `SelectiveExecutionConfig` | [SelectiveExecutionConfig](shapes-9.md#selectiveexecutionconfig) | no |  | The selective execution configuration applied to the pipeline run. |
| `PipelineParameters` | list<[Parameter](shapes-7.md#parameter)> | no | length 0..200 | Contains a list of pipeline parameters. This list can be empty. |
| `PipelineVersionId` | long | no | range 1.. | The ID of the pipeline version that started this execution. |
| `PipelineVersionDisplayName` | string | no | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the pipeline version that started this execution. |

### PipelineExecutionStep

- Kind: structure
- An execution of a step in a pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepName` | string | no | length 0..64; pattern `^[A-Za-z0-9\-_]*$` | The name of the step that is executed. |
| `StepDisplayName` | string | no | length 0..256; pattern `.*` | The display name of the step. |
| `StepDescription` | string | no | length 0..3072; pattern `.*` | The description of the step. |
| `StartTime` | timestamp | no |  | The time that the step started executing. |
| `EndTime` | timestamp | no |  | The time that the step stopped executing. |
| `StepStatus` | [StepStatus](shapes-10.md#stepstatus) | no |  | The status of the step execution. |
| `CacheHitResult` | [CacheHitResult](shapes-2.md#cachehitresult) | no |  | If this pipeline execution step was cached, details on the cache hit. |
| `FailureReason` | string | no | length 0..1024 | The reason why the step failed execution. This is only returned if the step failed its execution. |
| `Metadata` | [PipelineExecutionStepMetadata](shapes-11.md#pipelineexecutionstepmetadata) | no |  | Metadata to run the pipeline step. |
| `AttemptCount` | integer | no |  | The current attempt of the execution step. For more information, see [Retry Policy for SageMaker Pipelines steps](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines-retry-policy.html). |
| `SelectiveExecutionResult` | [SelectiveExecutionResult](shapes-9.md#selectiveexecutionresult) | no |  | The ARN from an execution of the current pipeline from which results are reused for this step. |
| `IterationContext` | [IterationContext](shapes-5.md#iterationcontext) | no |  | The context for the iteration of a ForEach step that generated this step execution. |

### PipelineExecutionStepMetadata

- Kind: structure
- Metadata for a step execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingJob` | [TrainingJobStepMetadata](shapes-10.md#trainingjobstepmetadata) | no |  | The Amazon Resource Name (ARN) of the training job that was run by this step execution. |
| `ProcessingJob` | [ProcessingJobStepMetadata](shapes-7.md#processingjobstepmetadata) | no |  | The Amazon Resource Name (ARN) of the processing job that was run by this step execution. |
| `TransformJob` | [TransformJobStepMetadata](shapes-11.md#transformjobstepmetadata) | no |  | The Amazon Resource Name (ARN) of the transform job that was run by this step execution. |
| `TuningJob` | [TuningJobStepMetaData](shapes-11.md#tuningjobstepmetadata) | no |  | The Amazon Resource Name (ARN) of the tuning job that was run by this step execution. |
| `Model` | [ModelStepMetadata](shapes-6.md#modelstepmetadata) | no |  | The Amazon Resource Name (ARN) of the model that was created by this step execution. |
| `RegisterModel` | [RegisterModelStepMetadata](shapes-8.md#registermodelstepmetadata) | no |  | The Amazon Resource Name (ARN) of the model package that the model was registered to by this step execution. |
| `Condition` | [ConditionStepMetadata](shapes-3.md#conditionstepmetadata) | no |  | The outcome of the condition evaluation that was run by this step execution. |
| `Callback` | [CallbackStepMetadata](shapes-7.md#callbackstepmetadata) | no |  | The URL of the Amazon SQS queue used by this step execution, the pipeline generated token, and a list of output parameters. |
| `Lambda` | [LambdaStepMetadata](shapes-7.md#lambdastepmetadata) | no |  | The Amazon Resource Name (ARN) of the Lambda function that was run by this step execution and a list of output parameters. |
| `EMR` | [EMRStepMetadata](shapes-3.md#emrstepmetadata) | no |  | The configurations and outcomes of an Amazon EMR step execution. |
| `EMRServerless` | [EMRServerlessStepMetadata](shapes-3.md#emrserverlessstepmetadata) | no |  | The configurations and outcomes of an Amazon EMR Serverless step execution. |
| `QualityCheck` | [QualityCheckStepMetadata](shapes-8.md#qualitycheckstepmetadata) | no |  | The configurations and outcomes of the check step execution. This includes:<br>- The type of the check conducted.<br>- The Amazon S3 URIs of baseline constraints and statistics files to be used for the drift check.<br>- The Amazon S3 URIs of newly calculated baseline constraints and statistics.<br>- The model package group name provided.<br>- The Amazon S3 URI of the violation report if violations detected.<br>- The Amazon Resource Name (ARN) of check processing job initiated by the step execution.<br>- The Boolean flags indicating if the drift check is skipped.<br>- If step property `BaselineUsedForDriftCheck` is set the same as `CalculatedBaseline`. |
| `ClarifyCheck` | [ClarifyCheckStepMetadata](shapes-2.md#clarifycheckstepmetadata) | no |  | Container for the metadata for a Clarify check step. The configurations and outcomes of the check step execution. This includes:<br>- The type of the check conducted,<br>- The Amazon S3 URIs of baseline constraints and statistics files to be used for the drift check.<br>- The Amazon S3 URIs of newly calculated baseline constraints and statistics.<br>- The model package group name provided.<br>- The Amazon S3 URI of the violation report if violations detected.<br>- The Amazon Resource Name (ARN) of check processing job initiated by the step execution.<br>- The boolean flags indicating if the drift check is skipped.<br>- If step property `BaselineUsedForDriftCheck` is set the same as `CalculatedBaseline`. |
| `Fail` | [FailStepMetadata](shapes-4.md#failstepmetadata) | no |  | The configurations and outcomes of a Fail step execution. |
| `AutoMLJob` | [AutoMLJobStepMetadata](shapes-1.md#automljobstepmetadata) | no |  | The Amazon Resource Name (ARN) of the AutoML job that was run by this step. |
| `Endpoint` | [EndpointStepMetadata](shapes-3.md#endpointstepmetadata) | no |  | The endpoint that was invoked during this step execution. |
| `EndpointConfig` | [EndpointConfigStepMetadata](shapes-3.md#endpointconfigstepmetadata) | no |  | The endpoint configuration used to create an endpoint during this step execution. |
| `BedrockCustomModel` | [BedrockCustomModelMetadata](shapes-2.md#bedrockcustommodelmetadata) | no |  | The metadata of the Amazon Bedrock custom model used in the pipeline execution step. |
| `BedrockCustomModelDeployment` | [BedrockCustomModelDeploymentMetadata](shapes-2.md#bedrockcustommodeldeploymentmetadata) | no |  | The metadata of the Amazon Bedrock custom model deployment used in pipeline execution step. |
| `BedrockProvisionedModelThroughput` | [BedrockProvisionedModelThroughputMetadata](shapes-2.md#bedrockprovisionedmodelthroughputmetadata) | no |  | The metadata of the Amazon Bedrock provisioned model throughput used in the pipeline execution step. |
| `BedrockModelImport` | [BedrockModelImportMetadata](shapes-2.md#bedrockmodelimportmetadata) | no |  | The metadata of Amazon Bedrock model import used in pipeline execution step. |
| `InferenceComponent` | [InferenceComponentMetadata](shapes-4.md#inferencecomponentmetadata) | no |  | The metadata of the inference component used in pipeline execution step. |
| `Lineage` | [LineageMetadata](shapes-5.md#lineagemetadata) | no |  | The metadata of the lineage used in pipeline execution step. |
| `Job` | [JobStepMetadata](shapes-5.md#jobstepmetadata) | no |  | The metadata for a SageMaker job used in a pipeline execution step. |
| `Athena` | [AthenaStepMetadata](shapes-1.md#athenastepmetadata) | no |  | The metadata for the Athena step execution. |
| `Cleanup` | [CleanupStepMetadata](shapes-2.md#cleanupstepmetadata) | no |  | The metadata for the cleanup step execution. |
| `ForEach` | [ForEachStepMetadata](shapes-4.md#foreachstepmetadata) | no |  | The metadata for the ForEach step execution. |
| `HubContent` | [HubContentStepMetadata](shapes-4.md#hubcontentstepmetadata) | no |  | The metadata for the HubContent step execution. |

### PipelineVersion

- Kind: structure
- The version of the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the pipeline. |
| `PipelineVersionId` | long | no | range 1.. | The ID of the pipeline version. |
| `PipelineVersionDisplayName` | string | no | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the pipeline version. |
| `PipelineVersionDescription` | string | no | length 0..3072; pattern `.*` | The description of the pipeline version. |
| `CreationTime` | timestamp | no |  | The creation time of the pipeline version. |
| `LastModifiedTime` | timestamp | no |  | The time when the pipeline version was last modified. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `LastExecutedPipelineExecutionArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the most recent pipeline execution created from this pipeline version. |
| `LastExecutedPipelineExecutionDisplayName` | string | no | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the most recent pipeline execution created from this pipeline version. |
| `LastExecutedPipelineExecutionStatus` | [PipelineExecutionStatus](shapes-7.md#pipelineexecutionstatus) | no |  | The status of the most recent pipeline execution created from this pipeline version. |
| `PipelineVersionAliases` | list<string> | no | length 0..10 | The aliases assigned to the pipeline version. |

### ProductionVariantStatus

- Kind: structure
- Describes the status of the production variant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [VariantStatus](shapes-11.md#variantstatus) | yes |  | The endpoint variant status which describes the current deployment stage status or operational status.<br>- `Creating`: Creating inference resources for the production variant.<br>- `Deleting`: Terminating inference resources for the production variant.<br>- `Updating`: Updating capacity for the production variant.<br>- `ActivatingTraffic`: Turning on traffic for the production variant.<br>- `Baking`: Waiting period to monitor the CloudWatch alarms in the automatic rollback configuration. |
| `StatusMessage` | string | no | length 0..1024 | A message that describes the status of the production variant. |
| `StartTime` | timestamp | no |  | The start time of the current status change. |

### ProductionVariantSummary

- Kind: structure
- Describes weight and capacities for a production variant associated with an endpoint. If you sent a request to the `UpdateEndpointWeightsAndCapacities` API and the endpoint status is `Updating`, you get different desired and current values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VariantName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the variant. |
| `DeployedImages` | list<[DeployedImage](shapes-3.md#deployedimage)> | no |  | An array of `DeployedImage` objects that specify the Amazon EC2 Container Registry paths of the inference images deployed on instances of this `ProductionVariant`. |
| `CurrentWeight` | float | no | range 0.. | The weight associated with the variant. |
| `DesiredWeight` | float | no | range 0.. | The requested weight, as specified in the `UpdateEndpointWeightsAndCapacities` request. |
| `CurrentInstanceCount` | integer | no | range 0.. | The number of instances associated with the variant. |
| `DesiredInstanceCount` | integer | no | range 0.. | The number of instances requested in the `UpdateEndpointWeightsAndCapacities` request. |
| `InstancePools` | list<[InstancePoolSummary](shapes-8.md#instancepoolsummary)> | no | length 1.. | A list of instance pools for the production variant. Each pool indicates the instance type and the current number of instances of that type. |
| `VariantStatus` | list<[ProductionVariantStatus](shapes-11.md#productionvariantstatus)> | no | length 0..5 | The endpoint variant status which describes the current deployment stage status or operational status. |
| `CurrentServerlessConfig` | [ProductionVariantServerlessConfig](shapes-8.md#productionvariantserverlessconfig) | no |  | The serverless configuration for the endpoint. |
| `DesiredServerlessConfig` | [ProductionVariantServerlessConfig](shapes-8.md#productionvariantserverlessconfig) | no |  | The serverless configuration requested for the endpoint update. |
| `ManagedInstanceScaling` | [ProductionVariantManagedInstanceScaling](shapes-8.md#productionvariantmanagedinstancescaling) | no |  | Settings that control the range in the number of instances that the endpoint provisions as it scales up or down to accommodate traffic. |
| `RoutingConfig` | [ProductionVariantRoutingConfig](shapes-9.md#productionvariantroutingconfig) | no |  | Settings that control how the endpoint routes incoming traffic to the instances that the endpoint hosts. |
| `CapacityReservationConfig` | [ProductionVariantCapacityReservationSummary](shapes-8.md#productionvariantcapacityreservationsummary) | no |  | Settings for the capacity reservation for the compute instances that SageMaker AI reserves for an endpoint. |
| `AcceleratorPartitionLayouts` | list<[AcceleratorPartitionLayout](shapes-1.md#acceleratorpartitionlayout)> | no | length ..32 | The accelerator partition layout that SageMaker applies to this production variant. On NVIDIA GPUs, the profiles are Multi-Instance GPU (MIG) profiles. SageMaker returns the accelerator partition layout as you provided it when you created the variant, without normalization. |

### Project

- Kind: structure
- The properties of a project as returned by the Search API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:project/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the project. |
| `ProjectName` | string | no | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the project. |
| `ProjectId` | string | no | length 1..20; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The ID of the project. |
| `ProjectDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The description of the project. |
| `ServiceCatalogProvisioningDetails` | [ServiceCatalogProvisioningDetails](shapes-9.md#servicecatalogprovisioningdetails) | no |  |  |
| `ServiceCatalogProvisionedProductDetails` | [ServiceCatalogProvisionedProductDetails](shapes-9.md#servicecatalogprovisionedproductdetails) | no |  |  |
| `ProjectStatus` | [ProjectStatus](shapes-8.md#projectstatus) | no |  | The status of the project. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  | Who created the project. |
| `CreationTime` | timestamp | no |  | A timestamp specifying when the project was created. |
| `TemplateProviderDetails` | list<[TemplateProviderDetail](shapes-10.md#templateproviderdetail)> | no | length 1..1 | An array of template providers associated with the project. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |
| `LastModifiedTime` | timestamp | no |  | A timestamp container for when the project was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `ProjectType` | [ProjectType](shapes-8.md#projecttype) | no |  | The type of the project. If this value is not returned, the project is a `CLASSIC` project. |
| `ProjectConfigDetails` | [ProjectConfigDetails](shapes-8.md#projectconfigdetails) | no |  | The configuration of a `STANDARD` project. Returned only for `STANDARD` projects. |

### PublicWorkforceTaskPrice

- Kind: structure
- Defines the amount of money paid to an Amazon Mechanical Turk worker for each task performed.<br>Use one of the following prices for bounding box tasks. Prices are in US dollars and should be based on the complexity of the task; the longer it takes in your initial testing, the more you should offer.<br>- 0.036<br>- 0.048<br>- 0.060<br>- 0.072<br>- 0.120<br>- 0.240<br>- 0.360<br>- 0.480<br>- 0.600<br>- 0.720<br>- 0.840<br>- 0.960<br>- 1.080<br>- 1.200<br>Use one of the following prices for image classification, text classification, and custom tasks. Prices are in US dollars.<br>- 0.012<br>- 0.024<br>- 0.036<br>- 0.048<br>- 0.060<br>- 0.072<br>- 0.120<br>- 0.240<br>- 0.360<br>- 0.480<br>- 0.600<br>- 0.720<br>- 0.840<br>- 0.960<br>- 1.080<br>- 1.200<br>Use one of the following prices for semantic segmentation tasks. Prices are in US dollars.<br>- 0.840<br>- 0.960<br>- 1.080<br>- 1.200<br>Use one of the following prices for Textract AnalyzeDocument Important Form Key Amazon Augmented AI review tasks. Prices are in US dollars.<br>- 2.400<br>- 2.280<br>- 2.160<br>- 2.040<br>- 1.920<br>- 1.800<br>- 1.680<br>- 1.560<br>- 1.440<br>- 1.320<br>- 1.200<br>- 1.080<br>- 0.960<br>- 0.840<br>- 0.720<br>- 0.600<br>- 0.480<br>- 0.360<br>- 0.240<br>- 0.120<br>- 0.072<br>- 0.060<br>- 0.048<br>- 0.036<br>- 0.024<br>- 0.012<br>Use one of the following prices for Rekognition DetectModerationLabels Amazon Augmented AI review tasks. Prices are in US dollars.<br>- 1.200<br>- 1.080<br>- 0.960<br>- 0.840<br>- 0.720<br>- 0.600<br>- 0.480<br>- 0.360<br>- 0.240<br>- 0.120<br>- 0.072<br>- 0.060<br>- 0.048<br>- 0.036<br>- 0.024<br>- 0.012<br>Use one of the following prices for Amazon Augmented AI custom human review tasks. Prices are in US dollars.<br>- 1.200<br>- 1.080<br>- 0.960<br>- 0.840<br>- 0.720<br>- 0.600<br>- 0.480<br>- 0.360<br>- 0.240<br>- 0.120<br>- 0.072<br>- 0.060<br>- 0.048<br>- 0.036<br>- 0.024<br>- 0.012

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmountInUsd` | [USD](shapes-11.md#usd) | no |  | Defines the amount of money paid to an Amazon Mechanical Turk worker in United States dollars. |

### TrainingSessionOutputConfig

- Kind: structure
- The output configuration for a training session, including the Amazon S3 location for checkpoints and model artifacts, and optional encryption settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Location` | [TrainingSessionS3Location](shapes-11.md#trainingsessions3location) | yes |  | The Amazon S3 location where training session outputs, including checkpoints and model artifacts, are stored. |

### TrainingSessionS3Location

- Kind: structure
- Specifies the Amazon S3 path and optional encryption settings for training session output data, including checkpoints, model artifacts, and invocation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 1..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 path where training session outputs are stored. |
| `KmsKeyArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:kms:[a-z0-9\-]+:[0-9]{12}:key/(mrk-)?[a-f0-9\-]+$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt output data. If not specified, the default Amazon S3 encryption is used. |

### TrainingSessionStatus

- Kind: enum
- The status of a training session.

| Value | Description |
|---|---|
| `Created` |  |
| `Blocked` |  |
| `Running` |  |
| `Failed` |  |
| `Scheduled` |  |
| `Stopping` |  |
| `Stopped` |  |
| `Expired` |  |
| `Deleting` |  |
| `DeletionFailed` |  |

### TrainingSessionSummary

- Kind: structure
- Contains summary information about a training session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingSessionArn` | string | yes | length 0..256; pattern `^arn:(aws[a-z\-]*):sagemaker:[a-z0-9\-]+:[0-9]{12}:training-session/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the training session. |
| `TrainingSessionStatus` | [TrainingSessionStatus](shapes-11.md#trainingsessionstatus) | yes |  | The current status of the training session. |
| `CreationTime` | timestamp | yes |  | The date and time that the training session was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the training session was last modified. |

### TrainingSpecification

- Kind: structure
- Defines how the algorithm is used for a training job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingImage` | string | yes | length 0..255; pattern `^[\S]+$` | The Amazon ECR registry path of the Docker image that contains the training algorithm. |
| `TrainingImageDigest` | string | no | length 0..72; pattern `^[Ss][Hh][Aa]256:[0-9a-fA-F]{64}$` | An MD5 hash of the training algorithm that identifies the Docker image used for training. |
| `SupportedHyperParameters` | list<[HyperParameterSpecification](shapes-7.md#hyperparameterspecification)> | no | length 0..100 | A list of the `HyperParameterSpecification` objects, that define the supported hyperparameters. This is required if the algorithm supports automatic model tuning.> |
| `SupportedTrainingInstanceTypes` | list<[TrainingInstanceType](shapes-10.md#traininginstancetype)> | yes |  | A list of the instance types that this algorithm can use for training. |
| `SupportsDistributedTraining` | boolean | no |  | Indicates whether the algorithm supports distributed training. If set to false, buyers can't request more than one instance during training. |
| `MetricDefinitions` | list<[MetricDefinition](shapes-5.md#metricdefinition)> | no | length 0..40 | A list of `MetricDefinition` objects, which are used for parsing metrics generated by the algorithm. |
| `TrainingChannels` | list<[ChannelSpecification](shapes-10.md#channelspecification)> | yes | length 1..8 | A list of `ChannelSpecification` objects, which specify the input sources to be used by the algorithm. |
| `SupportedTuningJobObjectiveMetrics` | list<[HyperParameterTuningJobObjective](shapes-4.md#hyperparametertuningjobobjective)> | no |  | A list of the metrics that the algorithm emits that can be used as the objective metric in a hyperparameter tuning job. |
| `AdditionalS3DataSource` | [AdditionalS3DataSource](shapes-3.md#additionals3datasource) | no |  | The additional data source used during the training job. |

### TransformDataSource

- Kind: structure
- Describes the location of the channel data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DataSource` | [TransformS3DataSource](shapes-11.md#transforms3datasource) | yes |  | The S3 location of the data source that is associated with a channel. |

### TransformInput

- Kind: structure
- Describes the input source of a transform job and the way the transform job consumes it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [TransformDataSource](shapes-11.md#transformdatasource) | yes |  | Describes the location of the channel data, which is, the S3 location of the input data that the model can consume. |
| `ContentType` | string | no | length 0..256; pattern `.*` | The multipurpose internet mail extension (MIME) type of the data. Amazon SageMaker uses the MIME type with each http call to transfer data to the transform job. |
| `CompressionType` | [CompressionType](shapes-3.md#compressiontype) | no |  | If your transform data is compressed, specify the compression type. Amazon SageMaker automatically decompresses the data for the transform job accordingly. The default value is `None`. |
| `SplitType` | [SplitType](shapes-9.md#splittype) | no |  | The method to use to split the transform job's data files into smaller batches. Splitting is necessary when the total size of each object is too large to fit in a single request. You can also use data splitting to improve performance by processing multiple concurrent mini-batches. The default value for `SplitType` is `None`, which indicates that input data files are not split, and request payloads contain the entire contents of an input object. Set the value of this parameter to `Line` to split records on a newline character boundary. `SplitType` also supports a number of record-oriented binary data formats. Currently, the supported record formats are:<br>- RecordIO<br>- TFRecord<br>When splitting is enabled, the size of a mini-batch depends on the values of the `BatchStrategy` and `MaxPayloadInMB` parameters. When the value of `BatchStrategy` is `MultiRecord`, Amazon SageMaker sends the maximum number of records in each request, up to the `MaxPayloadInMB` limit. If the value of `BatchStrategy` is `SingleRecord`, Amazon SageMaker sends individual records in each request.<br>Note:<br>Some data formats represent a record as a binary payload wrapped with extra padding bytes. When splitting is applied to a binary data format, padding is removed if the value of `BatchStrategy` is set to `SingleRecord`. Padding is not removed if the value of `BatchStrategy` is set to `MultiRecord`.<br>For more information about `RecordIO`, see [Create a Dataset Using RecordIO](https://mxnet.apache.org/api/faq/recordio) in the MXNet documentation. For more information about `TFRecord`, see [Consuming TFRecord data](https://www.tensorflow.org/guide/data#consuming_tfrecord_data) in the TensorFlow documentation. |

### TransformInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.m4.xlarge` |  |
| `ml.m4.2xlarge` |  |
| `ml.m4.4xlarge` |  |
| `ml.m4.10xlarge` |  |
| `ml.m4.16xlarge` |  |
| `ml.c4.xlarge` |  |
| `ml.c4.2xlarge` |  |
| `ml.c4.4xlarge` |  |
| `ml.c4.8xlarge` |  |
| `ml.p2.xlarge` |  |
| `ml.p2.8xlarge` |  |
| `ml.p2.16xlarge` |  |
| `ml.p3.2xlarge` |  |
| `ml.p3.8xlarge` |  |
| `ml.p3.16xlarge` |  |
| `ml.c5.xlarge` |  |
| `ml.c5.2xlarge` |  |
| `ml.c5.4xlarge` |  |
| `ml.c5.9xlarge` |  |
| `ml.c5.18xlarge` |  |
| `ml.m5.large` |  |
| `ml.m5.xlarge` |  |
| `ml.m5.2xlarge` |  |
| `ml.m5.4xlarge` |  |
| `ml.m5.12xlarge` |  |
| `ml.m5.24xlarge` |  |
| `ml.m6i.large` |  |
| `ml.m6i.xlarge` |  |
| `ml.m6i.2xlarge` |  |
| `ml.m6i.4xlarge` |  |
| `ml.m6i.8xlarge` |  |
| `ml.m6i.12xlarge` |  |
| `ml.m6i.16xlarge` |  |
| `ml.m6i.24xlarge` |  |
| `ml.m6i.32xlarge` |  |
| `ml.c6i.large` |  |
| `ml.c6i.xlarge` |  |
| `ml.c6i.2xlarge` |  |
| `ml.c6i.4xlarge` |  |
| `ml.c6i.8xlarge` |  |
| `ml.c6i.12xlarge` |  |
| `ml.c6i.16xlarge` |  |
| `ml.c6i.24xlarge` |  |
| `ml.c6i.32xlarge` |  |
| `ml.r6i.large` |  |
| `ml.r6i.xlarge` |  |
| `ml.r6i.2xlarge` |  |
| `ml.r6i.4xlarge` |  |
| `ml.r6i.8xlarge` |  |
| `ml.r6i.12xlarge` |  |
| `ml.r6i.16xlarge` |  |
| `ml.r6i.24xlarge` |  |
| `ml.r6i.32xlarge` |  |
| `ml.m7i.large` |  |
| `ml.m7i.xlarge` |  |
| `ml.m7i.2xlarge` |  |
| `ml.m7i.4xlarge` |  |
| `ml.m7i.8xlarge` |  |
| `ml.m7i.12xlarge` |  |
| `ml.m7i.16xlarge` |  |
| `ml.m7i.24xlarge` |  |
| `ml.m7i.48xlarge` |  |
| `ml.c7i.large` |  |
| `ml.c7i.xlarge` |  |
| `ml.c7i.2xlarge` |  |
| `ml.c7i.4xlarge` |  |
| `ml.c7i.8xlarge` |  |
| `ml.c7i.12xlarge` |  |
| `ml.c7i.16xlarge` |  |
| `ml.c7i.24xlarge` |  |
| `ml.c7i.48xlarge` |  |
| `ml.r7i.large` |  |
| `ml.r7i.xlarge` |  |
| `ml.r7i.2xlarge` |  |
| `ml.r7i.4xlarge` |  |
| `ml.r7i.8xlarge` |  |
| `ml.r7i.12xlarge` |  |
| `ml.r7i.16xlarge` |  |
| `ml.r7i.24xlarge` |  |
| `ml.r7i.48xlarge` |  |
| `ml.g4dn.xlarge` |  |
| `ml.g4dn.2xlarge` |  |
| `ml.g4dn.4xlarge` |  |
| `ml.g4dn.8xlarge` |  |
| `ml.g4dn.12xlarge` |  |
| `ml.g4dn.16xlarge` |  |
| `ml.g5.xlarge` |  |
| `ml.g5.2xlarge` |  |
| `ml.g5.4xlarge` |  |
| `ml.g5.8xlarge` |  |
| `ml.g5.12xlarge` |  |
| `ml.g5.16xlarge` |  |
| `ml.g5.24xlarge` |  |
| `ml.g5.48xlarge` |  |
| `ml.trn1.2xlarge` |  |
| `ml.trn1.32xlarge` |  |
| `ml.inf2.xlarge` |  |
| `ml.inf2.8xlarge` |  |
| `ml.inf2.24xlarge` |  |
| `ml.inf2.48xlarge` |  |
| `ml.g6.xlarge` |  |
| `ml.g6.2xlarge` |  |
| `ml.g6.4xlarge` |  |
| `ml.g6.8xlarge` |  |
| `ml.g6.12xlarge` |  |
| `ml.g6.16xlarge` |  |
| `ml.g6.24xlarge` |  |
| `ml.g6.48xlarge` |  |
| `ml.g6e.xlarge` |  |
| `ml.g6e.2xlarge` |  |
| `ml.g6e.4xlarge` |  |
| `ml.g6e.8xlarge` |  |
| `ml.g6e.12xlarge` |  |
| `ml.g6e.16xlarge` |  |
| `ml.g6e.24xlarge` |  |
| `ml.g6e.48xlarge` |  |
| `ml.g7.2xlarge` |  |
| `ml.g7.4xlarge` |  |
| `ml.g7.8xlarge` |  |
| `ml.g7.12xlarge` |  |
| `ml.g7.24xlarge` |  |
| `ml.g7.48xlarge` |  |

### TransformJob

- Kind: structure
- A batch transform job. For information about SageMaker batch transform, see [Use Batch Transform](https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the transform job. |
| `TransformJobArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:transform-job/` | The Amazon Resource Name (ARN) of the transform job. |
| `TransformJobStatus` | [TransformJobStatus](shapes-11.md#transformjobstatus) | no |  | The status of the transform job.<br>Transform job statuses are:<br>- `InProgress` - The job is in progress.<br>- `Completed` - The job has completed.<br>- `Failed` - The transform job has failed. To see the reason for the failure, see the `FailureReason` field in the response to a `DescribeTransformJob` call.<br>- `Stopping` - The transform job is stopping.<br>- `Stopped` - The transform job has stopped. |
| `FailureReason` | string | no | length 0..1024 | If the transform job failed, the reason it failed. |
| `ModelName` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the model associated with the transform job. |
| `MaxConcurrentTransforms` | integer | no | range 0.. | The maximum number of parallel requests that can be sent to each instance in a transform job. If `MaxConcurrentTransforms` is set to 0 or left unset, SageMaker checks the optional execution-parameters to determine the settings for your chosen algorithm. If the execution-parameters endpoint is not enabled, the default value is 1. For built-in algorithms, you don't need to set a value for `MaxConcurrentTransforms`. |
| `ModelClientConfig` | [ModelClientConfig](shapes-6.md#modelclientconfig) | no |  |  |
| `MaxPayloadInMB` | integer | no | range 0.. | The maximum allowed size of the payload, in MB. A payload is the data portion of a record (without metadata). The value in `MaxPayloadInMB` must be greater than, or equal to, the size of a single record. To estimate the size of a record in MB, divide the size of your dataset by the number of records. To ensure that the records fit within the maximum payload size, we recommend using a slightly larger value. The default value is 6 MB. For cases where the payload might be arbitrarily large and is transmitted using HTTP chunked encoding, set the value to 0. This feature works only in supported algorithms. Currently, SageMaker built-in algorithms do not support HTTP chunked encoding. |
| `BatchStrategy` | [BatchStrategy](shapes-2.md#batchstrategy) | no |  | Specifies the number of records to include in a mini-batch for an HTTP inference request. A record is a single unit of input data that inference can be made on. For example, a single line in a CSV file is a record. |
| `Environment` | map<string, string> | no | length 0..16 | The environment variables to set in the Docker container. We support up to 16 key and values entries in the map. |
| `TransformInput` | [TransformInput](shapes-11.md#transforminput) | no |  |  |
| `TransformOutput` | [TransformOutput](shapes-11.md#transformoutput) | no |  |  |
| `DataCaptureConfig` | [BatchDataCaptureConfig](shapes-2.md#batchdatacaptureconfig) | no |  |  |
| `TransformResources` | [TransformResources](shapes-11.md#transformresources) | no |  |  |
| `CreationTime` | timestamp | no |  | A timestamp that shows when the transform Job was created. |
| `TransformStartTime` | timestamp | no |  | Indicates when the transform job starts on ML instances. You are billed for the time interval between this time and the value of `TransformEndTime`. |
| `TransformEndTime` | timestamp | no |  | Indicates when the transform job has been completed, or has stopped or failed. You are billed for the time interval between this time and the value of `TransformStartTime`. |
| `LabelingJobArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:labeling-job/` | The Amazon Resource Name (ARN) of the labeling job that created the transform job. |
| `AutoMLJobArn` | string | no | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | The Amazon Resource Name (ARN) of the AutoML job that created the transform job. |
| `DataProcessing` | [DataProcessing](shapes-5.md#dataprocessing) | no |  |  |
| `ExperimentConfig` | [ExperimentConfig](shapes-4.md#experimentconfig) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags associated with the transform job. |

### TransformJobDefinition

- Kind: structure
- Defines the input needed to run a transform job using the inference specification specified in the algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxConcurrentTransforms` | integer | no | range 0.. | The maximum number of parallel requests that can be sent to each instance in a transform job. The default value is 1. |
| `MaxPayloadInMB` | integer | no | range 0.. | The maximum payload size allowed, in MB. A payload is the data portion of a record (without metadata). |
| `BatchStrategy` | [BatchStrategy](shapes-2.md#batchstrategy) | no |  | A string that determines the number of records included in a single mini-batch.<br>`SingleRecord` means only one record is used per mini-batch. `MultiRecord` means a mini-batch is set to contain as many records that can fit within the `MaxPayloadInMB` limit. |
| `Environment` | map<string, string> | no | length 0..16 | The environment variables to set in the Docker container. We support up to 16 key and values entries in the map. |
| `TransformInput` | [TransformInput](shapes-11.md#transforminput) | yes |  | A description of the input source and the way the transform job consumes it. |
| `TransformOutput` | [TransformOutput](shapes-11.md#transformoutput) | yes |  | Identifies the Amazon S3 location where you want Amazon SageMaker to save the results from the transform job. |
| `TransformResources` | [TransformResources](shapes-11.md#transformresources) | yes |  | Identifies the ML compute instances for the transform job. |

### TransformJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### TransformJobStepMetadata

- Kind: structure
- Metadata for a transform job step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:transform-job/` | The Amazon Resource Name (ARN) of the transform job that was run by this step execution. |

### TransformJobSummary

- Kind: structure
- Provides a summary of a transform job. Multiple `TransformJobSummary` objects are returned as a list after in response to a [ListTransformJobs](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListTransformJobs.html) call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the transform job. |
| `TransformJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:transform-job/` | The Amazon Resource Name (ARN) of the transform job. |
| `CreationTime` | timestamp | yes |  | A timestamp that shows when the transform Job was created. |
| `TransformEndTime` | timestamp | no |  | Indicates when the transform job ends on compute instances. For successful jobs and stopped jobs, this is the exact time recorded after the results are uploaded. For failed jobs, this is when Amazon SageMaker detected that the job failed. |
| `LastModifiedTime` | timestamp | no |  | Indicates when the transform job was last modified. |
| `TransformJobStatus` | [TransformJobStatus](shapes-11.md#transformjobstatus) | yes |  | The status of the transform job. |
| `FailureReason` | string | no | length 0..1024 | If the transform job failed, the reason it failed. |

### TransformOutput

- Kind: structure
- Describes the results of a transform job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputPath` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 path where you want Amazon SageMaker to store the results of the transform job. For example, `s3://bucket-name/key-name-prefix`.<br>For every S3 object used as input for the transform job, batch transform stores the transformed data with an .`out` suffix in a corresponding subfolder in the location in the output prefix. For example, for the input data stored at `s3://bucket-name/input-name-prefix/dataset01/data.csv`, batch transform stores the transformed data at `s3://bucket-name/output-name-prefix/input-name-prefix/data.csv.out`. Batch transform doesn't upload partially processed objects. For an input S3 object that contains multiple records, it creates an .`out` file only if the transform job succeeds on the entire file. When the input contains multiple S3 objects, the batch transform job processes the listed S3 objects and uploads only the output for successfully processed objects. If any object fails in the transform job batch transform marks the job as failed to prompt investigation. |
| `Accept` | string | no | length 0..256; pattern `.*` | The MIME type used to specify the output data. Amazon SageMaker uses the MIME type with each http call to transfer data from the transform job. |
| `AssembleWith` | [AssemblyType](shapes-1.md#assemblytype) | no |  | Defines how to assemble the results of the transform job as a single S3 object. Choose a format that is most convenient to you. To concatenate the results in binary format, specify `None`. To add a newline character at the end of every transformed record, specify `Line`. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt the model artifacts at rest using Amazon S3 server-side encryption. The `KmsKeyId` can be any of the following formats:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias name ARN: `arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias`<br>If you don't provide a KMS key ID, Amazon SageMaker uses the default KMS key for Amazon S3 for your role's account. For more information, see [KMS-Managed Encryption Keys](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingKMSEncryption.html) in the Amazon Simple Storage Service Developer Guide.<br>The KMS key policy must grant permission to the IAM role that you specify in your [CreateModel](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateModel.html) request. For more information, see [Using Key Policies in Amazon Web Services KMS](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html) in the Amazon Web Services Key Management Service Developer Guide. |

### TransformResources

- Kind: structure
- Describes the resources, including ML instance types and ML instance count, to use for transform job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [TransformInstanceType](shapes-11.md#transforminstancetype) | yes |  | The ML compute instance type for the transform job. If you are using built-in algorithms to transform moderately sized datasets, we recommend using ml.m4.xlarge or `ml.m5.large`instance types. |
| `InstanceCount` | integer | yes | range 1.. | The number of ML compute instances to use in the transform job. The default value is `1`, and the maximum is `100`. For distributed transform jobs, specify a value greater than `1`. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt model data on the storage volume attached to the ML compute instance(s) that run the batch transform job.<br>Note:<br>Certain Nitro-based instances include local storage, dependent on the instance type. Local storage volumes are encrypted using a hardware module on the instance. You can't request a `VolumeKmsKeyId` when using an instance type with local storage.<br>For a list of instance types that support local instance storage, see [Instance Store Volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html#instance-store-volumes).<br>For more information about local instance storage encryption, see [SSD Instance Store Volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ssd-instance-store.html).<br>The `VolumeKmsKeyId` can be any of the following formats:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias name ARN: `arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias` |
| `TransformAmiVersion` | string | no | length 1..63; pattern `^[a-zA-Z0-9]+(-[a-zA-Z0-9]+)*$` | Specifies an option from a collection of preconfigured Amazon Machine Image (AMI) images. Each image is configured by Amazon Web Services with a set of software and driver versions.<br>al2-ami-sagemaker-batch-gpu-470<br>- Accelerator: GPU<br>- NVIDIA driver version: 470<br>al2-ami-sagemaker-batch-gpu-535<br>- Accelerator: GPU<br>- NVIDIA driver version: 535<br>al2-ami-sagemaker-batch-gpu-580<br>- Accelerator: GPU<br>- NVIDIA driver version: 580 |

### TransformS3DataSource

- Kind: structure
- Describes the S3 data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DataType` | [S3DataType](shapes-9.md#s3datatype) | yes |  | If you choose `S3Prefix`, `S3Uri` identifies a key name prefix. Amazon SageMaker uses all objects with the specified key name prefix for batch transform.<br>If you choose `ManifestFile`, `S3Uri` identifies an object that is a manifest file containing a list of object keys that you want Amazon SageMaker to use for batch transform.<br>The following values are compatible: `ManifestFile`, `S3Prefix`<br>The following value is not compatible: `AugmentedManifestFile` |
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Depending on the value specified for the `S3DataType`, identifies either a key name prefix or a manifest. For example:<br>- A key name prefix might look like this: `s3://bucketname/exampleprefix/`.<br>- A manifest might look like this: `s3://bucketname/example.manifest`<br>The manifest is an S3 object which is a JSON file with the following format:<br>`[ {"prefix": "s3://customer_bucket/some/prefix/"},`<br>`"relative/path/to/custdata-1",`<br>`"relative/path/custdata-2",`<br>`...`<br>`"relative/path/custdata-N"`<br>`]`<br>The preceding JSON matches the following `S3Uris`:<br>`s3://customer_bucket/some/prefix/relative/path/to/custdata-1`<br>`s3://customer_bucket/some/prefix/relative/path/custdata-2`<br>`...`<br>`s3://customer_bucket/some/prefix/relative/path/custdata-N`<br>The complete set of `S3Uris` in this manifest constitutes the input data for the channel for this datasource. The object that each `S3Uris` points to must be readable by the IAM role that Amazon SageMaker uses to perform tasks on your behalf. |

### Trial

- Kind: structure
- The properties of a trial as returned by the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial. |
| `TrialArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial/` | The Amazon Resource Name (ARN) of the trial. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial as displayed. If `DisplayName` isn't specified, `TrialName` is displayed. |
| `ExperimentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment the trial is part of. |
| `Source` | [TrialSource](shapes-11.md#trialsource) | no |  |  |
| `CreationTime` | timestamp | no |  | When the trial was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  | Who created the trial. |
| `LastModifiedTime` | timestamp | no |  | Who last modified the trial. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The list of tags that are associated with the trial. You can use [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API to search on the tags. |
| `TrialComponentSummaries` | list<[TrialComponentSimpleSummary](shapes-11.md#trialcomponentsimplesummary)> | no |  | A list of the components associated with the trial. For each component, a summary of the component's properties is included. |

### TrialComponentArtifact

- Kind: structure
- Represents an input or output artifact of a trial component. You specify `TrialComponentArtifact` as part of the `InputArtifacts` and `OutputArtifacts` parameters in the [CreateTrialComponent](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrialComponent.html) request.<br>Examples of input artifacts are datasets, algorithms, hyperparameters, source code, and instance types. Examples of output artifacts are metrics, snapshots, logs, and images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MediaType` | string | no | length 0..64; pattern `^[-\w]+\/[-\w+]+$` | The media type of the artifact, which indicates the type of data in the artifact file. The media type consists of a type and a subtype concatenated with a slash (/) character, for example, text/csv, image/jpeg, and s3/uri. The type specifies the category of the media. The subtype specifies the kind of data. |
| `Value` | string | yes | length 0..2048; pattern `.*` | The location of the artifact. |

### TrialComponentMetricSummary

- Kind: structure
- A summary of the metrics of a trial component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no | length 1..255; pattern `^.+$` | The name of the metric. |
| `SourceArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:` | The Amazon Resource Name (ARN) of the source. |
| `TimeStamp` | timestamp | no |  | When the metric was last updated. |
| `Max` | double | no |  | The maximum value of the metric. |
| `Min` | double | no |  | The minimum value of the metric. |
| `Last` | double | no |  | The most recent value of the metric. |
| `Count` | integer | no |  | The number of samples used to generate the metric. |
| `Avg` | double | no |  | The average value of the metric. |
| `StdDev` | double | no |  | The standard deviation of the metric. |

### TrialComponentParameterValue

- Kind: union
- The value of a hyperparameter. Only one of `NumberValue` or `StringValue` can be specified.<br>This object is specified in the [CreateTrialComponent](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrialComponent.html) request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringValue` | string | no | length 0..2500; pattern `.*` | The string value of a categorical hyperparameter. If you specify a value for this parameter, you can't specify the `NumberValue` parameter. |
| `NumberValue` | double | no |  | The numeric value of a numeric hyperparameter. If you specify a value for this parameter, you can't specify the `StringValue` parameter. |

### TrialComponentPrimaryStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### TrialComponentSimpleSummary

- Kind: structure
- A short summary of a trial component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialComponentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial component. |
| `TrialComponentArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial-component/` | The Amazon Resource Name (ARN) of the trial component. |
| `TrialComponentSource` | [TrialComponentSource](shapes-11.md#trialcomponentsource) | no |  |  |
| `CreationTime` | timestamp | no |  | When the component was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  |  |

### TrialComponentSource

- Kind: structure
- The Amazon Resource Name (ARN) and job type of the source of a trial component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:` | The source Amazon Resource Name (ARN). |
| `SourceType` | string | no | length 0..128 | The source job type. |

### TrialComponentStatus

- Kind: structure
- The status of the trial component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryStatus` | [TrialComponentPrimaryStatus](shapes-11.md#trialcomponentprimarystatus) | no |  | The status of the trial component. |
| `Message` | string | no | length 0..1024; pattern `.*` | If the component failed, a message describing why. |

### TrialComponentSummary

- Kind: structure
- A summary of the properties of a trial component. To get all the properties, call the [DescribeTrialComponent](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeTrialComponent.html) API and provide the `TrialComponentName`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialComponentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial component. |
| `TrialComponentArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial-component/` | The Amazon Resource Name (ARN) of the trial component. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the component as displayed. If `DisplayName` isn't specified, `TrialComponentName` is displayed. |
| `TrialComponentSource` | [TrialComponentSource](shapes-11.md#trialcomponentsource) | no |  |  |
| `Status` | [TrialComponentStatus](shapes-11.md#trialcomponentstatus) | no |  | The status of the component. States include:<br>- InProgress<br>- Completed<br>- Failed |
| `StartTime` | timestamp | no |  | When the component started. |
| `EndTime` | timestamp | no |  | When the component ended. |
| `CreationTime` | timestamp | no |  | When the component was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) | no |  | Who created the trial component. |
| `LastModifiedTime` | timestamp | no |  | When the component was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) | no |  | Who last modified the component. |

### TrialSource

- Kind: structure
- The source of the trial.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:` | The Amazon Resource Name (ARN) of the source. |
| `SourceType` | string | no | length 0..128 | The source job type. |

### TrialSummary

- Kind: structure
- A summary of the properties of a trial. To get the complete set of properties, call the [DescribeTrial](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeTrial.html) API and provide the `TrialName`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial/` | The Amazon Resource Name (ARN) of the trial. |
| `TrialName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial as displayed. If `DisplayName` isn't specified, `TrialName` is displayed. |
| `TrialSource` | [TrialSource](shapes-11.md#trialsource) | no |  |  |
| `CreationTime` | timestamp | no |  | When the trial was created. |
| `LastModifiedTime` | timestamp | no |  | When the trial was last modified. |

### TrustedIdentityPropagationSettings

- Kind: structure
- The Trusted Identity Propagation (TIP) settings for the SageMaker domain. These settings determine how user identities from IAM Identity Center are propagated through the domain to TIP enabled Amazon Web Services services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FeatureStatus](shapes-4.md#featurestatus) | yes |  | The status of Trusted Identity Propagation (TIP) at the SageMaker domain level.<br>When disabled, standard IAM role-based access is used.<br>When enabled:<br>- User identities from IAM Identity Center are propagated through the application to TIP enabled Amazon Web Services services.<br>- New applications or existing applications that are automatically patched, will use the domain level configuration. |

### TtlDuration

- Kind: structure
- Time to live duration, where the record is hard deleted after the expiration time is reached; `ExpiresAt` = `EventTime` + `TtlDuration`. For information on HardDelete, see the [DeleteRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_feature_store_DeleteRecord.html) API in the Amazon SageMaker API Reference guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Unit` | [TtlDurationUnit](shapes-11.md#ttldurationunit) | no |  | `TtlDuration` time unit. |
| `Value` | integer | no | range 1.. | `TtlDuration` time value. |

### TtlDurationUnit

- Kind: enum

| Value | Description |
|---|---|
| `Seconds` |  |
| `Minutes` |  |
| `Hours` |  |
| `Days` |  |
| `Weeks` |  |

### TuningJobCompletionCriteria

- Kind: structure
- The job completion criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetObjectiveMetricValue` | float | no |  | The value of the objective metric. |
| `BestObjectiveNotImproving` | [BestObjectiveNotImproving](shapes-2.md#bestobjectivenotimproving) | no |  | A flag to stop your hyperparameter tuning job if model performance fails to improve as evaluated against an objective function. |
| `ConvergenceDetected` | [ConvergenceDetected](shapes-3.md#convergencedetected) | no |  | A flag to top your hyperparameter tuning job if automatic model tuning (AMT) has detected that your model has converged as evaluated against your objective function. |

### TuningJobStepMetaData

- Kind: structure
- Metadata for a tuning step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:hyper-parameter-tuning-job/` | The Amazon Resource Name (ARN) of the tuning job that was run by this step execution. |

### USD

- Kind: structure
- Represents an amount of money in United States dollars.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dollars` | integer | no | range 0..2 | The whole number of dollars in the amount. |
| `Cents` | integer | no | range 0..99 | The fractional portion, in cents, of the amount. |
| `TenthFractionsOfACent` | integer | no | range 0..9 | Fractions of a cent, in tenths. |

### UiConfig

- Kind: structure
- Provided configuration information for the worker UI for a labeling job. Provide either `HumanTaskUiArn` or `UiTemplateS3Uri`.<br>For named entity recognition, 3D point cloud and video frame labeling jobs, use `HumanTaskUiArn`.<br>For all other Ground Truth built-in task types and custom task types, use `UiTemplateS3Uri` to specify the location of a worker task template in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UiTemplateS3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 bucket location of the UI template, or worker task template. This is the template used to render the worker UI and tools for labeling job tasks. For more information about the contents of a UI template, see [Creating Your Custom Labeling Task Template](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-custom-templates-step2.html). |
| `HumanTaskUiArn` | string | no | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:human-task-ui/` | The ARN of the worker task template used to render the worker UI and tools for labeling job tasks.<br>Use this parameter when you are creating a labeling job for named entity recognition, 3D point cloud and video frame labeling jobs. Use your labeling job task type to select one of the following ARNs and use it with this parameter when you create a labeling job. Replace `aws-region` with the Amazon Web Services Region you are creating your labeling job in. For example, replace `aws-region` with `us-west-1` if you create a labeling job in US West (N. California).<br>Named Entity Recognition<br>Use the following `HumanTaskUiArn` for named entity recognition labeling jobs:<br>`arn:aws:sagemaker:aws-region:394669845002:human-task-ui/NamedEntityRecognition`<br>3D Point Cloud HumanTaskUiArns<br>Use this `HumanTaskUiArn` for 3D point cloud object detection and 3D point cloud object detection adjustment labeling jobs.<br>- `arn:aws:sagemaker:aws-region:394669845002:human-task-ui/PointCloudObjectDetection`<br>Use this `HumanTaskUiArn` for 3D point cloud object tracking and 3D point cloud object tracking adjustment labeling jobs.<br>- `arn:aws:sagemaker:aws-region:394669845002:human-task-ui/PointCloudObjectTracking`<br>Use this `HumanTaskUiArn` for 3D point cloud semantic segmentation and 3D point cloud semantic segmentation adjustment labeling jobs.<br>- `arn:aws:sagemaker:aws-region:394669845002:human-task-ui/PointCloudSemanticSegmentation`<br>Video Frame HumanTaskUiArns<br>Use this `HumanTaskUiArn` for video frame object detection and video frame object detection adjustment labeling jobs.<br>- `arn:aws:sagemaker:region:394669845002:human-task-ui/VideoObjectDetection`<br>Use this `HumanTaskUiArn` for video frame object tracking and video frame object tracking adjustment labeling jobs.<br>- `arn:aws:sagemaker:aws-region:394669845002:human-task-ui/VideoObjectTracking` |

### UiTemplate

- Kind: structure
- The Liquid template for the worker user interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Content` | string | yes | length 1..128000; pattern `^[\S\s]+$` | The content of the Liquid template for the worker user interface. |

### UiTemplateInfo

- Kind: structure
- Container for user interface template information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | no | length 1..2048 | The URL for the user interface template. |
| `ContentSha256` | string | no | length 1..128000 | The SHA-256 digest of the contents of the template. |

### UltraServer

- Kind: structure
- Represents a high-performance compute server used for distributed training in SageMaker AI. An UltraServer consists of multiple instances within a shared NVLink interconnect domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UltraServerId` | string | yes | length 0..256; pattern `^(?!\s*$).+$` | The unique identifier for the UltraServer. |
| `UltraServerType` | string | yes | length 1..64; pattern `^ml.[a-z0-9\-.]+$` | The type of UltraServer, such as ml.u-p6e-gb200x72. |
| `AvailabilityZone` | string | yes | length 1..32; pattern `^[a-z]+\-[0-9a-z\-]+$` | The name of the Availability Zone where the UltraServer is provisioned. |
| `InstanceType` | [ReservedCapacityInstanceType](shapes-8.md#reservedcapacityinstancetype) | yes |  | The Amazon EC2 instance type used in the UltraServer. |
| `TotalInstanceCount` | integer | yes | range 0.. | The total number of instances in this UltraServer. |
| `ConfiguredSpareInstanceCount` | integer | no | range 0.. | The number of spare instances configured for this UltraServer to provide enhanced resiliency. |
| `AvailableInstanceCount` | integer | no | range 0.. | The number of instances currently available for use in this UltraServer. |
| `InUseInstanceCount` | integer | no | range 0.. | The number of instances currently in use in this UltraServer. |
| `AvailableSpareInstanceCount` | integer | no | range 0.. | The number of available spare instances in the UltraServer. |
| `UnhealthyInstanceCount` | integer | no | range 0.. | The number of instances in this UltraServer that are currently in an unhealthy state. |
| `HealthStatus` | [UltraServerHealthStatus](shapes-11.md#ultraserverhealthstatus) | no |  | The overall health status of the UltraServer. |

### UltraServerHealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `OK` |  |
| `Impaired` |  |
| `Insufficient-Data` |  |

### UltraServerInfo

- Kind: structure
- Contains information about the UltraServer object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The unique identifier of the UltraServer. |
| `Type` | string | no |  | The type of the UltraServer. |

### UltraServerSummary

- Kind: structure
- A summary of UltraServer resources and their current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UltraServerType` | string | yes | length 1..64; pattern `^ml.[a-z0-9\-.]+$` | The type of UltraServer, such as ml.u-p6e-gb200x72. |
| `InstanceType` | [ReservedCapacityInstanceType](shapes-8.md#reservedcapacityinstancetype) | yes |  | The Amazon EC2 instance type used in the UltraServer. |
| `UltraServerCount` | integer | no | range 1.. | The number of UltraServers of this type. |
| `AvailableSpareInstanceCount` | integer | no | range 0.. | The number of available spare instances in the UltraServers. |
| `UnhealthyInstanceCount` | integer | no | range 0.. | The total number of instances across all UltraServers of this type that are currently in an unhealthy state. |

### UnifiedStudioSettings

- Kind: structure
- The settings that apply to an Amazon SageMaker AI domain when you use it in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioWebPortalAccess` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | Sets whether you can access the domain in Amazon SageMaker Studio:<br>ENABLED<br>You can access the domain in Amazon SageMaker Studio. If you migrate the domain to Amazon SageMaker Unified Studio, you can access it in both studio interfaces.<br>DISABLED<br>You can't access the domain in Amazon SageMaker Studio. If you migrate the domain to Amazon SageMaker Unified Studio, you can access it only in that studio interface.<br>To migrate a domain to Amazon SageMaker Unified Studio, you specify the UnifiedStudioSettings data type when you use the UpdateDomain action. |
| `DomainAccountId` | string | no | length 12..12; pattern `^\d+$` | The ID of the Amazon Web Services account that has the Amazon SageMaker Unified Studio domain. The default value, if you don't specify an ID, is the ID of the account that has the Amazon SageMaker AI domain. |
| `DomainRegion` | string | no | length 1..24 | The Amazon Web Services Region where the domain is located in Amazon SageMaker Unified Studio. The default value, if you don't specify a Region, is the Region where the Amazon SageMaker AI domain is located. |
| `DomainId` | string | no | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon SageMaker Unified Studio domain associated with this domain. |
| `ProjectId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon SageMaker Unified Studio project that corresponds to the domain. |
| `EnvironmentId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment that Amazon SageMaker Unified Studio associates with the domain. |
| `ProjectS3Path` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The location where Amazon S3 stores temporary execution data and other artifacts for the project that corresponds to the domain. |
| `SingleSignOnApplicationArn` | string | no | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):sso::[0-9]+:application\/[a-zA-Z0-9-_.]+\/apl-[a-zA-Z0-9]+$` | The ARN of the Amazon DataZone application managed by Amazon SageMaker Unified Studio in the Amazon Web Services IAM Identity Center. |

### UpdateClusterSoftwareInstanceGroupSpecification

- Kind: structure
- The configuration that describes specifications of the instance groups to update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group to update. |
| `ImageReleaseVersion` | string | no | length ..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the HyperPod-managed AMI to update to for the instance group. Uses semantic versioning in the format `MAJOR.MINOR.PATCH`. |

### UpdateTemplateProvider

- Kind: structure
- Contains configuration details for updating an existing template provider in the project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CfnTemplateProvider` | [CfnUpdateTemplateProvider](shapes-2.md#cfnupdatetemplateprovider) | no |  | The CloudFormation template provider configuration to update. |

### UserContext

- Kind: structure
- Information about the user who created or modified a SageMaker resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserProfileArn` | string | no |  | The Amazon Resource Name (ARN) of the user's profile. |
| `UserProfileName` | string | no |  | The name of the user's profile. |
| `DomainId` | string | no |  | The domain associated with the user. |
| `IamIdentity` | [IamIdentity](shapes-4.md#iamidentity) | no |  | The IAM Identity details associated with the user. These details are associated with model package groups, model packages, project entities, hubs, and hub content only. |

### UserProfileDetails

- Kind: structure
- The user profile details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | no | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `UserProfileName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile name. |
| `Status` | [UserProfileStatus](shapes-11.md#userprofilestatus) | no |  | The status. |
| `CreationTime` | timestamp | no |  | The creation time. |
| `LastModifiedTime` | timestamp | no |  | The last modified time. |

### UserProfileSortKey

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |
| `LastModifiedTime` |  |

### UserProfileStatus

- Kind: enum

| Value | Description |
|---|---|
| `Deleting` |  |
| `Failed` |  |
| `InService` |  |
| `Pending` |  |
| `Updating` |  |
| `Update_Failed` |  |
| `Delete_Failed` |  |

### VariantProperty

- Kind: structure
- Specifies a production variant property type for an Endpoint.<br>If you are updating an endpoint with the `RetainAllVariantProperties` option of [UpdateEndpointInput](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpoint.html) set to `true`, the `VariantProperty` objects listed in the `ExcludeRetainedVariantProperties` parameter of [UpdateEndpointInput](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpoint.html) override the existing variant properties of the endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VariantPropertyType` | [VariantPropertyType](shapes-11.md#variantpropertytype) | yes |  | The type of variant property. The supported values are:<br>- `DesiredInstanceCount`: Overrides the existing variant instance counts using the `InitialInstanceCount` values in the `ProductionVariants` of [CreateEndpointConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpointConfig.html).<br>- `DesiredWeight`: Overrides the existing variant weights using the `InitialVariantWeight` values in the `ProductionVariants` of [CreateEndpointConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpointConfig.html).<br>- `DataCaptureConfig`: (Not currently supported.) |

### VariantPropertyType

- Kind: enum

| Value | Description |
|---|---|
| `DesiredInstanceCount` |  |
| `DesiredWeight` |  |
| `DataCaptureConfig` |  |

### VariantStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Updating` |  |
| `Deleting` |  |
| `ActivatingTraffic` |  |
| `Baking` |  |

### VectorConfig

- Kind: structure
- Configuration for your vector collection type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimension` | integer | yes | range 1..8192 | The number of elements in your vector. |

### VendorGuidance

- Kind: enum

| Value | Description |
|---|---|
| `NOT_PROVIDED` |  |
| `STABLE` |  |
| `TO_BE_ARCHIVED` |  |
| `ARCHIVED` |  |

### Vertex

- Kind: structure
- A lineage entity connected to the starting entity(ies).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The Amazon Resource Name (ARN) of the lineage entity resource. |
| `Type` | string | no | length 0..40 | The type of the lineage entity resource. For example: `DataSet`, `Model`, `Endpoint`, etc... |
| `LineageType` | [LineageType](shapes-5.md#lineagetype) | no |  | The type of resource of the lineage entity. |
| `Source` | [VertexSource](shapes-11.md#vertexsource) | no |  | The source of the lineage entity. `QueryLineage` returns this only when you set `IncludeSource` to `True`. `QueryLineage` doesn't return the source for a deleted entity or for an entity in another account. |

### VertexSource

- Kind: structure
- Information about the source of a lineage entity, such as its URI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUri` | string | no | length 0..2048 | The URI of the source of the lineage entity. For a trial component, this is the ARN of the job that created it. |

### VisibilityConditions

- Kind: structure
- The list of key-value pairs used to filter your search results. If a search result contains a key from your list, it is included in the final search response if the value associated with the key in the result matches the value you specified. If the value doesn't match, the result is excluded from the search response. Any resources that don't have a key from the list that you've provided will also be included in the search response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key that specifies the tag that you're using to filter the search results. It must be in the following format: `Tags.<key>`. |
| `Value` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value for the tag that you're using to filter the search results. |

### VolumeAttachmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `attaching` |  |
| `attached` |  |
| `detaching` |  |
| `detached` |  |
| `busy` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: members of the data type `PendingProductionVariantSummary`: the model description of `AcceleratorType` says "This parameter is no longer supported. Elastic Inference (EI) is no longer available.".

## Related

- [README](README.md)
