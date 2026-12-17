---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json
---

# AWS Config data types (config-service) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `config-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json#L12739-L12749 (shape `RemediationTargetType`, lines 12739-12749 of the model file, verbatim):

```json
    "com.amazonaws.configservice#RemediationTargetType": {
      "type": "enum",
      "members": {
        "SSM_DOCUMENT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SSM_DOCUMENT"
          }
        }
      }
    },
```

## Options / Props

### AggregateResourceIdentifier

- Kind: structure
- The details that identify a resource that is collected by Config aggregator, including the resource type, ID, (if available) the custom resource name, the source account, and source region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceAccountId` | string | yes | pattern `^\d{12}$` | The 12-digit account ID of the source account. |
| `SourceRegion` | string | yes | length 1..64 | The source region where data is aggregated. |
| `ResourceId` | string | yes | length 1..768 | The ID of the Amazon Web Services resource. |
| `ResourceType` | [ResourceType](shapes-2.md#resourcetype) | yes |  | The type of the Amazon Web Services resource. |
| `ResourceName` | string | no |  | The name of the Amazon Web Services resource. |

### BaseConfigurationItem

- Kind: structure
- The detailed configurations of a specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | no |  | The version number of the resource configuration. |
| `accountId` | string | no | pattern `^\d{12}$` | The 12-digit Amazon Web Services account ID associated with the resource. |
| `configurationItemCaptureTime` | timestamp | no |  | The time when the recording of configuration changes was initiated for the resource. |
| `configurationItemStatus` | [ConfigurationItemStatus](shapes-1.md#configurationitemstatus) | no |  | The configuration item status. Valid values include:<br>- OK – The resource configuration has been updated.<br>- ResourceDiscovered – The resource was newly discovered.<br>- ResourceNotRecorded – The resource was discovered, but its configuration was not recorded since the recorder doesn't record resources of this type.<br>- ResourceDeleted – The resource was deleted<br>- ResourceDeletedNotRecorded – The resource was deleted, but its configuration was not recorded since the recorder doesn't record resources of this type. |
| `configurationStateId` | string | no |  | An identifier that indicates the ordering of the configuration items of a resource. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The type of Amazon Web Services resource. |
| `resourceId` | string | no | length 1..768 | The ID of the resource (for example., sg-xxxxxx). |
| `resourceName` | string | no |  | The custom name of the resource, if available. |
| `awsRegion` | string | no | length 1..64 | The region where the resource resides. |
| `availabilityZone` | string | no |  | The Availability Zone associated with the resource. |
| `resourceCreationTime` | timestamp | no |  | The time stamp when the resource was created. |
| `configuration` | string | no |  | A JSON-encoded string that contains the contents for the resource configuration. This string needs to be deserialized using `json.loads()` before you can access the contents. |
| `supplementaryConfiguration` | map<string, string> | no |  | A string to string map that contains additional contents for the resource configuration.Config returns this field for certain resource types to supplement the information returned for the `configuration` field.<br>This string needs to be deserialized using `json.loads()` before you can access the contents. |
| `recordingFrequency` | [RecordingFrequency](shapes-2.md#recordingfrequency) | no |  | The recording frequency that Config uses to record configuration changes for the resource.<br>Note:<br>This field only appears in the API response when `DAILY` recording is enabled for a resource type. If this field is not present, `CONTINUOUS` recording is enabled for that resource type. For more information on daily recording and continuous recording, see [Recording Frequency](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html#select-resources-recording-frequency) in the Config Developer Guide. |
| `configurationItemDeliveryTime` | timestamp | no |  | The time when configuration changes for the resource were delivered.<br>Note:<br>This field is optional and is not guaranteed to be present in a configuration item (CI). If you are using daily recording, this field will be populated. However, if you are using continuous recording, this field will be omitted since the delivery time is instantaneous as the CI is available right away. For more information on daily recording and continuous recording, see [Recording Frequency](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html#select-resources-recording-frequency) in the Config Developer Guide. |

### ConfigRule

- Kind: structure
- Config rules evaluate the configuration settings of your Amazon Web Services resources. A rule can run when Config detects a configuration change to an Amazon Web Services resource or at a periodic frequency that you choose (for example, every 24 hours). There are two types of rules: Config Managed Rules and Config Custom Rules.<br>Config Managed Rules are predefined, customizable rules created by Config. For a list of managed rules, see [List of Config Managed Rules](https://docs.aws.amazon.com/config/latest/developerguide/managed-rules-by-aws-config.html).<br>Config Custom Rules are rules that you create from scratch. There are two ways to create Config custom rules: with Lambda functions ([Lambda Developer Guide](https://docs.aws.amazon.com/config/latest/developerguide/gettingstarted-concepts.html#gettingstarted-concepts-function)) and with Guard ([Guard GitHub Repository](https://github.com/aws-cloudformation/cloudformation-guard)), a policy-as-code language. Config custom rules created with Lambda are called Config Custom Lambda Rules and Config custom rules created with Guard are called Config Custom Policy Rules.<br>For more information about developing and using Config rules, see [Evaluating Resource with Config Rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config.html) in the Config Developer Guide.<br>Note:<br>You can use the Amazon Web Services CLI and Amazon Web Services SDKs if you want to create a rule that triggers evaluations for your resources when Config delivers the configuration snapshot. For more information, see ConfigSnapshotDeliveryProperties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | no | length 1..128; pattern `\S` | The name that you assign to the Config rule. The name is required if you are adding a new rule. |
| `ConfigRuleArn` | string | no | length 1..256 | The Amazon Resource Name (ARN) of the Config rule. |
| `ConfigRuleId` | string | no | length 1..64 | The ID of the Config rule. |
| `Description` | string | no | length 0..256 | The description that you provide for the Config rule. |
| `Scope` | [Scope](shapes-2.md#scope) | no |  | Defines which resources can trigger an evaluation for the rule. The scope can include one or more resource types, a combination of one resource type and one resource ID, or a combination of a tag key and value. Specify a scope to constrain the resources that can trigger an evaluation for the rule. If you do not specify a scope, evaluations are triggered when any resource in the recording group changes. |
| `Source` | [Source](shapes-2.md#source) | yes |  | Provides the rule owner (`Amazon Web Services` for managed rules, `CUSTOM_POLICY` for Custom Policy rules, and `CUSTOM_LAMBDA` for Custom Lambda rules), the rule identifier, and the notifications that cause the function to evaluate your Amazon Web Services resources. |
| `InputParameters` | string | no | length 1..1024 | A string, in JSON format, that is passed to the Config rule Lambda function. |
| `MaximumExecutionFrequency` | [MaximumExecutionFrequency](shapes-1.md#maximumexecutionfrequency) | no |  | The maximum frequency with which Config runs evaluations for a rule. You can specify a value for `MaximumExecutionFrequency` when:<br>- This is for an Config managed rule that is triggered at a periodic frequency.<br>- Your custom rule is triggered when Config delivers the configuration snapshot. For more information, see ConfigSnapshotDeliveryProperties.<br>Note:<br>By default, rules with a periodic trigger are evaluated every 24 hours. To change the frequency, specify a valid value for the `MaximumExecutionFrequency` parameter. |
| `ConfigRuleState` | [ConfigRuleState](shapes-1.md#configrulestate) | no |  | Indicates whether the Config rule is active or is currently being deleted by Config. It can also indicate the evaluation status for the Config rule.<br>Config sets the state of the rule to `EVALUATING` temporarily after you use the `StartConfigRulesEvaluation` request to evaluate your resources against the Config rule.<br>Config sets the state of the rule to `DELETING_RESULTS` temporarily after you use the `DeleteEvaluationResults` request to delete the current evaluation results for the Config rule.<br>Config temporarily sets the state of a rule to `DELETING` after you use the `DeleteConfigRule` request to delete the rule. After Config deletes the rule, the rule and all of its evaluations are erased and are no longer available. |
| `CreatedBy` | string | no | length 1..256 | Service principal name of the service that created the rule.<br>Note:<br>The field is populated only if the service-linked rule is created by a service. The field is empty if you create your own rule. |
| `EvaluationModes` | list<[EvaluationModeConfiguration](shapes-1.md#evaluationmodeconfiguration)> | no |  | The modes the Config rule can be evaluated in. The valid values are distinct objects. By default, the value is Detective evaluation mode only. |
| `RuleEvaluationVisibility` | [RuleEvaluationVisibility](shapes-2.md#ruleevaluationvisibility) | no |  | Indicates whether you can get Evaluations for the Config rule. You can get Evaluations for the Amazon Web Services Config rule if this value is `EXTERNAL`. You cannot get Evaluations for the Amazon Web Services Config rule if this value is `INTERNAL`. |

### ConfigurationItem

- Kind: structure
- A list that contains detailed configurations of a specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | no |  | The version number of the resource configuration. |
| `accountId` | string | no | pattern `^\d{12}$` | The 12-digit Amazon Web Services account ID associated with the resource. |
| `configurationItemCaptureTime` | timestamp | no |  | The time when the recording of configuration changes was initiated for the resource. |
| `configurationItemStatus` | [ConfigurationItemStatus](shapes-1.md#configurationitemstatus) | no |  | The configuration item status. Valid values include:<br>- OK – The resource configuration has been updated<br>- ResourceDiscovered – The resource was newly discovered<br>- ResourceNotRecorded – The resource was discovered but its configuration was not recorded since the recorder doesn't record resources of this type<br>- ResourceDeleted – The resource was deleted<br>- ResourceDeletedNotRecorded – The resource was deleted but its configuration was not recorded since the recorder doesn't record resources of this type |
| `configurationStateId` | string | no |  | An identifier that indicates the ordering of the configuration items of a resource. |
| `configurationItemMD5Hash` | string | no |  | Unique MD5 hash that represents the configuration item's state.<br>You can use MD5 hash to compare the states of two or more configuration items that are associated with the same resource. |
| `arn` | string | no |  | Amazon Resource Name (ARN) associated with the resource. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The type of Amazon Web Services resource. |
| `resourceId` | string | no | length 1..768 | The ID of the resource (for example, `sg-xxxxxx`). |
| `resourceName` | string | no |  | The custom name of the resource, if available. |
| `awsRegion` | string | no | length 1..64 | The region where the resource resides. |
| `availabilityZone` | string | no |  | The Availability Zone associated with the resource. |
| `resourceCreationTime` | timestamp | no |  | The time stamp when the resource was created. |
| `tags` | map<string, string> | no |  | A mapping of key value tags associated with the resource. |
| `relatedEvents` | list<string> | no |  | A list of CloudTrail event IDs.<br>A populated field indicates that the current configuration was initiated by the events recorded in the CloudTrail log. For more information about CloudTrail, see [What Is CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/what_is_cloud_trail_top_level.html).<br>An empty field indicates that the current configuration was not initiated by any event. As of Version 1.3, the relatedEvents field is empty. You can access the [LookupEvents API](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_LookupEvents.html) in the CloudTrail API Reference to retrieve the events for the resource. |
| `relationships` | list<[Relationship](shapes-2.md#relationship)> | no |  | A list of related Amazon Web Services resources. |
| `configuration` | string | no |  | A JSON-encoded string that contains the contents for the resource configuration. This string needs to be deserialized using `json.loads()` before you can access the contents. |
| `supplementaryConfiguration` | map<string, string> | no |  | A string to string map that contains additional contents for the resource configuration.Config returns this field for certain resource types to supplement the information returned for the `configuration` field.<br>This string to string map needs to be deserialized using `json.loads()` before you can accessing the contents. |
| `recordingFrequency` | [RecordingFrequency](shapes-2.md#recordingfrequency) | no |  | The recording frequency that Config uses to record configuration changes for the resource.<br>Note:<br>This field only appears in the API response when `DAILY` recording is enabled for a resource type. If this field is not present, `CONTINUOUS` recording is enabled for that resource type. For more information on daily recording and continuous recording, see [Recording Frequency](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html#select-resources-recording-frequency) in the Config Developer Guide. |
| `configurationItemDeliveryTime` | timestamp | no |  | The time when configuration changes for the resource were delivered.<br>Note:<br>This field is optional and is not guaranteed to be present in a configuration item (CI). If you are using daily recording, this field will be populated. However, if you are using continuous recording, this field will be omitted since the delivery time is instantaneous as the CI is available right away.<br>For more information on daily recording and continuous recording, see [Recording Frequency](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html#select-resources-recording-frequency) in the Config Developer Guide. |

### ConfigurationRecorder

- Kind: structure
- Records configuration changes to the resource types in scope.<br>For more information about the configuration recorder, see [Working with the Configuration Recorder](https://docs.aws.amazon.com/config/latest/developerguide/stop-start-recorder.html) in the Config Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1..1000 | The Amazon Resource Name (ARN) of the specified configuration recorder. |
| `name` | string | no | length 1..256 | The name of the configuration recorder.<br>For customer managed configuration recorders, Config automatically assigns the name of "default" when creating a configuration recorder if you do not specify a name at creation time.<br>For service-linked configuration recorders, Config automatically assigns a name that has the prefix "`AWSConfigurationRecorderFor`" to a new service-linked configuration recorder.<br>Note:<br>Changing the name of a configuration recorder<br>To change the name of the customer managed configuration recorder, you must delete it and create a new customer managed configuration recorder with a new name.<br>You cannot change the name of a service-linked configuration recorder. |
| `roleARN` | string | no |  | The Amazon Resource Name (ARN) of the IAM role assumed by Config and used by the specified configuration recorder.<br>Note:<br>The server will reject a request without a defined `roleARN` for the configuration recorder<br>While the API model does not require this field, the server will reject a request without a defined `roleARN` for the configuration recorder.<br>Policies and compliance results<br>[IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) and [other policies managed in Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies.html) can impact whether Config has permissions to record configuration changes for your resources. Additionally, rules directly evaluate the configuration of a resource and rules don't take into account these policies when running evaluations. Make sure that the policies in effect align with how you intend to use Config.<br>Keep Minimum Permisions When Reusing an IAM role<br>If you use an Amazon Web Services service that uses Config, such as Security Hub CSPM or Control Tower, and an IAM role has already been created, make sure that the IAM role that you use when setting up Config keeps the same minimum permissions as the pre-existing IAM role. You must do this to ensure that the other Amazon Web Services service continues to run as expected.<br>For example, if Control Tower has an IAM role that allows Config to read S3 objects, make sure that the same permissions are granted to the IAM role you use when setting up Config. Otherwise, it may interfere with how Control Tower operates.<br>The service-linked IAM role for Config must be used for service-linked configuration recorders<br>For service-linked configuration recorders, you must use the service-linked IAM role for Config: [AWSServiceRoleForConfig](https://docs.aws.amazon.com/config/latest/developerguide/using-service-linked-roles.html). |
| `recordingGroup` | [RecordingGroup](shapes-2.md#recordinggroup) | no |  | Specifies which resource types are in scope for the configuration recorder to record.<br>Note:<br>High Number of Config Evaluations<br>You might notice increased activity in your account during your initial month recording with Config when compared to subsequent months. During the initial bootstrapping process, Config runs evaluations on all the resources in your account that you have selected for Config to record.<br>If you are running ephemeral workloads, you may see increased activity from Config as it records configuration changes associated with creating and deleting these temporary resources. An ephemeral workload is a temporary use of computing resources that are loaded and run when needed. Examples include Amazon Elastic Compute Cloud (Amazon EC2) Spot Instances, Amazon EMR jobs, and Auto Scaling.<br>If you want to avoid the increased activity from running ephemeral workloads, you can set up the configuration recorder to exclude these resource types from being recorded, or run these types of workloads in a separate account with Config turned off to avoid increased configuration recording and rule evaluations. |
| `recordingMode` | [RecordingMode](shapes-2.md#recordingmode) | no |  | Specifies the default recording frequency for the configuration recorder. Config supports Continuous recording and Daily recording.<br>- Continuous recording allows you to record configuration changes continuously whenever a change occurs.<br>- Daily recording allows you to receive a configuration item (CI) representing the most recent state of your resources over the last 24-hour period, only if it’s different from the previous CI recorded.<br>Note:<br>Some resource types require continuous recording<br>Firewall Manager depends on continuous recording to monitor your resources. If you are using Firewall Manager, it is recommended that you set the recording frequency to Continuous.<br>You can also override the recording frequency for specific resource types. |
| `recordingScope` | [RecordingScope](shapes-2.md#recordingscope) | no |  | Specifies whether the [ConfigurationItems](https://docs.aws.amazon.com/config/latest/APIReference/API_ConfigurationItem.html) in scope for the specified configuration recorder are recorded for free (`INTERNAL`) or if it impacts the costs to your bill (`PAID`). |
| `servicePrincipal` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | For service-linked configuration recorders, specifies the linked Amazon Web Services service for the configuration recorder. |
| `connectorArn` | string | no | length 1..1000 | The Amazon Resource Name (ARN) of the connector that specifies the connection between a third-party cloud service provider and Config. |
| `scopeConfiguration` | [ScopeConfiguration](shapes-2.md#scopeconfiguration) | no |  | Specifies the scope of resources to record from the third-party cloud service provider connected through the connector. |

### ConfigurationRecorderStatus

- Kind: structure
- The current status of the configuration recorder.<br>For a detailed status of recording events over time, add your Config events to CloudWatch metrics and use CloudWatch metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1..1000 | The Amazon Resource Name (ARN) of the configuration recorder. |
| `name` | string | no |  | The name of the configuration recorder. |
| `lastStartTime` | timestamp | no |  | The time the recorder was last started. |
| `lastStopTime` | timestamp | no |  | The time the recorder was last stopped. |
| `recording` | boolean | no | model default `false` | Specifies whether or not the recorder is currently recording. |
| `lastStatus` | [RecorderStatus](shapes-2.md#recorderstatus) | no |  | The status of the latest recording event processed by the recorder. |
| `lastErrorCode` | string | no |  | The latest error code from when the recorder last failed. |
| `lastErrorMessage` | string | no |  | The latest error message from when the recorder last failed. |
| `lastStatusChangeTime` | timestamp | no |  | The time of the latest change in status of an recording event processed by the recorder. |
| `servicePrincipal` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | For service-linked configuration recorders, the service principal of the linked Amazon Web Services service. |

### ConfigurationRecorderSummary

- Kind: structure
- A summary of a configuration recorder, including the `arn`, `name`, `servicePrincipal`, `recordingScope`, and `provider`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) of the configuration recorder. |
| `name` | string | yes | length 1..256 | The name of the configuration recorder. |
| `servicePrincipal` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | For service-linked configuration recorders, indicates which Amazon Web Services service the configuration recorder is linked to. |
| `recordingScope` | [RecordingScope](shapes-2.md#recordingscope) | yes |  | Indicates whether the [ConfigurationItems](https://docs.aws.amazon.com/config/latest/APIReference/API_ConfigurationItem.html) in scope for the configuration recorder are recorded for free (`INTERNAL`) or if you are charged a service fee for recording (`PAID`). |
| `provider` | [Provider](shapes-2.md#provider) | no |  | For service-linked configuration recorders that record resources from a third-party cloud service provider, indicates the cloud service provider. Valid values:<br>- `AZURE` – The recorder records resources from Microsoft Azure<br>- `GCP` – The recorder records resources from Google Cloud |

### ConnectorSummary

- Kind: structure
- A summary of a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) of the connector. |
| `name` | string | yes | length 1..256 | The name of the connector. |
| `provider` | [Provider](shapes-2.md#provider) | yes |  | The third-party cloud service provider. Valid values:<br>- `AZURE` – The connector is for Microsoft Azure<br>- `GCP` – The connector is for Google Cloud |
| `tenantIdentifier` | string | no | length 1..128 | The Azure tenant identifier for the connector. Returned only for Azure connectors. |
| `gcpOrganizationId` | string | no | length 1..20 | The Google Cloud organization ID for the connector. Returned only for Google Cloud connectors. |
| `serviceAccountEmail` | string | no | length 1..256; pattern `^[a-z][a-z0-9\-]*@[a-z][a-z0-9\-]*[a-z0-9]\.iam\.gserviceaccount\.com$` | The email address of the Google Cloud service account for the connector. Returned only for Google Cloud connectors. |
| `createdTime` | timestamp | yes |  | The date and time that the connector was created. |

### DescribeConfigRulesFilters

- Kind: structure
- Returns a filtered list of Detective or Proactive Config rules. By default, if the filter is not defined, this API returns an unfiltered list. For more information on Detective or Proactive Config rules, see [Evaluation Mode](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config-rules.html) in the Config Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationMode` | [EvaluationMode](shapes-1.md#evaluationmode) | no |  | The mode of an evaluation. The valid values are Detective or Proactive. |
| `RuleEvaluationVisibility` | [RuleEvaluationVisibility](shapes-2.md#ruleevaluationvisibility) | no |  | Filters the results by `RuleEvaluationVisibility`. |

### EvaluationStatus

- Kind: structure
- Returns status details of an evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ResourceEvaluationStatus](shapes-2.md#resourceevaluationstatus) | yes |  | The status of an execution. The valid values are In_Progress, Succeeded or Failed. |
| `FailureReason` | string | no | length 1..1024 | An explanation for failed execution status. |

### ExclusionByResourceTypes

- Kind: structure
- Specifies whether the configuration recorder excludes certain resource types from being recorded. Use the `resourceTypes` field to enter a comma-separated list of resource types you want to exclude from recording.<br>By default, when Config adds support for a new resource type in the Region where you set up the configuration recorder, including global resource types, Config starts recording resources of that type automatically.<br>Note:<br>How to use the exclusion recording strategy<br>To use this option, you must set the `useOnly` field of [RecordingStrategy](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingStrategy.html) to `EXCLUSION_BY_RESOURCE_TYPES`.<br>Config will then record configuration changes for all supported resource types, except the resource types that you specify to exclude from being recorded.<br>Global resource types and the exclusion recording strategy<br>Unless specifically listed as exclusions, `AWS::RDS::GlobalCluster` will be recorded automatically in all supported Config Regions were the configuration recorder is enabled.<br>IAM users, groups, roles, and customer managed policies will be recorded in the Region where you set up the configuration recorder if that is a Region where Config was available before February 2022. You cannot be record the global IAM resouce types in Regions supported by Config after February 2022. For a list of those Regions, see [Recording Amazon Web Services Resources | Global Resources](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html#select-resources-all).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceTypes` | list<[ResourceType](shapes-2.md#resourcetype)> | no |  | A comma-separated list of resource types to exclude from recording by the configuration recorder. |

### ExecutionControls

- Kind: structure
- The controls that Config uses for executing remediations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SsmControls` | [SsmControls](shapes-2.md#ssmcontrols) | no |  | A SsmControls object. |

### FailedDeleteRemediationExceptionsBatch

- Kind: structure
- List of each of the failed delete remediation exceptions with specific reasons.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailureMessage` | string | no |  | Returns a failure message for delete remediation exception. For example, Config creates an exception due to an internal error. |
| `FailedItems` | list<[RemediationExceptionResourceKey](shapes-2.md#remediationexceptionresourcekey)> | no | length 1..100 | Returns remediation exception resource key object of the failed items. |

### FailedRemediationBatch

- Kind: structure
- List of each of the failed remediations with specific reasons.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailureMessage` | string | no |  | Returns a failure message. For example, the resource is already compliant. |
| `FailedItems` | list<[RemediationConfiguration](shapes-2.md#remediationconfiguration)> | no | length 0..25 | Returns remediation configurations of the failed items. |

### FailedRemediationExceptionBatch

- Kind: structure
- List of each of the failed remediation exceptions with specific reasons.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailureMessage` | string | no |  | Returns a failure message. For example, the auto-remediation has failed. |
| `FailedItems` | list<[RemediationException](shapes-2.md#remediationexception)> | no | length 0..25 | Returns remediation exception resource key object of the failed items. |

### OrganizationConfigRuleStatus

- Kind: structure
- Returns the status for an organization Config rule in an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConfigRuleName` | string | yes | length 1..64; pattern `^[A-Za-z0-9-_]+$` | The name that you assign to organization Config rule. |
| `OrganizationRuleStatus` | [OrganizationRuleStatus](shapes-2.md#organizationrulestatus) | yes |  | Indicates deployment status of an organization Config rule. When management account calls PutOrganizationConfigRule action for the first time, Config rule status is created in all the member accounts. When management account calls PutOrganizationConfigRule action for the second time, Config rule status is updated in all the member accounts. Additionally, Config rule status is updated when one or more member accounts join or leave an organization. Config rule status is deleted when the management account deletes OrganizationConfigRule in all the member accounts and disables service access for `config-multiaccountsetup.amazonaws.com`.<br>Config sets the state of the rule to:<br>- `CREATE_SUCCESSFUL` when an organization Config rule has been successfully created in all the member accounts.<br>- `CREATE_IN_PROGRESS` when an organization Config rule creation is in progress.<br>- `CREATE_FAILED` when an organization Config rule creation failed in one or more member accounts within that organization.<br>- `DELETE_FAILED` when an organization Config rule deletion failed in one or more member accounts within that organization.<br>- `DELETE_IN_PROGRESS` when an organization Config rule deletion is in progress.<br>- `DELETE_SUCCESSFUL` when an organization Config rule has been successfully deleted from all the member accounts.<br>- `UPDATE_SUCCESSFUL` when an organization Config rule has been successfully updated in all the member accounts.<br>- `UPDATE_IN_PROGRESS` when an organization Config rule update is in progress.<br>- `UPDATE_FAILED` when an organization Config rule update failed in one or more member accounts within that organization. |
| `ErrorCode` | string | no |  | An error code that is returned when organization Config rule creation or deletion has failed. |
| `ErrorMessage` | string | no |  | An error message indicating that organization Config rule creation or deletion failed due to an error. |
| `LastUpdateTime` | timestamp | no |  | The timestamp of the last update. |

### OrganizationConformancePackDetailedStatus

- Kind: structure
- Organization conformance pack creation or deletion status in each member account. This includes the name of the conformance pack, the status, error code and error message when the conformance pack creation or deletion failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | pattern `^\d{12}$` | The 12-digit account ID of a member account. |
| `ConformancePackName` | string | yes | length 1..256 | The name of conformance pack deployed in the member account. |
| `Status` | [OrganizationResourceDetailedStatus](shapes-2.md#organizationresourcedetailedstatus) | yes |  | Indicates deployment status for conformance pack in a member account. When management account calls `PutOrganizationConformancePack` action for the first time, conformance pack status is created in the member account. When management account calls `PutOrganizationConformancePack` action for the second time, conformance pack status is updated in the member account. Conformance pack status is deleted when the management account deletes `OrganizationConformancePack` and disables service access for `config-multiaccountsetup.amazonaws.com`.<br>Config sets the state of the conformance pack to:<br>- `CREATE_SUCCESSFUL` when conformance pack has been created in the member account.<br>- `CREATE_IN_PROGRESS` when conformance pack is being created in the member account.<br>- `CREATE_FAILED` when conformance pack creation has failed in the member account.<br>- `DELETE_FAILED` when conformance pack deletion has failed in the member account.<br>- `DELETE_IN_PROGRESS` when conformance pack is being deleted in the member account.<br>- `DELETE_SUCCESSFUL` when conformance pack has been deleted in the member account.<br>- `UPDATE_SUCCESSFUL` when conformance pack has been updated in the member account.<br>- `UPDATE_IN_PROGRESS` when conformance pack is being updated in the member account.<br>- `UPDATE_FAILED` when conformance pack deletion has failed in the member account. |
| `ErrorCode` | string | no |  | An error code that is returned when conformance pack creation or deletion failed in the member account. |
| `ErrorMessage` | string | no |  | An error message indicating that conformance pack account creation or deletion has failed due to an error in the member account. |
| `LastUpdateTime` | timestamp | no |  | The timestamp of the last status update. |

### OrganizationConformancePackStatus

- Kind: structure
- Returns the status for an organization conformance pack in an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationConformancePackName` | string | yes | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | The name that you assign to organization conformance pack. |
| `Status` | [OrganizationResourceStatus](shapes-2.md#organizationresourcestatus) | yes |  | Indicates deployment status of an organization conformance pack. When management account calls PutOrganizationConformancePack for the first time, conformance pack status is created in all the member accounts. When management account calls PutOrganizationConformancePack for the second time, conformance pack status is updated in all the member accounts. Additionally, conformance pack status is updated when one or more member accounts join or leave an organization. Conformance pack status is deleted when the management account deletes OrganizationConformancePack in all the member accounts and disables service access for `config-multiaccountsetup.amazonaws.com`.<br>Config sets the state of the conformance pack to:<br>- `CREATE_SUCCESSFUL` when an organization conformance pack has been successfully created in all the member accounts.<br>- `CREATE_IN_PROGRESS` when an organization conformance pack creation is in progress.<br>- `CREATE_FAILED` when an organization conformance pack creation failed in one or more member accounts within that organization.<br>- `DELETE_FAILED` when an organization conformance pack deletion failed in one or more member accounts within that organization.<br>- `DELETE_IN_PROGRESS` when an organization conformance pack deletion is in progress.<br>- `DELETE_SUCCESSFUL` when an organization conformance pack has been successfully deleted from all the member accounts.<br>- `UPDATE_SUCCESSFUL` when an organization conformance pack has been successfully updated in all the member accounts.<br>- `UPDATE_IN_PROGRESS` when an organization conformance pack update is in progress.<br>- `UPDATE_FAILED` when an organization conformance pack update failed in one or more member accounts within that organization. |
| `ErrorCode` | string | no |  | An error code that is returned when organization conformance pack creation or deletion has failed in a member account. |
| `ErrorMessage` | string | no |  | An error message indicating that organization conformance pack creation or deletion failed due to an error. |
| `LastUpdateTime` | timestamp | no |  | The timestamp of the last update. |

### OrganizationResourceDetailedStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_SUCCESSFUL` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `DELETE_SUCCESSFUL` |  |
| `DELETE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `UPDATE_SUCCESSFUL` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_FAILED` |  |

### OrganizationResourceDetailedStatusFilters

- Kind: structure
- Status filter object to filter results based on specific member account ID or status type for an organization conformance pack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit account ID of the member account within an organization. |
| `Status` | [OrganizationResourceDetailedStatus](shapes-2.md#organizationresourcedetailedstatus) | no |  | Indicates deployment status for conformance pack in a member account. When management account calls `PutOrganizationConformancePack` action for the first time, conformance pack status is created in the member account. When management account calls `PutOrganizationConformancePack` action for the second time, conformance pack status is updated in the member account. Conformance pack status is deleted when the management account deletes `OrganizationConformancePack` and disables service access for `config-multiaccountsetup.amazonaws.com`.<br>Config sets the state of the conformance pack to:<br>- `CREATE_SUCCESSFUL` when conformance pack has been created in the member account.<br>- `CREATE_IN_PROGRESS` when conformance pack is being created in the member account.<br>- `CREATE_FAILED` when conformance pack creation has failed in the member account.<br>- `DELETE_FAILED` when conformance pack deletion has failed in the member account.<br>- `DELETE_IN_PROGRESS` when conformance pack is being deleted in the member account.<br>- `DELETE_SUCCESSFUL` when conformance pack has been deleted in the member account.<br>- `UPDATE_SUCCESSFUL` when conformance pack has been updated in the member account.<br>- `UPDATE_IN_PROGRESS` when conformance pack is being updated in the member account.<br>- `UPDATE_FAILED` when conformance pack deletion has failed in the member account. |

### OrganizationResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_SUCCESSFUL` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `DELETE_SUCCESSFUL` |  |
| `DELETE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `UPDATE_SUCCESSFUL` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_FAILED` |  |

### OrganizationRuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_SUCCESSFUL` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `DELETE_SUCCESSFUL` |  |
| `DELETE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `UPDATE_SUCCESSFUL` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_FAILED` |  |

### OversizedConfigurationItemException

- Kind: structure (error, client)
- The configuration item size is outside the allowable range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### Owner

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM_LAMBDA` |  |
| `AWS` |  |
| `CUSTOM_POLICY` |  |

### PendingAggregationRequest

- Kind: structure
- An object that represents the account ID and region of an aggregator account that is requesting authorization but is not yet authorized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequesterAccountId` | string | no | pattern `^\d{12}$` | The 12-digit account ID of the account requesting to aggregate data. |
| `RequesterAwsRegion` | string | no | length 1..64 | The region requesting to aggregate data. |

### Provider

- Kind: enum

| Value | Description |
|---|---|
| `AZURE` |  |
| `GCP` |  |

### QueryInfo

- Kind: structure
- Details about the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectFields` | list<[FieldInfo](shapes-1.md#fieldinfo)> | no |  | Returns a `FieldInfo` object. |

### RecorderStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Success` |  |
| `Failure` |  |
| `NotApplicable` |  |

### RecordingFrequency

- Kind: enum

| Value | Description |
|---|---|
| `CONTINUOUS` |  |
| `DAILY` |  |

### RecordingGroup

- Kind: structure
- Specifies which resource types Config records for configuration changes. By default, Config records configuration changes for all current and future supported resource types in the Amazon Web Services Region where you have enabled Config, excluding the global IAM resource types: IAM users, groups, roles, and customer managed policies.<br>In the recording group, you specify whether you want to record all supported current and future supported resource types or to include or exclude specific resources types. For a list of supported resource types, see [Supported Resource Types](https://docs.aws.amazon.com/config/latest/developerguide/resource-config-reference.html#supported-resources) in the Config developer guide.<br>If you don't want Config to record all current and future supported resource types (excluding the global IAM resource types), use one of the following recording strategies:<br>- Record all current and future resource types with exclusions (`EXCLUSION_BY_RESOURCE_TYPES`), or<br>- Record specific resource types (`INCLUSION_BY_RESOURCE_TYPES`).<br>If you use the recording strategy to Record all current and future resource types (`ALL_SUPPORTED_RESOURCE_TYPES`), you can use the flag `includeGlobalResourceTypes` to include the global IAM resource types in your recording.<br>Important:<br>Aurora global clusters are recorded in all enabled Regions<br>The `AWS::RDS::GlobalCluster` resource type will be recorded in all supported Config Regions where the configuration recorder is enabled.<br>If you do not want to record `AWS::RDS::GlobalCluster` in all enabled Regions, use the `EXCLUSION_BY_RESOURCE_TYPES` or `INCLUSION_BY_RESOURCE_TYPES` recording strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allSupported` | boolean | no | model default `false` | Specifies whether Config records configuration changes for all supported resource types, excluding the global IAM resource types.<br>If you set this field to `true`, when Config adds support for a new resource type, Config starts recording resources of that type automatically.<br>If you set this field to `true`, you cannot enumerate specific resource types to record in the `resourceTypes` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html), or to exclude in the `resourceTypes` field of [ExclusionByResourceTypes](https://docs.aws.amazon.com/config/latest/APIReference/API_ExclusionByResourceTypes.html).<br>Note:<br>Region availability<br>Check [Resource Coverage by Region Availability](https://docs.aws.amazon.com/config/latest/developerguide/what-is-resource-config-coverage.html) to see if a resource type is supported in the Amazon Web Services Region where you set up Config. |
| `includeGlobalResourceTypes` | boolean | no | model default `false` | This option is a bundle which only applies to the global IAM resource types: IAM users, groups, roles, and customer managed policies. These global IAM resource types can only be recorded by Config in Regions where Config was available before February 2022. You cannot be record the global IAM resouce types in Regions supported by Config after February 2022. For a list of those Regions, see [Recording Amazon Web Services Resources \| Global Resources](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html#select-resources-all).<br>Important:<br>Aurora global clusters are recorded in all enabled Regions<br>The `AWS::RDS::GlobalCluster` resource type will be recorded in all supported Config Regions where the configuration recorder is enabled, even if `includeGlobalResourceTypes` is set`false`. The `includeGlobalResourceTypes` option is a bundle which only applies to IAM users, groups, roles, and customer managed policies.<br>If you do not want to record `AWS::RDS::GlobalCluster` in all enabled Regions, use one of the following recording strategies:<br>- Record all current and future resource types with exclusions (`EXCLUSION_BY_RESOURCE_TYPES`), or<br>- Record specific resource types (`INCLUSION_BY_RESOURCE_TYPES`).<br>For more information, see [Selecting Which Resources are Recorded](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html#select-resources-all) in the Config developer guide.<br>Important:<br>includeGlobalResourceTypes and the exclusion recording strategy<br>The `includeGlobalResourceTypes` field has no impact on the `EXCLUSION_BY_RESOURCE_TYPES` recording strategy. This means that the global IAM resource types (IAM users, groups, roles, and customer managed policies) will not be automatically added as exclusions for `exclusionByResourceTypes` when `includeGlobalResourceTypes` is set to `false`.<br>The `includeGlobalResourceTypes` field should only be used to modify the `AllSupported` field, as the default for the `AllSupported` field is to record configuration changes for all supported resource types excluding the global IAM resource types. To include the global IAM resource types when `AllSupported` is set to `true`, make sure to set `includeGlobalResourceTypes` to `true`.<br>To exclude the global IAM resource types for the `EXCLUSION_BY_RESOURCE_TYPES` recording strategy, you need to manually add them to the `resourceTypes` field of `exclusionByResourceTypes`.<br>Note:<br>Required and optional fields<br>Before you set this field to `true`, set the `allSupported` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html) to `true`. Optionally, you can set the `useOnly` field of [RecordingStrategy](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingStrategy.html) to `ALL_SUPPORTED_RESOURCE_TYPES`.<br>Note:<br>Overriding fields<br>If you set this field to `false` but list global IAM resource types in the `resourceTypes` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html), Config will still record configuration changes for those specified resource types regardless of if you set the `includeGlobalResourceTypes` field to false.<br>If you do not want to record configuration changes to the global IAM resource types (IAM users, groups, roles, and customer managed policies), make sure to not list them in the `resourceTypes` field in addition to setting the `includeGlobalResourceTypes` field to false. |
| `resourceTypes` | list<[ResourceType](shapes-2.md#resourcetype)> | no |  | A comma-separated list that specifies which resource types Config records.<br>For a list of valid `resourceTypes` values, see the Resource Type Value column in [Supported Amazon Web Services resource Types](https://docs.aws.amazon.com/config/latest/developerguide/resource-config-reference.html#supported-resources) in the Config developer guide.<br>Note:<br>Required and optional fields<br>Optionally, you can set the `useOnly` field of [RecordingStrategy](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingStrategy.html) to `INCLUSION_BY_RESOURCE_TYPES`.<br>To record all configuration changes, set the `allSupported` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html) to `true`, and either omit this field or don't specify any resource types in this field. If you set the `allSupported` field to `false` and specify values for `resourceTypes`, when Config adds support for a new type of resource, it will not record resources of that type unless you manually add that type to your recording group.<br>Note:<br>Region availability<br>Before specifying a resource type for Config to track, check [Resource Coverage by Region Availability](https://docs.aws.amazon.com/config/latest/developerguide/what-is-resource-config-coverage.html) to see if the resource type is supported in the Amazon Web Services Region where you set up Config. If a resource type is supported by Config in at least one Region, you can enable the recording of that resource type in all Regions supported by Config, even if the specified resource type is not supported in the Amazon Web Services Region where you set up Config. |
| `exclusionByResourceTypes` | [ExclusionByResourceTypes](shapes-2.md#exclusionbyresourcetypes) | no |  | An object that specifies how Config excludes resource types from being recorded by the configuration recorder.<br>Note:<br>Required fields<br>To use this option, you must set the `useOnly` field of [RecordingStrategy](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingStrategy.html) to `EXCLUSION_BY_RESOURCE_TYPES`. |
| `recordingStrategy` | [RecordingStrategy](shapes-2.md#recordingstrategy) | no |  | An object that specifies the recording strategy for the configuration recorder.<br>- If you set the `useOnly` field of [RecordingStrategy](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingStrategy.html) to `ALL_SUPPORTED_RESOURCE_TYPES`, Config records configuration changes for all supported resource types, excluding the global IAM resource types. You also must set the `allSupported` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html) to `true`. When Config adds support for a new resource type, Config automatically starts recording resources of that type.<br>- If you set the `useOnly` field of [RecordingStrategy](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingStrategy.html) to `INCLUSION_BY_RESOURCE_TYPES`, Config records configuration changes for only the resource types you specify in the `resourceTypes` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html).<br>- If you set the `useOnly` field of [RecordingStrategy](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingStrategy.html) to `EXCLUSION_BY_RESOURCE_TYPES`, Config records configuration changes for all supported resource types except the resource types that you specify to exclude from being recorded in the `resourceTypes` field of [ExclusionByResourceTypes](https://docs.aws.amazon.com/config/latest/APIReference/API_ExclusionByResourceTypes.html).<br>Note:<br>Required and optional fields<br>The `recordingStrategy` field is optional when you set the `allSupported` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html) to `true`.<br>The `recordingStrategy` field is optional when you list resource types in the `resourceTypes` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html).<br>The `recordingStrategy` field is required if you list resource types to exclude from recording in the `resourceTypes` field of [ExclusionByResourceTypes](https://docs.aws.amazon.com/config/latest/APIReference/API_ExclusionByResourceTypes.html).<br>Note:<br>Overriding fields<br>If you choose `EXCLUSION_BY_RESOURCE_TYPES` for the recording strategy, the `exclusionByResourceTypes` field will override other properties in the request.<br>For example, even if you set `includeGlobalResourceTypes` to false, global IAM resource types will still be automatically recorded in this option unless those resource types are specifically listed as exclusions in the `resourceTypes` field of `exclusionByResourceTypes`.<br>Note:<br>Global resources types and the resource exclusion recording strategy<br>By default, if you choose the `EXCLUSION_BY_RESOURCE_TYPES` recording strategy, when Config adds support for a new resource type in the Region where you set up the configuration recorder, including global resource types, Config starts recording resources of that type automatically.<br>Unless specifically listed as exclusions, `AWS::RDS::GlobalCluster` will be recorded automatically in all supported Config Regions were the configuration recorder is enabled.<br>IAM users, groups, roles, and customer managed policies will be recorded in the Region where you set up the configuration recorder if that is a Region where Config was available before February 2022. You cannot be record the global IAM resouce types in Regions supported by Config after February 2022. For a list of those Regions, see [Recording Amazon Web Services Resources \| Global Resources](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html#select-resources-all). |

### RecordingMode

- Kind: structure
- Specifies the default recording frequency that Config uses to record configuration changes. Config supports Continuous recording and Daily recording.<br>- Continuous recording allows you to record configuration changes continuously whenever a change occurs.<br>- Daily recording allows you to receive a configuration item (CI) representing the most recent state of your resources over the last 24-hour period, only if it’s different from the previous CI recorded.<br>Note:<br>Firewall Manager depends on continuous recording to monitor your resources. If you are using Firewall Manager, it is recommended that you set the recording frequency to Continuous.<br>You can also override the recording frequency for specific resource types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordingFrequency` | [RecordingFrequency](shapes-2.md#recordingfrequency) | yes |  | The default recording frequency that Config uses to record configuration changes.<br>Important:<br>Daily recording cannot be specified for the following resource types:<br>- `AWS::Config::ResourceCompliance`<br>- `AWS::Config::ConformancePackCompliance`<br>- `AWS::Config::ConfigurationRecorder`<br>For the allSupported (`ALL_SUPPORTED_RESOURCE_TYPES`) recording strategy, these resource types will be set to Continuous recording. |
| `recordingModeOverrides` | list<[RecordingModeOverride](shapes-2.md#recordingmodeoverride)> | no | length 0..1 | An array of `recordingModeOverride` objects for you to specify your overrides for the recording mode. The `recordingModeOverride` object in the `recordingModeOverrides` array consists of three fields: a `description`, the new `recordingFrequency`, and an array of `resourceTypes` to override. |

### RecordingModeOverride

- Kind: structure
- An object for you to specify your overrides for the recording mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 1..256 | A description that you provide for the override. |
| `resourceTypes` | list<[ResourceType](shapes-2.md#resourcetype)> | yes |  | A comma-separated list that specifies which resource types Config includes in the override.<br>Important:<br>Daily recording cannot be specified for the following resource types:<br>- `AWS::Config::ResourceCompliance`<br>- `AWS::Config::ConformancePackCompliance`<br>- `AWS::Config::ConfigurationRecorder` |
| `recordingFrequency` | [RecordingFrequency](shapes-2.md#recordingfrequency) | yes |  | The recording frequency that will be applied to all the resource types specified in the override.<br>- Continuous recording allows you to record configuration changes continuously whenever a change occurs.<br>- Daily recording allows you to receive a configuration item (CI) representing the most recent state of your resources over the last 24-hour period, only if it’s different from the previous CI recorded.<br>Note:<br>Firewall Manager depends on continuous recording to monitor your resources. If you are using Firewall Manager, it is recommended that you set the recording frequency to Continuous. |

### RecordingScope

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL` |  |
| `PAID` |  |

### RecordingStrategy

- Kind: structure
- Specifies the recording strategy of the configuration recorder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `useOnly` | [RecordingStrategyType](shapes-2.md#recordingstrategytype) | no |  | The recording strategy for the configuration recorder.<br>- If you set this option to `ALL_SUPPORTED_RESOURCE_TYPES`, Config records configuration changes for all supported resource types, excluding the global IAM resource types. You also must set the `allSupported` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html) to `true`. When Config adds support for a new resource type, Config automatically starts recording resources of that type. For a list of supported resource types, see [Supported Resource Types](https://docs.aws.amazon.com/config/latest/developerguide/resource-config-reference.html#supported-resources) in the Config developer guide.<br>- If you set this option to `INCLUSION_BY_RESOURCE_TYPES`, Config records configuration changes for only the resource types that you specify in the `resourceTypes` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html).<br>- If you set this option to `EXCLUSION_BY_RESOURCE_TYPES`, Config records configuration changes for all supported resource types, except the resource types that you specify to exclude from being recorded in the `resourceTypes` field of [ExclusionByResourceTypes](https://docs.aws.amazon.com/config/latest/APIReference/API_ExclusionByResourceTypes.html).<br>Note:<br>Required and optional fields<br>The `recordingStrategy` field is optional when you set the `allSupported` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html) to `true`.<br>The `recordingStrategy` field is optional when you list resource types in the `resourceTypes` field of [RecordingGroup](https://docs.aws.amazon.com/config/latest/APIReference/API_RecordingGroup.html).<br>The `recordingStrategy` field is required if you list resource types to exclude from recording in the `resourceTypes` field of [ExclusionByResourceTypes](https://docs.aws.amazon.com/config/latest/APIReference/API_ExclusionByResourceTypes.html).<br>Note:<br>Overriding fields<br>If you choose `EXCLUSION_BY_RESOURCE_TYPES` for the recording strategy, the `exclusionByResourceTypes` field will override other properties in the request.<br>For example, even if you set `includeGlobalResourceTypes` to false, global IAM resource types will still be automatically recorded in this option unless those resource types are specifically listed as exclusions in the `resourceTypes` field of `exclusionByResourceTypes`.<br>Note:<br>Global resource types and the exclusion recording strategy<br>By default, if you choose the `EXCLUSION_BY_RESOURCE_TYPES` recording strategy, when Config adds support for a new resource type in the Region where you set up the configuration recorder, including global resource types, Config starts recording resources of that type automatically.<br>Unless specifically listed as exclusions, `AWS::RDS::GlobalCluster` will be recorded automatically in all supported Config Regions were the configuration recorder is enabled.<br>IAM users, groups, roles, and customer managed policies will be recorded in the Region where you set up the configuration recorder if that is a Region where Config was available before February 2022. You cannot be record the global IAM resouce types in Regions supported by Config after February 2022. This list where you cannot record the global IAM resource types includes the following Regions:<br>- Asia Pacific (Hyderabad)<br>- Asia Pacific (Melbourne)<br>- Canada West (Calgary)<br>- Europe (Spain)<br>- Europe (Zurich)<br>- Israel (Tel Aviv)<br>- Middle East (UAE) |

### RecordingStrategyType

- Kind: enum

| Value | Description |
|---|---|
| `ALL_SUPPORTED_RESOURCE_TYPES` |  |
| `INCLUSION_BY_RESOURCE_TYPES` |  |
| `EXCLUSION_BY_RESOURCE_TYPES` |  |

### Relationship

- Kind: structure
- The relationship of the related resource to the main resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The resource type of the related resource. |
| `resourceId` | string | no | length 1..768 | The ID of the related resource (for example, `sg-xxxxxx`). |
| `resourceName` | string | no |  | The custom name of the related resource, if available. |
| `relationshipName` | string | no |  | The type of relationship with the related resource. |

### RemediationConfiguration

- Kind: structure
- An object that represents the details about the remediation configuration that includes the remediation action, parameters, and data to execute the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The name of the Config rule. |
| `TargetType` | [RemediationTargetType](shapes-2.md#remediationtargettype) | yes |  | The type of the target. Target executes remediation. For example, SSM document. |
| `TargetId` | string | yes | length 1..256 | Target ID is the name of the SSM document. |
| `TargetVersion` | string | no |  | Version of the target. For example, version of the SSM document.<br>Note:<br>If you make backward incompatible changes to the SSM document, you must call PutRemediationConfiguration API again to ensure the remediations can run. |
| `Parameters` | map<string, [RemediationParameterValue](shapes-2.md#remediationparametervalue)> | no | length 0..25 | An object of the RemediationParameterValue. |
| `ResourceType` | string | no |  | The type of a resource. |
| `Automatic` | boolean | no | model default `false` | The remediation is triggered automatically. |
| `ExecutionControls` | [ExecutionControls](shapes-2.md#executioncontrols) | no |  | An ExecutionControls object. |
| `MaximumAutomaticAttempts` | integer | no | range 1..25 | The maximum number of failed attempts for auto-remediation. If you do not select a number, the default is 5.<br>For example, if you specify MaximumAutomaticAttempts as 5 with RetryAttemptSeconds as 50 seconds, Config will put a RemediationException on your behalf for the failing resource after the 5th failed attempt within 50 seconds. |
| `RetryAttemptSeconds` | long | no | range 1..2678000 | Time window to determine whether or not to add a remediation exception to prevent infinite remediation attempts. If `MaximumAutomaticAttempts` remediation attempts have been made under `RetryAttemptSeconds`, a remediation exception will be added to the resource. If you do not select a number, the default is 60 seconds.<br>For example, if you specify `RetryAttemptSeconds` as 50 seconds and `MaximumAutomaticAttempts` as 5, Config will run auto-remediations 5 times within 50 seconds before adding a remediation exception to the resource. |
| `Arn` | string | no | length 1..1024 | Amazon Resource Name (ARN) of remediation configuration. |
| `CreatedByService` | string | no | length 1..1024 | Name of the service that owns the service-linked rule, if applicable. |

### RemediationException

- Kind: structure
- An object that represents the details about the remediation exception. The details include the rule name, an explanation of an exception, the time when the exception will be deleted, the resource ID, and resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigRuleName` | string | yes | length 1..128; pattern `\S` | The name of the Config rule. |
| `ResourceType` | string | yes | length 1..256 | The type of a resource. |
| `ResourceId` | string | yes | length 1..1024 | The ID of the resource (for example., sg-xxxxxx). |
| `Message` | string | no | length 1..1024 | An explanation of an remediation exception. |
| `ExpirationTime` | timestamp | no |  | The time when the remediation exception will be deleted. |

### RemediationExceptionResourceKey

- Kind: structure
- The details that identify a resource within Config, including the resource type and resource ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no | length 1..256 | The type of a resource. |
| `ResourceId` | string | no | length 1..1024 | The ID of the resource (for example., sg-xxxxxx). |

### RemediationExecutionState

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `UNKNOWN` |  |

### RemediationExecutionStatus

- Kind: structure
- Provides details of the current status of the invoked remediation action for that resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceKey` | [ResourceKey](shapes-2.md#resourcekey) | no |  |  |
| `State` | [RemediationExecutionState](shapes-2.md#remediationexecutionstate) | no |  | ENUM of the values. |
| `StepDetails` | list<[RemediationExecutionStep](shapes-2.md#remediationexecutionstep)> | no |  | Details of every step. |
| `InvocationTime` | timestamp | no |  | Start time when the remediation was executed. |
| `LastUpdatedTime` | timestamp | no |  | The time when the remediation execution was last updated. |

### RemediationExecutionStep

- Kind: structure
- Name of the step from the SSM document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The details of the step. |
| `State` | [RemediationExecutionStepState](shapes-2.md#remediationexecutionstepstate) | no |  | The valid status of the step. |
| `ErrorMessage` | string | no |  | An error message if the step was interrupted during execution. |
| `StartTime` | timestamp | no |  | The time when the step started. |
| `StopTime` | timestamp | no |  | The time when the step stopped. |

### RemediationExecutionStepState

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `PENDING` |  |
| `FAILED` |  |
| `IN_PROGRESS` |  |
| `EXITED` |  |
| `UNKNOWN` |  |

### RemediationInProgressException

- Kind: structure (error, client)
- Remediation action is in progress. You can either cancel execution in Amazon Web Services Systems Manager or wait and try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### RemediationParameterValue

- Kind: structure
- The value is either a dynamic (resource) value or a static value. You must select either a dynamic value or a static value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceValue` | [ResourceValue](shapes-2.md#resourcevalue) | no |  | The value is dynamic and changes at run-time. |
| `StaticValue` | [StaticValue](shapes-2.md#staticvalue) | no |  | The value is static and does not change at run-time. |

### RemediationTargetType

- Kind: enum

| Value | Description |
|---|---|
| `SSM_DOCUMENT` |  |

### ResourceConcurrentModificationException

- Kind: structure (error, client)
- Two users are trying to modify the same query at the same time. Wait for a moment and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceConfigurationSchemaType

- Kind: enum

| Value | Description |
|---|---|
| `CFN_RESOURCE_SCHEMA` |  |

### ResourceCount

- Kind: structure
- An object that contains the resource type and the number of resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The resource type (for example, `"AWS::EC2::Instance"`). |
| `count` | long | no | model default `0` | The number of resources. |

### ResourceCountFilters

- Kind: structure
- Filters the resource count based on account ID, region, and resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The type of the Amazon Web Services resource. |
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit ID of the account. |
| `Region` | string | no | length 1..64 | The region where the account is located. |

### ResourceCountGroupKey

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE_TYPE` |  |
| `ACCOUNT_ID` |  |
| `AWS_REGION` |  |

### ResourceDetails

- Kind: structure
- Returns information about the resource being evaluated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..768 | A unique resource ID for an evaluation. |
| `ResourceType` | string | yes | length 1..256 | The type of resource being evaluated. |
| `ResourceConfiguration` | string | yes | length 1..51200 | The resource definition to be evaluated as per the resource configuration schema type. |
| `ResourceConfigurationSchemaType` | [ResourceConfigurationSchemaType](shapes-2.md#resourceconfigurationschematype) | no |  | The schema type of the resource configuration.<br>Note:<br>You can find the [Resource type schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html), or `CFN_RESOURCE_SCHEMA`, in "Amazon Web Services public extensions" within the CloudFormation registry or with the following CLI commmand: `aws cloudformation describe-type --type-name "AWS::S3::Bucket" --type RESOURCE`.<br>For more information, see [Managing extensions through the CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html#registry-view) and [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide. |

### ResourceEvaluation

- Kind: structure
- Returns details of a resource evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceEvaluationId` | string | no | length 1..128 | The ResourceEvaluationId of a evaluation. |
| `EvaluationMode` | [EvaluationMode](shapes-1.md#evaluationmode) | no |  | The mode of an evaluation. The valid values are Detective or Proactive. |
| `EvaluationStartTimestamp` | timestamp | no |  | The starting time of an execution. |

### ResourceEvaluationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `SUCCEEDED` |  |

### ResourceFilters

- Kind: structure
- Filters the results by resource account ID, region, resource ID, and resource name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit source account ID. |
| `ResourceId` | string | no | length 1..768 | The ID of the resource. |
| `ResourceName` | string | no |  | The name of the resource. |
| `Region` | string | no | length 1..64 | The source region. |

### ResourceIdentifier

- Kind: structure
- The details that identify a resource that is discovered by Config, including the resource type, ID, and (if available) the custom resource name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The type of resource. |
| `resourceId` | string | no | length 1..768 | The ID of the resource (for example, `sg-xxxxxx`). |
| `resourceName` | string | no |  | The custom name of the resource (if available). |
| `resourceDeletionTime` | timestamp | no |  | The time that the resource was deleted. |

### ResourceInUseException

- Kind: structure (error, client)
- You see this exception in the following cases:<br>- For DeleteConfigRule, Config is deleting this rule. Try your request again later.<br>- For DeleteConfigRule, the rule is deleting your evaluation results. Try your request again later.<br>- For DeleteConfigRule, a remediation action is associated with the rule and Config cannot delete this rule. Delete the remediation action associated with the rule before deleting the rule and try your request again later.<br>- For PutConfigOrganizationRule, organization Config rule deletion is in progress. Try your request again later.<br>- For DeleteOrganizationConfigRule, organization Config rule creation is in progress. Try your request again later.<br>- For PutConformancePack and PutOrganizationConformancePack, a conformance pack creation, update, and deletion is in progress. Try your request again later.<br>- For DeleteConformancePack, a conformance pack creation, update, and deletion is in progress. Try your request again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### ResourceKey

- Kind: structure
- The details that identify a resource within Config, including the resource type and resource ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | yes |  | The resource type. |
| `resourceId` | string | yes | length 1..768 | The ID of the resource (for example., sg-xxxxxx). |

### ResourceNotDiscoveredException

- Kind: structure (error, client)
- You have specified a resource that is either unknown or has not been discovered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### ResourceNotFoundException

- Kind: structure (error, client)
- You have specified a resource that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::EC2::CustomerGateway` |  |
| `AWS::EC2::EIP` |  |
| `AWS::EC2::Host` |  |
| `AWS::EC2::Instance` |  |
| `AWS::EC2::InternetGateway` |  |
| `AWS::EC2::NetworkAcl` |  |
| `AWS::EC2::NetworkInterface` |  |
| `AWS::EC2::RouteTable` |  |
| `AWS::EC2::SecurityGroup` |  |
| `AWS::EC2::Subnet` |  |
| `AWS::CloudTrail::Trail` |  |
| `AWS::EC2::Volume` |  |
| `AWS::EC2::VPC` |  |
| `AWS::EC2::VPNConnection` |  |
| `AWS::EC2::VPNGateway` |  |
| `AWS::EC2::RegisteredHAInstance` |  |
| `AWS::EC2::NatGateway` |  |
| `AWS::EC2::EgressOnlyInternetGateway` |  |
| `AWS::EC2::VPCEndpoint` |  |
| `AWS::EC2::VPCEndpointService` |  |
| `AWS::EC2::FlowLog` |  |
| `AWS::EC2::VPCPeeringConnection` |  |
| `AWS::Elasticsearch::Domain` |  |
| `AWS::IAM::Group` |  |
| `AWS::IAM::Policy` |  |
| `AWS::IAM::Role` |  |
| `AWS::IAM::User` |  |
| `AWS::ElasticLoadBalancingV2::LoadBalancer` |  |
| `AWS::ACM::Certificate` |  |
| `AWS::RDS::DBInstance` |  |
| `AWS::RDS::DBSubnetGroup` |  |
| `AWS::RDS::DBSecurityGroup` |  |
| `AWS::RDS::DBSnapshot` |  |
| `AWS::RDS::DBCluster` |  |
| `AWS::RDS::DBClusterSnapshot` |  |
| `AWS::RDS::EventSubscription` |  |
| `AWS::S3::Bucket` |  |
| `AWS::S3::AccountPublicAccessBlock` |  |
| `AWS::Redshift::Cluster` |  |
| `AWS::Redshift::ClusterSnapshot` |  |
| `AWS::Redshift::ClusterParameterGroup` |  |
| `AWS::Redshift::ClusterSecurityGroup` |  |
| `AWS::Redshift::ClusterSubnetGroup` |  |
| `AWS::Redshift::EventSubscription` |  |
| `AWS::SSM::ManagedInstanceInventory` |  |
| `AWS::CloudWatch::Alarm` |  |
| `AWS::CloudFormation::Stack` |  |
| `AWS::ElasticLoadBalancing::LoadBalancer` |  |
| `AWS::AutoScaling::AutoScalingGroup` |  |
| `AWS::AutoScaling::LaunchConfiguration` |  |
| `AWS::AutoScaling::ScalingPolicy` |  |
| `AWS::AutoScaling::ScheduledAction` |  |
| `AWS::DynamoDB::Table` |  |
| `AWS::CodeBuild::Project` |  |
| `AWS::WAF::RateBasedRule` |  |
| `AWS::WAF::Rule` |  |
| `AWS::WAF::RuleGroup` |  |
| `AWS::WAF::WebACL` |  |
| `AWS::WAFRegional::RateBasedRule` |  |
| `AWS::WAFRegional::Rule` |  |
| `AWS::WAFRegional::RuleGroup` |  |
| `AWS::WAFRegional::WebACL` |  |
| `AWS::CloudFront::Distribution` |  |
| `AWS::CloudFront::StreamingDistribution` |  |
| `AWS::Lambda::Function` |  |
| `AWS::NetworkFirewall::Firewall` |  |
| `AWS::NetworkFirewall::FirewallPolicy` |  |
| `AWS::NetworkFirewall::RuleGroup` |  |
| `AWS::ElasticBeanstalk::Application` |  |
| `AWS::ElasticBeanstalk::ApplicationVersion` |  |
| `AWS::ElasticBeanstalk::Environment` |  |
| `AWS::WAFv2::WebACL` |  |
| `AWS::WAFv2::RuleGroup` |  |
| `AWS::WAFv2::IPSet` |  |
| `AWS::WAFv2::RegexPatternSet` |  |
| `AWS::WAFv2::ManagedRuleSet` |  |
| `AWS::XRay::EncryptionConfig` |  |
| `AWS::SSM::AssociationCompliance` |  |
| `AWS::SSM::PatchCompliance` |  |
| `AWS::Shield::Protection` |  |
| `AWS::ShieldRegional::Protection` |  |
| `AWS::Config::ConformancePackCompliance` |  |
| `AWS::Config::ResourceCompliance` |  |
| `AWS::ApiGateway::Stage` |  |
| `AWS::ApiGateway::RestApi` |  |
| `AWS::ApiGatewayV2::Stage` |  |
| `AWS::ApiGatewayV2::Api` |  |
| `AWS::CodePipeline::Pipeline` |  |
| `AWS::ServiceCatalog::CloudFormationProvisionedProduct` |  |
| `AWS::ServiceCatalog::CloudFormationProduct` |  |
| `AWS::ServiceCatalog::Portfolio` |  |
| `AWS::SQS::Queue` |  |
| `AWS::KMS::Key` |  |
| `AWS::QLDB::Ledger` |  |
| `AWS::SecretsManager::Secret` |  |
| `AWS::SNS::Topic` |  |
| `AWS::SSM::FileData` |  |
| `AWS::Backup::BackupPlan` |  |
| `AWS::Backup::BackupSelection` |  |
| `AWS::Backup::BackupVault` |  |
| `AWS::Backup::RecoveryPoint` |  |
| `AWS::ECR::Repository` |  |
| `AWS::ECS::Cluster` |  |
| `AWS::ECS::Service` |  |
| `AWS::ECS::TaskDefinition` |  |
| `AWS::EFS::AccessPoint` |  |
| `AWS::EFS::FileSystem` |  |
| `AWS::EKS::Cluster` |  |
| `AWS::OpenSearch::Domain` |  |
| `AWS::EC2::TransitGateway` |  |
| `AWS::Kinesis::Stream` |  |
| `AWS::Kinesis::StreamConsumer` |  |
| `AWS::CodeDeploy::Application` |  |
| `AWS::CodeDeploy::DeploymentConfig` |  |
| `AWS::CodeDeploy::DeploymentGroup` |  |
| `AWS::EC2::LaunchTemplate` |  |
| `AWS::ECR::PublicRepository` |  |
| `AWS::GuardDuty::Detector` |  |
| `AWS::EMR::SecurityConfiguration` |  |
| `AWS::SageMaker::CodeRepository` |  |
| `AWS::Route53Resolver::ResolverEndpoint` |  |
| `AWS::Route53Resolver::ResolverRule` |  |
| `AWS::Route53Resolver::ResolverRuleAssociation` |  |
| `AWS::DMS::ReplicationSubnetGroup` |  |
| `AWS::DMS::EventSubscription` |  |
| `AWS::MSK::Cluster` |  |
| `AWS::StepFunctions::Activity` |  |
| `AWS::WorkSpaces::Workspace` |  |
| `AWS::WorkSpaces::ConnectionAlias` |  |
| `AWS::SageMaker::Model` |  |
| `AWS::ElasticLoadBalancingV2::Listener` |  |
| `AWS::StepFunctions::StateMachine` |  |
| `AWS::Batch::JobQueue` |  |
| `AWS::Batch::ComputeEnvironment` |  |
| `AWS::AccessAnalyzer::Analyzer` |  |
| `AWS::Athena::WorkGroup` |  |
| `AWS::Athena::DataCatalog` |  |
| `AWS::Detective::Graph` |  |
| `AWS::GlobalAccelerator::Accelerator` |  |
| `AWS::GlobalAccelerator::EndpointGroup` |  |
| `AWS::GlobalAccelerator::Listener` |  |
| `AWS::EC2::TransitGatewayAttachment` |  |
| `AWS::EC2::TransitGatewayRouteTable` |  |
| `AWS::DMS::Certificate` |  |
| `AWS::AppConfig::Application` |  |
| `AWS::AppSync::GraphQLApi` |  |
| `AWS::DataSync::LocationSMB` |  |
| `AWS::DataSync::LocationFSxLustre` |  |
| `AWS::DataSync::LocationS3` |  |
| `AWS::DataSync::LocationEFS` |  |
| `AWS::DataSync::Task` |  |
| `AWS::DataSync::LocationNFS` |  |
| `AWS::EC2::NetworkInsightsAccessScopeAnalysis` |  |
| `AWS::EKS::FargateProfile` |  |
| `AWS::Glue::Job` |  |
| `AWS::GuardDuty::ThreatIntelSet` |  |
| `AWS::GuardDuty::IPSet` |  |
| `AWS::SageMaker::Workteam` |  |
| `AWS::SageMaker::NotebookInstanceLifecycleConfig` |  |
| `AWS::ServiceDiscovery::Service` |  |
| `AWS::ServiceDiscovery::PublicDnsNamespace` |  |
| `AWS::SES::ContactList` |  |
| `AWS::SES::ConfigurationSet` |  |
| `AWS::Route53::HostedZone` |  |
| `AWS::IoTEvents::Input` |  |
| `AWS::IoTEvents::DetectorModel` |  |
| `AWS::IoTEvents::AlarmModel` |  |
| `AWS::ServiceDiscovery::HttpNamespace` |  |
| `AWS::Events::EventBus` |  |
| `AWS::ImageBuilder::ContainerRecipe` |  |
| `AWS::ImageBuilder::DistributionConfiguration` |  |
| `AWS::ImageBuilder::InfrastructureConfiguration` |  |
| `AWS::DataSync::LocationObjectStorage` |  |
| `AWS::DataSync::LocationHDFS` |  |
| `AWS::Glue::Classifier` |  |
| `AWS::Route53RecoveryReadiness::Cell` |  |
| `AWS::Route53RecoveryReadiness::ReadinessCheck` |  |
| `AWS::ECR::RegistryPolicy` |  |
| `AWS::Backup::ReportPlan` |  |
| `AWS::Lightsail::Certificate` |  |
| `AWS::RUM::AppMonitor` |  |
| `AWS::Events::Endpoint` |  |
| `AWS::SES::ReceiptRuleSet` |  |
| `AWS::Events::Archive` |  |
| `AWS::Events::ApiDestination` |  |
| `AWS::Lightsail::Disk` |  |
| `AWS::FIS::ExperimentTemplate` |  |
| `AWS::DataSync::LocationFSxWindows` |  |
| `AWS::SES::ReceiptFilter` |  |
| `AWS::GuardDuty::Filter` |  |
| `AWS::SES::Template` |  |
| `AWS::AmazonMQ::Broker` |  |
| `AWS::AppConfig::Environment` |  |
| `AWS::AppConfig::ConfigurationProfile` |  |
| `AWS::Cloud9::EnvironmentEC2` |  |
| `AWS::EventSchemas::Registry` |  |
| `AWS::EventSchemas::RegistryPolicy` |  |
| `AWS::EventSchemas::Discoverer` |  |
| `AWS::FraudDetector::Label` |  |
| `AWS::FraudDetector::EntityType` |  |
| `AWS::FraudDetector::Variable` |  |
| `AWS::FraudDetector::Outcome` |  |
| `AWS::IoT::Authorizer` |  |
| `AWS::IoT::SecurityProfile` |  |
| `AWS::IoT::RoleAlias` |  |
| `AWS::IoT::Dimension` |  |
| `AWS::IoTAnalytics::Datastore` |  |
| `AWS::Lightsail::Bucket` |  |
| `AWS::Lightsail::StaticIp` |  |
| `AWS::MediaPackage::PackagingGroup` |  |
| `AWS::Route53RecoveryReadiness::RecoveryGroup` |  |
| `AWS::ResilienceHub::ResiliencyPolicy` |  |
| `AWS::Transfer::Workflow` |  |
| `AWS::EKS::IdentityProviderConfig` |  |
| `AWS::EKS::Addon` |  |
| `AWS::Glue::MLTransform` |  |
| `AWS::IoT::Policy` |  |
| `AWS::IoT::MitigationAction` |  |
| `AWS::IoTTwinMaker::Workspace` |  |
| `AWS::IoTTwinMaker::Entity` |  |
| `AWS::IoTAnalytics::Dataset` |  |
| `AWS::IoTAnalytics::Pipeline` |  |
| `AWS::IoTAnalytics::Channel` |  |
| `AWS::IoTSiteWise::Dashboard` |  |
| `AWS::IoTSiteWise::Project` |  |
| `AWS::IoTSiteWise::Portal` |  |
| `AWS::IoTSiteWise::AssetModel` |  |
| `AWS::IVS::Channel` |  |
| `AWS::IVS::RecordingConfiguration` |  |
| `AWS::IVS::PlaybackKeyPair` |  |
| `AWS::KinesisAnalyticsV2::Application` |  |
| `AWS::RDS::GlobalCluster` |  |
| `AWS::S3::MultiRegionAccessPoint` |  |
| `AWS::DeviceFarm::TestGridProject` |  |
| `AWS::Budgets::BudgetsAction` |  |
| `AWS::Lex::Bot` |  |
| `AWS::CodeGuruReviewer::RepositoryAssociation` |  |
| `AWS::IoT::CustomMetric` |  |
| `AWS::Route53Resolver::FirewallDomainList` |  |
| `AWS::RoboMaker::RobotApplicationVersion` |  |
| `AWS::EC2::TrafficMirrorSession` |  |
| `AWS::IoTSiteWise::Gateway` |  |
| `AWS::Lex::BotAlias` |  |
| `AWS::LookoutMetrics::Alert` |  |
| `AWS::IoT::AccountAuditConfiguration` |  |
| `AWS::EC2::TrafficMirrorTarget` |  |
| `AWS::S3::StorageLens` |  |
| `AWS::IoT::ScheduledAudit` |  |
| `AWS::Events::Connection` |  |
| `AWS::EventSchemas::Schema` |  |
| `AWS::MediaPackage::PackagingConfiguration` |  |
| `AWS::KinesisVideo::SignalingChannel` |  |
| `AWS::AppStream::DirectoryConfig` |  |
| `AWS::LookoutVision::Project` |  |
| `AWS::Route53RecoveryControl::Cluster` |  |
| `AWS::Route53RecoveryControl::SafetyRule` |  |
| `AWS::Route53RecoveryControl::ControlPanel` |  |
| `AWS::Route53RecoveryControl::RoutingControl` |  |
| `AWS::Route53RecoveryReadiness::ResourceSet` |  |
| `AWS::RoboMaker::SimulationApplication` |  |
| `AWS::RoboMaker::RobotApplication` |  |
| `AWS::HealthLake::FHIRDatastore` |  |
| `AWS::Pinpoint::Segment` |  |
| `AWS::Pinpoint::ApplicationSettings` |  |
| `AWS::Events::Rule` |  |
| `AWS::EC2::DHCPOptions` |  |
| `AWS::EC2::NetworkInsightsPath` |  |
| `AWS::EC2::TrafficMirrorFilter` |  |
| `AWS::EC2::IPAM` |  |
| `AWS::IoTTwinMaker::Scene` |  |
| `AWS::NetworkManager::TransitGatewayRegistration` |  |
| `AWS::CustomerProfiles::Domain` |  |
| `AWS::AutoScaling::WarmPool` |  |
| `AWS::Connect::PhoneNumber` |  |
| `AWS::AppConfig::DeploymentStrategy` |  |
| `AWS::AppFlow::Flow` |  |
| `AWS::AuditManager::Assessment` |  |
| `AWS::CloudWatch::MetricStream` |  |
| `AWS::DeviceFarm::InstanceProfile` |  |
| `AWS::DeviceFarm::Project` |  |
| `AWS::EC2::EC2Fleet` |  |
| `AWS::EC2::SubnetRouteTableAssociation` |  |
| `AWS::ECR::PullThroughCacheRule` |  |
| `AWS::GroundStation::Config` |  |
| `AWS::ImageBuilder::ImagePipeline` |  |
| `AWS::IoT::FleetMetric` |  |
| `AWS::IoTWireless::ServiceProfile` |  |
| `AWS::NetworkManager::Device` |  |
| `AWS::NetworkManager::GlobalNetwork` |  |
| `AWS::NetworkManager::Link` |  |
| `AWS::NetworkManager::Site` |  |
| `AWS::Panorama::Package` |  |
| `AWS::Pinpoint::App` |  |
| `AWS::Redshift::ScheduledAction` |  |
| `AWS::Route53Resolver::FirewallRuleGroupAssociation` |  |
| `AWS::SageMaker::AppImageConfig` |  |
| `AWS::SageMaker::Image` |  |
| `AWS::ECS::TaskSet` |  |
| `AWS::Cassandra::Keyspace` |  |
| `AWS::Signer::SigningProfile` |  |
| `AWS::Amplify::App` |  |
| `AWS::AppMesh::VirtualNode` |  |
| `AWS::AppMesh::VirtualService` |  |
| `AWS::AppRunner::VpcConnector` |  |
| `AWS::AppStream::Application` |  |
| `AWS::CodeArtifact::Repository` |  |
| `AWS::EC2::PrefixList` |  |
| `AWS::EC2::SpotFleet` |  |
| `AWS::Evidently::Project` |  |
| `AWS::Forecast::Dataset` |  |
| `AWS::IAM::SAMLProvider` |  |
| `AWS::IAM::ServerCertificate` |  |
| `AWS::Pinpoint::Campaign` |  |
| `AWS::Pinpoint::InAppTemplate` |  |
| `AWS::SageMaker::Domain` |  |
| `AWS::Transfer::Agreement` |  |
| `AWS::Transfer::Connector` |  |
| `AWS::KinesisFirehose::DeliveryStream` |  |
| `AWS::Amplify::Branch` |  |
| `AWS::AppIntegrations::EventIntegration` |  |
| `AWS::AppMesh::Route` |  |
| `AWS::Athena::PreparedStatement` |  |
| `AWS::EC2::IPAMScope` |  |
| `AWS::Evidently::Launch` |  |
| `AWS::Forecast::DatasetGroup` |  |
| `AWS::GreengrassV2::ComponentVersion` |  |
| `AWS::GroundStation::MissionProfile` |  |
| `AWS::MediaConnect::FlowEntitlement` |  |
| `AWS::MediaConnect::FlowVpcInterface` |  |
| `AWS::MediaTailor::PlaybackConfiguration` |  |
| `AWS::MSK::Configuration` |  |
| `AWS::Personalize::Dataset` |  |
| `AWS::Personalize::Schema` |  |
| `AWS::Personalize::Solution` |  |
| `AWS::Pinpoint::EmailTemplate` |  |
| `AWS::Pinpoint::EventStream` |  |
| `AWS::ResilienceHub::App` |  |
| `AWS::ACMPCA::CertificateAuthority` |  |
| `AWS::AppConfig::HostedConfigurationVersion` |  |
| `AWS::AppMesh::VirtualGateway` |  |
| `AWS::AppMesh::VirtualRouter` |  |
| `AWS::AppRunner::Service` |  |
| `AWS::CustomerProfiles::ObjectType` |  |
| `AWS::DMS::Endpoint` |  |
| `AWS::EC2::CapacityReservation` |  |
| `AWS::EC2::ClientVpnEndpoint` |  |
| `AWS::Kendra::Index` |  |
| `AWS::KinesisVideo::Stream` |  |
| `AWS::Logs::Destination` |  |
| `AWS::Pinpoint::EmailChannel` |  |
| `AWS::S3::AccessPoint` |  |
| `AWS::NetworkManager::CustomerGatewayAssociation` |  |
| `AWS::NetworkManager::LinkAssociation` |  |
| `AWS::IoTWireless::MulticastGroup` |  |
| `AWS::Personalize::DatasetGroup` |  |
| `AWS::IoTTwinMaker::ComponentType` |  |
| `AWS::CodeBuild::ReportGroup` |  |
| `AWS::SageMaker::FeatureGroup` |  |
| `AWS::MSK::BatchScramSecret` |  |
| `AWS::AppStream::Stack` |  |
| `AWS::IoT::JobTemplate` |  |
| `AWS::IoTWireless::FuotaTask` |  |
| `AWS::IoT::ProvisioningTemplate` |  |
| `AWS::InspectorV2::Filter` |  |
| `AWS::Route53Resolver::ResolverQueryLoggingConfigAssociation` |  |
| `AWS::ServiceDiscovery::Instance` |  |
| `AWS::Transfer::Certificate` |  |
| `AWS::MediaConnect::FlowSource` |  |
| `AWS::APS::RuleGroupsNamespace` |  |
| `AWS::CodeGuruProfiler::ProfilingGroup` |  |
| `AWS::Route53Resolver::ResolverQueryLoggingConfig` |  |
| `AWS::Batch::SchedulingPolicy` |  |
| `AWS::ACMPCA::CertificateAuthorityActivation` |  |
| `AWS::AppMesh::GatewayRoute` |  |
| `AWS::AppMesh::Mesh` |  |
| `AWS::Connect::Instance` |  |
| `AWS::Connect::QuickConnect` |  |
| `AWS::EC2::CarrierGateway` |  |
| `AWS::EC2::IPAMPool` |  |
| `AWS::EC2::TransitGatewayConnect` |  |
| `AWS::EC2::TransitGatewayMulticastDomain` |  |
| `AWS::ECS::CapacityProvider` |  |
| `AWS::IAM::InstanceProfile` |  |
| `AWS::IoT::CACertificate` |  |
| `AWS::IoTTwinMaker::SyncJob` |  |
| `AWS::KafkaConnect::Connector` |  |
| `AWS::Lambda::CodeSigningConfig` |  |
| `AWS::NetworkManager::ConnectPeer` |  |
| `AWS::ResourceExplorer2::Index` |  |
| `AWS::AppStream::Fleet` |  |
| `AWS::Cognito::UserPool` |  |
| `AWS::Cognito::UserPoolClient` |  |
| `AWS::Cognito::UserPoolGroup` |  |
| `AWS::EC2::NetworkInsightsAccessScope` |  |
| `AWS::EC2::NetworkInsightsAnalysis` |  |
| `AWS::Grafana::Workspace` |  |
| `AWS::GroundStation::DataflowEndpointGroup` |  |
| `AWS::ImageBuilder::ImageRecipe` |  |
| `AWS::KMS::Alias` |  |
| `AWS::M2::Environment` |  |
| `AWS::QuickSight::DataSource` |  |
| `AWS::QuickSight::Template` |  |
| `AWS::QuickSight::Theme` |  |
| `AWS::RDS::OptionGroup` |  |
| `AWS::Redshift::EndpointAccess` |  |
| `AWS::Route53Resolver::FirewallRuleGroup` |  |
| `AWS::SSM::Document` |  |
| `AWS::AppConfig::ExtensionAssociation` |  |
| `AWS::AppIntegrations::Application` |  |
| `AWS::AppSync::ApiCache` |  |
| `AWS::Bedrock::Guardrail` |  |
| `AWS::Bedrock::KnowledgeBase` |  |
| `AWS::Cognito::IdentityPool` |  |
| `AWS::Connect::Rule` |  |
| `AWS::Connect::User` |  |
| `AWS::EC2::ClientVpnTargetNetworkAssociation` |  |
| `AWS::EC2::EIPAssociation` |  |
| `AWS::EC2::IPAMResourceDiscovery` |  |
| `AWS::EC2::IPAMResourceDiscoveryAssociation` |  |
| `AWS::EC2::InstanceConnectEndpoint` |  |
| `AWS::EC2::SnapshotBlockPublicAccess` |  |
| `AWS::EC2::VPCBlockPublicAccessExclusion` |  |
| `AWS::EC2::VPCBlockPublicAccessOptions` |  |
| `AWS::EC2::VPCEndpointConnectionNotification` |  |
| `AWS::EC2::VPNConnectionRoute` |  |
| `AWS::Evidently::Segment` |  |
| `AWS::IAM::OIDCProvider` |  |
| `AWS::InspectorV2::Activation` |  |
| `AWS::MSK::ClusterPolicy` |  |
| `AWS::MSK::VpcConnection` |  |
| `AWS::MediaConnect::Gateway` |  |
| `AWS::MemoryDB::SubnetGroup` |  |
| `AWS::OpenSearchServerless::Collection` |  |
| `AWS::OpenSearchServerless::VpcEndpoint` |  |
| `AWS::Redshift::EndpointAuthorization` |  |
| `AWS::Route53Profiles::Profile` |  |
| `AWS::S3::StorageLensGroup` |  |
| `AWS::S3Express::BucketPolicy` |  |
| `AWS::S3Express::DirectoryBucket` |  |
| `AWS::SageMaker::InferenceExperiment` |  |
| `AWS::SecurityHub::Standard` |  |
| `AWS::Transfer::Profile` |  |
| `AWS::CloudFormation::StackSet` |  |
| `AWS::MediaPackageV2::Channel` |  |
| `AWS::S3::AccessGrantsLocation` |  |
| `AWS::S3::AccessGrant` |  |
| `AWS::S3::AccessGrantsInstance` |  |
| `AWS::EMRServerless::Application` |  |
| `AWS::Config::AggregationAuthorization` |  |
| `AWS::Bedrock::ApplicationInferenceProfile` |  |
| `AWS::ApiGatewayV2::Integration` |  |
| `AWS::SageMaker::MlflowTrackingServer` |  |
| `AWS::SageMaker::ModelBiasJobDefinition` |  |
| `AWS::SecretsManager::RotationSchedule` |  |
| `AWS::Deadline::QueueFleetAssociation` |  |
| `AWS::ECR::RepositoryCreationTemplate` |  |
| `AWS::CloudFormation::LambdaHook` |  |
| `AWS::EC2::SubnetNetworkAclAssociation` |  |
| `AWS::ApiGateway::UsagePlan` |  |
| `AWS::AppConfig::Extension` |  |
| `AWS::Deadline::Fleet` |  |
| `AWS::EMR::Studio` |  |
| `AWS::S3Tables::TableBucket` |  |
| `AWS::CloudFront::RealtimeLogConfig` |  |
| `AWS::BackupGateway::Hypervisor` |  |
| `AWS::BCMDataExports::Export` |  |
| `AWS::CloudFormation::GuardHook` |  |
| `AWS::CloudFront::PublicKey` |  |
| `AWS::CloudTrail::EventDataStore` |  |
| `AWS::EntityResolution::IdMappingWorkflow` |  |
| `AWS::EntityResolution::SchemaMapping` |  |
| `AWS::IoT::DomainConfiguration` |  |
| `AWS::PCAConnectorAD::DirectoryRegistration` |  |
| `AWS::RDS::Integration` |  |
| `AWS::Config::ConformancePack` |  |
| `AWS::RolesAnywhere::Profile` |  |
| `AWS::CodeArtifact::Domain` |  |
| `AWS::Backup::RestoreTestingPlan` |  |
| `AWS::Config::StoredQuery` |  |
| `AWS::SageMaker::DataQualityJobDefinition` |  |
| `AWS::SageMaker::ModelExplainabilityJobDefinition` |  |
| `AWS::SageMaker::ModelQualityJobDefinition` |  |
| `AWS::SageMaker::StudioLifecycleConfig` |  |
| `AWS::SES::DedicatedIpPool` |  |
| `AWS::SES::MailManagerTrafficPolicy` |  |
| `AWS::SSM::ResourceDataSync` |  |
| `AWS::BedrockAgentCore::Runtime` |  |
| `AWS::BedrockAgentCore::BrowserCustom` |  |
| `AWS::ElasticLoadBalancingV2::TargetGroup` |  |
| `AWS::EMRContainers::VirtualCluster` |  |
| `AWS::EntityResolution::MatchingWorkflow` |  |
| `AWS::IoTCoreDeviceAdvisor::SuiteDefinition` |  |
| `AWS::EC2::SecurityGroupVpcAssociation` |  |
| `AWS::EC2::VerifiedAccessInstance` |  |
| `AWS::KafkaConnect::CustomPlugin` |  |
| `AWS::NetworkManager::TransitGatewayPeering` |  |
| `AWS::OpenSearchServerless::SecurityConfig` |  |
| `AWS::Redshift::Integration` |  |
| `AWS::RolesAnywhere::TrustAnchor` |  |
| `AWS::Route53Profiles::ProfileAssociation` |  |
| `AWS::SSMIncidents::ResponsePlan` |  |
| `AWS::Transfer::Server` |  |
| `AWS::Glue::Database` |  |
| `AWS::Organizations::OrganizationalUnit` |  |
| `AWS::EC2::IPAMPoolCidr` |  |
| `AWS::EC2::VPCGatewayAttachment` |  |
| `AWS::Bedrock::Prompt` |  |
| `AWS::Comprehend::Flywheel` |  |
| `AWS::DataSync::Agent` |  |
| `AWS::MediaTailor::LiveSource` |  |
| `AWS::MSK::ServerlessCluster` |  |
| `AWS::IoTSiteWise::Asset` |  |
| `AWS::B2BI::Capability` |  |
| `AWS::CloudFront::KeyValueStore` |  |
| `AWS::Deadline::Monitor` |  |
| `AWS::GuardDuty::MalwareProtectionPlan` |  |
| `AWS::Location::APIKey` |  |
| `AWS::MediaPackageV2::OriginEndpoint` |  |
| `AWS::PCAConnectorAD::Connector` |  |
| `AWS::S3Tables::TableBucketPolicy` |  |
| `AWS::SecretsManager::ResourcePolicy` |  |
| `AWS::SSMContacts::Contact` |  |
| `AWS::IoT::ThingGroup` |  |
| `AWS::ImageBuilder::LifecyclePolicy` |  |
| `AWS::GameLift::Build` |  |
| `AWS::ECR::ReplicationConfiguration` |  |
| `AWS::EC2::SubnetCidrBlock` |  |
| `AWS::Connect::SecurityProfile` |  |
| `AWS::CleanRoomsML::TrainingDataset` |  |
| `AWS::AppStream::AppBlockBuilder` |  |
| `AWS::Route53::DNSSEC` |  |
| `AWS::SageMaker::UserProfile` |  |
| `AWS::ApiGateway::Method` |  |

### ResourceValue

- Kind: structure
- The dynamic value of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | [ResourceValueType](shapes-2.md#resourcevaluetype) | yes |  | The value is a resource ID. |

### ResourceValueType

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE_ID` |  |

### RetentionConfiguration

- Kind: structure
- An object with the name of the retention configuration and the retention period in days. The object stores the configuration for data retention in Config.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[\w\-]+$` | The name of the retention configuration object. |
| `RetentionPeriodInDays` | integer | yes | range 30..2557 | Number of days Config stores your historical information.<br>Note:<br>Currently, only applicable to the configuration item history. |

### RuleEvaluationVisibility

- Kind: enum

| Value | Description |
|---|---|
| `EXTERNAL` |  |
| `INTERNAL` |  |

### Scope

- Kind: structure
- Defines which resources trigger an evaluation for an Config rule. The scope can include one or more resource types, a combination of a tag key and value, or a combination of one resource type and one resource ID. Specify a scope to constrain which resources trigger an evaluation for a rule. Otherwise, evaluations for the rule are triggered when any resource in your recording group changes in configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceResourceTypes` | list<string> | no | length 0..100 | The resource types of only those Amazon Web Services resources that you want to trigger an evaluation for the rule. You can only specify one type if you also specify a resource ID for `ComplianceResourceId`. |
| `TagKey` | string | no | length 1..128 | The tag key that is applied to only those Amazon Web Services resources that you want to trigger an evaluation for the rule. |
| `TagValue` | string | no | length 1..256 | The tag value applied to only those Amazon Web Services resources that you want to trigger an evaluation for the rule. If you specify a value for `TagValue`, you must also specify a value for `TagKey`. |
| `ComplianceResourceId` | string | no | length 1..768 | The ID of the only Amazon Web Services resource that you want to trigger an evaluation for the rule. If you specify a resource ID, you must specify one resource type for `ComplianceResourceTypes`. |
| `ServicePrincipals` | list<string> | no | length 0..100 | The service principals of the Amazon Web Services services for the rule.<br>Note:<br>The field is populated only if the service-linked rule is created by a service. The field is empty if you create your own rule. |

### ScopeConfiguration

- Kind: structure
- Specifies the scope of resources to record from a third-party cloud service provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeType` | string | yes | length 1..256 | The type of scope for the third-party cloud resources. Valid values include:<br>- `tenant` – Applies to all resources in an Azure tenant<br>- `subscription` – Applies to resources in the Azure subscriptions you specify<br>- `organization` – Applies to all resources in a Google Cloud organization<br>- `project` – Applies to resources in the Google Cloud projects you specify |
| `scopeValues` | list<string> | no |  | The list of specific scope values for the third-party cloud resources. For example, a list of Azure subscription IDs, or a list of Google Cloud project IDs. Don't specify `scopeValues` when `scopeType` is `tenant` or `organization`. |
| `allRegions` | boolean | yes | model default `false` | Specifies whether to record resources from all supported regions for the third-party cloud service provider. |
| `includedRegions` | list<string> | no | length 0..200 | The list of regions from the third-party cloud service provider to include when recording resources. Used when `allRegions` is set to `false`. |

### SortBy

- Kind: enum

| Value | Description |
|---|---|
| `SCORE` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### Source

- Kind: structure
- Provides the CustomPolicyDetails, the rule owner (`Amazon Web Services` for managed rules, `CUSTOM_POLICY` for Custom Policy rules, and `CUSTOM_LAMBDA` for Custom Lambda rules), the rule identifier, and the events that cause the evaluation of your Amazon Web Services resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Owner` | [Owner](shapes-2.md#owner) | yes |  | Indicates whether Amazon Web Services or the customer owns and manages the Config rule.<br>Config Managed Rules are predefined rules owned by Amazon Web Services. For more information, see [Config Managed Rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_use-managed-rules.html) in the Config developer guide.<br>Config Custom Rules are rules that you can develop either with Guard (`CUSTOM_POLICY`) or Lambda (`CUSTOM_LAMBDA`). For more information, see [Config Custom Rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_develop-rules.html) in the Config developer guide. |
| `SourceIdentifier` | string | no | length 1..256 | For Config Managed rules, a predefined identifier from a list. For example, `IAM_PASSWORD_POLICY` is a managed rule. To reference a managed rule, see [List of Config Managed Rules](https://docs.aws.amazon.com/config/latest/developerguide/managed-rules-by-aws-config.html).<br>For Config Custom Lambda rules, the identifier is the Amazon Resource Name (ARN) of the rule's Lambda function, such as `arn:aws:lambda:us-east-2:123456789012:function:custom_rule_name`.<br>For Config Custom Policy rules, this field will be ignored. |
| `SourceDetails` | list<[SourceDetail](shapes-2.md#sourcedetail)> | no | length 0..25 | Provides the source and the message types that cause Config to evaluate your Amazon Web Services resources against a rule. It also provides the frequency with which you want Config to run evaluations for the rule if the trigger type is periodic.<br>If the owner is set to `CUSTOM_POLICY`, the only acceptable values for the Config rule trigger message type are `ConfigurationItemChangeNotification` and `OversizedConfigurationItemChangeNotification`. |
| `CustomPolicyDetails` | [CustomPolicyDetails](shapes-1.md#custompolicydetails) | no |  | Provides the runtime system, policy definition, and whether debug logging is enabled. Required when owner is set to `CUSTOM_POLICY`. |

### SourceDetail

- Kind: structure
- Provides the source and the message types that trigger Config to evaluate your Amazon Web Services resources against a rule. It also provides the frequency with which you want Config to run evaluations for the rule if the trigger type is periodic. You can specify the parameter values for `SourceDetail` only for custom rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventSource` | [EventSource](shapes-1.md#eventsource) | no |  | The source of the event, such as an Amazon Web Services service, that triggers Config to evaluate your Amazon Web Services resources. |
| `MessageType` | [MessageType](shapes-1.md#messagetype) | no |  | The type of notification that triggers Config to run an evaluation for a rule. You can specify the following notification types:<br>- `ConfigurationItemChangeNotification` - Triggers an evaluation when Config delivers a configuration item as a result of a resource change.<br>- `OversizedConfigurationItemChangeNotification` - Triggers an evaluation when Config delivers an oversized configuration item. Config may generate this notification type when a resource changes and the notification exceeds the maximum size allowed by Amazon SNS.<br>- `ScheduledNotification` - Triggers a periodic evaluation at the frequency specified for `MaximumExecutionFrequency`.<br>- `ConfigurationSnapshotDeliveryCompleted` - Triggers a periodic evaluation when Config delivers a configuration snapshot.<br>If you want your custom rule to be triggered by configuration changes, specify two SourceDetail objects, one for `ConfigurationItemChangeNotification` and one for `OversizedConfigurationItemChangeNotification`. |
| `MaximumExecutionFrequency` | [MaximumExecutionFrequency](shapes-1.md#maximumexecutionfrequency) | no |  | The frequency at which you want Config to run evaluations for a custom rule with a periodic trigger. If you specify a value for `MaximumExecutionFrequency`, then `MessageType` must use the `ScheduledNotification` value.<br>Note:<br>By default, rules with a periodic trigger are evaluated every 24 hours. To change the frequency, specify a valid value for the `MaximumExecutionFrequency` parameter.<br>Based on the valid value you choose, Config runs evaluations once for each valid value. For example, if you choose `Three_Hours`, Config runs evaluations once every three hours. In this case, `Three_Hours` is the frequency of this rule. |

### SsmControls

- Kind: structure
- Amazon Web Services Systems Manager (SSM) specific remediation controls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConcurrentExecutionRatePercentage` | integer | no | range 1..100 | The maximum percentage of remediation actions allowed to run in parallel on the non-compliant resources for that specific rule. You can specify a percentage, such as 10%. The default value is 10. |
| `ErrorPercentage` | integer | no | range 1..100 | The percentage of errors that are allowed before SSM stops running automations on non-compliant resources for that specific rule. You can specify a percentage of errors, for example 10%. If you do not specifiy a percentage, the default is 50%. For example, if you set the ErrorPercentage to 40% for 10 non-compliant resources, then SSM stops running the automations when the fifth error is received. |

### StaticValue

- Kind: structure
- The static value of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | yes | length 0..25 | A list of values. For example, the ARN of the assumed role. |

### StatusDetailFilters

- Kind: structure
- Status filter object to filter results based on specific member account ID or status type for an organization Config rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^\d{12}$` | The 12-digit account ID of the member account within an organization. |
| `MemberAccountRuleStatus` | [MemberAccountRuleStatus](shapes-1.md#memberaccountrulestatus) | no |  | Indicates deployment status for Config rule in the member account. When management account calls `PutOrganizationConfigRule` action for the first time, Config rule status is created in the member account. When management account calls `PutOrganizationConfigRule` action for the second time, Config rule status is updated in the member account. Config rule status is deleted when the management account deletes `OrganizationConfigRule` and disables service access for `config-multiaccountsetup.amazonaws.com`.<br>Config sets the state of the rule to:<br>- `CREATE_SUCCESSFUL` when Config rule has been created in the member account.<br>- `CREATE_IN_PROGRESS` when Config rule is being created in the member account.<br>- `CREATE_FAILED` when Config rule creation has failed in the member account.<br>- `DELETE_FAILED` when Config rule deletion has failed in the member account.<br>- `DELETE_IN_PROGRESS` when Config rule is being deleted in the member account.<br>- `DELETE_SUCCESSFUL` when Config rule has been deleted in the member account.<br>- `UPDATE_SUCCESSFUL` when Config rule has been updated in the member account.<br>- `UPDATE_IN_PROGRESS` when Config rule is being updated in the member account.<br>- `UPDATE_FAILED` when Config rule deletion has failed in the member account. |

### StoredQuery

- Kind: structure
- Provides the details of a stored query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryId` | string | no | length 1..36; pattern `^\S+$` | The ID of the query. |
| `QueryArn` | string | no | length 1..500; pattern `^arn:aws[a-z\-]*:config:[a-z\-\d]+:\d+:stored-query/[a-zA-Z0-9-_]+/query-[a-zA-Z\d-_/]+$` | Amazon Resource Name (ARN) of the query. For example, arn:partition:service:region:account-id:resource-type/resource-name/resource-id. |
| `QueryName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The name of the query. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | A unique description for the query. |
| `Expression` | string | no | length 1..4096; pattern `^[\s\S]*$` | The expression of the query. For example, `SELECT resourceId, resourceType, supplementaryConfiguration.BucketVersioningConfiguration.status WHERE resourceType = 'AWS::S3::Bucket' AND supplementaryConfiguration.BucketVersioningConfiguration.status = 'Off'.` |

### StoredQueryMetadata

- Kind: structure
- Returns details of a specific query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryId` | string | yes | length 1..36; pattern `^\S+$` | The ID of the query. |
| `QueryArn` | string | yes | length 1..500; pattern `^arn:aws[a-z\-]*:config:[a-z\-\d]+:\d+:stored-query/[a-zA-Z0-9-_]+/query-[a-zA-Z\d-_/]+$` | Amazon Resource Name (ARN) of the query. For example, arn:partition:service:region:account-id:resource-type/resource-name/resource-id. |
| `QueryName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The name of the query. |
| `Description` | string | no | length 0..256; pattern `^[\s\S]*$` | A unique description for the query. |

### Tag

- Kind: structure
- The tags for the resource. The metadata that you apply to a resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | One part of a key-value pair that make up a tag. A key is a general label that acts like a category for more specific tag values. |
| `Value` | string | no | length 0..256 | The optional part of a key-value pair that make up a tag. A value acts as a descriptor within a tag category (key). |

### TemplateSSMDocumentDetails

- Kind: structure
- This API allows you to create a conformance pack template with an Amazon Web Services Systems Manager document (SSM document). To deploy a conformance pack using an SSM document, first create an SSM document with conformance pack content, and then provide the `DocumentName` in the [PutConformancePack API](https://docs.aws.amazon.com/config/latest/APIReference/API_PutConformancePack.html). You can also provide the `DocumentVersion`.<br>The `TemplateSSMDocumentDetails` object contains the name of the SSM document and the version of the SSM document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentName` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,200}$` | The name or Amazon Resource Name (ARN) of the SSM document to use to create a conformance pack. If you use the document name, Config checks only your account and Amazon Web Services Region for the SSM document. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the SSM document to use to create a conformance pack. By default, Config uses the latest version.<br>Note:<br>This field is optional. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
