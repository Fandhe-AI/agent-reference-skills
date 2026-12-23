---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/appconfig/service/2019-10-09/appconfig-2019-10-09.json
---

# Amazon AppConfig data types (appconfig)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `appconfig`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/appconfig/service/2019-10-09/appconfig-2019-10-09.json#L1773-L1783 (shape `BadRequestReason`, lines 1773-1783 of the model file, verbatim):

```json
    "com.amazonaws.appconfig#BadRequestReason": {
      "type": "enum",
      "members": {
        "INVALID_CONFIGURATION": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "InvalidConfiguration"
          }
        }
      }
    },
```

## Options / Props

### Action

- Kind: structure
- An action defines the tasks that the extension performs during the AppConfig workflow. Each action includes an action point, as shown in the following list:<br>- `PRE_CREATE_HOSTED_CONFIGURATION_VERSION`<br>- `PRE_START_DEPLOYMENT`<br>- `AT_DEPLOYMENT_TICK`<br>- `ON_DEPLOYMENT_START`<br>- `ON_DEPLOYMENT_STEP`<br>- `ON_DEPLOYMENT_BAKING`<br>- `ON_DEPLOYMENT_COMPLETE`<br>- `ON_DEPLOYMENT_ROLLED_BACK`<br>Each action also includes a name, a URI to an Lambda function, and an Amazon Resource Name (ARN) for an Identity and Access Management assume role. You specify the name, URI, and ARN for each action point defined in the extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64 | The action name. |
| `Description` | string | no | length 0..1024 | Information about the action. |
| `Uri` | string | no | length 1..2048 | The extension URI associated to the action point in the extension definition. The URI can be an Amazon Resource Name (ARN) for one of the following: an Lambda function, an Amazon Simple Queue Service queue, an Amazon Simple Notification Service topic, or the Amazon EventBridge default event bus. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | An Amazon Resource Name (ARN) for an Identity and Access Management assume role. |

### ActionInvocation

- Kind: structure
- An extension that was invoked as part of a deployment event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExtensionIdentifier` | string | no | length 1..2048 | The name, the ID, or the Amazon Resource Name (ARN) of the extension. |
| `ActionName` | string | no | length 1..64 | The name of the action. |
| `Uri` | string | no | length 1..2048 | The extension URI associated to the action point in the extension definition. The URI can be an Amazon Resource Name (ARN) for one of the following: an Lambda function, an Amazon Simple Queue Service queue, an Amazon Simple Notification Service topic, or the Amazon EventBridge default event bus. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | An Amazon Resource Name (ARN) for an Identity and Access Management assume role. |
| `ErrorMessage` | string | no |  | The error message when an extension invocation fails. |
| `ErrorCode` | string | no |  | The error code when an extension invocation fails. |
| `InvocationId` | string | no | pattern `^[a-z0-9]{4,7}$` | A system-generated ID for this invocation. |

### ActionPoint

- Kind: enum

| Value | Description |
|---|---|
| `PRE_CREATE_HOSTED_CONFIGURATION_VERSION` |  |
| `PRE_START_DEPLOYMENT` |  |
| `AT_DEPLOYMENT_TICK` |  |
| `ON_DEPLOYMENT_START` |  |
| `ON_DEPLOYMENT_STEP` |  |
| `ON_DEPLOYMENT_BAKING` |  |
| `ON_DEPLOYMENT_COMPLETE` |  |
| `ON_DEPLOYMENT_ROLLED_BACK` |  |

### Application

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Name` | string | no | length 1..64 | The application name. |
| `Description` | string | no | length 0..1024 | The description of the application. |

### AppliedExtension

