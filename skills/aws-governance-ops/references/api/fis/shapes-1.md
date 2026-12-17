---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fis/service/2020-12-01/fis-2020-12-01.json
---

# AWS Fault Injection Simulator data types (fis)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `fis`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fis/service/2020-12-01/fis-2020-12-01.json#L213-L226 (shape `ActionTarget`, lines 213-226 of the model file, verbatim):

```json
    "com.amazonaws.fis#ActionTarget": {
      "type": "structure",
      "members": {
        "resourceType": {
          "target": "com.amazonaws.fis#TargetResourceTypeId",
          "traits": {
            "smithy.api#documentation": "<p>The resource type of the target.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Describes a target for an action.</p>"
      }
    },
```

## Options / Props

### AccountTargeting

- Kind: enum

| Value | Description |
|---|---|
| `single-account` |  |
| `multi-account` |  |

### Action

- Kind: structure
- Describes an action. For more information, see [FIS actions](https://docs.aws.amazon.com/fis/latest/userguide/fis-actions-reference.html) in the Fault Injection Service User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 0..128; pattern `^[\S]+$` | The ID of the action. |
| `arn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the action. |
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | The description for the action. |
| `parameters` | map<string, [ActionParameter](shapes-1.md#actionparameter)> | no |  | The action parameters, if applicable. |
| `targets` | map<string, [ActionTarget](shapes-1.md#actiontarget)> | no |  | The supported targets for the action. |
| `tags` | map<string, string> | no | length 0..50 | The tags for the action. |

### ActionParameter

- Kind: structure
- Describes a parameter for an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | The parameter description. |
| `required` | boolean | no |  | Indicates whether the parameter is required. |

### ActionSummary

- Kind: structure
- Provides a summary of an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 0..128; pattern `^[\S]+$` | The ID of the action. |
| `arn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the action. |
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | The description for the action. |
| `targets` | map<string, [ActionTarget](shapes-1.md#actiontarget)> | no |  | The targets for the action. |
| `tags` | map<string, string> | no | length 0..50 | The tags for the action. |

### ActionTarget

- Kind: structure
- Describes a target for an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | no | length 0..128; pattern `^[\S]+$` | The resource type of the target. |

### ActionsMode

- Kind: enum

| Value | Description |
|---|---|
| `skip-all` |  |
| `run-all` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be processed because of a conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..1024; pattern `^[\s\S]+$` |  |

### CreateExperimentTemplateActionInput

- Kind: structure
- Specifies an action for an experiment template.<br>For more information, see [Actions](https://docs.aws.amazon.com/fis/latest/userguide/actions.html) in the Fault Injection Service User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionId` | string | yes | length 0..128; pattern `^[\S]+$` | The ID of the action. The format of the action ID is: aws:service-name:action-type. |
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | A description for the action. |
| `parameters` | map<string, string> | no |  | The parameters for the action, if applicable. |
| `targets` | map<string, string> | no |  | The targets for the action. |
| `startAfter` | list<string> | no |  | The name of the action that must be completed before the current action starts. Omit this parameter to run the action at the start of the experiment. |

### CreateExperimentTemplateExperimentOptionsInput

- Kind: structure
- Specifies experiment options for an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountTargeting` | [AccountTargeting](shapes-1.md#accounttargeting) | no |  | Specifies the account targeting setting for experiment options. |
| `emptyTargetResolutionMode` | [EmptyTargetResolutionMode](shapes-1.md#emptytargetresolutionmode) | no |  | Specifies the empty target resolution mode for experiment options. |

### CreateExperimentTemplateLogConfigurationInput

- Kind: structure
- Specifies the configuration for experiment logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogsConfiguration` | [ExperimentTemplateCloudWatchLogsLogConfigurationInput](shapes-1.md#experimenttemplatecloudwatchlogslogconfigurationinput) | no |  | The configuration for experiment logging to Amazon CloudWatch Logs. |
| `s3Configuration` | [ExperimentTemplateS3LogConfigurationInput](shapes-1.md#experimenttemplates3logconfigurationinput) | no |  | The configuration for experiment logging to Amazon S3. |
| `logSchemaVersion` | integer | yes |  | The schema version. |

### CreateExperimentTemplateReportConfigurationInput

- Kind: structure
- Specifies the configuration for experiment reports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputs` | [ExperimentTemplateReportConfigurationOutputsInput](shapes-1.md#experimenttemplatereportconfigurationoutputsinput) | no |  | The output destinations of the experiment report. |
| `dataSources` | [ExperimentTemplateReportConfigurationDataSourcesInput](shapes-1.md#experimenttemplatereportconfigurationdatasourcesinput) | no |  | The data sources for the experiment report. |
| `preExperimentDuration` | string | no | length 0..32; pattern `^[\S]+$` | The duration before the experiment start time for the data sources to include in the report. |
| `postExperimentDuration` | string | no | length 0..32; pattern `^[\S]+$` | The duration after the experiment end time for the data sources to include in the report. |

### CreateExperimentTemplateStopConditionInput

- Kind: structure
- Specifies a stop condition for an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | yes | length 0..64; pattern `^[\S]+$` | The source for the stop condition. Specify `aws:cloudwatch:alarm` if the stop condition is defined by a CloudWatch alarm. Specify `none` if there is no stop condition. |
| `value` | string | no | length 20..2048; pattern `^[\s\S]+$` | The Amazon Resource Name (ARN) of the CloudWatch alarm. This is required if the source is a CloudWatch alarm. |

### CreateExperimentTemplateTargetInput

- Kind: structure
- Specifies a target for an experiment. You must specify at least one Amazon Resource Name (ARN) or at least one resource tag. You cannot specify both ARNs and tags.<br>For more information, see [Targets](https://docs.aws.amazon.com/fis/latest/userguide/targets.html) in the Fault Injection Service User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 0..128; pattern `^[\S]+$` | The resource type. The resource type must be supported for the specified action. |
| `resourceArns` | list<string> | no | length 0..5 | The Amazon Resource Names (ARNs) of the resources. |
| `resourceTags` | map<string, string> | no | length 0..50 | The tags for the target resources. |
| `filters` | list<[ExperimentTemplateTargetInputFilter](shapes-1.md#experimenttemplatetargetinputfilter)> | no |  | The filters to apply to identify target resources using specific attributes. |
| `selectionMode` | string | yes | length 0..64; pattern `^[\S]+$` | Scopes the identified resources to a specific count of the resources at random, or a percentage of the resources. All identified resources are included in the target.<br>- ALL - Run the action on all identified targets. This is the default.<br>- COUNT(n) - Run the action on the specified number of targets, chosen from the identified targets at random. For example, COUNT(1) selects one of the targets.<br>- PERCENT(n) - Run the action on the specified percentage of targets, chosen from the identified targets at random. For example, PERCENT(25) selects 25% of the targets. |
| `parameters` | map<string, string> | no |  | The resource type parameters. |

### EmptyTargetResolutionMode

- Kind: enum

| Value | Description |
|---|---|
| `fail` |  |
| `skip` |  |

### Experiment

- Kind: structure
- Describes an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 0..64; pattern `^[\S]+$` | The ID of the experiment. |
| `arn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the experiment. |
| `experimentTemplateId` | string | no | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |
| `roleArn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of an IAM role that grants the FIS service permission to perform service actions on your behalf. |
| `state` | [ExperimentState](shapes-1.md#experimentstate) | no |  | The state of the experiment. |
| `targets` | map<string, [ExperimentTarget](shapes-1.md#experimenttarget)> | no |  | The targets for the experiment. |
| `actions` | map<string, [ExperimentAction](shapes-1.md#experimentaction)> | no |  | The actions for the experiment. |
| `stopConditions` | list<[ExperimentStopCondition](shapes-1.md#experimentstopcondition)> | no |  | The stop conditions for the experiment. |
| `creationTime` | timestamp | no |  | The time that the experiment was created. |
| `startTime` | timestamp | no |  | The time that the experiment started. |
| `endTime` | timestamp | no |  | The time that the experiment ended. |
| `tags` | map<string, string> | no | length 0..50 | The tags for the experiment. |
| `logConfiguration` | [ExperimentLogConfiguration](shapes-1.md#experimentlogconfiguration) | no |  | The configuration for experiment logging. |
| `experimentOptions` | [ExperimentOptions](shapes-1.md#experimentoptions) | no |  | The experiment options for the experiment. |
| `targetAccountConfigurationsCount` | long | no | range 0.. | The count of target account configurations for the experiment. |
| `experimentReportConfiguration` | [ExperimentReportConfiguration](shapes-1.md#experimentreportconfiguration) | no |  | The experiment report configuration for the experiment. |
| `experimentReport` | [ExperimentReport](shapes-1.md#experimentreport) | no |  | The experiment report for the experiment. |

### ExperimentAction

- Kind: structure
- Describes the action for an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionId` | string | no | length 0..128; pattern `^[\S]+$` | The ID of the action. |
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | The description for the action. |
| `parameters` | map<string, string> | no |  | The parameters for the action. |
| `targets` | map<string, string> | no |  | The targets for the action. |
| `startAfter` | list<string> | no |  | The name of the action that must be completed before this action starts. |
| `state` | [ExperimentActionState](shapes-1.md#experimentactionstate) | no |  | The state of the action. |
| `startTime` | timestamp | no |  | The time that the action started. |
| `endTime` | timestamp | no |  | The time that the action ended. |

### ExperimentActionState

- Kind: structure
- Describes the state of an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ExperimentActionStatus](shapes-1.md#experimentactionstatus) | no |  | The state of the action. |
| `reason` | string | no | length 0..512; pattern `^[\s\S]+$` | The reason for the state. |

### ExperimentActionStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `initiating` |  |
| `running` |  |
| `completed` |  |
| `cancelled` |  |
| `stopping` |  |
| `stopped` |  |
| `failed` |  |
| `skipped` |  |

### ExperimentCloudWatchLogsLogConfiguration

- Kind: structure
- Describes the configuration for experiment logging to Amazon CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupArn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the destination Amazon CloudWatch Logs log group. |

### ExperimentError

- Kind: structure
- Describes the error when an experiment has `failed`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The Amazon Web Services Account ID where the experiment failure occurred. |
| `code` | string | no | length 0..128; pattern `^[\S]+$` | The error code for the failed experiment. |
| `location` | string | no |  | Context for the section of the experiment template that failed. |

### ExperimentLogConfiguration

- Kind: structure
- Describes the configuration for experiment logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogsConfiguration` | [ExperimentCloudWatchLogsLogConfiguration](shapes-1.md#experimentcloudwatchlogslogconfiguration) | no |  | The configuration for experiment logging to Amazon CloudWatch Logs. |
| `s3Configuration` | [ExperimentS3LogConfiguration](shapes-1.md#experiments3logconfiguration) | no |  | The configuration for experiment logging to Amazon S3. |
| `logSchemaVersion` | integer | no |  | The schema version. |

### ExperimentOptions

- Kind: structure
- Describes the options for an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountTargeting` | [AccountTargeting](shapes-1.md#accounttargeting) | no |  | The account targeting setting for an experiment. |
| `emptyTargetResolutionMode` | [EmptyTargetResolutionMode](shapes-1.md#emptytargetresolutionmode) | no |  | The empty target resolution mode for an experiment. |
| `actionsMode` | [ActionsMode](shapes-1.md#actionsmode) | no |  | The actions mode of the experiment that is set from the StartExperiment API command. |

### ExperimentReport

- Kind: structure
- Describes the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [ExperimentReportState](shapes-1.md#experimentreportstate) | no |  | The state of the experiment report. |
| `s3Reports` | list<[ExperimentReportS3Report](shapes-1.md#experimentreports3report)> | no |  | The S3 destination of the experiment report. |

### ExperimentReportConfiguration

- Kind: structure
- Describes the report configuration for the experiment. For more information, see [Experiment report configurations for AWS FIS](https://docs.aws.amazon.com/fis/latest/userguide/experiment-report-configuration).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputs` | [ExperimentReportConfigurationOutputs](shapes-1.md#experimentreportconfigurationoutputs) | no |  | The output destinations of the experiment report. |
| `dataSources` | [ExperimentReportConfigurationDataSources](shapes-1.md#experimentreportconfigurationdatasources) | no |  | The data sources for the experiment report. |
| `preExperimentDuration` | string | no | length 0..32; pattern `^[\S]+$` | The duration before the experiment start time for the data sources to include in the report. |
| `postExperimentDuration` | string | no | length 0..32; pattern `^[\S]+$` | The duration after the experiment end time for the data sources to include in the report. |

### ExperimentReportConfigurationCloudWatchDashboard

- Kind: structure
- Specifies the CloudWatch dashboard to include in the experiment report. The dashboard widgets will be captured as snapshot graphs within the report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dashboardIdentifier` | string | no | length 0..512; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the CloudWatch dashboard to include in the experiment report. |

### ExperimentReportConfigurationDataSources

- Kind: structure
- Describes the data sources for the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchDashboards` | list<[ExperimentReportConfigurationCloudWatchDashboard](shapes-1.md#experimentreportconfigurationcloudwatchdashboard)> | no |  | The CloudWatch dashboards to include as data sources in the experiment report. |

### ExperimentReportConfigurationOutputs

- Kind: structure
- Describes the output destinations of the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Configuration` | [ExperimentReportConfigurationOutputsS3Configuration](shapes-1.md#experimentreportconfigurationoutputss3configuration) | no |  | The S3 destination for the experiment report. |

### ExperimentReportConfigurationOutputsS3Configuration

- Kind: structure
- Specifies the S3 destination for the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | no | length 3..63; pattern `^[\S]+$` | The name of the S3 bucket where the experiment report will be stored. |
| `prefix` | string | no | length 0..256; pattern `^[\S]+$` | The prefix of the S3 bucket where the experiment report will be stored. |

### ExperimentReportError

- Kind: structure
- Describes the error when experiment report generation has failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no | length 0..128; pattern `^[\s\S]+$` | The error code for the failed experiment report generation. |

### ExperimentReportS3Report

- Kind: structure
- Describes the S3 destination for the report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^[\s\S]+$` | The Amazon Resource Name (ARN) of the generated report. |
| `reportType` | string | no | pattern `^[\s\S]+$` | The report type for the experiment report. |

### ExperimentReportState

- Kind: structure
- Describes the state of the experiment report generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ExperimentReportStatus](shapes-1.md#experimentreportstatus) | no |  | The state of the experiment report generation. |
| `reason` | string | no | length 0..512; pattern `^[\s\S]+$` | The reason for the state of the experiment report generation. |
| `error` | [ExperimentReportError](shapes-1.md#experimentreporterror) | no |  | The error information of the experiment when the experiment report generation has failed. |

### ExperimentReportStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `running` |  |
| `completed` |  |
| `cancelled` |  |
| `failed` |  |

### ExperimentS3LogConfiguration

- Kind: structure
- Describes the configuration for experiment logging to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | no | length 3..63; pattern `^[\S]+$` | The name of the destination bucket. |
| `prefix` | string | no | length 1..700; pattern `^[\s\S]+$` | The bucket prefix. |

### ExperimentState

- Kind: structure
- Describes the state of an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ExperimentStatus](shapes-1.md#experimentstatus) | no |  | The state of the experiment. |
| `reason` | string | no | length 0..512; pattern `^[\s\S]+$` | The reason for the state. |
| `error` | [ExperimentError](shapes-1.md#experimenterror) | no |  | The error information of the experiment when the action has `failed`. |

### ExperimentStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `initiating` |  |
| `running` |  |
| `completed` |  |
| `stopping` |  |
| `stopped` |  |
| `failed` |  |
| `cancelled` |  |

### ExperimentStopCondition

- Kind: structure
- Describes the stop condition for an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 0..64; pattern `^[\S]+$` | The source for the stop condition. |
| `value` | string | no | length 20..2048; pattern `^[\s\S]+$` | The Amazon Resource Name (ARN) of the CloudWatch alarm, if applicable. |

### ExperimentSummary

- Kind: structure
- Provides a summary of an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 0..64; pattern `^[\S]+$` | The ID of the experiment. |
| `arn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the experiment. |
| `experimentTemplateId` | string | no | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |
| `state` | [ExperimentState](shapes-1.md#experimentstate) | no |  | The state of the experiment. |
| `creationTime` | timestamp | no |  | The time that the experiment was created. |
| `tags` | map<string, string> | no | length 0..50 | The tags for the experiment. |
| `experimentOptions` | [ExperimentOptions](shapes-1.md#experimentoptions) | no |  | The experiment options for the experiment. |

### ExperimentTarget

- Kind: structure
- Describes a target for an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | no | length 0..128; pattern `^[\S]+$` | The resource type. |
| `resourceArns` | list<string> | no | length 0..5 | The Amazon Resource Names (ARNs) of the resources. |
| `resourceTags` | map<string, string> | no | length 0..50 | The tags for the target resources. |
| `filters` | list<[ExperimentTargetFilter](shapes-1.md#experimenttargetfilter)> | no |  | The filters to apply to identify target resources using specific attributes. |
| `selectionMode` | string | no | length 0..64; pattern `^[\S]+$` | Scopes the identified resources to a specific count or percentage. |
| `parameters` | map<string, string> | no |  | The resource type parameters. |

### ExperimentTargetAccountConfiguration

- Kind: structure
- Describes a target account configuration for an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of an IAM role for the target account. |
| `accountId` | string | no | length 12..48; pattern `^[\S]+$` | The Amazon Web Services account ID of the target account. |
| `description` | string | no | length 0..512; pattern `^[\s\S]*$` | The description of the target account. |

### ExperimentTargetAccountConfigurationSummary

- Kind: structure
- Provides a summary of a target account configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of an IAM role for the target account. |
| `accountId` | string | no | length 12..48; pattern `^[\S]+$` | The Amazon Web Services account ID of the target account. |
| `description` | string | no | length 0..512; pattern `^[\s\S]*$` | The description of the target account. |

### ExperimentTargetFilter

- Kind: structure
- Describes a filter used for the target resources in an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | no | length 0..256; pattern `^[\S]+$` | The attribute path for the filter. |
| `values` | list<string> | no |  | The attribute values for the filter. |

### ExperimentTemplate

- Kind: structure
- Describes an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |
| `arn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the experiment template. |
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | The description for the experiment template. |
| `targets` | map<string, [ExperimentTemplateTarget](shapes-1.md#experimenttemplatetarget)> | no |  | The targets for the experiment. |
| `actions` | map<string, [ExperimentTemplateAction](shapes-1.md#experimenttemplateaction)> | no |  | The actions for the experiment. |
| `stopConditions` | list<[ExperimentTemplateStopCondition](shapes-1.md#experimenttemplatestopcondition)> | no |  | The stop conditions for the experiment. |
| `creationTime` | timestamp | no |  | The time the experiment template was created. |
| `lastUpdateTime` | timestamp | no |  | The time the experiment template was last updated. |
| `roleArn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of an IAM role. |
| `tags` | map<string, string> | no | length 0..50 | The tags for the experiment template. |
| `logConfiguration` | [ExperimentTemplateLogConfiguration](shapes-1.md#experimenttemplatelogconfiguration) | no |  | The configuration for experiment logging. |
| `experimentOptions` | [ExperimentTemplateExperimentOptions](shapes-1.md#experimenttemplateexperimentoptions) | no |  | The experiment options for an experiment template. |
| `targetAccountConfigurationsCount` | long | no | range 0.. | The count of target account configurations for the experiment template. |
| `experimentReportConfiguration` | [ExperimentTemplateReportConfiguration](shapes-1.md#experimenttemplatereportconfiguration) | no |  | Describes the report configuration for the experiment template. |

### ExperimentTemplateAction

- Kind: structure
- Describes an action for an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionId` | string | no | length 0..128; pattern `^[\S]+$` | The ID of the action. |
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | A description for the action. |
| `parameters` | map<string, string> | no |  | The parameters for the action. |
| `targets` | map<string, string> | no |  | The targets for the action. |
| `startAfter` | list<string> | no |  | The name of the action that must be completed before the current action starts. |

### ExperimentTemplateCloudWatchLogsLogConfiguration

- Kind: structure
- Describes the configuration for experiment logging to Amazon CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupArn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the destination Amazon CloudWatch Logs log group. |

### ExperimentTemplateCloudWatchLogsLogConfigurationInput

- Kind: structure
- Specifies the configuration for experiment logging to Amazon CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupArn` | string | yes | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the destination Amazon CloudWatch Logs log group. |

### ExperimentTemplateExperimentOptions

- Kind: structure
- Describes the experiment options for an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountTargeting` | [AccountTargeting](shapes-1.md#accounttargeting) | no |  | The account targeting setting for an experiment template. |
| `emptyTargetResolutionMode` | [EmptyTargetResolutionMode](shapes-1.md#emptytargetresolutionmode) | no |  | The empty target resolution mode for an experiment template. |

### ExperimentTemplateLogConfiguration

- Kind: structure
- Describes the configuration for experiment logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogsConfiguration` | [ExperimentTemplateCloudWatchLogsLogConfiguration](shapes-1.md#experimenttemplatecloudwatchlogslogconfiguration) | no |  | The configuration for experiment logging to Amazon CloudWatch Logs. |
| `s3Configuration` | [ExperimentTemplateS3LogConfiguration](shapes-1.md#experimenttemplates3logconfiguration) | no |  | The configuration for experiment logging to Amazon S3. |
| `logSchemaVersion` | integer | no |  | The schema version. |

### ExperimentTemplateReportConfiguration

- Kind: structure
- Describes the experiment report configuration. For more information, see [Experiment report configurations for AWS FIS](https://docs.aws.amazon.com/fis/latest/userguide/experiment-report-configuration).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputs` | [ExperimentTemplateReportConfigurationOutputs](shapes-1.md#experimenttemplatereportconfigurationoutputs) | no |  | Describes the output destinations of the experiment report. |
| `dataSources` | [ExperimentTemplateReportConfigurationDataSources](shapes-1.md#experimenttemplatereportconfigurationdatasources) | no |  | The data sources for the experiment report. |
| `preExperimentDuration` | string | no | length 0..32; pattern `^[\S]+$` | The duration before the experiment start time for the data sources to include in the report. |
| `postExperimentDuration` | string | no | length 0..32; pattern `^[\S]+$` | The duration after the experiment end time for the data sources to include in the report. |

### ExperimentTemplateReportConfigurationCloudWatchDashboard

- Kind: structure
- The CloudWatch dashboards to include as data sources in the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dashboardIdentifier` | string | no | length 0..512; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the CloudWatch dashboard to include in the experiment report. |

### ExperimentTemplateReportConfigurationDataSources

- Kind: structure
- Describes the data sources for the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchDashboards` | list<[ExperimentTemplateReportConfigurationCloudWatchDashboard](shapes-1.md#experimenttemplatereportconfigurationcloudwatchdashboard)> | no |  | The CloudWatch dashboards to include as data sources in the experiment report. |

### ExperimentTemplateReportConfigurationDataSourcesInput

- Kind: structure
- Specifies the data sources for the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchDashboards` | list<[ReportConfigurationCloudWatchDashboardInput](shapes-1.md#reportconfigurationcloudwatchdashboardinput)> | no |  | The CloudWatch dashboards to include as data sources in the experiment report. |

### ExperimentTemplateReportConfigurationOutputs

- Kind: structure
- The output destinations of the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Configuration` | [ReportConfigurationS3Output](shapes-1.md#reportconfigurations3output) | no |  | The S3 destination for the experiment report. |

### ExperimentTemplateReportConfigurationOutputsInput

- Kind: structure
- Specifies the outputs for the experiment templates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Configuration` | [ReportConfigurationS3OutputInput](shapes-1.md#reportconfigurations3outputinput) | no |  | The S3 destination for the experiment report. |

### ExperimentTemplateS3LogConfiguration

- Kind: structure
- Describes the configuration for experiment logging to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | no | length 3..63; pattern `^[\S]+$` | The name of the destination bucket. |
| `prefix` | string | no | length 1..700; pattern `^[\s\S]+$` | The bucket prefix. |

### ExperimentTemplateS3LogConfigurationInput

- Kind: structure
- Specifies the configuration for experiment logging to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..63; pattern `^[\S]+$` | The name of the destination bucket. |
| `prefix` | string | no | length 1..700; pattern `^[\s\S]+$` | The bucket prefix. |

### ExperimentTemplateStopCondition

- Kind: structure
- Describes a stop condition for an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 0..64; pattern `^[\S]+$` | The source for the stop condition. |
| `value` | string | no | length 20..2048; pattern `^[\s\S]+$` | The Amazon Resource Name (ARN) of the CloudWatch alarm, if applicable. |

### ExperimentTemplateSummary

- Kind: structure
- Provides a summary of an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |
| `arn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the experiment template. |
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | The description of the experiment template. |
| `creationTime` | timestamp | no |  | The time that the experiment template was created. |
| `lastUpdateTime` | timestamp | no |  | The time that the experiment template was last updated. |
| `tags` | map<string, string> | no | length 0..50 | The tags for the experiment template. |

### ExperimentTemplateTarget

- Kind: structure
- Describes a target for an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | no | length 0..128; pattern `^[\S]+$` | The resource type. |
| `resourceArns` | list<string> | no | length 0..5 | The Amazon Resource Names (ARNs) of the targets. |
| `resourceTags` | map<string, string> | no | length 0..50 | The tags for the target resources. |
| `filters` | list<[ExperimentTemplateTargetFilter](shapes-1.md#experimenttemplatetargetfilter)> | no |  | The filters to apply to identify target resources using specific attributes. |
| `selectionMode` | string | no | length 0..64; pattern `^[\S]+$` | Scopes the identified resources to a specific count or percentage. |
| `parameters` | map<string, string> | no |  | The resource type parameters. |

### ExperimentTemplateTargetFilter

- Kind: structure
- Describes a filter used for the target resources in an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | no | length 0..256; pattern `^[\S]+$` | The attribute path for the filter. |
| `values` | list<string> | no |  | The attribute values for the filter. |

### ExperimentTemplateTargetInputFilter

- Kind: structure
- Specifies a filter used for the target resource input in an experiment template.<br>For more information, see [Resource filters](https://docs.aws.amazon.com/fis/latest/userguide/targets.html#target-filters) in the Fault Injection Service User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 0..256; pattern `^[\S]+$` | The attribute path for the filter. |
| `values` | list<string> | yes |  | The attribute values for the filter. |

### ReportConfigurationCloudWatchDashboardInput

- Kind: structure
- Specifies the CloudWatch dashboard for the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dashboardIdentifier` | string | no | length 0..512; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the CloudWatch dashboard to include in the experiment report. |

### ReportConfigurationS3Output

- Kind: structure
- Describes the S3 destination for the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | no | length 3..63; pattern `^[\S]+$` | The name of the S3 bucket where the experiment report will be stored. |
| `prefix` | string | no | length 0..256; pattern `^[\S]+$` | The prefix of the S3 bucket where the experiment report will be stored. |

### ReportConfigurationS3OutputInput

- Kind: structure
- Specifies the S3 destination for the experiment report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | no | length 3..63; pattern `^[\S]+$` | The name of the S3 bucket where the experiment report will be stored. |
| `prefix` | string | no | length 0..256; pattern `^[\S]+$` | The prefix of the S3 bucket where the experiment report will be stored. |

### ResolvedTarget

- Kind: structure
- Describes a resolved target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | no | length 0..128; pattern `^[\S]+$` | The resource type of the target. |
| `targetName` | string | no | length 0..64; pattern `^[\S]+$` | The name of the target. |
| `targetInformation` | map<string, string> | no |  | Information about the target. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..1024; pattern `^[\s\S]+$` |  |

### SafetyLever

- Kind: structure
- Describes a safety lever.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 0..64; pattern `^[\S]+$` | The ID of the safety lever. |
| `arn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the safety lever. |
| `state` | [SafetyLeverState](shapes-1.md#safetyleverstate) | no |  | The state of the safety lever. |

### SafetyLeverState

- Kind: structure
- Describes the state of the safety lever.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [SafetyLeverStatus](shapes-1.md#safetyleverstatus) | no |  | The state of the safety lever. |
| `reason` | string | no |  | The reason for the state of the safety lever. |

### SafetyLeverStatus

- Kind: enum

| Value | Description |
|---|---|
| `disengaged` |  |
| `engaged` |  |
| `engaging` |  |

### SafetyLeverStatusInput

- Kind: enum

| Value | Description |
|---|---|
| `disengaged` |  |
| `engaged` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded your service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..1024; pattern `^[\s\S]+$` |  |

### StartExperimentExperimentOptionsInput

- Kind: structure
- Specifies experiment options for running an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionsMode` | [ActionsMode](shapes-1.md#actionsmode) | no |  | Specifies the actions mode for experiment options. |

### TargetAccountConfiguration

- Kind: structure
- Describes a target account configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of an IAM role for the target account. |
| `accountId` | string | no | length 12..48; pattern `^[\S]+$` | The Amazon Web Services account ID of the target account. |
| `description` | string | no | length 0..512; pattern `^[\s\S]*$` | The description of the target account. |

### TargetAccountConfigurationSummary

- Kind: structure
- Provides a summary of a target account configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of an IAM role for the target account. |
| `accountId` | string | no | length 12..48; pattern `^[\S]+$` | The Amazon Web Services account ID of the target account. |
| `description` | string | no | length 0..512; pattern `^[\s\S]*$` | The description of the target account. |

### TargetResourceType

- Kind: structure
- Describes a resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | no | length 0..128; pattern `^[\S]+$` | The resource type. |
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | A description of the resource type. |
| `parameters` | map<string, [TargetResourceTypeParameter](shapes-1.md#targetresourcetypeparameter)> | no |  | The parameters for the resource type. |

### TargetResourceTypeParameter

- Kind: structure
- Describes the parameters for a resource type. Use parameters to determine which tasks are identified during target resolution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | A description of the parameter. |
| `required` | boolean | no |  | Indicates whether the parameter is required. |

### TargetResourceTypeSummary

- Kind: structure
- Describes a resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | no | length 0..128; pattern `^[\S]+$` | The resource type. |
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | A description of the resource type. |

### UpdateExperimentTemplateActionInputItem

- Kind: structure
- Specifies an action for an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionId` | string | no | length 0..128; pattern `^[\S]+$` | The ID of the action. |
| `description` | string | no | length 0..512; pattern `^[\s\S]+$` | A description for the action. |
| `parameters` | map<string, string> | no |  | The parameters for the action, if applicable. |
| `targets` | map<string, string> | no |  | The targets for the action. |
| `startAfter` | list<string> | no |  | The name of the action that must be completed before the current action starts. Omit this parameter to run the action at the start of the experiment. |

### UpdateExperimentTemplateExperimentOptionsInput

- Kind: structure
- Specifies an experiment option for an experiment template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `emptyTargetResolutionMode` | [EmptyTargetResolutionMode](shapes-1.md#emptytargetresolutionmode) | no |  | The empty target resolution mode of the experiment template. |

### UpdateExperimentTemplateLogConfigurationInput

- Kind: structure
- Specifies the configuration for experiment logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogsConfiguration` | [ExperimentTemplateCloudWatchLogsLogConfigurationInput](shapes-1.md#experimenttemplatecloudwatchlogslogconfigurationinput) | no |  | The configuration for experiment logging to Amazon CloudWatch Logs. |
| `s3Configuration` | [ExperimentTemplateS3LogConfigurationInput](shapes-1.md#experimenttemplates3logconfigurationinput) | no |  | The configuration for experiment logging to Amazon S3. |
| `logSchemaVersion` | integer | no |  | The schema version. |

### UpdateExperimentTemplateReportConfigurationInput

- Kind: structure
- Specifies the input for the experiment report configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputs` | [ExperimentTemplateReportConfigurationOutputsInput](shapes-1.md#experimenttemplatereportconfigurationoutputsinput) | no |  | Describes the output destinations of the experiment report. |
| `dataSources` | [ExperimentTemplateReportConfigurationDataSourcesInput](shapes-1.md#experimenttemplatereportconfigurationdatasourcesinput) | no |  | The data sources for the experiment report. |
| `preExperimentDuration` | string | no | length 0..32; pattern `^[\S]+$` | The duration before the experiment start time for the data sources to include in the report. |
| `postExperimentDuration` | string | no | length 0..32; pattern `^[\S]+$` | The duration after the experiment end time for the data sources to include in the report. |

### UpdateExperimentTemplateStopConditionInput

- Kind: structure
- Specifies a stop condition for an experiment. You can define a stop condition as a CloudWatch alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | yes | length 0..64; pattern `^[\S]+$` | The source for the stop condition. Specify `aws:cloudwatch:alarm` if the stop condition is defined by a CloudWatch alarm. Specify `none` if there is no stop condition. |
| `value` | string | no | length 20..2048; pattern `^[\s\S]+$` | The Amazon Resource Name (ARN) of the CloudWatch alarm. |

### UpdateExperimentTemplateTargetInput

- Kind: structure
- Specifies a target for an experiment. You must specify at least one Amazon Resource Name (ARN) or at least one resource tag. You cannot specify both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 0..128; pattern `^[\S]+$` | The resource type. The resource type must be supported for the specified action. |
| `resourceArns` | list<string> | no | length 0..5 | The Amazon Resource Names (ARNs) of the targets. |
| `resourceTags` | map<string, string> | no | length 0..50 | The tags for the target resources. |
| `filters` | list<[ExperimentTemplateTargetInputFilter](shapes-1.md#experimenttemplatetargetinputfilter)> | no |  | The filters to apply to identify target resources using specific attributes. |
| `selectionMode` | string | yes | length 0..64; pattern `^[\S]+$` | Scopes the identified resources to a specific count or percentage. |
| `parameters` | map<string, string> | no |  | The resource type parameters. |

### UpdateSafetyLeverStateInput

- Kind: structure
- Specifies a state for a safety lever.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [SafetyLeverStatusInput](shapes-1.md#safetyleverstatusinput) | yes |  | The updated state of the safety lever. |
| `reason` | string | yes |  | The reason for updating the state of the safety lever. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The specified input is not valid, or fails to satisfy the constraints for the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..1024; pattern `^[\s\S]+$` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fis/service/2020-12-01/fis-2020-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
