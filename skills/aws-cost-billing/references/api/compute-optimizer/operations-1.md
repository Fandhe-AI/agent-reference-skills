---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json
---

# AWS Compute Optimizer operations (compute-optimizer)

## Signature / Usage

Operations of `compute-optimizer` (sdkId `Compute Optimizer`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteRecommendationPreferences`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: ComputeOptimizerService.DeleteRecommendationPreferences
```

## Options / Props

### `DeleteRecommendationPreferences`

- Deletes a recommendation preference, such as enhanced infrastructure metrics.<br>For more information, see [Activating enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.DeleteRecommendationPreferences`
- CLI: `aws compute-optimizer delete-recommendation-preferences`
- boto3: `delete_recommendation_preferences` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:DeleteRecommendationPreferences`

Request (`DeleteRecommendationPreferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | yes |  | The target resource type of the recommendation preference to delete.<br>The `Ec2Instance` option encompasses standalone instances and instances that are part of Auto Scaling groups. The `AutoScalingGroup` option encompasses only instances that are part of an Auto Scaling group. |
| `scope` | [Scope](shapes-2.md#scope) | no |  | An object that describes the scope of the recommendation preference to delete.<br>You can delete recommendation preferences that are created at the organization level (for management accounts of an organization only), account level, and resource level. For more information, see [Activating enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide. |
| `recommendationPreferenceNames` | list<[RecommendationPreferenceName](shapes-2.md#recommendationpreferencename)> | yes |  | The name of the recommendation preference to delete. |

Response (`DeleteRecommendationPreferencesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `DescribeRecommendationExportJobs`

- Describes recommendation export jobs created in the last seven days.<br>Use the ExportAutoScalingGroupRecommendations or ExportEC2InstanceRecommendations actions to request an export of your recommendations. Then use the DescribeRecommendationExportJobs action to view your export jobs.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.DescribeRecommendationExportJobs`
- CLI: `aws compute-optimizer describe-recommendation-export-jobs`
- boto3: `describe_recommendation_export_jobs` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:DescribeRecommendationExportJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `recommendationExportJobs`, pageSize `maxResults`

Request (`DescribeRecommendationExportJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobIds` | list<string> | no |  | The identification numbers of the export jobs to return.<br>An export job ID is returned when you create an export using the ExportAutoScalingGroupRecommendations or ExportEC2InstanceRecommendations actions.<br>All export jobs created in the last seven days are returned if this parameter is omitted. |
| `filters` | list<[JobFilter](shapes-1.md#jobfilter)> | no |  | An array of objects to specify a filter that returns a more specific list of export jobs. |
| `nextToken` | string | no |  | The token to advance to the next page of export jobs. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of export jobs to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |

Response (`DescribeRecommendationExportJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommendationExportJobs` | list<[RecommendationExportJob](shapes-2.md#recommendationexportjob)> |  | An array of objects that describe recommendation export jobs. |
| `nextToken` | string |  | The token to use to advance to the next page of export jobs.<br>This value is null when there are no more pages of export jobs to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ExportAutoScalingGroupRecommendations`

- Exports optimization recommendations for Auto Scaling groups.<br>Recommendations are exported in a comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see [Exporting Recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html) in the Compute Optimizer User Guide.<br>You can have only one Auto Scaling group export job in progress per Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.ExportAutoScalingGroupRecommendations`
- CLI: `aws compute-optimizer export-auto-scaling-group-recommendations`
- boto3: `export_auto_scaling_group_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:ExportAutoScalingGroupRecommendations`, `compute-optimizer:GetAutoScalingGroupRecommendations`, `autoscaling:DescribeAutoScalingGroups`

Request (`ExportAutoScalingGroupRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no |  | The IDs of the Amazon Web Services accounts for which to export Auto Scaling group recommendations.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to export recommendations.<br>This parameter cannot be specified together with the include member accounts parameter. The parameters are mutually exclusive.<br>Recommendations for member accounts are not included in the export if this parameter, or the include member accounts parameter, is omitted.<br>You can specify multiple account IDs per request. |
| `filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of objects to specify a filter that exports a more specific set of Auto Scaling group recommendations. |
| `fieldsToExport` | list<[ExportableAutoScalingGroupField](shapes-1.md#exportableautoscalinggroupfield)> | no |  | The recommendations data to include in the export file. For more information about the fields that can be exported, see [Exported files](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html#exported-files) in the Compute Optimizer User Guide. |
| `s3DestinationConfig` | [S3DestinationConfig](shapes-2.md#s3destinationconfig) | yes |  | An object to specify the destination Amazon Simple Storage Service (Amazon S3) bucket name and key prefix for the export job.<br>You must create the destination Amazon S3 bucket for your recommendations export before you create the export job. Compute Optimizer does not create the S3 bucket for you. After you create the S3 bucket, ensure that it has the required permissions policy to allow Compute Optimizer to write the export file to it. If you plan to specify an object prefix when you create the export job, you must include the object prefix in the policy that you add to the S3 bucket. For more information, see [Amazon S3 Bucket Policy for Compute Optimizer](https://docs.aws.amazon.com/compute-optimizer/latest/ug/create-s3-bucket-policy-for-compute-optimizer.html) in the Compute Optimizer User Guide. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no |  | The format of the export file.<br>The only export file format currently supported is `Csv`. |
| `includeMemberAccounts` | boolean | no | model default `false` | Indicates whether to include recommendations for resources in all member accounts of the organization if your account is the management account of an organization.<br>The member accounts must also be opted in to Compute Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more information, see [Compute Optimizer and Amazon Web Services Organizations trusted access](https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html#trusted-service-access) in the Compute Optimizer User Guide.<br>Recommendations for member accounts of the organization are not included in the export file if this parameter is omitted.<br>This parameter cannot be specified together with the account IDs parameter. The parameters are mutually exclusive.<br>Recommendations for member accounts are not included in the export if this parameter, or the account IDs parameter, is omitted. |
| `recommendationPreferences` | [RecommendationPreferences](shapes-2.md#recommendationpreferences) | no |  | An object to specify the preferences for the Auto Scaling group recommendations to export. |

Response (`ExportAutoScalingGroupRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobId` | string |  | The identification number of the export job.<br>Use the DescribeRecommendationExportJobs action, and specify the job ID to view the status of an export job. |
| `s3Destination` | [S3Destination](shapes-2.md#s3destination) |  | An object that describes the destination Amazon S3 bucket of a recommendations export file. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ExportEBSVolumeRecommendations`

- Exports optimization recommendations for Amazon EBS volumes.<br>Recommendations are exported in a comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see [Exporting Recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html) in the Compute Optimizer User Guide.<br>You can have only one Amazon EBS volume export job in progress per Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.ExportEBSVolumeRecommendations`
- CLI: `aws compute-optimizer export-ebs-volume-recommendations`
- boto3: `export_ebs_volume_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:ExportEBSVolumeRecommendations`, `compute-optimizer:GetEBSVolumeRecommendations`, `ec2:DescribeVolumes`

Request (`ExportEBSVolumeRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no |  | The IDs of the Amazon Web Services accounts for which to export Amazon EBS volume recommendations.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to export recommendations.<br>This parameter cannot be specified together with the include member accounts parameter. The parameters are mutually exclusive.<br>Recommendations for member accounts are not included in the export if this parameter, or the include member accounts parameter, is omitted.<br>You can specify multiple account IDs per request. |
| `filters` | list<[EBSFilter](shapes-1.md#ebsfilter)> | no |  | An array of objects to specify a filter that exports a more specific set of Amazon EBS volume recommendations. |
| `fieldsToExport` | list<[ExportableVolumeField](shapes-1.md#exportablevolumefield)> | no |  | The recommendations data to include in the export file. For more information about the fields that can be exported, see [Exported files](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html#exported-files) in the Compute Optimizer User Guide. |
| `s3DestinationConfig` | [S3DestinationConfig](shapes-2.md#s3destinationconfig) | yes |  |  |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no |  | The format of the export file.<br>The only export file format currently supported is `Csv`. |
| `includeMemberAccounts` | boolean | no | model default `false` | Indicates whether to include recommendations for resources in all member accounts of the organization if your account is the management account of an organization.<br>The member accounts must also be opted in to Compute Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more information, see [Compute Optimizer and Amazon Web Services Organizations trusted access](https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html#trusted-service-access) in the Compute Optimizer User Guide.<br>Recommendations for member accounts of the organization are not included in the export file if this parameter is omitted.<br>This parameter cannot be specified together with the account IDs parameter. The parameters are mutually exclusive.<br>Recommendations for member accounts are not included in the export if this parameter, or the account IDs parameter, is omitted. |

Response (`ExportEBSVolumeRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobId` | string |  | The identification number of the export job.<br>Use the DescribeRecommendationExportJobs action, and specify the job ID to view the status of an export job. |
| `s3Destination` | [S3Destination](shapes-2.md#s3destination) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ExportEC2InstanceRecommendations`

- Exports optimization recommendations for Amazon EC2 instances.<br>Recommendations are exported in a comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see [Exporting Recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html) in the Compute Optimizer User Guide.<br>You can have only one Amazon EC2 instance export job in progress per Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.ExportEC2InstanceRecommendations`
- CLI: `aws compute-optimizer export-ec2-instance-recommendations`
- boto3: `export_ec2_instance_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:ExportEC2InstanceRecommendations`, `compute-optimizer:GetEC2InstanceRecommendations`, `ec2:DescribeInstances`

Request (`ExportEC2InstanceRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no |  | The IDs of the Amazon Web Services accounts for which to export instance recommendations.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to export recommendations.<br>This parameter cannot be specified together with the include member accounts parameter. The parameters are mutually exclusive.<br>Recommendations for member accounts are not included in the export if this parameter, or the include member accounts parameter, is omitted.<br>You can specify multiple account IDs per request. |
| `filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of objects to specify a filter that exports a more specific set of instance recommendations. |
| `fieldsToExport` | list<[ExportableInstanceField](shapes-1.md#exportableinstancefield)> | no |  | The recommendations data to include in the export file. For more information about the fields that can be exported, see [Exported files](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html#exported-files) in the Compute Optimizer User Guide. |
| `s3DestinationConfig` | [S3DestinationConfig](shapes-2.md#s3destinationconfig) | yes |  | An object to specify the destination Amazon Simple Storage Service (Amazon S3) bucket name and key prefix for the export job.<br>You must create the destination Amazon S3 bucket for your recommendations export before you create the export job. Compute Optimizer does not create the S3 bucket for you. After you create the S3 bucket, ensure that it has the required permissions policy to allow Compute Optimizer to write the export file to it. If you plan to specify an object prefix when you create the export job, you must include the object prefix in the policy that you add to the S3 bucket. For more information, see [Amazon S3 Bucket Policy for Compute Optimizer](https://docs.aws.amazon.com/compute-optimizer/latest/ug/create-s3-bucket-policy-for-compute-optimizer.html) in the Compute Optimizer User Guide. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no |  | The format of the export file.<br>The only export file format currently supported is `Csv`. |
| `includeMemberAccounts` | boolean | no | model default `false` | Indicates whether to include recommendations for resources in all member accounts of the organization if your account is the management account of an organization.<br>The member accounts must also be opted in to Compute Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more information, see [Compute Optimizer and Amazon Web Services Organizations trusted access](https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html#trusted-service-access) in the Compute Optimizer User Guide.<br>Recommendations for member accounts of the organization are not included in the export file if this parameter is omitted.<br>Recommendations for member accounts are not included in the export if this parameter, or the account IDs parameter, is omitted. |
| `recommendationPreferences` | [RecommendationPreferences](shapes-2.md#recommendationpreferences) | no |  | An object to specify the preferences for the Amazon EC2 instance recommendations to export. |

Response (`ExportEC2InstanceRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobId` | string |  | The identification number of the export job.<br>Use the DescribeRecommendationExportJobs action, and specify the job ID to view the status of an export job. |
| `s3Destination` | [S3Destination](shapes-2.md#s3destination) |  | An object that describes the destination Amazon S3 bucket of a recommendations export file. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ExportECSServiceRecommendations`

- Exports optimization recommendations for Amazon ECS services on Fargate.<br>Recommendations are exported in a CSV file, and its metadata in a JSON file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see [Exporting Recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html) in the Compute Optimizer User Guide.<br>You can only have one Amazon ECS service export job in progress per Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.ExportECSServiceRecommendations`
- CLI: `aws compute-optimizer export-ecs-service-recommendations`
- boto3: `export_ecs_service_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:ExportECSServiceRecommendations`, `compute-optimizer:GetECSServiceRecommendations`, `ecs:ListClusters`, `ecs:ListServices`

Request (`ExportECSServiceRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no |  | The Amazon Web Services account IDs for the export Amazon ECS service recommendations.<br>If your account is the management account or the delegated administrator of an organization, use this parameter to specify the member account you want to export recommendations to.<br>This parameter can't be specified together with the include member accounts parameter. The parameters are mutually exclusive.<br>If this parameter or the include member accounts parameter is omitted, the recommendations for member accounts aren't included in the export.<br>You can specify multiple account IDs per request. |
| `filters` | list<[ECSServiceRecommendationFilter](shapes-1.md#ecsservicerecommendationfilter)> | no |  | An array of objects to specify a filter that exports a more specific set of Amazon ECS service recommendations. |
| `fieldsToExport` | list<[ExportableECSServiceField](shapes-1.md#exportableecsservicefield)> | no |  | The recommendations data to include in the export file. For more information about the fields that can be exported, see [Exported files](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html#exported-files) in the Compute Optimizer User Guide. |
| `s3DestinationConfig` | [S3DestinationConfig](shapes-2.md#s3destinationconfig) | yes |  |  |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no |  | The format of the export file.<br>The CSV file is the only export file format currently supported. |
| `includeMemberAccounts` | boolean | no | model default `false` | If your account is the management account or the delegated administrator of an organization, this parameter indicates whether to include recommendations for resources in all member accounts of the organization.<br>The member accounts must also be opted in to Compute Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more information, see [Compute Optimizer and Amazon Web Services Organizations trusted access](https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html#trusted-service-access) in the Compute Optimizer User Guide.<br>If this parameter is omitted, recommendations for member accounts of the organization aren't included in the export file.<br>If this parameter or the account ID parameter is omitted, recommendations for member accounts aren't included in the export. |

Response (`ExportECSServiceRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobId` | string |  | The identification number of the export job.<br>To view the status of an export job, use the DescribeRecommendationExportJobs action and specify the job ID. |
| `s3Destination` | [S3Destination](shapes-2.md#s3destination) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ExportIdleRecommendations`

- Export optimization recommendations for your idle resources.<br>Recommendations are exported in a comma-separated values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see [Exporting Recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html) in the Compute Optimizer User Guide.<br>You can have only one idle resource export job in progress per Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.ExportIdleRecommendations`
- CLI: `aws compute-optimizer export-idle-recommendations`
- boto3: `export_idle_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:ExportIdleRecommendations`, `compute-optimizer:GetIdleRecommendations`

Request (`ExportIdleRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no |  | The Amazon Web Services account IDs for the export idle resource recommendations.<br>If your account is the management account or the delegated administrator of an organization, use this parameter to specify the member account you want to export recommendations to.<br>This parameter can't be specified together with the include member accounts parameter. The parameters are mutually exclusive.<br>If this parameter or the include member accounts parameter is omitted, the recommendations for member accounts aren't included in the export.<br>You can specify multiple account IDs per request. |
| `filters` | list<[IdleRecommendationFilter](shapes-1.md#idlerecommendationfilter)> | no |  | An array of objects to specify a filter that exports a more specific set of idle resource recommendations. |
| `fieldsToExport` | list<[ExportableIdleField](shapes-1.md#exportableidlefield)> | no |  | The recommendations data to include in the export file. For more information about the fields that can be exported, see [Exported files](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html#exported-files) in the Compute Optimizer User Guide. |
| `s3DestinationConfig` | [S3DestinationConfig](shapes-2.md#s3destinationconfig) | yes |  |  |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no |  | The format of the export file. The CSV file is the only export file format currently supported. |
| `includeMemberAccounts` | boolean | no | model default `false` | If your account is the management account or the delegated administrator of an organization, this parameter indicates whether to include recommendations for resources in all member accounts of the organization.<br>The member accounts must also be opted in to Compute Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more information, see [Compute Optimizer and Amazon Web Services Organizations trusted access](https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html#trusted-service-access) in the Compute Optimizer User Guide.<br>If this parameter is omitted, recommendations for member accounts of the organization aren't included in the export file.<br>If this parameter or the account ID parameter is omitted, recommendations for member accounts aren't included in the export. |

Response (`ExportIdleRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobId` | string |  | The identification number of the export job.<br>To view the status of an export job, use the DescribeRecommendationExportJobs action and specify the job ID. |
| `s3Destination` | [S3Destination](shapes-2.md#s3destination) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ExportLambdaFunctionRecommendations`

- Exports optimization recommendations for Lambda functions.<br>Recommendations are exported in a comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see [Exporting Recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html) in the Compute Optimizer User Guide.<br>You can have only one Lambda function export job in progress per Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.ExportLambdaFunctionRecommendations`
- CLI: `aws compute-optimizer export-lambda-function-recommendations`
- boto3: `export_lambda_function_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:ExportLambdaFunctionRecommendations`, `compute-optimizer:GetLambdaFunctionRecommendations`, `lambda:ListFunctions`, `lambda:ListProvisionedConcurrencyConfigs`

Request (`ExportLambdaFunctionRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no |  | The IDs of the Amazon Web Services accounts for which to export Lambda function recommendations.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to export recommendations.<br>This parameter cannot be specified together with the include member accounts parameter. The parameters are mutually exclusive.<br>Recommendations for member accounts are not included in the export if this parameter, or the include member accounts parameter, is omitted.<br>You can specify multiple account IDs per request. |
| `filters` | list<[LambdaFunctionRecommendationFilter](shapes-1.md#lambdafunctionrecommendationfilter)> | no |  | An array of objects to specify a filter that exports a more specific set of Lambda function recommendations. |
| `fieldsToExport` | list<[ExportableLambdaFunctionField](shapes-1.md#exportablelambdafunctionfield)> | no |  | The recommendations data to include in the export file. For more information about the fields that can be exported, see [Exported files](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html#exported-files) in the Compute Optimizer User Guide. |
| `s3DestinationConfig` | [S3DestinationConfig](shapes-2.md#s3destinationconfig) | yes |  |  |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no |  | The format of the export file.<br>The only export file format currently supported is `Csv`. |
| `includeMemberAccounts` | boolean | no | model default `false` | Indicates whether to include recommendations for resources in all member accounts of the organization if your account is the management account of an organization.<br>The member accounts must also be opted in to Compute Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more information, see [Compute Optimizer and Amazon Web Services Organizations trusted access](https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html#trusted-service-access) in the Compute Optimizer User Guide.<br>Recommendations for member accounts of the organization are not included in the export file if this parameter is omitted.<br>This parameter cannot be specified together with the account IDs parameter. The parameters are mutually exclusive.<br>Recommendations for member accounts are not included in the export if this parameter, or the account IDs parameter, is omitted. |

Response (`ExportLambdaFunctionRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobId` | string |  | The identification number of the export job.<br>Use the DescribeRecommendationExportJobs action, and specify the job ID to view the status of an export job. |
| `s3Destination` | [S3Destination](shapes-2.md#s3destination) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ExportLicenseRecommendations`

- Export optimization recommendations for your licenses.<br>Recommendations are exported in a comma-separated values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see [Exporting Recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html) in the Compute Optimizer User Guide.<br>You can have only one license export job in progress per Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.ExportLicenseRecommendations`
- CLI: `aws compute-optimizer export-license-recommendations`
- boto3: `export_license_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:ExportLicenseRecommendations`, `compute-optimizer:GetLicenseRecommendations`, `ec2:DescribeInstances`

Request (`ExportLicenseRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no |  | The IDs of the Amazon Web Services accounts for which to export license recommendations.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to export recommendations.<br>This parameter can't be specified together with the include member accounts parameter. The parameters are mutually exclusive.<br>If this parameter is omitted, recommendations for member accounts aren't included in the export.<br>You can specify multiple account IDs per request. |
| `filters` | list<[LicenseRecommendationFilter](shapes-2.md#licenserecommendationfilter)> | no |  | An array of objects to specify a filter that exports a more specific set of license recommendations. |
| `fieldsToExport` | list<[ExportableLicenseField](shapes-1.md#exportablelicensefield)> | no |  | The recommendations data to include in the export file. For more information about the fields that can be exported, see [Exported files](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html#exported-files) in the Compute Optimizer User Guide. |
| `s3DestinationConfig` | [S3DestinationConfig](shapes-2.md#s3destinationconfig) | yes |  |  |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no |  | The format of the export file.<br>A CSV file is the only export format currently supported. |
| `includeMemberAccounts` | boolean | no | model default `false` | Indicates whether to include recommendations for resources in all member accounts of the organization if your account is the management account of an organization.<br>The member accounts must also be opted in to Compute Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more information, see [Compute Optimizer and Amazon Web Services Organizations trusted access](https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html#trusted-service-access) in the Compute Optimizer User Guide.<br>If this parameter is omitted, recommendations for member accounts of the organization aren't included in the export file .<br>This parameter cannot be specified together with the account IDs parameter. The parameters are mutually exclusive. |

Response (`ExportLicenseRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobId` | string |  | The identification number of the export job.<br>To view the status of an export job, use the DescribeRecommendationExportJobs action and specify the job ID. |
| `s3Destination` | [S3Destination](shapes-2.md#s3destination) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ExportRDSDatabaseRecommendations`

- Export optimization recommendations for your Amazon Aurora and Amazon Relational Database Service (Amazon RDS) databases.<br>Recommendations are exported in a comma-separated values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see [Exporting Recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html) in the Compute Optimizer User Guide.<br>You can have only one Amazon Aurora or RDS export job in progress per Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.ExportRDSDatabaseRecommendations`
- CLI: `aws compute-optimizer export-rds-database-recommendations`
- boto3: `export_rds_database_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:ExportRDSDatabaseRecommendations`, `compute-optimizer:GetRDSDatabaseRecommendations`, `rds:DescribeDBClusters`, `rds:DescribeDBInstances`

Request (`ExportRDSDatabaseRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no |  | The Amazon Web Services account IDs for the export Amazon Aurora and RDS database recommendations.<br>If your account is the management account or the delegated administrator of an organization, use this parameter to specify the member account you want to export recommendations to.<br>This parameter can't be specified together with the include member accounts parameter. The parameters are mutually exclusive.<br>If this parameter or the include member accounts parameter is omitted, the recommendations for member accounts aren't included in the export.<br>You can specify multiple account IDs per request. |
| `filters` | list<[RDSDBRecommendationFilter](shapes-2.md#rdsdbrecommendationfilter)> | no |  | An array of objects to specify a filter that exports a more specific set of Amazon Aurora and RDS recommendations. |
| `fieldsToExport` | list<[ExportableRDSDBField](shapes-1.md#exportablerdsdbfield)> | no |  | The recommendations data to include in the export file. For more information about the fields that can be exported, see [Exported files](https://docs.aws.amazon.com/compute-optimizer/latest/ug/exporting-recommendations.html#exported-files) in the Compute Optimizer User Guide. |
| `s3DestinationConfig` | [S3DestinationConfig](shapes-2.md#s3destinationconfig) | yes |  |  |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | no |  | The format of the export file.<br>The CSV file is the only export file format currently supported. |
| `includeMemberAccounts` | boolean | no | model default `false` | If your account is the management account or the delegated administrator of an organization, this parameter indicates whether to include recommendations for resources in all member accounts of the organization.<br>The member accounts must also be opted in to Compute Optimizer, and trusted access for Compute Optimizer must be enabled in the organization account. For more information, see [Compute Optimizer and Amazon Web Services Organizations trusted access](https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html#trusted-service-access) in the Compute Optimizer User Guide.<br>If this parameter is omitted, recommendations for member accounts of the organization aren't included in the export file.<br>If this parameter or the account ID parameter is omitted, recommendations for member accounts aren't included in the export. |
| `recommendationPreferences` | [RecommendationPreferences](shapes-2.md#recommendationpreferences) | no |  |  |

Response (`ExportRDSDatabaseRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobId` | string |  | The identification number of the export job.<br>To view the status of an export job, use the DescribeRecommendationExportJobs action and specify the job ID. |
| `s3Destination` | [S3Destination](shapes-2.md#s3destination) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetAutoScalingGroupRecommendations`

- Returns Auto Scaling group recommendations.<br>Compute Optimizer generates recommendations for Amazon EC2 Auto Scaling groups that meet a specific set of requirements. For more information, see the [Supported resources and requirements](https://docs.aws.amazon.com/compute-optimizer/latest/ug/requirements.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetAutoScalingGroupRecommendations`
- CLI: `aws compute-optimizer get-auto-scaling-group-recommendations`
- boto3: `get_auto_scaling_group_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetAutoScalingGroupRecommendations`, `autoscaling:DescribeAutoScalingGroups`

Request (`GetAutoScalingGroupRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no |  | The ID of the Amazon Web Services account for which to return Auto Scaling group recommendations.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to return Auto Scaling group recommendations.<br>Only one account ID can be specified per request. |
| `autoScalingGroupArns` | list<string> | no |  | The Amazon Resource Name (ARN) of the Auto Scaling groups for which to return recommendations. |
| `nextToken` | string | no |  | The token to advance to the next page of Auto Scaling group recommendations. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of Auto Scaling group recommendations to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |
| `filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of objects to specify a filter that returns a more specific list of Auto Scaling group recommendations. |
| `recommendationPreferences` | [RecommendationPreferences](shapes-2.md#recommendationpreferences) | no |  | An object to specify the preferences for the Auto Scaling group recommendations to return in the response. |

Response (`GetAutoScalingGroupRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to use to advance to the next page of Auto Scaling group recommendations.<br>This value is null when there are no more pages of Auto Scaling group recommendations to return. |
| `autoScalingGroupRecommendations` | list<[AutoScalingGroupRecommendation](shapes-2.md#autoscalinggrouprecommendation)> |  | An array of objects that describe Auto Scaling group recommendations. |
| `errors` | list<[GetRecommendationError](shapes-1.md#getrecommendationerror)> |  | An array of objects that describe errors of the request.<br>For example, an error is returned if you request recommendations for an unsupported Auto Scaling group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetEBSVolumeRecommendations`

- Returns Amazon Elastic Block Store (Amazon EBS) volume recommendations.<br>Compute Optimizer generates recommendations for Amazon EBS volumes that meet a specific set of requirements. For more information, see the [Supported resources and requirements](https://docs.aws.amazon.com/compute-optimizer/latest/ug/requirements.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetEBSVolumeRecommendations`
- CLI: `aws compute-optimizer get-ebs-volume-recommendations`
- boto3: `get_ebs_volume_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetEBSVolumeRecommendations`, `ec2:DescribeVolumes`

Request (`GetEBSVolumeRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `volumeArns` | list<string> | no |  | The Amazon Resource Name (ARN) of the volumes for which to return recommendations. |
| `nextToken` | string | no |  | The token to advance to the next page of volume recommendations. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of volume recommendations to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |
| `filters` | list<[EBSFilter](shapes-1.md#ebsfilter)> | no |  | An array of objects to specify a filter that returns a more specific list of volume recommendations. |
| `accountIds` | list<string> | no |  | The ID of the Amazon Web Services account for which to return volume recommendations.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to return volume recommendations.<br>Only one account ID can be specified per request. |

Response (`GetEBSVolumeRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to use to advance to the next page of volume recommendations.<br>This value is null when there are no more pages of volume recommendations to return. |
| `volumeRecommendations` | list<[VolumeRecommendation](shapes-2.md#volumerecommendation)> |  | An array of objects that describe volume recommendations. |
| `errors` | list<[GetRecommendationError](shapes-1.md#getrecommendationerror)> |  | An array of objects that describe errors of the request.<br>For example, an error is returned if you request recommendations for an unsupported volume. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetEC2InstanceRecommendations`

- Returns Amazon EC2 instance recommendations.<br>Compute Optimizer generates recommendations for Amazon Elastic Compute Cloud (Amazon EC2) instances that meet a specific set of requirements. For more information, see the [Supported resources and requirements](https://docs.aws.amazon.com/compute-optimizer/latest/ug/requirements.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetEC2InstanceRecommendations`
- CLI: `aws compute-optimizer get-ec2-instance-recommendations`
- boto3: `get_ec2_instance_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetEC2InstanceRecommendations`, `ec2:DescribeInstances`

Request (`GetEC2InstanceRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceArns` | list<string> | no |  | The Amazon Resource Name (ARN) of the instances for which to return recommendations. |
| `nextToken` | string | no |  | The token to advance to the next page of instance recommendations. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of instance recommendations to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |
| `filters` | list<[Filter](shapes-1.md#filter)> | no |  | An array of objects to specify a filter that returns a more specific list of instance recommendations. |
| `accountIds` | list<string> | no |  | The ID of the Amazon Web Services account for which to return instance recommendations.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to return instance recommendations.<br>Only one account ID can be specified per request. |
| `recommendationPreferences` | [RecommendationPreferences](shapes-2.md#recommendationpreferences) | no |  | An object to specify the preferences for the Amazon EC2 instance recommendations to return in the response. |

Response (`GetEC2InstanceRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to use to advance to the next page of instance recommendations.<br>This value is null when there are no more pages of instance recommendations to return. |
| `instanceRecommendations` | list<[InstanceRecommendation](shapes-2.md#instancerecommendation)> |  | An array of objects that describe instance recommendations. |
| `errors` | list<[GetRecommendationError](shapes-1.md#getrecommendationerror)> |  | An array of objects that describe errors of the request.<br>For example, an error is returned if you request recommendations for an instance of an unsupported instance family. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetEC2RecommendationProjectedMetrics`

- Returns the projected utilization metrics of Amazon EC2 instance recommendations.<br>Note:<br>The `Cpu` and `Memory` metrics are the only projected utilization metrics returned when you run this action. Additionally, the `Memory` metric is returned only for resources that have the unified CloudWatch agent installed on them. For more information, see [Enabling Memory Utilization with the CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#cw-agent).
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetEC2RecommendationProjectedMetrics`
- CLI: `aws compute-optimizer get-ec2-recommendation-projected-metrics`
- boto3: `get_ec2_recommendation_projected_metrics` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetEC2RecommendationProjectedMetrics`, `ec2:DescribeInstances`

Request (`GetEC2RecommendationProjectedMetricsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the instances for which to return recommendation projected metrics. |
| `stat` | [MetricStatistic](shapes-2.md#metricstatistic) | yes |  | The statistic of the projected metrics. |
| `period` | integer | yes | model default `0` | The granularity, in seconds, of the projected metrics data points. |
| `startTime` | timestamp | yes |  | The timestamp of the first projected metrics data point to return. |
| `endTime` | timestamp | yes |  | The timestamp of the last projected metrics data point to return. |
| `recommendationPreferences` | [RecommendationPreferences](shapes-2.md#recommendationpreferences) | no |  | An object to specify the preferences for the Amazon EC2 recommendation projected metrics to return in the response. |

Response (`GetEC2RecommendationProjectedMetricsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommendedOptionProjectedMetrics` | list<[RecommendedOptionProjectedMetric](shapes-2.md#recommendedoptionprojectedmetric)> |  | An array of objects that describes projected metrics. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetECSServiceRecommendationProjectedMetrics`

- Returns the projected metrics of Amazon ECS service recommendations.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetECSServiceRecommendationProjectedMetrics`
- CLI: `aws compute-optimizer get-ecs-service-recommendation-projected-metrics`
- boto3: `get_ecs_service_recommendation_projected_metrics` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetECSServiceRecommendationProjectedMetrics`

Request (`GetECSServiceRecommendationProjectedMetricsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | yes |  | The ARN that identifies the Amazon ECS service.<br>The following is the format of the ARN:<br>`arn:aws:ecs:region:aws_account_id:service/cluster-name/service-name` |
| `stat` | [MetricStatistic](shapes-2.md#metricstatistic) | yes |  | The statistic of the projected metrics. |
| `period` | integer | yes | model default `0` | The granularity, in seconds, of the projected metrics data points. |
| `startTime` | timestamp | yes |  | The timestamp of the first projected metrics data point to return. |
| `endTime` | timestamp | yes |  | The timestamp of the last projected metrics data point to return. |

Response (`GetECSServiceRecommendationProjectedMetricsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommendedOptionProjectedMetrics` | list<[ECSServiceRecommendedOptionProjectedMetric](shapes-1.md#ecsservicerecommendedoptionprojectedmetric)> |  | An array of objects that describes the projected metrics. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetECSServiceRecommendations`

- Returns Amazon ECS service recommendations.<br>Compute Optimizer generates recommendations for Amazon ECS services on Fargate that meet a specific set of requirements. For more information, see the [Supported resources and requirements](https://docs.aws.amazon.com/compute-optimizer/latest/ug/requirements.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetECSServiceRecommendations`
- CLI: `aws compute-optimizer get-ecs-service-recommendations`
- boto3: `get_ecs_service_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetECSServiceRecommendations`, `ecs:ListClusters`, `ecs:ListServices`

Request (`GetECSServiceRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArns` | list<string> | no |  | The ARN that identifies the Amazon ECS service.<br>The following is the format of the ARN:<br>`arn:aws:ecs:region:aws_account_id:service/cluster-name/service-name` |
| `nextToken` | string | no |  | The token to advance to the next page of Amazon ECS service recommendations. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of Amazon ECS service recommendations to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |
| `filters` | list<[ECSServiceRecommendationFilter](shapes-1.md#ecsservicerecommendationfilter)> | no |  | An array of objects to specify a filter that returns a more specific list of Amazon ECS service recommendations. |
| `accountIds` | list<string> | no |  | Return the Amazon ECS service recommendations to the specified Amazon Web Services account IDs.<br>If your account is the management account or the delegated administrator of an organization, use this parameter to return the Amazon ECS service recommendations to specific member accounts.<br>You can only specify one account ID per request. |

Response (`GetECSServiceRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to advance to the next page of Amazon ECS service recommendations. |
| `ecsServiceRecommendations` | list<[ECSServiceRecommendation](shapes-2.md#ecsservicerecommendation)> |  | An array of objects that describe the Amazon ECS service recommendations. |
| `errors` | list<[GetRecommendationError](shapes-1.md#getrecommendationerror)> |  | An array of objects that describe errors of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetEffectiveRecommendationPreferences`

- Returns the recommendation preferences that are in effect for a given resource, such as enhanced infrastructure metrics. Considers all applicable preferences that you might have set at the resource, account, and organization level.<br>When you create a recommendation preference, you can set its status to `Active` or `Inactive`. Use this action to view the recommendation preferences that are in effect, or `Active`.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetEffectiveRecommendationPreferences`
- CLI: `aws compute-optimizer get-effective-recommendation-preferences`
- boto3: `get_effective_recommendation_preferences` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetEffectiveRecommendationPreferences`, `autoscaling:DescribeAutoScalingGroups`, `autoscaling:DescribeAutoScalingInstances`, `ec2:DescribeInstances`

Request (`GetEffectiveRecommendationPreferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource for which to confirm effective recommendation preferences. Only EC2 instance and Auto Scaling group ARNs are currently supported. |

Response (`GetEffectiveRecommendationPreferencesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `enhancedInfrastructureMetrics` | [EnhancedInfrastructureMetrics](shapes-1.md#enhancedinfrastructuremetrics) |  | The status of the enhanced infrastructure metrics recommendation preference. Considers all applicable preferences that you might have set at the resource, account, and organization level.<br>A status of `Active` confirms that the preference is applied in the latest recommendation refresh, and a status of `Inactive` confirms that it's not yet applied to recommendations.<br>To validate whether the preference is applied to your last generated set of recommendations, review the `effectiveRecommendationPreferences` value in the response of the GetAutoScalingGroupRecommendations and GetEC2InstanceRecommendations actions.<br>For more information, see [Enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide. |
| `externalMetricsPreference` | [ExternalMetricsPreference](shapes-1.md#externalmetricspreference) |  | The provider of the external metrics recommendation preference. Considers all applicable preferences that you might have set at the account and organization level.<br>If the preference is applied in the latest recommendation refresh, an object with a valid `source` value appears in the response. If the preference isn't applied to the recommendations already, then this object doesn't appear in the response.<br>To validate whether the preference is applied to your last generated set of recommendations, review the `effectiveRecommendationPreferences` value in the response of the GetEC2InstanceRecommendations actions.<br>For more information, see [Enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/external-metrics-ingestion.html) in the Compute Optimizer User Guide. |
| `lookBackPeriod` | [LookBackPeriodPreference](shapes-2.md#lookbackperiodpreference) |  | The number of days the utilization metrics of the Amazon Web Services resource are analyzed.<br>To validate that the preference is applied to your last generated set of recommendations, review the `effectiveRecommendationPreferences` value in the response of the GetAutoScalingGroupRecommendations, GetEC2InstanceRecommendations, GetEBSVolumeRecommendations, GetECSServiceRecommendations, or GetRDSDatabaseRecommendations actions. |
| `utilizationPreferences` | list<[UtilizationPreference](shapes-2.md#utilizationpreference)> |  | The resource’s CPU and memory utilization preferences, such as threshold and headroom, that were used to generate rightsizing recommendations. It considers all applicable preferences that you set at the resource, account, and organization level.<br>To validate that the preference is applied to your last generated set of recommendations, review the `effectiveRecommendationPreferences` value in the response of the GetAutoScalingGroupRecommendations or GetEC2InstanceRecommendations actions. |
| `preferredResources` | list<[EffectivePreferredResource](shapes-2.md#effectivepreferredresource)> |  | The resource type values that are considered as candidates when generating rightsizing recommendations. This object resolves any wildcard expressions and returns the effective list of candidate resource type values. It also considers all applicable preferences that you set at the resource, account, and organization level.<br>To validate that the preference is applied to your last generated set of recommendations, review the `effectiveRecommendationPreferences` value in the response of the GetAutoScalingGroupRecommendations or GetEC2InstanceRecommendations actions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetEnrollmentStatus`

- Returns the enrollment (opt in) status of an account to the Compute Optimizer service.<br>If the account is the management account of an organization, this action also confirms the enrollment status of member accounts of the organization. Use the GetEnrollmentStatusesForOrganization action to get detailed information about the enrollment status of member accounts of an organization.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetEnrollmentStatus`
- CLI: `aws compute-optimizer get-enrollment-status`
- boto3: `get_enrollment_status` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetEnrollmentStatus`

Request (`GetEnrollmentStatusRequest`):

(no members)

Response (`GetEnrollmentStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [Status](shapes-2.md#status) |  | The enrollment status of the account. |
| `statusReason` | string |  | The reason for the enrollment status of the account.<br>For example, an account might show a status of `Pending` because member accounts of an organization require more time to be enrolled in the service. |
| `memberAccountsEnrolled` | boolean | model default `false` | Confirms the enrollment status of member accounts of the organization, if the account is a management account of an organization. |
| `lastUpdatedTimestamp` | timestamp |  | The Unix epoch timestamp, in seconds, of when the account enrollment status was last updated. |
| `numberOfMemberAccountsOptedIn` | integer |  | The count of organization member accounts that are opted in to the service, if your account is an organization management account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetEnrollmentStatusesForOrganization`

- Returns the Compute Optimizer enrollment (opt-in) status of organization member accounts, if your account is an organization management account.<br>To get the enrollment status of standalone accounts, use the GetEnrollmentStatus action.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetEnrollmentStatusesForOrganization`
- CLI: `aws compute-optimizer get-enrollment-statuses-for-organization`
- boto3: `get_enrollment_statuses_for_organization` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetEnrollmentStatusesForOrganization`, `organizations:ListAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `accountEnrollmentStatuses`, pageSize `maxResults`

Request (`GetEnrollmentStatusesForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[EnrollmentFilter](shapes-1.md#enrollmentfilter)> | no |  | An array of objects to specify a filter that returns a more specific list of account enrollment statuses. |
| `nextToken` | string | no |  | The token to advance to the next page of account enrollment statuses. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of account enrollment statuses to return with a single request. You can specify up to 100 statuses to return with each request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |

Response (`GetEnrollmentStatusesForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountEnrollmentStatuses` | list<[AccountEnrollmentStatus](shapes-2.md#accountenrollmentstatus)> |  | An array of objects that describe the enrollment statuses of organization member accounts. |
| `nextToken` | string |  | The token to use to advance to the next page of account enrollment statuses.<br>This value is null when there are no more pages of account enrollment statuses to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetIdleRecommendations`

- Returns idle resource recommendations. Compute Optimizer generates recommendations for idle resources that meet a specific set of requirements. For more information, see [Resource requirements](https://docs.aws.amazon.com/compute-optimizer/latest/ug/requirements.html) in the Compute Optimizer User Guide
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetIdleRecommendations`
- CLI: `aws compute-optimizer get-idle-recommendations`
- boto3: `get_idle_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetIdleRecommendations`

Request (`GetIdleRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArns` | list<string> | no |  | The ARN that identifies the idle resource. |
| `nextToken` | string | no |  | The token to advance to the next page of idle resource recommendations. |
| `maxResults` | integer | no | range 0..100 | The maximum number of idle resource recommendations to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |
| `filters` | list<[IdleRecommendationFilter](shapes-1.md#idlerecommendationfilter)> | no |  | An array of objects to specify a filter that returns a more specific list of idle resource recommendations. |
| `accountIds` | list<string> | no |  | Return the idle resource recommendations to the specified Amazon Web Services account IDs.<br>If your account is the management account or the delegated administrator of an organization, use this parameter to return the idle resource recommendations to specific member accounts.<br>You can only specify one account ID per request. |
| `orderBy` | [OrderBy](shapes-2.md#orderby) | no |  | The order to sort the idle resource recommendations. |

Response (`GetIdleRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to advance to the next page of idle resource recommendations. |
| `idleRecommendations` | list<[IdleRecommendation](shapes-2.md#idlerecommendation)> |  | An array of objects that describe the idle resource recommendations. |
| `errors` | list<[IdleRecommendationError](shapes-1.md#idlerecommendationerror)> |  | An array of objects that describe errors of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetLambdaFunctionRecommendations`

- Returns Lambda function recommendations.<br>Compute Optimizer generates recommendations for functions that meet a specific set of requirements. For more information, see the [Supported resources and requirements](https://docs.aws.amazon.com/compute-optimizer/latest/ug/requirements.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetLambdaFunctionRecommendations`
- CLI: `aws compute-optimizer get-lambda-function-recommendations`
- boto3: `get_lambda_function_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetLambdaFunctionRecommendations`, `lambda:ListFunctions`, `lambda:ListProvisionedConcurrencyConfigs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `lambdaFunctionRecommendations`, pageSize `maxResults`

Request (`GetLambdaFunctionRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionArns` | list<string> | no |  | The Amazon Resource Name (ARN) of the functions for which to return recommendations.<br>You can specify a qualified or unqualified ARN. If you specify an unqualified ARN without a function version suffix, Compute Optimizer will return recommendations for the latest (`$LATEST`) version of the function. If you specify a qualified ARN with a version suffix, Compute Optimizer will return recommendations for the specified function version. For more information about using function versions, see [Using versions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html#versioning-versions-using) in the Lambda Developer Guide. |
| `accountIds` | list<string> | no |  | The ID of the Amazon Web Services account for which to return function recommendations.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to return function recommendations.<br>Only one account ID can be specified per request. |
| `filters` | list<[LambdaFunctionRecommendationFilter](shapes-1.md#lambdafunctionrecommendationfilter)> | no |  | An array of objects to specify a filter that returns a more specific list of function recommendations. |
| `nextToken` | string | no |  | The token to advance to the next page of function recommendations. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of function recommendations to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |

Response (`GetLambdaFunctionRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to use to advance to the next page of function recommendations.<br>This value is null when there are no more pages of function recommendations to return. |
| `lambdaFunctionRecommendations` | list<[LambdaFunctionRecommendation](shapes-2.md#lambdafunctionrecommendation)> |  | An array of objects that describe function recommendations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetLicenseRecommendations`

- Returns license recommendations for Amazon EC2 instances that run on a specific license.<br>Compute Optimizer generates recommendations for licenses that meet a specific set of requirements. For more information, see the [Supported resources and requirements](https://docs.aws.amazon.com/compute-optimizer/latest/ug/requirements.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetLicenseRecommendations`
- CLI: `aws compute-optimizer get-license-recommendations`
- boto3: `get_license_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetLicenseRecommendations`, `ec2:DescribeInstances`

Request (`GetLicenseRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArns` | list<string> | no |  | The ARN that identifies the Amazon EC2 instance.<br>The following is the format of the ARN:<br>`arn:aws:ec2:region:aws_account_id:instance/instance-id` |
| `nextToken` | string | no |  | The token to advance to the next page of license recommendations. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of license recommendations to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |
| `filters` | list<[LicenseRecommendationFilter](shapes-2.md#licenserecommendationfilter)> | no |  | An array of objects to specify a filter that returns a more specific list of license recommendations. |
| `accountIds` | list<string> | no |  | The ID of the Amazon Web Services account for which to return license recommendations.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to return license recommendations.<br>Only one account ID can be specified per request. |

Response (`GetLicenseRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to use to advance to the next page of license recommendations. |
| `licenseRecommendations` | list<[LicenseRecommendation](shapes-2.md#licenserecommendation)> |  | An array of objects that describe license recommendations. |
| `errors` | list<[GetRecommendationError](shapes-1.md#getrecommendationerror)> |  | An array of objects that describe errors of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetRDSDatabaseRecommendationProjectedMetrics`

- Returns the projected metrics of Aurora and RDS database recommendations.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetRDSDatabaseRecommendationProjectedMetrics`
- CLI: `aws compute-optimizer get-rds-database-recommendation-projected-metrics`
- boto3: `get_rds_database_recommendation_projected_metrics` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetRDSDatabaseRecommendationProjectedMetrics`, `rds:DescribeDBInstances`

Request (`GetRDSDatabaseRecommendationProjectedMetricsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The ARN that identifies the Amazon Aurora or RDS database.<br>The following is the format of the ARN:<br>`arn:aws:rds:{region}:{accountId}:db:{resourceName}` |
| `stat` | [MetricStatistic](shapes-2.md#metricstatistic) | yes |  | The statistic of the projected metrics. |
| `period` | integer | yes | model default `0` | The granularity, in seconds, of the projected metrics data points. |
| `startTime` | timestamp | yes |  | The timestamp of the first projected metrics data point to return. |
| `endTime` | timestamp | yes |  | The timestamp of the last projected metrics data point to return. |
| `recommendationPreferences` | [RecommendationPreferences](shapes-2.md#recommendationpreferences) | no |  |  |

Response (`GetRDSDatabaseRecommendationProjectedMetricsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommendedOptionProjectedMetrics` | list<[RDSDatabaseRecommendedOptionProjectedMetric](shapes-2.md#rdsdatabaserecommendedoptionprojectedmetric)> |  | An array of objects that describes the projected metrics. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetRDSDatabaseRecommendations`

- Returns Amazon Aurora and RDS database recommendations.<br>Compute Optimizer generates recommendations for Amazon Aurora and RDS databases that meet a specific set of requirements. For more information, see the [Supported resources and requirements](https://docs.aws.amazon.com/compute-optimizer/latest/ug/requirements.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetRDSDatabaseRecommendations`
- CLI: `aws compute-optimizer get-rds-database-recommendations`
- boto3: `get_rds_database_recommendations` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetRDSDatabaseRecommendations`, `rds:DescribeDBClusters`, `rds:DescribeDBInstances`

Request (`GetRDSDatabaseRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArns` | list<string> | no |  | The ARN that identifies the Amazon Aurora or RDS database.<br>The following is the format of the ARN:<br>`arn:aws:rds:{region}:{accountId}:db:{resourceName}`<br>The following is the format of a DB Cluster ARN:<br>`arn:aws:rds:{region}:{accountId}:cluster:{resourceName}` |
| `nextToken` | string | no |  | The token to advance to the next page of Amazon Aurora and RDS database recommendations. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of Amazon Aurora and RDS database recommendations to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |
| `filters` | list<[RDSDBRecommendationFilter](shapes-2.md#rdsdbrecommendationfilter)> | no |  | An array of objects to specify a filter that returns a more specific list of Amazon Aurora and RDS database recommendations. |
| `accountIds` | list<string> | no |  | Return the Amazon Aurora and RDS database recommendations to the specified Amazon Web Services account IDs.<br>If your account is the management account or the delegated administrator of an organization, use this parameter to return the Amazon Aurora and RDS database recommendations to specific member accounts.<br>You can only specify one account ID per request. |
| `recommendationPreferences` | [RecommendationPreferences](shapes-2.md#recommendationpreferences) | no |  |  |

Response (`GetRDSDatabaseRecommendationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to advance to the next page of Amazon Aurora and RDS database recommendations. |
| `rdsDBRecommendations` | list<[RDSDBRecommendation](shapes-2.md#rdsdbrecommendation)> |  | An array of objects that describe the Amazon Aurora and RDS database recommendations. |
| `errors` | list<[GetRecommendationError](shapes-1.md#getrecommendationerror)> |  | An array of objects that describe errors of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetRecommendationPreferences`

- Returns existing recommendation preferences, such as enhanced infrastructure metrics.<br>Use the `scope` parameter to specify which preferences to return. You can specify to return preferences for an organization, a specific account ID, or a specific EC2 instance or Auto Scaling group Amazon Resource Name (ARN).<br>For more information, see [Activating enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetRecommendationPreferences`
- CLI: `aws compute-optimizer get-recommendation-preferences`
- boto3: `get_recommendation_preferences` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetRecommendationPreferences`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `recommendationPreferencesDetails`, pageSize `maxResults`

Request (`GetRecommendationPreferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | yes |  | The target resource type of the recommendation preference for which to return preferences.<br>The `Ec2Instance` option encompasses standalone instances and instances that are part of Auto Scaling groups. The `AutoScalingGroup` option encompasses only instances that are part of an Auto Scaling group. |
| `scope` | [Scope](shapes-2.md#scope) | no |  | An object that describes the scope of the recommendation preference to return.<br>You can return recommendation preferences that are created at the organization level (for management accounts of an organization only), account level, and resource level. For more information, see [Activating enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide. |
| `nextToken` | string | no |  | The token to advance to the next page of recommendation preferences. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of recommendation preferences to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |

Response (`GetRecommendationPreferencesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to use to advance to the next page of recommendation preferences.<br>This value is null when there are no more pages of recommendation preferences to return. |
| `recommendationPreferencesDetails` | list<[RecommendationPreferencesDetail](shapes-2.md#recommendationpreferencesdetail)> |  | An array of objects that describe recommendation preferences. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `GetRecommendationSummaries`

- Returns the optimization findings for an account.<br>It returns the number of:<br>- Amazon EC2 instances in an account that are `Underprovisioned`, `Overprovisioned`, or `Optimized`.<br>- EC2Auto Scaling groups in an account that are `NotOptimized`, or `Optimized`.<br>- Amazon EBS volumes in an account that are `NotOptimized`, or `Optimized`.<br>- Lambda functions in an account that are `NotOptimized`, or `Optimized`.<br>- Amazon ECS services in an account that are `Underprovisioned`, `Overprovisioned`, or `Optimized`.<br>- Commercial software licenses in an account that are `InsufficientMetrics`, `NotOptimized` or `Optimized`.<br>- Amazon Aurora and Amazon RDS databases in an account that are `Underprovisioned`, `Overprovisioned`, `Optimized`, or `NotOptimized`.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.GetRecommendationSummaries`
- CLI: `aws compute-optimizer get-recommendation-summaries`
- boto3: `get_recommendation_summaries` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:GetRecommendationSummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `recommendationSummaries`, pageSize `maxResults`

Request (`GetRecommendationSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no |  | The ID of the Amazon Web Services account for which to return recommendation summaries.<br>If your account is the management account of an organization, use this parameter to specify the member account for which you want to return recommendation summaries.<br>Only one account ID can be specified per request. |
| `nextToken` | string | no |  | The token to advance to the next page of recommendation summaries. |
| `maxResults` | integer | no | range 0..1000 | The maximum number of recommendation summaries to return with a single request.<br>To retrieve the remaining results, make another request with the returned `nextToken` value. |

Response (`GetRecommendationSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to use to advance to the next page of recommendation summaries.<br>This value is null when there are no more pages of recommendation summaries to return. |
| `recommendationSummaries` | list<[RecommendationSummary](shapes-2.md#recommendationsummary)> |  | An array of objects that summarize a recommendation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `PutRecommendationPreferences`

- Creates a new recommendation preference or updates an existing recommendation preference, such as enhanced infrastructure metrics.<br>For more information, see [Activating enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.PutRecommendationPreferences`
- CLI: `aws compute-optimizer put-recommendation-preferences`
- boto3: `put_recommendation_preferences` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:PutRecommendationPreferences`

Request (`PutRecommendationPreferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | yes |  | The target resource type of the recommendation preference to create.<br>The `Ec2Instance` option encompasses standalone instances and instances that are part of Auto Scaling groups. The `AutoScalingGroup` option encompasses only instances that are part of an Auto Scaling group. |
| `scope` | [Scope](shapes-2.md#scope) | no |  | An object that describes the scope of the recommendation preference to create.<br>You can create recommendation preferences at the organization level (for management accounts of an organization only), account level, and resource level. For more information, see [Activating enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide.<br>Note:<br>You cannot create recommendation preferences for Auto Scaling groups at the organization and account levels. You can create recommendation preferences for Auto Scaling groups only at the resource level by specifying a scope name of `ResourceArn` and a scope value of the Auto Scaling group Amazon Resource Name (ARN). This will configure the preference for all instances that are part of the specified Auto Scaling group. You also cannot create recommendation preferences at the resource level for instances that are part of an Auto Scaling group. You can create recommendation preferences at the resource level only for standalone instances. |
| `enhancedInfrastructureMetrics` | [EnhancedInfrastructureMetrics](shapes-1.md#enhancedinfrastructuremetrics) | no |  | The status of the enhanced infrastructure metrics recommendation preference to create or update.<br>Specify the `Active` status to activate the preference, or specify `Inactive` to deactivate the preference.<br>For more information, see [Enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide. |
| `inferredWorkloadTypes` | [InferredWorkloadTypesPreference](shapes-1.md#inferredworkloadtypespreference) | no |  | The status of the inferred workload types recommendation preference to create or update.<br>Note:<br>The inferred workload type feature is active by default. To deactivate it, create a recommendation preference.<br>Specify the `Inactive` status to deactivate the feature, or specify `Active` to activate it.<br>For more information, see [Inferred workload types](https://docs.aws.amazon.com/compute-optimizer/latest/ug/inferred-workload-types.html) in the Compute Optimizer User Guide. |
| `externalMetricsPreference` | [ExternalMetricsPreference](shapes-1.md#externalmetricspreference) | no |  | The provider of the external metrics recommendation preference to create or update.<br>Specify a valid provider in the `source` field to activate the preference. To delete this preference, see the DeleteRecommendationPreferences action.<br>This preference can only be set for the `Ec2Instance` resource type.<br>For more information, see [External metrics ingestion](https://docs.aws.amazon.com/compute-optimizer/latest/ug/external-metrics-ingestion.html) in the Compute Optimizer User Guide. |
| `lookBackPeriod` | [LookBackPeriodPreference](shapes-2.md#lookbackperiodpreference) | no |  | The preference to control the number of days the utilization metrics of the Amazon Web Services resource are analyzed. When this preference isn't specified, we use the default value `DAYS_14`.<br>You can only set this preference for the Amazon EC2 instance, Auto Scaling group, Amazon EBS volume, Amazon ECS service on Fargate, Amazon RDS DB instance, and Aurora DB cluster storage resource types.<br>Note:<br>- Lookback period preferences for Amazon EC2 instances, Amazon EBS volumes, Amazon ECS services, Amazon RDS DB instances, and Aurora DB cluster storage resource types can be set at the organization, account, and resource levels.<br>- Auto Scaling group lookback preferences can only be set at the resource level.<br>- Amazon EBS volume lookback preferences can be set at the organization, account, and resource levels.<br>- Amazon ECS service on Fargate lookback preferences can be set at the organization, account, and resource levels.<br>- Amazon RDS DB instance lookback preferences can be set at the organization, account, and resource levels.<br>- Aurora DB cluster storage lookback preferences can be set at the organization, account, and resource levels.<br>- Changing the lookback period for Amazon EBS volumes to 14 days does not affect the 32-day lookback period used to determine whether an Amazon EBS volume is unattached. |
| `utilizationPreferences` | list<[UtilizationPreference](shapes-2.md#utilizationpreference)> | no |  | The preference to control the resource’s CPU utilization threshold, CPU utilization headroom, and memory utilization headroom. When this preference isn't specified, we use the following default values.<br>CPU utilization:<br>- `P99_5` for threshold<br>- `PERCENT_20` for headroom<br>Memory utilization:<br>- `PERCENT_20` for headroom<br>Note:<br>- You can only set CPU and memory utilization preferences for the Amazon EC2 instance resource type.<br>- The threshold setting isn’t available for memory utilization. |
| `preferredResources` | list<[PreferredResource](shapes-2.md#preferredresource)> | no |  | The preference to control which resource type values are considered when generating rightsizing recommendations. You can specify this preference as a combination of include and exclude lists. You must specify either an `includeList` or `excludeList`. If the preference is an empty set of resource type values, an error occurs.<br>Note:<br>You can only set this preference for the Amazon EC2 instance, Auto Scaling group, Amazon EBS volume, Amazon ECS service, Amazon RDS DB instance, and Aurora DB cluster storage resource types. |
| `savingsEstimationMode` | [SavingsEstimationMode](shapes-2.md#savingsestimationmode) | no |  | The status of the savings estimation mode preference to create or update.<br>Specify the `AfterDiscounts` status to activate the preference, or specify `BeforeDiscounts` to deactivate the preference.<br>Only the account manager or delegated administrator of your organization can activate this preference.<br>For more information, see [Savings estimation mode](https://docs.aws.amazon.com/compute-optimizer/latest/ug/savings-estimation-mode.html) in the Compute Optimizer User Guide. |

Response (`PutRecommendationPreferencesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`OptInRequiredException`](shapes-2.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateEnrollmentStatus`

- Updates the enrollment (opt in and opt out) status of an account to the Compute Optimizer service.<br>If the account is a management account of an organization, this action can also be used to enroll member accounts of the organization.<br>You must have the appropriate permissions to opt in to Compute Optimizer, to view its recommendations, and to opt out. For more information, see [Controlling access with Amazon Web Services Identity and Access Management](https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html) in the Compute Optimizer User Guide.<br>When you opt in, Compute Optimizer automatically creates a service-linked role in your account to access its data. For more information, see [Using Service-Linked Roles for Compute Optimizer](https://docs.aws.amazon.com/compute-optimizer/latest/ug/using-service-linked-roles.html) in the Compute Optimizer User Guide.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerService.UpdateEnrollmentStatus`
- CLI: `aws compute-optimizer update-enrollment-status`
- boto3: `update_enrollment_status` (client `compute-optimizer`)
- IAM actions: `compute-optimizer:UpdateEnrollmentStatus`

Request (`UpdateEnrollmentStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [Status](shapes-2.md#status) | yes |  | The new enrollment status of the account.<br>The following status options are available:<br>- `Active` - Opts in your account to the Compute Optimizer service. Compute Optimizer begins analyzing the configuration and utilization metrics of your Amazon Web Services resources after you opt in. For more information, see [Metrics analyzed by Compute Optimizer](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html) in the Compute Optimizer User Guide.<br>- `Inactive` - Opts out your account from the Compute Optimizer service. Your account's recommendations and related metrics data will be deleted from Compute Optimizer after you opt out.<br>Note:<br>The `Pending` and `Failed` options cannot be used to update the enrollment status of an account. They are returned in the response of a request to update the enrollment status of an account. |
| `includeMemberAccounts` | boolean | no | model default `false` | Indicates whether to enroll member accounts of the organization if the account is the management account of an organization. |

Response (`UpdateEnrollmentStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [Status](shapes-2.md#status) |  | The enrollment status of the account. |
| `statusReason` | string |  | The reason for the enrollment status of the account. For example, an account might show a status of `Pending` because member accounts of an organization require more time to be enrolled in the service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`MissingAuthenticationToken`](shapes-2.md#missingauthenticationtoken), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/compute-optimizer/2019-11-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/compute-optimizer/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
