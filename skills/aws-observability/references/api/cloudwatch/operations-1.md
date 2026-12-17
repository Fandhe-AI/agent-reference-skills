---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch/service/2010-08-01/cloudwatch-2010-08-01.json
---

# Amazon CloudWatch operations (cloudwatch) (part 1/2)

## Signature / Usage

Operations of `cloudwatch` (sdkId `CloudWatch`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateDatasetKmsKey`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: GraniteServiceVersion20100801.AssociateDatasetKmsKey
```

## Options / Props

### `AssociateDatasetKmsKey`

- Associates an Amazon Web Services Key Management Service (Amazon Web Services KMS) customer managed key with the specified dataset. After this operation completes, all data published to the dataset is encrypted at rest using the specified KMS key. Callers must have `kms:Decrypt` permission on the key to read the encrypted data.<br>Only the `default` dataset is supported. The `default` dataset is implicit for every account in every Region — you do not need to create it before calling this operation.<br>You can call `AssociateDatasetKmsKey` on a dataset that is already associated with a KMS key to replace the existing key with a different one. The caller must have `kms:Decrypt` permission on both the current key and the new key.<br>Note:<br>If the currently associated key has been deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon CloudWatch does not require `kms:Decrypt` permission on the current key and the rotation proceeds. If the key was only disabled, consider re-enabling it instead of rotating, because re-enabling allows Amazon CloudWatch to resume decrypting your existing metric data encrypted with that key.<br>The KMS key that you specify must meet all of the following requirements:<br>- It must be a symmetric encryption KMS key (key spec `SYMMETRIC_DEFAULT`, key usage `ENCRYPT_DECRYPT`). Asymmetric keys, HMAC keys, and key material types other than `SYMMETRIC_DEFAULT` are not supported.<br>- It must be enabled and not pending deletion.<br>- Its key policy must grant the CloudWatch service principal (`cloudwatch.amazonaws.com`) these permissions: `kms:DescribeKey`, `kms:GenerateDataKey`, `kms:Encrypt`, `kms:Decrypt`, and `kms:ReEncrypt*`. Amazon CloudWatch requires these permissions to manage the data on your behalf.<br>- The calling principal must have `kms:Decrypt` permission on the key.<br>- It must be specified as a fully qualified key ARN. Key IDs, aliases, and alias ARNs are not accepted.<br>- It must be in the same Amazon Web Services Region as the dataset.<br>Before completing the association, Amazon CloudWatch validates the key by performing a series of dry-run KMS operations. Service-principal checks run first to verify that the key policy grants the required access to Amazon CloudWatch. These checks include `kms:DescribeKey`, `kms:GenerateDataKey`, `kms:Encrypt`, `kms:Decrypt`, and `kms:ReEncrypt*`. After those succeed, a `kms:Decrypt` dry-run is run with the caller's credentials to verify that the calling principal can use the new key. When you are replacing an existing key, the caller's `kms:Decrypt` dry-run is also run on the current key.<br>If any of these checks on the new key fails, the operation fails and the existing key association (if any) remains unchanged. Common failure causes include the new key being disabled, the key policy not granting the required permissions to Amazon CloudWatch, or the caller lacking `kms:Decrypt` permission on the new key.<br>For more information about using customer managed keys with Amazon CloudWatch, see [Encryption at rest with customer managed keys](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cmk-encryption.html) in the Amazon CloudWatch User Guide.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.AssociateDatasetKmsKey`
- CLI: `aws cloudwatch associate-dataset-kms-key`
- boto3: `associate_dataset_kms_key` (client `cloudwatch`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`, `kms:DescribeKey`, `kms:GenerateDataKey`, `kms:Encrypt`

Request (`AssociateDatasetKmsKeyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetIdentifier` | string | yes | length 1..2048; pattern `^(default\|arn:[a-zA-Z0-9-]+:cloudwatch:[a-zA-Z0-9-]*:\d{12}:dataset/default)$` | Specifies the identifier of the dataset that you want to associate the KMS key with. For the `default` dataset, you can specify either `default` or the full dataset Amazon Resource Name (ARN) in the format `arn:aws:cloudwatch:Region:account-id:dataset/default`. |
| `KmsKeyArn` | string | yes | length 20..2048; pattern `^arn:[a-zA-Z0-9-]+:kms:[a-zA-Z0-9-]+:\d{12}:key/[a-f0-9-]+$` | Specifies the Amazon Resource Name (ARN) of the customer managed KMS key to associate with the dataset. The key must be a symmetric encryption KMS key (`SYMMETRIC_DEFAULT`) in the same Amazon Web Services Region as the dataset.<br>The ARN must be in the format `arn:aws:kms:Region:account-id:key/key-id`. Key IDs, aliases, and alias ARNs are not accepted.<br>For more information about KMS key ARNs, see [Key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) in the Amazon Web Services Key Management Service Developer Guide. |

Response (`AssociateDatasetKmsKeyOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsKeyDisabledException`](shapes-1.md#kmskeydisabledexception), [`KmsKeyNotFoundException`](shapes-1.md#kmskeynotfoundexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateResourceMetricsConfiguration`

- Creates a resource metrics configuration for an Amazon Web Services resource. After you create a configuration, Amazon CloudWatch collects detailed metrics for that resource.<br>Each Amazon Web Services resource can have only one resource metrics configuration. If a configuration already exists for the specified resource ARN, this operation returns a `ConflictException`. To modify an existing configuration, use [UpdateResourceMetricsConfiguration](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_UpdateResourceMetricsConfiguration.html).<br>If the Amazon Web Services resource that you specify in `ResourceArn` does not exist, this operation returns a `ResourceNotFoundException`. Verify that the resource ARN is correct and that the resource exists before you retry the request.<br>To create a resource metrics configuration, you must have the `cloudwatch:CreateResourceMetricsConfiguration` permission. For information about scoping this permission to specific resources, see [Condition keys for resource metrics configuration access](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/iam-cw-condition-keys-resource-arn.html) in the Amazon CloudWatch User Guide.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.CreateResourceMetricsConfiguration`
- CLI: `aws cloudwatch create-resource-metrics-configuration`
- boto3: `create_resource_metrics_configuration` (client `cloudwatch`)
- IAM actions: `cloudwatch:CreateResourceMetricsConfiguration`

Request (`CreateResourceMetricsConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[a-zA-Z0-9-]+:[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services resource to enable detailed monitoring for. |
| `MetricSelections` | list<[ResourceMetricSelection](shapes-1.md#resourcemetricselection)> | no | length 1..1 | Specifies which metrics Amazon CloudWatch collects for the resource. If you omit this parameter, Amazon CloudWatch collects all available detailed metrics for the resource. |

Response (`CreateResourceMetricsConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceMetricsConfiguration` | [ResourceMetricsConfiguration](shapes-1.md#resourcemetricsconfiguration) |  | The resource metrics configuration that was created by this operation. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteAlarmMuteRule`

- Deletes a specific alarm mute rule.<br>When you delete a mute rule, any alarms that are currently being muted by that rule are immediately unmuted. If those alarms are in an ALARM state, their configured actions will trigger.<br>This operation is idempotent. If you delete a mute rule that does not exist, the operation succeeds without returning an error.<br>Permissions<br>To delete a mute rule, you need the `cloudwatch:DeleteAlarmMuteRule` permission on the alarm mute rule resource.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DeleteAlarmMuteRule`
- CLI: `aws cloudwatch delete-alarm-mute-rule`
- boto3: `delete_alarm_mute_rule` (client `cloudwatch`)
- IAM actions: `cloudwatch:DeleteAlarmMuteRule`

Request (`DeleteAlarmMuteRuleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmMuteRuleName` | string | yes | length 1..255 | The name of the alarm mute rule to delete. |

Response: none

### `DeleteAlarms`

- Deletes the specified alarms. You can delete up to 100 alarms in one operation. However, this total can include no more than one composite alarm. For example, you could delete 99 metric alarms and one composite alarms with one operation, but you can't delete two composite alarms with one operation. Log alarms cannot be batch deleted.<br>If you specify any incorrect alarm names, the alarms you specify with correct names are still deleted. Other syntax errors might result in no alarms being deleted. To confirm that alarms were deleted successfully, you can use the [DescribeAlarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_DescribeAlarms.html) operation after using `DeleteAlarms`.<br>Note:<br>It is possible to create a loop or cycle of composite alarms, where composite alarm A depends on composite alarm B, and composite alarm B also depends on composite alarm A. In this scenario, you can't delete any composite alarm that is part of the cycle because there is always still a composite alarm that depends on that alarm that you want to delete.<br>To get out of such a situation, you must break the cycle by changing the rule of one of the composite alarms in the cycle to remove a dependency that creates the cycle. The simplest change to make to break a cycle is to change the `AlarmRule` of one of the alarms to `false`.<br>Additionally, the evaluation of composite alarms stops if CloudWatch detects a cycle in the evaluation path.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DeleteAlarms`
- CLI: `aws cloudwatch delete-alarms`
- boto3: `delete_alarms` (client `cloudwatch`)
- IAM actions: `cloudwatch:DeleteAlarms`

Request (`DeleteAlarmsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmNames` | list<string> | yes | length 0..100 | The alarms to be deleted. Do not enclose the alarm names in quote marks. |

Response: none

Errors: [`ResourceConflict`](shapes-1.md#resourceconflict), [`ResourceNotFound`](shapes-1.md#resourcenotfound)

### `DeleteAnomalyDetector`

- Deletes the specified anomaly detection model from your account. For more information about how to delete an anomaly detection model, see [Deleting an anomaly detection model](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Create_Anomaly_Detection_Alarm.html#Delete_Anomaly_Detection_Model) in the CloudWatch User Guide.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DeleteAnomalyDetector`
- CLI: `aws cloudwatch delete-anomaly-detector`
- boto3: `delete_anomaly_detector` (client `cloudwatch`)
- IAM actions: `cloudwatch:DeleteAnomalyDetector`

Request (`DeleteAnomalyDetectorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnomalyDetectorId` | string | no | length 1..128; pattern `^[A-Za-z0-9_./:%()+-]+$` | Specifies the unique identifier of the anomaly detector to delete. If you specify this parameter, you do not need to specify a metric to identify the detector. |
| `Namespace` | string | no | length 1..255; pattern `^[^:]`; deprecated: Use SingleMetricAnomalyDetector. | The namespace associated with the anomaly detection model to delete. |
| `MetricName` | string | no | length 1..255; deprecated: Use SingleMetricAnomalyDetector. | The metric name associated with the anomaly detection model to delete. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30; deprecated: Use SingleMetricAnomalyDetector. | The metric dimensions associated with the anomaly detection model to delete. |
| `Stat` | string | no | length 0..50; pattern `^(SampleCount\|Average\|Sum\|Minimum\|Maximum\|IQM\|(p\|tc\|tm\|ts\|wm)(\d{1,2}(\.\d{0,10})?\|100)\|[ou]\d+(\.\d*)?)(_E\|_L\|_H)?\|(TM\|TC\|TS\|WM)\(((((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%)?:((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%\|((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%:(((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%)?)\)\|(TM\|TC\|TS\|WM\|PR)\(((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)):((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))?\|((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))?:(\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))\)$`; deprecated: Use SingleMetricAnomalyDetector. | The statistic associated with the anomaly detection model to delete. |
| `SingleMetricAnomalyDetector` | [SingleMetricAnomalyDetector](shapes-1.md#singlemetricanomalydetector) | no |  | A single metric anomaly detector to be deleted.<br>When using `SingleMetricAnomalyDetector`, you cannot include the following parameters in the same operation:<br>- `Dimensions`,<br>- `MetricName`<br>- `Namespace`<br>- `Stat`<br>- the `MetricMathAnomalyDetector` parameters of `DeleteAnomalyDetectorInput`<br>Instead, specify the single metric anomaly detector attributes as part of the `SingleMetricAnomalyDetector` property. |
| `MetricMathAnomalyDetector` | [MetricMathAnomalyDetector](shapes-1.md#metricmathanomalydetector) | no |  | The metric math anomaly detector to be deleted.<br>When using `MetricMathAnomalyDetector`, you cannot include following parameters in the same operation:<br>- `Dimensions`,<br>- `MetricName`<br>- `Namespace`<br>- `Stat`<br>- the `SingleMetricAnomalyDetector` parameters of `DeleteAnomalyDetectorInput`<br>Instead, specify the metric math anomaly detector attributes as part of the `MetricMathAnomalyDetector` property. |

Response (`DeleteAnomalyDetectorOutput`):

(no members)

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteDashboards`

- Deletes all dashboards that you specify. You can specify up to 100 dashboards to delete. If there is an error during this call, the operation attempts to delete as many dashboards as possible.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DeleteDashboards`
- CLI: `aws cloudwatch delete-dashboards`
- boto3: `delete_dashboards` (client `cloudwatch`)
- IAM actions: `cloudwatch:DeleteDashboards`

Request (`DeleteDashboardsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardNames` | list<string> | yes |  | The dashboards to be deleted. This parameter is required. |

Response (`DeleteDashboardsOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DeleteInsightRules`

- Permanently deletes the specified Contributor Insights rules.<br>If you create a rule, delete it, and then re-create it with the same name, historical data from the first time the rule was created might not be available.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DeleteInsightRules`
- CLI: `aws cloudwatch delete-insight-rules`
- boto3: `delete_insight_rules` (client `cloudwatch`)
- IAM actions: `cloudwatch:DeleteInsightRules`

Request (`DeleteInsightRulesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleNames` | list<string> | yes |  | An array of the rule names to delete. If you need to find out the names of your rules, use [DescribeInsightRules](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_DescribeInsightRules.html). |

Response (`DeleteInsightRulesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Failures` | list<[PartialFailure](shapes-1.md#partialfailure)> |  | An array listing the rules that could not be deleted. You cannot delete built-in rules. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `DeleteMetricDataQueryDefinition`

- Deletes a metric data query definition.<br>This operation is idempotent. If the definition doesn't exist, the operation succeeds without returning an error.<br>Permissions<br>To delete a definition, you need the `cloudwatch:DeleteMetricDataQueryDefinition` permission on the metric data query definition resource. You can use the `aws:ResourceTag/${TagKey}` condition key to control access based on the tags of the definition.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DeleteMetricDataQueryDefinition`
- CLI: `aws cloudwatch delete-metric-data-query-definition`
- boto3: `delete_metric_data_query_definition` (client `cloudwatch`)
- IAM actions: `cloudwatch:DeleteMetricDataQueryDefinition`
- Idempotent

Request (`DeleteMetricDataQueryDefinitionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-]{1,64}$` | The ID of the metric data query definition to delete. |

Response (`DeleteMetricDataQueryDefinitionOutput`):

(no members)

### `DeleteMetricStream`

- Permanently deletes the metric stream that you specify.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DeleteMetricStream`
- CLI: `aws cloudwatch delete-metric-stream`
- boto3: `delete_metric_stream` (client `cloudwatch`)
- IAM actions: `cloudwatch:DeleteMetricStream`

Request (`DeleteMetricStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The name of the metric stream to delete. |

Response (`DeleteMetricStreamOutput`):

(no members)

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `DeleteResourceMetricsConfiguration`

- Deletes the resource metrics configuration for an Amazon Web Services resource. After you delete the configuration, Amazon CloudWatch stops collecting detailed metrics for the resource. Metric data that Amazon CloudWatch already collected for the resource is not deleted.<br>This operation returns a `ResourceNotFoundException` if no resource metrics configuration exists for the specified resource ARN. Verify that the resource ARN is correct.<br>To delete a resource metrics configuration, you must have the `cloudwatch:DeleteResourceMetricsConfiguration` permission. For information about scoping this permission to specific resources, see [Condition keys for resource metrics configuration access](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/iam-cw-condition-keys-resource-arn.html) in the Amazon CloudWatch User Guide.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DeleteResourceMetricsConfiguration`
- CLI: `aws cloudwatch delete-resource-metrics-configuration`
- boto3: `delete_resource_metrics_configuration` (client `cloudwatch`)
- IAM actions: `cloudwatch:DeleteResourceMetricsConfiguration`

Request (`DeleteResourceMetricsConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[a-zA-Z0-9-]+:[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services resource to delete the resource metrics configuration for. |

Response (`DeleteResourceMetricsConfigurationOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeAlarmContributors`

- Returns the information of the current alarm contributors that are in `ALARM` state. This operation returns details about the individual time series that contribute to the alarm's state.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DescribeAlarmContributors`
- CLI: `aws cloudwatch describe-alarm-contributors`
- boto3: `describe_alarm_contributors` (client `cloudwatch`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DescribeAlarmContributorsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | yes | length 1..255 | The name of the alarm for which to retrieve contributor information. |
| `NextToken` | string | no |  | The token returned by a previous call to indicate that there is more data available. |

Response (`DescribeAlarmContributorsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AlarmContributors` | list<[AlarmContributor](shapes-1.md#alarmcontributor)> |  | A list of alarm contributors that provide details about the individual time series contributing to the alarm's state. |
| `NextToken` | string |  | The token that marks the start of the next batch of returned results. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeAlarmHistory`

- Retrieves the history for the specified alarm. You can filter the results by date range or item type. If an alarm name is not specified, the histories for either all metric alarms or all composite alarms are returned.<br>CloudWatch retains the history of an alarm even if you delete the alarm.<br>To use this operation and return information about a composite alarm, you must be signed on with the `cloudwatch:DescribeAlarmHistory` permission that is scoped to `*`. You can't return information about composite alarms if your `cloudwatch:DescribeAlarmHistory` permission has a narrower scope.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DescribeAlarmHistory`
- CLI: `aws cloudwatch describe-alarm-history`
- boto3: `describe_alarm_history` (client `cloudwatch`)
- IAM actions: `cloudwatch:DescribeAlarmHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AlarmHistoryItems`, pageSize `MaxRecords`

Request (`DescribeAlarmHistoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | no | length 1..255 | The name of the alarm. |
| `AlarmContributorId` | string | no | length 1..16 | The unique identifier of a specific alarm contributor to filter the alarm history results. |
| `AlarmTypes` | list<[AlarmType](shapes-1.md#alarmtype)> | no |  | Use this parameter to specify whether you want the operation to return metric alarms, composite alarms, or log alarms. If you omit this parameter, only metric alarms are returned. |
| `HistoryItemType` | [HistoryItemType](shapes-1.md#historyitemtype) | no |  | The type of alarm histories to retrieve. |
| `StartDate` | timestamp | no |  | The starting date to retrieve alarm history. |
| `EndDate` | timestamp | no |  | The ending date to retrieve alarm history. |
| `MaxRecords` | integer | no | range 1..100 | The maximum number of alarm history records to retrieve. |
| `NextToken` | string | no |  | The token returned by a previous call to indicate that there is more data available. |
| `ScanBy` | [ScanBy](shapes-1.md#scanby) | no |  | Specified whether to return the newest or oldest alarm history first. Specify `TimestampDescending` to have the newest event history returned first, and specify `TimestampAscending` to have the oldest history returned first. |

Response (`DescribeAlarmHistoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AlarmHistoryItems` | list<[AlarmHistoryItem](shapes-1.md#alarmhistoryitem)> |  | The alarm histories, in JSON format. |
| `NextToken` | string |  | The token that marks the start of the next batch of returned results. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken)

### `DescribeAlarms`

- Retrieves the specified alarms. You can filter the results by specifying a prefix for the alarm name, the alarm state, or a prefix for any action.<br>To use this operation and return information about composite alarms, you must be signed on with the `cloudwatch:DescribeAlarms` permission that is scoped to `*`. You can't return information about composite alarms if your `cloudwatch:DescribeAlarms` permission has a narrower scope.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DescribeAlarms`
- CLI: `aws cloudwatch describe-alarms`
- boto3: `describe_alarms` (client `cloudwatch`)
- IAM actions: `cloudwatch:DescribeAlarms`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeAlarmsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmNames` | list<string> | no | length 0..100 | The names of the alarms to retrieve information about. |
| `AlarmNamePrefix` | string | no | length 1..255 | An alarm name prefix. If you specify this parameter, you receive information about all alarms that have names that start with this prefix.<br>If this parameter is specified, you cannot specify `AlarmNames`. |
| `AlarmTypes` | list<[AlarmType](shapes-1.md#alarmtype)> | no |  | Use this parameter to specify whether you want the operation to return metric alarms, composite alarms, or log alarms. If you omit this parameter, only metric alarms are returned, even if composite alarms or log alarms exist in the account.<br>For example, if you omit this parameter or specify `MetricAlarms`, the operation returns only a list of metric alarms. It does not return any composite alarms or log alarms, even if they exist in the account.<br>If you specify `CompositeAlarms`, the operation returns only a list of composite alarms, and does not return any metric alarms or log alarms.<br>If you specify `LogAlarms`, the operation returns only a list of log alarms, and does not return any metric alarms or composite alarms. |
| `ChildrenOfAlarmName` | string | no | length 1..255 | If you use this parameter and specify the name of a composite alarm, the operation returns information about the "children" alarms of the alarm you specify. These are the metric alarms and composite alarms referenced in the `AlarmRule` field of the composite alarm that you specify in `ChildrenOfAlarmName`. Information about the composite alarm that you name in `ChildrenOfAlarmName` is not returned.<br>If you specify `ChildrenOfAlarmName`, you cannot specify any other parameters in the request except for `MaxRecords` and `NextToken`. If you do so, you receive a validation error.<br>Note:<br>Only the `Alarm Name`, `ARN`, `StateValue` (OK/ALARM/INSUFFICIENT_DATA), and `StateUpdatedTimestamp` information are returned by this operation when you use this parameter. To get complete information about these alarms, perform another `DescribeAlarms` operation and specify the parent alarm names in the `AlarmNames` parameter. |
| `ParentsOfAlarmName` | string | no | length 1..255 | If you use this parameter and specify the name of a metric or composite alarm, the operation returns information about the "parent" alarms of the alarm you specify. These are the composite alarms that have `AlarmRule` parameters that reference the alarm named in `ParentsOfAlarmName`. Information about the alarm that you specify in `ParentsOfAlarmName` is not returned.<br>If you specify `ParentsOfAlarmName`, you cannot specify any other parameters in the request except for `MaxRecords` and `NextToken`. If you do so, you receive a validation error.<br>Note:<br>Only the Alarm Name and ARN are returned by this operation when you use this parameter. To get complete information about these alarms, perform another `DescribeAlarms` operation and specify the parent alarm names in the `AlarmNames` parameter. |
| `StateValue` | [StateValue](shapes-1.md#statevalue) | no |  | Specify this parameter to receive information only about alarms that are currently in the state that you specify. |
| `ActionPrefix` | string | no | length 1..1024 | Use this parameter to filter the results of the operation to only those alarms that use a certain alarm action. For example, you could specify the ARN of an SNS topic to find all alarms that send notifications to that topic. |
| `MaxRecords` | integer | no | range 1..100 | The maximum number of alarm descriptions to retrieve. |
| `NextToken` | string | no |  | The token returned by a previous call to indicate that there is more data available. |

Response (`DescribeAlarmsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CompositeAlarms` | list<[CompositeAlarm](shapes-1.md#compositealarm)> |  | The information about any composite alarms returned by the operation. |
| `MetricAlarms` | list<[MetricAlarm](shapes-1.md#metricalarm)> |  | The information about any metric alarms returned by the operation. |
| `LogAlarms` | list<[LogAlarm](shapes-1.md#logalarm)> |  | The information about any log alarms returned by the operation. |
| `NextToken` | string |  | The token that marks the start of the next batch of returned results. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken)

### `DescribeAlarmsForMetric`

- Retrieves the alarms for the specified metric. To filter the results, specify a statistic, period, or unit.<br>This operation retrieves only standard alarms that are based on the specified metric. It does not return alarms based on math expressions that use the specified metric, or composite alarms that use the specified metric.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DescribeAlarmsForMetric`
- CLI: `aws cloudwatch describe-alarms-for-metric`
- boto3: `describe_alarms_for_metric` (client `cloudwatch`)
- IAM actions: `cloudwatch:DescribeAlarmsForMetric`

Request (`DescribeAlarmsForMetricInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | yes | length 1..255 | The name of the metric. |
| `Namespace` | string | yes | length 1..255; pattern `^[^:]` | The namespace of the metric. |
| `Statistic` | [Statistic](shapes-1.md#statistic) | no |  | The statistic for the metric, other than percentiles. For percentile statistics, use `ExtendedStatistics`. |
| `ExtendedStatistic` | string | no |  | The percentile statistic for the metric. Specify a value between p0.0 and p100. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30 | The dimensions associated with the metric. If the metric has any associated dimensions, you must specify them in order for the call to succeed. |
| `Period` | integer | no | range 1.. | The period, in seconds, over which the statistic is applied. |
| `Unit` | [StandardUnit](shapes-1.md#standardunit) | no |  | The unit for the metric. |

Response (`DescribeAlarmsForMetricOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetricAlarms` | list<[MetricAlarm](shapes-1.md#metricalarm)> |  | The information for each alarm with the specified metric. |

### `DescribeAnomalyDetectors`

- Lists the anomaly detection models that you have created in your account. For single metric anomaly detectors, you can list all of the models in your account or filter the results to only the models that are related to a certain namespace, metric name, or metric dimension. For metric math anomaly detectors, you can list them by adding `METRIC_MATH` to the `AnomalyDetectorTypes` array. This will return all metric math anomaly detectors in your account.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DescribeAnomalyDetectors`
- CLI: `aws cloudwatch describe-anomaly-detectors`
- boto3: `describe_anomaly_detectors` (client `cloudwatch`)
- IAM actions: `cloudwatch:DescribeAnomalyDetectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AnomalyDetectors`, pageSize `MaxResults`

Request (`DescribeAnomalyDetectorsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnomalyDetectorIds` | list<string> | no | length 0..50 | Specifies the unique identifiers of the anomaly detectors to describe. You can specify up to 50 identifiers. If you specify this parameter, you cannot also specify the `Namespace`, `MetricName`, `Dimensions`, or `AnomalyDetectorTypes` metric filters. |
| `NextToken` | string | no |  | Use the token returned by the previous operation to request the next page of results. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to return in one operation. The maximum value that you can specify is 100.<br>To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `Namespace` | string | no | length 1..255; pattern `^[^:]` | Limits the results to only the anomaly detection models that are associated with the specified namespace. |
| `MetricName` | string | no | length 1..255 | Limits the results to only the anomaly detection models that are associated with the specified metric name. If there are multiple metrics with this name in different namespaces that have anomaly detection models, they're all returned. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30 | Limits the results to only the anomaly detection models that are associated with the specified metric dimensions. If there are multiple metrics that have these dimensions and have anomaly detection models associated, they're all returned. |
| `AnomalyDetectorTypes` | list<[AnomalyDetectorType](shapes-1.md#anomalydetectortype)> | no | length 0..2 | The anomaly detector types to request when using `DescribeAnomalyDetectorsInput`. If empty, defaults to `SINGLE_METRIC`. |

Response (`DescribeAnomalyDetectorsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnomalyDetectors` | list<[AnomalyDetector](shapes-1.md#anomalydetector)> |  | The list of anomaly detection models returned by the operation. |
| `NextToken` | string |  | A token that you can use in a subsequent operation to retrieve the next set of results. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DescribeInsightRules`

- Returns a list of all the Contributor Insights rules in your account.<br>For more information about Contributor Insights, see [Using Contributor Insights to Analyze High-Cardinality Data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights.html).
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DescribeInsightRules`
- CLI: `aws cloudwatch describe-insight-rules`
- boto3: `describe_insight_rules` (client `cloudwatch`)
- IAM actions: `cloudwatch:DescribeInsightRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeInsightRulesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | Include this value, if it was returned by the previous operation, to get the next set of rules. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in one operation. If you omit this parameter, the default of 500 is used. |

Response (`DescribeInsightRulesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If this parameter is present, it is a token that marks the start of the next batch of returned results. |
| `InsightRules` | list<[InsightRule](shapes-1.md#insightrule)> |  | The rules returned by the operation. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken)

### `DisableAlarmActions`

- Disables the actions for the specified alarms. When an alarm's actions are disabled, the alarm actions do not execute when the alarm state changes.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DisableAlarmActions`
- CLI: `aws cloudwatch disable-alarm-actions`
- boto3: `disable_alarm_actions` (client `cloudwatch`)
- IAM actions: `cloudwatch:DisableAlarmActions`

Request (`DisableAlarmActionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmNames` | list<string> | yes | length 0..100 | The names of the alarms. |

Response: none

### `DisableInsightRules`

- Disables the specified Contributor Insights rules. When rules are disabled, they do not analyze log groups and do not incur costs.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DisableInsightRules`
- CLI: `aws cloudwatch disable-insight-rules`
- boto3: `disable_insight_rules` (client `cloudwatch`)
- IAM actions: `cloudwatch:DisableInsightRules`

Request (`DisableInsightRulesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleNames` | list<string> | yes |  | An array of the rule names to disable. If you need to find out the names of your rules, use [DescribeInsightRules](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_DescribeInsightRules.html). |

Response (`DisableInsightRulesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Failures` | list<[PartialFailure](shapes-1.md#partialfailure)> |  | An array listing the rules that could not be disabled. You cannot disable built-in rules. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `DisassociateDatasetKmsKey`

- Removes the customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key association from the specified dataset. After this operation completes, data that you publish to the dataset is encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch.<br>Only the `default` dataset is supported. To call this operation, the dataset must currently have a customer managed KMS key associated with it. If the dataset has no associated KMS key, the operation fails with `ResourceNotFoundException`.<br>Amazon CloudWatch performs a dry-run `kms:Decrypt` call on the currently associated key as part of this operation. The caller must have `kms:Decrypt` permission on the currently associated key. If the key is accessible but the caller lacks `kms:Decrypt` permission, the operation fails with `AccessDeniedException`.<br>Note:<br>If the currently associated key has been deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon CloudWatch does not require `kms:Decrypt` permission on that key and the disassociation proceeds. If the key was only disabled, consider re-enabling it instead of disassociating, because re-enabling allows Amazon CloudWatch to resume decrypting your existing metric data.<br>Important:<br>Disassociating a KMS key from a dataset does not immediately remove the `kms:Decrypt` requirement on data plane operations. For up to three hours after disassociation, callers must continue to have `kms:Decrypt` permission on the previously associated key. Some data might still be encrypted with that key during this window. After this enforcement window elapses, the `kms:Decrypt` requirement is lifted.<br>For more information about using customer managed keys with Amazon CloudWatch, see [Encryption at rest with customer managed keys](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cmk-encryption.html) in the Amazon CloudWatch User Guide.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.DisassociateDatasetKmsKey`
- CLI: `aws cloudwatch disassociate-dataset-kms-key`
- boto3: `disassociate_dataset_kms_key` (client `cloudwatch`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`
- Idempotent

Request (`DisassociateDatasetKmsKeyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetIdentifier` | string | yes | length 1..2048; pattern `^(default\|arn:[a-zA-Z0-9-]+:cloudwatch:[a-zA-Z0-9-]*:\d{12}:dataset/default)$` | Specifies the identifier of the dataset from which to remove the KMS key association. For the `default` dataset, you can specify either `default` or the full dataset Amazon Resource Name (ARN) in the format `arn:aws:cloudwatch:Region:account-id:dataset/default`. |

Response (`DisassociateDatasetKmsKeyOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `EnableAlarmActions`

- Enables the actions for the specified alarms.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.EnableAlarmActions`
- CLI: `aws cloudwatch enable-alarm-actions`
- boto3: `enable_alarm_actions` (client `cloudwatch`)
- IAM actions: `cloudwatch:EnableAlarmActions`

Request (`EnableAlarmActionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmNames` | list<string> | yes | length 0..100 | The names of the alarms. |

Response: none

### `EnableInsightRules`

- Enables the specified Contributor Insights rules. When rules are enabled, they immediately begin analyzing log data.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.EnableInsightRules`
- CLI: `aws cloudwatch enable-insight-rules`
- boto3: `enable_insight_rules` (client `cloudwatch`)
- IAM actions: `cloudwatch:EnableInsightRules`

Request (`EnableInsightRulesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleNames` | list<string> | yes |  | An array of the rule names to enable. If you need to find out the names of your rules, use [DescribeInsightRules](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_DescribeInsightRules.html). |

Response (`EnableInsightRulesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Failures` | list<[PartialFailure](shapes-1.md#partialfailure)> |  | An array listing the rules that could not be enabled. You cannot disable or enable built-in rules. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `GetAlarmMuteRule`

- Retrieves details for a specific alarm mute rule.<br>This operation returns complete information about the mute rule, including its configuration, status, targeted alarms, and metadata.<br>The returned status indicates the current state of the mute rule:<br>- SCHEDULED: The mute rule is configured and will become active in the future<br>- ACTIVE: The mute rule is currently muting alarm actions<br>- EXPIRED: The mute rule has passed its expiration date and will no longer become active<br>Permissions<br>To retrieve details for a mute rule, you need the `cloudwatch:GetAlarmMuteRule` permission on the alarm mute rule resource.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetAlarmMuteRule`
- CLI: `aws cloudwatch get-alarm-mute-rule`
- boto3: `get_alarm_mute_rule` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetAlarmMuteRule`

Request (`GetAlarmMuteRuleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmMuteRuleName` | string | yes | length 1..255 | The name of the alarm mute rule to retrieve. |

Response (`GetAlarmMuteRuleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255 | The name of the alarm mute rule. |
| `AlarmMuteRuleArn` | string | length 1..1600 | The Amazon Resource Name (ARN) of the alarm mute rule. |
| `Description` | string | length 0..1024 | The description of the alarm mute rule. |
| `Rule` | [Rule](shapes-1.md#rule) |  | The configuration that defines when and how long alarms are muted. |
| `MuteTargets` | [MuteTargets](shapes-1.md#mutetargets) |  | Specifies which alarms this rule applies to. |
| `StartDate` | timestamp |  | The date and time when the mute rule becomes active. If not set, the rule is active immediately. |
| `ExpireDate` | timestamp |  | The date and time when the mute rule expires and is no longer evaluated. |
| `Status` | [AlarmMuteRuleStatus](shapes-1.md#alarmmuterulestatus) |  | The current status of the alarm mute rule. Valid values are `SCHEDULED`, `ACTIVE`, or `EXPIRED`. |
| `LastUpdatedTimestamp` | timestamp |  | The date and time when the mute rule was last updated. |
| `MuteType` | string |  | Indicates whether the mute rule is one-time or recurring. Valid values are `ONE_TIME` or `RECURRING`. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetDashboard`

- Displays the details of the dashboard that you specify.<br>To copy an existing dashboard, use `GetDashboard`, and then use the data returned within `DashboardBody` as the template for the new dashboard when you call `PutDashboard` to create the copy.<br>You might have recently enabled an [opt-in Region (Region that is disabled by default)](https://docs.aws.amazon.com/glossary/latest/reference/glos-chap.html#optinregion) for your account. In that Region, `GetDashboard` can return an access denied error for up to 24 hours after you enable the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your permissions. Because dashboards are global, you can call `GetDashboard` in any other enabled Region, or retry after propagation completes.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetDashboard`
- CLI: `aws cloudwatch get-dashboard`
- boto3: `get_dashboard` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetDashboard`

Request (`GetDashboardInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardName` | string | yes |  | The name of the dashboard to be described. |

Response (`GetDashboardOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DashboardArn` | string |  | The Amazon Resource Name (ARN) of the dashboard. |
| `DashboardBody` | string |  | The detailed information about the dashboard, including what widgets are included and their location on the dashboard. For more information about the `DashboardBody` syntax, see [Dashboard Body Structure and Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Dashboard-Body-Structure.html). |
| `DashboardName` | string |  | The name of the dashboard. |

Errors: [`DashboardNotFoundError`](shapes-1.md#dashboardnotfounderror), [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `GetDataset`

- Returns information about the specified dataset. This includes its identifier, Amazon Resource Name (ARN), and any customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that is currently associated with it.<br>Only the `default` dataset is supported. The `default` dataset is implicit for every account in every Region — you can call `GetDataset` for it without first creating it. If no customer managed KMS key has been associated with the dataset, the response omits the `KmsKeyArn` field, indicating that data is encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch.<br>To associate a customer managed KMS key with a dataset, use [AssociateDatasetKmsKey](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_AssociateDatasetKmsKey.html). To remove the association, use [DisassociateDatasetKmsKey](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_DisassociateDatasetKmsKey.html).
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetDataset`
- CLI: `aws cloudwatch get-dataset`
- boto3: `get_dataset` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetDataset`
- Read-only

Request (`GetDatasetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetIdentifier` | string | yes | length 1..2048; pattern `^(default\|arn:[a-zA-Z0-9-]+:cloudwatch:[a-zA-Z0-9-]*:\d{12}:dataset/default)$` | Specifies the identifier of the dataset to retrieve. For the `default` dataset, you can specify either `default` or the full dataset Amazon Resource Name (ARN) in the format `arn:aws:cloudwatch:Region:account-id:dataset/default`. |

Response (`GetDatasetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetId` | string | length 7..7; pattern `^default$` | Returns the identifier of the dataset. |
| `Arn` | string | length 1..2048; pattern `^arn:[a-zA-Z0-9-]+:cloudwatch:[a-zA-Z0-9-]*:\d{12}:dataset/default$` | Returns the Amazon Resource Name (ARN) of the dataset, in the format `arn:aws:cloudwatch:Region:account-id:dataset/dataset-id`. |
| `KmsKeyArn` | string | length 20..2048; pattern `^arn:[a-zA-Z0-9-]+:kms:[a-zA-Z0-9-]+:\d{12}:key/[a-f0-9-]+$` | Returns the Amazon Resource Name (ARN) of the customer managed Amazon Web Services KMS key that is currently associated with the dataset, if any. If the dataset is not associated with a customer managed KMS key, this field is not included in the response and the dataset is encrypted at rest using an Amazon Web Services owned key. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetInsightRuleReport`

- This operation returns the time series data collected by a Contributor Insights rule. The data includes the identity and number of contributors to the log group.<br>You can also optionally return one or more statistics about each data point in the time series. These statistics can include the following:<br>- `UniqueContributors` -- the number of unique contributors for each data point.<br>- `MaxContributorValue` -- the value of the top contributor for each data point. The identity of the contributor might change for each data point in the graph.<br>If this rule aggregates by COUNT, the top contributor for each data point is the contributor with the most occurrences in that period. If the rule aggregates by SUM, the top contributor is the contributor with the highest sum in the log field specified by the rule's `Value`, during that period.<br>- `SampleCount` -- the number of data points matched by the rule.<br>- `Sum` -- the sum of the values from all contributors during the time period represented by that data point.<br>- `Minimum` -- the minimum value from a single observation during the time period represented by that data point.<br>- `Maximum` -- the maximum value from a single observation during the time period represented by that data point.<br>- `Average` -- the average value from all contributors during the time period represented by that data point.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetInsightRuleReport`
- CLI: `aws cloudwatch get-insight-rule-report`
- boto3: `get_insight_rule_report` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetInsightRuleReport`

Request (`GetInsightRuleReportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | yes | length 1..128; pattern `^[\x20-\x7E]+$` | The name of the rule that you want to see data from. |
| `StartTime` | timestamp | yes |  | The start time of the data to use in the report. When used in a raw HTTP Query API, it is formatted as `yyyy-MM-dd'T'HH:mm:ss`. For example, `2019-07-01T23:59:59`. |
| `EndTime` | timestamp | yes |  | The end time of the data to use in the report. When used in a raw HTTP Query API, it is formatted as `yyyy-MM-dd'T'HH:mm:ss`. For example, `2019-07-01T23:59:59`. |
| `Period` | integer | yes | range 1.. | The period, in seconds, to use for the statistics in the `InsightRuleMetricDatapoint` results. |
| `MaxContributorCount` | integer | no |  | The maximum number of contributors to include in the report. The range is 1 to 100. If you omit this, the default of 10 is used. |
| `Metrics` | list<string> | no |  | Specifies which metrics to use for aggregation of contributor values for the report. You can specify one or more of the following metrics:<br>- `UniqueContributors` -- the number of unique contributors for each data point.<br>- `MaxContributorValue` -- the value of the top contributor for each data point. The identity of the contributor might change for each data point in the graph.<br>If this rule aggregates by COUNT, the top contributor for each data point is the contributor with the most occurrences in that period. If the rule aggregates by SUM, the top contributor is the contributor with the highest sum in the log field specified by the rule's `Value`, during that period.<br>- `SampleCount` -- the number of data points matched by the rule.<br>- `Sum` -- the sum of the values from all contributors during the time period represented by that data point.<br>- `Minimum` -- the minimum value from a single observation during the time period represented by that data point.<br>- `Maximum` -- the maximum value from a single observation during the time period represented by that data point.<br>- `Average` -- the average value from all contributors during the time period represented by that data point. |
| `OrderBy` | string | no | length 1..32; pattern `^[\x20-\x7E]+$` | Determines what statistic to use to rank the contributors. Valid values are `Sum` and `Maximum`. |

Response (`GetInsightRuleReportOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyLabels` | list<string> |  | An array of the strings used as the keys for this rule. The keys are the dimensions used to classify contributors. If the rule contains more than one key, then each unique combination of values for the keys is counted as a unique contributor. |
| `AggregationStatistic` | string |  | Specifies whether this rule aggregates contributor data by COUNT or SUM. |
| `AggregateValue` | double |  | The sum of the values from all individual contributors that match the rule. |
| `ApproximateUniqueCount` | long |  | An approximate count of the unique contributors found by this rule in this time period. |
| `Contributors` | list<[InsightRuleContributor](shapes-1.md#insightrulecontributor)> |  | An array of the unique contributors found by this rule in this time period. If the rule contains multiple keys, each combination of values for the keys counts as a unique contributor. |
| `MetricDatapoints` | list<[InsightRuleMetricDatapoint](shapes-1.md#insightrulemetricdatapoint)> |  | A time series of metric data points that matches the time period in the rule request. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetMetricData`

- You can use the `GetMetricData` API to retrieve CloudWatch metric values. The operation can also include a CloudWatch Metrics Insights query, and one or more metric math functions.<br>A `GetMetricData` operation that does not include a query can retrieve as many as 500 different metrics in a single request, with a total of as many as 100,800 data points. You can also optionally perform metric math expressions on the values of the returned statistics, to create new time series that represent new insights into your data. For example, using Lambda metrics, you could divide the Errors metric by the Invocations metric to get an error rate time series. For more information about metric math expressions, see [Metric Math Syntax and Functions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/using-metric-math.html#metric-math-syntax) in the Amazon CloudWatch User Guide.<br>If you include a Metrics Insights query, each `GetMetricData` operation can include only one query. But the same `GetMetricData` operation can also retrieve other metrics. Metrics Insights queries can query the most recent two weeks of metric data. For alarm condition evaluations, Metrics Insights queries can query only the most recent three hours of metric data. For more information about Metrics Insights, see [Query your metrics with CloudWatch Metrics Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/query_with_cloudwatch-metrics-insights.html).<br>Calls to the `GetMetricData` API have a different pricing structure than calls to `GetMetricStatistics`. For more information about pricing, see [Amazon CloudWatch Pricing](https://aws.amazon.com/cloudwatch/pricing/).<br>Amazon CloudWatch retains metric data as follows:<br>- Data points with a period of less than 60 seconds are available for 3 hours. These data points are high-resolution metrics and are available only for custom metrics that have been defined with a `StorageResolution` of 1.<br>- Data points with a period of 60 seconds (1-minute) are available for 15 days.<br>- Data points with a period of 300 seconds (5-minute) are available for 63 days.<br>- Data points with a period of 3600 seconds (1 hour) are available for 455 days (15 months).<br>Data points that are initially published with a shorter period are aggregated together for long-term storage. For example, if you collect data using a period of 1 minute, the data remains available for 15 days with 1-minute resolution. After 15 days, this data is still available, but is aggregated and retrievable only with a resolution of 5 minutes. After 63 days, the data is further aggregated and is available with a resolution of 1 hour.<br>If you omit `Unit` in your request, all data that was collected with any unit is returned, along with the corresponding units that were specified when the data was reported to CloudWatch. If you specify a unit, the operation returns only data that was collected with that unit specified. If you specify a unit that does not match the data collected, the results of the operation are null. CloudWatch does not perform unit conversions.<br>Using Metrics Insights queries with metric math<br>You can't mix a Metric Insights query and metric math syntax in the same expression, but you can reference results from a Metrics Insights query within other Metric math expressions. A Metrics Insights query without a GROUP BY clause returns a single time-series (TS), and can be used as input for a metric math expression that expects a single time series. A Metrics Insights query with a GROUP BY clause returns an array of time-series (TS[]), and can be used as input for a metric math expression that expects an array of time series.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetMetricData`
- CLI: `aws cloudwatch get-metric-data`
- boto3: `get_metric_data` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetMetricData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxDatapoints`

Request (`GetMetricDataInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDataQueries` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | yes |  | The metric queries to be returned. A single `GetMetricData` call can include as many as 500 `MetricDataQuery` structures. Each of these structures can specify either a metric to retrieve, a Metrics Insights query, or a math expression to perform on retrieved data. |
| `StartTime` | timestamp | yes |  | The time stamp indicating the earliest data to be returned.<br>The value specified is inclusive; results include data points with the specified time stamp.<br>CloudWatch rounds the specified time stamp as follows:<br>- Start time less than 15 days ago - Round down to the nearest whole minute. For example, 12:32:34 is rounded down to 12:32:00.<br>- Start time between 15 and 63 days ago - Round down to the nearest 5-minute clock interval. For example, 12:32:34 is rounded down to 12:30:00.<br>- Start time greater than 63 days ago - Round down to the nearest 1-hour clock interval. For example, 12:32:34 is rounded down to 12:00:00.<br>If you set `Period` to 5, 10, 20, or 30, the start time of your request is rounded down to the nearest time that corresponds to even 5-, 10-, 20-, or 30-second divisions of a minute. For example, if you make a query at (HH:mm:ss) 01:05:23 for the previous 10-second period, the start time of your request is rounded down and you receive data from 01:05:10 to 01:05:20. If you make a query at 15:07:17 for the previous 5 minutes of data, using a period of 5 seconds, you receive data timestamped between 15:02:15 and 15:07:15.<br>For better performance, specify `StartTime` and `EndTime` values that align with the value of the metric's `Period` and sync up with the beginning and end of an hour. For example, if the `Period` of a metric is 5 minutes, specifying 12:05 or 12:30 as `StartTime` can get a faster response from CloudWatch than setting 12:07 or 12:29 as the `StartTime`. |
| `EndTime` | timestamp | yes |  | The time stamp indicating the latest data to be returned.<br>The value specified is exclusive; results include data points up to the specified time stamp.<br>For better performance, specify `StartTime` and `EndTime` values that align with the value of the metric's `Period` and sync up with the beginning and end of an hour. For example, if the `Period` of a metric is 5 minutes, specifying 12:05 or 12:30 as `EndTime` can get a faster response from CloudWatch than setting 12:07 or 12:29 as the `EndTime`. |
| `NextToken` | string | no |  | Include this value, if it was returned by the previous `GetMetricData` operation, to get the next set of data points. |
| `ScanBy` | [ScanBy](shapes-1.md#scanby) | no |  | The order in which data points should be returned. `TimestampDescending` returns the newest data first and paginates when the `MaxDatapoints` limit is reached. `TimestampAscending` returns the oldest data first and paginates when the `MaxDatapoints` limit is reached.<br>If you omit this parameter, the default of `TimestampDescending` is used. |
| `MaxDatapoints` | integer | no |  | The maximum number of data points the request should return before paginating. If you omit this, the default of 100,800 is used. |
| `LabelOptions` | [LabelOptions](shapes-1.md#labeloptions) | no |  | This structure includes the `Timezone` parameter, which you can use to specify your time zone so that the labels of returned data display the correct time for your time zone. |

Response (`GetMetricDataOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetricDataResults` | list<[MetricDataResult](shapes-1.md#metricdataresult)> |  | The metrics that are returned, including the metric name, namespace, and dimensions. |
| `NextToken` | string |  | A token that marks the next batch of returned results. |
| `Messages` | list<[MessageData](shapes-1.md#messagedata)> |  | Contains a message about this `GetMetricData` operation, if the operation results in such a message. An example of a message that might be returned is `Maximum number of allowed metrics exceeded`. If there is a message, as much of the operation as possible is still executed.<br>A message appears here only if it is related to the global `GetMetricData` operation. Any message about a specific metric returned by the operation appears in the `MetricDataResult` object returned for that metric. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken)

### `GetMetricDataQueryDefinition`

- Returns a metric data query definition, including its expression.<br>Permissions<br>To get a definition, you need the `cloudwatch:GetMetricDataQueryDefinition` permission on the metric data query definition resource. You can use the `aws:ResourceTag/${TagKey}` condition key to control access based on the tags of the definition.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetMetricDataQueryDefinition`
- CLI: `aws cloudwatch get-metric-data-query-definition`
- boto3: `get_metric_data_query_definition` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetMetricDataQueryDefinition`
- Read-only

Request (`GetMetricDataQueryDefinitionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-]{1,64}$` | The ID of the metric data query definition to retrieve. |

Response (`GetMetricDataQueryDefinitionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..64; pattern `^[a-zA-Z0-9-]{1,64}$` | The ID of the metric data query definition. |
| `Arn` | string | length 1..1024 | The Amazon Resource Name (ARN) of the metric data query definition. |
| `Path` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{N}\p{P}\p{S}\p{Zs}]+$` | The path of the metric data query definition. |
| `Expression` | string | length 1..65536; sensitive | The query expression. |
| `Type` | [QueryType](shapes-1.md#querytype) |  | The language of the expression. Valid values are the following:<br>- `PROMQL` – A PromQL query.<br>- `SQL` – A CloudWatch Metrics Insights query.<br>- `METRIC_MATH` – A metric math expression. |
| `CreatedAt` | timestamp |  | The date and time when you created the metric data query definition. |
| `UpdatedAt` | timestamp |  | The date and time when you last updated the metric data query definition. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetMetricStatistics`

- Gets statistics for the specified metric.<br>The maximum number of data points returned from a single call is 1,440. If you request more than 1,440 data points, CloudWatch returns an error. To reduce the number of data points, you can narrow the specified time range and make multiple requests across adjacent time ranges, or you can increase the specified period. Data points are not returned in chronological order.<br>CloudWatch aggregates data points based on the length of the period that you specify. For example, if you request statistics with a one-hour period, CloudWatch aggregates all data points with time stamps that fall within each one-hour period. Therefore, the number of values aggregated by CloudWatch is larger than the number of data points returned.<br>CloudWatch needs raw data points to calculate percentile statistics. If you publish data using a statistic set instead, you can only retrieve percentile statistics for this data if one of the following conditions is true:<br>- The SampleCount value of the statistic set is 1.<br>- The Min and the Max values of the statistic set are equal.<br>Percentile statistics are not available for metrics when any of the metric values are negative numbers.<br>Amazon CloudWatch retains metric data as follows:<br>- Data points with a period of less than 60 seconds are available for 3 hours. These data points are high-resolution metrics and are available only for custom metrics that have been defined with a `StorageResolution` of 1.<br>- Data points with a period of 60 seconds (1-minute) are available for 15 days.<br>- Data points with a period of 300 seconds (5-minute) are available for 63 days.<br>- Data points with a period of 3600 seconds (1 hour) are available for 455 days (15 months).<br>Data points that are initially published with a shorter period are aggregated together for long-term storage. For example, if you collect data using a period of 1 minute, the data remains available for 15 days with 1-minute resolution. After 15 days, this data is still available, but is aggregated and retrievable only with a resolution of 5 minutes. After 63 days, the data is further aggregated and is available with a resolution of 1 hour.<br>CloudWatch started retaining 5-minute and 1-hour metric data as of July 9, 2016.<br>For information about metrics and dimensions supported by Amazon Web Services services, see the [Amazon CloudWatch Metrics and Dimensions Reference](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CW_Support_For_AWS.html) in the Amazon CloudWatch User Guide.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetMetricStatistics`
- CLI: `aws cloudwatch get-metric-statistics`
- boto3: `get_metric_statistics` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetMetricStatistics`

Request (`GetMetricStatisticsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | yes | length 1..255; pattern `^[^:]` | The namespace of the metric, with or without spaces. |
| `MetricName` | string | yes | length 1..255 | The name of the metric, with or without spaces. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30 | The dimensions. If the metric contains multiple dimensions, you must include a value for each dimension. CloudWatch treats each unique combination of dimensions as a separate metric. If a specific combination of dimensions was not published, you can't retrieve statistics for it. You must specify the same dimensions that were used when the metrics were created. For an example, see [Dimension Combinations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#dimension-combinations) in the Amazon CloudWatch User Guide. For more information about specifying dimensions, see [Publishing Metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html) in the Amazon CloudWatch User Guide. |
| `StartTime` | timestamp | yes |  | The time stamp that determines the first data point to return. Start times are evaluated relative to the time that CloudWatch receives the request.<br>The value specified is inclusive; results include data points with the specified time stamp. In a raw HTTP query, the time stamp must be in ISO 8601 UTC format (for example, 2016-10-03T23:00:00Z).<br>CloudWatch rounds the specified time stamp as follows:<br>- Start time less than 15 days ago - Round down to the nearest whole minute. For example, 12:32:34 is rounded down to 12:32:00.<br>- Start time between 15 and 63 days ago - Round down to the nearest 5-minute clock interval. For example, 12:32:34 is rounded down to 12:30:00.<br>- Start time greater than 63 days ago - Round down to the nearest 1-hour clock interval. For example, 12:32:34 is rounded down to 12:00:00.<br>If you set `Period` to 5, 10, 20, or 30, the start time of your request is rounded down to the nearest time that corresponds to even 5-, 10-, 20-, or 30-second divisions of a minute. For example, if you make a query at (HH:mm:ss) 01:05:23 for the previous 10-second period, the start time of your request is rounded down and you receive data from 01:05:10 to 01:05:20. If you make a query at 15:07:17 for the previous 5 minutes of data, using a period of 5 seconds, you receive data timestamped between 15:02:15 and 15:07:15. |
| `EndTime` | timestamp | yes |  | The time stamp that determines the last data point to return.<br>The value specified is exclusive; results include data points up to the specified time stamp. In a raw HTTP query, the time stamp must be in ISO 8601 UTC format (for example, 2016-10-10T23:00:00Z). |
| `Period` | integer | yes | range 1.. | The granularity, in seconds, of the returned data points. For metrics with regular resolution, a period can be as short as one minute (60 seconds) and must be a multiple of 60. For high-resolution metrics that are collected at intervals of less than one minute, the period can be 1, 5, 10, 20, 30, 60, or any multiple of 60. High-resolution metrics are those metrics stored by a `PutMetricData` call that includes a `StorageResolution` of 1 second.<br>If the `StartTime` parameter specifies a time stamp that is greater than 3 hours ago, you must specify the period as follows or no data points in that time range is returned:<br>- Start time between 3 hours and 15 days ago - Use a multiple of 60 seconds (1 minute).<br>- Start time between 15 and 63 days ago - Use a multiple of 300 seconds (5 minutes).<br>- Start time greater than 63 days ago - Use a multiple of 3600 seconds (1 hour). |
| `Statistics` | list<[Statistic](shapes-1.md#statistic)> | no | length 1..5 | The metric statistics, other than percentile. For percentile statistics, use `ExtendedStatistics`. When calling `GetMetricStatistics`, you must specify either `Statistics` or `ExtendedStatistics`, but not both. |
| `ExtendedStatistics` | list<string> | no | length 1..10 | The percentile statistics. Specify values between p0.0 and p100. When calling `GetMetricStatistics`, you must specify either `Statistics` or `ExtendedStatistics`, but not both. Percentile statistics are not available for metrics when any of the metric values are negative numbers. |
| `Unit` | [StandardUnit](shapes-1.md#standardunit) | no |  | The unit for a given metric. If you omit `Unit`, all data that was collected with any unit is returned, along with the corresponding units that were specified when the data was reported to CloudWatch. If you specify a unit, the operation returns only data that was collected with that unit specified. If you specify a unit that does not match the data collected, the results of the operation are null. CloudWatch does not perform unit conversions. |

Response (`GetMetricStatisticsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Label` | string |  | A label for the specified metric. |
| `Datapoints` | list<[Datapoint](shapes-1.md#datapoint)> |  | The data points for the specified metric. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `GetMetricStream`

- Returns information about the metric stream that you specify.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetMetricStream`
- CLI: `aws cloudwatch get-metric-stream`
- boto3: `get_metric_stream` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetMetricStream`

Request (`GetMetricStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The name of the metric stream to retrieve information about. |

Response (`GetMetricStreamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..1024 | The ARN of the metric stream. |
| `Name` | string | length 1..255 | The name of the metric stream. |
| `IncludeFilters` | list<[MetricStreamFilter](shapes-1.md#metricstreamfilter)> |  | If this array of metric namespaces is present, then these namespaces are the only metric namespaces that are streamed by this metric stream. |
| `ExcludeFilters` | list<[MetricStreamFilter](shapes-1.md#metricstreamfilter)> |  | If this array of metric namespaces is present, then these namespaces are the only metric namespaces that are not streamed by this metric stream. In this case, all other metric namespaces in the account are streamed by this metric stream. |
| `FirehoseArn` | string | length 1..1024 | The ARN of the Amazon Kinesis Data Firehose delivery stream that is used by this metric stream. |
| `RoleArn` | string | length 1..1024 | The ARN of the IAM role that is used by this metric stream. |
| `State` | string |  | The state of the metric stream. The possible values are `running` and `stopped`. |
| `CreationDate` | timestamp |  | The date that the metric stream was created. |
| `LastUpdateDate` | timestamp |  | The date of the most recent update to the metric stream's configuration. |
| `OutputFormat` | [MetricStreamOutputFormat](shapes-1.md#metricstreamoutputformat) | length 1..255 | The output format for the stream. Valid values are `json`, `opentelemetry1.0`, and `opentelemetry0.7`. For more information about metric stream output formats, see [Metric streams output formats](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-metric-streams-formats.html). |
| `StatisticsConfigurations` | list<[MetricStreamStatisticsConfiguration](shapes-1.md#metricstreamstatisticsconfiguration)> |  | Each entry in this array displays information about one or more metrics that include additional statistics in the metric stream. For more information about the additional statistics, see [CloudWatch statistics definitions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Statistics-definitions.html). |
| `IncludeLinkedAccountsMetrics` | boolean |  | If this is `true` and this metric stream is in a monitoring account, then the stream includes metrics from source accounts that the monitoring account is linked to. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetMetricWidgetImage`

- You can use the `GetMetricWidgetImage` API to retrieve a snapshot graph of one or more Amazon CloudWatch metrics as a bitmap image. You can then embed this image into your services and products, such as wiki pages, reports, and documents. You could also retrieve images regularly, such as every minute, and create your own custom live dashboard.<br>Note:<br>`GetMetricWidgetImage` is not available in the Amazon Web Services GovCloud (US) Regions. In those Regions, calls to this operation fail. For the list of Amazon CloudWatch features that are not available in Amazon Web Services GovCloud (US), see [Amazon CloudWatch in Amazon Web Services GovCloud (US)](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-cw.html).<br>The graph you retrieve can include all CloudWatch metric graph features, including metric math and horizontal and vertical annotations.<br>There is a limit of 20 transactions per second for this API. Each `GetMetricWidgetImage` action has the following limits:<br>- As many as 100 metrics in the graph.<br>- Up to 100 KB uncompressed payload.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetMetricWidgetImage`
- CLI: `aws cloudwatch get-metric-widget-image`
- boto3: `get_metric_widget_image` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetMetricWidgetImage`

Request (`GetMetricWidgetImageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricWidget` | string | yes |  | A JSON string that defines the bitmap graph to be retrieved. The string includes the metrics to include in the graph, statistics, annotations, title, axis limits, and so on. You can include only one `MetricWidget` parameter in each `GetMetricWidgetImage` call.<br>For more information about the syntax of `MetricWidget` see [GetMetricWidgetImage: Metric Widget Structure and Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Widget-Structure.html).<br>If any metric on the graph could not load all the requested data points, an orange triangle with an exclamation point appears next to the graph legend. |
| `OutputFormat` | string | no |  | The format of the resulting image. Only PNG images are supported.<br>The default is `png`. If you specify `png`, the API returns an HTTP response with the content-type set to `text/xml`. The image data is in a `MetricWidgetImage` field. For example:<br>`<GetMetricWidgetImageResponse xmlns=<URLstring>>`<br>`<GetMetricWidgetImageResult>`<br>`<MetricWidgetImage>`<br>`iVBORw0KGgoAAAANSUhEUgAAAlgAAAGQEAYAAAAip...`<br>`</MetricWidgetImage>`<br>`</GetMetricWidgetImageResult>`<br>`<ResponseMetadata>`<br>`<RequestId>6f0d4192-4d42-11e8-82c1-f539a07e0e3b</RequestId>`<br>`</ResponseMetadata>`<br>`</GetMetricWidgetImageResponse>`<br>The `image/png` setting is intended only for custom HTTP requests. For most use cases, and all actions using an Amazon Web Services SDK, you should use `png`. If you specify `image/png`, the HTTP response has a content-type set to `image/png`, and the body of the response is a PNG image. |

Response (`GetMetricWidgetImageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetricWidgetImage` | blob |  | The image of the graph, in the output format specified. The output is base64-encoded. |

### `GetOTelEnrichment`

- Returns the current status of vended metric enrichment for the account, including whether CloudWatch vended metrics are enriched with resource ARN and resource tag labels and queryable using PromQL. For the list of supported resources, see [Supported Amazon Web Services infrastructure metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/UsingResourceTagsForTelemetry.html).
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetOTelEnrichment`
- CLI: `aws cloudwatch get-otel-enrichment`
- boto3: `get_otel_enrichment` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetOTelEnrichment`

Request (`GetOTelEnrichmentInput`):

(no members)

Response (`GetOTelEnrichmentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [OTelEnrichmentStatus](shapes-1.md#otelenrichmentstatus) |  | The status of OTel enrichment for the account. Valid values are `Running` (enrichment is enabled) and `Stopped` (enrichment is disabled). |
| `IncludeFilters` | list<[OTelEnrichmentMetricSelector](shapes-1.md#otelenrichmentmetricselector)> | length 0..100 | The metric namespaces, and the metric names, that are enriched. This parameter is omitted when enrichment is stopped, and when enrichment is running with no include filters, which means that every supported namespace is in scope. |
| `ExcludeFilters` | list<[OTelEnrichmentMetricSelector](shapes-1.md#otelenrichmentmetricselector)> | length 0..100 | The metric namespaces, and the metric names, that are left unenriched. This parameter is omitted when enrichment is stopped, and when enrichment is running with no exclude filters, which means that nothing is excluded. |
| `CreatedAt` | timestamp |  | The date and time that enrichment started for the account. This parameter is omitted when enrichment is stopped. |
| `UpdatedAt` | timestamp |  | The date and time that the enrichment configuration for the account was last stored. |
| `EnableTagEnrichment` | boolean |  | Specifies whether enriched metrics include resource tag labels for the account. This parameter is omitted when enrichment is stopped. |

### `GetResourceMetricsConfiguration`

- Retrieves the current resource metrics configuration for an Amazon Web Services resource. The response includes the resource ARN, any metric selections, and the times at which the configuration was created and last updated.<br>This operation returns a `ResourceNotFoundException` if no resource metrics configuration exists for the specified resource ARN. To create a configuration, use [CreateResourceMetricsConfiguration](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_CreateResourceMetricsConfiguration.html).<br>To retrieve a resource metrics configuration, you must have the `cloudwatch:GetResourceMetricsConfiguration` permission. For information about scoping this permission to specific resources, see [Condition keys for resource metrics configuration access](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/iam-cw-condition-keys-resource-arn.html) in the Amazon CloudWatch User Guide.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.GetResourceMetricsConfiguration`
- CLI: `aws cloudwatch get-resource-metrics-configuration`
- boto3: `get_resource_metrics_configuration` (client `cloudwatch`)
- IAM actions: `cloudwatch:GetResourceMetricsConfiguration`

Request (`GetResourceMetricsConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[a-zA-Z0-9-]+:[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services resource to retrieve the resource metrics configuration for. |

Response (`GetResourceMetricsConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceMetricsConfiguration` | [ResourceMetricsConfiguration](shapes-1.md#resourcemetricsconfiguration) |  | The resource metrics configuration for the specified resource. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListAlarmMuteRules`

- Lists alarm mute rules in your Amazon Web Services account and region.<br>You can filter the results by alarm name to find all mute rules targeting a specific alarm, or by status to find rules that are scheduled, active, or expired.<br>This operation supports pagination for accounts with many mute rules. Use the `MaxRecords` and `NextToken` parameters to retrieve results in multiple calls.<br>Permissions<br>To list mute rules, you need the `cloudwatch:ListAlarmMuteRules` permission.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.ListAlarmMuteRules`
- CLI: `aws cloudwatch list-alarm-mute-rules`
- boto3: `list_alarm_mute_rules` (client `cloudwatch`)
- IAM actions: `cloudwatch:ListAlarmMuteRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AlarmMuteRuleSummaries`, pageSize `MaxRecords`

Request (`ListAlarmMuteRulesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | no | length 1..255 | Filter results to show only mute rules that target the specified alarm name. |
| `Statuses` | list<[AlarmMuteRuleStatus](shapes-1.md#alarmmuterulestatus)> | no |  | Filter results to show only mute rules with the specified statuses. Valid values are `SCHEDULED`, `ACTIVE`, or `EXPIRED`. |
| `MaxRecords` | integer | no | range 1..100 | The maximum number of mute rules to return in one call. The default is 50. |
| `NextToken` | string | no |  | The token returned from a previous call to indicate where to continue retrieving results. |

Response (`ListAlarmMuteRulesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AlarmMuteRuleSummaries` | list<[AlarmMuteRuleSummary](shapes-1.md#alarmmuterulesummary)> |  | A list of alarm mute rule summaries. |
| `NextToken` | string |  | The token to use when requesting the next set of results. If this field is absent, there are no more results to retrieve. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListDashboards`

- Returns a list of the dashboards for your account. If you include `DashboardNamePrefix`, only those dashboards with names starting with the prefix are listed. Otherwise, all dashboards in your account are listed.<br>`ListDashboards` returns up to 1000 results on one page. If there are more than 1000 dashboards, you can call `ListDashboards` again and include the value you received for `NextToken` in the first call, to receive the next 1000 results.<br>You might have recently enabled an [opt-in Region (Region that is disabled by default)](https://docs.aws.amazon.com/glossary/latest/reference/glos-chap.html#optinregion) for your account. In that Region, `ListDashboards` can return an access denied error for up to 24 hours after you enable the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your permissions. Because dashboards are global, you can call `ListDashboards` in any other enabled Region, or retry after propagation completes.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.ListDashboards`
- CLI: `aws cloudwatch list-dashboards`
- boto3: `list_dashboards` (client `cloudwatch`)
- IAM actions: `cloudwatch:ListDashboards`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DashboardEntries`

Request (`ListDashboardsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardNamePrefix` | string | no |  | If you specify this parameter, only the dashboards with names starting with the specified string are listed. The maximum length is 255, and valid characters are A-Z, a-z, 0-9, ".", "-", and "\_". |
| `NextToken` | string | no |  | The token returned by a previous call to indicate that there is more data available. |

Response (`ListDashboardsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DashboardEntries` | list<[DashboardEntry](shapes-1.md#dashboardentry)> |  | The list of matching dashboards. |
| `NextToken` | string |  | The token that marks the start of the next batch of returned results. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `ListManagedInsightRules`

- Returns a list that contains the number of managed Contributor Insights rules in your account.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.ListManagedInsightRules`
- CLI: `aws cloudwatch list-managed-insight-rules`
- boto3: `list_managed_insight_rules` (client `cloudwatch`)
- IAM actions: `cloudwatch:ListManagedInsightRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListManagedInsightRulesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1024 | The ARN of an Amazon Web Services resource that has managed Contributor Insights rules. |
| `NextToken` | string | no |  | Include this value to get the next set of rules if the value was returned by the previous operation. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in one operation. If you omit this parameter, the default number is used. The default number is `100`. |

Response (`ListManagedInsightRulesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedRules` | list<[ManagedRuleDescription](shapes-1.md#managedruledescription)> |  | The managed rules that are available for the specified Amazon Web Services resource. |
| `NextToken` | string |  | Include this value to get the next set of rules if the value was returned by the previous operation. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `ListMetricDataQueryDefinitions`

- Lists the metric data query definitions in your account and Region.<br>The results are summaries that don't include the expression. To get the full definition, call `GetMetricDataQueryDefinition` with its ID.<br>This operation supports pagination. Use the `MaxResults` and `NextToken` parameters to retrieve results in multiple calls.<br>Permissions<br>To list definitions, you need the `cloudwatch:ListMetricDataQueryDefinitions` permission. This permission applies to all definitions in the account and Region. The results aren't filtered by tags.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.ListMetricDataQueryDefinitions`
- CLI: `aws cloudwatch list-metric-data-query-definitions`
- boto3: `list_metric_data_query_definitions` (client `cloudwatch`)
- IAM actions: `cloudwatch:ListMetricDataQueryDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`
- Read-only

Request (`ListMetricDataQueryDefinitionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of metric data query definitions to return in one call. The default is 100. |
| `NextToken` | string | no | length 1..256; pattern `^[A-Za-z0-9_-]+$` | The token returned by a previous call to indicate where to continue retrieving results. |

Response (`ListMetricDataQueryDefinitionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[MetricDataQueryDefinitionSummary](shapes-1.md#metricdataquerydefinitionsummary)> |  | A list of metric data query definition summaries. |
| `NextToken` | string | length 1..256; pattern `^[A-Za-z0-9_-]+$` | The token to use when requesting the next set of results. If this field is absent, there are no more results to retrieve. |

### `ListMetricStreams`

- Returns a list of metric streams in this account.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.ListMetricStreams`
- CLI: `aws cloudwatch list-metric-streams`
- boto3: `list_metric_streams` (client `cloudwatch`)
- IAM actions: `cloudwatch:ListMetricStreams`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListMetricStreamsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | Include this value, if it was returned by the previous call, to get the next set of metric streams. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in one operation. |

Response (`ListMetricStreamsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token that marks the start of the next batch of returned results. You can use this token in a subsequent operation to get the next batch of results. |
| `Entries` | list<[MetricStreamEntry](shapes-1.md#metricstreamentry)> |  | The array of metric stream information. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `ListMetrics`

- List the specified metrics. You can use the returned metrics with [GetMetricData](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricData.html) or [GetMetricStatistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricStatistics.html) to get statistical data.<br>Up to 500 results are returned for any one call. To retrieve additional results, use the returned token with subsequent calls.<br>After you create a metric, allow up to 15 minutes for the metric to appear. To see metric statistics sooner, use [GetMetricData](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricData.html) or [GetMetricStatistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricStatistics.html).<br>If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view metrics from the linked source accounts. For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).<br>`ListMetrics` doesn't return information about metrics if those metrics haven't reported data in the past two weeks. To retrieve those metrics, use [GetMetricData](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricData.html) or [GetMetricStatistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricStatistics.html).
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.ListMetrics`
- CLI: `aws cloudwatch list-metrics`
- boto3: `list_metrics` (client `cloudwatch`)
- IAM actions: `cloudwatch:ListMetrics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`

Request (`ListMetricsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | no | length 1..255; pattern `^[^:]` | The metric namespace to filter against. Only the namespace that matches exactly will be returned. |
| `MetricName` | string | no | length 1..255 | The name of the metric to filter against. Only the metrics with names that match exactly will be returned. |
| `Dimensions` | list<[DimensionFilter](shapes-1.md#dimensionfilter)> | no | length 0..10 | The dimensions to filter against. Only the dimension with names that match exactly will be returned. If you specify one dimension name and a metric has that dimension and also other dimensions, it will be returned. |
| `NextToken` | string | no |  | The token returned by a previous call to indicate that there is more data available. |
| `RecentlyActive` | [RecentlyActive](shapes-1.md#recentlyactive) | no |  | To filter the results to show only metrics that have had data points published in the past three hours, specify this parameter with a value of `PT3H`. This is the only valid value for this parameter.<br>The results that are returned are an approximation of the value you specify. There is a low probability that the returned results include metrics with last published data as much as 50 minutes more than the specified time interval.<br>A namespace can contain many metrics that published data in the past two weeks but not in the past three hours. In this case, a page of results can contain few or no metrics and still include a `NextToken`. You need to continue making calls with the returned `NextToken` until no token is returned. If you need a continuous feed of active metrics across namespaces, use metric streams. For more information, see [Use metric streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html). |
| `IncludeLinkedAccounts` | boolean | no |  | If you are using this operation in a monitoring account, specify `true` to include metrics from source accounts in the returned data.<br>The default is `false`. |
| `OwningAccount` | string | no | length 1..255 | When you use this operation in a monitoring account, use this field to return metrics only from one source account. To do so, specify that source account ID in this field, and also specify `true` for `IncludeLinkedAccounts`. |

Response (`ListMetricsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Metrics` | list<[Metric](shapes-1.md#metric)> |  | The metrics that match your request. |
| `NextToken` | string |  | The token that marks the start of the next batch of returned results. |
| `OwningAccounts` | list<string> |  | If you are using this operation in a monitoring account, this array contains the account IDs of the source accounts where the metrics in the returned data are from.<br>This field is a 1:1 mapping between each metric that is returned and the ID of the owning account. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `ListTagsForResource`

- Displays the tags associated with a CloudWatch resource. Currently, alarms, dashboards, metric streams and Contributor Insights rules support tagging.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.ListTagsForResource`
- CLI: `aws cloudwatch list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `cloudwatch`)
- IAM actions: `cloudwatch:ListTagsForResource`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1024 | The ARN of the CloudWatch resource that you want to view tags for.<br>The ARN format of an alarm is `arn:aws:cloudwatch:Region:account-id:alarm:alarm-name`<br>The ARN format of a Contributor Insights rule is `arn:aws:cloudwatch:Region:account-id:insight-rule/insight-rule-name`<br>The ARN format of a dashboard is `arn:aws:cloudwatch::account-id:dashboard/dashboard-name`<br>The ARN format of a metric stream is `arn:aws:cloudwatch:Region:account-id:metric-stream/metric-stream-name`<br>For more information about ARN format, see [Resource Types Defined by Amazon CloudWatch](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazoncloudwatch.html#amazoncloudwatch-resources-for-iam-policies) in the Amazon Web Services General Reference. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | The list of tag keys and values associated with the resource you specified. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutAlarmMuteRule`

- Creates or updates an alarm mute rule.<br>Alarm mute rules automatically mute alarm actions during predefined time windows. When a mute rule is active, targeted alarms continue to evaluate metrics and transition between states, but their configured actions (such as Amazon SNS notifications or Auto Scaling actions) are muted.<br>You can create mute rules with recurring schedules using `cron` expressions or one-time mute windows using `at` expressions. Each mute rule can target up to 100 specific alarms by name.<br>If you specify a rule name that already exists, this operation updates the existing rule with the new configuration.<br>Permissions<br>To create or update a mute rule, you must have the `cloudwatch:PutAlarmMuteRule` permission on two types of resources: the alarm mute rule resource itself, and each alarm that the rule targets.<br>For example, If you want to allow a user to create mute rules that target only specific alarms named "WebServerCPUAlarm" and "DatabaseConnectionAlarm", you would create an IAM policy with one statement granting `cloudwatch:PutAlarmMuteRule` on the alarm mute rule resource (`arn:aws:cloudwatch:[REGION]:123456789012:alarm-mute-rule:*`), and another statement granting `cloudwatch:PutAlarmMuteRule` on the targeted alarm resources (`arn:aws:cloudwatch:[REGION]:123456789012:alarm:WebServerCPUAlarm` and `arn:aws:cloudwatch:[REGION]:123456789012:alarm:DatabaseConnectionAlarm`).<br>You can also use IAM policy conditions to allow targeting alarms based on resource tags. For example, you can restrict users to create/update mute rules to only target alarms that have a specific tag key-value pair, such as `Team=TeamA`.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutAlarmMuteRule`
- CLI: `aws cloudwatch put-alarm-mute-rule`
- boto3: `put_alarm_mute_rule` (client `cloudwatch`)
- IAM actions: `cloudwatch:PutAlarmMuteRule`, `cloudwatch:TagResource`

Request (`PutAlarmMuteRuleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The name of the alarm mute rule. This name must be unique within your Amazon Web Services account and region. |
| `Description` | string | no | length 0..1024 | A description of the alarm mute rule that helps you identify its purpose. |
| `Rule` | [Rule](shapes-1.md#rule) | yes |  | The configuration that defines when and how long alarms should be muted. |
| `MuteTargets` | [MuteTargets](shapes-1.md#mutetargets) | no |  | Specifies which alarms this rule applies to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of key-value pairs to associate with the alarm mute rule. You can use tags to categorize and manage your mute rules. |
| `StartDate` | timestamp | no |  | The date and time after which the mute rule takes effect, specified as a timestamp in ISO 8601 format (for example, `2026-04-15T08:00:00Z`). If not specified, the mute rule takes effect immediately upon creation and the mutes are applied as per the schedule expression. |
| `ExpireDate` | timestamp | no |  | The date and time when the mute rule expires and is no longer evaluated, specified as a timestamp in ISO 8601 format (for example, `2026-12-31T23:59:59Z`). After this time, the rule status becomes EXPIRED and will no longer mute the targeted alarms. |

Response: none

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault)

### `PutAnomalyDetector`

- Creates an anomaly detection model for a CloudWatch metric. You can use the model to display a band of expected normal values when the metric is graphed.<br>If you have enabled unified cross-account observability, and this account is a monitoring account, the metric can be in the same account or a source account. You can specify the account ID in the object you specify in the `SingleMetricAnomalyDetector` parameter.<br>For more information, see [CloudWatch Anomaly Detection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html).
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutAnomalyDetector`
- CLI: `aws cloudwatch put-anomaly-detector`
- boto3: `put_anomaly_detector` (client `cloudwatch`)
- IAM actions: `cloudwatch:PutAnomalyDetector`

Request (`PutAnomalyDetectorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | no | length 1..255; pattern `^[^:]`; deprecated: Use SingleMetricAnomalyDetector. | The namespace of the metric to create the anomaly detection model for. |
| `MetricName` | string | no | length 1..255; deprecated: Use SingleMetricAnomalyDetector. | The name of the metric to create the anomaly detection model for. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30; deprecated: Use SingleMetricAnomalyDetector. | The metric dimensions to create the anomaly detection model for. |
| `Stat` | string | no | length 0..50; pattern `^(SampleCount\|Average\|Sum\|Minimum\|Maximum\|IQM\|(p\|tc\|tm\|ts\|wm)(\d{1,2}(\.\d{0,10})?\|100)\|[ou]\d+(\.\d*)?)(_E\|_L\|_H)?\|(TM\|TC\|TS\|WM)\(((((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%)?:((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%\|((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%:(((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%)?)\)\|(TM\|TC\|TS\|WM\|PR)\(((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)):((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))?\|((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))?:(\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))\)$`; deprecated: Use SingleMetricAnomalyDetector. | The statistic to use for the metric and the anomaly detection model. |
| `Configuration` | [AnomalyDetectorConfiguration](shapes-1.md#anomalydetectorconfiguration) | no |  | The configuration specifies details about how the anomaly detection model is to be trained, including time ranges to exclude when training and updating the model. You can specify as many as 10 time ranges.<br>The configuration can also include the time zone to use for the metric. |
| `MetricCharacteristics` | [MetricCharacteristics](shapes-1.md#metriccharacteristics) | no |  | Use this object to include parameters to provide information about your metric to CloudWatch to help it build more accurate anomaly detection models. Currently, it includes the `PeriodicSpikes` parameter. |
| `SingleMetricAnomalyDetector` | [SingleMetricAnomalyDetector](shapes-1.md#singlemetricanomalydetector) | no |  | A single metric anomaly detector to be created.<br>When using `SingleMetricAnomalyDetector`, you cannot include the following parameters in the same operation:<br>- `Dimensions`<br>- `MetricName`<br>- `Namespace`<br>- `Stat`<br>- the `MetricMathAnomalyDetector` parameters of `PutAnomalyDetectorInput`<br>Instead, specify the single metric anomaly detector attributes as part of the property `SingleMetricAnomalyDetector`. |
| `MetricMathAnomalyDetector` | [MetricMathAnomalyDetector](shapes-1.md#metricmathanomalydetector) | no |  | The metric math anomaly detector to be created.<br>When using `MetricMathAnomalyDetector`, you cannot include the following parameters in the same operation:<br>- `Dimensions`<br>- `MetricName`<br>- `Namespace`<br>- `Stat`<br>- the `SingleMetricAnomalyDetector` parameters of `PutAnomalyDetectorInput`<br>Instead, specify the metric math anomaly detector attributes as part of the property `MetricMathAnomalyDetector`. |

Response (`PutAnomalyDetectorOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnomalyDetectorId` | string | length 1..128; pattern `^[A-Za-z0-9_./:%()+-]+$` | The unique identifier of the anomaly detector that you created or updated. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `PutCompositeAlarm`

- Creates or updates a composite alarm. When you create a composite alarm, you specify a rule expression for the alarm that takes into account the alarm states of other alarms that you have created. The composite alarm goes into ALARM state only if all conditions of the rule are met.<br>The alarms specified in a composite alarm's rule expression can include metric alarms and other composite alarms. The rule expression of a composite alarm can include as many as 100 underlying alarms. Any single alarm can be included in the rule expressions of as many as 150 composite alarms.<br>Using composite alarms can reduce alarm noise. You can create multiple metric alarms, and also create a composite alarm and set up alerts only for the composite alarm. For example, you could create a composite alarm that goes into ALARM state only when more than one of the underlying metric alarms are in ALARM state.<br>Composite alarms can take the following actions:<br>- Notify Amazon SNS topics.<br>- Invoke Lambda functions.<br>- Create OpsItems in Systems Manager Ops Center.<br>- Create incidents in Systems Manager Incident Manager.<br>Note:<br>It is possible to create a loop or cycle of composite alarms, where composite alarm A depends on composite alarm B, and composite alarm B also depends on composite alarm A. In this scenario, you can't delete any composite alarm that is part of the cycle because there is always still a composite alarm that depends on that alarm that you want to delete.<br>To get out of such a situation, you must break the cycle by changing the rule of one of the composite alarms in the cycle to remove a dependency that creates the cycle. The simplest change to make to break a cycle is to change the `AlarmRule` of one of the alarms to `false`.<br>Additionally, the evaluation of composite alarms stops if CloudWatch detects a cycle in the evaluation path.<br>When this operation creates an alarm, the alarm state is immediately set to `INSUFFICIENT_DATA`. The alarm is then evaluated and its state is set appropriately. Any actions associated with the new state are then executed. For a composite alarm, this initial time after creation is the only time that the alarm can be in `INSUFFICIENT_DATA` state.<br>When you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous configuration of the alarm.<br>To use this operation, you must be signed on with the `cloudwatch:PutCompositeAlarm` permission that is scoped to `*`. You can't create a composite alarms if your `cloudwatch:PutCompositeAlarm` permission has a narrower scope.<br>If you are an IAM user, you must have `iam:CreateServiceLinkedRole` to create a composite alarm that has Systems Manager OpsItem actions.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutCompositeAlarm`
- CLI: `aws cloudwatch put-composite-alarm`
- boto3: `put_composite_alarm` (client `cloudwatch`)
- IAM actions: `cloudwatch:ListTagsForResource`, `cloudwatch:PutCompositeAlarm`, `cloudwatch:TagResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:CreateServiceLinkedRole`

Request (`PutCompositeAlarmInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionsEnabled` | boolean | no |  | Indicates whether actions should be executed during any changes to the alarm state of the composite alarm. The default is `TRUE`. |
| `AlarmActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `ALARM` state from any other state. Each action is specified as an Amazon Resource Name (ARN).<br>Valid Values: ]<br>Amazon SNS actions:<br>`arn:aws:sns:region:account-id:sns-topic-name`<br>Lambda actions:<br>- Invoke the latest version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name`<br>- Invoke a specific version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name:version-number`<br>- Invoke a function by using an alias Lambda function: `arn:aws:lambda:region:account-id:function:function-name:alias-name`<br>Systems Manager actions:<br>`arn:aws:ssm:region:account-id:opsitem:severity`<br>Start a Amazon Q Developer operational investigation<br>`arn:aws:aiops:region:account-id:investigation-group:investigation-group-id` |
| `AlarmDescription` | string | no | length 0..1024 | The description for the composite alarm. |
| `AlarmName` | string | yes | length 1..255 | The name for the composite alarm. This name must be unique within the Region. |
| `AlarmRule` | string | yes | length 1..10240 | An expression that specifies which other alarms are to be evaluated to determine this composite alarm's state. For each alarm that you reference, you designate a function that specifies whether that alarm needs to be in ALARM state, OK state, or INSUFFICIENT_DATA state. You can use operators (AND, OR and NOT) to combine multiple functions in a single expression. You can use parenthesis to logically group the functions in your expression.<br>You can use either alarm names or ARNs to reference the other alarms that are to be evaluated.<br>Functions can include the following:<br>- `ALARM("alarm-name or alarm-ARN")` is TRUE if the named alarm is in ALARM state.<br>- `OK("alarm-name or alarm-ARN")` is TRUE if the named alarm is in OK state.<br>- `INSUFFICIENT_DATA("alarm-name or alarm-ARN")` is TRUE if the named alarm is in INSUFFICIENT_DATA state.<br>- `TRUE` always evaluates to TRUE.<br>- `FALSE` always evaluates to FALSE.<br>TRUE and FALSE are useful for testing a complex `AlarmRule` structure, and for testing your alarm actions.<br>Alarm names specified in `AlarmRule` can be surrounded with double-quotes ("), but do not have to be.<br>The following are some examples of `AlarmRule`:<br>- `ALARM(CPUUtilizationTooHigh) AND ALARM(DiskReadOpsTooHigh)` specifies that the composite alarm goes into ALARM state only if both CPUUtilizationTooHigh and DiskReadOpsTooHigh alarms are in ALARM state.<br>- `ALARM(CPUUtilizationTooHigh) AND NOT ALARM(DeploymentInProgress)` specifies that the alarm goes to ALARM state if CPUUtilizationTooHigh is in ALARM state and DeploymentInProgress is not in ALARM state. This example reduces alarm noise during a known deployment window.<br>- `(ALARM(CPUUtilizationTooHigh) OR ALARM(DiskReadOpsTooHigh)) AND OK(NetworkOutTooHigh)` goes into ALARM state if CPUUtilizationTooHigh OR DiskReadOpsTooHigh is in ALARM state, and if NetworkOutTooHigh is in OK state. This provides another example of using a composite alarm to prevent noise. This rule ensures that you are not notified with an alarm action on high CPU or disk usage if a known network problem is also occurring.<br>The `AlarmRule` can specify as many as 100 "children" alarms. The `AlarmRule` expression can have as many as 500 elements. Elements are child alarms, TRUE or FALSE statements, and parentheses. |
| `InsufficientDataActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `INSUFFICIENT_DATA` state from any other state. Each action is specified as an Amazon Resource Name (ARN).<br>Valid Values: ]<br>Amazon SNS actions:<br>`arn:aws:sns:region:account-id:sns-topic-name`<br>Lambda actions:<br>- Invoke the latest version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name`<br>- Invoke a specific version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name:version-number`<br>- Invoke a function by using an alias Lambda function: `arn:aws:lambda:region:account-id:function:function-name:alias-name` |
| `OKActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to an `OK` state from any other state. Each action is specified as an Amazon Resource Name (ARN).<br>Valid Values: ]<br>Amazon SNS actions:<br>`arn:aws:sns:region:account-id:sns-topic-name`<br>Lambda actions:<br>- Invoke the latest version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name`<br>- Invoke a specific version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name:version-number`<br>- Invoke a function by using an alias Lambda function: `arn:aws:lambda:region:account-id:function:function-name:alias-name` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of key-value pairs to associate with the alarm. You can associate as many as 50 tags with an alarm. To be able to associate tags with the alarm when you create the alarm, you must have the `cloudwatch:TagResource` permission.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>If you are using this operation to update an existing alarm, any tags you specify in this parameter are ignored. To change the tags of an existing alarm, use [TagResource](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_TagResource.html) or [UntagResource](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_UntagResource.html). |
| `ActionsSuppressor` | string | no | length 1..1600 | Actions will be suppressed if the suppressor alarm is in the `ALARM` state. `ActionsSuppressor` can be an AlarmName or an Amazon Resource Name (ARN) from an existing alarm. |
| `ActionsSuppressorWaitPeriod` | integer | no |  | The maximum time in seconds that the composite alarm waits for the suppressor alarm to go into the `ALARM` state. After this time, the composite alarm performs its actions.<br>Important:<br>`WaitPeriod` is required only when `ActionsSuppressor` is specified. |
| `ActionsSuppressorExtensionPeriod` | integer | no |  | The maximum time in seconds that the composite alarm waits after suppressor alarm goes out of the `ALARM` state. After this time, the composite alarm performs its actions.<br>Important:<br>`ExtensionPeriod` is required only when `ActionsSuppressor` is specified. |
| `ActionConfiguration` | [ActionConfiguration](shapes-1.md#actionconfiguration) | no |  | Settings that change the content of the notifications and events that the alarm sends when its state changes. These settings apply to the alarm's actions, whichever state triggers them. |

Response: none

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault)

### `PutDashboard`

- Creates a dashboard if it does not already exist, or updates an existing dashboard. If you update a dashboard, the entire contents are replaced with what you specify here.<br>All dashboards in your account are global, not region-specific.<br>A simple way to create a dashboard using `PutDashboard` is to copy an existing dashboard. To copy an existing dashboard using the console, you can load the dashboard and then use the View/edit source command in the Actions menu to display the JSON block for that dashboard. Another way to copy a dashboard is to use `GetDashboard`, and then use the data returned within `DashboardBody` as the template for the new dashboard when you call `PutDashboard`.<br>When you create a dashboard with `PutDashboard`, a good practice is to add a text widget at the top of the dashboard with a message that the dashboard was created by script and should not be changed in the console. This message could also point console users to the location of the `DashboardBody` script or the CloudFormation template used to create the dashboard.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutDashboard`
- CLI: `aws cloudwatch put-dashboard`
- boto3: `put_dashboard` (client `cloudwatch`)
- IAM actions: `cloudwatch:PutDashboard`, `cloudwatch:TagResource`

Request (`PutDashboardInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardName` | string | yes |  | The name of the dashboard. If a dashboard with this name already exists, this call modifies that dashboard, replacing its current contents. Otherwise, a new dashboard is created. The maximum length is 255, and valid characters are A-Z, a-z, 0-9, "-", and "\_". This parameter is required. |
| `DashboardBody` | string | yes |  | The detailed information about the dashboard in JSON format, including the widgets to include and their location on the dashboard. This parameter is required.<br>For more information about the syntax, see [Dashboard Body Structure and Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Dashboard-Body-Structure.html). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of key-value pairs to associate with the dashboard. You can associate as many as 50 tags with a dashboard.<br>Tags can help you organize and categorize your dashboards. You can also use them to scope user permissions by granting a user permission to access or change only dashboards with certain tag values.<br>You can use this parameter only when creating a new dashboard. If you specify `Tags` when updating an existing dashboard, the tag updates are ignored. To add or update tags on an existing dashboard, use [TagResource](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_TagResource.html). To remove tags, use [UntagResource](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_UntagResource.html). |

Response (`PutDashboardOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DashboardValidationMessages` | list<[DashboardValidationMessage](shapes-1.md#dashboardvalidationmessage)> |  | If the input for `PutDashboard` was correct and the dashboard was successfully created or modified, this result is empty.<br>If this result includes only warning messages, then the input was valid enough for the dashboard to be created or modified, but some elements of the dashboard might not render.<br>If this result includes error messages, the input was not valid and the operation failed. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`DashboardInvalidInputError`](shapes-1.md#dashboardinvalidinputerror), [`InternalServiceFault`](shapes-1.md#internalservicefault)

### `PutInsightRule`

- Creates a Contributor Insights rule. Rules evaluate log events in a CloudWatch Logs log group, enabling you to find contributor data for the log events in that log group. For more information, see [Using Contributor Insights to Analyze High-Cardinality Data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights.html).<br>If you create a rule, delete it, and then re-create it with the same name, historical data from the first time the rule was created might not be available.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutInsightRule`
- CLI: `aws cloudwatch put-insight-rule`
- boto3: `put_insight_rule` (client `cloudwatch`)
- IAM actions: `cloudwatch:PutInsightRule`, `cloudwatch:TagResource`

Request (`PutInsightRuleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | yes | length 1..128; pattern `^[\x20-\x7E]+$` | A unique name for the rule. |
| `RuleState` | string | no | length 1..32; pattern `^[\x20-\x7E]+$` | The state of the rule. Valid values are ENABLED and DISABLED. |
| `RuleDefinition` | string | yes | length 1..8192; pattern `^[\x00-\x7F]+$` | The definition of the rule, as a JSON object. For details on the valid syntax, see [Contributor Insights Rule Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights-RuleSyntax.html). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of key-value pairs to associate with the Contributor Insights rule. You can associate as many as 50 tags with a rule.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a user permission to access or change only the resources that have certain tag values.<br>To be able to associate tags with a rule, you must have the `cloudwatch:TagResource` permission in addition to the `cloudwatch:PutInsightRule` permission.<br>If you are using this operation to update an existing Contributor Insights rule, any tags you specify in this parameter are ignored. To change the tags of an existing rule, use [TagResource](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_TagResource.html). |
| `ApplyOnTransformedLogs` | boolean | no |  | Specify `true` to have this rule evaluate log events after they have been transformed by [Log transformation](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation.html). If you specify `true`, then the log events in log groups that have transformers will be evaluated by Contributor Insights after being transformed. Log groups that don't have transformers will still have their original log events evaluated by Contributor Insights.<br>The default is `false`<br>Note:<br>If a log group has a transformer, and transformation fails for some log events, those log events won't be evaluated by Contributor Insights. For information about investigating log transformation failures, see [Transformation metrics and errors](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Transformation-Errors-Metrics.html). |

Response (`PutInsightRuleOutput`):

(no members)

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `PutLogAlarm`

- Creates or updates a log alarm. A log alarm evaluates the results of a CloudWatch Logs scheduled query against the configured threshold and comparison operator to determine its state.<br>When you create a log alarm, the operation creates a service-managed CloudWatch Logs scheduled query that runs the query string you provide on the schedule you configure. Each scheduled query execution returns one or more aggregated values determined by the `AggregationExpression`, and each aggregated value is compared against the alarm `Threshold` to determine the alarm state. The alarm uses M-out-of-N evaluation: if `QueryResultsToAlarm` out of the most recent `QueryResultsToEvaluate` query results breach the threshold, the alarm transitions to `ALARM`.<br>Log alarms support the alarm states (`OK`, `ALARM`, `INSUFFICIENT_DATA`). Configure transition actions using `OKActions`, `AlarmActions`, and `InsufficientDataActions`.<br>If you call this operation with the name of an existing log alarm, the operation replaces the previous configuration of that alarm.<br>Permissions<br>To create or update a log alarm, you must have the `cloudwatch:PutLogAlarm` permission. The IAM role specified in `ScheduledQueryRoleARN` must grant the CloudWatch Alarms service permission to execute scheduled queries on the specified log groups. If you set `ActionLogLineCount`, the role specified in `ActionLogLineRoleArn` must grant permission to retrieve log events for inclusion in alarm notifications.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutLogAlarm`
- CLI: `aws cloudwatch put-log-alarm`
- boto3: `put_log_alarm` (client `cloudwatch`)
- IAM actions: `cloudwatch:ListTagsForResource`, `cloudwatch:PutLogAlarm`, `cloudwatch:TagResource`, `iam:PassRole`

Request (`PutLogAlarmInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | yes | length 1..255 | The name for the alarm. This name must be unique within the Amazon Web Services account and Region. |
| `AlarmDescription` | string | no | length 0..1024 | The description for the alarm. |
| `ScheduledQueryConfiguration` | [ScheduledQueryConfiguration](shapes-1.md#scheduledqueryconfiguration) | yes |  | The configuration of the underlying CloudWatch Logs scheduled query that this alarm evaluates, including the query string, log groups, schedule, and aggregation expression. |
| `ActionLogLineCount` | integer | no |  | The number of log lines from the most recent scheduled query execution to include in alarm action notifications. Valid range is 0 through 50. The default is 0, which means no log lines are included. |
| `ActionLogLineRoleArn` | string | no |  | The Amazon Resource Name (ARN) of an IAM role that CloudWatch assumes to retrieve log events for inclusion in alarm action notifications. Required when `ActionLogLineCount` is greater than 0. |
| `ActionsEnabled` | boolean | no |  | Indicates whether actions should be executed during any changes to the alarm state. The default is `true`. |
| `OKActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `OK` state from any other state. Each action is specified as an Amazon Resource Name (ARN).<br>Valid Values:<br>Amazon SNS actions:<br>`arn:aws:sns:region:account-id:sns-topic-name`<br>Lambda actions:<br>- Invoke the latest version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name`<br>- Invoke a specific version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name:version-number`<br>- Invoke a function by using an alias Lambda function: `arn:aws:lambda:region:account-id:function:function-name:alias-name` |
| `AlarmActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `ALARM` state from any other state. Each action is specified as an Amazon Resource Name (ARN).<br>Valid Values:<br>Amazon SNS actions:<br>`arn:aws:sns:region:account-id:sns-topic-name`<br>Lambda actions:<br>- Invoke the latest version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name`<br>- Invoke a specific version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name:version-number`<br>- Invoke a function by using an alias Lambda function: `arn:aws:lambda:region:account-id:function:function-name:alias-name`<br>Systems Manager actions:<br>`arn:aws:ssm:region:account-id:opsitem:severity` |
| `InsufficientDataActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `INSUFFICIENT_DATA` state from any other state. Each action is specified as an Amazon Resource Name (ARN).<br>Valid Values:<br>Amazon SNS actions:<br>`arn:aws:sns:region:account-id:sns-topic-name`<br>Lambda actions:<br>- Invoke the latest version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name`<br>- Invoke a specific version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name:version-number`<br>- Invoke a function by using an alias Lambda function: `arn:aws:lambda:region:account-id:function:function-name:alias-name` |
| `QueryResultsToEvaluate` | integer | yes | range 1.. | The number of most recent scheduled query results to evaluate against the threshold (the N in M-of-N evaluation). Valid range is 1 through 100. |
| `QueryResultsToAlarm` | integer | yes | range 1.. | The number of query results, out of the most recent `QueryResultsToEvaluate` results, that must breach the threshold to trigger the alarm to transition to `ALARM` (the M in M-of-N evaluation). Must be less than or equal to `QueryResultsToEvaluate`. |
| `Threshold` | double | yes |  | The value to compare with the aggregated query result. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | yes |  | The arithmetic operation to use when comparing the aggregated query result and the threshold. The aggregated query result is used as the first operand. Valid values are `GreaterThanThreshold`, `GreaterThanOrEqualToThreshold`, `LessThanThreshold`, and `LessThanOrEqualToThreshold`. |
| `TreatMissingData` | string | no | length 1..255 | Sets how this alarm is to handle missing data points. Valid values are `breaching`, `notBreaching`, `ignore`, and `missing`. If this parameter is omitted, the default behavior of `missing` is used. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of key-value pairs to associate with the alarm. You can use tags to categorize and manage your alarms. |
| `WarmUpConfiguration` | [WarmUpConfiguration](shapes-1.md#warmupconfiguration) | no |  | The warm-up configuration for the alarm. A warm-up period delays alarm evaluation after you create or update the alarm. The warm-up period reduces alarm noise from missing data while a new resource or service starts publishing data.<br>For more information, see [Alarm warm-up periods](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-warm-up.html) in the Amazon CloudWatch User Guide. |
| `ActionConfiguration` | [ActionConfiguration](shapes-1.md#actionconfiguration) | no |  | Settings that change the content of the notifications and events that the alarm sends when its state changes. These settings apply to the alarm's actions, whichever state triggers them. |

Response: none

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceConflict`](shapes-1.md#resourceconflict)

### `PutManagedInsightRules`

- Creates a managed Contributor Insights rule for a specified Amazon Web Services resource. When you enable a managed rule, you create a Contributor Insights rule that collects data from Amazon Web Services services. You cannot edit these rules with `PutInsightRule`. The rules can be enabled, disabled, and deleted using `EnableInsightRules`, `DisableInsightRules`, and `DeleteInsightRules`. If a previously created managed rule is currently disabled, a subsequent call to this API will re-enable it. Use `ListManagedInsightRules` to describe all available rules.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutManagedInsightRules`
- CLI: `aws cloudwatch put-managed-insight-rules`
- boto3: `put_managed_insight_rules` (client `cloudwatch`)
- IAM actions: `cloudwatch:PutManagedInsightRules`

Request (`PutManagedInsightRulesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagedRules` | list<[ManagedRule](shapes-1.md#managedrule)> | yes |  | A list of `ManagedRules` to enable. |

Response (`PutManagedInsightRulesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Failures` | list<[PartialFailure](shapes-1.md#partialfailure)> |  | An array that lists the rules that could not be enabled. |

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `PutMetricAlarm`

- Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights query for an alarm, see [Create alarms on Metrics Insights queries](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Create_Metrics_Insights_Alarm.html).<br>Alarms based on anomaly detection models cannot have Auto Scaling actions.<br>When this operation creates an alarm, the alarm state is immediately set to `INSUFFICIENT_DATA`. For PromQL alarms, the alarm state is instead immediately set to `OK`. The alarm is then evaluated and its state is set appropriately. Any actions associated with the new state are then executed.<br>When you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous configuration of the alarm.<br>If you are an IAM user, you must have Amazon EC2 permissions for some alarm operations:<br>- The `iam:CreateServiceLinkedRole` permission for all alarms with EC2 actions<br>- The `iam:CreateServiceLinkedRole` permissions to create an alarm with Systems Manager OpsItem or response plan actions.<br>The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using the PutMetricAlarm API, CloudWatch creates the necessary service-linked role for you. The service-linked roles are called `AWSServiceRoleForCloudWatchEvents` and `AWSServiceRoleForCloudWatchAlarms_ActionSSM`. For more information, see [Amazon Web Services service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html#iam-term-service-linked-role).<br>Each `PutMetricAlarm` action has a maximum uncompressed payload of 120 KB.<br>Cross-account alarms<br>You can set an alarm on metrics in the current account, or in another account. To create a cross-account alarm that watches a metric in a different account, you must have completed the following pre-requisites:<br>- The account where the metrics are located (the sharing account) must already have a sharing role named CloudWatch-CrossAccountSharingRole. If it does not already have this role, you must create it using the instructions in Set up a sharing account in [Cross-account cross-Region CloudWatch console](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Cross-Account-Cross-Region.html#enable-cross-account-cross-Region). The policy for that role must grant access to the ID of the account where you are creating the alarm.<br>- The account where you are creating the alarm (the monitoring account) must already have a service-linked role named AWSServiceRoleForCloudWatchCrossAccount to allow CloudWatch to assume the sharing role in the sharing account. If it does not, you must create it following the directions in Set up a monitoring account in [Cross-account cross-Region CloudWatch console](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Cross-Account-Cross-Region.html#enable-cross-account-cross-Region).
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutMetricAlarm`
- CLI: `aws cloudwatch put-metric-alarm`
- boto3: `put_metric_alarm` (client `cloudwatch`)
- IAM actions: `cloudwatch:ListTagsForResource`, `cloudwatch:PutMetricAlarm`, `cloudwatch:TagResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:CreateServiceLinkedRole`

Request (`PutMetricAlarmInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | yes | length 1..255 | The name for the alarm. This name must be unique within the Region.<br>The name must contain only UTF-8 characters, and can't contain ASCII control characters |
| `AlarmDescription` | string | no | length 0..1024 | The description for the alarm. |
| `ActionsEnabled` | boolean | no |  | Indicates whether actions should be executed during any changes to the alarm state. The default is `TRUE`. |
| `OKActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to an `OK` state from any other state. Each action is specified as an Amazon Resource Name (ARN). Valid values:<br>EC2 actions:<br>- `arn:aws:automate:region:ec2:stop`<br>- `arn:aws:automate:region:ec2:terminate`<br>- `arn:aws:automate:region:ec2:reboot`<br>- `arn:aws:automate:region:ec2:recover`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Stop/1.0`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Terminate/1.0`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Reboot/1.0`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Recover/1.0`<br>Autoscaling action:<br>- `arn:aws:autoscaling:region:account-id:scalingPolicy:policy-id:autoScalingGroupName/group-friendly-name:policyName/policy-friendly-name`<br>Lambda actions:<br>- Invoke the latest version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name`<br>- Invoke a specific version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name:version-number`<br>- Invoke a function by using an alias Lambda function: `arn:aws:lambda:region:account-id:function:function-name:alias-name`<br>SNS notification action:<br>- `arn:aws:sns:region:account-id:sns-topic-name`<br>SSM integration actions:<br>- `arn:aws:ssm:region:account-id:opsitem:severity#CATEGORY=category-name`<br>- `arn:aws:ssm-incidents::account-id:responseplan/response-plan-name` |
| `AlarmActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `ALARM` state from any other state. Each action is specified as an Amazon Resource Name (ARN). Valid values:<br>EC2 actions:<br>- `arn:aws:automate:region:ec2:stop`<br>- `arn:aws:automate:region:ec2:terminate`<br>- `arn:aws:automate:region:ec2:reboot`<br>- `arn:aws:automate:region:ec2:recover`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Stop/1.0`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Terminate/1.0`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Reboot/1.0`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Recover/1.0`<br>Autoscaling action:<br>- `arn:aws:autoscaling:region:account-id:scalingPolicy:policy-id:autoScalingGroupName/group-friendly-name:policyName/policy-friendly-name`<br>Lambda actions:<br>- Invoke the latest version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name`<br>- Invoke a specific version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name:version-number`<br>- Invoke a function by using an alias Lambda function: `arn:aws:lambda:region:account-id:function:function-name:alias-name`<br>SNS notification action:<br>- `arn:aws:sns:region:account-id:sns-topic-name`<br>SSM integration actions:<br>- `arn:aws:ssm:region:account-id:opsitem:severity#CATEGORY=category-name`<br>- `arn:aws:ssm-incidents::account-id:responseplan/response-plan-name`<br>Start a Amazon Q Developer operational investigation<br>`arn:aws:aiops:region:account-id:investigation-group:investigation-group-id` |
| `InsufficientDataActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `INSUFFICIENT_DATA` state from any other state. Each action is specified as an Amazon Resource Name (ARN). Valid values:<br>EC2 actions:<br>- `arn:aws:automate:region:ec2:stop`<br>- `arn:aws:automate:region:ec2:terminate`<br>- `arn:aws:automate:region:ec2:reboot`<br>- `arn:aws:automate:region:ec2:recover`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Stop/1.0`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Terminate/1.0`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Reboot/1.0`<br>- `arn:aws:swf:region:account-id:action/actions/AWS_EC2.InstanceId.Recover/1.0`<br>Autoscaling action:<br>- `arn:aws:autoscaling:region:account-id:scalingPolicy:policy-id:autoScalingGroupName/group-friendly-name:policyName/policy-friendly-name`<br>Lambda actions:<br>- Invoke the latest version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name`<br>- Invoke a specific version of a Lambda function: `arn:aws:lambda:region:account-id:function:function-name:version-number`<br>- Invoke a function by using an alias Lambda function: `arn:aws:lambda:region:account-id:function:function-name:alias-name`<br>SNS notification action:<br>- `arn:aws:sns:region:account-id:sns-topic-name`<br>SSM integration actions:<br>- `arn:aws:ssm:region:account-id:opsitem:severity#CATEGORY=category-name`<br>- `arn:aws:ssm-incidents::account-id:responseplan/response-plan-name` |
| `MetricName` | string | no | length 1..255 | The name for the metric associated with the alarm. For each `PutMetricAlarm` operation, you must specify either `MetricName`, a `Metrics` array, or an `EvaluationCriteria`.<br>If you are creating an alarm based on a math expression, you cannot specify this parameter, or any of the `Namespace`, `Dimensions`, `Period`, `Unit`, `Statistic`, or `ExtendedStatistic` parameters. Instead, you specify all this information in the `Metrics` array. |
| `Namespace` | string | no | length 1..255; pattern `^[^:]` | The namespace for the metric associated specified in `MetricName`. |
| `Statistic` | [Statistic](shapes-1.md#statistic) | no |  | The statistic for the metric specified in `MetricName`, other than percentile. For percentile statistics, use `ExtendedStatistic`. When you call `PutMetricAlarm` and specify a `MetricName`, you must specify either `Statistic` or `ExtendedStatistic,` but not both. |
| `ExtendedStatistic` | string | no |  | The extended statistic for the metric specified in `MetricName`. When you call `PutMetricAlarm` and specify a `MetricName`, you must specify either `Statistic` or `ExtendedStatistic` but not both.<br>If you specify `ExtendedStatistic`, the following are valid values:<br>- `p90`<br>- `tm90`<br>- `tc90`<br>- `ts90`<br>- `wm90`<br>- `IQM`<br>- `PR(n:m)` where n and m are values of the metric<br>- `TC(X%:X%)` where X is between 10 and 90 inclusive.<br>- `TM(X%:X%)` where X is between 10 and 90 inclusive.<br>- `TS(X%:X%)` where X is between 10 and 90 inclusive.<br>- `WM(X%:X%)` where X is between 10 and 90 inclusive.<br>For more information about these extended statistics, see [CloudWatch statistics definitions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Statistics-definitions.html). |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30 | The dimensions for the metric specified in `MetricName`. |
| `Period` | integer | no | range 1.. | The length, in seconds, used each time the metric specified in `MetricName` is evaluated. Valid values are 10, 20, 30, and any multiple of 60.<br>`Period` is required for alarms based on static thresholds. If you are creating an alarm based on a metric math expression, you specify the period for each metric within the objects in the `Metrics` array.<br>Be sure to specify 10, 20, or 30 only for metrics that are stored by a `PutMetricData` call with a `StorageResolution` of 1. If you specify a period of 10, 20, or 30 for a metric that does not have sub-minute resolution, the alarm still attempts to gather data at the period rate that you specify. In this case, it does not receive data for the attempts that do not correspond to a one-minute data resolution, and the alarm might often lapse into INSUFFICENT_DATA status. Specifying 10, 20, or 30 also sets this alarm as a high-resolution alarm, which has a higher charge than other alarms. For more information about pricing, see [Amazon CloudWatch Pricing](https://aws.amazon.com/cloudwatch/pricing/).<br>An alarm's total current evaluation period can be no longer than seven days, so `Period` multiplied by `EvaluationPeriods` can't be more than 604,800 seconds. For alarms with a period of less than one hour (3,600 seconds), the total evaluation period can't be longer than one day (86,400 seconds). |
| `Unit` | [StandardUnit](shapes-1.md#standardunit) | no |  | The unit of measure for the statistic. For example, the units for the Amazon EC2 NetworkIn metric are Bytes because NetworkIn tracks the number of bytes that an instance receives on all network interfaces. You can also specify a unit when you create a custom metric. Units help provide conceptual meaning to your data. Metric data points that specify a unit of measure, such as Percent, are aggregated separately. If you are creating an alarm based on a metric math expression, you can specify the unit for each metric (if needed) within the objects in the `Metrics` array.<br>If you don't specify `Unit`, CloudWatch retrieves all unit types that have been published for the metric and attempts to evaluate the alarm. Usually, metrics are published with only one unit, so the alarm works as intended.<br>However, if the metric is published with multiple types of units and you don't specify a unit, the alarm's behavior is not defined and it behaves unpredictably.<br>We recommend omitting `Unit` so that you don't inadvertently specify an incorrect unit that is not published for this metric. Doing so causes the alarm to be stuck in the `INSUFFICIENT DATA` state. |
| `EvaluationPeriods` | integer | no | range 1.. | The number of periods over which data is compared to the specified threshold. If you are setting an alarm that requires that a number of consecutive data points be breaching to trigger the alarm, this value specifies that number. If you are setting an "M out of N" alarm, this value is the N. |
| `DatapointsToAlarm` | integer | no | range 1.. | The number of data points that must be breaching to trigger the alarm. This is used only if you are setting an "M out of N" alarm. In that case, this value is the M. For more information, see [Evaluating an Alarm](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html#alarm-evaluation) in the Amazon CloudWatch User Guide. |
| `Threshold` | double | no |  | The value against which the specified statistic is compared.<br>This parameter is required for alarms based on static thresholds, but should not be used for alarms based on anomaly detection models. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | no |  | The arithmetic operation to use when comparing the specified statistic and threshold. The specified statistic value is used as the first operand.<br>The values `LessThanLowerOrGreaterThanUpperThreshold`, `LessThanLowerThreshold`, and `GreaterThanUpperThreshold` are used only for alarms based on anomaly detection models. |
| `TreatMissingData` | string | no | length 1..255 | Sets how this alarm is to handle missing data points. If `TreatMissingData` is omitted, the default behavior of `missing` is used. For more information, see [Configuring How CloudWatch Alarms Treats Missing Data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html#alarms-and-missing-data).<br>Valid Values: `breaching \| notBreaching \| ignore \| missing`<br>Note:<br>Alarms that evaluate metrics in the `AWS/DynamoDB` namespace always `ignore` missing data even if you choose a different option for `TreatMissingData`. When an `AWS/DynamoDB` metric has missing data, alarms that evaluate that metric remain in their current state.<br>Note:<br>This parameter is not applicable to PromQL alarms. |
| `EvaluateLowSampleCountPercentile` | string | no | length 1..255 | Used only for alarms based on percentiles. If you specify `ignore`, the alarm state does not change during periods with too few data points to be statistically significant. If you specify `evaluate` or omit this parameter, the alarm is always evaluated and possibly changes state no matter how many data points are available. For more information, see [Percentile-Based CloudWatch Alarms and Low Data Samples](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html#percentiles-with-low-samples).<br>Valid Values: `evaluate \| ignore` |
| `Metrics` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | no |  | An array of `MetricDataQuery` structures that enable you to create an alarm based on the result of a metric math expression. For each `PutMetricAlarm` operation, you must specify either `MetricName`, a `Metrics` array, or an `EvaluationCriteria`.<br>Each item in the `Metrics` array either retrieves a metric or performs a math expression.<br>One item in the `Metrics` array is the expression that the alarm watches. You designate this expression by setting `ReturnData` to true for this object in the array. For more information, see [MetricDataQuery](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_MetricDataQuery.html).<br>If you use the `Metrics` parameter, you cannot include the `Namespace`, `MetricName`, `Dimensions`, `Period`, `Unit`, `Statistic`, or `ExtendedStatistic` parameters of `PutMetricAlarm` in the same operation. Instead, you retrieve the metrics you are using in your math expression as part of the `Metrics` array. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of key-value pairs to associate with the alarm. You can associate as many as 50 tags with an alarm. To be able to associate tags with the alarm when you create the alarm, you must have the `cloudwatch:TagResource` permission.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>If you are using this operation to update an existing alarm, any tags you specify in this parameter are ignored. To change the tags of an existing alarm, use [TagResource](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_TagResource.html) or [UntagResource](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_UntagResource.html).<br>To use this field to set tags for an alarm when you create it, you must be signed on with both the `cloudwatch:PutMetricAlarm` and `cloudwatch:TagResource` permissions. |
| `ThresholdMetricId` | string | no | length 1..255 | If this is an alarm based on an anomaly detection model, make this value match the ID of the `ANOMALY_DETECTION_BAND` function.<br>For an example of how to use this parameter, see the Anomaly Detection Model Alarm example on this page.<br>If your alarm uses this parameter, it cannot have Auto Scaling actions. |
| `EvaluationWindow` | [EvaluationWindow](shapes-1.md#evaluationwindow) | no |  | The evaluation window that the alarm uses to select the range of metric data that it evaluates. Specify either a sliding window or a wall clock window. If you omit this parameter, the alarm uses a sliding window.<br>A sliding window advances each time the alarm is evaluated, forming a rolling time window. A wall clock window aligns the evaluated range to fixed clock boundaries, such as the top of the hour or the start of the day.<br>You can use `EvaluationWindow` with any type of metric alarm except alarms that are based on a PromQL query.<br>For more information, see [Alarm evaluation windows](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-evaluation-window.html) in the CloudWatch User Guide. |
| `WarmUpConfiguration` | [WarmUpConfiguration](shapes-1.md#warmupconfiguration) | no |  | The warm-up configuration for the alarm. A warm-up period delays alarm evaluation after you create or update the alarm. The warm-up period reduces alarm noise from missing data while a new resource or service starts publishing metrics.<br>For more information, see [Alarm warm-up periods](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-warm-up.html) in the Amazon CloudWatch User Guide. |
| `EvaluationCriteria` | [EvaluationCriteria](shapes-1.md#evaluationcriteria) | no |  | The evaluation criteria for the alarm. For each `PutMetricAlarm` operation, you must specify either `MetricName`, a `Metrics` array, or an `EvaluationCriteria`.<br>If you use the `EvaluationCriteria` parameter, you cannot include the `Namespace`, `MetricName`, `Dimensions`, `Period`, `Unit`, `Statistic`, `ExtendedStatistic`, `Metrics`, `Threshold`, `ComparisonOperator`, `ThresholdMetricId`, `EvaluationPeriods`, or `DatapointsToAlarm` parameters of `PutMetricAlarm` in the same operation. Instead, all evaluation parameters are defined within this structure.<br>For an example of how to use this parameter, see the PromQL alarm example on this page. |
| `EvaluationInterval` | integer | no | range 10..3600 | The frequency, in seconds, at which the alarm is evaluated. Valid values are 10, 20, 30, and any multiple of 60.<br>This parameter is required for alarms that use `EvaluationCriteria`, and cannot be specified for alarms configured with `MetricName` or `Metrics`. |
| `ActionConfiguration` | [ActionConfiguration](shapes-1.md#actionconfiguration) | no |  | Settings that change the content of the notifications and events that the alarm sends when its state changes. These settings apply to the alarm's actions, whichever state triggers them. |

Response: none

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault)

### `PutMetricData`

- Publishes metric data to Amazon CloudWatch. CloudWatch associates the data with the specified metric. If the specified metric does not exist, CloudWatch creates the metric. When CloudWatch creates a metric, it can take up to fifteen minutes for the metric to appear in calls to [ListMetrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_ListMetrics.html).<br>You can publish metrics with associated entity data (so that related telemetry can be found and viewed together), or publish metric data by itself. To send entity data with your metrics, use the `EntityMetricData` parameter. To send metrics without entity data, use the `MetricData` parameter. The `EntityMetricData` structure includes `MetricData` structures for the metric data.<br>You can publish either individual values in the `Value` field, or arrays of values and the number of times each value occurred during the period by using the `Values` and `Counts` fields in the `MetricData` structure. Using the `Values` and `Counts` method enables you to publish up to 150 values per metric with one `PutMetricData` request, and supports retrieving percentile statistics on this data.<br>Each `PutMetricData` request is limited to 1 MB in size for HTTP POST requests. You can send a payload compressed by gzip. Each request is also limited to no more than 1000 different metrics (across both the `MetricData` and `EntityMetricData` properties).<br>Although the `Value` parameter accepts numbers of type `Double`, CloudWatch rejects values that are either too small or too large. Values must be in the range of -2^360 to 2^360. In addition, special values (for example, NaN, +Infinity, -Infinity) are not supported.<br>You can use up to 30 dimensions per metric to further clarify what data the metric collects. Each dimension consists of a Name and Value pair. For more information about specifying dimensions, see [Publishing Metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html) in the Amazon CloudWatch User Guide.<br>You specify the time stamp to be associated with each data point. You can specify time stamps that are as much as two weeks before the current date, and as much as 2 hours after the current day and time.<br>Data points with time stamps from 24 hours ago or longer can take at least 48 hours to become available for [GetMetricData](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricData.html) or [GetMetricStatistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricStatistics.html) from the time they are submitted. Data points with time stamps between 3 and 24 hours ago can take as much as 2 hours to become available for [GetMetricData](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricData.html) or [GetMetricStatistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricStatistics.html).<br>CloudWatch needs raw data points to calculate percentile statistics. If you publish data using a statistic set instead, you can only retrieve percentile statistics for this data if one of the following conditions is true:<br>- The `SampleCount` value of the statistic set is 1 and `Min`, `Max`, and `Sum` are all equal.<br>- The `Min` and `Max` are equal, and `Sum` is equal to `Min` multiplied by `SampleCount`.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutMetricData`
- CLI: `aws cloudwatch put-metric-data`
- boto3: `put_metric_data` (client `cloudwatch`)
- IAM actions: `cloudwatch:PutMetricData`

Request (`PutMetricDataInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | yes | length 1..255; pattern `^[^:]` | The namespace for the metric data. You can use ASCII characters for the namespace, except for control characters which are not supported.<br>To avoid conflicts with Amazon Web Services service namespaces, you should not specify a namespace that begins with `AWS/` |
| `MetricData` | list<[MetricDatum](shapes-1.md#metricdatum)> | no |  | The data for the metrics. Use this parameter if your metrics do not contain associated entities. The array can include no more than 1000 metrics per call.<br>The limit of metrics allowed, 1000, is the sum of both `EntityMetricData` and `MetricData` metrics. |
| `EntityMetricData` | list<[EntityMetricData](shapes-1.md#entitymetricdata)> | no |  | Data for metrics that contain associated entity information. You can include up to two `EntityMetricData` objects, each of which can contain a single `Entity` and associated metrics.<br>The limit of metrics allowed, 1000, is the sum of both `EntityMetricData` and `MetricData` metrics. |
| `StrictEntityValidation` | boolean | no |  | Whether to accept valid metric data when an invalid entity is sent.<br>- When set to `true`: Any validation error (for entity or metric data) will fail the entire request, and no data will be ingested. The failed operation will return a 400 result with the error.<br>- When set to `false`: Validation errors in the entity will not associate the metric with the entity, but the metric data will still be accepted and ingested. Validation errors in the metric data will fail the entire request, and no data will be ingested.<br>In the case of an invalid entity, the operation will return a `200` status, but an additional response header will contain information about the validation errors. The new header, `X-Amzn-Failure-Message` is an enumeration of the following values:<br>- `InvalidEntity` - The provided entity is invalid.<br>- `InvalidKeyAttributes` - The provided `KeyAttributes` of an entity is invalid.<br>- `InvalidAttributes` - The provided `Attributes` of an entity is invalid.<br>- `InvalidTypeValue` - The provided `Type` in the `KeyAttributes` of an entity is invalid.<br>- `EntitySizeTooLarge` - The number of `EntityMetricData` objects allowed is 2.<br>- `MissingRequiredFields` - There are missing required fields in the `KeyAttributes` for the provided `Type`.<br>For details of the requirements for specifying an entity, see [How to add related information to telemetry](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/adding-your-own-related-telemetry.html) in the CloudWatch User Guide.<br>This parameter is required when `EntityMetricData` is included. |

Response: none

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `PutMetricDataQueryDefinition`

- Creates or updates a metric data query definition.<br>A metric data query definition saves a metric query so that you can reuse it later. It includes the query expression, the query language, and a path that names the definition and can organize it into folders. When you save a definition, CloudWatch doesn't validate or run its expression.<br>To create a definition, omit `Id`. CloudWatch generates the ID and returns it. To update a definition, specify its `Id`. An update replaces the path, expression, and type, and keeps the creation time.<br>The path must be unique in your account and Region. If another definition already uses the path, the request fails with a `ConflictException`.<br>You can have up to 1,000 metric data query definitions in each Region of your account. A request that would create more fails with a `LimitExceededException`.<br>Permissions<br>To create or update a definition, you need the `cloudwatch:PutMetricDataQueryDefinition` permission on the metric data query definition resource. The resource ARN has the format `arn:aws:cloudwatch:Region:account-id:metric-query-definition/Id`.<br>To add tags when you create a definition, you also need the `cloudwatch:TagResource` permission. You can use the `aws:RequestTag/${TagKey}` and `aws:TagKeys` condition keys to control which tags can be added.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutMetricDataQueryDefinition`
- CLI: `aws cloudwatch put-metric-data-query-definition`
- boto3: `put_metric_data_query_definition` (client `cloudwatch`)
- IAM actions: `cloudwatch:PutMetricDataQueryDefinition`, `cloudwatch:TagResource`
- Idempotent

Request (`PutMetricDataQueryDefinitionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]{1,64}$` | The ID of the metric data query definition to update. Omit this parameter to create a definition. CloudWatch then generates the ID and returns it in the response. |
| `Path` | string | yes | length 1..1024; pattern `^[\p{L}\p{M}\p{N}\p{P}\p{S}\p{Zs}]+$` | The name of the metric data query definition. Use slashes (`/`) to organize definitions into folders, for example `team/web/latency`. The path must meet the following requirements:<br>- It must be unique in your account and Region.<br>- It can't start or end with a slash.<br>- It can't contain an empty folder name (`//`).<br>- It can be at most 1,015 bytes when encoded as UTF-8. |
| `Expression` | string | yes | length 1..65536; sensitive | The query expression, in the language that `Type` specifies. CloudWatch doesn't validate or run the expression when you save it. |
| `Type` | [QueryType](shapes-1.md#querytype) | yes |  | The language of the expression. Valid values are the following:<br>- `PROMQL` – A PromQL query.<br>- `SQL` – A CloudWatch Metrics Insights query.<br>- `METRIC_MATH` – A metric math expression. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of key-value pairs to associate with the metric data query definition. You can use tags to categorize definitions and to control access to them. Tags are applied only when the request creates a definition, that is, when you omit `Id`. To change the tags of an existing definition, use `TagResource` and `UntagResource`. |

Response (`PutMetricDataQueryDefinitionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..64; pattern `^[a-zA-Z0-9-]{1,64}$` | The ID of the metric data query definition. |
| `Arn` | string | length 1..1024 | The Amazon Resource Name (ARN) of the metric data query definition. |
| `Path` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{N}\p{P}\p{S}\p{Zs}]+$` | The path of the metric data query definition. |
| `Expression` | string | length 1..65536; sensitive | The query expression. |
| `Type` | [QueryType](shapes-1.md#querytype) |  | The language of the expression. |
| `CreatedAt` | timestamp |  | The date and time when you created the metric data query definition. |
| `UpdatedAt` | timestamp |  | The date and time when you last updated the metric data query definition. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutMetricStream`

- Creates or updates a metric stream. Metric streams can automatically stream CloudWatch metrics to Amazon Web Services destinations, including Amazon S3, and to many third-party solutions.<br>For more information, see [Using Metric Streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html).<br>To create a metric stream, you must be signed in to an account that has the `iam:PassRole` permission and either the `CloudWatchFullAccess` policy or the `cloudwatch:PutMetricStream` permission.<br>When you create or update a metric stream, you choose one of the following:<br>- Stream metrics from all metric namespaces in the account.<br>- Stream metrics from all metric namespaces in the account, except for the namespaces that you list in `ExcludeFilters`.<br>- Stream metrics from only the metric namespaces that you list in `IncludeFilters`.<br>By default, a metric stream always sends the `MAX`, `MIN`, `SUM`, and `SAMPLECOUNT` statistics for each metric that is streamed. You can use the `StatisticsConfigurations` parameter to have the metric stream send additional statistics in the stream. Streaming additional statistics incurs additional costs. For more information, see [Amazon CloudWatch Pricing](https://aws.amazon.com/cloudwatch/pricing/).<br>When you use `PutMetricStream` to create a new metric stream, the stream is created in the `running` state. If you use it to update an existing stream, the state of the stream is not changed.<br>If you are using CloudWatch cross-account observability and you create a metric stream in a monitoring account, you can choose whether to include metrics from source accounts in the stream. For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.PutMetricStream`
- CLI: `aws cloudwatch put-metric-stream`
- boto3: `put_metric_stream` (client `cloudwatch`)
- IAM actions: `cloudwatch:PutMetricStream`, `cloudwatch:TagResource`, `iam:PassRole`

Request (`PutMetricStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | If you are creating a new metric stream, this is the name for the new stream. The name must be different than the names of other metric streams in this account and Region.<br>If you are updating a metric stream, specify the name of that stream here.<br>Valid characters are A-Z, a-z, 0-9, "-" and "\_". |
| `IncludeFilters` | list<[MetricStreamFilter](shapes-1.md#metricstreamfilter)> | no |  | If you specify this parameter, the stream sends only the metrics from the metric namespaces that you specify here.<br>You cannot include `IncludeFilters` and `ExcludeFilters` in the same operation. |
| `ExcludeFilters` | list<[MetricStreamFilter](shapes-1.md#metricstreamfilter)> | no |  | If you specify this parameter, the stream sends metrics from all metric namespaces except for the namespaces that you specify here.<br>You cannot include `ExcludeFilters` and `IncludeFilters` in the same operation. |
| `FirehoseArn` | string | yes | length 1..1024 | The ARN of the Amazon Kinesis Data Firehose delivery stream to use for this metric stream. This Amazon Kinesis Data Firehose delivery stream must already exist and must be in the same account as the metric stream. |
| `RoleArn` | string | yes | length 1..1024 | The ARN of an IAM role that this metric stream will use to access Amazon Kinesis Data Firehose resources. This IAM role must already exist and must be in the same account as the metric stream. This IAM role must include the following permissions:<br>- firehose:PutRecord<br>- firehose:PutRecordBatch |
| `OutputFormat` | [MetricStreamOutputFormat](shapes-1.md#metricstreamoutputformat) | yes | length 1..255 | The output format for the stream. Valid values are `json`, `opentelemetry1.0`, and `opentelemetry0.7`. For more information about metric stream output formats, see [Metric streams output formats](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-metric-streams-formats.html). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of key-value pairs to associate with the metric stream. You can associate as many as 50 tags with a metric stream.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>You can use this parameter only when you are creating a new metric stream. If you are using this operation to update an existing metric stream, any tags you specify in this parameter are ignored. To change the tags of an existing metric stream, use [TagResource](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_TagResource.html) or [UntagResource](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_UntagResource.html). |
| `StatisticsConfigurations` | list<[MetricStreamStatisticsConfiguration](shapes-1.md#metricstreamstatisticsconfiguration)> | no |  | By default, a metric stream always sends the `MAX`, `MIN`, `SUM`, and `SAMPLECOUNT` statistics for each metric that is streamed. You can use this parameter to have the metric stream also send additional statistics in the stream. This array can have up to 100 members.<br>For each entry in this array, you specify one or more metrics and the list of additional statistics to stream for those metrics. The additional statistics that you can stream depend on the stream's `OutputFormat`. If the `OutputFormat` is `json`, you can stream any additional statistic that is supported by CloudWatch, listed in [CloudWatch statistics definitions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Statistics-definitions.html). If the `OutputFormat` is `opentelemetry1.0` or `opentelemetry0.7`, you can stream percentile statistics such as p95, p99.9, and so on. |
| `IncludeLinkedAccountsMetrics` | boolean | no |  | If you are creating a metric stream in a monitoring account, specify `true` to include metrics from source accounts in the metric stream. |

Response (`PutMetricStreamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..1024 | The ARN of the metric stream. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `SetAlarmState`

- Temporarily sets the state of an alarm for testing purposes. When the updated state differs from the previous value, the action configured for the appropriate state is invoked. For example, if your alarm is configured to send an Amazon SNS message when an alarm is triggered, temporarily changing the alarm state to `ALARM` sends an SNS message.<br>Metric alarms returns to their actual state quickly, often within seconds. Because the metric alarm state change happens quickly, it is typically only visible in the alarm's History tab in the Amazon CloudWatch console or through [DescribeAlarmHistory](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_DescribeAlarmHistory.html).<br>If you use `SetAlarmState` on a composite alarm, the composite alarm is not guaranteed to return to its actual state. It returns to its actual state only once any of its children alarms change state. It is also reevaluated if you update its configuration.<br>If an alarm triggers EC2 Auto Scaling policies or application Auto Scaling policies, you must include information in the `StateReasonData` parameter to enable the policy to take the correct action.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.SetAlarmState`
- CLI: `aws cloudwatch set-alarm-state`
- boto3: `set_alarm_state` (client `cloudwatch`)
- IAM actions: `cloudwatch:SetAlarmState`

Request (`SetAlarmStateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | yes | length 1..255 | The name of the alarm. |
| `StateValue` | [StateValue](shapes-1.md#statevalue) | yes |  | The value of the state. |
| `StateReason` | string | yes | length 0..1023 | The reason that this alarm is set to this specific state, in text format. |
| `StateReasonData` | string | no | length 0..4000 | The reason that this alarm is set to this specific state, in JSON format.<br>For SNS or EC2 alarm actions, this is just informational. But for EC2 Auto Scaling or application Auto Scaling alarm actions, the Auto Scaling policy uses the information in this field to take the correct action. |

Response: none

Errors: [`InvalidFormatFault`](shapes-1.md#invalidformatfault), [`ResourceNotFound`](shapes-1.md#resourcenotfound)

### `StartMetricStreams`

- Starts the streaming of metrics for one or more of your metric streams.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.StartMetricStreams`
- CLI: `aws cloudwatch start-metric-streams`
- boto3: `start_metric_streams` (client `cloudwatch`)
- IAM actions: `cloudwatch:StartMetricStreams`

Request (`StartMetricStreamsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | yes |  | The array of the names of metric streams to start streaming.<br>This is an "all or nothing" operation. If you do not have permission to access all of the metric streams that you list here, then none of the streams that you list in the operation will start streaming. |

Response (`StartMetricStreamsOutput`):

(no members)

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `StartOTelEnrichment`

- Enables enrichment and PromQL access for CloudWatch vended metrics for [supported Amazon Web Services resources](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/UsingResourceTagsForTelemetry.html) in the account. Once enabled, metrics that contain a resource identifier dimension (for example, EC2 `CPUUtilization` with an `InstanceId` dimension) are enriched with resource ARN labels and, optionally, resource tag labels, and become queryable using PromQL.<br>To include resource tag labels, you must also enable resource tags on telemetry for the account. For more information, see [Enable resource tags on telemetry](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/EnableResourceTagsOnTelemetry.html). If `EnableTagEnrichment` is `false`, enrichment reads no resource tags, so it does not require resource tags on telemetry.<br>Optionally, `IncludeFilters` and `ExcludeFilters` limit enrichment to a subset of the account's metrics, and `EnableTagEnrichment` controls whether enriched metrics include resource tag labels. These settings are stored only when this operation starts enrichment. Calling `StartOTelEnrichment` for an account where enrichment is already running has no effect and does not modify the filters or the tag enrichment setting that are applied. To change them, use [UpdateOTelEnrichment](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_UpdateOTelEnrichment.html).
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.StartOTelEnrichment`
- CLI: `aws cloudwatch start-otel-enrichment`
- boto3: `start_otel_enrichment` (client `cloudwatch`)
- IAM actions: `cloudwatch:StartOTelEnrichment`

Request (`StartOTelEnrichmentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeFilters` | list<[OTelEnrichmentMetricSelector](shapes-1.md#otelenrichmentmetricselector)> | no | length 0..100 | The metric namespaces, and the metric names, to enrich. If this parameter is omitted, every namespace that Amazon CloudWatch supports for enrichment is in scope.<br>A maximum of 100 filters is allowed across `IncludeFilters` and `ExcludeFilters` combined. |
| `ExcludeFilters` | list<[OTelEnrichmentMetricSelector](shapes-1.md#otelenrichmentmetricselector)> | no | length 0..100 | The metric namespaces, and the metric names, to leave unenriched. If this parameter is omitted, nothing is excluded.<br>Amazon CloudWatch applies `ExcludeFilters` after `IncludeFilters`, so a metric that both parameters match is not enriched.<br>A maximum of 100 filters is allowed across `IncludeFilters` and `ExcludeFilters` combined. |
| `EnableTagEnrichment` | boolean | no |  | Specifies whether enriched metrics include resource tag labels. If `true`, enriched metrics include resource tag labels. If `false`, they include resource ARN labels but no resource tag labels. If you omit this parameter, the default is `true`.<br>When `EnableTagEnrichment` is `true`, enriched metrics that carry resource tag labels are charged at the OTel enrichment rate. For more information, see [Amazon CloudWatch Pricing](https://aws.amazon.com/cloudwatch/pricing/). |

Response (`StartOTelEnrichmentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IncludeFilters` | list<[OTelEnrichmentMetricSelector](shapes-1.md#otelenrichmentmetricselector)> | length 0..100 | The include filters that are stored for the account. |
| `ExcludeFilters` | list<[OTelEnrichmentMetricSelector](shapes-1.md#otelenrichmentmetricselector)> | length 0..100 | The exclude filters that are stored for the account. |
| `CreatedAt` | timestamp |  | The date and time that enrichment started for the account. |
| `UpdatedAt` | timestamp |  | The date and time that the enrichment configuration for the account was last stored. |
| `EnableTagEnrichment` | boolean |  | Specifies whether enriched metrics include resource tag labels for the account. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `StopMetricStreams`

- Stops the streaming of metrics for one or more of your metric streams.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.StopMetricStreams`
- CLI: `aws cloudwatch stop-metric-streams`
- boto3: `stop_metric_streams` (client `cloudwatch`)
- IAM actions: `cloudwatch:StopMetricStreams`

Request (`StopMetricStreamsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | yes |  | The array of the names of metric streams to stop streaming.<br>This is an "all or nothing" operation. If you do not have permission to access all of the metric streams that you list here, then none of the streams that you list in the operation will stop streaming. |

Response (`StopMetricStreamsOutput`):

(no members)

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception)

### `StopOTelEnrichment`

- Disables enrichment and PromQL access for CloudWatch vended metrics for [supported Amazon Web Services resources](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/UsingResourceTagsForTelemetry.html) in the account. After disabling, these metrics are no longer enriched with resource ARN and resource tag labels, and cannot be queried using PromQL.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.StopOTelEnrichment`
- CLI: `aws cloudwatch stop-otel-enrichment`
- boto3: `stop_otel_enrichment` (client `cloudwatch`)
- IAM actions: `cloudwatch:StopOTelEnrichment`

Request (`StopOTelEnrichmentInput`):

(no members)

Response (`StopOTelEnrichmentOutput`):

(no members)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified CloudWatch resource. Currently, the only CloudWatch resources that can be tagged are alarms, dashboards, metric streams and Contributor Insights rules.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can use the `TagResource` action with an alarm that already has tags. If you specify a new tag key for the alarm, this tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with the alarm, the new tag value that you specify replaces the previous value for that tag.<br>You can associate as many as 50 tags with a CloudWatch resource.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.TagResource`
- CLI: `aws cloudwatch tag-resource`
- boto3: `tag_resource` (client `cloudwatch`)
- IAM actions: `cloudwatch:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1024 | The ARN of the CloudWatch resource that you're adding tags to.<br>The ARN format of an alarm is `arn:aws:cloudwatch:Region:account-id:alarm:alarm-name`<br>The ARN format of a Contributor Insights rule is `arn:aws:cloudwatch:Region:account-id:insight-rule/insight-rule-name`<br>The ARN format of a dashboard is `arn:aws:cloudwatch::account-id:dashboard/dashboard-name`<br>The ARN format of a metric stream is `arn:aws:cloudwatch:Region:account-id:metric-stream/metric-stream-name`<br>For more information about ARN format, see [Resource Types Defined by Amazon CloudWatch](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazoncloudwatch.html#amazoncloudwatch-resources-for-iam-policies) in the Amazon Web Services General Reference. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The list of key-value pairs to associate with the alarm. |

Response (`TagResourceOutput`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes one or more tags from the specified resource. Currently, alarms, dashboards, metric streams and Contributor Insights rules support tagging.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.UntagResource`
- CLI: `aws cloudwatch untag-resource`
- boto3: `untag_resource` (client `cloudwatch`)
- IAM actions: `cloudwatch:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1024 | The ARN of the CloudWatch resource that you're removing tags from.<br>The ARN format of an alarm is `arn:aws:cloudwatch:Region:account-id:alarm:alarm-name`<br>The ARN format of a Contributor Insights rule is `arn:aws:cloudwatch:Region:account-id:insight-rule/insight-rule-name`<br>The ARN format of a dashboard is `arn:aws:cloudwatch::account-id:dashboard/dashboard-name`<br>The ARN format of a metric stream is `arn:aws:cloudwatch:Region:account-id:metric-stream/metric-stream-name`<br>For more information about ARN format, see [Resource Types Defined by Amazon CloudWatch](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazoncloudwatch.html#amazoncloudwatch-resources-for-iam-policies) in the Amazon Web Services General Reference. |
| `TagKeys` | list<string> | yes |  | The list of tag keys to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateOTelEnrichment`

- Replaces the filters that determine which CloudWatch vended metrics are enriched with resource ARN and resource tag labels for the account. Enrichment must already be running for the account. If it is not, this operation returns a `ResourceNotFoundException`. To start enrichment, use [StartOTelEnrichment](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_StartOTelEnrichment.html).<br>The filters in the request completely replace the stored filters; they are not merged with them. `IncludeFilters` and `ExcludeFilters` are replaced as a pair, so a request that specifies only `IncludeFilters` also clears the stored `ExcludeFilters`, and a request that specifies neither clears both.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.UpdateOTelEnrichment`
- CLI: `aws cloudwatch update-otel-enrichment`
- boto3: `update_otel_enrichment` (client `cloudwatch`)
- IAM actions: `cloudwatch:UpdateOTelEnrichment`

Request (`UpdateOTelEnrichmentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeFilters` | list<[OTelEnrichmentMetricSelector](shapes-1.md#otelenrichmentmetricselector)> | no | length 0..100 | The metric namespaces, and the metric names, to enrich. If this parameter is omitted, every namespace that Amazon CloudWatch supports for enrichment is in scope.<br>A maximum of 100 filters is allowed across `IncludeFilters` and `ExcludeFilters` combined. |
| `ExcludeFilters` | list<[OTelEnrichmentMetricSelector](shapes-1.md#otelenrichmentmetricselector)> | no | length 0..100 | The metric namespaces, and the metric names, to leave unenriched. If this parameter is omitted, nothing is excluded.<br>Amazon CloudWatch applies `ExcludeFilters` after `IncludeFilters`, so a metric that both parameters match is not enriched.<br>A maximum of 100 filters is allowed across `IncludeFilters` and `ExcludeFilters` combined. |
| `EnableTagEnrichment` | boolean | no |  | Specifies whether enriched metrics include resource tag labels. If `true`, enriched metrics include resource tag labels. If `false`, they include resource ARN labels but no resource tag labels. If you omit this parameter, the stored value is not changed. The operation also replaces the stored filters, so to change only this setting, specify the current `IncludeFilters` and `ExcludeFilters` in the same request.<br>When `EnableTagEnrichment` is `true`, enriched metrics that carry resource tag labels are charged at the OTel enrichment rate. For more information, see [Amazon CloudWatch Pricing](https://aws.amazon.com/cloudwatch/pricing/). |

Response (`UpdateOTelEnrichmentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IncludeFilters` | list<[OTelEnrichmentMetricSelector](shapes-1.md#otelenrichmentmetricselector)> | length 0..100 | The include filters that are stored for the account after the replacement. This parameter is omitted when the request cleared the include filters, which means that every supported namespace is in scope. |
| `ExcludeFilters` | list<[OTelEnrichmentMetricSelector](shapes-1.md#otelenrichmentmetricselector)> | length 0..100 | The exclude filters that are stored for the account after the replacement. This parameter is omitted when the request cleared the exclude filters, which means that nothing is excluded. |
| `CreatedAt` | timestamp |  | The date and time that enrichment started for the account. |
| `UpdatedAt` | timestamp |  | The date and time that the enrichment configuration for the account was last stored. |
| `EnableTagEnrichment` | boolean |  | Specifies whether enriched metrics include resource tag labels for the account after the update. If the request omits `EnableTagEnrichment`, this is the value that was already stored. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch/service/2010-08-01/cloudwatch-2010-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `DeleteAnomalyDetector`: `Namespace` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector."); `MetricName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector."); `Dimensions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector."); `Stat` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector.").
- Deprecated: input members of the operation `PutAnomalyDetector`: `Namespace` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector."); `MetricName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector."); `Dimensions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector."); `Stat` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below). "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `ListTagsForResource`: the entry lists `cloudwatch:ListTagsForResource`, `oam:ListTagsForResource`; the actions table links `oam:ListTagsForResource` to https://docs.aws.amazon.com/OAM/latest/APIReference/API_ListTagsForResource.html, so that action is not shown; kept: `cloudwatch:ListTagsForResource` | `TagResource`: the entry lists `cloudwatch:TagResource`, `oam:TagResource`; the actions table links `oam:TagResource` to https://docs.aws.amazon.com/OAM/latest/APIReference/API_TagResource.html, so that action is not shown; kept: `cloudwatch:TagResource` | `UntagResource`: the entry lists `cloudwatch:UntagResource`, `oam:UntagResource`; the actions table links `oam:UntagResource` to https://docs.aws.amazon.com/OAM/latest/APIReference/API_UntagResource.html, so that action is not shown; kept: `cloudwatch:UntagResource`.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudwatch/2010-08-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