- Kind: structure
- An extension that was invoked during a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExtensionId` | string | no | pattern `^[a-z0-9]{4,7}$` | The system-generated ID of the extension. |
| `ExtensionAssociationId` | string | no | pattern `^[a-z0-9]{4,7}$` | The system-generated ID for the association. |
| `VersionNumber` | integer | no | model default `0` | The extension version number. |
| `Parameters` | map<string, string> | no | length 0..10 | One or more parameters for the actions called by the extension. |

### AttributeValue

- Kind: union
- A value for a feature flag attribute. Only one of the members can be set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringValue` | string | no | length 0..1024 | A string value for the attribute. |
| `NumberValue` | double | no |  | A numeric value for the attribute. |
| `BooleanValue` | boolean | no |  | A Boolean value for the attribute. |
| `StringArray` | list<string> | no | length 0..25 | An array of string values for the attribute. |
| `NumberArray` | list<double> | no | length 0..25 | An array of numeric values for the attribute. |

### BadRequestDetails

- Kind: union
- Detailed information about the input that failed to satisfy the constraints specified by a call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidConfiguration` | list<[InvalidConfigurationDetail](shapes-1.md#invalidconfigurationdetail)> | no |  | Detailed information about the bad request exception error when creating a hosted configuration version. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [BadRequestReason](shapes-1.md#badrequestreason) | no |  |  |
| `Details` | [BadRequestDetails](shapes-1.md#badrequestdetails) | no |  |  |

### BadRequestReason

- Kind: enum

| Value | Description |
|---|---|
| `InvalidConfiguration` |  |

### BytesMeasure

- Kind: enum

| Value | Description |
|---|---|
| `KILOBYTES` |  |

### ConfigurationProfileSummary

- Kind: structure
- A summary of a configuration profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | no | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | no | pattern `^[a-z0-9]{4,7}$` | The ID of the configuration profile. |
| `Name` | string | no | length 1..128 | The name of the configuration profile. |
| `LocationUri` | string | no | length 1..2048 | The URI location of the configuration. |
| `ValidatorTypes` | list<[ValidatorType](shapes-1.md#validatortype)> | no | length 0..2 | The types of validators in the configuration profile. |
| `Type` | string | no | pattern `^[a-zA-Z0-9\.\-]+$` | The type of configurations contained in the profile. AppConfig supports `feature flags` and `freeform` configurations. We recommend you create feature flag configurations to enable or disable new features and freeform configurations to distribute configurations to an application. When calling this API, enter one of the following values for `Type`:<br>`AWS.AppConfig.FeatureFlags`<br>`AWS.Freeform` |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be processed because of conflict in the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DeleteType

- Kind: enum

| Value | Description |
|---|---|
| `ARCHIVE` |  |
| `DESTROY` |  |

### DeletionProtectionCheck

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_DEFAULT` |  |
| `APPLY` |  |
| `BYPASS` |  |

### DeletionProtectionSettings

