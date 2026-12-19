---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-quicksetup/service/2018-05-10/ssm-quicksetup-2018-05-10.json
---

# AWS Systems Manager QuickSetup data types (ssm-quicksetup)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ssm-quicksetup`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-quicksetup/service/2018-05-10/ssm-quicksetup-2018-05-10.json#L4-L16 (shape `AccessDeniedException`, lines 4-16 of the model file, verbatim):

```json
    "com.amazonaws.ssmquicksetup#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The requester has insufficient permissions to perform the operation.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The requester has insufficient permissions to perform the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConfigurationDefinition

- Kind: structure
- The definition of a Quick Setup configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,200}$` | The type of the Quick Setup configuration. |
| `Parameters` | map<string, string> | yes |  | A list of key-value pairs containing the required parameters for the configuration type. |
| `TypeVersion` | string | no | length 1..128 | The version of the Quick Setup type used. |
| `LocalDeploymentExecutionRoleName` | string | no | pattern `^[\w+=,.@-]{1,64}$` | The name of the IAM role used to deploy local configurations. |
| `LocalDeploymentAdministrationRoleArn` | string | no |  | The ARN of the IAM role used to administrate local configuration deployments. |
| `Id` | string | no |  | The ID of the configuration definition. |

### ConfigurationDefinitionInput

