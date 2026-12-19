---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-quotas/service/2019-06-24/service-quotas-2019-06-24.json
---

# Service Quotas operations (service-quotas)

## Signature / Usage

Operations of `service-quotas` (sdkId `Service Quotas`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateServiceQuotaTemplate`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: ServiceQuotasV20190624.AssociateServiceQuotaTemplate
```

## Options / Props

### `AssociateServiceQuotaTemplate`

- Associates your quota request template with your organization. When a new Amazon Web Services account is created in your organization, the quota increase requests in the template are automatically applied to the account. You can add a quota increase request for any adjustable quota to your template.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.AssociateServiceQuotaTemplate`
- CLI: `aws service-quotas associate-service-quota-template`
- boto3: `associate_service_quota_template` (client `service-quotas`)
- IAM actions: `servicequotas:AssociateServiceQuotaTemplate`

Request (`AssociateServiceQuotaTemplateRequest`):

(no members)

Response (`AssociateServiceQuotaTemplateResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSServiceAccessNotEnabledException`](shapes-1.md#awsserviceaccessnotenabledexception), [`DependencyAccessDeniedException`](shapes-1.md#dependencyaccessdeniedexception), [`NoAvailableOrganizationException`](shapes-1.md#noavailableorganizationexception), [`OrganizationNotInAllFeaturesModeException`](shapes-1.md#organizationnotinallfeaturesmodeexception), [`ServiceException`](shapes-1.md#serviceexception), [`TemplatesNotAvailableInRegionException`](shapes-1.md#templatesnotavailableinregionexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateSupportCase`

- Creates a Support case for an existing quota increase request. This call only creates a Support case if the request has a `Pending` status.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.CreateSupportCase`
- CLI: `aws service-quotas create-support-case`
- boto3: `create_support_case` (client `service-quotas`)
- IAM actions: `servicequotas:CreateSupportCase`

Request (`CreateSupportCaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | yes | length 1..128; pattern `^[0-9a-zA-Z][a-zA-Z0-9-]{1,128}$` | The ID of the pending quota increase request for which you want to open a Support case. |

Response (`CreateSupportCaseResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DependencyAccessDeniedException`](shapes-1.md#dependencyaccessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteServiceQuotaIncreaseRequestFromTemplate`

- Deletes the quota increase request for the specified quota from your quota request template.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.DeleteServiceQuotaIncreaseRequestFromTemplate`
- CLI: `aws service-quotas delete-service-quota-increase-request-from-template`
- boto3: `delete_service_quota_increase_request_from_template` (client `service-quotas`)
- IAM actions: `servicequotas:DeleteServiceQuotaIncreaseRequestFromTemplate`

Request (`DeleteServiceQuotaIncreaseRequestFromTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `QuotaCode` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |
| `AwsRegion` | string | yes | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the Amazon Web Services Region for which the request was made. |

Response (`DeleteServiceQuotaIncreaseRequestFromTemplateResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSServiceAccessNotEnabledException`](shapes-1.md#awsserviceaccessnotenabledexception), [`DependencyAccessDeniedException`](shapes-1.md#dependencyaccessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoAvailableOrganizationException`](shapes-1.md#noavailableorganizationexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TemplatesNotAvailableInRegionException`](shapes-1.md#templatesnotavailableinregionexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DisassociateServiceQuotaTemplate`

- Disables your quota request template. After a template is disabled, the quota increase requests in the template are not applied to new Amazon Web Services accounts in your organization. Disabling a quota request template does not apply its quota increase requests.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.DisassociateServiceQuotaTemplate`
- CLI: `aws service-quotas disassociate-service-quota-template`
- boto3: `disassociate_service_quota_template` (client `service-quotas`)
- IAM actions: `servicequotas:DisassociateServiceQuotaTemplate`

Request (`DisassociateServiceQuotaTemplateRequest`):

(no members)

Response (`DisassociateServiceQuotaTemplateResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSServiceAccessNotEnabledException`](shapes-1.md#awsserviceaccessnotenabledexception), [`DependencyAccessDeniedException`](shapes-1.md#dependencyaccessdeniedexception), [`NoAvailableOrganizationException`](shapes-1.md#noavailableorganizationexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaTemplateNotInUseException`](shapes-1.md#servicequotatemplatenotinuseexception), [`TemplatesNotAvailableInRegionException`](shapes-1.md#templatesnotavailableinregionexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetAWSDefaultServiceQuota`

- Retrieves the default value for the specified quota. The default value does not reflect any quota increases.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.GetAWSDefaultServiceQuota`
- CLI: `aws service-quotas get-aws-default-service-quota`
- boto3: `get_aws_default_service_quota` (client `service-quotas`)
- IAM actions: `servicequotas:GetAWSDefaultServiceQuota`

Request (`GetAWSDefaultServiceQuotaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `QuotaCode` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |

Response (`GetAWSDefaultServiceQuotaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Quota` | [ServiceQuota](shapes-1.md#servicequota) |  | Information about the quota. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetAssociationForServiceQuotaTemplate`

- Retrieves the status of the association for the quota request template.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.GetAssociationForServiceQuotaTemplate`
- CLI: `aws service-quotas get-association-for-service-quota-template`
- boto3: `get_association_for_service_quota_template` (client `service-quotas`)
- IAM actions: `servicequotas:GetAssociationForServiceQuotaTemplate`

Request (`GetAssociationForServiceQuotaTemplateRequest`):

(no members)

Response (`GetAssociationForServiceQuotaTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceQuotaTemplateAssociationStatus` | [ServiceQuotaTemplateAssociationStatus](shapes-1.md#servicequotatemplateassociationstatus) |  | The association status. If the status is `ASSOCIATED`, the quota increase requests in the template are automatically applied to new Amazon Web Services accounts in your organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSServiceAccessNotEnabledException`](shapes-1.md#awsserviceaccessnotenabledexception), [`DependencyAccessDeniedException`](shapes-1.md#dependencyaccessdeniedexception), [`NoAvailableOrganizationException`](shapes-1.md#noavailableorganizationexception), [`ServiceException`](shapes-1.md#serviceexception), [`ServiceQuotaTemplateNotInUseException`](shapes-1.md#servicequotatemplatenotinuseexception), [`TemplatesNotAvailableInRegionException`](shapes-1.md#templatesnotavailableinregionexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetAutoManagementConfiguration`

- Retrieves information about your [Service Quotas Automatic Management](https://docs.aws.amazon.com/servicequotas/latest/userguide/automatic-management.html) configuration. Automatic Management monitors your Service Quotas utilization and notifies you before you run out of your allocated quotas.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.GetAutoManagementConfiguration`
- CLI: `aws service-quotas get-auto-management-configuration`
- boto3: `get_auto_management_configuration` (client `service-quotas`)
- IAM actions: `servicequotas:GetAutoManagementConfiguration`

Request (`GetAutoManagementConfigurationRequest`):

(no members)

Response (`GetAutoManagementConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OptInLevel` | [OptInLevel](shapes-1.md#optinlevel) |  | Information on the opt-in level for Automatic Management. Only Amazon Web Services account level is supported. |
| `OptInType` | [OptInType](shapes-1.md#optintype) |  | Information on the opt-in type for Automatic Management. There are two modes: Notify only and Notify and Auto-Adjust. Currently, only NotifyOnly is available. |
| `NotificationArn` | string | length 1..1011; pattern `^arn:aws(-[\w]+)*:*:.+:[0-9]{12}:.+$` | The [User Notifications](https://docs.aws.amazon.com/notifications/latest/userguide/resource-level-permissions.html#rlp-table) Amazon Resource Name (ARN) for Automatic Management notifications. |
| `OptInStatus` | [OptInStatus](shapes-1.md#optinstatus) |  | Status on whether Automatic Management is started or stopped. |
| `ExclusionList` | map<string, list<[QuotaInfo](shapes-1.md#quotainfo)>> |  | List of Amazon Web Services services excluded from Automatic Management. You won't be notified of Service Quotas utilization for Amazon Web Services services added to the Automatic Management exclusion list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetQuotaUtilizationReport`

- Retrieves the quota utilization report for your Amazon Web Services account. This operation returns paginated results showing your quota usage across all Amazon Web Services services, sorted by utilization percentage in descending order (highest utilization first).<br>You must first initiate a report using the `StartQuotaUtilizationReport` operation. The report generation process is asynchronous and may take several seconds to complete. Poll this operation periodically to check the status and retrieve results when the report is ready.<br>Each report contains up to 1,000 quota records per page. Use the `NextToken` parameter to retrieve additional pages of results. Reports are automatically deleted after 15 minutes.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.GetQuotaUtilizationReport`
- CLI: `aws service-quotas get-quota-utilization-report`
- boto3: `get_quota_utilization_report` (client `service-quotas`)
- IAM actions: `servicequotas:GetQuotaUtilizationReport`

Request (`GetQuotaUtilizationReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportId` | string | yes | length 1..128; pattern `^[0-9a-zA-Z][a-zA-Z0-9-]{1,128}$` | The unique identifier for the quota utilization report. This identifier is returned by the `StartQuotaUtilizationReport` operation. |
| `NextToken` | string | no | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | A token that indicates the next page of results to retrieve. This token is returned in the response when there are more results available. Omit this parameter for the first request. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return per page. The default value is 1,000 and the maximum allowed value is 1,000. |

Response (`GetQuotaUtilizationReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReportId` | string | length 1..128; pattern `^[0-9a-zA-Z][a-zA-Z0-9-]{1,128}$` | The unique identifier for the quota utilization report. |
| `Status` | [ReportStatus](shapes-1.md#reportstatus) |  | The current status of the report generation. Possible values are:<br>- `PENDING` - The report generation is in progress. Retry this operation after a few seconds.<br>- `IN_PROGRESS` - The report is being processed. Continue polling until the status changes to `COMPLETED`.<br>- `COMPLETED` - The report is ready and quota utilization data is available in the response.<br>- `FAILED` - The report generation failed. Check the `ErrorCode` and `ErrorMessage` fields for details. |
| `GeneratedAt` | timestamp |  | The timestamp when the report was generated, in ISO 8601 format. |
| `TotalCount` | integer | range 0..2147483647 | The total number of quotas included in the report across all pages. |
| `Quotas` | list<[QuotaUtilizationInfo](shapes-1.md#quotautilizationinfo)> | length 0..1000 | A list of quota utilization records, sorted by utilization percentage in descending order. Each record includes the quota code, service code, service name, quota name, namespace, utilization percentage, default value, applied value, and whether the quota is adjustable. Up to 1,000 records are returned per page. |
| `NextToken` | string | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | A token that indicates more results are available. Include this token in the next request to retrieve the next page of results. If this field is not present, you have retrieved all available results. |
| `ErrorCode` | string | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9]*$` | An error code indicating the reason for failure when the report status is `FAILED`. This field is only present when the status is `FAILED`. |
| `ErrorMessage` | string | length 0..1024; pattern `^.*$` | A detailed error message describing the failure when the report status is `FAILED`. This field is only present when the status is `FAILED`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetRequestedServiceQuotaChange`

- Retrieves information about the specified quota increase request.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.GetRequestedServiceQuotaChange`
- CLI: `aws service-quotas get-requested-service-quota-change`
- boto3: `get_requested_service_quota_change` (client `service-quotas`)
- IAM actions: `servicequotas:GetRequestedServiceQuotaChange`

Request (`GetRequestedServiceQuotaChangeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | yes | length 1..128; pattern `^[0-9a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the ID of the quota increase request. |

Response (`GetRequestedServiceQuotaChangeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestedQuota` | [RequestedServiceQuotaChange](shapes-1.md#requestedservicequotachange) |  | Information about the quota increase request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetServiceQuota`

- Retrieves the applied quota value for the specified account-level or resource-level quota. For some quotas, only the default values are available. If the applied quota value is not available for a quota, the quota is not retrieved.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.GetServiceQuota`
- CLI: `aws service-quotas get-service-quota`
- boto3: `get_service_quota` (client `service-quotas`)
- IAM actions: `servicequotas:GetServiceQuota`

Request (`GetServiceQuotaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `QuotaCode` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |
| `ContextId` | string | no |  | Specifies the resource with an Amazon Resource Name (ARN). |

Response (`GetServiceQuotaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Quota` | [ServiceQuota](shapes-1.md#servicequota) |  | Information about the quota. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetServiceQuotaIncreaseRequestFromTemplate`

- Retrieves information about the specified quota increase request in your quota request template.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.GetServiceQuotaIncreaseRequestFromTemplate`
- CLI: `aws service-quotas get-service-quota-increase-request-from-template`
- boto3: `get_service_quota_increase_request_from_template` (client `service-quotas`)
- IAM actions: `servicequotas:GetServiceQuotaIncreaseRequestFromTemplate`

Request (`GetServiceQuotaIncreaseRequestFromTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `QuotaCode` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |
| `AwsRegion` | string | yes | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the Amazon Web Services Region for which you made the request. |

Response (`GetServiceQuotaIncreaseRequestFromTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceQuotaIncreaseRequestInTemplate` | [ServiceQuotaIncreaseRequestInTemplate](shapes-1.md#servicequotaincreaserequestintemplate) |  | Information about the quota increase request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSServiceAccessNotEnabledException`](shapes-1.md#awsserviceaccessnotenabledexception), [`DependencyAccessDeniedException`](shapes-1.md#dependencyaccessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoAvailableOrganizationException`](shapes-1.md#noavailableorganizationexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TemplatesNotAvailableInRegionException`](shapes-1.md#templatesnotavailableinregionexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListAWSDefaultServiceQuotas`

- Lists the default values for the quotas for the specified Amazon Web Services service. A default value does not reflect any quota increases.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.ListAWSDefaultServiceQuotas`
- CLI: `aws service-quotas list-aws-default-service-quotas`
- boto3: `list_aws_default_service_quotas` (client `service-quotas`)
- IAM actions: `servicequotas:ListAWSDefaultServiceQuotas`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Quotas`, pageSize `MaxResults`

Request (`ListAWSDefaultServiceQuotasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `NextToken` | string | no | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | Specifies a value for receiving additional results after you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..100 | Specifies the maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListAWSDefaultServiceQuotasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |
| `Quotas` | list<[ServiceQuota](shapes-1.md#servicequota)> |  | Information about the quotas. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListRequestedServiceQuotaChangeHistory`

- Retrieves the quota increase requests for the specified Amazon Web Services service. Filter responses to return quota requests at either the account level, resource level, or all levels. Responses include any open or closed requests within 90 days.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.ListRequestedServiceQuotaChangeHistory`
- CLI: `aws service-quotas list-requested-service-quota-change-history`
- boto3: `list_requested_service_quota_change_history` (client `service-quotas`)
- IAM actions: `servicequotas:ListRequestedServiceQuotaChangeHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RequestedQuotas`, pageSize `MaxResults`

Request (`ListRequestedServiceQuotaChangeHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `Status` | [RequestStatus](shapes-1.md#requeststatus) | no |  | Specifies that you want to filter the results to only the requests with the matching status. |
| `NextToken` | string | no | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | Specifies a value for receiving additional results after you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..100 | Specifies the maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `QuotaRequestedAtLevel` | [AppliedLevelEnum](shapes-1.md#appliedlevelenum) | no |  | Filters the response to return quota requests for the `ACCOUNT`, `RESOURCE`, or `ALL` levels. `ACCOUNT` is the default. |

Response (`ListRequestedServiceQuotaChangeHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |
| `RequestedQuotas` | list<[RequestedServiceQuotaChange](shapes-1.md#requestedservicequotachange)> |  | Information about the quota increase requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListRequestedServiceQuotaChangeHistoryByQuota`

- Retrieves the quota increase requests for the specified quota. Filter responses to return quota requests at either the account level, resource level, or all levels.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.ListRequestedServiceQuotaChangeHistoryByQuota`
- CLI: `aws service-quotas list-requested-service-quota-change-history-by-quota`
- boto3: `list_requested_service_quota_change_history_by_quota` (client `service-quotas`)
- IAM actions: `servicequotas:ListRequestedServiceQuotaChangeHistoryByQuota`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RequestedQuotas`, pageSize `MaxResults`

Request (`ListRequestedServiceQuotaChangeHistoryByQuotaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `QuotaCode` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |
| `Status` | [RequestStatus](shapes-1.md#requeststatus) | no |  | Specifies that you want to filter the results to only the requests with the matching status. |
| `NextToken` | string | no | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | Specifies a value for receiving additional results after you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..100 | Specifies the maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `QuotaRequestedAtLevel` | [AppliedLevelEnum](shapes-1.md#appliedlevelenum) | no |  | Filters the response to return quota requests for the `ACCOUNT`, `RESOURCE`, or `ALL` levels. `ACCOUNT` is the default. |

Response (`ListRequestedServiceQuotaChangeHistoryByQuotaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |
| `RequestedQuotas` | list<[RequestedServiceQuotaChange](shapes-1.md#requestedservicequotachange)> |  | Information about the quota increase requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListServiceQuotaIncreaseRequestsInTemplate`

- Lists the quota increase requests in the specified quota request template.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.ListServiceQuotaIncreaseRequestsInTemplate`
- CLI: `aws service-quotas list-service-quota-increase-requests-in-template`
- boto3: `list_service_quota_increase_requests_in_template` (client `service-quotas`)
- IAM actions: `servicequotas:ListServiceQuotaIncreaseRequestsInTemplate`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ServiceQuotaIncreaseRequestInTemplateList`, pageSize `MaxResults`

Request (`ListServiceQuotaIncreaseRequestsInTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | no | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `AwsRegion` | string | no | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the Amazon Web Services Region for which you made the request. |
| `NextToken` | string | no | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | Specifies a value for receiving additional results after you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..100 | Specifies the maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListServiceQuotaIncreaseRequestsInTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceQuotaIncreaseRequestInTemplateList` | list<[ServiceQuotaIncreaseRequestInTemplate](shapes-1.md#servicequotaincreaserequestintemplate)> |  | Information about the quota increase requests. |
| `NextToken` | string | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSServiceAccessNotEnabledException`](shapes-1.md#awsserviceaccessnotenabledexception), [`DependencyAccessDeniedException`](shapes-1.md#dependencyaccessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoAvailableOrganizationException`](shapes-1.md#noavailableorganizationexception), [`ServiceException`](shapes-1.md#serviceexception), [`TemplatesNotAvailableInRegionException`](shapes-1.md#templatesnotavailableinregionexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListServiceQuotas`

- Lists the applied quota values for the specified Amazon Web Services service. For some quotas, only the default values are available. If the applied quota value is not available for a quota, the quota is not retrieved. Filter responses to return applied quota values at either the account level, resource level, or all levels.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.ListServiceQuotas`
- CLI: `aws service-quotas list-service-quotas`
- boto3: `list_service_quotas` (client `service-quotas`)
- IAM actions: `servicequotas:ListServiceQuotas`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Quotas`, pageSize `MaxResults`

Request (`ListServiceQuotasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `NextToken` | string | no | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | Specifies a value for receiving additional results after you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..100 | Specifies the maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `QuotaCode` | string | no | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |
| `QuotaAppliedAtLevel` | [AppliedLevelEnum](shapes-1.md#appliedlevelenum) | no |  | Filters the response to return applied quota values for the `ACCOUNT`, `RESOURCE`, or `ALL` levels. `ACCOUNT` is the default. |

Response (`ListServiceQuotasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |
| `Quotas` | list<[ServiceQuota](shapes-1.md#servicequota)> |  | Information about the quotas. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListServices`

- Lists the names and codes for the Amazon Web Services services integrated with Service Quotas.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.ListServices`
- CLI: `aws service-quotas list-services`
- boto3: `list_services` (client `service-quotas`)
- IAM actions: `servicequotas:ListServices`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Services`, pageSize `MaxResults`

Request (`ListServicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | Specifies a value for receiving additional results after you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..100 | Specifies the maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListServicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[a-zA-Z0-9/+]*={0,2}$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |
| `Services` | list<[ServiceInfo](shapes-1.md#serviceinfo)> |  | The list of the Amazon Web Services service names and service codes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTagsForResource`

- Returns a list of the tags assigned to the specified applied quota.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.ListTagsForResource`
- CLI: `aws service-quotas list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `service-quotas`)
- IAM actions: `servicequotas:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:*:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) for the applied quota for which you want to list tags. You can get this information by using the Service Quotas console, or by listing the quotas using the [list-service-quotas](https://docs.aws.amazon.com/cli/latest/reference/service-quotas/list-service-quotas.html) CLI command or the [ListServiceQuotas](https://docs.aws.amazon.com/servicequotas/2019-06-24/apireference/API_ListServiceQuotas.html) Amazon Web Services API operation. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | A complex data type that contains zero or more tag elements. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutServiceQuotaIncreaseRequestIntoTemplate`

- Adds a quota increase request to your quota request template.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.PutServiceQuotaIncreaseRequestIntoTemplate`
- CLI: `aws service-quotas put-service-quota-increase-request-into-template`
- boto3: `put_service_quota_increase_request_into_template` (client `service-quotas`)
- IAM actions: `servicequotas:PutServiceQuotaIncreaseRequestIntoTemplate`

Request (`PutServiceQuotaIncreaseRequestIntoTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuotaCode` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |
| `ServiceCode` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `AwsRegion` | string | yes | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the Amazon Web Services Region to which the template applies. |
| `DesiredValue` | double | yes | range 0..10000000000 | Specifies the new, increased value for the quota. |

Response (`PutServiceQuotaIncreaseRequestIntoTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceQuotaIncreaseRequestInTemplate` | [ServiceQuotaIncreaseRequestInTemplate](shapes-1.md#servicequotaincreaserequestintemplate) |  | Information about the quota increase request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSServiceAccessNotEnabledException`](shapes-1.md#awsserviceaccessnotenabledexception), [`DependencyAccessDeniedException`](shapes-1.md#dependencyaccessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoAvailableOrganizationException`](shapes-1.md#noavailableorganizationexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`QuotaExceededException`](shapes-1.md#quotaexceededexception), [`ServiceException`](shapes-1.md#serviceexception), [`TemplatesNotAvailableInRegionException`](shapes-1.md#templatesnotavailableinregionexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `RequestServiceQuotaIncrease`

- Submits a quota increase request for the specified quota at the account or resource level.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.RequestServiceQuotaIncrease`
- CLI: `aws service-quotas request-service-quota-increase`
- boto3: `request_service_quota_increase` (client `service-quotas`)
- IAM actions: `servicequotas:RequestServiceQuotaIncrease`

Request (`RequestServiceQuotaIncreaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes | length 1..63; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,63}$` | Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the ListServices operation. |
| `QuotaCode` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-]{1,128}$` | Specifies the quota identifier. To find the quota code for a specific quota, use the ListServiceQuotas operation, and look for the `QuotaCode` response in the output for the quota you want. |
| `DesiredValue` | double | yes | range 0..10000000000 | Specifies the new, increased value for the quota. |
| `ContextId` | string | no |  | Specifies the resource with an Amazon Resource Name (ARN). |
| `SupportCaseAllowed` | boolean | no |  | Specifies if an Amazon Web Services Support case can be opened for the quota increase request. This parameter is optional.<br>By default, this flag is set to `True` and Amazon Web Services may create a support case for some quota increase requests. You can set this flag to `False` if you do not want a support case created when you request a quota increase. If you set the flag to `False`, Amazon Web Services does not open a support case and updates the request status to `Not approved`. |

Response (`RequestServiceQuotaIncreaseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestedQuota` | [RequestedServiceQuotaChange](shapes-1.md#requestedservicequotachange) |  | Information about the quota increase request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DependencyAccessDeniedException`](shapes-1.md#dependencyaccessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`QuotaExceededException`](shapes-1.md#quotaexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StartAutoManagement`

- Starts [Service Quotas Automatic Management](https://docs.aws.amazon.com/servicequotas/latest/userguide/automatic-management.html) for an Amazon Web Services account, including notification preferences and excluded quotas configurations. Automatic Management monitors your Service Quotas utilization and notifies you before you run out of your allocated quotas.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.StartAutoManagement`
- CLI: `aws service-quotas start-auto-management`
- boto3: `start_auto_management` (client `service-quotas`)
- IAM actions: `servicequotas:StartAutoManagement`

Request (`StartAutoManagementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptInLevel` | [OptInLevel](shapes-1.md#optinlevel) | yes |  | Sets the opt-in level for Automatic Management. Only Amazon Web Services account level is supported. |
| `OptInType` | [OptInType](shapes-1.md#optintype) | yes |  | Sets the opt-in type for Automatic Management. There are two modes: Notify only and Notify and Auto-Adjust. Currently, only NotifyOnly is available. |
| `NotificationArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:*:.+:[0-9]{12}:.+$` | The [User Notifications](https://docs.aws.amazon.com/notifications/latest/userguide/resource-level-permissions.html#rlp-table) Amazon Resource Name (ARN) for Automatic Management notifications. |
| `ExclusionList` | map<string, list<string>> | no |  | List of Amazon Web Services services excluded from Automatic Management. You won't be notified of Service Quotas utilization for Amazon Web Services services added to the Automatic Management exclusion list. |

Response (`StartAutoManagementResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StartQuotaUtilizationReport`

- Initiates the generation of a quota utilization report for your Amazon Web Services account. This asynchronous operation analyzes your quota usage across all Amazon Web Services services and returns a unique report identifier that you can use to retrieve the results.<br>The report generation process may take several seconds to complete, depending on the number of quotas in your account. Use the `GetQuotaUtilizationReport` operation to check the status and retrieve the results when the report is ready.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.StartQuotaUtilizationReport`
- CLI: `aws service-quotas start-quota-utilization-report`
- boto3: `start_quota_utilization_report` (client `service-quotas`)
- IAM actions: `servicequotas:StartQuotaUtilizationReport`

Request (`StartQuotaUtilizationReportRequest`):

(no members)

Response (`StartQuotaUtilizationReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReportId` | string | length 1..128; pattern `^[0-9a-zA-Z][a-zA-Z0-9-]{1,128}$` | A unique identifier for the quota utilization report. Use this identifier with the `GetQuotaUtilizationReport` operation to retrieve the report results. |
| `Status` | [ReportStatus](shapes-1.md#reportstatus) |  | The current status of the report generation. The status will be `PENDING` when the report is first initiated. |
| `Message` | string | length 0..350; pattern `^.{0,350}$` | An optional message providing additional information about the report generation status. This field may contain details about the report initiation or indicate if an existing recent report is being reused. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StopAutoManagement`

- Stops [Service Quotas Automatic Management](https://docs.aws.amazon.com/servicequotas/latest/userguide/automatic-management.html) for an Amazon Web Services account and removes all associated configurations. Automatic Management monitors your Service Quotas utilization and notifies you before you run out of your allocated quotas.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.StopAutoManagement`
- CLI: `aws service-quotas stop-auto-management`
- boto3: `stop_auto_management` (client `service-quotas`)
- IAM actions: `servicequotas:StopAutoManagement`

Request (`StopAutoManagementRequest`):

(no members)

Response (`StopAutoManagementResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `TagResource`

- Adds tags to the specified applied quota. You can include one or more tags to add to the quota.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.TagResource`
- CLI: `aws service-quotas tag-resource`
- boto3: `tag_resource` (client `service-quotas`)
- IAM actions: `servicequotas:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:*:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) for the applied quota. You can get this information by using the Service Quotas console, or by listing the quotas using the [list-service-quotas](https://docs.aws.amazon.com/cli/latest/reference/service-quotas/list-service-quotas.html) CLI command or the [ListServiceQuotas](https://docs.aws.amazon.com/servicequotas/2019-06-24/apireference/API_ListServiceQuotas.html) Amazon Web Services API operation. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1.. | The tags that you want to add to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagResource`

- Removes tags from the specified applied quota. You can specify one or more tags to remove.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.UntagResource`
- CLI: `aws service-quotas untag-resource`
- boto3: `untag_resource` (client `service-quotas`)
- IAM actions: `servicequotas:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:*:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) for the applied quota that you want to untag. You can get this information by using the Service Quotas console, or by listing the quotas using the [list-service-quotas](https://docs.aws.amazon.com/cli/latest/reference/service-quotas/list-service-quotas.html) CLI command or the [ListServiceQuotas](https://docs.aws.amazon.com/servicequotas/2019-06-24/apireference/API_ListServiceQuotas.html) Amazon Web Services API operation. |
| `TagKeys` | list<string> | yes |  | The keys of the tags that you want to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateAutoManagement`

- Updates your [Service Quotas Automatic Management](https://docs.aws.amazon.com/servicequotas/latest/userguide/automatic-management.html) configuration, including notification preferences and excluded quotas. Automatic Management monitors your Service Quotas utilization and notifies you before you run out of your allocated quotas.
- HTTP: `POST /` with `X-Amz-Target: ServiceQuotasV20190624.UpdateAutoManagement`
- CLI: `aws service-quotas update-auto-management`
- boto3: `update_auto_management` (client `service-quotas`)
- IAM actions: `servicequotas:UpdateAutoManagement`

Request (`UpdateAutoManagementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptInType` | [OptInType](shapes-1.md#optintype) | no |  | Information on the opt-in type for your Automatic Management configuration. There are two modes: Notify only and Notify and Auto-Adjust. Currently, only NotifyOnly is available. |
| `NotificationArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:*:.+:[0-9]{12}:.+$` | The [User Notifications](https://docs.aws.amazon.com/notifications/latest/userguide/resource-level-permissions.html#rlp-table) Amazon Resource Name (ARN) for Automatic Management notifications you want to update. |
| `ExclusionList` | map<string, list<string>> | no |  | List of Amazon Web Services services you want to exclude from Automatic Management. You won't be notified of Service Quotas utilization for Amazon Web Services services added to the Automatic Management exclusion list. |

Response (`UpdateAutoManagementResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`NoSuchResourceException`](shapes-1.md#nosuchresourceexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-quotas/service/2019-06-24/service-quotas-2019-06-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-quotas.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/service-quotas/2019-06-24/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/service-quotas/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