- Kind: structure
- A parameter to configure deletion protection. Deletion protection prevents a user from deleting a configuration profile or an environment if AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for the configuration profile or from the environment during the specified interval.<br>The default interval specified by `ProtectionPeriodInMinutes` is 60. `DeletionProtectionCheck` skips configuration profiles and environments that were created in the past hour.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | A parameter that indicates if deletion protection is enabled or not. |
| `ProtectionPeriodInMinutes` | integer | no | range 15..1440 | The time interval during which AppConfig monitors for calls to [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for a configuration profile or from an environment. AppConfig returns an error if a user calls [DeleteConfigurationProfile](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeleteConfigurationProfile.html) or [DeleteEnvironment](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeleteEnvironment.html) for the designated configuration profile or environment. To bypass the error and delete a configuration profile or an environment, specify `BYPASS` for the `DeletionProtectionCheck` parameter for either [DeleteConfigurationProfile](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeleteConfigurationProfile.html) or [DeleteEnvironment](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeleteEnvironment.html). |

### DeploymentEvent

- Kind: structure
- An object that describes a deployment event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventType` | [DeploymentEventType](shapes-1.md#deploymenteventtype) | no |  | The type of deployment event. Deployment event types include the start, stop, or completion of a deployment; a percentage update; the start or stop of a bake period; and the start or completion of a rollback. |
| `TriggeredBy` | [TriggeredBy](shapes-1.md#triggeredby) | no |  | The entity that triggered the deployment event. Events can be triggered by a user, AppConfig, an Amazon CloudWatch alarm, or an internal error. |
| `Description` | string | no | length 0..1024 | A description of the deployment event. Descriptions include, but are not limited to, the following:<br>- The Amazon Web Services account or the Amazon CloudWatch alarm ARN that initiated a rollback.<br>- The percentage of hosts that received the deployment.<br>- A recommendation to attempt a new deployment (in the case of an internal error). |
| `ActionInvocations` | list<[ActionInvocation](shapes-1.md#actioninvocation)> | no |  | The list of extensions that were invoked as part of the deployment. |
| `OccurredAt` | timestamp | no |  | The date and time the event occurred. |

### DeploymentEventType

- Kind: enum

| Value | Description |
|---|---|
| `PERCENTAGE_UPDATED` |  |
| `ROLLBACK_STARTED` |  |
| `ROLLBACK_COMPLETED` |  |
| `BAKE_TIME_STARTED` |  |
| `DEPLOYMENT_STARTED` |  |
| `DEPLOYMENT_COMPLETED` |  |
| `REVERT_COMPLETED` |  |

### DeploymentParameters

- Kind: structure
- The deployment parameters for an experiment run, including dynamic extension parameters and tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamicExtensionParameters` | map<string, string> | no | length 1..10; sensitive | A map of extension parameters for the deployment. |
| `Tags` | map<string, string> | no | length 0..50 | The tags to assign to the deployment. |

### DeploymentState

- Kind: enum

| Value | Description |
|---|---|
| `BAKING` |  |
| `VALIDATING` |  |
| `DEPLOYING` |  |
| `COMPLETE` |  |
| `ROLLING_BACK` |  |
| `ROLLED_BACK` |  |
| `REVERTED` |  |

### DeploymentStrategy

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `^[a-z0-9]{4,7}$` | The deployment strategy ID. |
| `Name` | string | no | length 1..64 | The name of the deployment strategy. |
| `Description` | string | no | length 0..1024 | The description of the deployment strategy. |
| `DeploymentDurationInMinutes` | integer | no | range 0..1440; model default `0` | Total amount of time the deployment lasted. |
| `GrowthType` | [GrowthType](shapes-1.md#growthtype) | no |  | The algorithm used to define how percentage grew over time. |
| `GrowthFactor` | float | no | range 1.0..100.0 | The percentage of targets that received a deployed configuration during each interval. |
| `FinalBakeTimeInMinutes` | integer | no | range 0..1440; model default `0` | The amount of time that AppConfig monitored for alarms before considering the deployment to be complete and no longer eligible for automatic rollback. |
| `ReplicateTo` | [ReplicateTo](shapes-1.md#replicateto) | no |  | Save the deployment strategy to a Systems Manager (SSM) document. |

### DeploymentSummary

- Kind: structure
- Information about the deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentNumber` | integer | no | model default `0` | The sequence number of the deployment. |
| `ConfigurationProfileId` | string | no | pattern `^[a-z0-9]{4,7}$` | The ID of the configuration profile that was deployed. |
| `ConfigurationName` | string | no | length 1..64 | The name of the configuration. |
| `ConfigurationVersion` | string | no | length 1..1024 | The version of the configuration. |
| `DeploymentDurationInMinutes` | integer | no | range 0..1440; model default `0` | Total amount of time the deployment lasted. |
| `GrowthType` | [GrowthType](shapes-1.md#growthtype) | no |  | The algorithm used to define how percentage grows over time. |
| `GrowthFactor` | float | no | range 1.0..100.0 | The percentage of targets to receive a deployed configuration during each interval. |
| `FinalBakeTimeInMinutes` | integer | no | range 0..1440; model default `0` | The amount of time that AppConfig monitors for alarms before considering the deployment to be complete and no longer eligible for automatic rollback. |
| `State` | [DeploymentState](shapes-1.md#deploymentstate) | no |  | The state of the deployment. |
| `PercentageComplete` | float | no | range 1.0..100.0 | The percentage of targets for which the deployment is available. |
| `StartedAt` | timestamp | no |  | Time the deployment started. |
| `CompletedAt` | timestamp | no |  | Time the deployment completed. |
| `VersionLabel` | string | no | length 1..64; pattern `[^0-9]` | A user-defined label for an AppConfig hosted configuration version. |
| `Type` | [DeploymentType](shapes-1.md#deploymenttype) | no |  | The type of deployment. |

### DeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `MANAGED` |  |

### Environment

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | no | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | no | pattern `^[a-z0-9]{4,7}$` | The environment ID. |
| `Name` | string | no | length 1..64 | The name of the environment. |
| `Description` | string | no | length 0..1024 | The description of the environment. |
| `State` | [EnvironmentState](shapes-1.md#environmentstate) | no |  | The state of the environment. An environment can be in one of the following states: `READY_FOR_DEPLOYMENT`, `DEPLOYING`, `ROLLING_BACK`, or `ROLLED_BACK` |
| `Monitors` | list<[Monitor](shapes-1.md#monitor)> | no | length 0..5 | Amazon CloudWatch alarms monitored during the deployment. |

### EnvironmentState

- Kind: enum

| Value | Description |
|---|---|
| `READY_FOR_DEPLOYMENT` |  |
| `DEPLOYING` |  |
| `ROLLING_BACK` |  |
| `ROLLED_BACK` |  |
| `REVERTED` |  |

### ExperimentDefinitionSnapshot

- Kind: structure
- A snapshot of the experiment definition captured at the time an experiment run was started. This preserves the configuration that was active during the run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | no | pattern `^[a-z0-9]{4,7}$` | The application ID at the time the run was started. |
| `Id` | string | no | pattern `^[a-z0-9]{4,7}$` | The experiment definition ID. |
| `Name` | string | no | length 1..64 | The name of the experiment definition at the time the run was started. |
| `Hypothesis` | string | no | length 0..1024 | The hypothesis at the time the run was started. |
| `ConfigurationProfileId` | string | no | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID at the time the run was started. |
| `EnvironmentId` | string | no | pattern `^[a-z0-9]{4,7}$` | The environment ID at the time the run was started. |
| `FlagKey` | string | no | pattern `^[a-z][a-zA-Z0-9_-]{1,64}$` | The feature flag key at the time the run was started. |
| `AudienceRule` | string | no | length 1..16384 | The audience rule at the time the run was started. |
| `AudienceDescription` | string | no | length 0..1024 | The audience description at the time the run was started. |
| `LaunchCriteria` | string | no | length 0..1024 | The launch criteria at the time the run was started. |
| `Treatments` | list<[Treatment](shapes-1.md#treatment)> | no | length 1..5 | The treatments at the time the run was started. |
| `Control` | [Treatment](shapes-1.md#treatment) | no |  | The control treatment at the time the run was started. |

### ExperimentDefinitionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `IDLE` |  |
| `ARCHIVED` |  |

### ExperimentDefinitionSummary

- Kind: structure
- Summary information about an experiment definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | no | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | no | pattern `^[a-z0-9]{4,7}$` | The experiment definition ID. |
| `Name` | string | no | length 1..64 | The name of the experiment definition. |
| `Hypothesis` | string | no | length 0..1024 | The hypothesis that the experiment is designed to validate. |
| `Status` | [ExperimentDefinitionStatus](shapes-1.md#experimentdefinitionstatus) | no |  | The current status of the experiment definition. |
| `ConfigurationProfileId` | string | no | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID associated with the experiment. |
| `EnvironmentId` | string | no | pattern `^[a-z0-9]{4,7}$` | The environment ID where the experiment runs. |
| `FlagKey` | string | no | pattern `^[a-z][a-zA-Z0-9_-]{1,64}$` | The key of the feature flag used by the experiment. |
| `CreatedAt` | timestamp | no |  | The date and time the experiment definition was created, in ISO 8601 format. |
| `UpdatedAt` | timestamp | no |  | The date and time the experiment definition was last updated, in ISO 8601 format. |

### ExperimentRunEvent

- Kind: structure
- Describes an event that occurred during an experiment run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the event. |
| `AssociatedDeployment` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The Amazon Resource Name (ARN) of the deployment associated with this event. |
| `EventType` | [ExperimentRunEventType](shapes-1.md#experimentruneventtype) | no |  | The type of event. Valid values: `RUN_STARTED`, `EXPOSURE_UPDATED`, `OVERRIDES_UPDATED`, `RUN_STOPPED`. |
| `OccurredAt` | timestamp | no |  | The date and time the event occurred, in ISO 8601 format. |
| `TriggeredBy` | [TriggeredBy](shapes-1.md#triggeredby) | no |  | The principal that triggered the event. |
| `ExposurePercentage` | float | no | range 0.0..100.0 | The exposure percentage at the time of the event. |
| `TreatmentOverrides` | [TreatmentOverrides](shapes-1.md#treatmentoverrides) | no |  | The treatment overrides at the time of the event. |

### ExperimentRunEventType

- Kind: enum

| Value | Description |
|---|---|
| `RUN_STARTED` |  |
| `EXPOSURE_UPDATED` |  |
| `OVERRIDES_UPDATED` |  |
| `RUN_STOPPED` |  |

### ExperimentRunResult

- Kind: structure
- The result of an experiment run, including the executive summary and launch decision rationale.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutiveSummary` | string | no | length 0..1024 | A summary of the experiment outcome and key findings. |
| `ReasonsToLaunch` | string | no | length 0..1024 | Evidence in favor of launching the winning treatment. |
| `ReasonsNotToLaunch` | string | no | length 0..1024 | Evidence against launching the treatment. |

### ExperimentRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `DONE` |  |

### ExperimentRunSummary

- Kind: structure
- Summary information about an experiment run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentDefinitionId` | string | no | pattern `^[a-z0-9]{4,7}$` | The experiment definition ID. |
| `Run` | integer | no | model default `0` | The experiment run number. |
| `Description` | string | no | length 0..1024 | A description of the experiment run. |
| `Status` | [ExperimentRunStatus](shapes-1.md#experimentrunstatus) | no |  | The current status of the experiment run. |
| `StartedAt` | timestamp | no |  | The date and time the experiment run started, in ISO 8601 format. |
| `UpdatedAt` | timestamp | no |  | The date and time the experiment run was last updated, in ISO 8601 format. |
| `EndedAt` | timestamp | no |  | The date and time the experiment run ended, in ISO 8601 format. |

### ExtensionAssociationSummary

- Kind: structure
- Information about an association between an extension and an AppConfig resource such as an application, environment, or configuration profile. Call `GetExtensionAssociation` to get more information about an association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..2048 | The extension association ID. This ID is used to call other `ExtensionAssociation` API actions such as `GetExtensionAssociation` or `DeleteExtensionAssociation`. |
| `ExtensionArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The system-generated Amazon Resource Name (ARN) for the extension. |
| `ResourceArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The ARNs of applications, configuration profiles, or environments defined in the association. |

### ExtensionSummary

- Kind: structure
- Information about an extension. Call `GetExtension` to get more information about an extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `^[a-z0-9]{4,7}$` | The system-generated ID of the extension. |
| `Name` | string | no | length 1..64 | The extension name. |
| `VersionNumber` | integer | no | model default `0` | The extension version number. |
| `Arn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The system-generated Amazon Resource Name (ARN) for the extension. |
| `Description` | string | no | length 0..1024 | Information about the extension. |

### FlagValue

- Kind: structure
- The feature flag value configuration for a treatment, including the enabled state and attribute values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | Specifies whether the feature flag is enabled for this treatment. |
| `AttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no | length 0..25 | The attribute values associated with this flag value. |

### GrowthType

- Kind: enum

| Value | Description |
|---|---|
| `LINEAR` |  |
| `EXPONENTIAL` |  |

### HostedConfigurationVersionSummary

- Kind: structure
- Information about the configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | no | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `ConfigurationProfileId` | string | no | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID. |
| `VersionNumber` | integer | no | model default `0` | The configuration version. |
| `Description` | string | no | length 0..1024 | A description of the configuration. |
| `ContentType` | string | no | length 1..255 | A standard MIME type describing the format of the configuration content. For more information, see [Content-Type](https://www.w3.org/Protocols/rfc2616/rfc2616-sec14.html#sec14.17). |
| `VersionLabel` | string | no | length 1..64; pattern `[^0-9]` | A user-defined label for an AppConfig hosted configuration version. |
| `KmsKeyArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The Amazon Resource Name of the Key Management Service key that was used to encrypt this specific version of the configuration data in the AppConfig hosted configuration store. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- There was an internal failure in the AppConfig service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidConfigurationDetail

- Kind: structure
- Detailed information about the bad request exception error when creating a hosted configuration version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Constraint` | string | no |  | The invalid or out-of-range validation constraint in your JSON schema that failed validation. |
| `Location` | string | no |  | Location of the validation constraint in the configuration JSON schema that failed validation. |
| `Reason` | string | no |  | The reason for an invalid configuration error. |
| `Type` | string | no |  | The type of error for an invalid configuration. |
| `Value` | string | no |  | Details about an error with Lambda when a synchronous extension experiences an error during an invocation. |

### Monitor

- Kind: structure
- Amazon CloudWatch alarms to monitor during the deployment process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmArn` | string | yes | length 1..2048 | Amazon Resource Name (ARN) of the Amazon CloudWatch alarm. |
| `AlarmRoleArn` | string | no | length 20..2048; pattern `^((arn):(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov\|aws-eusc):(iam)::\d{12}:role[/].*)$` | ARN of an Identity and Access Management (IAM) role for AppConfig to monitor `AlarmArn`. |

### Parameter

- Kind: structure
- A value such as an Amazon Resource Name (ARN) or an Amazon Simple Notification Service topic entered in an extension when invoked. Parameter values are specified in an extension association. For more information about extensions, see [Extending workflows](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the AppConfig User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | Information about the parameter. |
| `Required` | boolean | no | model default `false` | A parameter value must be specified in the extension association. |
| `Dynamic` | boolean | no | model default `false` | Indicates whether this parameter's value can be supplied at the extension's action point instead of during extension association. Dynamic parameters can't be marked `Required`. |

### PayloadTooLargeException

- Kind: structure (error, client, HTTP 413)
- The configuration size is too large.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Measure` | [BytesMeasure](shapes-1.md#bytesmeasure) | no |  |  |
| `Limit` | float | no | model default `0` |  |
| `Size` | float | no | model default `0` |  |

### ReplicateTo

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `SSM_DOCUMENT` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceName` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The number of one more AppConfig resources exceeds the maximum allowed. Verify that your environment doesn't exceed the following service quotas:<br>Applications: 100 max<br>To resolve this issue, you can delete one or more resources and try again. Or, you can request a quota increase. For more information about quotas and to request an increase, see [Service quotas for AppConfig](https://docs.aws.amazon.com/general/latest/gr/appconfig.html#limits_appconfig) in the Amazon Web Services General Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Treatment

- Kind: structure
- Describes a treatment in an experiment, including its traffic allocation weight and feature flag value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | pattern `^[a-zA-Z0-9]{1,8}$` | The unique key that identifies this treatment. |
| `Weight` | float | yes | range 0.0..; model default `0` | The traffic allocation weight for this treatment. |
| `Description` | string | no | length 0..1024 | A description of the treatment. |
| `FlagValue` | [FlagValue](shapes-1.md#flagvalue) | yes |  | The feature flag value served to users assigned to this treatment. |

### TreatmentInput

- Kind: structure
- Input structure for defining a treatment when creating or updating an experiment definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Weight` | float | yes | range 0.0..; model default `0` | The traffic allocation weight for this treatment. |
| `Description` | string | no | length 0..1024 | A description of the treatment. |
| `FlagValue` | [FlagValue](shapes-1.md#flagvalue) | yes |  | The feature flag value to serve to users assigned to this treatment. |

### TreatmentOverrides

- Kind: union
- Treatment assignment overrides that assign specific entity IDs to treatments, bypassing random assignment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Inline` | map<string, string> | no | length 0..32 | A map of entity IDs to treatment keys. Each entry assigns the specified entity to the specified treatment, bypassing random assignment. |

### TriggeredBy

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `APPCONFIG` |  |
| `CLOUDWATCH_ALARM` |  |
| `INTERNAL_ERROR` |  |

### Validator

- Kind: structure
- A validator provides a syntactic or semantic check to ensure the configuration that you want to deploy functions as intended. To validate your application configuration data, you provide a schema or an Amazon Web Services Lambda function that runs against the configuration. The configuration deployment or update can only proceed when the configuration data is valid. For more information, see [About validators](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-configuration-profile.html#appconfig-creating-configuration-and-profile-validators) in the AppConfig User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ValidatorType](shapes-1.md#validatortype) | yes |  | AppConfig supports validators of type `JSON_SCHEMA` and `LAMBDA` |
| `Content` | string | yes | length 0..32768; sensitive | Either the JSON Schema content or the Amazon Resource Name (ARN) of an Lambda function. |

### ValidatorType

- Kind: enum

| Value | Description |
|---|---|
| `JSON_SCHEMA` |  |
| `LAMBDA` |  |

### VendedMetricsSettings

- Kind: structure
- The configuration settings for vended metrics in your AppConfig account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Specifies whether vended metrics are enabled for the account. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/appconfig/service/2019-10-09/appconfig-2019-10-09.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Corrected from the official docs: the model documentation of `DeletionProtectionSettings` says "... has called either GetLatestConfiguration or for the configuration profile or from the environment ..."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the names, as links to the operation pages. The AWS AppConfig API Reference (DeletionProtectionSettings) (https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeletionProtectionSettings.html, retrieved 2026-12-17) states "Deletion protection prevents a user from deleting a configuration profile or an environment if AWS AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or GetConfiguration for the configuration profile or from the environment during the specified interval.". The page shows the corrected text "A parameter to configure deletion protection. Deletion protection prevents a user from deleting a configuration profile or an environment if AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for the configuration profile or from the environment during the specified interval.<br>The default interval specified by `ProtectionPeriodInMinutes` is 60. `DeletionProtectionCheck` skips configuration profiles and environments that were created in the past hour." instead of the model text.
- Corrected from the official docs: the model documentation of `DeletionProtectionSettings.ProtectionPeriodInMinutes` says "... monitors for calls to GetLatestConfiguration or for a configuration profile ...", "... a user calls or for the designated configuration profile ..." and "... for either or ."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the names, as links to the operation pages. The AWS AppConfig API Reference (DeletionProtectionSettings) (https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeletionProtectionSettings.html, retrieved 2026-12-17) states "The time interval during which AWS AppConfig monitors for calls to [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or GetConfiguration for a configuration profile or from an environment. AWS AppConfig returns an error if a user calls DeleteConfigurationProfile or DeleteEnvironment for the designated configuration profile or environment. To bypass the error and delete a configuration profile or an environment, specify `BYPASS` for the `DeletionProtectionCheck` parameter for either DeleteConfigurationProfile or DeleteEnvironment.". The table shows the corrected text "The time interval during which AppConfig monitors for calls to [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for a configuration profile or from an environment. AppConfig returns an error if a user calls [DeleteConfigurationProfile](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeleteConfigurationProfile.html) or [DeleteEnvironment](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeleteEnvironment.html) for the designated configuration profile or environment. To bypass the error and delete a configuration profile or an environment, specify `BYPASS` for the `DeletionProtectionCheck` parameter for either [DeleteConfigurationProfile](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeleteConfigurationProfile.html) or [DeleteEnvironment](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeleteEnvironment.html)." instead of the model text.

## Related

- [README](README.md)
