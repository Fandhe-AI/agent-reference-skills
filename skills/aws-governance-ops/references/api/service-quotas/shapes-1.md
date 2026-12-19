---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-quotas/service/2019-06-24/service-quotas-2019-06-24.json
---

# Service Quotas data types (service-quotas)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `service-quotas`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-quotas/service/2019-06-24/service-quotas-2019-06-24.json#L1807-L1817 (shape `OptInLevel`, lines 1807-1817 of the model file, verbatim):

```json
    "com.amazonaws.servicequotas#OptInLevel": {
      "type": "enum",
      "members": {
        "ACCOUNT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ACCOUNT"
          }
        }
      }
    },
```

## Options / Props

### AWSServiceAccessNotEnabledException

- Kind: structure (error, client, HTTP 403)
- The action you attempted is not allowed unless Service Access with Service Quotas is enabled in your organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient permission to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AdjustableAtLevelEnum

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `PER_RESOURCE` |  |
| `ALL` |  |

### AppliedLevelEnum

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `RESOURCE` |  |
| `ALL` |  |

### DependencyAccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You can't perform this action because a dependency does not have access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `DEPENDENCY_ACCESS_DENIED_ERROR` |  |
| `DEPENDENCY_THROTTLING_ERROR` |  |
| `DEPENDENCY_SERVICE_ERROR` |  |
| `SERVICE_QUOTA_NOT_AVAILABLE_ERROR` |  |

### ErrorReason

- Kind: structure
- An error that explains why an action did not succeed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | Service Quotas returns the following error values:<br>- `DEPENDENCY_ACCESS_DENIED_ERROR` - The caller does not have the required permissions to complete the action. To resolve the error, you must have permission to access the Amazon Web Services service or quota.<br>- `DEPENDENCY_THROTTLING_ERROR` - The Amazon Web Services service is throttling Service Quotas.<br>- `DEPENDENCY_SERVICE_ERROR` - The Amazon Web Services service is not available.<br>- `SERVICE_QUOTA_NOT_AVAILABLE_ERROR` - There was an error in Service Quotas. |
| `ErrorMessage` | string | no |  | The error message. |

### IllegalArgumentException

- Kind: structure (error, client, HTTP 400)
- Invalid input was provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidPaginationTokenException

- Kind: structure (error, client, HTTP 400)
- Invalid input was provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidResourceStateException

- Kind: structure (error, client, HTTP 405)
- The resource is in an invalid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MetricInfo

