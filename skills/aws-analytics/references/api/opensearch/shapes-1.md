---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json
---

# Amazon OpenSearch Service data types (opensearch) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `opensearch`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json#L32-L38 (shape `AIConfig`, lines 32-38 of the model file, verbatim):

```json
    "com.amazonaws.opensearch#AIConfig": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Configuration settings for AI-powered capabilities of an OpenSearch UI application.</p>"
      }
    },
```

## Options / Props

### AIConfig

- Kind: structure
- Configuration settings for AI-powered capabilities of an OpenSearch UI application.

(no members)

### AWSDomainInformation

- Kind: structure
- Information about an Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID of the domain owner. |
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the domain. |
| `Region` | string | no | length 5..30; pattern `^[a-z][a-z0-9\-]+$` | The Amazon Web Services Region in which the domain is located. |

### AWSServicePrincipal

- Kind: enum

| Value | Description |
|---|---|
| `application.opensearchservice.amazonaws.com` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- An error occurred because you don't have permissions to access the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### ActionSeverity

- Kind: enum

| Value | Description |
|---|---|
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |

### ActionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_UPDATE` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETED` |  |
| `NOT_ELIGIBLE` |  |
| `ELIGIBLE` |  |

### ActionType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_SOFTWARE_UPDATE` |  |
| `JVM_HEAP_SIZE_TUNING` |  |
| `JVM_YOUNG_GEN_TUNING` |  |

### AdditionalLimit