- Kind: structure
- Defines the preferences and options for a configuration definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,200}$` | The type of the Quick Setup configuration. |
| `Parameters` | map<string, string> | yes |  | The parameters for the configuration definition type. Parameters for configuration definitions vary based the configuration type. The following tables outline the parameters for each configuration type.<br>OpsCenter (Type: Amazon Web ServicesQuickSetupType-SSMOpsCenter)<br>- `DelegatedAccountId`<br>- Description: (Required) The ID of the delegated administrator account.<br>- `TargetOrganizationalUnits`<br>- Description: (Required) A comma separated list of organizational units (OUs) you want to deploy the configuration to.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to.<br>Resource Scheduler (Type: Amazon Web ServicesQuickSetupType-Scheduler)<br>- `TargetTagKey`<br>- Description: (Required) The tag key assigned to the instances you want to target.<br>- `TargetTagValue`<br>- Description: (Required) The value of the tag key assigned to the instances you want to target.<br>- `ICalendarString`<br>- Description: (Required) An iCalendar formatted string containing the schedule you want Change Manager to use.<br>- `TargetAccounts`<br>- Description: (Optional) The ID of the Amazon Web Services account initiating the configuration deployment. You only need to provide a value for this parameter if you want to deploy the configuration locally. A value must be provided for either `TargetAccounts` or `TargetOrganizationalUnits`.<br>- `TargetOrganizationalUnits`<br>- Description: (Optional) A comma separated list of organizational units (OUs) you want to deploy the configuration to.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to.<br>Default Host Management Configuration (Type: Amazon Web ServicesQuickSetupType-DHMC)<br>- `UpdateSSMAgent`<br>- Description: (Optional) A boolean value that determines whether the SSM Agent is updated on the target instances every 2 weeks. The default value is "`true`".<br>- `TargetOrganizationalUnits`<br>- Description: (Required) A comma separated list of organizational units (OUs) you want to deploy the configuration to.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to.<br>Resource Explorer (Type: Amazon Web ServicesQuickSetupType-ResourceExplorer)<br>- `SelectedAggregatorRegion`<br>- Description: (Required) The Amazon Web Services Region where you want to create the aggregator index.<br>- `ReplaceExistingAggregator`<br>- Description: (Required) A boolean value that determines whether to demote an existing aggregator if it is in a Region that differs from the value you specify for the `SelectedAggregatorRegion`.<br>- `TargetOrganizationalUnits`<br>- Description: (Required) A comma separated list of organizational units (OUs) you want to deploy the configuration to.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to.<br>Change Manager (Type: Amazon Web ServicesQuickSetupType-SSMChangeMgr)<br>- `DelegatedAccountId`<br>- Description: (Required) The ID of the delegated administrator account.<br>- `JobFunction`<br>- Description: (Required) The name for the Change Manager job function.<br>- `PermissionType`<br>- Description: (Optional) Specifies whether you want to use default administrator permissions for the job function role, or provide a custom IAM policy. The valid values are `CustomPermissions` and `AdminPermissions`. The default value for the parameter is `CustomerPermissions`.<br>- `CustomPermissions`<br>- Description: (Optional) A JSON string containing the IAM policy you want your job function to use. You must provide a value for this parameter if you specify `CustomPermissions` for the `PermissionType` parameter.<br>- `TargetOrganizationalUnits`<br>- Description: (Required) A comma separated list of organizational units (OUs) you want to deploy the configuration to.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to.<br>DevOps Guru (Type: Amazon Web ServicesQuickSetupType-DevOpsGuru)<br>- `AnalyseAllResources`<br>- Description: (Optional) A boolean value that determines whether DevOps Guru analyzes all CloudFormation stacks in the account. The default value is "`false`".<br>- `EnableSnsNotifications`<br>- Description: (Optional) A boolean value that determines whether DevOps Guru sends notifications when an insight is created. The default value is "`true`".<br>- `EnableSsmOpsItems`<br>- Description: (Optional) A boolean value that determines whether DevOps Guru creates an OpsCenter OpsItem when an insight is created. The default value is "`true`".<br>- `EnableDriftRemediation`<br>- Description: (Optional) A boolean value that determines whether a drift remediation schedule is used. The default value is "`false`".<br>- `RemediationSchedule`<br>- Description: (Optional) A rate expression that defines the schedule for drift remediation. The valid values are `rate(30 days)`, `rate(14 days)`, `rate(1 days)`, and `none`. The default value is "`none`".<br>- `TargetAccounts`<br>- Description: (Optional) The ID of the Amazon Web Services account initiating the configuration deployment. You only need to provide a value for this parameter if you want to deploy the configuration locally. A value must be provided for either `TargetAccounts` or `TargetOrganizationalUnits`.<br>- `TargetOrganizationalUnits`<br>- Description: (Optional) A comma separated list of organizational units (OUs) you want to deploy the configuration to.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to.<br>Conformance Packs (Type: Amazon Web ServicesQuickSetupType-CFGCPacks)<br>- `DelegatedAccountId`<br>- Description: (Optional) The ID of the delegated administrator account. This parameter is required for Organization deployments.<br>- `RemediationSchedule`<br>- Description: (Optional) A rate expression that defines the schedule for drift remediation. The valid values are `rate(30 days)`, `rate(14 days)`, `rate(2 days)`, and `none`. The default value is "`none`".<br>- `CPackNames`<br>- Description: (Required) A comma separated list of Config conformance packs.<br>- `TargetAccounts`<br>- Description: (Optional) The ID of the Amazon Web Services account initiating the configuration deployment. You only need to provide a value for this parameter if you want to deploy the configuration locally. A value must be provided for either `TargetAccounts` or `TargetOrganizationalUnits`.<br>- `TargetOrganizationalUnits`<br>- Description: (Optional) The ID of the root of your Organization. This configuration type doesn't currently support choosing specific OUs. The configuration will be deployed to all the OUs in the Organization.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to.<br>Config Recording (Type: Amazon Web ServicesQuickSetupType-CFGRecording)<br>- `RecordAllResources`<br>- Description: (Optional) A boolean value that determines whether all supported resources are recorded. The default value is "`true`".<br>- `ResourceTypesToRecord`<br>- Description: (Optional) A comma separated list of resource types you want to record.<br>- `RecordGlobalResourceTypes`<br>- Description: (Optional) A boolean value that determines whether global resources are recorded with all resource configurations. The default value is "`false`".<br>- `GlobalResourceTypesRegion`<br>- Description: (Optional) Determines the Amazon Web Services Region where global resources are recorded.<br>- `UseCustomBucket`<br>- Description: (Optional) A boolean value that determines whether a custom Amazon S3 bucket is used for delivery. The default value is "`false`".<br>- `DeliveryBucketName`<br>- Description: (Optional) The name of the Amazon S3 bucket you want Config to deliver configuration snapshots and configuration history files to.<br>- `DeliveryBucketPrefix`<br>- Description: (Optional) The key prefix you want to use in the custom Amazon S3 bucket.<br>- `NotificationOptions`<br>- Description: (Optional) Determines the notification configuration for the recorder. The valid values are `NoStreaming`, `UseExistingTopic`, and `CreateTopic`. The default value is `NoStreaming`.<br>- `CustomDeliveryTopicAccountId`<br>- Description: (Optional) The ID of the Amazon Web Services account where the Amazon SNS topic you want to use for notifications resides. You must specify a value for this parameter if you use the `UseExistingTopic` notification option.<br>- `CustomDeliveryTopicName`<br>- Description: (Optional) The name of the Amazon SNS topic you want to use for notifications. You must specify a value for this parameter if you use the `UseExistingTopic` notification option.<br>- `RemediationSchedule`<br>- Description: (Optional) A rate expression that defines the schedule for drift remediation. The valid values are `rate(30 days)`, `rate(7 days)`, `rate(1 days)`, and `none`. The default value is "`none`".<br>- `TargetAccounts`<br>- Description: (Optional) The ID of the Amazon Web Services account initiating the configuration deployment. You only need to provide a value for this parameter if you want to deploy the configuration locally. A value must be provided for either `TargetAccounts` or `TargetOrganizationalUnits`.<br>- `TargetOrganizationalUnits`<br>- Description: (Optional) The ID of the root of your Organization. This configuration type doesn't currently support choosing specific OUs. The configuration will be deployed to all the OUs in the Organization.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to.<br>Host Management (Type: Amazon Web ServicesQuickSetupType-SSMHostMgmt)<br>- `UpdateSSMAgent`<br>- Description: (Optional) A boolean value that determines whether the SSM Agent is updated on the target instances every 2 weeks. The default value is "`true`".<br>- `UpdateEc2LaunchAgent`<br>- Description: (Optional) A boolean value that determines whether the EC2 Launch agent is updated on the target instances every month. The default value is "`false`".<br>- `CollectInventory`<br>- Description: (Optional) A boolean value that determines whether the EC2 Launch agent is updated on the target instances every month. The default value is "`true`".<br>- `ScanInstances`<br>- Description: (Optional) A boolean value that determines whether the target instances are scanned daily for available patches. The default value is "`true`".<br>- `InstallCloudWatchAgent`<br>- Description: (Optional) A boolean value that determines whether the Amazon CloudWatch agent is installed on the target instances. The default value is "`false`".<br>- `UpdateCloudWatchAgent`<br>- Description: (Optional) A boolean value that determines whether the Amazon CloudWatch agent is updated on the target instances every month. The default value is "`false`".<br>- `IsPolicyAttachAllowed`<br>- Description: (Optional) A boolean value that determines whether Quick Setup attaches policies to instances profiles already associated with the target instances. The default value is "`false`".<br>- `TargetType`<br>- Description: (Optional) Determines how instances are targeted for local account deployments. Don't specify a value for this parameter if you're deploying to OUs. The valid values are `*`, `InstanceIds`, `ResourceGroups`, and `Tags`. Use `*` to target all instances in the account.<br>- `TargetInstances`<br>- Description: (Optional) A comma separated list of instance IDs. You must provide a value for this parameter if you specify `InstanceIds` for the `TargetType` parameter.<br>- `TargetTagKey`<br>- Description: (Optional) The tag key assigned to the instances you want to target. You must provide a value for this parameter if you specify `Tags` for the `TargetType` parameter.<br>- `TargetTagValue`<br>- Description: (Optional) The value of the tag key assigned to the instances you want to target. You must provide a value for this parameter if you specify `Tags` for the `TargetType` parameter.<br>- `ResourceGroupName`<br>- Description: (Optional) The name of the resource group associated with the instances you want to target. You must provide a value for this parameter if you specify `ResourceGroups` for the `TargetType` parameter.<br>- `TargetAccounts`<br>- Description: (Optional) The ID of the Amazon Web Services account initiating the configuration deployment. You only need to provide a value for this parameter if you want to deploy the configuration locally. A value must be provided for either `TargetAccounts` or `TargetOrganizationalUnits`.<br>- `TargetOrganizationalUnits`<br>- Description: (Optional) A comma separated list of organizational units (OUs) you want to deploy the configuration to.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to.<br>Distributor (Type: Amazon Web ServicesQuickSetupType-Distributor)<br>- `PackagesToInstall`<br>- Description: (Required) A comma separated list of packages you want to install on the target instances. The valid values are `AWSEFSTools`, `AWSCWAgent`, and `AWSEC2LaunchAgent`.<br>- `RemediationSchedule`<br>- Description: (Optional) A rate expression that defines the schedule for drift remediation. The valid values are `rate(30 days)`, `rate(14 days)`, `rate(2 days)`, and `none`. The default value is "`rate(30 days)`".<br>- `IsPolicyAttachAllowed`<br>- Description: (Optional) A boolean value that determines whether Quick Setup attaches policies to instances profiles already associated with the target instances. The default value is "`false`".<br>- `TargetType`<br>- Description: (Optional) Determines how instances are targeted for local account deployments. Don't specify a value for this parameter if you're deploying to OUs. The valid values are `*`, `InstanceIds`, `ResourceGroups`, and `Tags`. Use `*` to target all instances in the account.<br>- `TargetInstances`<br>- Description: (Optional) A comma separated list of instance IDs. You must provide a value for this parameter if you specify `InstanceIds` for the `TargetType` parameter.<br>- `TargetTagKey`<br>- Description: (Required) The tag key assigned to the instances you want to target. You must provide a value for this parameter if you specify `Tags` for the `TargetType` parameter.<br>- `TargetTagValue`<br>- Description: (Required) The value of the tag key assigned to the instances you want to target. You must provide a value for this parameter if you specify `Tags` for the `TargetType` parameter.<br>- `ResourceGroupName`<br>- Description: (Required) The name of the resource group associated with the instances you want to target. You must provide a value for this parameter if you specify `ResourceGroups` for the `TargetType` parameter.<br>- `TargetAccounts`<br>- Description: (Optional) The ID of the Amazon Web Services account initiating the configuration deployment. You only need to provide a value for this parameter if you want to deploy the configuration locally. A value must be provided for either `TargetAccounts` or `TargetOrganizationalUnits`.<br>- `TargetOrganizationalUnits`<br>- Description: (Optional) A comma separated list of organizational units (OUs) you want to deploy the configuration to.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to.<br>Patch Policy (Type: Amazon Web ServicesQuickSetupType-PatchPolicy)<br>- `PatchPolicyName`<br>- Description: (Required) A name for the patch policy. The value you provide is applied to target Amazon EC2 instances as a tag.<br>- `SelectedPatchBaselines`<br>- Description: (Required) An array of JSON objects containing the information for the patch baselines to include in your patch policy.<br>- `PatchBaselineUseDefault`<br>- Description: (Optional) A boolean value that determines whether the selected patch baselines are all Amazon Web Services provided.<br>- `ConfigurationOptionsPatchOperation`<br>- Description: (Optional) Determines whether target instances scan for available patches, or scan and install available patches. The valid values are `Scan` and `ScanAndInstall`. The default value for the parameter is `Scan`.<br>- `ConfigurationOptionsScanValue`<br>- Description: (Optional) A cron expression that is used as the schedule for when instances scan for available patches.<br>- `ConfigurationOptionsInstallValue`<br>- Description: (Optional) A cron expression that is used as the schedule for when instances install available patches.<br>- `ConfigurationOptionsScanNextInterval`<br>- Description: (Optional) A boolean value that determines whether instances should scan for available patches at the next cron interval. The default value is "`false`".<br>- `ConfigurationOptionsInstallNextInterval`<br>- Description: (Optional) A boolean value that determines whether instances should scan for available patches at the next cron interval. The default value is "`false`".<br>- `RebootOption`<br>- Description: (Optional) Determines whether instances are rebooted after patches are installed. Valid values are `RebootIfNeeded` and `NoReboot`.<br>- `IsPolicyAttachAllowed`<br>- Description: (Optional) A boolean value that determines whether Quick Setup attaches policies to instances profiles already associated with the target instances. The default value is "`false`".<br>- `OutputLogEnableS3`<br>- Description: (Optional) A boolean value that determines whether command output logs are sent to Amazon S3.<br>- `OutputS3Location`<br>- Description: (Optional) A JSON string containing information about the Amazon S3 bucket where you want to store the output details of the request.<br>- `OutputS3BucketRegion`<br>- Description: (Optional) The Amazon Web Services Region where the Amazon S3 bucket you want Config to deliver command output to is located.<br>- `OutputS3BucketName`<br>- Description: (Optional) The name of the Amazon S3 bucket you want Config to deliver command output to.<br>- `OutputS3KeyPrefix`<br>- Description: (Optional) The key prefix you want to use in the custom Amazon S3 bucket.<br>- `TargetType`<br>- Description: (Optional) Determines how instances are targeted for local account deployments. Don't specify a value for this parameter if you're deploying to OUs. The valid values are `*`, `InstanceIds`, `ResourceGroups`, and `Tags`. Use `*` to target all instances in the account.<br>- `TargetInstances`<br>- Description: (Optional) A comma separated list of instance IDs. You must provide a value for this parameter if you specify `InstanceIds` for the `TargetType` parameter.<br>- `TargetTagKey`<br>- Description: (Required) The tag key assigned to the instances you want to target. You must provide a value for this parameter if you specify `Tags` for the `TargetType` parameter.<br>- `TargetTagValue`<br>- Description: (Required) The value of the tag key assigned to the instances you want to target. You must provide a value for this parameter if you specify `Tags` for the `TargetType` parameter.<br>- `ResourceGroupName`<br>- Description: (Required) The name of the resource group associated with the instances you want to target. You must provide a value for this parameter if you specify `ResourceGroups` for the `TargetType` parameter.<br>- `TargetAccounts`<br>- Description: (Optional) The ID of the Amazon Web Services account initiating the configuration deployment. You only need to provide a value for this parameter if you want to deploy the configuration locally. A value must be provided for either `TargetAccounts` or `TargetOrganizationalUnits`.<br>- `TargetOrganizationalUnits`<br>- Description: (Optional) A comma separated list of organizational units (OUs) you want to deploy the configuration to.<br>- `TargetRegions`<br>- Description: (Required) A comma separated list of Amazon Web Services Regions you want to deploy the configuration to. |
| `TypeVersion` | string | no | length 1..128 | The version of the Quick Setup type to use. |
| `LocalDeploymentExecutionRoleName` | string | no | pattern `^[\w+=,.@-]{1,64}$` | The name of the IAM role used to deploy local configurations. |
| `LocalDeploymentAdministrationRoleArn` | string | no |  | The ARN of the IAM role used to administrate local configuration deployments. |

### ConfigurationDefinitionSummary

- Kind: structure
- A summarized definition of a Quick Setup configuration definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The ID of the configuration definition. |
| `Type` | string | no |  | The type of the Quick Setup configuration used by the configuration definition. |
| `TypeVersion` | string | no |  | The version of the Quick Setup type used by the configuration definition. |
| `FirstClassParameters` | map<string, string> | no |  | The common parameters and values for the configuration definition. |

### ConfigurationManagerSummary

- Kind: structure
- A summary of a Quick Setup configuration manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagerArn` | string | yes |  | The ARN of the Quick Setup configuration. |
| `Description` | string | no |  | The description of the configuration. |
| `Name` | string | no |  | The name of the configuration |
| `StatusSummaries` | list<[StatusSummary](shapes-1.md#statussummary)> | no |  | Summaries of the state of the configuration manager. These summaries include an aggregate of the statuses from the configuration definition associated with the configuration manager. This includes deployment statuses, association statuses, drift statuses, health checks, and more. |
| `ConfigurationDefinitionSummaries` | list<[ConfigurationDefinitionSummary](shapes-1.md#configurationdefinitionsummary)> | no |  | A summary of the Quick Setup configuration definition. |

### ConfigurationSummary

- Kind: structure
- Details for a Quick Setup configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | A service generated identifier for the configuration. |
| `ManagerArn` | string | no |  | The ARN of the configuration manager. |
| `ConfigurationDefinitionId` | string | no |  | The ID of the configuration definition. |
| `Type` | string | no |  | The type of the Quick Setup configuration. |
| `TypeVersion` | string | no |  | The version of the Quick Setup type used. |
| `Region` | string | no |  | The Amazon Web Services Region where the configuration was deployed. |
| `Account` | string | no |  | The ID of the Amazon Web Services account where the configuration was deployed. |
| `CreatedAt` | timestamp | no |  | The datetime stamp when the configuration was created. |
| `FirstClassParameters` | map<string, string> | no |  | The common parameters and values for the configuration definition. |
| `StatusSummaries` | list<[StatusSummary](shapes-1.md#statussummary)> | no |  | A summary of the state of the configuration manager. This includes deployment statuses, association statuses, drift statuses, health checks, and more. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Another request is being processed. Wait a few minutes and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Filter

- Kind: structure
- A key-value pair to filter results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length ..128; pattern `^[A-Za-z0-9+=@_\/\s-]*$` | The key for the filter. |
| `Values` | list<string> | yes |  | The values for the filter keys. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An error occurred on the server side.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### QuickSetupTypeOutput

- Kind: structure
- Information about the Quick Setup type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The type of the Quick Setup configuration. |
| `LatestVersion` | string | no |  | The latest version number of the configuration. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource couldn't be found. Check the ID or name and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceSettings

- Kind: structure
- Settings configured for Quick Setup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplorerEnablingRoleArn` | string | no |  | The IAM role used to enable Explorer. |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `INITIALIZING` |  |
| `DEPLOYING` |  |
| `SUCCEEDED` |  |
| `DELETING` |  |
| `STOPPING` |  |
| `FAILED` |  |
| `STOPPED` |  |
| `DELETE_FAILED` |  |
| `STOP_FAILED` |  |
| `NONE` |  |

### StatusSummary

- Kind: structure
- A summarized description of the status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusType` | [StatusType](shapes-1.md#statustype) | yes |  | The type of a status summary. |
| `Status` | [Status](shapes-1.md#status) | no |  | The current status. |
| `StatusMessage` | string | no |  | When applicable, returns an informational message relevant to the current status and status type of the status summary object. We don't recommend implementing parsing logic around this value since the messages returned can vary in format. |
| `LastUpdatedAt` | timestamp | yes |  | The datetime stamp when the status was last updated. |
| `StatusDetails` | map<string, string> | no |  | Details about the status. |

### StatusType

- Kind: enum

| Value | Description |
|---|---|
| `Deployment` |  |
| `AsyncExecutions` |  |

### TagEntry

- Kind: structure
- Key-value pairs of metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^[A-Za-z0-9 _=@:.+-/]+$` | The key for the tag. |
| `Value` | string | no | length ..256; pattern `^[A-Za-z0-9 _=@:.+-/]+$` | The value for the tag. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request or operation exceeds the maximum allowed request rate per Amazon Web Services account and Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request is invalid. Verify the values provided for the request parameters are accurate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-quicksetup/service/2018-05-10/ssm-quicksetup-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
