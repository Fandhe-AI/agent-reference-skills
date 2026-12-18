---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticsearch-service/service/2015-01-01/elasticsearch-service-2015-01-01.json
---

# Amazon Elasticsearch Service data types (elasticsearch-service) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `elasticsearch-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticsearch-service/service/2015-01-01/elasticsearch-service-2015-01-01.json#L2035-L2045 (shape `AutoTuneDetails`, lines 2035-2045 of the model file, verbatim):

```json
    "com.amazonaws.elasticsearchservice#AutoTuneDetails": {
      "type": "structure",
      "members": {
        "ScheduledAutoTuneDetails": {
          "target": "com.amazonaws.elasticsearchservice#ScheduledAutoTuneDetails"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Specifies details of the Auto-Tune action. See the <a href=\"https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html\" target=\"_blank\">Developer Guide</a> for more information. </p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- An error occurred because user does not have permissions to access the resource. Returns HTTP status code 403.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### AccessPoliciesStatus

- Kind: structure
- The configured access rules for the domain's document and search endpoints, and the current status of those rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | string | yes |  | The access policy configured for the Elasticsearch domain. Access policies may be resource-based, IP-based, or IAM-based. See [Configuring Access Policies](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-access-policies)for more information. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | The status of the access policy for the Elasticsearch domain. See `OptionStatus` for the status information that's included. |

### AdditionalLimit

- Kind: structure
- List of limits that are specific to a given InstanceType and for each of it's `InstanceRole` .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitName` | string | no |  | Name of Additional Limit is specific to a given InstanceType and for each of it's `InstanceRole` etc.<br>Attributes and their details:<br>- MaximumNumberOfDataNodesSupported<br>This attribute will be present in Master node only to specify how much data nodes upto which given `ESPartitionInstanceType` can support as master node.<br>- MaximumNumberOfDataNodesWithoutMasterNode<br>This attribute will be present in Data node only to specify how much data nodes of given `ESPartitionInstanceType` upto which you don't need any master nodes to govern them. |
| `LimitValues` | list<string> | no |  | Value for given `AdditionalLimit$LimitName` . |

### AdvancedOptionsStatus

- Kind: structure
- Status of the advanced options for the specified Elasticsearch domain. Currently, the following advanced options are available:<br>- Option to allow references to indices in an HTTP request body. Must be `false` when configuring access to individual sub-resources. By default, the value is `true`. See [Configuration Advanced Options](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-advanced-options) for more information.<br>- Option to specify the percentage of heap space that is allocated to field data. By default, this setting is unbounded.<br>For more information, see [Configuring Advanced Options](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-advanced-options).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | map<string, string> | yes |  | Specifies the status of advanced options for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Specifies the status of `OptionStatus` for advanced options for the specified Elasticsearch domain. |

### AdvancedSecurityOptions

