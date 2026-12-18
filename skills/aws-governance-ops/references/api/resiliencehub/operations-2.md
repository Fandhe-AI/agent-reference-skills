---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehub/service/2020-04-30/resiliencehub-2020-04-30.json
---

# AWS Resilience Hub operations (resiliencehub) (part 2/2)

## Signature / Usage

Operations of `resiliencehub` (sdkId `resiliencehub`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `StartMetricsExport`, built from the `smithy.api#http` trait; no values or body.

```http
POST /start-metrics-export HTTP/1.1
```

## Options / Props

### `StartMetricsExport`

- Initiates the export task of metrics.
- HTTP: `POST /start-metrics-export` (success 200)
- CLI: `aws resiliencehub start-metrics-export`
- boto3: `start_metrics_export` (client `resiliencehub`)
- IAM actions: `resiliencehub:StartMetricsExport`

Request (`StartMetricsExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `bucketName` | string | body | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | (Optional) Specifies the name of the Amazon Simple Storage Service bucket where the exported metrics will be stored. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |

Response (`StartMetricsExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `metricsExportId` | string | body | length 1..255 | Identifier of the metrics export task. |
| `status` | [MetricsExportStatusType](shapes-1.md#metricsexportstatustype) | body |  | Indicates the status of the metrics export task. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartResourceGroupingRecommendationTask`

- Starts grouping recommendation task.
- HTTP: `POST /start-resource-grouping-recommendation-task` (success 200)
- CLI: `aws resiliencehub start-resource-grouping-recommendation-task`
- boto3: `start_resource_grouping_recommendation_task` (client `resiliencehub`)
- IAM actions: `resiliencehub:StartResourceGroupingRecommendationTask`

Request (`StartResourceGroupingRecommendationTaskRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Response (`StartResourceGroupingRecommendationTaskResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `groupingId` | string | body | length 1..255 | Identifier of the grouping recommendation task. |
| `status` | [ResourcesGroupingRecGenStatusType](shapes-1.md#resourcesgroupingrecgenstatustype) | body |  | Status of the action. |
| `errorMessage` | string | body | length 1..500 | Error that occurred while executing a grouping recommendation task. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Applies one or more tags to a resource.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws resiliencehub tag-resource`
- boto3: `tag_resource` (client `resiliencehub`)
- IAM actions: not listed in the Service Authorization Reference

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | body | yes | length 1..50; sensitive | The tags to assign to the resource. Each tag consists of a key/value pair. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from a resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws resiliencehub untag-resource`
- boto3: `untag_resource` (client `resiliencehub`)
- IAM actions: not listed in the Service Authorization Reference

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50; sensitive | The keys of the tags you want to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateApp`

- Updates an application.
- HTTP: `POST /update-app` (success 200)
- CLI: `aws resiliencehub update-app`
- boto3: `update_app` (client `resiliencehub`)
- IAM actions: `resiliencehub:UpdateApp`, `iam:PassRole`

Request (`UpdateAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `description` | string | body | no | length 0..500 | The optional description for an app. |
| `policyArn` | string | body | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the resiliency policy. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:resiliency-policy/`policy-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `clearResiliencyPolicyArn` | boolean | body | no |  | Specifies if the resiliency policy ARN should be cleared. |
| `assessmentSchedule` | [AppAssessmentScheduleType](shapes-1.md#appassessmentscheduletype) | body | no |  | Assessment execution schedule with 'Daily' or 'Disabled' values. |
| `permissionModel` | [PermissionModel](shapes-1.md#permissionmodel) | body | no |  | Defines the roles and credentials that Resilience Hub would use while creating an application, importing its resources, and running an assessment. |
| `eventSubscriptions` | list<[EventSubscription](shapes-1.md#eventsubscription)> | body | no | length 0..10 | The list of events you would like to subscribe and get notification for. Currently, Resilience Hub supports notifications only for Drift detected and Scheduled assessment failure events. |

Response (`UpdateAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `app` | [App](shapes-1.md#app) | body |  | The specified application, returned as an object with details including compliance status, creation time, description, resiliency score, and more. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAppVersion`

- Updates the Resilience Hub application version.<br>Note:<br>This API updates the Resilience Hub application draft version. To use this information for running resiliency assessments, you must publish the Resilience Hub application using the `PublishAppVersion` API.
- HTTP: `POST /update-app-version` (success 200)
- CLI: `aws resiliencehub update-app-version`
- boto3: `update_app_version` (client `resiliencehub`)
- IAM actions: `resiliencehub:UpdateAppVersion`

Request (`UpdateAppVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `additionalInfo` | map<string, list<string>> | body | no |  | Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter accepts a key-value mapping (in a string format) of only one failover region and one associated account.<br>Key: `"failover-regions"`<br>Value: `"[{"region":"<REGION>", "accounts":[{"id":"<ACCOUNT_ID>"}]}]"` |

Response (`UpdateAppVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `additionalInfo` | map<string, list<string>> | body |  | Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter supports only failover region and account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAppVersionAppComponent`

- Updates an existing Application Component in the Resilience Hub application.<br>Note:<br>This API updates the Resilience Hub application draft version. To use this Application Component for running assessments, you must publish the Resilience Hub application using the `PublishAppVersion` API.
- HTTP: `POST /update-app-version-app-component` (success 200)
- CLI: `aws resiliencehub update-app-version-app-component`
- boto3: `update_app_version_app_component` (client `resiliencehub`)
- IAM actions: `resiliencehub:UpdateAppVersionAppComponent`

Request (`UpdateAppVersionAppComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `id` | string | body | yes | length 1..255 | Identifier of the Application Component. |
| `name` | string | body | no | length 1..255 | Name of the Application Component. |
| `type` | string | body | no | length 1..255 | Type of Application Component. For more information about the types of Application Component, see [Grouping resources in an AppComponent](https://docs.aws.amazon.com/resilience-hub/latest/userguide/AppComponent.grouping.html). |
| `additionalInfo` | map<string, list<string>> | body | no |  | Currently, there is no supported additional information for Application Components. |

Response (`UpdateAppVersionAppComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `appComponent` | [AppComponent](shapes-1.md#appcomponent) | body |  | List of Application Components that belong to this resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAppVersionResource`

- Updates the resource details in the Resilience Hub application.<br>Note:<br>- This action has no effect outside Resilience Hub.<br>- This API updates the Resilience Hub application draft version. To use this resource for running resiliency assessments, you must publish the Resilience Hub application using the `PublishAppVersion` API.<br>- To update application version with new `physicalResourceID`, you must call `ResolveAppVersionResources` API.
- HTTP: `POST /update-app-version-resource` (success 200)
- CLI: `aws resiliencehub update-app-version-resource`
- boto3: `update_app_version_resource` (client `resiliencehub`)
- IAM actions: `resiliencehub:UpdateAppVersionResource`

Request (`UpdateAppVersionResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `resourceName` | string | body | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the resource. |
| `logicalResourceId` | [LogicalResourceId](shapes-1.md#logicalresourceid) | body | no |  | Logical identifier of the resource. |
| `physicalResourceId` | string | body | no | length 1..2048 | Physical identifier of the resource. |
| `awsRegion` | string | body | no | pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | Amazon Web Services region that owns the physical resource. |
| `awsAccountId` | string | body | no | pattern `^[0-9]{12}$` | Amazon Web Services account that owns the physical resource. |
| `resourceType` | string | body | no | length 1..255 | Type of resource. |
| `appComponents` | list<string> | body | no |  | List of Application Components that this resource belongs to. If an Application Component is not part of the Resilience Hub application, it will be added. |
| `additionalInfo` | map<string, list<string>> | body | no |  | Currently, there is no supported additional information for resources. |
| `excluded` | boolean | body | no |  | Indicates if a resource is excluded from an Resilience Hub application.<br>Note:<br>You can exclude only imported resources from an Resilience Hub application. |

Response (`UpdateAppVersionResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `physicalResource` | [PhysicalResource](shapes-1.md#physicalresource) | body |  | Defines a physical resource. A physical resource is a resource that exists in your account. It can be identified using an Amazon Resource Name (ARN) or a Resilience Hub-native identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateResiliencyPolicy`

- Updates a resiliency policy.<br>Note:<br>Resilience Hub allows you to provide a value of zero for `rtoInSecs` and `rpoInSecs` of your resiliency policy. But, while assessing your application, the lowest possible assessment result is near zero. Hence, if you provide value zero for `rtoInSecs` and `rpoInSecs`, the estimated workload RTO and estimated workload RPO result will be near zero and the Compliance status for your application will be set to Policy breached.
- HTTP: `POST /update-resiliency-policy` (success 200)
- CLI: `aws resiliencehub update-resiliency-policy`
- boto3: `update_resiliency_policy` (client `resiliencehub`)
- IAM actions: `resiliencehub:UpdateResiliencyPolicy`

Request (`UpdateResiliencyPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the resiliency policy. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:resiliency-policy/`policy-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `policyName` | string | body | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the resiliency policy. |
| `policyDescription` | string | body | no | length 0..500 | Description of the resiliency policy. |
| `dataLocationConstraint` | [DataLocationConstraint](shapes-1.md#datalocationconstraint) | body | no |  | Specifies a high-level geographical location constraint for where your resilience policy data can be stored. |
| `tier` | [ResiliencyPolicyTier](shapes-1.md#resiliencypolicytier) | body | no |  | The tier for this resiliency policy, ranging from the highest severity (`MissionCritical`) to lowest (`NonCritical`). |
| `policy` | map<[DisruptionType](shapes-1.md#disruptiontype), [FailurePolicy](shapes-1.md#failurepolicy)> | body | no |  | Resiliency policy to be created, including the recovery time objective (RTO) and recovery point objective (RPO) in seconds. |

Response (`UpdateResiliencyPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [ResiliencyPolicy](shapes-1.md#resiliencypolicy) | body |  | The resiliency policy that was updated, including the recovery time objective (RTO) and recovery point objective (RPO) in seconds. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehub/service/2020-04-30/resiliencehub-2020-04-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resilience-hub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `TagResource`: the entry lists `resiliencehub:TagResource`; the actions table links `resiliencehub:TagResource` to https://docs.aws.amazon.com/resilience-hub/v2/APIReference/API_TagResource.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `UntagResource`: the entry lists `resiliencehub:UntagResource`; the actions table links `resiliencehub:UntagResource` to https://docs.aws.amazon.com/resilience-hub/v2/APIReference/API_UntagResource.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/resiliencehub/2020-04-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehub/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