- Kind: structure
- List of limits that are specific to a given instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitName` | string | no |  | - `MaximumNumberOfDataNodesSupported` - This attribute only applies to master nodes and specifies the maximum number of data nodes of a given instance type a master node can support.<br>- `MaximumNumberOfDataNodesWithoutMasterNode` - This attribute only applies to data nodes and specifies the maximum number of data nodes of a given instance type can exist without a master node governing them. |
| `LimitValues` | list<string> | no |  | The values of the additional instance type limits. |

### AppConfig

- Kind: structure
- Configuration settings for an OpenSearch application. For more information, see [Using the OpenSearch user interface in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/application.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [AppConfigType](shapes-1.md#appconfigtype) | no |  | The configuration item to set, such as the admin role for the OpenSearch application. |
| `value` | string | no | length 1..4096 | The value assigned to the configuration key, such as an IAM user ARN. |

### AppConfigType

- Kind: enum

| Value | Description |
|---|---|
| `opensearchDashboards.dashboardAdmin.users` |  |
| `opensearchDashboards.dashboardAdmin.groups` |  |

### ApplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `ACTIVE` |  |
| `FAILED` |  |

### ApplicationSummary

- Kind: structure
- Basic details of an OpenSearch application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^[a-z0-9]{3,30}$` | The unique identifier of an OpenSearch application. |
| `arn` | string | no | length 20..2048; pattern `.*` |  |
| `name` | string | no | length 3..30; pattern `^[a-z][a-z0-9\-]+$` | The name of an OpenSearch application. |
| `endpoint` | string | no |  | The endpoint URL of an OpenSearch application. |
| `status` | [ApplicationStatus](shapes-1.md#applicationstatus) | no |  | The current status of an OpenSearch application. Possible values: `CREATING`, `UPDATING`, `DELETING`, `FAILED`, `ACTIVE`, and `DELETED`. |
| `createdAt` | timestamp | no |  | The timestamp when an OpenSearch application was created. |
| `lastUpdatedAt` | timestamp | no |  | The timestamp of the last update to an OpenSearch application. |

### AutoTuneDesiredState

- Kind: enum
- The Auto-Tune desired state. Valid values are ENABLED and DISABLED.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AutoTuneOptionsOutput

- Kind: structure
- The Auto-Tune settings for a domain, displayed when enabling or disabling Auto-Tune.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [AutoTuneState](shapes-1.md#autotunestate) | no |  | The current state of Auto-Tune on the domain. |
| `ErrorMessage` | string | no |  | Any errors that occurred while enabling or disabling Auto-Tune. |
| `UseOffPeakWindow` | boolean | no |  | Whether the domain's off-peak window will be used to deploy Auto-Tune changes rather than a maintenance schedule. |

### AutoTuneState

- Kind: enum
- The Auto-Tune state for the domain. For valid states see [Auto-Tune for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html).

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
- The current status of Auto-Tune for the domain. For more information, see [Auto-Tune for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDate` | timestamp | yes |  | Date and time when Auto-Tune was enabled for the domain. |
| `UpdateDate` | timestamp | yes |  | Date and time when the Auto-Tune options were last updated for the domain. |
| `UpdateVersion` | integer | no | range 0..; model default `0` | The latest version of the Auto-Tune options. |
| `State` | [AutoTuneState](shapes-1.md#autotunestate) | yes |  | The current state of Auto-Tune on the domain. |
| `ErrorMessage` | string | no |  | Any errors that occurred while enabling or disabling Auto-Tune. |
| `PendingDeletion` | boolean | no |  | Indicates whether the domain is being deleted. |

### AutoTuneType

- Kind: enum
- Specifies the Auto-Tune type. Valid value is SCHEDULED_ACTION.

| Value | Description |
|---|---|
| `SCHEDULED_ACTION` |  |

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

### CapabilityBaseRequestConfig

- Kind: union
- The base configuration for registering a capability. Contains capability-specific configuration such as AI settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aiConfig` | [AIConfig](shapes-1.md#aiconfig) | no |  | Configuration settings for AI-powered capabilities. |

### CapabilityBaseResponseConfig

- Kind: union
- The base configuration returned for a registered capability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aiConfig` | [AIConfig](shapes-1.md#aiconfig) | no |  | Configuration settings for AI-powered capabilities. |

### CapabilityExtendedResponseConfig

- Kind: union
- The extended configuration returned for a registered capability, including additional details beyond the base configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aiConfig` | [AIConfig](shapes-1.md#aiconfig) | no |  | Configuration settings for AI-powered capabilities. |

### CapabilityFailure

- Kind: structure
- Information about a capability failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | [CapabilityFailureReason](shapes-1.md#capabilityfailurereason) | no |  | The reason for the capability failure. Possible values: `KMS_KEY_INSUFFICIENT_PERMISSION`. |
| `details` | string | no |  | Additional details about the capability failure. |

### CapabilityFailureReason

- Kind: enum

| Value | Description |
|---|---|
| `KMS_KEY_INSUFFICIENT_PERMISSION` |  |

### CapabilityStatus

- Kind: enum
- The status of a capability. Possible values: `creating`, `create_failed`, `active`, `updating`, `update_failed`, `deleting`, `delete_failed`.

| Value | Description |
|---|---|
| `creating` |  |
| `create_failed` |  |
| `active` |  |
| `updating` |  |
| `update_failed` |  |
| `deleting` |  |
| `delete_failed` |  |

### CategoryDiffResult

- Kind: structure
- The result of comparing one metadata category between two domains.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DiffStatus](shapes-1.md#diffstatus) | no |  | Whether the category was compared successfully. `compared` means the result is complete; `error` means the category could not be read. |
| `InSync` | integer | no | range 0..; model default `0` | The number of items that are identical on both domains. |
| `SourceOnly` | integer | no | range 0..; model default `0` | The number of items that exist only on the source domain. |
| `TargetOnly` | integer | no | range 0..; model default `0` | The number of items that exist only on the target domain. |
| `Diverged` | integer | no | range 0..; model default `0` | The number of items that exist on both domains but differ. |
| `Items` | [DiffItems](shapes-1.md#diffitems) | no |  | The names of the items that differ, and for diverging items, the fields that differ. |
| `Truncated` | boolean | no |  | Whether `Items` omits some differences because the category contained more than the response can carry. The counts remain complete when this is `true`. |

### ChangeProgressDetails

- Kind: structure
- Container for information about a configuration change happening on a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeId` | string | no | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The ID of the configuration change. |
| `Message` | string | no | length 0..1024 | A message corresponding to the status of the configuration change. |
| `ConfigChangeStatus` | [ConfigChangeStatus](shapes-1.md#configchangestatus) | no |  | The current status of the configuration change. |
| `InitiatedBy` | [InitiatedBy](shapes-1.md#initiatedby) | no |  | The IAM principal who initiated the configuration change. |
| `StartTime` | timestamp | no |  | The time that the configuration change was initiated, in Universal Coordinated Time (UTC). |
| `LastUpdatedTime` | timestamp | no |  | The last time that the configuration change was updated. |

### ChangeProgressStage

- Kind: structure
- Progress details for each stage of a domain update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64 | The name of the stage. |
| `Status` | string | no | length 1..256 | The status of the stage. |
| `Description` | string | no |  | The description of the stage. |
| `LastUpdated` | timestamp | no |  | The most recent updated timestamp of the stage. |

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

### CloudWatchDirectQueryDataSource

- Kind: structure
- Configuration details for a CloudWatch Logs data source that can be used for direct queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 32..200; pattern `^arn:aws[a-zA-Z-]*:iam::\d{12}:role(\/service-role)?\/[A-Za-z0-9+=,.@\-_]{1,64}$` | The unique identifier of the IAM role that grants OpenSearch Service permission to access the specified data source. |

### CognitoOptions

- Kind: structure
- Container for the parameters required to enable Cognito authentication for an OpenSearch Service domain. For more information, see [Configuring Amazon Cognito authentication for OpenSearch Dashboards](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cognito-auth.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether to enable or disable Amazon Cognito authentication for OpenSearch Dashboards. |
| `UserPoolId` | string | no | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The Amazon Cognito user pool ID that you want OpenSearch Service to use for OpenSearch Dashboards authentication. |
| `IdentityPoolId` | string | no | length 1..55; pattern `^[\w-]+:[0-9a-f-]+$` | The Amazon Cognito identity pool ID that you want OpenSearch Service to use for OpenSearch Dashboards authentication. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):iam::[0-9]+:role\/` | The `AmazonOpenSearchServiceCognitoAccess` role that allows OpenSearch Service to configure your user pool and identity pool. |

### ColdStorageOptions

- Kind: structure
- Container for the parameters required to enable cold storage for an OpenSearch Service domain. For more information, see [Cold storage for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cold-storage.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether to enable or disable cold storage on the domain. You must enable UltraWarm storage to enable cold storage. |

### CompatibleVersionsMap

- Kind: structure
- A map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceVersion` | string | no | length 14..18; pattern `^Elasticsearch_[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$` | The current version that the OpenSearch Service domain is running. |
| `TargetVersions` | list<string> | no |  | The possible versions that you can upgrade the domain to. |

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
- An error occurred because the client attempts to remove a resource that is currently in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### ConnectionMode

- Kind: enum
- The connection mode for the cross-cluster connection.<br>- DIRECT - Used for cross-cluster search or cross-cluster replication.<br>- VPC_ENDPOINT - Used for remote reindex between Amazon OpenSearch Service VPC domains.

| Value | Description |
|---|---|
| `DIRECT` |  |
| `VPC_ENDPOINT` |  |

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

### DataSource

- Kind: structure
- Data sources that are associated with an OpenSearch application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSourceArn` | string | no | length 20..2048; pattern `.*` |  |
| `dataSourceDescription` | string | no | length 0..1000; pattern `^([a-zA-Z0-9_])*[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | Detailed description of a data source. |
| `iamRoleForDataSourceArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):iam::[0-9]+:role\/` | The ARN of the IAM role to be used for cross account/region data source association. |

### DataSourceAttachmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ATTACHED` |  |
| `FAILED` |  |

### DataSourceAttachmentSummary

- Kind: structure
- Summary information about a data source attachment, including its identifier, data source ARN, and current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentId` | string | no |  | The unique identifier assigned to the data source attachment. |
| `dataSourceArn` | string | no | length 20..2048; pattern `.*` |  |
| `status` | [DataSourceAttachmentStatus](shapes-1.md#datasourceattachmentstatus) | no |  | The current status of the data source attachment. Valid values are `PENDING`, `ATTACHED`, and `FAILED`. |

### DataSourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DISABLED` |  |

### DependencyFailureException

- Kind: structure (error, client, HTTP 424)
- An exception for when a failure in one of the dependencies results in the service being unable to fetch details about the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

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

### DeploymentStrategyOverride

- Kind: enum
- The deployment strategy override for an operation. The only valid value is `ClonedBlueGreen`.

| Value | Description |
|---|---|
| `ClonedBlueGreen` |  |

### DescribePackagesFilter

- Kind: structure
- A filter to apply to the `DescribePackage` response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [DescribePackagesFilterName](shapes-1.md#describepackagesfiltername) | no |  | Any field from `PackageDetails`. |
| `Value` | list<string> | no | length 1.. | A non-empty list of values for the specified filter field. |

### DescribePackagesFilterName

- Kind: enum

| Value | Description |
|---|---|
| `PackageID` |  |
| `PackageName` |  |
| `PackageStatus` |  |
| `PackageType` |  |
| `EngineVersion` |  |
| `PackageOwner` |  |

### DiffFieldPolicy

- Kind: enum

| Value | Description |
|---|---|
| `redacted` |  |

### DiffItems

- Kind: structure
- The items that differ within one metadata category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceOnly` | list<string> | no | length 0..1000 | The names of items that exist only on the source domain. |
| `TargetOnly` | list<string> | no | length 0..1000 | The names of items that exist only on the target domain. |
| `Diverged` | list<[DivergentItem](shapes-1.md#divergentitem)> | no | length 0..1000 | The items that exist on both domains but differ, with the diverging fields. |

### DiffStatus

- Kind: enum

| Value | Description |
|---|---|
| `compared` |  |
| `error` |  |

### DisabledOperationException

- Kind: structure (error, client, HTTP 409)
- An error occured because the client wanted to access an unsupported operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### DivergentField

- Kind: structure
- A single field that differs between the source and target copies of an item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 0..512 | The location of the field within the item. |
| `SourceValue` | string | no | length 0..10240 | The field's value on the source domain. |
| `TargetValue` | string | no | length 0..10240 | The field's value on the target domain. |
| `Policy` | [DiffFieldPolicy](shapes-1.md#difffieldpolicy) | no |  | How the comparison treats this field. |

### DivergentItem

- Kind: structure
- An item that exists on both domains but whose contents differ.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..256 | The name of the item. |
| `Fields` | list<[DivergentField](shapes-1.md#divergentfield)> | no | length 0..100 | The fields of the item that differ. |

### DomainHealth

- Kind: enum

| Value | Description |
|---|---|
| `Red` |  |
| `Yellow` |  |
| `Green` |  |
| `NotAvailable` |  |

### DomainInfo

- Kind: structure
- Information about an OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the domain. |
| `EngineType` | [EngineType](shapes-1.md#enginetype) | no |  | The type of search engine that the domain is running.`OpenSearch` for an OpenSearch engine, or `Elasticsearch` for a legacy Elasticsearch OSS engine. |

### DomainInformationContainer

- Kind: structure
- Container for information about an OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSDomainInformation` | [AWSDomainInformation](shapes-1.md#awsdomaininformation) | no |  | Information about an Amazon OpenSearch Service domain. |

### DomainMaintenanceDetails

- Kind: structure
- Container for the domain maintenance details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaintenanceId` | string | no | length 1..100; pattern `^([\s\S]*)$` | The ID of the requested action. |
| `DomainName` | string | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `Action` | [MaintenanceType](shapes-1.md#maintenancetype) | no |  | The name of the action. |
| `NodeId` | string | no | length 10..40 | The ID of the data node. |
| `Status` | [MaintenanceStatus](shapes-1.md#maintenancestatus) | no |  | The status of the action. |
| `StatusMessage` | string | no | length 0..1000; pattern `^([\s\S]*)$` | The status message for the action. |
| `CreatedAt` | timestamp | no |  | The time at which the action was created. |
| `UpdatedAt` | timestamp | no |  | The time at which the action was updated. |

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

### DomainState

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Processing` |  |
| `NotAvailable` |  |

### DomainUseCase

- Kind: enum
- The primary use case for the domain, which determines the default configuration and the engine modes that are available. Valid values are `SEARCH` (full-text search, e-commerce, content discovery, and hybrid and semantic search), `VECTOR` (k-NN and semantic search, and retrieval-augmented generation), `OBSERVABILITY` (logs, metrics, traces, and dashboards), and `MIXED` (a combination of search and analytics). If you don't specify a use case, `MIXED` is used.

| Value | Description |
|---|---|
| `SEARCH` |  |
| `VECTOR` |  |
| `OBSERVABILITY` |  |
| `MIXED` |  |

### DryRunMode

- Kind: enum

| Value | Description |
|---|---|
| `Basic` |  |
| `Verbose` |  |

### DryRunResults

- Kind: structure
- Results of a dry run performed in an update domain request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentType` | string | no | length 2..128 | Specifies the way in which OpenSearch Service will apply an update. Possible values are:<br>- Blue/Green - The update requires a blue/green deployment.<br>- DynamicUpdate - No blue/green deployment required<br>- Undetermined - The domain is in the middle of an update and can't predict the deployment type. Try again after the update is complete.<br>- None - The request doesn't include any configuration changes. |
| `Message` | string | no | length 0..1024 | A message corresponding to the deployment type. |

### EncryptionAtRestOptions

- Kind: structure
- Specifies whether the domain should encrypt data at rest, and if so, the Key Management Service (KMS) key to use. Can only be used when creating a new domain or enabling encryption at rest for the first time on an existing domain. You can't modify this parameter after it's already been specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True to enable encryption at rest. |
| `KmsKeyId` | string | no | length 1..500; pattern `.*` | The KMS key ID. Takes the form `1a2a3a4-1a2a-3a4a-5a6a-1a2a3a4a5a6a`. |
| `EncryptionMode` | [EncryptionMode](shapes-1.md#encryptionmode) | no |  | The type of encryption at rest applied to the domain's data. Valid values are `DISK` and `NATIVE`. `DISK` is the default and uses volume-level encryption. `NATIVE` uses engine-native, index-level encryption and requires encryption at rest to be enabled and OpenSearch version 3.3 or later. After the mode is set to `NATIVE`, it can't be changed back to `DISK`. |

### EncryptionMode

- Kind: enum
- The type of encryption at rest applied to a domain's data: `DISK` for volume-level encryption or `NATIVE` for engine-native, index-level encryption.

| Value | Description |
|---|---|
| `DISK` |  |
| `NATIVE` |  |

### EngineMode

- Kind: enum
- The engine mode for the domain. Valid values are `GENERAL` (the standard OpenSearch engine) and `OPTIMIZED`. If you don't specify an engine mode, `GENERAL` is used. `OPTIMIZED` requires OpenSearch 3.5 or later, OpenSearch Optimized instance types (OR1, OR2, OM2, or OI2) for the data tier, and is available only for the `OBSERVABILITY` use cases. The engine mode can't be changed after the domain is created.

| Value | Description |
|---|---|
| `GENERAL` |  |
| `OPTIMIZED` |  |

### EngineType

- Kind: enum

| Value | Description |
|---|---|
| `OpenSearch` |  |
| `Elasticsearch` |  |

### ErrorDetails

- Kind: structure
- Additional information if the package is in an error state. Null otherwise.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorType` | string | no |  | The type of error that occurred. |
| `ErrorMessage` | string | no |  | A message describing the error. |

### Filter

- Kind: structure
- A filter used to limit results when describing inbound or outbound cross-cluster connections. You can specify multiple values per filter. A cross-cluster connection must match at least one of the specified values for it to be returned from an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9\-\_\.]+$` | The name of the filter. |
| `Values` | list<string> | no | length 1.. | One or more values for the filter. |

### IAMFederationOptionsInput

- Kind: structure
- Input parameters for configuring IAM identity federation settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Specifies whether IAM identity federation is enabled for the OpenSearch domain. |
| `SubjectKey` | string | no | length 1..64; pattern `^(null\|[A-Za-z][A-Za-z0-9_.:/=+\-@]*)$` | The key in the SAML assertion that contains the user's subject identifier. |
| `RolesKey` | string | no | length 1..64; pattern `^(null\|[A-Za-z][A-Za-z0-9_.:/=+\-@]*)$` | The key in the SAML assertion that contains the user's role information. |

### IAMFederationOptionsOutput

- Kind: structure
- Output parameters showing the current IAM identity federation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether IAM identity federation is currently enabled for the domain. |
| `SubjectKey` | string | no | length 1..64; pattern `^(null\|[A-Za-z][A-Za-z0-9_.:/=+\-@]*)$` | The configured key in the SAML assertion for the user's subject identifier. |
| `RolesKey` | string | no | length 1..64; pattern `^(null\|[A-Za-z][A-Za-z0-9_.:/=+\-@]*)$` | The configured key in the SAML assertion for the user's role information. |

### IPAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `dualstack` |  |

### IamIdentityCenterOptions

- Kind: structure
- Configuration settings for IAM Identity Center in an OpenSearch application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Indicates whether IAM Identity Center is enabled for the OpenSearch application. |
| `iamIdentityCenterInstanceArn` | string | no | length 20..2048; pattern `.*` |  |
| `iamRoleForIdentityCenterApplicationArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):iam::[0-9]+:role\/` | The Amazon Resource Name (ARN) of the IAM role assigned to the IAM Identity Center application for the OpenSearch application. |
| `iamIdentityCenterApplicationArn` | string | no | length 20..2048; pattern `.*` |  |

### IamIdentityCenterOptionsInput

- Kind: structure
- Configuration settings for enabling and managing IAM Identity Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Specifies whether IAM Identity Center is enabled or disabled. |
| `iamIdentityCenterInstanceArn` | string | no | length 20..2048; pattern `.*` |  |
| `iamRoleForIdentityCenterApplicationArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):iam::[0-9]+:role\/` | The ARN of the IAM role associated with the IAM Identity Center application. |

### InboundConnection

- Kind: structure
- Describes an inbound cross-cluster connection for Amazon OpenSearch Service. For more information, see [Cross-cluster search for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cross-cluster-search.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalDomainInfo` | [DomainInformationContainer](shapes-1.md#domaininformationcontainer) | no |  | Information about the source (local) domain. |
| `RemoteDomainInfo` | [DomainInformationContainer](shapes-1.md#domaininformationcontainer) | no |  | Information about the destination (remote) domain. |
| `ConnectionId` | string | no | length 10..256; pattern `^[a-z][a-z0-9\-]+$` | The unique identifier of the connection. |
| `ConnectionStatus` | [InboundConnectionStatus](shapes-1.md#inboundconnectionstatus) | no |  | The current status of the connection. |
| `ConnectionMode` | [ConnectionMode](shapes-1.md#connectionmode) | no |  | The connection mode. |

### InboundConnectionStatus

- Kind: structure
- The status of an inbound cross-cluster connection for OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | [InboundConnectionStatusCode](shapes-1.md#inboundconnectionstatuscode) | no |  | The status code for the connection. Can be one of the following:<br>- PENDING_ACCEPTANCE - Inbound connection is not yet accepted by the remote domain owner.<br>- APPROVED: Inbound connection is pending acceptance by the remote domain owner.<br>- PROVISIONING: Inbound connection is being provisioned.<br>- ACTIVE: Inbound connection is active and ready to use.<br>- REJECTING: Inbound connection rejection is in process.<br>- REJECTED: Inbound connection is rejected.<br>- DELETING: Inbound connection deletion is in progress.<br>- DELETED: Inbound connection is deleted and can no longer be used. |
| `Message` | string | no |  | Information about the connection. |

### InboundConnectionStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_ACCEPTANCE` |  |
| `APPROVED` |  |
| `PROVISIONING` |  |
| `ACTIVE` |  |
| `REJECTING` |  |
| `REJECTED` |  |
| `DELETING` |  |
| `DELETED` |  |

### IndexStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `UPDATED` |  |
| `DELETED` |  |

### InitiatedBy

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER` |  |
| `SERVICE` |  |

### Insight

- Kind: structure
- Represents an insight returned by the `ListInsights` operation. An insight is a notification about a domain event or recommendation that helps you optimize your Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsightId` | string | no | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique identifier of the insight. |
| `DisplayName` | string | no |  | The display name of the insight. |
| `Type` | [InsightType](shapes-1.md#insighttype) | no |  | The type of the insight. Possible values are `EVENT` and `RECOMMENDATION`. |
| `Priority` | [InsightPriorityLevel](shapes-1.md#insightprioritylevel) | no |  | The priority level of the insight. Possible values are `CRITICAL`, `HIGH`, `MEDIUM`, and `LOW`. |
| `Status` | [InsightStatus](shapes-1.md#insightstatus) | no |  | The current status of the insight. Possible values are `ACTIVE`, `RESOLVED`, and `DISMISSED`. |
| `CreationTime` | timestamp | no |  | The timestamp when the insight was created, in epoch milliseconds. |
| `UpdateTime` | timestamp | no |  | The timestamp when the insight was last updated, in epoch milliseconds. |
| `IsExperimental` | boolean | no |  | Indicates whether the insight is experimental. |

### InsightEntity

- Kind: structure
- Specifies the entity for which to retrieve insights. An entity can be an Amazon OpenSearch Service domain or an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [InsightEntityType](shapes-1.md#insightentitytype) | yes |  | The type of the entity. Possible values are `Account` and `DomainName`. |
| `Value` | string | no | length 3..28; pattern `^([a-z][a-z0-9\-]+\|\d{12})$` | The value of the entity. For `DomainName`, this is the domain name. For `Account`, this is the Amazon Web Services account ID. |

### InsightEntityType

- Kind: enum
- The type of entity for which to retrieve insights. Possible values are `Account` and `DomainName`.

| Value | Description |
|---|---|
| `Account` |  |
| `DomainName` |  |

### InsightFeedbackEntity

- Kind: structure
- Specifies the entity for which to submit insight feedback. An entity represents an Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [InsightFeedbackEntityType](shapes-1.md#insightfeedbackentitytype) | yes |  | The type of the entity. Possible values are `DomainName`. |
| `Value` | string | yes | length 3..28; pattern `^([a-z][a-z0-9\-]+\|\d{12})$` | The value of the entity, such as a domain name. |

### InsightFeedbackEntityType

- Kind: enum
- The type of entity for which to submit insight feedback. Possible values are `DomainName`.

| Value | Description |
|---|---|
| `DomainName` |  |

### InsightFeedbackThumbs

- Kind: enum
- The thumbs up or thumbs down feedback for an insight. Possible values are `Up` and `Down`.

| Value | Description |
|---|---|
| `Up` |  |
| `Down` |  |

### InsightField

- Kind: structure
- Represents a field in the detailed view of an insight, returned by the `DescribeInsightDetails` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the insight field. |
| `Type` | [InsightFieldType](shapes-1.md#insightfieldtype) | yes |  | The type of the insight field. Possible values are `text` and `metric`. |
| `Value` | string | yes |  | The value of the insight field. |

### InsightFieldType

- Kind: enum
- The type of an insight field. Possible values are `text` and `metric`.

| Value | Description |
|---|---|
| `text` |  |
| `metric` |  |

### InsightPriorityLevel

- Kind: enum
- The priority level of an insight. Possible values are `CRITICAL`, `HIGH`, `MEDIUM`, and `LOW`.

| Value | Description |
|---|---|
| `CRITICAL` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |

### InsightResponseStatus

- Kind: enum
- The status of an insight response. Possible values are `SUCCESS` and `ERROR`.

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `ERROR` |  |

### InsightSortOrder

- Kind: enum
- The sort order for listing insights. Possible values are `ASC` (ascending) and `DESC` (descending).

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### InsightStatus

- Kind: enum
- The status of an insight. Possible values are `ACTIVE`, `RESOLVED`, and `DISMISSED`.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `RESOLVED` |  |
| `DISMISSED` |  |

### InsightTimeRange

- Kind: structure
- Specifies the time range for filtering insights.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | long | yes |  | The start of the time range, in epoch milliseconds. |
| `To` | long | yes |  | The end of the time range, in epoch milliseconds. |

### InsightType

- Kind: enum
- The type of an insight. Possible values are `EVENT` and `RECOMMENDATION`.

| Value | Description |
|---|---|
| `EVENT` |  |
| `RECOMMENDATION` |  |

### InstanceCountLimits

- Kind: structure
- Limits on the number of instances that can be created in OpenSearch Service for a given instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumInstanceCount` | integer | no | model default `0` | The maximum allowed number of instances. |
| `MaximumInstanceCount` | integer | no | model default `0` | The minimum allowed number of instances. |

### InstanceLimits

- Kind: structure
- Instance-related attributes that are available for a given instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCountLimits` | [InstanceCountLimits](shapes-1.md#instancecountlimits) | no |  | Limits on the number of instances that can be created for a given instance type. |

### InternalException

- Kind: structure (error, server, HTTP 500)
- Request processing failed because of an unknown error, exception, or internal failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### InvalidPaginationTokenException

- Kind: structure (error, client, HTTP 400)
- Request processing failed because you provided an invalid pagination token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### InvalidTypeException

- Kind: structure (error, client, HTTP 409)
- An exception for trying to create or access a sub-resource that's either invalid or not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### JWTOptionsInput

- Kind: structure
- The JWT authentication and authorization configuration for an Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True to enable JWT authentication and authorization for a domain. |
| `SubjectKey` | string | no | length 1..64 | Element of the JWT assertion to use for the user name. |
| `RolesKey` | string | no | length 1..64 | Element of the JWT assertion to use for roles. |
| `JwksUrl` | string | no | length 0..2048; pattern `^$\|^https://(?!(?:10\|127\|169\.254\|192\.168\|172\.(?:1[6-9]\|2[0-9]\|3[01]))\.)[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*\.[a-zA-Z]{2,}(?::[0-9]{1,5})?(?:/[a-zA-Z0-9\-._~%!$&'()*+,;=:'@]*(?:/[a-zA-Z0-9\-._~%!$&'()*+,;=:'@]*)*)?(?:\?[a-zA-Z0-9\-._~%!$&'()*+,;=:'/@?]+)?$` | The URL endpoint that hosts the JSON Web Key Set (JWKS) containing public keys used to verify JWT signatures. |
| `PublicKey` | string | no |  | Element of the JWT assertion used by the cluster to verify JWT signatures. |

### JWTOptionsOutput

- Kind: structure
- Describes the JWT options configured for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True if JWT use is enabled. |
| `SubjectKey` | string | no |  | The key used for matching the JWT subject attribute. |
| `RolesKey` | string | no |  | The key used for matching the JWT roles attribute. |
| `JwksUrl` | string | no | length 0..2048; pattern `^$\|^https://(?!(?:10\|127\|169\.254\|192\.168\|172\.(?:1[6-9]\|2[0-9]\|3[01]))\.)[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*\.[a-zA-Z]{2,}(?::[0-9]{1,5})?(?:/[a-zA-Z0-9\-._~%!$&'()*+,;=:'@]*(?:/[a-zA-Z0-9\-._~%!$&'()*+,;=:'@]*)*)?(?:\?[a-zA-Z0-9\-._~%!$&'()*+,;=:'/@?]+)?$` | The configured JWKS URL endpoint from which the cluster retrieves public keys to verify JWT requests. |
| `PublicKey` | string | no |  | The key used to verify the signature of incoming JWT requests. |

### KeyStoreAccessOption

- Kind: structure
- The configuration parameters to enable access to the key store required by the package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):iam::[0-9]+:role\/` | Role ARN to access the KeyStore Key |
| `KeyStoreAccessEnabled` | boolean | yes |  | This indicates whether Key Store access is enabled |

### LimitExceededException

- Kind: structure (error, client, HTTP 409)
- An exception for trying to create more than the allowed number of resources or sub-resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### LogPublishingOption

- Kind: structure
- Specifies whether the Amazon OpenSearch Service domain publishes the OpenSearch application and slow logs to Amazon CloudWatch. For more information, see [Monitoring OpenSearch logs with Amazon CloudWatch Logs](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createdomain-configure-slow-logs.html).<br>Note:<br>After you enable log publishing, you still have to enable the collection of slow logs using the OpenSearch REST API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsLogGroupArn` | string | no | length 20..2048; pattern `.*` | The Amazon Resource Name (ARN) of the CloudWatch Logs group to publish logs to. |
| `Enabled` | boolean | no |  | Whether the log should be published. |

### LogType

- Kind: enum
- The type of log file. Can be one of the following:<br>- INDEX_SLOW_LOGS - Index slow logs contain insert requests that took more time than the configured index query log threshold to execute.<br>- SEARCH_SLOW_LOGS - Search slow logs contain search queries that took more time than the configured search query log threshold to execute.<br>- ES_APPLICATION_LOGS - OpenSearch application logs contain information about errors and warnings raised during the operation of the service and can be useful for troubleshooting.<br>- AUDIT_LOGS - Audit logs contain records of user requests for access to the domain.

| Value | Description |
|---|---|
| `INDEX_SLOW_LOGS` |  |
| `SEARCH_SLOW_LOGS` |  |
| `ES_APPLICATION_LOGS` |  |
| `AUDIT_LOGS` |  |

### MaintenanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |

### MaintenanceType

- Kind: enum

| Value | Description |
|---|---|
| `REBOOT_NODE` |  |
| `RESTART_SEARCH_PROCESS` |  |
| `RESTART_DASHBOARD` |  |

### MasterNodeStatus

- Kind: enum

| Value | Description |
|---|---|
| `Available` |  |
| `UnAvailable` |  |

### MasterUserOptions

- Kind: structure
- Credentials for the master user for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MasterUserARN` | string | no | length 20..2048; pattern `.*` | Amazon Resource Name (ARN) for the master user. Only specify if `InternalUserDatabaseEnabled` is `false`. |
| `MasterUserName` | string | no | length 1..64; pattern `.*`; sensitive | User name for the master user. Only specify if `InternalUserDatabaseEnabled` is `true`. |
| `MasterUserPassword` | string | no | length 8..128; pattern `.*`; sensitive | Password for the master user. Only specify if `InternalUserDatabaseEnabled` is `true`. |

### MigrationError

- Kind: structure
- Contains error details for a migration that failed or completed with errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The error code identifying the type of failure. |
| `message` | string | no |  | A human-readable description of the error. |

### MigrationSource

- Kind: structure
- The source configuration for a migration, specifying the data source from which to export saved objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasourceArn` | string | yes | length 20..2048; pattern `.*` | The Amazon Resource Name (ARN) of the data source to migrate saved objects from. |

### MigrationSummary

- Kind: structure
- A summary of a migration job, including its status and progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `migrationId` | string | no |  | The unique identifier of the migration job. |
| `status` | string | no |  | The current status of the migration job. |
| `applicationId` | string | no | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch application associated with the migration. |
| `source` | [MigrationSource](shapes-1.md#migrationsource) | no |  | The source configuration for the migration. |
| `exportedCount` | integer | no | model default `0` | The number of saved objects exported from the source data source. |
| `importedCount` | integer | no | model default `0` | The number of saved objects successfully imported into the target workspace. |
| `error` | [MigrationError](shapes-1.md#migrationerror) | no |  | Error details if the migration failed or completed with errors. |
| `createdAt` | timestamp | no |  | The date and time when the migration job was created. |
| `updatedAt` | timestamp | no |  | The date and time when the migration job was last updated. |

### MigrationWorkspace

- Kind: structure
- The target workspace configuration for a migration. You can specify an existing workspace by ID or request creation of a new workspace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workspaceId` | string | no |  | The unique identifier of an existing workspace to use as the migration target. Specify either this parameter or `createWorkspace`. |
| `createWorkspace` | boolean | no |  | Specifies whether to create a new workspace as the migration target. If `true`, you must also specify `name`. |
| `name` | string | no |  | The name of the new workspace to create. Required when `createWorkspace` is `true`. |
| `type` | string | no |  | The type of the new workspace to create. |

### NaturalLanguageQueryGenerationCurrentState

- Kind: enum

| Value | Description |
|---|---|
| `NOT_ENABLED` |  |
| `ENABLE_COMPLETE` |  |
| `ENABLE_IN_PROGRESS` |  |
| `ENABLE_FAILED` |  |
| `DISABLE_COMPLETE` |  |
| `DISABLE_IN_PROGRESS` |  |
| `DISABLE_FAILED` |  |

### NaturalLanguageQueryGenerationDesiredState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### NaturalLanguageQueryGenerationOptionsInput

- Kind: structure
- Container for parameters required to enable the natural language query generation feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DesiredState` | [NaturalLanguageQueryGenerationDesiredState](shapes-1.md#naturallanguagequerygenerationdesiredstate) | no |  | The desired state of the natural language query generation feature. Valid values are ENABLED and DISABLED. |

### NaturalLanguageQueryGenerationOptionsOutput

- Kind: structure
- Container for parameters representing the state of the natural language query generation feature on the specified domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DesiredState` | [NaturalLanguageQueryGenerationDesiredState](shapes-1.md#naturallanguagequerygenerationdesiredstate) | no |  | The desired state of the natural language query generation feature. Valid values are ENABLED and DISABLED. |
| `CurrentState` | [NaturalLanguageQueryGenerationCurrentState](shapes-1.md#naturallanguagequerygenerationcurrentstate) | no |  | The current state of the natural language query generation feature, indicating completion, in progress, or failure. |

### NodeOptionsNodeType

- Kind: enum

| Value | Description |
|---|---|
| `coordinator` |  |

### NodeStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `StandBy` |  |
| `NotAvailable` |  |

### NodeToNodeEncryptionOptions

- Kind: structure
- Enables or disables node-to-node encryption. For more information, see [Node-to-node encryption for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/ntn.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True to enable node-to-node encryption. |

### NodeType

- Kind: enum

| Value | Description |
|---|---|
| `Data` |  |
| `Ultrawarm` |  |
| `Master` |  |
| `Warm` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