- Kind: structure
- Information about the CloudWatch metric that reflects quota usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricNamespace` | string | no |  | The namespace of the metric. |
| `MetricName` | string | no |  | The name of the metric. |
| `MetricDimensions` | map<string, string> | no | length 0..10 | The metric dimension. This is a name/value pair that is part of the identity of a metric. |
| `MetricStatisticRecommendation` | string | no | length 1..256; pattern `^(Sum\|Maximum)$` | The metric statistic that we recommend you use when determining quota usage. |

### NoAvailableOrganizationException

- Kind: structure (error, client, HTTP 403)
- The Amazon Web Services account making this call is not a member of an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchResourceException

- Kind: structure (error, client, HTTP 404)
- The specified resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OptInLevel

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |

### OptInStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### OptInType

- Kind: enum

| Value | Description |
|---|---|
| `NotifyOnly` |  |
| `NotifyAndAdjust` |  |

### OrganizationNotInAllFeaturesModeException

- Kind: structure (error, client, HTTP 400)
- The organization that your Amazon Web Services account belongs to is not in All Features mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PeriodUnit

- Kind: enum

| Value | Description |
|---|---|
| `MICROSECOND` |  |
| `MILLISECOND` |  |
| `SECOND` |  |
| `MINUTE` |  |
| `HOUR` |  |
| `DAY` |  |
| `WEEK` |  |

### QuotaContextInfo

- Kind: structure
- A structure that describes the context for a resource-level quota. For resource-level quotas, such as `Instances per OpenSearch Service Domain`, you can apply the quota value at the resource-level for each OpenSearch Service Domain in your Amazon Web Services account. Together the attributes of this structure help you understand how the quota is implemented by Amazon Web Services and how you can manage it. For quotas such as `Amazon OpenSearch Service Domains` which can be managed at the account-level for each Amazon Web Services Region, the `QuotaContext` field is absent. See the attribute descriptions below to further understand how to use them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextScope` | [QuotaContextScope](shapes-1.md#quotacontextscope) | no |  | Specifies the scope to which the quota value is applied. If the scope is `RESOURCE`, the quota value is applied to each resource in the Amazon Web Services account. If the scope is `ACCOUNT`, the quota value is applied to the Amazon Web Services account. |
| `ContextScopeType` | string | no |  | Specifies the resource type to which the quota can be applied. |
| `ContextId` | string | no |  | Specifies the resource, or resources, to which the quota applies. The value for this field is either an Amazon Resource Name (ARN) or \*. If the value is an ARN, the quota value applies to that resource. If the value is \*, then the quota value applies to all resources listed in the `ContextScopeType` field. The quota value applies to all resources for which you haven’t previously applied a quota value, and any new resources you create in your Amazon Web Services account. |
| `AdjustableAtLevel` | [AdjustableAtLevelEnum](shapes-1.md#adjustableatlevelenum) | no |  | Specifies the level at which you can request an increase for this quota:<br>- `ACCOUNT` – You can request an increase only at the account level.<br>- `PER_RESOURCE` – You can request an increase only for an individual resource.<br>- `ALL` – You can request an increase at either the account level or for an individual resource. |

### QuotaContextScope

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE` |  |
| `ACCOUNT` |  |

### QuotaExceededException

- Kind: structure (error, client, HTTP 409)
- You have exceeded your service quota. To perform the requested action, remove some of the relevant resources, or use Service Quotas to request a service quota increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### QuotaInfo

- Kind: structure
- Information on your Service Quotas for [Service Quotas Automatic Management](https://docs.aws.amazon.com/servicequotas/latest/userguide/automatic-management.html). Automatic Management monitors your Service Quotas utilization and notifies you before you run out of your allocated quotas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuotaCode` | string | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | The Service Quotas code for the Amazon Web Services service monitored with Automatic Management. |
| `QuotaName` | string | no |  | The Service Quotas name for the Amazon Web Services service monitored with Automatic Management. |

### QuotaPeriod

- Kind: structure
- Information about the quota period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeriodValue` | integer | no |  | The value associated with the reported `PeriodUnit`. |
| `PeriodUnit` | [PeriodUnit](shapes-1.md#periodunit) | no |  | The time unit. |

### QuotaUtilizationInfo

- Kind: structure
- Information about a quota's utilization, including the quota code, service information, current usage, and applied limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuotaCode` | string | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | The quota identifier. |
| `ServiceCode` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | The service identifier. |
| `QuotaName` | string | no |  | The quota name. |
| `Namespace` | string | no |  | The namespace of the metric used to track quota usage. |
| `Utilization` | double | no |  | The utilization percentage of the quota, calculated as (current usage / applied value) × 100. Values range from 0.0 to 100.0 or higher if usage exceeds the quota limit. |
| `DefaultValue` | double | no | range 0..10000000000 | The default value of the quota. |
| `AppliedValue` | double | no | range 0..10000000000 | The applied value of the quota, which may be higher than the default value if a quota increase has been requested and approved. |
| `ServiceName` | string | no |  | The service name. |
| `Adjustable` | boolean | no | model default `false` | Indicates whether the quota value can be increased. |

### ReportStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### RequestStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `CASE_OPENED` |  |
| `APPROVED` |  |
| `DENIED` |  |
| `CASE_CLOSED` |  |
| `NOT_APPROVED` |  |
| `INVALID_REQUEST` |  |

### RequestType

- Kind: enum

| Value | Description |
|---|---|
| `AutomaticManagement` |  |

### RequestedServiceQuotaChange

- Kind: structure
- Information about a quota increase request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..128; pattern `^[0-9a-zA-Z][a-zA-Z0-9-]{1,128}$` | The unique identifier. |
| `RequestType` | [RequestType](shapes-1.md#requesttype) | no |  | The type of quota increase request. Possible values include:<br>- `AutomaticManagement` - The request was automatically created by Service Quotas Automatic Management when quota utilization approached the limit.<br>If this field is not present, the request was manually created by a user. |
| `CaseId` | string | no |  | The case ID. |
| `ServiceCode` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `ServiceName` | string | no |  | Specifies the service name. |
| `QuotaCode` | string | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |
| `QuotaName` | string | no |  | Specifies the quota name. |
| `DesiredValue` | double | no | range 0..10000000000 | The new, increased value for the quota. |
| `Status` | [RequestStatus](shapes-1.md#requeststatus) | no |  | The state of the quota increase request.<br>- `PENDING`: The quota increase request is under review by Amazon Web Services.<br>- `CASE_OPENED`: Service Quotas opened a support case to process the quota increase request. Follow-up on the support case for more information.<br>- `APPROVED`: The quota increase request is approved.<br>- `DENIED`: The quota increase request can't be approved by Service Quotas. Contact Amazon Web Services Support for more details.<br>- `NOT APPROVED`: The quota increase request can't be approved by Service Quotas. Contact Amazon Web Services Support for more details.<br>- `CASE_CLOSED`: The support case associated with this quota increase request was closed. Check the support case correspondence for the outcome of your quota request.<br>- `INVALID_REQUEST`: Service Quotas couldn't process your resource-level quota increase request because the Amazon Resource Name (ARN) specified as part of the `ContextId` is invalid. |
| `Created` | timestamp | no |  | The date and time when the quota increase request was received and the case ID was created. |
| `LastUpdated` | timestamp | no |  | The date and time of the most recent change. |
| `Requester` | string | no |  | The IAM identity of the requester. |
| `QuotaArn` | string | no |  | The Amazon Resource Name (ARN) of the quota. |
| `GlobalQuota` | boolean | no | model default `false` | Indicates whether the quota is global. |
| `Unit` | string | no |  | The unit of measurement. |
| `QuotaRequestedAtLevel` | [AppliedLevelEnum](shapes-1.md#appliedlevelenum) | no |  | Filters the response to return quota requests for the `ACCOUNT`, `RESOURCE`, or `ALL` levels. `ACCOUNT` is the default. |
| `QuotaContext` | [QuotaContextInfo](shapes-1.md#quotacontextinfo) | no |  | The context for this service quota. |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- The specified resource already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceException

- Kind: structure (error, server, HTTP 500)
- Something went wrong.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceInfo

- Kind: structure
- Information about an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `ServiceName` | string | no |  | Specifies the service name. |

### ServiceQuota

- Kind: structure
- Information about a quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `ServiceName` | string | no |  | Specifies the service name. |
| `QuotaArn` | string | no |  | The Amazon Resource Name (ARN) of the quota. |
| `QuotaCode` | string | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |
| `QuotaName` | string | no |  | Specifies the quota name. |
| `Value` | double | no | range 0..10000000000 | The quota value. |
| `Unit` | string | no |  | The unit of measurement. |
| `Adjustable` | boolean | no | model default `false` | Indicates whether the quota value can be increased. |
| `GlobalQuota` | boolean | no | model default `false` | Indicates whether the quota is global. |
| `UsageMetric` | [MetricInfo](shapes-1.md#metricinfo) | no |  | Information about the measurement. |
| `Period` | [QuotaPeriod](shapes-1.md#quotaperiod) | no |  | The period of time. |
| `ErrorReason` | [ErrorReason](shapes-1.md#errorreason) | no |  | The error code and error reason. |
| `QuotaAppliedAtLevel` | [AppliedLevelEnum](shapes-1.md#appliedlevelenum) | no |  | Filters the response to return applied quota values for the `ACCOUNT`, `RESOURCE`, or `ALL` levels. `ACCOUNT` is the default. |
| `QuotaContext` | [QuotaContextInfo](shapes-1.md#quotacontextinfo) | no |  | The context for this service quota. |
| `Description` | string | no | length 0..350; pattern `^.{0,350}$` | The quota description. |

### ServiceQuotaIncreaseRequestInTemplate

- Kind: structure
- Information about a quota increase request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `ServiceName` | string | no |  | Specifies the service name. |
| `QuotaCode` | string | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |
| `QuotaName` | string | no |  | Specifies the quota name. |
| `DesiredValue` | double | no | range 0..10000000000 | The new, increased value of the quota. |
| `AwsRegion` | string | no | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | The Amazon Web Services Region. |
| `Unit` | string | no |  | The unit of measurement. |
| `GlobalQuota` | boolean | no | model default `false` | Indicates whether the quota is global. |

### ServiceQuotaTemplateAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATED` |  |
| `DISASSOCIATED` |  |

### ServiceQuotaTemplateNotInUseException

- Kind: structure (error, client, HTTP 400)
- The quota request template is not associated with your organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Tag

- Kind: structure
- A complex data type that contains a tag key and tag value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A string that contains a tag key. The string length should be between 1 and 128 characters. Valid characters include a-z, A-Z, 0-9, space, and the special characters \_ - . : / = + @. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A string that contains an optional tag value. The string length should be between 0 and 256 characters. Valid characters include a-z, A-Z, 0-9, space, and the special characters \_ - . : / = + @. |

### TagPolicyViolationException

- Kind: structure (error, client, HTTP 401)
- The specified tag is a reserved word and cannot be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TemplatesNotAvailableInRegionException

- Kind: structure (error, client, HTTP 404)
- The Service Quotas template is not available in this Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- Due to throttling, the request was denied. Slow down the rate of request calls, or request an increase for this quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- You've exceeded the number of tags allowed for a resource. For more information, see [Tag restrictions](https://docs.aws.amazon.com/servicequotas/latest/userguide/sq-tagging.html#sq-tagging-restrictions) in the Service Quotas User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-quotas/service/2019-06-24/service-quotas-2019-06-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