- Kind: structure
- Specifies the advanced security configuration: whether advanced security is enabled, whether the internal database option is enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True if advanced security is enabled. |
| `InternalUserDatabaseEnabled` | boolean | no |  | True if the internal user database is enabled. |
| `SAMLOptions` | [SAMLOptionsOutput](shapes-1.md#samloptionsoutput) | no |  | Describes the SAML application configured for a domain. |
| `AnonymousAuthDisableDate` | timestamp | no |  | Specifies the Anonymous Auth Disable Date when Anonymous Auth is enabled. |
| `AnonymousAuthEnabled` | boolean | no |  | True if Anonymous auth is enabled. Anonymous auth can be enabled only when AdvancedSecurity is enabled on existing domains. |

### AdvancedSecurityOptionsInput

- Kind: structure
- Specifies the advanced security configuration: whether advanced security is enabled, whether the internal database option is enabled, master username and password (if internal database is enabled), and master user ARN (if IAM is enabled).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True if advanced security is enabled. |
| `InternalUserDatabaseEnabled` | boolean | no |  | True if the internal user database is enabled. |
| `MasterUserOptions` | [MasterUserOptions](shapes-1.md#masteruseroptions) | no |  | Credentials for the master user: username and password, ARN, or both. |
| `SAMLOptions` | [SAMLOptionsInput](shapes-1.md#samloptionsinput) | no |  | Specifies the SAML application configuration for the domain. |
| `AnonymousAuthEnabled` | boolean | no |  | True if Anonymous auth is enabled. Anonymous auth can be enabled only when AdvancedSecurity is enabled on existing domains. |

### AdvancedSecurityOptionsStatus

- Kind: structure
- Specifies the status of advanced security options for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [AdvancedSecurityOptions](shapes-1.md#advancedsecurityoptions) | yes |  | Specifies advanced security options for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Status of the advanced security options for the specified Elasticsearch domain. |

### AuthorizedPrincipal

- Kind: structure
- Information about an account or service that has access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | no |  | The type of principal. |
| `Principal` | string | no |  | The IAM principal that is allowed access to the domain. |

### AutoTune

- Kind: structure
- Specifies Auto-Tune type and Auto-Tune action details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoTuneType` | [AutoTuneType](shapes-1.md#autotunetype) | no |  | Specifies Auto-Tune type. Valid value is SCHEDULED_ACTION. |
| `AutoTuneDetails` | [AutoTuneDetails](shapes-1.md#autotunedetails) | no |  | Specifies details of the Auto-Tune action. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information. |

### AutoTuneDesiredState

- Kind: enum
- Specifies the Auto-Tune desired state. Valid values are ENABLED, DISABLED.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AutoTuneDetails

- Kind: structure
- Specifies details of the Auto-Tune action. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledAutoTuneDetails` | [ScheduledAutoTuneDetails](shapes-1.md#scheduledautotunedetails) | no |  |  |

### AutoTuneMaintenanceSchedule

- Kind: structure
- Specifies Auto-Tune maitenance schedule. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartAt` | timestamp | no |  | Specifies timestamp at which Auto-Tune maintenance schedule start. |
| `Duration` | [Duration](shapes-1.md#duration) | no |  | Specifies maintenance schedule duration: duration value and duration unit. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information. |
| `CronExpressionForRecurrence` | string | no |  | Specifies cron expression for a recurring maintenance schedule. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information. |

### AutoTuneOptions

- Kind: structure
- Specifies the Auto-Tune options: the Auto-Tune desired state for the domain, rollback state when disabling Auto-Tune options and list of maintenance schedules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DesiredState` | [AutoTuneDesiredState](shapes-1.md#autotunedesiredstate) | no |  | Specifies the Auto-Tune desired state. Valid values are ENABLED, DISABLED. |
| `RollbackOnDisable` | [RollbackOnDisable](shapes-1.md#rollbackondisable) | no |  | Specifies the rollback state while disabling Auto-Tune for the domain. Valid values are NO_ROLLBACK, DEFAULT_ROLLBACK. |
| `MaintenanceSchedules` | list<[AutoTuneMaintenanceSchedule](shapes-1.md#autotunemaintenanceschedule)> | no | length 0..100 | Specifies list of maitenance schedules. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information. |

### AutoTuneOptionsInput

- Kind: structure
- Specifies the Auto-Tune options: the Auto-Tune desired state for the domain and list of maintenance schedules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DesiredState` | [AutoTuneDesiredState](shapes-1.md#autotunedesiredstate) | no |  | Specifies the Auto-Tune desired state. Valid values are ENABLED, DISABLED. |
| `MaintenanceSchedules` | list<[AutoTuneMaintenanceSchedule](shapes-1.md#autotunemaintenanceschedule)> | no | length 0..100 | Specifies list of maitenance schedules. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information. |

### AutoTuneOptionsOutput

- Kind: structure
- Specifies the Auto-Tune options: the Auto-Tune desired state for the domain and list of maintenance schedules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [AutoTuneState](shapes-1.md#autotunestate) | no |  | Specifies the `AutoTuneState` for the Elasticsearch domain. |
| `ErrorMessage` | string | no |  | Specifies the error message while enabling or disabling the Auto-Tune. |

### AutoTuneOptionsStatus

- Kind: structure
- Specifies the status of Auto-Tune options for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [AutoTuneOptions](shapes-1.md#autotuneoptions) | no |  | Specifies Auto-Tune options for the specified Elasticsearch domain. |
| `Status` | [AutoTuneStatus](shapes-1.md#autotunestatus) | no |  | Specifies Status of the Auto-Tune options for the specified Elasticsearch domain. |

### AutoTuneState

- Kind: enum
- Specifies the Auto-Tune state for the Elasticsearch domain. For valid states see the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html).

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `ENABLE_IN_PROGRESS` |  |
| `DISABLE_IN_PROGRESS` |  |
| `DISABLED_AND_ROLLBACK_SCHEDULED` |  |
| `DISABLED_AND_ROLLBACK_IN_PROGRESS` |  |
| `DISABLED_AND_ROLLBACK_COMPLETE` |  |
| `DISABLED_AND_ROLLBACK_ERROR` |  |
| `ERROR` |  |

### AutoTuneStatus

- Kind: structure
- Provides the current status of the Auto-Tune options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDate` | timestamp | yes |  | Timestamp which tells Auto-Tune options creation date . |
| `UpdateDate` | timestamp | yes |  | Timestamp which tells Auto-Tune options last updated time. |
| `UpdateVersion` | integer | no | range 0..; model default `0` | Specifies the Auto-Tune options latest version. |
| `State` | [AutoTuneState](shapes-1.md#autotunestate) | yes |  | Specifies the `AutoTuneState` for the Elasticsearch domain. |
| `ErrorMessage` | string | no |  | Specifies the error message while enabling or disabling the Auto-Tune options. |
| `PendingDeletion` | boolean | no |  | Indicates whether the Elasticsearch domain is being deleted. |

### AutoTuneType

- Kind: enum
- Specifies Auto-Tune type. Valid value is SCHEDULED_ACTION.

| Value | Description |
|---|---|
| `SCHEDULED_ACTION` |  |

### AutomatedSnapshotPauseOptions

- Kind: structure
- Specifies the automated snapshot pause options for the domain. These options allow you to temporarily pause automated snapshots for a specified time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether automated snapshot pause is enabled for the domain. |
| `StartTime` | timestamp | no |  | The timestamp at which the automated snapshot pause begins. |
| `EndTime` | timestamp | no |  | The timestamp at which the automated snapshot pause ends. |
| `State` | [PauseState](shapes-1.md#pausestate) | no |  | The current state of the automated snapshot pause. Valid values are `Active`, `Completed`, `Scheduled`, and `Disabled`. |

### AutomatedSnapshotPauseOptionsStatus

- Kind: structure
- The status of automated snapshot pause options for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [AutomatedSnapshotPauseOptions](shapes-1.md#automatedsnapshotpauseoptions) | yes |  | Automated snapshot pause options for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | The current status of the automated snapshot pause options for the specified Elasticsearch domain. |

### AutomatedSnapshotPauseRequestOptions

- Kind: structure
- Specifies the automated snapshot pause request options for the domain.<br>Important:<br>Suspending snapshots reduces data protection. You cannot restore your domain to points in time when snapshots are suspended. Use this feature only for short-term operational needs such as migrations or maintenance windows.<br>Maximum suspension duration: 3 days.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether to enable or disable automated snapshot pause for the domain. |
| `StartTime` | timestamp | no |  | The timestamp at which the automated snapshot pause should begin. |
| `EndTime` | timestamp | no |  | The timestamp at which the automated snapshot pause should end. The maximum allowed duration between `StartTime` and `EndTime` is 3 days. |

### BaseException

- Kind: structure (error, client)
- An error occurred while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### CancelledChangeProperty

- Kind: structure
- A property change that was cancelled for an Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyName` | string | no |  | The name of the property whose change was cancelled. |
| `CancelledValue` | string | no |  | The pending value of the property that was cancelled. This would have been the eventual value of the property if the chance had not been cancelled. |
| `ActiveValue` | string | no |  | The current value of the property, after the change was cancelled. |

### CatalogConfiguration

- Kind: union
- The catalog that a domain publishes to. Specify exactly one catalog type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceManagedS3Tables` | [ServiceManagedS3TablesCatalog](shapes-1.md#servicemanageds3tablescatalog) | no |  | An Amazon S3 Tables catalog that the service creates and manages for the domain. |

### CatalogOptions

- Kind: structure
- Specifies the configuration for integrating the domain with a data catalog, so that the domain can publish its data as tables. The only supported catalog is an Amazon S3 Tables catalog that the service creates and manages for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether the domain publishes data to the catalog. Accepted values true or false |
| `Catalog` | [CatalogConfiguration](shapes-1.md#catalogconfiguration) | no |  | The catalog that the domain publishes to. |

### CatalogOptionsStatus

- Kind: structure
- The configured catalog options for the domain and their current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [CatalogOptions](shapes-1.md#catalogoptions) | no |  | The catalog options configured for the domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | no |  | The status of the catalog options for the domain. |

### ChangeProgressDetails

- Kind: structure
- Specifies change details of the domain configuration change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeId` | string | no | pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique change identifier associated with a specific domain configuration change. |
| `Message` | string | no | length 0..1024 | Contains an optional message associated with the domain configuration change. |
| `ConfigChangeStatus` | [ConfigChangeStatus](shapes-1.md#configchangestatus) | no |  | The current status of the configuration change. |
| `StartTime` | timestamp | no |  | The time that the configuration change was initiated, in Universal Coordinated Time (UTC). |
| `LastUpdatedTime` | timestamp | no |  | The last time that the configuration change was updated. |
| `InitiatedBy` | [InitiatedBy](shapes-1.md#initiatedby) | no |  | The IAM principal who initiated the configuration change. |

### ChangeProgressStage

- Kind: structure
- A progress stage details of a specific domain configuration change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64 | The name of the specific progress stage. |
| `Status` | string | no | length 1..256 | The overall status of a specific progress stage. |
| `Description` | string | no |  | The description of the progress stage. |
| `LastUpdated` | timestamp | no |  | The last updated timestamp of the progress stage. |

### ClonedBlueGreenOptions

- Kind: structure
- Options for a cloned blue/green upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionOptions` | [RetentionOptions](shapes-1.md#retentionoptions) | no |  | How long to keep the cluster that you cut over from after cutover completes. When you start the upgrade, only `RetentionInHours` is accepted. |

### ClonedBlueGreenScheduledAction

- Kind: structure
- An action that the service takes automatically at a scheduled time during a cloned blue/green upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ClonedBlueGreenScheduledActionType](shapes-1.md#clonedbluegreenscheduledactiontype) | no |  | The action that the service takes. |
| `ScheduledTime` | timestamp | no |  | The time at which the service takes the action. |

### ClonedBlueGreenScheduledActionType

- Kind: enum
- `AutomaticCutoverToPrimaryCluster` cuts the domain back over to the primary cluster if you haven't cut over by the scheduled time. `DeletePrimaryCluster` deletes the primary cluster when the retention period ends.

| Value | Description |
|---|---|
| `AutomaticCutoverToPrimaryCluster` |  |
| `DeletePrimaryCluster` |  |

### CognitoOptions

- Kind: structure
- Options to specify the Cognito user and identity pools for Kibana authentication. For more information, see [Amazon Cognito Authentication for Kibana](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-cognito-auth.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Specifies the option to enable Cognito for Kibana authentication. |
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | Specifies the Cognito user pool ID for Kibana authentication. |
| `IdentityPoolId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | Specifies the Cognito identity pool ID for Kibana authentication. |
| `RoleArn` | string | no | length 20..2048 | Specifies the role ARN that provides Elasticsearch permissions for accessing Cognito resources. |

### CognitoOptionsStatus

- Kind: structure
- Status of the Cognito options for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [CognitoOptions](shapes-1.md#cognitooptions) | yes |  | Specifies the Cognito options for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Specifies the status of the Cognito options for the specified Elasticsearch domain. |

### ColdStorageOptions

- Kind: structure
- Specifies the configuration for cold storage options such as enabled

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Enable cold storage option. Accepted values true or false |

### CompatibleVersionsMap

- Kind: structure
- A map from an `ElasticsearchVersion` to a list of compatible `ElasticsearchVersion` s to which the domain can be upgraded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceVersion` | string | no | pattern `^[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$\|^OS_[0-9]{1,2}\.[0-9]{1,2}$` | The current version of Elasticsearch on which a domain is. |
| `TargetVersions` | list<string> | no |  |  |

### ConfigChangeStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Initializing` |  |
| `Validating` |  |
| `ValidationFailed` |  |
| `ApplyingChanges` |  |
| `Completed` |  |
| `PendingUserInput` |  |
| `Cancelled` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- An error occurred because the client attempts to remove a resource that is currently in use. Returns HTTP status code 409.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### CutoverOptions

- Kind: structure
- The cutover target and status for a cloned blue/green upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | [CutoverTarget](shapes-1.md#cutovertarget) | yes |  | The cluster that the domain is cutting over to. |
| `Status` | [CutoverStatus](shapes-1.md#cutoverstatus) | yes |  | The status of the cutover. |

### CutoverRequestOptions

- Kind: structure
- The cutover to perform for a cloned blue/green upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | [CutoverTarget](shapes-1.md#cutovertarget) | yes |  | The cluster to cut over to. `ClonedCluster` makes the cloned cluster serve the domain. `PrimaryCluster` keeps the primary cluster and ends the upgrade. |

### CutoverStatus

- Kind: enum
- The status of a cutover.

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |

### CutoverTarget

- Kind: enum
- The cluster to cut over to in a cloned blue/green upgrade.

| Value | Description |
|---|---|
| `ClonedCluster` |  |
| `PrimaryCluster` |  |

### DeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_UPDATE` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `NOT_ELIGIBLE` |  |
| `ELIGIBLE` |  |

### DeploymentStrategy

- Kind: enum
- Specifies the deployment strategy for the domain. Valid values are `Default` and `CapacityOptimized`.

| Value | Description |
|---|---|
| `Default` |  |
| `CapacityOptimized` |  |

### DeploymentStrategyOptions

- Kind: structure
- Specifies the deployment strategy options for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentStrategy` | [DeploymentStrategy](shapes-1.md#deploymentstrategy) | yes |  | Specifies the deployment strategy for the domain. Valid values are `Default` and `CapacityOptimized`. |

### DeploymentStrategyOptionsStatus

- Kind: structure
- Specifies the status of deployment strategy options for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [DeploymentStrategyOptions](shapes-1.md#deploymentstrategyoptions) | yes |  | Specifies deployment strategy options for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Specifies the status of the deployment strategy options for the specified Elasticsearch domain. |

### DeploymentStrategyOverride

- Kind: enum
- The deployment strategy override for an operation. The only valid value is `ClonedBlueGreen`.

| Value | Description |
|---|---|
| `ClonedBlueGreen` |  |

### DeploymentStrategyOverrideOptions

- Kind: structure
- Overrides the deployment strategy for a single operation, such as a version upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentStrategy` | [DeploymentStrategyOverride](shapes-1.md#deploymentstrategyoverride) | yes |  | The deployment strategy to use for this operation. The only valid value is `ClonedBlueGreen`, which creates a cloned cluster on the target version next to the primary cluster so that you can validate it and shift traffic to it before you cut over. |
| `ClonedBlueGreenOptions` | [ClonedBlueGreenOptions](shapes-1.md#clonedbluegreenoptions) | no |  | Options that apply when `DeploymentStrategy` is `ClonedBlueGreen`. |

### DescribePackagesFilter

- Kind: structure
- Filter to apply in `DescribePackage` response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [DescribePackagesFilterName](shapes-1.md#describepackagesfiltername) | no |  | Any field from `PackageDetails`. |
| `Value` | list<string> | no | length 1.. | A non-empty list of values for the specified field. |

### DescribePackagesFilterName

- Kind: enum

| Value | Description |
|---|---|
| `PackageID` |  |
| `PackageName` |  |
| `PackageStatus` |  |

### DisabledOperationException

- Kind: structure (error, client, HTTP 409)
- An error occured because the client wanted to access a not supported operation. Gives http status code of 409.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### DomainEndpointOptions

- Kind: structure
- Options to configure endpoint for the Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnforceHTTPS` | boolean | no |  | Specify if only HTTPS endpoint should be enabled for the Elasticsearch domain. |
| `TLSSecurityPolicy` | [TLSSecurityPolicy](shapes-1.md#tlssecuritypolicy) | no |  | Specify the TLS security policy that needs to be applied to the HTTPS endpoint of Elasticsearch domain.<br>It can be one of the following values:<br>- Policy-Min-TLS-1-0-2019-07: TLS security policy that supports TLS version 1.0 to TLS version 1.2<br>- Policy-Min-TLS-1-2-2019-07: TLS security policy that supports only TLS version 1.2<br>- Policy-Min-TLS-1-2-PFS-2023-10: TLS security policy that supports TLS version 1.2 to TLS version 1.3 with perfect forward secrecy cipher suites<br>- Policy-Min-TLS-1-2-RFC9151-FIPS-2024-08: TLS security policy that supports TLS version 1.3 with FIPS |
| `CustomEndpointEnabled` | boolean | no |  | Specify if custom endpoint should be enabled for the Elasticsearch domain. |
| `CustomEndpoint` | string | no | length 1..255; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | Specify the fully qualified domain for your custom endpoint. |
| `CustomEndpointCertificateArn` | string | no |  | Specify ACM certificate ARN for your custom endpoint. |

### DomainEndpointOptionsStatus

- Kind: structure
- The configured endpoint options for the domain and their current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [DomainEndpointOptions](shapes-1.md#domainendpointoptions) | yes |  | Options to configure endpoint for the Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | The status of the endpoint options for the Elasticsearch domain. See `OptionStatus` for the status information that's included. |

### DomainEngineMode

- Kind: enum
- The engine mode for the domain. Valid values are `GENERAL` (the standard Elasticsearch/OpenSearch engine) and `OPTIMIZED` (the cost- and performance-optimized engine for observability and log-analytics workloads). If you don't specify an engine mode, `GENERAL` is used. `OPTIMIZED` requires OpenSearch 3.5 or later, OpenSearch Optimized instance types (OR1, OR2, OM2, or OI2) for the data tier, and encryption at rest, and is available only for the `OBSERVABILITY` and `MIXED` use cases. The engine mode can't be changed after the domain is created.

| Value | Description |
|---|---|
| `GENERAL` |  |
| `OPTIMIZED` |  |

### DomainInfo

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Specifies the `DomainName`. |
| `EngineType` | [EngineType](shapes-1.md#enginetype) | no |  | Specifies the `EngineType` of the domain. |

### DomainInformation

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no | length 12..12 |  |
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `Region` | string | no |  |  |

### DomainPackageDetails

- Kind: structure
- Information on a package that is associated with a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageID` | string | no |  | Internal ID of the package. |
| `PackageName` | string | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | User specified name of the package. |
| `PackageType` | [PackageType](shapes-1.md#packagetype) | no |  | Currently supports only TXT-DICTIONARY. |
| `LastUpdated` | timestamp | no |  | Timestamp of the most-recent update to the association status. |
| `DomainName` | string | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the domain you've associated a package with. |
| `DomainPackageStatus` | [DomainPackageStatus](shapes-1.md#domainpackagestatus) | no |  | State of the association. Values are ASSOCIATING/ASSOCIATION_FAILED/ACTIVE/DISSOCIATING/DISSOCIATION_FAILED. |
| `PackageVersion` | string | no |  |  |
| `ReferencePath` | string | no |  | The relative path on Amazon ES nodes, which can be used as synonym_path when the package is synonym file. |
| `ErrorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  | Additional information if the package is in an error state. Null otherwise. |

### DomainPackageStatus

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATING` |  |
| `ASSOCIATION_FAILED` |  |
| `ACTIVE` |  |
| `DISSOCIATING` |  |
| `DISSOCIATION_FAILED` |  |

### DomainProcessingStatusType

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Active` |  |
| `Modifying` |  |
| `UpgradingEngineVersion` |  |
| `UpdatingServiceSoftware` |  |
| `Isolated` |  |
| `Deleting` |  |

### DomainUseCase

- Kind: enum
- The primary use case for the domain, which determines the default configuration and the engine modes that are available. Valid values are `SEARCH` (full-text search, e-commerce, content discovery, and hybrid and semantic search), `VECTOR` (k-NN and semantic search, and retrieval-augmented generation), `OBSERVABILITY` (logs, metrics, traces, and dashboards), and `MIXED` (a combination of search and analytics). If you don't specify a use case, `MIXED` is used.

| Value | Description |
|---|---|
| `SEARCH` |  |
| `VECTOR` |  |
| `OBSERVABILITY` |  |
| `MIXED` |  |

### DryRunResults

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentType` | string | no | length 2..128 | Specifies the deployment mechanism through which the update shall be applied on the domain. Possible responses are `Blue/Green` (The update will require a blue/green deployment.) `DynamicUpdate` (The update can be applied in-place without a Blue/Green deployment required.) `Undetermined` (The domain is undergoing an update which needs to complete before the deployment type can be predicted.) `None` (The configuration change matches the current configuration and will not result in any update.) |
| `Message` | string | no | length 0..1024 | Contains an optional message associated with the DryRunResults. |

### Duration

- Kind: structure
- Specifies maintenance schedule duration: duration value and duration unit. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | long | no | range 1..24 | Integer to specify the value of a maintenance schedule duration. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information. |
| `Unit` | [TimeUnit](shapes-1.md#timeunit) | no |  | Specifies the unit of a maintenance schedule duration. Valid value is HOURS. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information. |

### ESPartitionInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `m3.medium.elasticsearch` |  |
| `m3.large.elasticsearch` |  |
| `m3.xlarge.elasticsearch` |  |
| `m3.2xlarge.elasticsearch` |  |
| `m4.large.elasticsearch` |  |
| `m4.xlarge.elasticsearch` |  |
| `m4.2xlarge.elasticsearch` |  |
| `m4.4xlarge.elasticsearch` |  |
| `m4.10xlarge.elasticsearch` |  |
| `m5.large.elasticsearch` |  |
| `m5.xlarge.elasticsearch` |  |
| `m5.2xlarge.elasticsearch` |  |
| `m5.4xlarge.elasticsearch` |  |
| `m5.12xlarge.elasticsearch` |  |
| `r5.large.elasticsearch` |  |
| `r5.xlarge.elasticsearch` |  |
| `r5.2xlarge.elasticsearch` |  |
| `r5.4xlarge.elasticsearch` |  |
| `r5.12xlarge.elasticsearch` |  |
| `c5.large.elasticsearch` |  |
| `c5.xlarge.elasticsearch` |  |
| `c5.2xlarge.elasticsearch` |  |
| `c5.4xlarge.elasticsearch` |  |
| `c5.9xlarge.elasticsearch` |  |
| `c5.18xlarge.elasticsearch` |  |
| `ultrawarm1.medium.elasticsearch` |  |
| `ultrawarm1.large.elasticsearch` |  |
| `t2.micro.elasticsearch` |  |
| `t2.small.elasticsearch` |  |
| `t2.medium.elasticsearch` |  |
| `r3.large.elasticsearch` |  |
| `r3.xlarge.elasticsearch` |  |
| `r3.2xlarge.elasticsearch` |  |
| `r3.4xlarge.elasticsearch` |  |
| `r3.8xlarge.elasticsearch` |  |
| `i2.xlarge.elasticsearch` |  |
| `i2.2xlarge.elasticsearch` |  |
| `d2.xlarge.elasticsearch` |  |
| `d2.2xlarge.elasticsearch` |  |
| `d2.4xlarge.elasticsearch` |  |
| `d2.8xlarge.elasticsearch` |  |
| `c4.large.elasticsearch` |  |
| `c4.xlarge.elasticsearch` |  |
| `c4.2xlarge.elasticsearch` |  |
| `c4.4xlarge.elasticsearch` |  |
| `c4.8xlarge.elasticsearch` |  |
| `r4.large.elasticsearch` |  |
| `r4.xlarge.elasticsearch` |  |
| `r4.2xlarge.elasticsearch` |  |
| `r4.4xlarge.elasticsearch` |  |
| `r4.8xlarge.elasticsearch` |  |
| `r4.16xlarge.elasticsearch` |  |
| `i3.large.elasticsearch` |  |
| `i3.xlarge.elasticsearch` |  |
| `i3.2xlarge.elasticsearch` |  |
| `i3.4xlarge.elasticsearch` |  |
| `i3.8xlarge.elasticsearch` |  |
| `i3.16xlarge.elasticsearch` |  |

### ESWarmPartitionInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ultrawarm1.medium.elasticsearch` |  |
| `ultrawarm1.large.elasticsearch` |  |

### ElasticsearchVersionStatus

- Kind: structure
- Status of the Elasticsearch version options for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | string | yes | pattern `^[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$\|^OS_[0-9]{1,2}\.[0-9]{1,2}$` | Specifies the Elasticsearch version for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Specifies the status of the Elasticsearch version options for the specified Elasticsearch domain. |

### EncryptionAtRestOptions

- Kind: structure
- Specifies the Encryption At Rest Options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Specifies the option to enable Encryption At Rest. |
| `KmsKeyId` | string | no | length 1..500 | Specifies the KMS Key ID for Encryption At Rest options. |

### EncryptionAtRestOptionsStatus

- Kind: structure
- Status of the Encryption At Rest options for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | yes |  | Specifies the Encryption At Rest options for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Specifies the status of the Encryption At Rest options for the specified Elasticsearch domain. |

### EngineModeStatus

- Kind: structure
- The status of the engine mode for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [DomainEngineMode](shapes-1.md#domainenginemode) | yes |  | The engine mode configured for the domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | The current status of the engine mode for the domain. |

### EngineType

- Kind: enum

| Value | Description |
|---|---|
| `OpenSearch` |  |
| `Elasticsearch` |  |

### ErrorDetails

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorType` | string | no |  |  |
| `ErrorMessage` | string | no |  |  |

### Filter

- Kind: structure
- A filter used to limit results when describing inbound or outbound cross-cluster search connections. Multiple values can be specified per filter. A cross-cluster search connection must match at least one of the specified values for it to be returned from an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1.. | Specifies the name of the filter. |
| `Values` | list<string> | no | length 1.. | Contains one or more values for the filter. |

### InboundCrossClusterSearchConnection

- Kind: structure
- Specifies details of an inbound connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDomainInfo` | [DomainInformation](shapes-1.md#domaininformation) | no |  | Specifies the `DomainInformation` for the source Elasticsearch domain. |
| `DestinationDomainInfo` | [DomainInformation](shapes-1.md#domaininformation) | no |  | Specifies the `DomainInformation` for the destination Elasticsearch domain. |
| `CrossClusterSearchConnectionId` | string | no |  | Specifies the connection id for the inbound cross-cluster search connection. |
| `ConnectionStatus` | [InboundCrossClusterSearchConnectionStatus](shapes-1.md#inboundcrossclustersearchconnectionstatus) | no |  | Specifies the `InboundCrossClusterSearchConnectionStatus` for the outbound connection. |

### InboundCrossClusterSearchConnectionStatus

- Kind: structure
- Specifies the coonection status of an inbound cross-cluster search connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | [InboundCrossClusterSearchConnectionStatusCode](shapes-1.md#inboundcrossclustersearchconnectionstatuscode) | no |  | The state code for inbound connection. This can be one of the following:<br>- PENDING_ACCEPTANCE: Inbound connection is not yet accepted by destination domain owner.<br>- APPROVED: Inbound connection is pending acceptance by destination domain owner.<br>- REJECTING: Inbound connection rejection is in process.<br>- REJECTED: Inbound connection is rejected.<br>- DELETING: Inbound connection deletion is in progress.<br>- DELETED: Inbound connection is deleted and cannot be used further. |
| `Message` | string | no |  | Specifies verbose information for the inbound connection status. |

### InboundCrossClusterSearchConnectionStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_ACCEPTANCE` |  |
| `APPROVED` |  |
| `REJECTING` |  |
| `REJECTED` |  |
| `DELETING` |  |
| `DELETED` |  |

### InitiatedBy

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER` |  |
| `SERVICE` |  |

### InstanceCountLimits

- Kind: structure
- InstanceCountLimits represents the limits on number of instances that be created in Amazon Elasticsearch for given InstanceType.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumInstanceCount` | integer | no | model default `0` |  |
| `MaximumInstanceCount` | integer | no | model default `0` |  |

### InstanceLimits

- Kind: structure
- InstanceLimits represents the list of instance related attributes that are available for given InstanceType.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCountLimits` | [InstanceCountLimits](shapes-1.md#instancecountlimits) | no |  |  |

### InternalException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### InvalidPaginationTokenException

- Kind: structure (error, client, HTTP 400)
- The request processing has failed because of invalid pagination token provided by customer. Returns an HTTP status code of 400.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### InvalidTypeException

- Kind: structure (error, client, HTTP 409)
- An exception for trying to create or access sub-resource that is either invalid or not supported. Gives http status code of 409.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### LimitExceededException

- Kind: structure (error, client, HTTP 409)
- An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### Limits

- Kind: structure
- Limits for given InstanceType and for each of it's role.<br>Limits contains following `StorageTypes,` `InstanceLimits` and `AdditionalLimits`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageTypes` | list<[StorageType](shapes-1.md#storagetype)> | no |  | StorageType represents the list of storage related types and attributes that are available for given InstanceType. |
| `InstanceLimits` | [InstanceLimits](shapes-1.md#instancelimits) | no |  |  |
| `AdditionalLimits` | list<[AdditionalLimit](shapes-1.md#additionallimit)> | no |  | List of additional limits that are specific to a given InstanceType and for each of it's `InstanceRole` . |

### LogPublishingOption

- Kind: structure
- Log Publishing option that is set for given domain.<br>Attributes and their details:<br>- CloudWatchLogsLogGroupArn: ARN of the Cloudwatch log group to which log needs to be published.<br>- Enabled: Whether the log publishing for given log type is enabled or not

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsLogGroupArn` | string | no |  |  |
| `Enabled` | boolean | no |  | Specifies whether given log publishing option is enabled or not. |

### LogPublishingOptionsStatus

- Kind: structure
- The configured log publishing options for the domain and their current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | map<[LogType](shapes-1.md#logtype), [LogPublishingOption](shapes-1.md#logpublishingoption)> | no |  | The log publishing options configured for the Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | no |  | The status of the log publishing options for the Elasticsearch domain. See `OptionStatus` for the status information that's included. |

### LogType

- Kind: enum
- Type of Log File, it can be one of the following:<br>- INDEX_SLOW_LOGS: Index slow logs contain insert requests that took more time than configured index query log threshold to execute.<br>- SEARCH_SLOW_LOGS: Search slow logs contain search queries that took more time than configured search query log threshold to execute.<br>- ES_APPLICATION_LOGS: Elasticsearch application logs contain information about errors and warnings raised during the operation of the service and can be useful for troubleshooting.<br>- AUDIT_LOGS: Audit logs contain records of user requests for access from the domain.

| Value | Description |
|---|---|
| `INDEX_SLOW_LOGS` |  |
| `SEARCH_SLOW_LOGS` |  |
| `ES_APPLICATION_LOGS` |  |
| `AUDIT_LOGS` |  |

### MasterUserOptions

- Kind: structure
- Credentials for the master user: username and password, ARN, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MasterUserARN` | string | no |  | ARN for the master user (if IAM is enabled). |
| `MasterUserName` | string | no | length 1..; sensitive | The master user's username, which is stored in the Amazon Elasticsearch Service domain's internal database. |
| `MasterUserPassword` | string | no | length 8..; sensitive | The master user's password, which is stored in the Amazon Elasticsearch Service domain's internal database. |

### ModifyingProperties

- Kind: structure
- Information about the domain properties that are currently being modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the property that is currently being modified. |
| `ActiveValue` | string | no |  | The current value of the domain property that is being modified. |
| `PendingValue` | string | no |  | The value that the property that is currently being modified will eventually have. |
| `ValueType` | [PropertyValueType](shapes-1.md#propertyvaluetype) | no |  | The type of value that is currently being modified. Properties can have two types:<br>- PLAIN_TEXT: Contain direct values such as "1", "True", or "c5.large.search".<br>- STRINGIFIED_JSON: Contain content in JSON format, such as {"Enabled":"True"}". |

### NodeToNodeEncryptionOptions

- Kind: structure
- Specifies the node-to-node encryption options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Specify true to enable node-to-node encryption. |

### NodeToNodeEncryptionOptionsStatus

- Kind: structure
- Status of the node-to-node encryption options for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [NodeToNodeEncryptionOptions](shapes-1.md#nodetonodeencryptionoptions) | yes |  | Specifies the node-to-node encryption options for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Specifies the status of the node-to-node encryption options for the specified Elasticsearch domain. |

### OptionState

- Kind: enum
- The state of a requested change. One of the following:<br>- Processing: The request change is still in-process.<br>- Active: The request change is processed and deployed to the Elasticsearch domain.

| Value | Description |
|---|---|
| `RequiresIndexDocuments` |  |
| `Processing` |  |
| `Active` |  |

### OptionStatus

- Kind: structure
- Provides the current status of the entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDate` | timestamp | yes |  | Timestamp which tells the creation date for the entity. |
| `UpdateDate` | timestamp | yes |  | Timestamp which tells the last updated time for the entity. |
| `UpdateVersion` | integer | no | range 0..; model default `0` | Specifies the latest version for the entity. |
| `State` | [OptionState](shapes-1.md#optionstate) | yes |  | Provides the `OptionState` for the Elasticsearch domain. |
| `PendingDeletion` | boolean | no |  | Indicates whether the Elasticsearch domain is being deleted. |

### OutboundCrossClusterSearchConnection

- Kind: structure
- Specifies details of an outbound connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDomainInfo` | [DomainInformation](shapes-1.md#domaininformation) | no |  | Specifies the `DomainInformation` for the source Elasticsearch domain. |
| `DestinationDomainInfo` | [DomainInformation](shapes-1.md#domaininformation) | no |  | Specifies the `DomainInformation` for the destination Elasticsearch domain. |
| `CrossClusterSearchConnectionId` | string | no |  | Specifies the connection id for the outbound cross-cluster search connection. |
| `ConnectionAlias` | string | no | length 0..20 | Specifies the connection alias for the outbound cross-cluster search connection. |
| `ConnectionStatus` | [OutboundCrossClusterSearchConnectionStatus](shapes-1.md#outboundcrossclustersearchconnectionstatus) | no |  | Specifies the `OutboundCrossClusterSearchConnectionStatus` for the outbound connection. |

### OutboundCrossClusterSearchConnectionStatus

- Kind: structure
- Specifies the connection status of an outbound cross-cluster search connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | [OutboundCrossClusterSearchConnectionStatusCode](shapes-1.md#outboundcrossclustersearchconnectionstatuscode) | no |  | The state code for outbound connection. This can be one of the following:<br>- VALIDATING: The outbound connection request is being validated.<br>- VALIDATION_FAILED: Validation failed for the connection request.<br>- PENDING_ACCEPTANCE: Outbound connection request is validated and is not yet accepted by destination domain owner.<br>- PROVISIONING: Outbound connection request is in process.<br>- ACTIVE: Outbound connection is active and ready to use.<br>- REJECTED: Outbound connection request is rejected by destination domain owner.<br>- DELETING: Outbound connection deletion is in progress.<br>- DELETED: Outbound connection is deleted and cannot be used further. |
| `Message` | string | no |  | Specifies verbose information for the outbound connection status. |

### OutboundCrossClusterSearchConnectionStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_ACCEPTANCE` |  |
| `VALIDATING` |  |
| `VALIDATION_FAILED` |  |
| `PROVISIONING` |  |
| `ACTIVE` |  |
| `REJECTED` |  |
| `DELETING` |  |
| `DELETED` |  |

### OverallChangeStatus

- Kind: enum
- The overall status value of the domain configuration change.

| Value | Description |
|---|---|
| `PENDING` |  |
| `PROCESSING` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### PackageDetails

- Kind: structure
- Basic information about a package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageID` | string | no |  | Internal ID of the package. |
| `PackageName` | string | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | User specified name of the package. |
| `PackageType` | [PackageType](shapes-1.md#packagetype) | no |  | Currently supports only TXT-DICTIONARY. |
| `PackageDescription` | string | no | length 0..1024 | User-specified description of the package. |
| `PackageStatus` | [PackageStatus](shapes-1.md#packagestatus) | no |  | Current state of the package. Values are COPYING/COPY_FAILED/AVAILABLE/DELETING/DELETE_FAILED |
| `CreatedAt` | timestamp | no |  | Timestamp which tells creation date of the package. |
| `LastUpdatedAt` | timestamp | no |  |  |
| `AvailablePackageVersion` | string | no |  |  |
| `ErrorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  | Additional information if the package is in an error state. Null otherwise. |

### PackageSource

- Kind: structure
- The S3 location for importing the package specified as `S3BucketName` and `S3Key`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketName` | string | no | length 3..63 | Name of the bucket containing the package. |
| `S3Key` | string | no |  | Key (file name) of the package. |

### PackageStatus

- Kind: enum

| Value | Description |
|---|---|
| `COPYING` |  |
| `COPY_FAILED` |  |
| `VALIDATING` |  |
| `VALIDATION_FAILED` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `DELETED` |  |
| `DELETE_FAILED` |  |

### PackageType

- Kind: enum

| Value | Description |
|---|---|
| `TXT-DICTIONARY` |  |

### PackageVersionHistory

- Kind: structure
- Details of a package version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageVersion` | string | no |  | Version of the package. |
| `CommitMessage` | string | no | length 0..160 | A message associated with the version. |
| `CreatedAt` | timestamp | no |  | Timestamp which tells creation time of the package version. |

### PauseState

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Completed` |  |
| `Scheduled` |  |
| `Disabled` |  |

### PrincipalType

- Kind: enum
- Specifies the type of AWS account permitted to manage VPC endpoints.:<br>- AWS_ACCOUNT: Indicates that the account is owned by an AWS user.<br>- AWS_SERVICE: Indicates the the account is owned by an AWS service.

| Value | Description |
|---|---|
| `AWS_ACCOUNT` |  |
| `AWS_SERVICE` |  |

### PropertyValueType

- Kind: enum

| Value | Description |
|---|---|
| `PLAIN_TEXT` |  |
| `STRINGIFIED_JSON` |  |

### RecurringCharge

- Kind: structure
- Contains the specific price and frequency of a recurring charges for a reserved Elasticsearch instance, or for a reserved Elasticsearch instance offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecurringChargeAmount` | double | no |  | The monetary amount of the recurring charge. |
| `RecurringChargeFrequency` | string | no |  | The frequency of the recurring charge. |

### ReservedElasticsearchInstance

- Kind: structure
- Details of a reserved Elasticsearch instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservationName` | string | no | length 5..64 | The customer-specified identifier to track this reservation. |
| `ReservedElasticsearchInstanceId` | string | no | pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique identifier for the reservation. |
| `ReservedElasticsearchInstanceOfferingId` | string | no |  | The offering identifier. |
| `ElasticsearchInstanceType` | [ESPartitionInstanceType](shapes-1.md#espartitioninstancetype) | no |  | The Elasticsearch instance type offered by the reserved instance offering. |
| `StartTime` | timestamp | no |  | The time the reservation started. |
| `Duration` | integer | no | model default `0` | The duration, in seconds, for which the Elasticsearch instance is reserved. |
| `FixedPrice` | double | no |  | The upfront fixed charge you will paid to purchase the specific reserved Elasticsearch instance offering. |
| `UsagePrice` | double | no |  | The rate you are charged for each hour for the domain that is using this reserved instance. |
| `CurrencyCode` | string | no |  | The currency code for the reserved Elasticsearch instance offering. |
| `ElasticsearchInstanceCount` | integer | no | model default `0` | The number of Elasticsearch instances that have been reserved. |
| `State` | string | no |  | The state of the reserved Elasticsearch instance. |
| `PaymentOption` | [ReservedElasticsearchInstancePaymentOption](shapes-1.md#reservedelasticsearchinstancepaymentoption) | no |  | The payment option as defined in the reserved Elasticsearch instance offering. |
| `RecurringCharges` | list<[RecurringCharge](shapes-1.md#recurringcharge)> | no |  | The charge to your account regardless of whether you are creating any domains using the instance offering. |

### ReservedElasticsearchInstanceOffering

- Kind: structure
- Details of a reserved Elasticsearch instance offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedElasticsearchInstanceOfferingId` | string | no | pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The Elasticsearch reserved instance offering identifier. |
| `ElasticsearchInstanceType` | [ESPartitionInstanceType](shapes-1.md#espartitioninstancetype) | no |  | The Elasticsearch instance type offered by the reserved instance offering. |
| `Duration` | integer | no | model default `0` | The duration, in seconds, for which the offering will reserve the Elasticsearch instance. |
| `FixedPrice` | double | no |  | The upfront fixed charge you will pay to purchase the specific reserved Elasticsearch instance offering. |
| `UsagePrice` | double | no |  | The rate you are charged for each hour the domain that is using the offering is running. |
| `CurrencyCode` | string | no |  | The currency code for the reserved Elasticsearch instance offering. |
| `PaymentOption` | [ReservedElasticsearchInstancePaymentOption](shapes-1.md#reservedelasticsearchinstancepaymentoption) | no |  | Payment option for the reserved Elasticsearch instance offering |
| `RecurringCharges` | list<[RecurringCharge](shapes-1.md#recurringcharge)> | no |  | The charge to your account regardless of whether you are creating any domains using the instance offering. |

### ReservedElasticsearchInstancePaymentOption

- Kind: enum

| Value | Description |
|---|---|
| `ALL_UPFRONT` |  |
| `PARTIAL_UPFRONT` |  |
| `NO_UPFRONT` |  |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- An exception for creating a resource that already exists. Gives http status code of 400.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 409)
- An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### RetentionAction

- Kind: enum
- The action that ends the retention period. `RollbackToPrimaryCluster` moves the domain back to the primary cluster. `DeletePrimaryCluster` deletes the primary cluster.

| Value | Description |
|---|---|
| `RollbackToPrimaryCluster` |  |
| `DeletePrimaryCluster` |  |

### RetentionOptions

- Kind: union
- Controls how long the cluster that you cut over from is kept after cutover completes. Specify exactly one of `RetentionInHours` or `RetentionAction`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionInHours` | integer | no |  | The number of hours to keep the cluster that you cut over from. The retention period starts when cutover completes. The minimum is 1 hour. In an `UpdateClone` response after cutover completes, this value is the number of hours remaining in the retention period, rounded up. |
| `RetentionAction` | [RetentionAction](shapes-1.md#retentionaction) | no |  | Ends the retention period now. Valid only after cutover completes. |

### RollbackOnDisable

- Kind: enum
- Specifies the rollback state while disabling Auto-Tune for the domain. Valid values are NO_ROLLBACK, DEFAULT_ROLLBACK.

| Value | Description |
|---|---|
| `NO_ROLLBACK` |  |
| `DEFAULT_ROLLBACK` |  |

### S3TablesEncryptionConfiguration

- Kind: structure
- Specifies the encryption settings for the tables in a service-managed Amazon S3 Tables catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether to encrypt the tables with the AWS KMS key specified in `KmsKeyArn`. Accepted values true or false |
| `KmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the AWS KMS key to encrypt the tables with. Takes the form `arn:aws:kms:region:account-id:key/key-id`. |

### SAMLIdp

- Kind: structure
- Specifies the SAML Identity Provider's information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetadataContent` | string | yes | length 1..1048576 | The Metadata of the SAML application in xml format. |
| `EntityId` | string | yes | length 8..512 | The unique Entity ID of the application in SAML Identity Provider. |

### SAMLOptionsInput

- Kind: structure
- Specifies the SAML application configuration for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True if SAML is enabled. |
| `Idp` | [SAMLIdp](shapes-1.md#samlidp) | no |  | Specifies the SAML Identity Provider's information. |
| `MasterUserName` | string | no | length 1..; sensitive | The SAML master username, which is stored in the Amazon Elasticsearch Service domain's internal database. |
| `MasterBackendRole` | string | no | length 1..256 | The backend role to which the SAML master user is mapped to. |
| `SubjectKey` | string | no |  | The key to use for matching the SAML Subject attribute. |
| `RolesKey` | string | no |  | The key to use for matching the SAML Roles attribute. |
| `SessionTimeoutMinutes` | integer | no |  | The duration, in minutes, after which a user session becomes inactive. Acceptable values are between 1 and 1440, and the default value is 60. |

### SAMLOptionsOutput

- Kind: structure
- Describes the SAML application configured for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True if SAML is enabled. |
| `Idp` | [SAMLIdp](shapes-1.md#samlidp) | no |  | Describes the SAML Identity Provider's information. |
| `SubjectKey` | string | no |  | The key used for matching the SAML Subject attribute. |
| `RolesKey` | string | no |  | The key used for matching the SAML Roles attribute. |
| `SessionTimeoutMinutes` | integer | no |  | The duration, in minutes, after which a user session becomes inactive. |

### ScheduledAutoTuneActionType

- Kind: enum
- Specifies Auto-Tune action type. Valid values are JVM_HEAP_SIZE_TUNING and JVM_YOUNG_GEN_TUNING.

| Value | Description |
|---|---|
| `JVM_HEAP_SIZE_TUNING` |  |
| `JVM_YOUNG_GEN_TUNING` |  |

### ScheduledAutoTuneDetails

- Kind: structure
- Specifies details of the scheduled Auto-Tune action. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | timestamp | no |  | Specifies timestamp for the Auto-Tune action scheduled for the domain. |
| `ActionType` | [ScheduledAutoTuneActionType](shapes-1.md#scheduledautotuneactiontype) | no |  | Specifies Auto-Tune action type. Valid values are JVM_HEAP_SIZE_TUNING and JVM_YOUNG_GEN_TUNING. |
| `Action` | string | no |  | Specifies Auto-Tune action description. |
| `Severity` | [ScheduledAutoTuneSeverityType](shapes-1.md#scheduledautotuneseveritytype) | no |  | Specifies Auto-Tune action severity. Valid values are LOW, MEDIUM and HIGH. |

### ScheduledAutoTuneSeverityType

- Kind: enum
- Specifies Auto-Tune action severity. Valid values are LOW, MEDIUM and HIGH.

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### ServiceManagedS3TablesCatalog

- Kind: structure
- Specifies the configuration for an Amazon S3 Tables catalog that the service creates and manages for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionConfiguration` | [S3TablesEncryptionConfiguration](shapes-1.md#s3tablesencryptionconfiguration) | no |  | Encryption settings for the tables in the catalog. |

### ServiceSoftwareOptions

- Kind: structure
- The current options of an Elasticsearch domain service software options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentVersion` | string | no |  | The current service software version that is present on the domain. |
| `NewVersion` | string | no |  | The new service software version if one is available. |
| `UpdateAvailable` | boolean | no |  | `True` if you are able to update you service software version. `False` if you are not able to update your service software version. |
| `Cancellable` | boolean | no |  | `True` if you are able to cancel your service software version update. `False` if you are not able to cancel your service software version. |
| `UpdateStatus` | [DeploymentStatus](shapes-1.md#deploymentstatus) | no |  | The status of your service software update. This field can take the following values: `ELIGIBLE`, `PENDING_UPDATE`, `IN_PROGRESS`, `COMPLETED`, and `NOT_ELIGIBLE`. |
| `Description` | string | no |  | The description of the `UpdateStatus`. |
| `AutomatedUpdateDate` | timestamp | no |  | Timestamp, in Epoch time, until which you can manually request a service software update. After this date, we automatically update your service software. |
| `OptionalDeployment` | boolean | no |  | `True` if a service software is never automatically updated. `False` if a service software is automatically updated after `AutomatedUpdateDate`. |

### SnapshotOptions

- Kind: structure
- Specifies the time, in UTC format, when the service takes a daily automated snapshot of the specified Elasticsearch domain. Default value is `0` hours.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomatedSnapshotStartHour` | integer | no |  | Specifies the time, in UTC format, when the service takes a daily automated snapshot of the specified Elasticsearch domain. Default value is `0` hours. |

### SnapshotOptionsStatus

- Kind: structure
- Status of a daily automated snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [SnapshotOptions](shapes-1.md#snapshotoptions) | yes |  | Specifies the daily snapshot options specified for the Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Specifies the status of a daily automated snapshot. |

### StorageType

- Kind: structure
- StorageTypes represents the list of storage related types and their attributes that are available for given InstanceType.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageTypeName` | string | no |  |  |
| `StorageSubTypeName` | string | no |  |  |
| `StorageTypeLimits` | list<[StorageTypeLimit](shapes-1.md#storagetypelimit)> | no |  | List of limits that are applicable for given storage type. |

### StorageTypeLimit

- Kind: structure
- Limits that are applicable for given storage type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitName` | string | no |  | Name of storage limits that are applicable for given storage type. If `StorageType` is ebs, following storage options are applicable<br>- MinimumVolumeSize<br>Minimum amount of volume size that is applicable for given storage type.It can be empty if it is not applicable.<br>- MaximumVolumeSize<br>Maximum amount of volume size that is applicable for given storage type.It can be empty if it is not applicable.<br>- MaximumIops<br>Maximum amount of Iops that is applicable for given storage type.It can be empty if it is not applicable.<br>- MinimumIops<br>Minimum amount of Iops that is applicable for given storage type.It can be empty if it is not applicable.<br>- MaximumThroughput<br>Maximum amount of Throughput that is applicable for given storage type.It can be empty if it is not applicable.<br>- MinimumThroughput<br>Minimum amount of Throughput that is applicable for given storage type.It can be empty if it is not applicable. |
| `LimitValues` | list<string> | no |  | Values for the `StorageTypeLimit$LimitName` . |

### TLSSecurityPolicy

- Kind: enum

| Value | Description |
|---|---|
| `Policy-Min-TLS-1-0-2019-07` |  |
| `Policy-Min-TLS-1-2-2019-07` |  |
| `Policy-Min-TLS-1-2-PFS-2023-10` |  |
| `Policy-Min-TLS-1-2-RFC9151-FIPS-2024-08` |  |

### Tag

- Kind: structure
- Specifies a key value pair for a resource tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | Specifies the `TagKey`, the name of the tag. Tag keys must be unique for the Elasticsearch domain to which they are attached. |
| `Value` | string | yes | length 0..256 | Specifies the `TagValue`, the value assigned to the corresponding tag key. Tag values can be null and do not have to be unique in a tag set. For example, you can have a key value pair in a tag set of `project : Trinity` and `cost-center : Trinity` |

### TimeUnit

- Kind: enum
- Specifies the unit of a maintenance schedule duration. Valid value is HOUR. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information.

| Value | Description |
|---|---|
| `HOURS` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticsearch-service/service/2015-01-01/elasticsearch-service-2015-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
