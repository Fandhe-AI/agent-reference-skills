---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfig/service/2019-10-09/appconfig-2019-10-09.json
---

# Amazon AppConfig operations (appconfig) (part 2/2)

## Signature / Usage

Operations of `appconfig` (sdkId `AppConfig`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListEnvironments`

- Lists the environments for an application.
- HTTP: `GET /applications/{ApplicationId}/environments` (success 200)
- CLI: `aws appconfig list-environments`
- boto3: `list_environments` (client `appconfig`)
- IAM actions: `appconfig:ListEnvironments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListEnvironmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | A token to start the list. Use this token to get the next set of results. |

Response (`Environments`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[Environment](shapes-1.md#environment)> | body |  | The elements from this collection. |
| `NextToken` | string | body | length 1..2048 | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListEnvironments`, lines 6360-6376 of the model file, verbatim): To list the available environments

```json
          {
            "title": "To list the available environments",
            "documentation": "The following list-environments example lists the available environments in your AWS account for the specified application.",
            "input": {
              "ApplicationId": "339ohji"
            },
            "output": {
              "Items": [
                {
                  "ApplicationId": "339ohji",
                  "Id": "54j1r29",
                  "Name": "Example-Environment",
                  "State": "READY_FOR_DEPLOYMENT"
                }
              ]
            }
          }
```

### `ListExperimentDefinitions`

- Lists the experiment definitions for an account. You can filter results by application, configuration profile, environment, or status.
- HTTP: `GET /experimentdefinitions` (success 200)
- CLI: `aws appconfig list-experiment-definitions`
- boto3: `list_experiment_definitions` (client `appconfig`)
- IAM actions: `appconfig:ListExperimentDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`
- Read-only

Request (`ListExperimentDefinitionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | query `application_identifier` | no | length 1..2048 | The application ID or name to filter results. |
| `ConfigurationProfileIdentifier` | string | query `configuration_profile_identifier` | no | length 1..2048 | The configuration profile ID or name to filter results. |
| `EnvironmentIdentifier` | string | query `environment_identifier` | no | length 1..2048 | The environment ID or name to filter results. |
| `Status` | [ExperimentDefinitionStatus](shapes-1.md#experimentdefinitionstatus) | query `status` | no |  | A filter for the experiment definition status. |
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items to return for this call. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | A token to start the list from a previously truncated response. |

Response (`ExperimentDefinitions`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ExperimentDefinitionSummary](shapes-1.md#experimentdefinitionsummary)> | body |  | The list of experiment definitions. |
| `NextToken` | string | body | length 1..2048 | A token to use for the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListExperimentDefinitions`, lines 6443-6464 of the model file, verbatim): To list experiment definitions

```json
          {
            "title": "To list experiment definitions",
            "documentation": "The following ListExperimentDefinitions example lists the experiment definitions for an application.",
            "input": {
              "ApplicationIdentifier": "339ohji"
            },
            "output": {
              "Items": [
                {
                  "ApplicationId": "339ohji",
                  "ConfigurationProfileId": "ur8hx2f",
                  "CreatedAt": "2026-06-16T17:54:55.847Z",
                  "EnvironmentId": "54j1r29",
                  "FlagKey": "my-feature-flag",
                  "Id": "bsxyd7k",
                  "Name": "Example-Experiment-Definition",
                  "Status": "IDLE",
                  "UpdatedAt": "2026-06-16T17:57:36Z"
                }
              ]
            }
          }
```

### `ListExperimentRunEvents`

- Lists the events for a specified experiment run. Events provide a timeline of actions and state changes that occurred during the run.
- HTTP: `GET /applications/{ApplicationIdentifier}/experimentdefinitions/{ExperimentDefinitionIdentifier}/experimentruns/{Run}/events` (success 200)
- CLI: `aws appconfig list-experiment-run-events`
- boto3: `list_experiment_run_events` (client `appconfig`)
- IAM actions: `appconfig:ListExperimentRunEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`
- Read-only

Request (`ListExperimentRunEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | uri | yes | length 1..2048 | The application ID or name. |
| `ExperimentDefinitionIdentifier` | string | uri | yes | length 1..2048 | The experiment definition ID or name. |
| `Run` | integer | uri | yes | range 1.. | The run number. |
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items to return. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | A token to start the list from a previously truncated response. |

Response (`ExperimentRunEvents`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ExperimentRunEvent](shapes-1.md#experimentrunevent)> | body |  | The list of experiment run events. |
| `NextToken` | string | body | length 1..2048 | A token to use for the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListExperimentRunEvents`, lines 6552-6578 of the model file, verbatim): To list experiment run events

```json
          {
            "title": "To list experiment run events",
            "documentation": "The following ListExperimentRunEvents example lists the events for an experiment run.",
            "input": {
              "ApplicationIdentifier": "339ohji",
              "ExperimentDefinitionIdentifier": "bsxyd7k",
              "Run": 1
            },
            "output": {
              "Items": [
                {
                  "Description": "Experiment run stopped",
                  "EventType": "RUN_STOPPED",
                  "ExposurePercentage": 50.0,
                  "OccurredAt": "2026-06-16T17:57:36.083Z",
                  "TriggeredBy": "USER"
                },
                {
                  "Description": "Experiment run started",
                  "EventType": "RUN_STARTED",
                  "ExposurePercentage": 50.0,
                  "OccurredAt": "2026-06-16T17:57:10.567Z",
                  "TriggeredBy": "USER"
                }
              ]
            }
          }
```

### `ListExperimentRuns`

- Lists the experiment runs for a specified experiment definition. You can filter by status.
- HTTP: `GET /applications/{ApplicationIdentifier}/experimentdefinitions/{ExperimentDefinitionIdentifier}/experimentruns` (success 200)
- CLI: `aws appconfig list-experiment-runs`
- boto3: `list_experiment_runs` (client `appconfig`)
- IAM actions: `appconfig:ListExperimentRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`
- Read-only

Request (`ListExperimentRunsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | uri | yes | length 1..2048 | The application ID or name. |
| `ExperimentDefinitionIdentifier` | string | uri | yes | length 1..2048 | The experiment definition ID or name. |
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items to return. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | A token to start the list from a previously truncated response. |
| `Status` | [ExperimentRunStatus](shapes-1.md#experimentrunstatus) | query `status` | no |  | A filter for the experiment run status. |

Response (`ExperimentRuns`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ExperimentRunSummary](shapes-1.md#experimentrunsummary)> | body |  | The list of experiment runs. |
| `NextToken` | string | body | length 1..2048 | A token to use for the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListExperimentRuns`, lines 6662-6681 of the model file, verbatim): To list experiment runs

```json
          {
            "title": "To list experiment runs",
            "documentation": "The following ListExperimentRuns example lists the experiment runs for an experiment definition.",
            "input": {
              "ApplicationIdentifier": "339ohji",
              "ExperimentDefinitionIdentifier": "bsxyd7k"
            },
            "output": {
              "Items": [
                {
                  "EndedAt": "2026-06-16T17:57:36.083Z",
                  "ExperimentDefinitionId": "bsxyd7k",
                  "Run": 1,
                  "StartedAt": "2026-06-16T17:57:10.046Z",
                  "Status": "DONE",
                  "UpdatedAt": "2026-06-16T17:57:36.083Z"
                }
              ]
            }
          }
```

### `ListExtensionAssociations`

- Lists all AppConfig extension associations in the account. For more information about extensions and associations, see [Extending workflows](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the AppConfig User Guide.
- HTTP: `GET /extensionassociations` (success 200)
- CLI: `aws appconfig list-extension-associations`
- boto3: `list_extension_associations` (client `appconfig`)
- IAM actions: `appconfig:ListExtensionAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListExtensionAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceIdentifier` | string | query `resource_identifier` | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The ARN of an application, configuration profile, or environment. |
| `ExtensionIdentifier` | string | query `extension_identifier` | no | length 1..2048 | The name, the ID, or the Amazon Resource Name (ARN) of the extension. |
| `ExtensionVersionNumber` | integer | query `extension_version_number` | no |  | The version number for the extension defined in the association. |
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | A token to start the list. Use this token to get the next set of results or pass null to get the first set of results. |

Response (`ExtensionAssociations`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ExtensionAssociationSummary](shapes-1.md#extensionassociationsummary)> | body |  | The list of extension associations. Each item represents an extension association to an application, environment, or configuration profile. |
| `NextToken` | string | body | length 1..2048 | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `ListExtensions`

- Lists all custom and Amazon Web Services authored AppConfig extensions in the account. For more information about extensions, see [Extending workflows](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the AppConfig User Guide.
- HTTP: `GET /extensions` (success 200)
- CLI: `aws appconfig list-extensions`
- boto3: `list_extensions` (client `appconfig`)
- IAM actions: `appconfig:ListExtensions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListExtensionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | A token to start the list. Use this token to get the next set of results. |
| `Name` | string | query `name` | no | length 1..64 | The extension name. |

Response (`Extensions`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ExtensionSummary](shapes-1.md#extensionsummary)> | body |  | The list of available extensions. The list includes Amazon Web Services authored and user-created extensions. |
| `NextToken` | string | body | length 1..2048 | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `ListHostedConfigurationVersions`

- Lists configurations stored in the AppConfig hosted configuration store by version.
- HTTP: `GET /applications/{ApplicationId}/configurationprofiles/{ConfigurationProfileId}/hostedconfigurationversions` (success 200)
- CLI: `aws appconfig list-hosted-configuration-versions`
- boto3: `list_hosted_configuration_versions` (client `appconfig`)
- IAM actions: `appconfig:ListHostedConfigurationVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListHostedConfigurationVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `ConfigurationProfileId` | string | uri | yes | length 1..128 | The configuration profile ID. |
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items to return for this call. If `MaxResults` is not provided in the call, AppConfig returns the maximum of 50. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | A token to start the list. Use this token to get the next set of results. |
| `VersionLabel` | string | query `version_label` | no | length 1..64 | An optional filter that can be used to specify the version label of an AppConfig hosted configuration version. This parameter supports filtering by prefix using a wildcard, for example "v2\*". If you don't specify an asterisk at the end of the value, only an exact match is returned. |

Response (`HostedConfigurationVersions`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[HostedConfigurationVersionSummary](shapes-1.md#hostedconfigurationversionsummary)> | body |  | The elements from this collection. |
| `NextToken` | string | body | length 1..2048 | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListHostedConfigurationVersions`, lines 6899-6916 of the model file, verbatim): To list the available hosted configuration versions

```json
          {
            "title": "To list the available hosted configuration versions",
            "documentation": "The following list-hosted-configuration-versions example lists the configurations versions hosted in the AWS AppConfig hosted configuration store for the specified application and configuration profile.",
            "input": {
              "ApplicationId": "339ohji",
              "ConfigurationProfileId": "ur8hx2f"
            },
            "output": {
              "Items": [
                {
                  "ApplicationId": "339ohji",
                  "ConfigurationProfileId": "ur8hx2f",
                  "VersionNumber": 1,
                  "ContentType": "application/json"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Retrieves the list of key-value tags assigned to the resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws appconfig list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `appconfig`)
- IAM actions: `appconfig:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The resource ARN. |

Response (`ResourceTags`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 0..50 | Metadata to assign to AppConfig resources. Tags help organize and categorize your AppConfig resources. Each tag consists of a key and an optional value, both of which you define. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 6998-7009 of the model file, verbatim): To list the tags of an application

```json
          {
            "title": "To list the tags of an application",
            "documentation": "The following list-tags-for-resource example lists the tags of a specified application.",
            "input": {
              "ResourceArn": "arn:aws:appconfig:us-east-1:111122223333:application/339ohji"
            },
            "output": {
              "Tags": {
                "group1": "1"
              }
            }
          }
```

### `StartDeployment`

- Starts a deployment.<br>Note:<br>AppConfig Agent supports deploying feature flag or free-form configuration data to specific segments or individual users during a gradual rollout. Entity-based gradual deployments ensure that once a user or segment receives a configuration version, they continue to receive that same version throughout the deployment period, regardless of which compute resource serves their requests. For more information, see [Using AppConfig Agent for user-based or entity-based gradual deployments](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-agent-how-to-use.html#appconfig-entity-based-gradual-deployments)
- HTTP: `POST /applications/{ApplicationId}/environments/{EnvironmentId}/deployments` (success 201)
- CLI: `aws appconfig start-deployment`
- boto3: `start_deployment` (client `appconfig`)
- IAM actions: `appconfig:StartDeployment`, `appconfig:TagResource`

Request (`StartDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `EnvironmentId` | string | uri | yes | length 1..64 | The environment ID. |
| `DeploymentStrategyId` | string | body | yes | pattern `^(^[a-z0-9]{4,7}$\|^AppConfig\.[A-Za-z0-9]{9,40}$)$` | The deployment strategy ID. |
| `ConfigurationProfileId` | string | body | yes | length 1..128 | The configuration profile ID. |
| `ConfigurationVersion` | string | body | yes | length 1..1024 | The configuration version to deploy. If deploying an AppConfig hosted configuration version, you can specify either the version number or version label. For all other configurations, you must specify the version number. |
| `Description` | string | body | no | length 0..1024 | A description of the deployment. |
| `Tags` | map<string, string> | body | no | length 0..50 | Metadata to assign to the deployment. Tags help organize and categorize your AppConfig resources. Each tag consists of a key and an optional value, both of which you define. |
| `KmsKeyIdentifier` | string | body | no | length 1..2048 | The KMS key identifier (key ID, key alias, or key ARN). AppConfig uses this ID to encrypt the configuration data using a customer managed key. |
| `DynamicExtensionParameters` | map<string, string> | body | no | length 1..10; sensitive | A map of dynamic extension parameter names to values to pass to associated extensions with `PRE_START_DEPLOYMENT` actions. |
| `LatestDeploymentNumber` | integer | body | no |  | The number of the latest deployment. Use this value to ensure that the deployment starts from the expected state and to prevent conflicting updates. |

Response (`Deployment`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the application that was deployed. |
| `EnvironmentId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the environment that was deployed. |
| `DeploymentStrategyId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the deployment strategy that was deployed. |
| `ConfigurationProfileId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the configuration profile that was deployed. |
| `DeploymentNumber` | integer | body | model default `0` | The sequence number of the deployment. |
| `ConfigurationName` | string | body | length 1..64 | The name of the configuration. |
| `ConfigurationLocationUri` | string | body | length 1..2048 | Information about the source location of the configuration. |
| `ConfigurationVersion` | string | body | length 1..1024 | The configuration version that was deployed. |
| `Description` | string | body | length 0..1024 | The description of the deployment. |
| `DeploymentDurationInMinutes` | integer | body | range 0..1440; model default `0` | Total amount of time the deployment lasted. |
| `GrowthType` | [GrowthType](shapes-1.md#growthtype) | body |  | The algorithm used to define how percentage grew over time. |
| `GrowthFactor` | float | body | range 1.0..100.0 | The percentage of targets to receive a deployed configuration during each interval. |
| `FinalBakeTimeInMinutes` | integer | body | range 0..1440; model default `0` | The amount of time that AppConfig monitored for alarms before considering the deployment to be complete and no longer eligible for automatic rollback. |
| `State` | [DeploymentState](shapes-1.md#deploymentstate) | body |  | The state of the deployment. |
| `EventLog` | list<[DeploymentEvent](shapes-1.md#deploymentevent)> | body |  | A list containing all events related to a deployment. The most recent events are displayed first. |
| `PercentageComplete` | float | body | range 1.0..100.0 | The percentage of targets for which the deployment is available. |
| `StartedAt` | timestamp | body |  | The time the deployment started. |
| `CompletedAt` | timestamp | body |  | The time the deployment completed. |
| `AppliedExtensions` | list<[AppliedExtension](shapes-1.md#appliedextension)> | body |  | A list of extensions that were processed as part of the deployment. The extensions that were previously associated to the configuration profile, environment, or the application when `StartDeployment` was called. |
| `KmsKeyArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The Amazon Resource Name of the Key Management Service key used to encrypt configuration data. You can encrypt secrets stored in Secrets Manager, Amazon Simple Storage Service (Amazon S3) objects encrypted with SSE-KMS, or secure string parameters stored in Amazon Web Services Systems Manager Parameter Store. |
| `KmsKeyIdentifier` | string | body | length 1..2048 | The Key Management Service key identifier (key ID, key alias, or key ARN) provided when the resource was created or updated. |
| `VersionLabel` | string | body | length 1..64; pattern `[^0-9]` | A user-defined label for an AppConfig hosted configuration version. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartExperimentRun`

- Starts an experiment run for the specified experiment definition. An experiment run delivers treatments to the target audience and collects metrics. You can start multiple experiment runs from the same experiment definition.<br>Note:<br>Billing for this experiment begins when you call this operation and continues until the experiment is stopped. For pricing details, see [AppConfig pricing](https://aws.amazon.com/systems-manager/pricing/).
- HTTP: `POST /applications/{ApplicationIdentifier}/experimentdefinitions/{ExperimentDefinitionIdentifier}/experimentruns` (success 201)
- CLI: `aws appconfig start-experiment-run`
- boto3: `start_experiment_run` (client `appconfig`)
- IAM actions: `appconfig:StartExperimentRun`, `appconfig:TagResource`

Request (`StartExperimentRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | uri | yes | length 1..2048 | The application ID or name. |
| `ExperimentDefinitionIdentifier` | string | uri | yes | length 1..2048 | The experiment definition ID or name. |
| `Description` | string | body | no | length 0..1024 | A description of this experiment run. |
| `ExposurePercentage` | float | body | no | range 0.0..100.0 | The percentage of the target audience to expose to treatments. Set to 0 to validate the experiment before exposing production users. |
| `TreatmentOverrides` | [TreatmentOverrides](shapes-1.md#treatmentoverrides) | body | no |  | Treatment assignment overrides that assign specific entity IDs to treatments directly, bypassing random assignment. |
| `Tags` | map<string, string> | body | no | length 0..50 | The tags to assign to the experiment run. |
| `DeploymentParameters` | [DeploymentParameters](shapes-1.md#deploymentparameters) | body | no |  | The deployment parameters for the experiment run, including a KMS key identifier for encryption. |

Response (`ExperimentRun`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `ExperimentDefinitionId` | string | body | pattern `^[a-z0-9]{4,7}$` | The experiment definition ID. |
| `Run` | integer | body | model default `0` | The experiment run number. |
| `Description` | string | body | length 0..1024 | A description of the experiment run. |
| `Status` | [ExperimentRunStatus](shapes-1.md#experimentrunstatus) | body |  | The current status of the experiment run. Valid values: `RUNNING`, `DONE`. |
| `ExposurePercentage` | float | body | range 0.0..100.0 | The percentage of the target audience exposed to treatments. |
| `TreatmentOverrides` | [TreatmentOverrides](shapes-1.md#treatmentoverrides) | body |  | Treatment assignment overrides that assign specific entity IDs to treatments. |
| `Result` | [ExperimentRunResult](shapes-1.md#experimentrunresult) | body |  | The result of the experiment run, including the executive summary and launch decision rationale. |
| `StartedAt` | timestamp | body |  | The date and time the experiment run started, in ISO 8601 format. |
| `UpdatedAt` | timestamp | body |  | The date and time the experiment run was last updated, in ISO 8601 format. |
| `EndedAt` | timestamp | body |  | The date and time the experiment run ended, in ISO 8601 format. |
| `ExperimentDefinitionSnapshot` | [ExperimentDefinitionSnapshot](shapes-1.md#experimentdefinitionsnapshot) | body |  | A snapshot of the experiment definition at the time the run was started. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `StartExperimentRun`, lines 7460-7502 of the model file, verbatim): To start an experiment run

```json
          {
            "title": "To start an experiment run",
            "documentation": "The following StartExperimentRun example starts an experiment run with 50% audience exposure.",
            "input": {
              "ApplicationIdentifier": "339ohji",
              "ExperimentDefinitionIdentifier": "bsxyd7k",
              "ExposurePercentage": 50.0
            },
            "output": {
              "ApplicationId": "339ohji",
              "ExperimentDefinitionId": "bsxyd7k",
              "ExperimentDefinitionSnapshot": {
                "ApplicationId": "339ohji",
                "AudienceRule": "(eq $country \"US\")",
                "ConfigurationProfileId": "ur8hx2f",
                "Control": {
                  "FlagValue": {
                    "Enabled": false
                  },
                  "Key": "c",
                  "Weight": 50.0
                },
                "EnvironmentId": "54j1r29",
                "FlagKey": "my-feature-flag",
                "Id": "bsxyd7k",
                "Name": "Example-Experiment-Definition",
                "Treatments": [
                  {
                    "FlagValue": {
                      "Enabled": true
                    },
                    "Key": "t1",
                    "Weight": 50.0
                  }
                ]
              },
              "ExposurePercentage": 50.0,
              "Run": 1,
              "StartedAt": "2026-06-16T17:57:10.046Z",
              "Status": "RUNNING",
              "UpdatedAt": "2026-06-16T17:57:10.567Z"
            }
          }
```

### `StopDeployment`

- Stops a deployment. This API action works only on deployments that have a status of `DEPLOYING`, unless an `AllowRevert` parameter is supplied. If the `AllowRevert` parameter is supplied, the status of an in-progress deployment will be `ROLLED_BACK`. The status of a completed deployment will be `REVERTED`. AppConfig only allows a revert within 72 hours of deployment completion.
- HTTP: `DELETE /applications/{ApplicationId}/environments/{EnvironmentId}/deployments/{DeploymentNumber}` (success 202)
- CLI: `aws appconfig stop-deployment`
- boto3: `stop_deployment` (client `appconfig`)
- IAM actions: `appconfig:StopDeployment`

Request (`StopDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `EnvironmentId` | string | uri | yes | length 1..64 | The environment ID. |
| `DeploymentNumber` | integer | uri | yes |  | The sequence number of the deployment. |
| `AllowRevert` | boolean | header `Allow-Revert` | no |  | A Boolean that enables AppConfig to rollback a `COMPLETED` deployment to the previous configuration version. This action moves the deployment to a status of `REVERTED`. |

Response (`Deployment`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the application that was deployed. |
| `EnvironmentId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the environment that was deployed. |
| `DeploymentStrategyId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the deployment strategy that was deployed. |
| `ConfigurationProfileId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the configuration profile that was deployed. |
| `DeploymentNumber` | integer | body | model default `0` | The sequence number of the deployment. |
| `ConfigurationName` | string | body | length 1..64 | The name of the configuration. |
| `ConfigurationLocationUri` | string | body | length 1..2048 | Information about the source location of the configuration. |
| `ConfigurationVersion` | string | body | length 1..1024 | The configuration version that was deployed. |
| `Description` | string | body | length 0..1024 | The description of the deployment. |
| `DeploymentDurationInMinutes` | integer | body | range 0..1440; model default `0` | Total amount of time the deployment lasted. |
| `GrowthType` | [GrowthType](shapes-1.md#growthtype) | body |  | The algorithm used to define how percentage grew over time. |
| `GrowthFactor` | float | body | range 1.0..100.0 | The percentage of targets to receive a deployed configuration during each interval. |
| `FinalBakeTimeInMinutes` | integer | body | range 0..1440; model default `0` | The amount of time that AppConfig monitored for alarms before considering the deployment to be complete and no longer eligible for automatic rollback. |
| `State` | [DeploymentState](shapes-1.md#deploymentstate) | body |  | The state of the deployment. |
| `EventLog` | list<[DeploymentEvent](shapes-1.md#deploymentevent)> | body |  | A list containing all events related to a deployment. The most recent events are displayed first. |
| `PercentageComplete` | float | body | range 1.0..100.0 | The percentage of targets for which the deployment is available. |
| `StartedAt` | timestamp | body |  | The time the deployment started. |
| `CompletedAt` | timestamp | body |  | The time the deployment completed. |
| `AppliedExtensions` | list<[AppliedExtension](shapes-1.md#appliedextension)> | body |  | A list of extensions that were processed as part of the deployment. The extensions that were previously associated to the configuration profile, environment, or the application when `StartDeployment` was called. |
| `KmsKeyArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The Amazon Resource Name of the Key Management Service key used to encrypt configuration data. You can encrypt secrets stored in Secrets Manager, Amazon Simple Storage Service (Amazon S3) objects encrypted with SSE-KMS, or secure string parameters stored in Amazon Web Services Systems Manager Parameter Store. |
| `KmsKeyIdentifier` | string | body | length 1..2048 | The Key Management Service key identifier (key ID, key alias, or key ARN) provided when the resource was created or updated. |
| `VersionLabel` | string | body | length 1..64; pattern `[^0-9]` | A user-defined label for an AppConfig hosted configuration version. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `StopDeployment`, lines 7587-7602 of the model file, verbatim): To stop configuration deployment

```json
          {
            "title": "To stop configuration deployment",
            "documentation": "The following stop-deployment example stops the deployment of an application configuration to the specified environment.",
            "input": {
              "ApplicationId": "339ohji",
              "EnvironmentId": "54j1r29",
              "DeploymentNumber": 2
            },
            "output": {
              "DeploymentNumber": 2,
              "DeploymentDurationInMinutes": 15,
              "GrowthFactor": 25.0,
              "FinalBakeTimeInMinutes": 0,
              "PercentageComplete": 1.0
            }
          }
```

### `StopExperimentRun`

- Stops a running experiment. Stopping an experiment run ends audience exposure and returns users to the currently deployed feature flag configuration.
- HTTP: `PATCH /applications/{ApplicationIdentifier}/experimentdefinitions/{ExperimentDefinitionIdentifier}/experimentruns/{Run}/stop` (success 200)
- CLI: `aws appconfig stop-experiment-run`
- boto3: `stop_experiment_run` (client `appconfig`)
- IAM actions: `appconfig:StopExperimentRun`

Request (`StopExperimentRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | uri | yes | length 1..2048 | The application ID or name. |
| `ExperimentDefinitionIdentifier` | string | uri | yes | length 1..2048 | The experiment definition ID or name. |
| `Run` | integer | uri | yes | range 1.. | The run number to stop. |
| `Result` | [ExperimentRunResult](shapes-1.md#experimentrunresult) | body | no |  | The result of the experiment run, including an executive summary and reasons for or against launching. |
| `DeploymentParameters` | [DeploymentParameters](shapes-1.md#deploymentparameters) | body | no |  | The deployment parameters for the stop operation. |

Response (`ExperimentRun`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `ExperimentDefinitionId` | string | body | pattern `^[a-z0-9]{4,7}$` | The experiment definition ID. |
| `Run` | integer | body | model default `0` | The experiment run number. |
| `Description` | string | body | length 0..1024 | A description of the experiment run. |
| `Status` | [ExperimentRunStatus](shapes-1.md#experimentrunstatus) | body |  | The current status of the experiment run. Valid values: `RUNNING`, `DONE`. |
| `ExposurePercentage` | float | body | range 0.0..100.0 | The percentage of the target audience exposed to treatments. |
| `TreatmentOverrides` | [TreatmentOverrides](shapes-1.md#treatmentoverrides) | body |  | Treatment assignment overrides that assign specific entity IDs to treatments. |
| `Result` | [ExperimentRunResult](shapes-1.md#experimentrunresult) | body |  | The result of the experiment run, including the executive summary and launch decision rationale. |
| `StartedAt` | timestamp | body |  | The date and time the experiment run started, in ISO 8601 format. |
| `UpdatedAt` | timestamp | body |  | The date and time the experiment run was last updated, in ISO 8601 format. |
| `EndedAt` | timestamp | body |  | The date and time the experiment run ended, in ISO 8601 format. |
| `ExperimentDefinitionSnapshot` | [ExperimentDefinitionSnapshot](shapes-1.md#experimentdefinitionsnapshot) | body |  | A snapshot of the experiment definition at the time the run was started. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `StopExperimentRun`, lines 7677-7728 of the model file, verbatim): To stop an experiment run

```json
          {
            "title": "To stop an experiment run",
            "documentation": "The following StopExperimentRun example stops a running experiment and records the result.",
            "input": {
              "ApplicationIdentifier": "339ohji",
              "ExperimentDefinitionIdentifier": "bsxyd7k",
              "Run": 1,
              "Result": {
                "ExecutiveSummary": "t1 wins with 16% lift in conversion",
                "ReasonsToLaunch": "Significant improvement in key metric"
              }
            },
            "output": {
              "ApplicationId": "339ohji",
              "EndedAt": "2026-06-16T17:57:36.083Z",
              "ExperimentDefinitionId": "bsxyd7k",
              "ExperimentDefinitionSnapshot": {
                "ApplicationId": "339ohji",
                "AudienceRule": "(eq $country \"US\")",
                "ConfigurationProfileId": "ur8hx2f",
                "Control": {
                  "FlagValue": {
                    "Enabled": false
                  },
                  "Key": "c",
                  "Weight": 50.0
                },
                "EnvironmentId": "54j1r29",
                "FlagKey": "my-feature-flag",
                "Id": "bsxyd7k",
                "Name": "Example-Experiment-Definition",
                "Treatments": [
                  {
                    "FlagValue": {
                      "Enabled": true
                    },
                    "Key": "t1",
                    "Weight": 50.0
                  }
                ]
              },
              "ExposurePercentage": 50.0,
              "Result": {
                "ExecutiveSummary": "t1 wins with 16% lift in conversion",
                "ReasonsToLaunch": "Significant improvement in key metric"
              },
              "Run": 1,
              "StartedAt": "2026-06-16T17:57:10.046Z",
              "Status": "DONE",
              "UpdatedAt": "2026-06-16T17:57:36.083Z"
            }
          }
```

### `TagResource`

- Assigns metadata to an AppConfig resource. Tags help organize and categorize your AppConfig resources. Each tag consists of a key and an optional value, both of which you define. You can specify a maximum of 50 tags for a resource.
- HTTP: `POST /tags/{ResourceArn}` (success 204)
- CLI: `aws appconfig tag-resource`
- boto3: `tag_resource` (client `appconfig`)
- IAM actions: `appconfig:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The ARN of the resource for which to retrieve tags. |
| `Tags` | map<string, string> | body | yes | length 0..50 | The key-value string map. The valid character set is [a-zA-Z+-=.\_:/]. The tag key can be up to 128 characters and must not start with `aws:`. The tag value can be up to 256 characters. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 7891-7900 of the model file, verbatim): To tag an application

```json
          {
            "title": "To tag an application",
            "documentation": "The following tag-resource example tags an application resource.",
            "input": {
              "ResourceArn": "arn:aws:appconfig:us-east-1:111122223333:application/339ohji",
              "Tags": {
                "group1": "1"
              }
            }
          }
```

### `UntagResource`

- Deletes a tag key and value from an AppConfig resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws appconfig untag-resource`
- boto3: `untag_resource` (client `appconfig`)
- IAM actions: `appconfig:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The ARN of the resource for which to remove tags. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | The tag keys to delete. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 8115-8124 of the model file, verbatim): To remove a tag from an application

```json
          {
            "title": "To remove a tag from an application",
            "documentation": "The following untag-resource example removes the group1 tag from the specified application.",
            "input": {
              "ResourceArn": "arn:aws:appconfig:us-east-1:111122223333:application/339ohji",
              "TagKeys": [
                "group1"
              ]
            }
          }
```

### `UpdateAccountSettings`

- Updates the value of the `DeletionProtection` parameter.
- HTTP: `PATCH /settings` (success 200)
- CLI: `aws appconfig update-account-settings`
- boto3: `update_account_settings` (client `appconfig`)
- IAM actions: `appconfig:UpdateAccountSettings`

Request (`UpdateAccountSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeletionProtection` | [DeletionProtectionSettings](shapes-1.md#deletionprotectionsettings) | body | no |  | A parameter to configure deletion protection. Deletion protection prevents a user from deleting a configuration profile or an environment if AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for the configuration profile or from the environment during the specified interval. The default interval for `ProtectionPeriodInMinutes` is 60. |
| `VendedMetrics` | [VendedMetricsSettings](shapes-1.md#vendedmetricssettings) | body | no |  | The configuration for vended metrics in the account. |

Response (`AccountSettings`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeletionProtection` | [DeletionProtectionSettings](shapes-1.md#deletionprotectionsettings) | body |  | A parameter to configure deletion protection. Deletion protection prevents a user from deleting a configuration profile or an environment if AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for the configuration profile or from the environment during the specified interval. The default interval for `ProtectionPeriodInMinutes` is 60. |
| `VendedMetrics` | [VendedMetricsSettings](shapes-1.md#vendedmetricssettings) | body |  | The configuration for vended metrics in the account. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `UpdateApplication`

- Updates an application.
- HTTP: `PATCH /applications/{ApplicationId}` (success 200)
- CLI: `aws appconfig update-application`
- boto3: `update_application` (client `appconfig`)
- IAM actions: `appconfig:UpdateApplication`

Request (`UpdateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `Name` | string | body | no | length 1..64 | The name of the application. |
| `Description` | string | body | no | length 0..1024 | A description of the application. |

Response (`Application`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Name` | string | body | length 1..64 | The application name. |
| `Description` | string | body | length 0..1024 | The description of the application. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateApplication`, lines 8224-8237 of the model file, verbatim): To update an application

```json
          {
            "title": "To update an application",
            "documentation": "The following update-application example updates the name of the specified application.",
            "input": {
              "ApplicationId": "339ohji",
              "Name": "Example-Application",
              "Description": ""
            },
            "output": {
              "Id": "339ohji",
              "Name": "Example-Application",
              "Description": "An application used for creating an example."
            }
          }
```

### `UpdateConfigurationProfile`

- Updates a configuration profile.
- HTTP: `PATCH /applications/{ApplicationId}/configurationprofiles/{ConfigurationProfileId}` (success 200)
- CLI: `aws appconfig update-configuration-profile`
- boto3: `update_configuration_profile` (client `appconfig`)
- IAM actions: `appconfig:UpdateConfigurationProfile`, `iam:PassRole`

Request (`UpdateConfigurationProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `ConfigurationProfileId` | string | uri | yes | length 1..128 | The ID of the configuration profile. |
| `Name` | string | body | no | length 1..128 | The name of the configuration profile. |
| `Description` | string | body | no | length 0..1024 | A description of the configuration profile. |
| `RetrievalRoleArn` | string | body | no | length 20..2048; pattern `^((arn):(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov\|aws-eusc):(iam)::\d{12}:role[/].*)$` | The ARN of an IAM role with permission to access the configuration at the specified `LocationUri`.<br>Important:<br>A retrieval role ARN is not required for configurations stored in CodePipeline or the AppConfig hosted configuration store. It is required for all other sources that store your configuration. |
| `Validators` | list<[Validator](shapes-1.md#validator)> | body | no | length 0..2 | A list of methods for validating the configuration. |
| `KmsKeyIdentifier` | string | body | no | length 0..2048 | The identifier for a Key Management Service key to encrypt new configuration data versions in the AppConfig hosted configuration store. This attribute is only used for `hosted` configuration types. The identifier can be an KMS key ID, alias, or the Amazon Resource Name (ARN) of the key ID or alias. To encrypt data managed in other configuration stores, see the documentation for how to specify an KMS key for that particular service. |

Response (`ConfigurationProfile`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID. |
| `Name` | string | body | length 1..128 | The name of the configuration profile. |
| `Description` | string | body | length 0..1024 | The configuration profile description. |
| `LocationUri` | string | body | length 1..2048 | The URI location of the configuration. |
| `RetrievalRoleArn` | string | body | length 20..2048; pattern `^((arn):(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov\|aws-eusc):(iam)::\d{12}:role[/].*)$` | The ARN of an IAM role with permission to access the configuration at the specified `LocationUri`. |
| `Validators` | list<[Validator](shapes-1.md#validator)> | body | length 0..2 | A list of methods for validating the configuration. |
| `Type` | string | body | pattern `^[a-zA-Z0-9\.\-]+$` | The type of configurations contained in the profile. AppConfig supports `feature flags` and `freeform` configurations. We recommend you create feature flag configurations to enable or disable new features and freeform configurations to distribute configurations to an application. When calling this API, enter one of the following values for `Type`:<br>`AWS.AppConfig.FeatureFlags`<br>`AWS.Freeform` |
| `KmsKeyArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The Amazon Resource Name of the Key Management Service key to encrypt new configuration data versions in the AppConfig hosted configuration store. This attribute is only used for `hosted` configuration types. To encrypt data managed in other configuration stores, see the documentation for how to specify an KMS key for that particular service. |
| `KmsKeyIdentifier` | string | body | length 1..2048 | The Key Management Service key identifier (key ID, key alias, or key ARN) provided when the resource was created or updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateConfigurationProfile`, lines 8296-8312 of the model file, verbatim): To update a configuration profile

```json
          {
            "title": "To update a configuration profile",
            "documentation": "The following update-configuration-profile example updates the description of the specified configuration profile.",
            "input": {
              "ApplicationId": "339ohji",
              "ConfigurationProfileId": "ur8hx2f",
              "Description": "Configuration profile used for examples."
            },
            "output": {
              "ApplicationId": "339ohji",
              "Id": "ur8hx2f",
              "Name": "Example-Configuration-Profile",
              "Description": "Configuration profile used for examples.",
              "LocationUri": "ssm-parameter://Example-Parameter",
              "RetrievalRoleArn": "arn:aws:iam::111122223333:role/Example-App-Config-Role"
            }
          }
```

### `UpdateDeploymentStrategy`

- Updates a deployment strategy.
- HTTP: `PATCH /deploymentstrategies/{DeploymentStrategyId}` (success 200)
- CLI: `aws appconfig update-deployment-strategy`
- boto3: `update_deployment_strategy` (client `appconfig`)
- IAM actions: `appconfig:UpdateDeploymentStrategy`

Request (`UpdateDeploymentStrategyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeploymentStrategyId` | string | uri | yes | pattern `^(^[a-z0-9]{4,7}$\|^AppConfig\.[A-Za-z0-9]{9,40}$)$` | The deployment strategy ID. |
| `Description` | string | body | no | length 0..1024 | A description of the deployment strategy. |
| `DeploymentDurationInMinutes` | integer | body | no | range 0..1440 | Total amount of time for a deployment to last. |
| `FinalBakeTimeInMinutes` | integer | body | no | range 0..1440 | The amount of time that AppConfig monitors for alarms before considering the deployment to be complete and no longer eligible for automatic rollback. |
| `GrowthFactor` | float | body | no | range 1.0..100.0 | The percentage of targets to receive a deployed configuration during each interval. |
| `GrowthType` | [GrowthType](shapes-1.md#growthtype) | body | no |  | The algorithm used to define how percentage grows over time. AppConfig supports the following growth types:<br>Linear: For this type, AppConfig processes the deployment by increments of the growth factor evenly distributed over the deployment time. For example, a linear deployment that uses a growth factor of 20 initially makes the configuration available to 20 percent of the targets. After 1/5th of the deployment time has passed, the system updates the percentage to 40 percent. This continues until 100% of the targets are set to receive the deployed configuration.<br>Exponential: For this type, AppConfig processes the deployment exponentially using the following formula: `G*(2^N)`. In this formula, `G` is the growth factor specified by the user and `N` is the number of steps until the configuration is deployed to all targets. For example, if you specify a growth factor of 2, then the system rolls out the configuration as follows:<br>`2*(2^0)`<br>`2*(2^1)`<br>`2*(2^2)`<br>Expressed numerically, the deployment rolls out as follows: 2% of the targets, 4% of the targets, 8% of the targets, and continues until the configuration has been deployed to all targets. |

Response (`DeploymentStrategy`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The deployment strategy ID. |
| `Name` | string | body | length 1..64 | The name of the deployment strategy. |
| `Description` | string | body | length 0..1024 | The description of the deployment strategy. |
| `DeploymentDurationInMinutes` | integer | body | range 0..1440; model default `0` | Total amount of time the deployment lasted. |
| `GrowthType` | [GrowthType](shapes-1.md#growthtype) | body |  | The algorithm used to define how percentage grew over time. |
| `GrowthFactor` | float | body | range 1.0..100.0 | The percentage of targets that received a deployed configuration during each interval. |
| `FinalBakeTimeInMinutes` | integer | body | range 0..1440; model default `0` | The amount of time that AppConfig monitored for alarms before considering the deployment to be complete and no longer eligible for automatic rollback. |
| `ReplicateTo` | [ReplicateTo](shapes-1.md#replicateto) | body |  | Save the deployment strategy to a Systems Manager (SSM) document. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateDeploymentStrategy`, lines 8397-8413 of the model file, verbatim): To update a deployment strategy

```json
          {
            "title": "To update a deployment strategy",
            "documentation": "The following update-deployment-strategy example updates final bake time to 20 minutes in the specified deployment strategy. ::\n",
            "input": {
              "DeploymentStrategyId": "1225qzk",
              "FinalBakeTimeInMinutes": 20
            },
            "output": {
              "Id": "1225qzk",
              "Name": "Example-Deployment",
              "DeploymentDurationInMinutes": 15,
              "GrowthType": "LINEAR",
              "GrowthFactor": 25,
              "FinalBakeTimeInMinutes": 20,
              "ReplicateTo": "SSM_DOCUMENT"
            }
          }
```

### `UpdateEnvironment`

- Updates an environment.
- HTTP: `PATCH /applications/{ApplicationId}/environments/{EnvironmentId}` (success 200)
- CLI: `aws appconfig update-environment`
- boto3: `update_environment` (client `appconfig`)
- IAM actions: `appconfig:UpdateEnvironment`, `iam:PassRole`

Request (`UpdateEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `EnvironmentId` | string | uri | yes | length 1..64 | The environment ID. |
| `Name` | string | body | no | length 1..64 | The name of the environment. |
| `Description` | string | body | no | length 0..1024 | A description of the environment. |
| `Monitors` | list<[Monitor](shapes-1.md#monitor)> | body | no | length 0..5 | Amazon CloudWatch alarms to monitor during the deployment process. |

Response (`Environment`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The environment ID. |
| `Name` | string | body | length 1..64 | The name of the environment. |
| `Description` | string | body | length 0..1024 | The description of the environment. |
| `State` | [EnvironmentState](shapes-1.md#environmentstate) | body |  | The state of the environment. An environment can be in one of the following states: `READY_FOR_DEPLOYMENT`, `DEPLOYING`, `ROLLING_BACK`, or `ROLLED_BACK` |
| `Monitors` | list<[Monitor](shapes-1.md#monitor)> | body | length 0..5 | Amazon CloudWatch alarms monitored during the deployment. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateEnvironment`, lines 8492-8507 of the model file, verbatim): To update an environment

```json
          {
            "title": "To update an environment",
            "documentation": "The following update-environment example updates an environment's description.",
            "input": {
              "ApplicationId": "339ohji",
              "EnvironmentId": "54j1r29",
              "Description": "An environment for examples."
            },
            "output": {
              "ApplicationId": "339ohji",
              "Id": "54j1r29",
              "Name": "Example-Environment",
              "Description": "An environment for examples.",
              "State": "ROLLED_BACK"
            }
          }
```

### `UpdateExperimentDefinition`

- Updates an experiment definition. You can update treatments, the control, audience rules, and other properties. You cannot update an experiment definition while an experiment run is active.
- HTTP: `PATCH /applications/{ApplicationIdentifier}/experimentdefinitions/{ExperimentDefinitionIdentifier}` (success 200)
- CLI: `aws appconfig update-experiment-definition`
- boto3: `update_experiment_definition` (client `appconfig`)
- IAM actions: `appconfig:UpdateExperimentDefinition`

Request (`UpdateExperimentDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | uri | yes | length 1..2048 | The application ID or name. |
| `ExperimentDefinitionIdentifier` | string | uri | yes | length 1..2048 | The experiment definition ID or name. |
| `Treatments` | list<[TreatmentInput](shapes-1.md#treatmentinput)> | body | no | length 1..5 | The updated list of treatments to evaluate during the experiment. Each treatment defines a distinct variation compared to the control. |
| `Control` | [TreatmentInput](shapes-1.md#treatmentinput) | body | no |  | An updated control treatment. |
| `Hypothesis` | string | body | no | length 0..1024 | An updated hypothesis. |
| `AudienceRule` | string | body | no | length 1..16384 | An updated audience rule. |
| `AudienceDescription` | string | body | no | length 0..1024 | An updated audience description. |
| `LaunchCriteria` | string | body | no | length 0..1024 | Updated launch criteria. |

Response (`ExperimentDefinition`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The experiment definition ID. |
| `Name` | string | body | length 1..64 | The name of the experiment definition. |
| `Hypothesis` | string | body | length 0..1024 | The hypothesis that the experiment is designed to validate. |
| `Status` | [ExperimentDefinitionStatus](shapes-1.md#experimentdefinitionstatus) | body |  | The current status of the experiment definition. Valid values: `ACTIVE`, `IDLE`, `ARCHIVED`. |
| `ConfigurationProfileId` | string | body | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID associated with the experiment. |
| `EnvironmentId` | string | body | pattern `^[a-z0-9]{4,7}$` | The environment ID where the experiment runs. |
| `FlagKey` | string | body | pattern `^[a-z][a-zA-Z0-9_-]{1,64}$` | The key of the feature flag used by the experiment. |
| `AudienceRule` | string | body | length 1..16384 | The rule that defines which users are eligible to be assigned to treatments. |
| `AudienceDescription` | string | body | length 0..1024 | A description of the intended audience for the experiment. |
| `LaunchCriteria` | string | body | length 0..1024 | The conditions under which the winning treatment should be launched. |
| `Treatments` | list<[Treatment](shapes-1.md#treatment)> | body | length 1..5 | The list of treatments defined for the experiment. |
| `Control` | [Treatment](shapes-1.md#treatment) | body |  | The control treatment used as the baseline for comparison. |
| `CreatedAt` | timestamp | body |  | The date and time the experiment definition was created, in ISO 8601 format. |
| `UpdatedAt` | timestamp | body |  | The date and time the experiment definition was last updated, in ISO 8601 format. |
| `KmsKeyIdentifier` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the KMS key used to encrypt experiment data. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateExperimentDefinition`, lines 8583-8621 of the model file, verbatim): To update an experiment definition

```json
          {
            "title": "To update an experiment definition",
            "documentation": "The following UpdateExperimentDefinition example updates the hypothesis and audience rule of an experiment definition.",
            "input": {
              "ApplicationIdentifier": "339ohji",
              "ExperimentDefinitionIdentifier": "bsxyd7k",
              "Hypothesis": "Enabling the feature will increase conversion by 10%",
              "AudienceRule": "(eq $country \"US\")"
            },
            "output": {
              "ApplicationId": "339ohji",
              "AudienceRule": "(eq $country \"US\")",
              "ConfigurationProfileId": "ur8hx2f",
              "Control": {
                "FlagValue": {
                  "Enabled": false
                },
                "Key": "c",
                "Weight": 50.0
              },
              "CreatedAt": "2026-06-16T17:54:55.847Z",
              "EnvironmentId": "54j1r29",
              "FlagKey": "my-feature-flag",
              "Hypothesis": "Enabling the feature will increase conversion by 10%",
              "Id": "bsxyd7k",
              "Name": "Example-Experiment-Definition",
              "Status": "IDLE",
              "Treatments": [
                {
                  "FlagValue": {
                    "Enabled": true
                  },
                  "Key": "t1",
                  "Weight": 50.0
                }
              ],
              "UpdatedAt": "2026-06-16T18:04:33.632Z"
            }
          }
```

### `UpdateExperimentRun`

- Updates a running experiment. Use this operation to increase audience exposure, modify treatment assignment overrides, or update the description of an active experiment run. Audience exposure can only be increased, not decreased.
- HTTP: `PATCH /applications/{ApplicationIdentifier}/experimentdefinitions/{ExperimentDefinitionIdentifier}/experimentruns/{Run}/update` (success 200)
- CLI: `aws appconfig update-experiment-run`
- boto3: `update_experiment_run` (client `appconfig`)
- IAM actions: `appconfig:UpdateExperimentRun`

Request (`UpdateExperimentRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | uri | yes | length 1..2048 | The application ID or name. |
| `ExperimentDefinitionIdentifier` | string | uri | yes | length 1..2048 | The experiment definition ID or name. |
| `Run` | integer | uri | yes | range 1.. | The run number to update. |
| `Description` | string | body | no | length 0..1024 | An updated description for the experiment run. |
| `ExposurePercentage` | float | body | no | range 0.0..100.0 | The new exposure percentage. This value can only be increased from the current setting. |
| `TreatmentOverrides` | [TreatmentOverrides](shapes-1.md#treatmentoverrides) | body | no |  | The updated treatment assignment overrides that assign specific entity IDs to treatments, bypassing random assignment. |
| `DeploymentParameters` | [DeploymentParameters](shapes-1.md#deploymentparameters) | body | no |  | The updated deployment parameters for the experiment run. |

Response (`ExperimentRun`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `ExperimentDefinitionId` | string | body | pattern `^[a-z0-9]{4,7}$` | The experiment definition ID. |
| `Run` | integer | body | model default `0` | The experiment run number. |
| `Description` | string | body | length 0..1024 | A description of the experiment run. |
| `Status` | [ExperimentRunStatus](shapes-1.md#experimentrunstatus) | body |  | The current status of the experiment run. Valid values: `RUNNING`, `DONE`. |
| `ExposurePercentage` | float | body | range 0.0..100.0 | The percentage of the target audience exposed to treatments. |
| `TreatmentOverrides` | [TreatmentOverrides](shapes-1.md#treatmentoverrides) | body |  | Treatment assignment overrides that assign specific entity IDs to treatments. |
| `Result` | [ExperimentRunResult](shapes-1.md#experimentrunresult) | body |  | The result of the experiment run, including the executive summary and launch decision rationale. |
| `StartedAt` | timestamp | body |  | The date and time the experiment run started, in ISO 8601 format. |
| `UpdatedAt` | timestamp | body |  | The date and time the experiment run was last updated, in ISO 8601 format. |
| `EndedAt` | timestamp | body |  | The date and time the experiment run ended, in ISO 8601 format. |
| `ExperimentDefinitionSnapshot` | [ExperimentDefinitionSnapshot](shapes-1.md#experimentdefinitionsnapshot) | body |  | A snapshot of the experiment definition at the time the run was started. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateExperimentRun`, lines 8715-8758 of the model file, verbatim): To update an experiment run

```json
          {
            "title": "To update an experiment run",
            "documentation": "The following UpdateExperimentRun example increases the exposure percentage of a running experiment.",
            "input": {
              "ApplicationIdentifier": "339ohji",
              "ExperimentDefinitionIdentifier": "bsxyd7k",
              "Run": 1,
              "ExposurePercentage": 75.0
            },
            "output": {
              "ApplicationId": "339ohji",
              "ExperimentDefinitionId": "bsxyd7k",
              "ExperimentDefinitionSnapshot": {
                "ApplicationId": "339ohji",
                "AudienceRule": "(eq $country \"US\")",
                "ConfigurationProfileId": "ur8hx2f",
                "Control": {
                  "FlagValue": {
                    "Enabled": false
                  },
                  "Key": "c",
                  "Weight": 50.0
                },
                "EnvironmentId": "54j1r29",
                "FlagKey": "my-feature-flag",
                "Id": "bsxyd7k",
                "Name": "Example-Experiment-Definition",
                "Treatments": [
                  {
                    "FlagValue": {
                      "Enabled": true
                    },
                    "Key": "t1",
                    "Weight": 50.0
                  }
                ]
              },
              "ExposurePercentage": 75.0,
              "Run": 1,
              "StartedAt": "2026-06-16T17:57:10.046Z",
              "Status": "RUNNING",
              "UpdatedAt": "2026-06-16T18:01:24.769Z"
            }
          }
```

### `UpdateExtension`

- Updates an AppConfig extension. For more information about extensions, see [Extending workflows](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the AppConfig User Guide.
- HTTP: `PATCH /extensions/{ExtensionIdentifier}` (success 200)
- CLI: `aws appconfig update-extension`
- boto3: `update_extension` (client `appconfig`)
- IAM actions: `appconfig:UpdateExtension`, `iam:PassRole`

Request (`UpdateExtensionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExtensionIdentifier` | string | uri | yes | length 1..2048 | The name, the ID, or the Amazon Resource Name (ARN) of the extension. |
| `Description` | string | body | no | length 0..1024 | Information about the extension. |
| `Actions` | map<[ActionPoint](shapes-1.md#actionpoint), list<[Action](shapes-1.md#action)>> | body | no | length 1..5 | The actions defined in the extension. |
| `Parameters` | map<string, [Parameter](shapes-1.md#parameter)> | body | no | length 1..10 | One or more parameters for the actions called by the extension. |
| `VersionNumber` | integer | body | no |  | The extension version number. |

Response (`Extension`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The system-generated ID of the extension. |
| `Name` | string | body | length 1..64 | The extension name. |
| `VersionNumber` | integer | body | model default `0` | The extension version number. |
| `Arn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The system-generated Amazon Resource Name (ARN) for the extension. |
| `Description` | string | body | length 0..1024 | Information about the extension. |
| `Actions` | map<[ActionPoint](shapes-1.md#actionpoint), list<[Action](shapes-1.md#action)>> | body | length 1..5 | The actions defined in the extension. |
| `Parameters` | map<string, [Parameter](shapes-1.md#parameter)> | body | length 1..10 | The parameters accepted by the extension. You specify parameter values when you associate the extension to an AppConfig resource by using the `CreateExtensionAssociation` API action. For Lambda extension actions, these parameters are included in the Lambda request object. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateExtensionAssociation`

- Updates an association. For more information about extensions and associations, see [Extending workflows](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the AppConfig User Guide.
- HTTP: `PATCH /extensionassociations/{ExtensionAssociationId}` (success 200)
- CLI: `aws appconfig update-extension-association`
- boto3: `update_extension_association` (client `appconfig`)
- IAM actions: `appconfig:UpdateExtensionAssociation`

Request (`UpdateExtensionAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExtensionAssociationId` | string | uri | yes | pattern `^[a-z0-9]{4,7}$` | The system-generated ID for the association. |
| `Parameters` | map<string, string> | body | no | length 0..10 | The parameter names and values defined in the extension. |

Response (`ExtensionAssociation`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | length 1..2048 | The system-generated ID for the association. |
| `ExtensionArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The ARN of the extension defined in the association. |
| `ResourceArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The ARNs of applications, configuration profiles, or environments defined in the association. |
| `Arn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The system-generated Amazon Resource Name (ARN) for the extension. |
| `Parameters` | map<string, string> | body | length 0..10 | The parameter names and values defined in the association. |
| `ExtensionVersionNumber` | integer | body | model default `0` | The version number for the extension defined in the association. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ValidateConfiguration`

- Uses the validators in a configuration profile to validate a configuration.
- HTTP: `POST /applications/{ApplicationId}/configurationprofiles/{ConfigurationProfileId}/validators` (success 204)
- CLI: `aws appconfig validate-configuration`
- boto3: `validate_configuration` (client `appconfig`)
- IAM actions: `appconfig:ValidateConfiguration`

Request (`ValidateConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `ConfigurationProfileId` | string | uri | yes | length 1..128 | The configuration profile ID. |
| `ConfigurationVersion` | string | query `configuration_version` | yes | length 1..1024 | The version of the configuration to validate. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ValidateConfiguration`, lines 8976-8984 of the model file, verbatim): To validate a configuration

```json
          {
            "title": "To validate a configuration",
            "documentation": "The following validate-configuration example uses the validators in a configuration profile to validate a configuration.",
            "input": {
              "ApplicationId": "abc1234",
              "ConfigurationProfileId": "ur8hx2f",
              "ConfigurationVersion": "1"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfig/service/2019-10-09/appconfig-2019-10-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appconfig.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/appconfig/2019-10-09/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `UpdateAccountSettingsRequest.DeletionProtection` says "... has called either GetLatestConfiguration or for the configuration profile or from the environment ..."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the names, as links to the operation pages. The AWS AppConfig API Reference (UpdateAccountSettings) (https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_UpdateAccountSettings.html, retrieved 2026-12-17) states "Deletion protection prevents a user from deleting a configuration profile or an environment if AWS AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or GetConfiguration for the configuration profile or from the environment during the specified interval.". The table shows the corrected text "A parameter to configure deletion protection. Deletion protection prevents a user from deleting a configuration profile or an environment if AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for the configuration profile or from the environment during the specified interval. The default interval for `ProtectionPeriodInMinutes` is 60." instead of the model text.
- Corrected from the official docs: the model documentation of `AccountSettings.DeletionProtection` says "... has called either GetLatestConfiguration or for the configuration profile or from the environment ..."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the names, as links to the operation pages. The AWS AppConfig API Reference (GetAccountSettings) (https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetAccountSettings.html, retrieved 2026-12-17) states "Deletion protection prevents a user from deleting a configuration profile or an environment if AWS AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or GetConfiguration for the configuration profile or from the environment during the specified interval.". The table shows the corrected text "A parameter to configure deletion protection. Deletion protection prevents a user from deleting a configuration profile or an environment if AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for the configuration profile or from the environment during the specified interval. The default interval for `ProtectionPeriodInMinutes` is 60." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/appconfig/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
