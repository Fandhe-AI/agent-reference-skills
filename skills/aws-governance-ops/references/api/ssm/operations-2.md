---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json
---

# Amazon Simple Systems Manager (SSM) operations (ssm) (part 2/3)

## Signature / Usage

Operations of `ssm` (sdkId `SSM`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DescribeMaintenanceWindows`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonSSM.DescribeMaintenanceWindows
```

## Options / Props

### `DescribeMaintenanceWindows`

- Retrieves the maintenance windows in an Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeMaintenanceWindows`
- CLI: `aws ssm describe-maintenance-windows`
- boto3: `describe_maintenance_windows` (client `ssm`)
- IAM actions: `ssm:DescribeMaintenanceWindows`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `WindowIdentities`, pageSize `MaxResults`

Request (`DescribeMaintenanceWindowsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[MaintenanceWindowFilter](shapes-2.md#maintenancewindowfilter)> | no | length 0..5 | Optional filters used to narrow down the scope of the returned maintenance windows. Supported filter keys are `Name` and `Enabled`. For example, `Name=MyMaintenanceWindow` and `Enabled=True`. |
| `MaxResults` | integer | no | range 10..100 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeMaintenanceWindowsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowIdentities` | list<[MaintenanceWindowIdentity](shapes-2.md#maintenancewindowidentity)> |  | Information about the maintenance windows. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeMaintenanceWindowsForTarget`

- Retrieves information about the maintenance window targets or tasks that a managed node is associated with.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeMaintenanceWindowsForTarget`
- CLI: `aws ssm describe-maintenance-windows-for-target`
- boto3: `describe_maintenance_windows_for_target` (client `ssm`)
- IAM actions: `ssm:DescribeMaintenanceWindowsForTarget`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `WindowIdentities`, pageSize `MaxResults`

Request (`DescribeMaintenanceWindowsForTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Targets` | list<[Target](shapes-4.md#target)> | yes | length 0..5 | The managed node ID or key-value pair to retrieve information about. |
| `ResourceType` | [MaintenanceWindowResourceType](shapes-2.md#maintenancewindowresourcetype) | yes |  | The type of resource you want to retrieve information about. For example, `INSTANCE`. |
| `MaxResults` | integer | no | range 1.. | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribeMaintenanceWindowsForTargetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowIdentities` | list<[MaintenanceWindowIdentityForTarget](shapes-2.md#maintenancewindowidentityfortarget)> |  | Information about the maintenance window targets and tasks a managed node is associated with. |
| `NextToken` | string |  | The token for the next set of items to return. (You use this token in the next call.) |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeOpsItems`

- Query a set of OpsItems. You must have permission in Identity and Access Management (IAM) to query a list of OpsItems. For more information, see [Set up OpsCenter](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-setup.html) in the Amazon Web Services Systems Manager User Guide.<br>Operations engineers and IT professionals use Amazon Web Services Systems Manager OpsCenter to view, investigate, and remediate operational issues impacting the performance and health of their Amazon Web Services resources. For more information, see [Amazon Web Services Systems Manager OpsCenter](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeOpsItems`
- CLI: `aws ssm describe-ops-items`
- boto3: `describe_ops_items` (client `ssm`)
- IAM actions: `ssm:DescribeOpsItems`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OpsItemSummaries`, pageSize `MaxResults`

Request (`DescribeOpsItemsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsItemFilters` | list<[OpsItemFilter](shapes-2.md#opsitemfilter)> | no |  | One or more filters to limit the response.<br>- Key: CreatedTime<br>Operations: GreaterThan, LessThan<br>- Key: LastModifiedBy<br>Operations: Contains, Equals<br>- Key: LastModifiedTime<br>Operations: GreaterThan, LessThan<br>- Key: Priority<br>Operations: Equals<br>- Key: Source<br>Operations: Contains, Equals<br>- Key: Status<br>Operations: Equals<br>- Key: Title\*<br>Operations: Equals,Contains<br>- Key: OperationalData\*\*<br>Operations: Equals<br>- Key: OperationalDataKey<br>Operations: Equals<br>- Key: OperationalDataValue<br>Operations: Equals, Contains<br>- Key: OpsItemId<br>Operations: Equals<br>- Key: ResourceId<br>Operations: Contains<br>- Key: AutomationId<br>Operations: Equals<br>- Key: AccountId<br>Operations: Equals<br>\*The Equals operator for Title matches the first 100 characters. If you specify more than 100 characters, they system returns an error that the filter value exceeds the length limit.<br>\*\*If you filter the response by using the OperationalData operator, specify a key-value pair by using the following JSON format: {"key":"key_name","value":"a_value"} |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |

Response (`DescribeOpsItemsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |
| `OpsItemSummaries` | list<[OpsItemSummary](shapes-2.md#opsitemsummary)> |  | A list of OpsItems. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeParameters`

- Lists the parameters in your Amazon Web Services account or the parameters shared with you when you enable the [Shared](https://docs.aws.amazon.com/systems-manager/latest/APIReference/API_DescribeParameters.html#systemsmanager-DescribeParameters-request-Shared) option.<br>Request results are returned on a best-effort basis. If you specify `MaxResults` in the request, the response includes information up to the limit specified. The number of items returned, however, can be between zero and the value of `MaxResults`. If the service reaches an internal limit while processing the results, it stops the operation and returns the matching values up to that point and a `NextToken`. You can specify the `NextToken` in a subsequent call to get the next set of results.<br>Parameter names can't contain spaces. The service removes any spaces specified for the beginning or end of a parameter name. If the specified name for a parameter contains spaces between characters, the request fails with a `ValidationException` error.<br>Important:<br>If you change the KMS key alias for the KMS key used to encrypt a parameter, then you must also update the key alias the parameter uses to reference KMS. Otherwise, `DescribeParameters` retrieves whatever the original key alias was referencing.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeParameters`
- CLI: `aws ssm describe-parameters`
- boto3: `describe_parameters` (client `ssm`)
- IAM actions: `ssm:DescribeParameters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeParametersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[ParametersFilter](shapes-3.md#parametersfilter)> | no |  | This data type is deprecated. Instead, use `ParameterFilters`. |
| `ParameterFilters` | list<[ParameterStringFilter](shapes-3.md#parameterstringfilter)> | no |  | Filters to limit the request results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `Shared` | boolean | no |  | Lists parameters that are shared with you.<br>Note:<br>By default when using this option, the command returns parameters that have been shared using a standard Resource Access Manager Resource Share. In order for a parameter that was shared using the PutResourcePolicy command to be returned, the associated `RAM Resource Share Created From Policy` must have been promoted to a standard Resource Share using the RAM [PromoteResourceShareCreatedFromPolicy](https://docs.aws.amazon.com/ram/latest/APIReference/API_PromoteResourceShareCreatedFromPolicy.html) API operation.<br>For more information about sharing parameters, see [Working with shared parameters](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-shared-parameters.html) in the Amazon Web Services Systems Manager User Guide. |

Response (`DescribeParametersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[ParameterMetadata](shapes-3.md#parametermetadata)> |  | Parameters returned by the request. |
| `NextToken` | string |  | The token to use when requesting the next set of items. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilterKey`](shapes-2.md#invalidfilterkey), [`InvalidFilterOption`](shapes-2.md#invalidfilteroption), [`InvalidFilterValue`](shapes-2.md#invalidfiltervalue), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribePatchBaselines`

- Lists the patch baselines in your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribePatchBaselines`
- CLI: `aws ssm describe-patch-baselines`
- boto3: `describe_patch_baselines` (client `ssm`)
- IAM actions: `ssm:DescribePatchBaselines`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BaselineIdentities`, pageSize `MaxResults`

Request (`DescribePatchBaselinesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[PatchOrchestratorFilter](shapes-3.md#patchorchestratorfilter)> | no | length 0..5 | Each element in the array is a structure containing a key-value pair.<br>Supported keys for `DescribePatchBaselines` include the following:<br>- `NAME_PREFIX`<br>Sample values: `AWS-` \| `My-`<br>- `OWNER`<br>Sample values: `AWS` \| `Self`<br>- `OPERATING_SYSTEM`<br>Sample values: `AMAZON_LINUX` \| `SUSE` \| `WINDOWS` |
| `MaxResults` | integer | no | range 1..100 | The maximum number of patch baselines to return (per page). |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribePatchBaselinesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaselineIdentities` | list<[PatchBaselineIdentity](shapes-3.md#patchbaselineidentity)> |  | An array of `PatchBaselineIdentity` elements. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribePatchGroupState`

- Returns high-level aggregated patch compliance state information for a patch group.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribePatchGroupState`
- CLI: `aws ssm describe-patch-group-state`
- boto3: `describe_patch_group_state` (client `ssm`)
- IAM actions: `ssm:DescribePatchGroupState`

Request (`DescribePatchGroupStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatchGroup` | string | yes | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the patch group whose patch snapshot should be retrieved. |

Response (`DescribePatchGroupStateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | integer | model default `0` | The number of managed nodes in the patch group. |
| `InstancesWithInstalledPatches` | integer | model default `0` | The number of managed nodes with installed patches. |
| `InstancesWithInstalledOtherPatches` | integer | model default `0` | The number of managed nodes with patches installed that aren't defined in the patch baseline. |
| `InstancesWithInstalledPendingRebootPatches` | integer |  | The number of managed nodes with patches installed by Patch Manager that haven't been rebooted after the patch installation. The status of these managed nodes is `NON_COMPLIANT`. |
| `InstancesWithInstalledRejectedPatches` | integer |  | The number of managed nodes with patches installed that are specified in a `RejectedPatches` list. Patches with a status of `INSTALLED_REJECTED` were typically installed before they were added to a `RejectedPatches` list.<br>Note:<br>If `ALLOW_AS_DEPENDENCY` is the specified option for `RejectedPatchesAction`, the value of `InstancesWithInstalledRejectedPatches` will always be `0` (zero). |
| `InstancesWithMissingPatches` | integer | model default `0` | The number of managed nodes with missing patches from the patch baseline. |
| `InstancesWithFailedPatches` | integer | model default `0` | The number of managed nodes with patches from the patch baseline that failed to install. |
| `InstancesWithNotApplicablePatches` | integer | model default `0` | The number of managed nodes with patches that aren't applicable. |
| `InstancesWithUnreportedNotApplicablePatches` | integer |  | The number of managed nodes with `NotApplicable` patches beyond the supported limit, which aren't reported by name to Inventory. Inventory is a tool in Amazon Web Services Systems Manager. |
| `InstancesWithCriticalNonCompliantPatches` | integer |  | The number of managed nodes where patches that are specified as `Critical` for compliance reporting in the patch baseline aren't installed. These patches might be missing, have failed installation, were rejected, or were installed but awaiting a required managed node reboot. The status of these managed nodes is `NON_COMPLIANT`. |
| `InstancesWithSecurityNonCompliantPatches` | integer |  | The number of managed nodes where patches that are specified as `Security` in a patch advisory aren't installed. These patches might be missing, have failed installation, were rejected, or were installed but awaiting a required managed node reboot. The status of these managed nodes is `NON_COMPLIANT`. |
| `InstancesWithOtherNonCompliantPatches` | integer |  | The number of managed nodes with patches installed that are specified as other than `Critical` or `Security` but aren't compliant with the patch baseline. The status of these managed nodes is `NON_COMPLIANT`. |
| `InstancesWithAvailableSecurityUpdates` | integer |  | The number of managed nodes for which security-related patches are available but not approved because because they didn't meet the patch baseline requirements. For example, an updated version of a patch might have been released before the specified auto-approval period was over.<br>Applies to Windows Server managed nodes only. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DescribePatchGroups`

- Lists all patch groups that have been registered with patch baselines.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribePatchGroups`
- CLI: `aws ssm describe-patch-groups`
- boto3: `describe_patch_groups` (client `ssm`)
- IAM actions: `ssm:DescribePatchGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Mappings`, pageSize `MaxResults`

Request (`DescribePatchGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of patch groups to return (per page). |
| `Filters` | list<[PatchOrchestratorFilter](shapes-3.md#patchorchestratorfilter)> | no | length 0..5 | Each element in the array is a structure containing a key-value pair.<br>Supported keys for `DescribePatchGroups` include the following:<br>- `NAME_PREFIX`<br>Sample values: `AWS-` \| `My-`.<br>- `OPERATING_SYSTEM`<br>Sample values: `AMAZON_LINUX` \| `SUSE` \| `WINDOWS` |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribePatchGroupsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Mappings` | list<[PatchGroupPatchBaselineMapping](shapes-3.md#patchgrouppatchbaselinemapping)> |  | Each entry in the array contains:<br>- `PatchGroup`: string (between 1 and 256 characters. Regex: `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$)`<br>- `PatchBaselineIdentity`: A `PatchBaselineIdentity` element. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribePatchProperties`

- Lists the properties of available patches organized by product, product family, classification, severity, and other properties of available patches. You can use the reported properties in the filters you specify in requests for operations such as CreatePatchBaseline, UpdatePatchBaseline, DescribeAvailablePatches, and DescribePatchBaselines.<br>The following section lists the properties that can be used in filters for each major operating system type:<br>AMAZON_LINUX<br>Valid properties: `PRODUCT` | `CLASSIFICATION` | `SEVERITY`<br>AMAZON_LINUX_2<br>Valid properties: `PRODUCT` | `CLASSIFICATION` | `SEVERITY`<br>AMAZON_LINUX_2023<br>Valid properties: `PRODUCT` | `CLASSIFICATION` | `SEVERITY`<br>CENTOS<br>Valid properties: `PRODUCT` | `CLASSIFICATION` | `SEVERITY`<br>DEBIAN<br>Valid properties: `PRODUCT` | `PRIORITY`<br>MACOS<br>Valid properties: `PRODUCT` | `CLASSIFICATION`<br>ORACLE_LINUX<br>Valid properties: `PRODUCT` | `CLASSIFICATION` | `SEVERITY`<br>REDHAT_ENTERPRISE_LINUX<br>Valid properties: `PRODUCT` | `CLASSIFICATION` | `SEVERITY`<br>SUSE<br>Valid properties: `PRODUCT` | `CLASSIFICATION` | `SEVERITY`<br>UBUNTU<br>Valid properties: `PRODUCT` | `PRIORITY`<br>WINDOWS<br>Valid properties: `PRODUCT` | `PRODUCT_FAMILY` | `CLASSIFICATION` | `MSRC_SEVERITY`
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribePatchProperties`
- CLI: `aws ssm describe-patch-properties`
- boto3: `describe_patch_properties` (client `ssm`)
- IAM actions: `ssm:DescribePatchProperties`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Properties`, pageSize `MaxResults`

Request (`DescribePatchPropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperatingSystem` | [OperatingSystem](shapes-2.md#operatingsystem) | yes |  | The operating system type for which to list patches. |
| `Property` | [PatchProperty](shapes-3.md#patchproperty) | yes |  | The patch property for which you want to view patch details. |
| `PatchSet` | [PatchSet](shapes-3.md#patchset) | no |  | Indicates whether to list patches for the Windows operating system or for applications released by Microsoft. Not applicable for the Linux or macOS operating systems. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`DescribePatchPropertiesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Properties` | list<map<string, string>> |  | A list of the properties for patches matching the filter request parameters. |
| `NextToken` | string |  | The token for the next set of items to return. (You use this token in the next call.) |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeSessions`

- Retrieves a list of all active sessions (both connected and disconnected) or terminated sessions from the past 30 days.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DescribeSessions`
- CLI: `aws ssm describe-sessions`
- boto3: `describe_sessions` (client `ssm`)
- IAM actions: `ssm:DescribeSessions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Sessions`, pageSize `MaxResults`

Request (`DescribeSessionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [SessionState](shapes-3.md#sessionstate) | yes |  | The session status to retrieve a list of sessions for. For example, "Active". |
| `MaxResults` | integer | no | range 1..200 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `Filters` | list<[SessionFilter](shapes-3.md#sessionfilter)> | no | length 1..6 | One or more filters to limit the type of sessions returned by the request. |

Response (`DescribeSessionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Sessions` | list<[Session](shapes-3.md#session)> |  | A list of sessions meeting the request parameters. |
| `NextToken` | string |  | The token for the next set of items to return. (You received this token from a previous call.) |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilterKey`](shapes-2.md#invalidfilterkey), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `DisassociateOpsItemRelatedItem`

- Deletes the association between an OpsItem and a related item. For example, this API operation can delete an Incident Manager incident from an OpsItem. Incident Manager is a tool in Amazon Web Services Systems Manager.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.DisassociateOpsItemRelatedItem`
- CLI: `aws ssm disassociate-ops-item-related-item`
- boto3: `disassociate_ops_item_related_item` (client `ssm`)
- IAM actions: `ssm:DisassociateOpsItemRelatedItem`

Request (`DisassociateOpsItemRelatedItemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsItemId` | string | yes | pattern `^(oi)-[0-9a-f]{12}$` | The ID of the OpsItem for which you want to delete an association between the OpsItem and a related item. |
| `AssociationId` | string | yes |  | The ID of the association for which you want to delete an association between the OpsItem and a related item. |

Response (`DisassociateOpsItemRelatedItemResponse`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsItemConflictException`](shapes-2.md#opsitemconflictexception), [`OpsItemInvalidParameterException`](shapes-2.md#opsiteminvalidparameterexception), [`OpsItemNotFoundException`](shapes-2.md#opsitemnotfoundexception), [`OpsItemRelatedItemAssociationNotFoundException`](shapes-2.md#opsitemrelateditemassociationnotfoundexception)

### `GetAccessToken`

- Returns a credentials set to be used with just-in-time node access.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetAccessToken`
- CLI: `aws ssm get-access-token`
- boto3: `get_access_token` (client `ssm`)
- IAM actions: `ssm:GetAccessToken`

Request (`GetAccessTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessRequestId` | string | yes | pattern `^(oi)-[0-9a-f]{12}$` | The ID of a just-in-time node access request. |

Response (`GetAccessTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | [Credentials](shapes-1.md#credentials) |  | The temporary security credentials which can be used to start just-in-time node access sessions. |
| `AccessRequestStatus` | [AccessRequestStatus](shapes-1.md#accessrequeststatus) |  | The status of the access request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetAutomationExecution`

- Get detailed information about a particular Automation execution.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetAutomationExecution`
- CLI: `aws ssm get-automation-execution`
- boto3: `get_automation_execution` (client `ssm`)
- IAM actions: `ssm:GetAutomationExecution`, `iam:PassRole`

Request (`GetAutomationExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomationExecutionId` | string | yes | length 36..36 | The unique identifier for an existing automation execution to examine. The execution ID is returned by StartAutomationExecution when the execution of an Automation runbook is initiated. |

Response (`GetAutomationExecutionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutomationExecution` | [AutomationExecution](shapes-4.md#automationexecution) |  | Detailed information about the current state of an automation execution. |

Errors: [`AutomationExecutionNotFoundException`](shapes-1.md#automationexecutionnotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `GetCalendarState`

- Gets the state of a Amazon Web Services Systems Manager change calendar at the current time or a specified time. If you specify a time, `GetCalendarState` returns the state of the calendar at that specific time, and returns the next time that the change calendar state will transition. If you don't specify a time, `GetCalendarState` uses the current time. Change Calendar entries have two possible states: `OPEN` or `CLOSED`.<br>If you specify more than one calendar in a request, the command returns the status of `OPEN` only if all calendars in the request are open. If one or more calendars in the request are closed, the status returned is `CLOSED`.<br>For more information about Change Calendar, a tool in Amazon Web Services Systems Manager, see [Amazon Web Services Systems Manager Change Calendar](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-change-calendar.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetCalendarState`
- CLI: `aws ssm get-calendar-state`
- boto3: `get_calendar_state` (client `ssm`)
- IAM actions: `ssm:GetCalendarState`

Request (`GetCalendarStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CalendarNames` | list<string> | yes |  | The names of Amazon Resource Names (ARNs) of the Systems Manager documents (SSM documents) that represent the calendar entries for which you want to get the state. |
| `AtTime` | string | no |  | (Optional) The specific time for which you want to get calendar state information, in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. If you don't specify a value or `AtTime`, the current time is used. |

Response (`GetCalendarStateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `State` | [CalendarState](shapes-1.md#calendarstate) |  | The state of the calendar. An `OPEN` calendar indicates that actions are allowed to proceed, and a `CLOSED` calendar indicates that actions aren't allowed to proceed. |
| `AtTime` | string |  | The time, as an [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) string, that you specified in your command. If you don't specify a time, `GetCalendarState` uses the current time. |
| `NextTransitionTime` | string |  | The time, as an [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) string, that the calendar state will change. If the current calendar state is `OPEN`, `NextTransitionTime` indicates when the calendar state changes to `CLOSED`, and vice-versa. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentType`](shapes-2.md#invaliddocumenttype), [`UnsupportedCalendarException`](shapes-4.md#unsupportedcalendarexception)

### `GetCloudConnector`

- Returns detailed information about a cloud connector.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetCloudConnector`
- CLI: `aws ssm get-cloud-connector`
- boto3: `get_cloud_connector` (client `ssm`)
- IAM actions: `ssm:GetCloudConnector`
- Read-only

Request (`GetCloudConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudConnectorId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the cloud connector to retrieve information about. |

Response (`GetCloudConnectorResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CloudConnectorArn` | string | length 20..2048; pattern `^arn:aws(-cn\|-us-gov)?:ssm:([^:]+):\d{12}:cloud-connector/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ARN of the cloud connector. |
| `DisplayName` | string | length 1..256; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | The friendly name of the cloud connector. |
| `Description` | string | length 0..1024; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | The description of the cloud connector. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z0-9-]*:iam::\d{12}:role\/[\w-\/.@+=,]{1,1017}$` | The ARN of the IAM role used by the cloud connector. |
| `Configuration` | [CloudConnectorConfiguration](shapes-1.md#cloudconnectorconfiguration) |  | The configuration details for the third-party cloud environment connection. |
| `ConfigConnectorArn` | string | length 1..512; pattern `^arn:aws(-cn\|-us-gov)?:config:([^:]+):\d{12}:connector/.+$` | The ARN of the Amazon Web Services Config connector associated with this cloud connector. This value is returned only if the cloud connector was created with an Amazon Web Services Config connector. |
| `CreatedAt` | timestamp |  | The date and time the cloud connector was created. |
| `UpdatedAt` | timestamp |  | The date and time the cloud connector was last updated. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `GetCommandInvocation`

- Returns detailed information about command execution for an invocation or plugin. The Run Command API follows an eventual consistency model, due to the distributed nature of the system supporting the API. This means that the result of an API command you run that affects your resources might not be immediately visible to all subsequent commands you run. You should keep this in mind when you carry out an API command that immediately follows a previous API command.<br>`GetCommandInvocation` only gives the execution status of a plugin in a document. To get the command execution status on a specific managed node, use ListCommandInvocations. To get the command execution status across managed nodes, use ListCommands.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetCommandInvocation`
- CLI: `aws ssm get-command-invocation`
- boto3: `get_command_invocation` (client `ssm`)
- IAM actions: `ssm:GetCommandInvocation`

Request (`GetCommandInvocationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommandId` | string | yes | length 36..36 | (Required) The parent command ID of the invocation plugin. |
| `InstanceId` | string | yes | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | (Required) The ID of the managed node targeted by the command. A managed node can be an Amazon Elastic Compute Cloud (Amazon EC2) instance, edge device, and on-premises server or VM in your hybrid environment that is configured for Amazon Web Services Systems Manager. |
| `PluginName` | string | no | length 4.. | The name of the step for which you want detailed results. If the document contains only one step, you can omit the name and details for that step. If the document contains more than one step, you must specify the name of the step for which you want to view details. Be sure to specify the name of the step, not the name of a plugin like `aws:RunShellScript`.<br>To find the `PluginName`, check the document content and find the name of the step you want details for. Alternatively, use ListCommandInvocations with the `CommandId` and `Details` parameters. The `PluginName` is the `Name` attribute of the `CommandPlugin` object in the `CommandPlugins` list. |

Response (`GetCommandInvocationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CommandId` | string | length 36..36 | The parent command ID of the invocation plugin. |
| `InstanceId` | string | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The ID of the managed node targeted by the command. A managed node can be an Amazon Elastic Compute Cloud (Amazon EC2) instance, edge device, or on-premises server or VM in your hybrid environment that is configured for Amazon Web Services Systems Manager. |
| `Comment` | string | length 0..100 | The comment text for the command. |
| `DocumentName` | string | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the document that was run. For example, `AWS-RunShellScript`. |
| `DocumentVersion` | string | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The Systems Manager document (SSM document) version used in the request. |
| `PluginName` | string | length 4.. | The name of the plugin, or step name, for which details are reported. For example, `aws:RunShellScript` is a plugin. |
| `ResponseCode` | integer | model default `0` | The error level response code for the plugin script. If the response code is `-1`, then the command hasn't started running on the managed node, or it wasn't received by the node. |
| `ExecutionStartDateTime` | string | pattern `^([\-]?\d{4}(?!\d{2}\b))((-?)((0[1-9]\|1[0-2])(\3([12]\d\|0[1-9]\|3[01]))?\|W([0-4]\d\|5[0-2])(-?[1-7])?\|(00[1-9]\|0[1-9]\d\|[12]\d{2}\|3([0-5]\d\|6[1-6])))([T\s]((([01]\d\|2[0-3])((:?)[0-5]\d)?\|24\:?00)([\.,]\d(?!:))?)?(\17[0-5]\d([\.,]\d)?)?([zZ]\|([\-])([01]\d\|2[0-3]):?([0-5]\d)?)?)?)?$` | The date and time the plugin started running. Date and time are written in ISO 8601 format. For example, June 7, 2017 is represented as 2017-06-7. The following sample Amazon Web Services CLI command uses the `InvokedBefore` filter.<br>`aws ssm list-commands --filters key=InvokedBefore,value=2017-06-07T00:00:00Z`<br>If the plugin hasn't started to run, the string is empty. |
| `ExecutionElapsedTime` | string | pattern `^([\-]?\d{4}(?!\d{2}\b))((-?)((0[1-9]\|1[0-2])(\3([12]\d\|0[1-9]\|3[01]))?\|W([0-4]\d\|5[0-2])(-?[1-7])?\|(00[1-9]\|0[1-9]\d\|[12]\d{2}\|3([0-5]\d\|6[1-6])))([T\s]((([01]\d\|2[0-3])((:?)[0-5]\d)?\|24\:?00)([\.,]\d(?!:))?)?(\17[0-5]\d([\.,]\d)?)?([zZ]\|([\-])([01]\d\|2[0-3]):?([0-5]\d)?)?)?)?$` | Duration since `ExecutionStartDateTime`. |
| `ExecutionEndDateTime` | string | pattern `^([\-]?\d{4}(?!\d{2}\b))((-?)((0[1-9]\|1[0-2])(\3([12]\d\|0[1-9]\|3[01]))?\|W([0-4]\d\|5[0-2])(-?[1-7])?\|(00[1-9]\|0[1-9]\d\|[12]\d{2}\|3([0-5]\d\|6[1-6])))([T\s]((([01]\d\|2[0-3])((:?)[0-5]\d)?\|24\:?00)([\.,]\d(?!:))?)?(\17[0-5]\d([\.,]\d)?)?([zZ]\|([\-])([01]\d\|2[0-3]):?([0-5]\d)?)?)?)?$` | The date and time the plugin finished running. Date and time are written in ISO 8601 format. For example, June 7, 2017 is represented as 2017-06-7. The following sample Amazon Web Services CLI command uses the `InvokedAfter` filter.<br>`aws ssm list-commands --filters key=InvokedAfter,value=2017-06-07T00:00:00Z`<br>If the plugin hasn't started to run, the string is empty. |
| `Status` | [CommandInvocationStatus](shapes-1.md#commandinvocationstatus) |  | The status of this invocation plugin. This status can be different than `StatusDetails`. |
| `StatusDetails` | string | length 0..100 | A detailed status of the command execution for an invocation. `StatusDetails` includes more information than `Status` because it includes states resulting from error and concurrency control parameters. `StatusDetails` can show different results than `Status`. For more information about these statuses, see [Understanding command statuses](https://docs.aws.amazon.com/systems-manager/latest/userguide/monitor-commands.html) in the Amazon Web Services Systems Manager User Guide. `StatusDetails` can be one of the following values:<br>- Pending: The command hasn't been sent to the managed node.<br>- In Progress: The command has been sent to the managed node but hasn't reached a terminal state.<br>- Delayed: The system attempted to send the command to the target, but the target wasn't available. The managed node might not be available because of network issues, because the node was stopped, or for similar reasons. The system will try to send the command again.<br>- Success: The command or plugin ran successfully. This is a terminal state.<br>- Delivery Timed Out: The command wasn't delivered to the managed node before the delivery timeout expired. Delivery timeouts don't count against the parent command's `MaxErrors` limit, but they do contribute to whether the parent command status is Success or Incomplete. This is a terminal state.<br>- Execution Timed Out: The command started to run on the managed node, but the execution wasn't complete before the timeout expired. Execution timeouts count against the `MaxErrors` limit of the parent command. This is a terminal state.<br>- Failed: The command wasn't run successfully on the managed node. For a plugin, this indicates that the result code wasn't zero. For a command invocation, this indicates that the result code for one or more plugins wasn't zero. Invocation failures count against the `MaxErrors` limit of the parent command. This is a terminal state.<br>- Cancelled: The command was terminated before it was completed. This is a terminal state.<br>- Undeliverable: The command can't be delivered to the managed node. The node might not exist or might not be responding. Undeliverable invocations don't count against the parent command's `MaxErrors` limit and don't contribute to whether the parent command status is Success or Incomplete. This is a terminal state.<br>- Terminated: The parent command exceeded its `MaxErrors` limit and subsequent command invocations were canceled by the system. This is a terminal state. |
| `StandardOutputContent` | string | length 0..24000 | The first 24,000 characters written by the plugin to `stdout`. If the command hasn't finished running, if `ExecutionStatus` is neither Succeeded nor Failed, then this string is empty. |
| `StandardOutputUrl` | string |  | The URL for the complete text written by the plugin to `stdout` in Amazon Simple Storage Service (Amazon S3). If an S3 bucket wasn't specified, then this string is empty. |
| `StandardErrorContent` | string | length 0..8000 | The first 8,000 characters written by the plugin to `stderr`. If the command hasn't finished running, then this string is empty. |
| `StandardErrorUrl` | string |  | The URL for the complete text written by the plugin to `stderr`. If the command hasn't finished running, then this string is empty. |
| `CloudWatchOutputConfig` | [CloudWatchOutputConfig](shapes-1.md#cloudwatchoutputconfig) |  | Amazon CloudWatch Logs information where Systems Manager sent the command output. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidCommandId`](shapes-1.md#invalidcommandid), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidPluginName`](shapes-2.md#invalidpluginname), [`InvocationDoesNotExist`](shapes-2.md#invocationdoesnotexist)

### `GetConnectionStatus`

- Retrieves the Session Manager connection status for a managed node to determine whether it is running and ready to receive Session Manager connections.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetConnectionStatus`
- CLI: `aws ssm get-connection-status`
- boto3: `get_connection_status` (client `ssm`)
- IAM actions: `ssm:GetConnectionStatus`

Request (`GetConnectionStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | string | yes | length 1..400 | The managed node ID. |

Response (`GetConnectionStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Target` | string | length 1..400 | The ID of the managed node to check connection status. |
| `Status` | [ConnectionStatus](shapes-1.md#connectionstatus) |  | The status of the connection to the managed node. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `GetDefaultPatchBaseline`

- Retrieves the default patch baseline. Amazon Web Services Systems Manager supports creating multiple default patch baselines. For example, you can create a default patch baseline for each operating system.<br>If you don't specify an operating system value, the default patch baseline for Windows is returned.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetDefaultPatchBaseline`
- CLI: `aws ssm get-default-patch-baseline`
- boto3: `get_default_patch_baseline` (client `ssm`)
- IAM actions: `ssm:GetDefaultPatchBaseline`

Request (`GetDefaultPatchBaselineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperatingSystem` | [OperatingSystem](shapes-2.md#operatingsystem) | no |  | Returns the default patch baseline for the specified operating system. |

Response (`GetDefaultPatchBaselineResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaselineId` | string | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the default patch baseline. |
| `OperatingSystem` | [OperatingSystem](shapes-2.md#operatingsystem) |  | The operating system for the returned patch baseline. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `GetDeployablePatchSnapshotForInstance`

- Retrieves the current snapshot for the patch baseline the managed node uses. This API is primarily used by the `AWS-RunPatchBaseline` Systems Manager document (SSM document).<br>Note:<br>If you run the command locally, such as with the Command Line Interface (CLI), the system attempts to use your local Amazon Web Services credentials and the operation fails. To avoid this, you can run the command in the Amazon Web Services Systems Manager console. Use Run Command, a tool in Amazon Web Services Systems Manager, with an SSM document that enables you to target a managed node with a script or command. For example, run the command using the `AWS-RunShellScript` document or the `AWS-RunPowerShellScript` document.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetDeployablePatchSnapshotForInstance`
- CLI: `aws ssm get-deployable-patch-snapshot-for-instance`
- boto3: `get_deployable_patch_snapshot_for_instance` (client `ssm`)
- IAM actions: `ssm:GetDeployablePatchSnapshotForInstance`

Request (`GetDeployablePatchSnapshotForInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The ID of the managed node for which the appropriate patch snapshot should be retrieved. |
| `SnapshotId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The snapshot ID provided by the user when running `AWS-RunPatchBaseline`. |
| `BaselineOverride` | [BaselineOverride](shapes-3.md#baselineoverride) | no |  | Defines the basic information about a patch baseline override. |
| `UseS3DualStackEndpoint` | boolean | no | model default `false` | Specifies whether to use S3 dualstack endpoints for the patch snapshot download URL. Set to `true` to receive a presigned URL that supports both IPv4 and IPv6 connectivity. Set to `false` to use standard IPv4-only endpoints. Default is `false`. This parameter is required for managed nodes in IPv6-only environments. |

Response (`GetDeployablePatchSnapshotForInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceId` | string | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID. |
| `SnapshotId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The user-defined snapshot ID. |
| `SnapshotDownloadUrl` | string |  | A pre-signed Amazon Simple Storage Service (Amazon S3) URL that can be used to download the patch snapshot. |
| `Product` | string |  | Returns the specific operating system (for example Windows Server 2012 or Amazon Linux 2015.09) on the managed node for the specified patch snapshot. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`UnsupportedFeatureRequiredException`](shapes-4.md#unsupportedfeaturerequiredexception), [`UnsupportedOperatingSystem`](shapes-4.md#unsupportedoperatingsystem)

### `GetDocument`

- Gets the contents of the specified Amazon Web Services Systems Manager document (SSM document).
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetDocument`
- CLI: `aws ssm get-document`
- boto3: `get_document` (client `ssm`)
- IAM actions: `ssm:GetDocument`

Request (`GetDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document. |
| `VersionName` | string | no | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | An optional field specifying the version of the artifact associated with the document. For example, 12.6. This value is unique across all versions of a document and can't be changed. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version for which you want information. |
| `DocumentFormat` | [DocumentFormat](shapes-1.md#documentformat) | no |  | Returns the document in the specified format. The document format can be either JSON or YAML. JSON is the default format. |

Response (`GetDocumentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document. |
| `CreatedDate` | timestamp |  | The date the SSM document was created. |
| `DisplayName` | string | length 0..1024; pattern `^[\w\.\-\:\/ ]*$` | The friendly name of the SSM document. This value can differ for each version of the document. If you want to update this value, see UpdateDocument. |
| `VersionName` | string | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | The version of the artifact associated with the document. For example, 12.6. This value is unique across all versions of a document, and can't be changed. |
| `DocumentVersion` | string | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version. |
| `Status` | [DocumentStatus](shapes-1.md#documentstatus) |  | The status of the SSM document, such as `Creating`, `Active`, `Updating`, `Failed`, and `Deleting`. |
| `StatusInformation` | string |  | A message returned by Amazon Web Services Systems Manager that explains the `Status` value. For example, a `Failed` status might be explained by the `StatusInformation` message, "The specified S3 bucket doesn't exist. Verify that the URL of the S3 bucket is correct." |
| `Content` | string | length 1.. | The contents of the SSM document. |
| `DocumentType` | [DocumentType](shapes-1.md#documenttype) |  | The document type. |
| `DocumentFormat` | [DocumentFormat](shapes-1.md#documentformat) |  | The document format, either JSON or YAML. |
| `Requires` | list<[DocumentRequires](shapes-1.md#documentrequires)> | length 1.. | A list of SSM documents required by a document. For example, an `ApplicationConfiguration` document requires an `ApplicationConfigurationSchema` document. |
| `AttachmentsContent` | list<[AttachmentContent](shapes-1.md#attachmentcontent)> |  | A description of the document attachments, including names, locations, sizes, and so on. |
| `ReviewStatus` | [ReviewStatus](shapes-3.md#reviewstatus) |  | The current review status of a new custom Systems Manager document (SSM document) created by a member of your organization, or of the latest version of an existing SSM document.<br>Only one version of an SSM document can be in the APPROVED state at a time. When a new version is approved, the status of the previous version changes to REJECTED.<br>Only one version of an SSM document can be in review, or PENDING, at a time. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentVersion`](shapes-2.md#invaliddocumentversion)

### `GetExecutionPreview`

- Initiates the process of retrieving an existing preview that shows the effects that running a specified Automation runbook would have on the targeted resources.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetExecutionPreview`
- CLI: `aws ssm get-execution-preview`
- boto3: `get_execution_preview` (client `ssm`)
- IAM actions: `ssm:GetExecutionPreview`

Request (`GetExecutionPreviewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionPreviewId` | string | yes | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The ID of the existing execution preview. |

Response (`GetExecutionPreviewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExecutionPreviewId` | string | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The generated ID for the existing execution preview. |
| `EndedAt` | timestamp |  | A UTC timestamp indicating when the execution preview operation ended. |
| `Status` | [ExecutionPreviewStatus](shapes-1.md#executionpreviewstatus) |  | The current status of the execution preview operation. |
| `StatusMessage` | string |  | Supplemental information about the current status of the execution preview. |
| `ExecutionPreview` | [ExecutionPreview](shapes-4.md#executionpreview) |  |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `GetInventory`

- Query inventory information. This includes managed node status, such as `Stopped` or `Terminated`.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetInventory`
- CLI: `aws ssm get-inventory`
- boto3: `get_inventory` (client `ssm`)
- IAM actions: `ssm:GetInventory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Entities`, pageSize `MaxResults`

Request (`GetInventoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[InventoryFilter](shapes-2.md#inventoryfilter)> | no | length 1..5 | One or more filters. Use a filter to return a more specific list of results. |
| `Aggregators` | list<[InventoryAggregator](shapes-2.md#inventoryaggregator)> | no | length 1..10 | Returns counts of inventory types based on one or more expressions. For example, if you aggregate by using an expression that uses the `AWS:InstanceInformation.PlatformType` type, you can see a count of how many Windows and Linux managed nodes exist in your inventoried fleet. |
| `ResultAttributes` | list<[ResultAttribute](shapes-3.md#resultattribute)> | no | length 1..1 | The list of inventory item types to return. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`GetInventoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Entities` | list<[InventoryResultEntity](shapes-2.md#inventoryresultentity)> |  | Collection of inventory entities such as a collection of managed node inventory. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAggregatorException`](shapes-1.md#invalidaggregatorexception), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidInventoryGroupException`](shapes-2.md#invalidinventorygroupexception), [`InvalidNextToken`](shapes-2.md#invalidnexttoken), [`InvalidResultAttributeException`](shapes-2.md#invalidresultattributeexception), [`InvalidTypeNameException`](shapes-2.md#invalidtypenameexception)

### `GetInventorySchema`

- Return a list of inventory type names for the account, or return a list of attribute names for a specific Inventory item type.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetInventorySchema`
- CLI: `aws ssm get-inventory-schema`
- boto3: `get_inventory_schema` (client `ssm`)
- IAM actions: `ssm:GetInventorySchema`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Schemas`, pageSize `MaxResults`

Request (`GetInventorySchemaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | no | length 0..100 | The type of inventory item to return. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 50..200 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `Aggregator` | boolean | no | model default `false` | Returns inventory schemas that support aggregation. For example, this call returns the `AWS:InstanceInformation` type, because it supports aggregation based on the `PlatformName`, `PlatformType`, and `PlatformVersion` attributes. |
| `SubType` | boolean | no |  | Returns the sub-type schema for a specified inventory type. |

Response (`GetInventorySchemaResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Schemas` | list<[InventoryItemSchema](shapes-2.md#inventoryitemschema)> |  | Inventory schemas returned by the request. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNextToken`](shapes-2.md#invalidnexttoken), [`InvalidTypeNameException`](shapes-2.md#invalidtypenameexception)

### `GetMaintenanceWindow`

- Retrieves a maintenance window.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetMaintenanceWindow`
- CLI: `aws ssm get-maintenance-window`
- boto3: `get_maintenance_window` (client `ssm`)
- IAM actions: `ssm:GetMaintenanceWindow`

Request (`GetMaintenanceWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window for which you want to retrieve information. |

Response (`GetMaintenanceWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowId` | string | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the created maintenance window. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the maintenance window. |
| `Description` | string | length 1..128; sensitive | The description of the maintenance window. |
| `StartDate` | string |  | The date and time, in ISO-8601 Extended format, for when the maintenance window is scheduled to become active. The maintenance window won't run before this specified time. |
| `EndDate` | string |  | The date and time, in ISO-8601 Extended format, for when the maintenance window is scheduled to become inactive. The maintenance window won't run after this specified time. |
| `Schedule` | string | length 1..256 | The schedule of the maintenance window in the form of a cron or rate expression. |
| `ScheduleTimezone` | string |  | The time zone that the scheduled maintenance window executions are based on, in Internet Assigned Numbers Authority (IANA) format. For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". For more information, see the [Time Zone Database](https://www.iana.org/time-zones) on the IANA website. |
| `ScheduleOffset` | integer | range 1..6 | The number of days to wait to run a maintenance window after the scheduled cron expression date and time. |
| `NextExecutionTime` | string |  | The next time the maintenance window will actually run, taking into account any specified times for the maintenance window to become active or inactive. |
| `Duration` | integer | range 1..24 | The duration of the maintenance window in hours. |
| `Cutoff` | integer | range 0..23; model default `0` | The number of hours before the end of the maintenance window that Amazon Web Services Systems Manager stops scheduling new tasks for execution. |
| `AllowUnassociatedTargets` | boolean | model default `false` | Whether targets must be registered with the maintenance window before tasks can be defined for those targets. |
| `Enabled` | boolean | model default `false` | Indicates whether the maintenance window is enabled. |
| `CreatedDate` | timestamp |  | The date the maintenance window was created. |
| `ModifiedDate` | timestamp |  | The date the maintenance window was last modified. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `GetMaintenanceWindowExecution`

- Retrieves details about a specific a maintenance window execution.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetMaintenanceWindowExecution`
- CLI: `aws ssm get-maintenance-window-execution`
- boto3: `get_maintenance_window_execution` (client `ssm`)
- IAM actions: `ssm:GetMaintenanceWindowExecution`

Request (`GetMaintenanceWindowExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowExecutionId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution that includes the task. |

Response (`GetMaintenanceWindowExecutionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowExecutionId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution. |
| `TaskIds` | list<string> |  | The ID of the task executions from the maintenance window execution. |
| `Status` | [MaintenanceWindowExecutionStatus](shapes-2.md#maintenancewindowexecutionstatus) |  | The status of the maintenance window execution. |
| `StatusDetails` | string | length 0..250 | The details explaining the status. Not available for all status values. |
| `StartTime` | timestamp |  | The time the maintenance window started running. |
| `EndTime` | timestamp |  | The time the maintenance window finished running. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `GetMaintenanceWindowExecutionTask`

- Retrieves the details about a specific task run as part of a maintenance window execution.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetMaintenanceWindowExecutionTask`
- CLI: `aws ssm get-maintenance-window-execution-task`
- boto3: `get_maintenance_window_execution_task` (client `ssm`)
- IAM actions: `ssm:GetMaintenanceWindowExecutionTask`

Request (`GetMaintenanceWindowExecutionTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowExecutionId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution that includes the task. |
| `TaskId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the specific task execution in the maintenance window task that should be retrieved. |

Response (`GetMaintenanceWindowExecutionTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowExecutionId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution that includes the task. |
| `TaskExecutionId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the specific task execution in the maintenance window task that was retrieved. |
| `TaskArn` | string | length 1..1600 | The Amazon Resource Name (ARN) of the task that ran. |
| `ServiceRole` | string |  | The role that was assumed when running the task. |
| `Type` | [MaintenanceWindowTaskType](shapes-2.md#maintenancewindowtasktype) |  | The type of task that was run. |
| `TaskParameters` | list<map<string, [MaintenanceWindowTaskParameterValueExpression](shapes-2.md#maintenancewindowtaskparametervalueexpression)>> | sensitive | The parameters passed to the task when it was run.<br>Note:<br>`TaskParameters` has been deprecated. To specify parameters to pass to a task when it runs, instead use the `Parameters` option in the `TaskInvocationParameters` structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.<br>The map has the following format:<br>- `Key`: string, between 1 and 255 characters<br>- `Value`: an array of strings, each between 1 and 255 characters |
| `Priority` | integer | range 0..; model default `0` | The priority of the task. |
| `MaxConcurrency` | string | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The defined maximum number of task executions that could be run in parallel. |
| `MaxErrors` | string | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The defined maximum number of task execution errors allowed before scheduling of the task execution would have been stopped. |
| `Status` | [MaintenanceWindowExecutionStatus](shapes-2.md#maintenancewindowexecutionstatus) |  | The status of the task. |
| `StatusDetails` | string | length 0..250 | The details explaining the status. Not available for all status values. |
| `StartTime` | timestamp |  | The time the task execution started. |
| `EndTime` | timestamp |  | The time the task execution completed. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) |  | The details for the CloudWatch alarm you applied to your maintenance window task. |
| `TriggeredAlarms` | list<[AlarmStateInformation](shapes-1.md#alarmstateinformation)> | length 1..1 | The CloudWatch alarms that were invoked by the maintenance window task. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `GetMaintenanceWindowExecutionTaskInvocation`

- Retrieves information about a specific task running on a specific target.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetMaintenanceWindowExecutionTaskInvocation`
- CLI: `aws ssm get-maintenance-window-execution-task-invocation`
- boto3: `get_maintenance_window_execution_task_invocation` (client `ssm`)
- IAM actions: `ssm:GetMaintenanceWindowExecutionTaskInvocation`

Request (`GetMaintenanceWindowExecutionTaskInvocationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowExecutionId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the maintenance window execution for which the task is a part. |
| `TaskId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the specific task in the maintenance window task that should be retrieved. |
| `InvocationId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The invocation ID to retrieve. |

Response (`GetMaintenanceWindowExecutionTaskInvocationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowExecutionId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The maintenance window execution ID. |
| `TaskExecutionId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The task execution ID. |
| `InvocationId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The invocation ID. |
| `ExecutionId` | string |  | The execution ID. |
| `TaskType` | [MaintenanceWindowTaskType](shapes-2.md#maintenancewindowtasktype) |  | Retrieves the task type for a maintenance window. |
| `Parameters` | string | sensitive | The parameters used at the time that the task ran. |
| `Status` | [MaintenanceWindowExecutionStatus](shapes-2.md#maintenancewindowexecutionstatus) |  | The task status for an invocation. |
| `StatusDetails` | string | length 0..250 | The details explaining the status. Details are only available for certain status values. |
| `StartTime` | timestamp |  | The time that the task started running on the target. |
| `EndTime` | timestamp |  | The time that the task finished running on the target. |
| `OwnerInformation` | string | length 1..128; sensitive | User-provided value to be included in any Amazon CloudWatch Events or Amazon EventBridge events raised while running tasks for these targets in this maintenance window. |
| `WindowTargetId` | string | length 0..36 | The maintenance window target ID. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `GetMaintenanceWindowTask`

- Retrieves the details of a maintenance window task.<br>Note:<br>For maintenance window tasks without a specified target, you can't supply values for `--max-errors` and `--max-concurrency`. Instead, the system inserts a placeholder value of `1`, which may be reported in the response to this command. These values don't affect the running of your task and can be ignored.<br>To retrieve a list of tasks in a maintenance window, instead use the DescribeMaintenanceWindowTasks command.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetMaintenanceWindowTask`
- CLI: `aws ssm get-maintenance-window-task`
- boto3: `get_maintenance_window_task` (client `ssm`)
- IAM actions: `ssm:GetMaintenanceWindowTask`

Request (`GetMaintenanceWindowTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The maintenance window ID that includes the task to retrieve. |
| `WindowTaskId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The maintenance window task ID to retrieve. |

Response (`GetMaintenanceWindowTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowId` | string | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The retrieved maintenance window ID. |
| `WindowTaskId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The retrieved maintenance window task ID. |
| `Targets` | list<[Target](shapes-4.md#target)> | length 0..5 | The targets where the task should run. |
| `TaskArn` | string | length 1..1600 | The resource that the task used during execution. For `RUN_COMMAND` and `AUTOMATION` task types, the value of `TaskArn` is the SSM document name/ARN. For `LAMBDA` tasks, the value is the function name/ARN. For `STEP_FUNCTIONS` tasks, the value is the state machine ARN. |
| `ServiceRoleArn` | string |  | The Amazon Resource Name (ARN) of the IAM service role for Amazon Web Services Systems Manager to assume when running a maintenance window task. If you do not specify a service role ARN, Systems Manager uses a service-linked role in your account. If no appropriate service-linked role for Systems Manager exists in your account, it is created when you run `RegisterTaskWithMaintenanceWindow`.<br>However, for an improved security posture, we strongly recommend creating a custom policy and custom service role for running your maintenance window tasks. The policy can be crafted to provide only the permissions needed for your particular maintenance window tasks. For more information, see [Setting up Maintenance Windows](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-maintenance-permissions.html) in the in the Amazon Web Services Systems Manager User Guide. |
| `TaskType` | [MaintenanceWindowTaskType](shapes-2.md#maintenancewindowtasktype) |  | The type of task to run. |
| `TaskParameters` | map<string, [MaintenanceWindowTaskParameterValueExpression](shapes-2.md#maintenancewindowtaskparametervalueexpression)> | sensitive | The parameters to pass to the task when it runs.<br>Note:<br>`TaskParameters` has been deprecated. To specify parameters to pass to a task when it runs, instead use the `Parameters` option in the `TaskInvocationParameters` structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters. |
| `TaskInvocationParameters` | [MaintenanceWindowTaskInvocationParameters](shapes-2.md#maintenancewindowtaskinvocationparameters) |  | The parameters to pass to the task when it runs. |
| `Priority` | integer | range 0..; model default `0` | The priority of the task when it runs. The lower the number, the higher the priority. Tasks that have the same priority are scheduled in parallel. |
| `MaxConcurrency` | string | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of targets allowed to run this task in parallel.<br>Note:<br>For maintenance window tasks without a target specified, you can't supply a value for this option. Instead, the system inserts a placeholder value of `1`, which may be reported in the response to this command. This value doesn't affect the running of your task and can be ignored. |
| `MaxErrors` | string | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The maximum number of errors allowed before the task stops being scheduled.<br>Note:<br>For maintenance window tasks without a target specified, you can't supply a value for this option. Instead, the system inserts a placeholder value of `1`, which may be reported in the response to this command. This value doesn't affect the running of your task and can be ignored. |
| `LoggingInfo` | [LoggingInfo](shapes-2.md#logginginfo) |  | The location in Amazon Simple Storage Service (Amazon S3) where the task results are logged.<br>Note:<br>`LoggingInfo` has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the `OutputS3BucketName` and `OutputS3KeyPrefix` options in the `TaskInvocationParameters` structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The retrieved task name. |
| `Description` | string | length 1..128; sensitive | The retrieved task description. |
| `CutoffBehavior` | [MaintenanceWindowTaskCutoffBehavior](shapes-2.md#maintenancewindowtaskcutoffbehavior) |  | The action to take on tasks when the maintenance window cutoff time is reached. `CONTINUE_TASK` means that tasks continue to run. For Automation, Lambda, Step Functions tasks, `CANCEL_TASK` means that currently running task invocations continue, but no new task invocations are started. For Run Command tasks, `CANCEL_TASK` means the system attempts to stop the task by sending a `CancelCommand` operation. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) |  | The details for the CloudWatch alarm you applied to your maintenance window task. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `GetOpsItem`

- Get information about an OpsItem by using the ID. You must have permission in Identity and Access Management (IAM) to view information about an OpsItem. For more information, see [Set up OpsCenter](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-setup.html) in the Amazon Web Services Systems Manager User Guide.<br>Operations engineers and IT professionals use Amazon Web Services Systems Manager OpsCenter to view, investigate, and remediate operational issues impacting the performance and health of their Amazon Web Services resources. For more information, see [Amazon Web Services Systems Manager OpsCenter](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetOpsItem`
- CLI: `aws ssm get-ops-item`
- boto3: `get_ops_item` (client `ssm`)
- IAM actions: `ssm:GetOpsItem`

Request (`GetOpsItemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsItemId` | string | yes | pattern `^(oi)-[0-9a-f]{12}$` | The ID of the OpsItem that you want to get. |
| `OpsItemArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:ssm:[a-z0-9-\.]{0,63}:[0-9]{12}:opsitem` | The OpsItem Amazon Resource Name (ARN). |

Response (`GetOpsItemResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OpsItem` | [OpsItem](shapes-3.md#opsitem) |  | The OpsItem. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsItemAccessDeniedException`](shapes-2.md#opsitemaccessdeniedexception), [`OpsItemNotFoundException`](shapes-2.md#opsitemnotfoundexception)

### `GetOpsMetadata`

- View operational metadata related to an application in Application Manager.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetOpsMetadata`
- CLI: `aws ssm get-ops-metadata`
- boto3: `get_ops_metadata` (client `ssm`)
- IAM actions: `ssm:GetOpsMetadata`

Request (`GetOpsMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsMetadataArn` | string | yes | length 1..1011; pattern `^arn:(aws[a-zA-Z-]*)?:ssm:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:opsmetadata\/([a-zA-Z0-9-_\.\/]*)$` | The Amazon Resource Name (ARN) of an OpsMetadata Object to view. |
| `MaxResults` | integer | no | range 1..10 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |

Response (`GetOpsMetadataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceId` | string | length 1..1024; pattern `^(?!\s*$).+$` | The resource ID of the Application Manager application. |
| `Metadata` | map<string, [MetadataValue](shapes-2.md#metadatavalue)> | length 1..5 | OpsMetadata for an Application Manager application. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsMetadataInvalidArgumentException`](shapes-2.md#opsmetadatainvalidargumentexception), [`OpsMetadataNotFoundException`](shapes-3.md#opsmetadatanotfoundexception)

### `GetOpsSummary`

- View a summary of operations metadata (OpsData) based on specified filters and aggregators. OpsData can include information about Amazon Web Services Systems Manager OpsCenter operational workitems (OpsItems) as well as information about any Amazon Web Services resource or service configured to report OpsData to Amazon Web Services Systems Manager Explorer.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetOpsSummary`
- CLI: `aws ssm get-ops-summary`
- boto3: `get_ops_summary` (client `ssm`)
- IAM actions: `ssm:GetOpsSummary`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Entities`, pageSize `MaxResults`

Request (`GetOpsSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncName` | string | no | length 1..64 | Specify the name of a resource data sync to get. |
| `Filters` | list<[OpsFilter](shapes-2.md#opsfilter)> | no | length 1..5 | Optional filters used to scope down the returned OpsData. |
| `Aggregators` | list<[OpsAggregator](shapes-2.md#opsaggregator)> | no | length 1..12 | Optional aggregators that return counts of OpsData based on one or more expressions. |
| `ResultAttributes` | list<[OpsResultAttribute](shapes-3.md#opsresultattribute)> | no | length 1.. | The OpsData data type to return. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`GetOpsSummaryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Entities` | list<[OpsEntity](shapes-2.md#opsentity)> |  | The list of aggregated details and filtered OpsData. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAggregatorException`](shapes-1.md#invalidaggregatorexception), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidNextToken`](shapes-2.md#invalidnexttoken), [`InvalidTypeNameException`](shapes-2.md#invalidtypenameexception), [`ResourceDataSyncNotFoundException`](shapes-3.md#resourcedatasyncnotfoundexception)

### `GetParameter`

- Get information about a single parameter by specifying the parameter name.<br>Parameter names can't contain spaces. The service removes any spaces specified for the beginning or end of a parameter name. If the specified name for a parameter contains spaces between characters, the request fails with a `ValidationException` error.<br>Note:<br>To get information about more than one parameter at a time, use the GetParameters operation.<br>Note:<br>This operation is authorized against the `ssm:GetParameter` action. Denying that action alone doesn't restrict GetParameters, GetParameterHistory, or GetParametersByPath, each of which is authorized against its own action. For more information, see [How Parameter Store authorizes parameter retrieval](https://docs.aws.amazon.com/systems-manager/latest/userguide/ps-retrieval-authorization.html) in the Amazon Web Services Systems Manager User Guide.<br>Note:<br>Parameter Store throughput defines the number of API transactions per second (TPS) that Systems Manager can process. This applies to `GetParameter`, `GetParameters`, and `PutParameter` API calls for your Amazon Web Services account and Amazon Web Services Region. By default, Parameter Store is configured with a standard throughput quota suitable for low- to moderate-volume workloads. Applications that retrieve configuration data infrequently or operate at smaller scale can use this default setting without additional cost.<br>For higher-volume workloads, you can enable higher throughput. This increases the maximum number of supported transactions per second for your account and Region. Increased throughput supports applications and workloads that need concurrent access to multiple parameters. If you experience `ThrottlingException: Rate exceeded` errors, enable higher throughput. For more information, see [Changing Parameter Store throughput](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-throughput.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetParameter`
- CLI: `aws ssm get-parameter`
- boto3: `get_parameter` (client `ssm`)
- IAM actions: `ssm:GetParameter`

Request (`GetParameterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..2048 | The name or Amazon Resource Name (ARN) of the parameter that you want to query. For parameters shared with you from another account, you must use the full ARN.<br>To query by parameter label, use `"Name": "name:label"`. To query by parameter version, use `"Name": "name:version"`.<br>For more information about shared parameters, see [Working with shared parameters](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-shared-parameters.html) in the Amazon Web Services Systems Manager User Guide. |
| `WithDecryption` | boolean | no |  | Return decrypted values for secure string parameters. This flag is ignored for `String` and `StringList` parameter types. |

Response (`GetParameterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameter` | [Parameter](shapes-3.md#parameter) |  | Information about a parameter. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidKeyId`](shapes-2.md#invalidkeyid), [`ParameterNotFound`](shapes-3.md#parameternotfound), [`ParameterVersionNotFound`](shapes-3.md#parameterversionnotfound)

### `GetParameterHistory`

- Retrieves the history of all changes to a parameter.<br>Parameter names can't contain spaces. The service removes any spaces specified for the beginning or end of a parameter name. If the specified name for a parameter contains spaces between characters, the request fails with a `ValidationException` error.<br>Important:<br>If you change the KMS key alias for the KMS key used to encrypt a parameter, then you must also update the key alias the parameter uses to reference KMS. Otherwise, `GetParameterHistory` retrieves whatever the original key alias was referencing.<br>Important:<br>This operation is authorized against the `ssm:GetParameterHistory` action, not against `ssm:GetParameter`. Because parameter history includes every version of a parameter, including the current one, a principal who is denied `ssm:GetParameter`, `ssm:GetParameters`, and `ssm:GetParametersByPath` but allowed `ssm:GetParameterHistory` can still read the current value. To restrict access to a parameter value, deny every action that can return it. For more information, see [How Parameter Store authorizes parameter retrieval](https://docs.aws.amazon.com/systems-manager/latest/userguide/ps-retrieval-authorization.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetParameterHistory`
- CLI: `aws ssm get-parameter-history`
- boto3: `get_parameter_history` (client `ssm`)
- IAM actions: `ssm:GetParameterHistory`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ssm:GetParameter`, `ssm:GetParameters`, `ssm:GetParametersByPath`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetParameterHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..2048 | The name or Amazon Resource Name (ARN) of the parameter for which you want to review history. For parameters shared with you from another account, you must use the full ARN. |
| `WithDecryption` | boolean | no |  | Return decrypted values for secure string parameters. This flag is ignored for `String` and `StringList` parameter types. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`GetParameterHistoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[ParameterHistory](shapes-3.md#parameterhistory)> |  | A list of parameters returned by the request. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidKeyId`](shapes-2.md#invalidkeyid), [`InvalidNextToken`](shapes-2.md#invalidnexttoken), [`ParameterNotFound`](shapes-3.md#parameternotfound)

### `GetParameters`

- Get information about one or more parameters by specifying multiple parameter names.<br>Note:<br>To get information about a single parameter, you can use the GetParameter operation instead.<br>Important:<br>This operation is authorized against the `ssm:GetParameters` action, not against `ssm:GetParameter`. Denying `ssm:GetParameter` for a parameter doesn't prevent a principal from retrieving that parameter with this operation. To restrict access to a parameter value, deny every action that can return it. For more information, see [How Parameter Store authorizes parameter retrieval](https://docs.aws.amazon.com/systems-manager/latest/userguide/ps-retrieval-authorization.html) in the Amazon Web Services Systems Manager User Guide.<br>Parameter names can't contain spaces. The service removes any spaces specified for the beginning or end of a parameter name. If the specified name for a parameter contains spaces between characters, the request fails with a `ValidationException` error.<br>Note:<br>Parameter Store throughput defines the number of API transactions per second (TPS) that Systems Manager can process. This applies to `GetParameter`, `GetParameters`, and `PutParameter` API calls for your Amazon Web Services account and Amazon Web Services Region. By default, Parameter Store is configured with a standard throughput quota suitable for low- to moderate-volume workloads. Applications that retrieve configuration data infrequently or operate at smaller scale can use this default setting without additional cost.<br>For higher-volume workloads, you can enable higher throughput. This increases the maximum number of supported transactions per second for your account and Region. Increased throughput supports applications and workloads that need concurrent access to multiple parameters. If you experience `ThrottlingException: Rate exceeded` errors, enable higher throughput. For more information, see [Changing Parameter Store throughput](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-throughput.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetParameters`
- CLI: `aws ssm get-parameters`
- boto3: `get_parameters` (client `ssm`)
- IAM actions: `ssm:GetParameters`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ssm:GetParameter`

Request (`GetParametersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | yes | length 1..10 | The names or Amazon Resource Names (ARNs) of the parameters that you want to query. For parameters shared with you from another account, you must use the full ARNs.<br>To query by parameter label, use `"Name": "name:label"`. To query by parameter version, use `"Name": "name:version"`.<br>Note:<br>The results for `GetParameters` requests are listed in alphabetical order in query responses.<br>For information about shared parameters, see [Working with shared parameters](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-shared-parameters.html) in the Amazon Web Services Systems Manager User Guide. |
| `WithDecryption` | boolean | no |  | Return decrypted secure string value. Return decrypted values for secure string parameters. This flag is ignored for `String` and `StringList` parameter types. |

Response (`GetParametersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[Parameter](shapes-3.md#parameter)> |  | A list of details for a parameter. |
| `InvalidParameters` | list<string> | length 1..10 | A list of parameters that aren't formatted correctly or don't run during an execution. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidKeyId`](shapes-2.md#invalidkeyid)

### `GetParametersByPath`

- Retrieve information about one or more parameters under a specified level in a hierarchy.<br>Important:<br>This operation is authorized against the `ssm:GetParametersByPath` action for the path that you specify in the request. It isn't authorized against the individual parameters that it returns, and it isn't authorized against `ssm:GetParameter`. A principal who is allowed to call this operation for the path `/a` with `Recursive` set to `true` receives every parameter under that path, including `/a/b`, even if a policy explicitly denies access to `/a/b`.<br>To prevent a parameter from being returned by this operation, deny the `ssm:GetParametersByPath` action on every ancestor path that could include the parameter in its results. For more information, see [Restricting access to specific parameters and paths](https://docs.aws.amazon.com/systems-manager/latest/userguide/ps-restrict-parameter-access.html) in the Amazon Web Services Systems Manager User Guide.<br>Request results are returned on a best-effort basis. If you specify `MaxResults` in the request, the response includes information up to the limit specified. The number of items returned, however, can be between zero and the value of `MaxResults`. If the service reaches an internal limit while processing the results, it stops the operation and returns the matching values up to that point and a `NextToken`. You can specify the `NextToken` in a subsequent call to get the next set of results.<br>Parameter names can't contain spaces. The service removes any spaces specified for the beginning or end of a parameter name. If the specified name for a parameter contains spaces between characters, the request fails with a `ValidationException` error.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetParametersByPath`
- CLI: `aws ssm get-parameters-by-path`
- boto3: `get_parameters_by_path` (client `ssm`)
- IAM actions: `ssm:GetParametersByPath`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ssm:GetParameter`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetParametersByPathRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 1..2048 | The hierarchy for the parameter. Hierarchies start with a forward slash (/). The hierarchy is the parameter name except the last part of the parameter. For the API call to succeed, the last part of the parameter name can't be in the path. A parameter name hierarchy can have a maximum of 15 levels. Here is an example of a hierarchy: `/Finance/Prod/IAD/WinServ2016/license33` |
| `Recursive` | boolean | no |  | Retrieve all parameters within a hierarchy. |
| `ParameterFilters` | list<[ParameterStringFilter](shapes-3.md#parameterstringfilter)> | no |  | Filters to limit the request results.<br>Note:<br>The following `Key` values are supported for `GetParametersByPath`: `Type`, `KeyId`, and `Label`.<br>The following `Key` values aren't supported for `GetParametersByPath`: `tag`, `DataType`, `Name`, `Path`, and `Tier`. |
| `WithDecryption` | boolean | no |  | Retrieve all parameters in a hierarchy with their value decrypted. |
| `MaxResults` | integer | no | range 1..10 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |

Response (`GetParametersByPathResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[Parameter](shapes-3.md#parameter)> |  | A list of parameters found in the specified hierarchy. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilterKey`](shapes-2.md#invalidfilterkey), [`InvalidFilterOption`](shapes-2.md#invalidfilteroption), [`InvalidFilterValue`](shapes-2.md#invalidfiltervalue), [`InvalidKeyId`](shapes-2.md#invalidkeyid), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `GetPatchBaseline`

- Retrieves information about a patch baseline.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetPatchBaseline`
- CLI: `aws ssm get-patch-baseline`
- boto3: `get_patch_baseline` (client `ssm`)
- IAM actions: `ssm:GetPatchBaseline`

Request (`GetPatchBaselineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineId` | string | yes | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline to retrieve.<br>Note:<br>To retrieve information about an Amazon Web Services managed patch baseline, specify the full Amazon Resource Name (ARN) of the baseline. For example, for the baseline `AWS-AmazonLinuxDefaultPatchBaseline`, specify `arn:aws:ssm:us-east-2:733109147000:patchbaseline/pb-0e392de35e7c563b7` instead of `pb-0e392de35e7c563b7`. |

Response (`GetPatchBaselineResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaselineId` | string | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the retrieved patch baseline. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the patch baseline. |
| `OperatingSystem` | [OperatingSystem](shapes-2.md#operatingsystem) |  | Returns the operating system specified for the patch baseline. |
| `GlobalFilters` | [PatchFilterGroup](shapes-3.md#patchfiltergroup) |  | A set of global filters used to exclude patches from the baseline. |
| `ApprovalRules` | [PatchRuleGroup](shapes-3.md#patchrulegroup) |  | A set of rules used to include patches in the baseline. |
| `ApprovedPatches` | list<string> | length 0..50 | A list of explicitly approved patches for the baseline. |
| `ApprovedPatchesComplianceLevel` | [PatchComplianceLevel](shapes-3.md#patchcompliancelevel) |  | Returns the specified compliance severity level for approved patches in the patch baseline. |
| `ApprovedPatchesEnableNonSecurity` | boolean |  | Indicates whether the list of approved patches includes non-security updates that should be applied to the managed nodes. The default value is `false`. Applies to Linux managed nodes only. |
| `RejectedPatches` | list<string> | length 0..50 | A list of explicitly rejected patches for the baseline. |
| `RejectedPatchesAction` | [PatchAction](shapes-3.md#patchaction) |  | The action specified to take on patches included in the `RejectedPatches` list. A patch can be allowed only if it is a dependency of another package, or blocked entirely along with packages that include it as a dependency. |
| `PatchGroups` | list<string> |  | Patch groups included in the patch baseline. |
| `CreatedDate` | timestamp |  | The date the patch baseline was created. |
| `ModifiedDate` | timestamp |  | The date the patch baseline was last modified. |
| `Description` | string | length 1..1024 | A description of the patch baseline. |
| `Sources` | list<[PatchSource](shapes-3.md#patchsource)> | length 0..20 | Information about the patches to use to update the managed nodes, including target operating systems and source repositories. Applies to Linux managed nodes only. |
| `AvailableSecurityUpdatesComplianceStatus` | [PatchComplianceStatus](shapes-3.md#patchcompliancestatus) |  | Indicates the compliance status of managed nodes for which security-related patches are available but were not approved. This preference is specified when the `CreatePatchBaseline` or `UpdatePatchBaseline` commands are run.<br>Applies to Windows Server managed nodes only. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidResourceId`](shapes-2.md#invalidresourceid)

### `GetPatchBaselineForPatchGroup`

- Retrieves the patch baseline that should be used for the specified patch group.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetPatchBaselineForPatchGroup`
- CLI: `aws ssm get-patch-baseline-for-patch-group`
- boto3: `get_patch_baseline_for_patch_group` (client `ssm`)
- IAM actions: `ssm:GetPatchBaselineForPatchGroup`

Request (`GetPatchBaselineForPatchGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatchGroup` | string | yes | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the patch group whose patch baseline should be retrieved. |
| `OperatingSystem` | [OperatingSystem](shapes-2.md#operatingsystem) | no |  | Returns the operating system rule specified for patch groups using the patch baseline. The default value is `WINDOWS`. |

Response (`GetPatchBaselineForPatchGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaselineId` | string | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline that should be used for the patch group. |
| `PatchGroup` | string | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the patch group. |
| `OperatingSystem` | [OperatingSystem](shapes-2.md#operatingsystem) |  | The operating system rule specified for patch groups using the patch baseline. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `GetResourcePolicies`

- Returns an array of the `Policy` object.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetResourcePolicies`
- CLI: `aws ssm get-resource-policies`
- boto3: `get_resource_policies` (client `ssm`)
- IAM actions: `ssm:GetResourcePolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Policies`, pageSize `MaxResults`

Request (`GetResourcePoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048 | Amazon Resource Name (ARN) of the resource to which the policies are attached. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`GetResourcePoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |
| `Policies` | list<[GetResourcePoliciesResponseEntry](shapes-1.md#getresourcepoliciesresponseentry)> |  | An array of the `Policy` object. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ResourcePolicyInvalidParameterException`](shapes-3.md#resourcepolicyinvalidparameterexception)

### `GetServiceSetting`

- `ServiceSetting` is an account-level setting for an Amazon Web Services service. This setting defines how a user interacts with or uses a service or a feature of a service. For example, if an Amazon Web Services service charges money to the account based on feature or service usage, then the Amazon Web Services service team might create a default setting of `false`. This means the user can't use this feature unless they change the setting to `true` and intentionally opt in for a paid feature.<br>Services map a `SettingId` object to a setting value. Amazon Web Services services teams define the default value for a `SettingId`. You can't create a new `SettingId`, but you can overwrite the default value if you have the `ssm:UpdateServiceSetting` permission for the setting. Use the UpdateServiceSetting API operation to change the default setting. Or use the ResetServiceSetting to change the value back to the original value defined by the Amazon Web Services service team.<br>Query the current service setting for the Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.GetServiceSetting`
- CLI: `aws ssm get-service-setting`
- boto3: `get_service_setting` (client `ssm`)
- IAM actions: `ssm:GetServiceSetting`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ssm:UpdateServiceSetting`

Request (`GetServiceSettingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SettingId` | string | yes | length 1..1000 | The ID of the service setting to get. The setting ID can be one of the following.<br>- `/ssm/appmanager/appmanager-enabled`<br>- `/ssm/automation/customer-script-log-destination`<br>- `/ssm/automation/customer-script-log-group-name`<br>- /ssm/automation/enable-adaptive-concurrency<br>- `/ssm/documents/console/public-sharing-permission`<br>- `/ssm/managed-instance/activation-tier`<br>- `/ssm/managed-instance/default-ec2-instance-management-role`<br>- `/ssm/opsinsights/opscenter`<br>- `/ssm/parameter-store/default-parameter-tier`<br>- `/ssm/parameter-store/high-throughput-enabled` |

Response (`GetServiceSettingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceSetting` | [ServiceSetting](shapes-3.md#servicesetting) |  | The query result of the current service setting. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceSettingNotFound`](shapes-3.md#servicesettingnotfound)

### `LabelParameterVersion`

- A parameter label is a user-defined alias to help you manage different versions of a parameter. When you modify a parameter, Amazon Web Services Systems Manager automatically saves a new version and increments the version number by one. A label can help you remember the purpose of a parameter when there are multiple versions.<br>Parameter labels have the following requirements and restrictions.<br>- A version of a parameter can have a maximum of 10 labels.<br>- You can't attach the same label to different versions of the same parameter. For example, if version 1 has the label Production, then you can't attach Production to version 2.<br>- You can move a label from one version of a parameter to another.<br>- You can't create a label when you create a new parameter. You must attach a label to a specific version of a parameter.<br>- If you no longer want to use a parameter label, then you can either delete it or move it to a different version of a parameter.<br>- A label can have a maximum of 100 characters.<br>- Labels can contain letters (case sensitive), numbers, periods (.), hyphens (-), or underscores (\_).<br>- Labels can't begin with a number, "`aws`" or "`ssm`" (not case sensitive). If a label fails to meet these requirements, then the label isn't associated with a parameter and the system displays it in the list of InvalidLabels.<br>- Parameter names can't contain spaces. The service removes any spaces specified for the beginning or end of a parameter name. If the specified name for a parameter contains spaces between characters, the request fails with a `ValidationException` error.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.LabelParameterVersion`
- CLI: `aws ssm label-parameter-version`
- boto3: `label_parameter_version` (client `ssm`)
- IAM actions: `ssm:LabelParameterVersion`

Request (`LabelParameterVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..2048 | The parameter name on which you want to attach one or more labels.<br>Note:<br>You can't enter the Amazon Resource Name (ARN) for a parameter, only the parameter name itself. |
| `ParameterVersion` | long | no |  | The specific version of the parameter on which you want to attach one or more labels. If no version is specified, the system attaches the label to the latest version. |
| `Labels` | list<string> | yes | length 1..10 | One or more labels to attach to the specified parameter version. |

Response (`LabelParameterVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InvalidLabels` | list<string> | length 1..10 | The label doesn't meet the requirements. For information about parameter label requirements, see [Working with parameter labels](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-labels.html) in the Amazon Web Services Systems Manager User Guide. |
| `ParameterVersion` | long | model default `0` | The version of the parameter that has been labeled. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ParameterNotFound`](shapes-3.md#parameternotfound), [`ParameterVersionLabelLimitExceeded`](shapes-3.md#parameterversionlabellimitexceeded), [`ParameterVersionNotFound`](shapes-3.md#parameterversionnotfound), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `ListAssociationVersions`

- Retrieves all versions of an association for a specific association ID.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListAssociationVersions`
- CLI: `aws ssm list-association-versions`
- boto3: `list_association_versions` (client `ssm`)
- IAM actions: `ssm:ListAssociationVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AssociationVersions`, pageSize `MaxResults`

Request (`ListAssociationVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The association ID for which you want to view all versions. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |

Response (`ListAssociationVersionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationVersions` | list<[AssociationVersionInfo](shapes-4.md#associationversioninfo)> | length 1.. | Information about all versions of the association for the specified association ID. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`AssociationDoesNotExist`](shapes-1.md#associationdoesnotexist), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `ListAssociations`

- Returns all State Manager associations in the current Amazon Web Services account and Amazon Web Services Region. You can limit the results to a specific State Manager association document or managed node by specifying a filter. State Manager is a tool in Amazon Web Services Systems Manager.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListAssociations`
- CLI: `aws ssm list-associations`
- boto3: `list_associations` (client `ssm`)
- IAM actions: `ssm:ListAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Associations`, pageSize `MaxResults`

Request (`ListAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationFilterList` | list<[AssociationFilter](shapes-1.md#associationfilter)> | no | length 1.. | One or more filters. Use a filter to return a more specific list of results.<br>Note:<br>Filtering associations using the `InstanceID` attribute only returns legacy associations created using the `InstanceID` attribute. Associations targeting the managed node that are part of the Target Attributes `ResourceGroup` or `Tags` aren't returned. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Associations` | list<[Association](shapes-4.md#association)> |  | The associations. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `ListCloudConnectors`

- Returns a list of cloud connectors in the current Amazon Web Services account and Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListCloudConnectors`
- CLI: `aws ssm list-cloud-connectors`
- boto3: `list_cloud_connectors` (client `ssm`)
- IAM actions: `ssm:ListCloudConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CloudConnectors`, pageSize `MaxResults`
- Read-only

Request (`ListCloudConnectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..10 | The maximum number of items to return for this call. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `Filters` | list<[CloudConnectorFilter](shapes-1.md#cloudconnectorfilter)> | no | length 1..2 | One or more filters to limit the cloud connectors returned in the response. |

Response (`ListCloudConnectorsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CloudConnectors` | list<[CloudConnectorSummary](shapes-3.md#cloudconnectorsummary)> |  | A list of cloud connector summary objects. |
| `NextToken` | string |  | The token to use when requesting the next set of items. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `ListCommandInvocations`

- An invocation is copy of a command sent to a specific managed node. A command can apply to one or more managed nodes. A command invocation applies to one managed node. For example, if a user runs `SendCommand` against three managed nodes, then a command invocation is created for each requested managed node ID. `ListCommandInvocations` provide status about command execution.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListCommandInvocations`
- CLI: `aws ssm list-command-invocations`
- boto3: `list_command_invocations` (client `ssm`)
- IAM actions: `ssm:ListCommandInvocations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CommandInvocations`, pageSize `MaxResults`

Request (`ListCommandInvocationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommandId` | string | no | length 36..36 | (Optional) The invocations for a specific command ID. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | (Optional) The command execution details for a specific managed node ID. |
| `MaxResults` | integer | no | range 1..50 | (Optional) The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | (Optional) The token for the next set of items to return. (You received this token from a previous call.) |
| `Filters` | list<[CommandFilter](shapes-1.md#commandfilter)> | no | length 1..5 | (Optional) One or more filters. Use a filter to return a more specific list of results. |
| `Details` | boolean | no | model default `false` | (Optional) If set this returns the response of the command executions and any command output. The default value is `false`. |

Response (`ListCommandInvocationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CommandInvocations` | list<[CommandInvocation](shapes-2.md#commandinvocation)> |  | (Optional) A list of all invocations. |
| `NextToken` | string |  | (Optional) The token for the next set of items to return. (You received this token from a previous call.) |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidCommandId`](shapes-1.md#invalidcommandid), [`InvalidFilterKey`](shapes-2.md#invalidfilterkey), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `ListCommands`

- Lists the commands requested by users of the Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListCommands`
- CLI: `aws ssm list-commands`
- boto3: `list_commands` (client `ssm`)
- IAM actions: `ssm:ListCommands`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Commands`, pageSize `MaxResults`

Request (`ListCommandsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommandId` | string | no | length 36..36 | (Optional) If provided, lists only the specified command. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | (Optional) Lists commands issued against this managed node ID.<br>Note:<br>You can't specify a managed node ID in the same command that you specify `Status` = `Pending`. This is because the command hasn't reached the managed node yet. |
| `MaxResults` | integer | no | range 1..50 | (Optional) The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | (Optional) The token for the next set of items to return. (You received this token from a previous call.) |
| `Filters` | list<[CommandFilter](shapes-1.md#commandfilter)> | no | length 1..5 | (Optional) One or more filters. Use a filter to return a more specific list of results. |

Response (`ListCommandsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Commands` | list<[Command](shapes-4.md#command)> |  | (Optional) The list of commands requested by the user. |
| `NextToken` | string |  | (Optional) The token for the next set of items to return. (You received this token from a previous call.) |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidCommandId`](shapes-1.md#invalidcommandid), [`InvalidFilterKey`](shapes-2.md#invalidfilterkey), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `ListComplianceItems`

- For a specified resource ID, this API operation returns a list of compliance statuses for different resource types. Currently, you can only specify one resource ID per call. List results depend on the criteria specified in the filter.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListComplianceItems`
- CLI: `aws ssm list-compliance-items`
- boto3: `list_compliance_items` (client `ssm`)
- IAM actions: `ssm:ListComplianceItems`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ComplianceItems`, pageSize `MaxResults`

Request (`ListComplianceItemsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[ComplianceStringFilter](shapes-1.md#compliancestringfilter)> | no |  | One or more compliance filters. Use a filter to return a more specific list of results. |
| `ResourceIds` | list<string> | no | length 1.. | The ID for the resources from which to get compliance information. Currently, you can only specify one resource ID. |
| `ResourceTypes` | list<string> | no | length 1.. | The type of resource from which to get compliance information. Currently, the only supported resource type is `ManagedInstance`. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListComplianceItemsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComplianceItems` | list<[ComplianceItem](shapes-1.md#complianceitem)> |  | A list of compliance information for the specified resource ID. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidNextToken`](shapes-2.md#invalidnexttoken), [`InvalidResourceId`](shapes-2.md#invalidresourceid), [`InvalidResourceType`](shapes-2.md#invalidresourcetype)

### `ListComplianceSummaries`

- Returns a summary count of compliant and non-compliant resources for a compliance type. For example, this call can return State Manager associations, patches, or custom compliance types according to the filter criteria that you specify.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListComplianceSummaries`
- CLI: `aws ssm list-compliance-summaries`
- boto3: `list_compliance_summaries` (client `ssm`)
- IAM actions: `ssm:ListComplianceSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ComplianceSummaryItems`, pageSize `MaxResults`

Request (`ListComplianceSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[ComplianceStringFilter](shapes-1.md#compliancestringfilter)> | no |  | One or more compliance or inventory filters. Use a filter to return a more specific list of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. Currently, you can specify null or 50. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListComplianceSummariesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComplianceSummaryItems` | list<[ComplianceSummaryItem](shapes-3.md#compliancesummaryitem)> |  | A list of compliant and non-compliant summary counts based on compliance types. For example, this call returns State Manager associations, patches, or custom compliance types according to the filter criteria that you specified. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `ListDocumentMetadataHistory`

- Important:<br>Amazon Web Services Systems Manager Change Manager is no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see [Amazon Web Services Systems Manager Change Manager availability change](https://docs.aws.amazon.com/systems-manager/latest/userguide/change-manager-availability-change.html).<br>Information about approval reviews for a version of a change template in Change Manager.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListDocumentMetadataHistory`
- CLI: `aws ssm list-document-metadata-history`
- boto3: `list_document_metadata_history` (client `ssm`)
- IAM actions: `ssm:ListDocumentMetadataHistory`

Request (`ListDocumentMetadataHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the change template. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the change template. |
| `Metadata` | [DocumentMetadataEnum](shapes-1.md#documentmetadataenum) | yes |  | The type of data for which details are being requested. Currently, the only supported value is `DocumentReviews`. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListDocumentMetadataHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the change template. |
| `DocumentVersion` | string | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the change template. |
| `Author` | string |  | The user ID of the person in the organization who requested the review of the change template. |
| `Metadata` | [DocumentMetadataResponseInfo](shapes-3.md#documentmetadataresponseinfo) |  | Information about the response to the change template approval request. |
| `NextToken` | string |  | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentVersion`](shapes-2.md#invaliddocumentversion), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `ListDocumentVersions`

- List all versions for a document.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListDocumentVersions`
- CLI: `aws ssm list-document-versions`
- boto3: `list_document_versions` (client `ssm`)
- IAM actions: `ssm:ListDocumentVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DocumentVersions`, pageSize `MaxResults`

Request (`ListDocumentVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the document. You can specify an Amazon Resource Name (ARN). |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListDocumentVersionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentVersions` | list<[DocumentVersionInfo](shapes-3.md#documentversioninfo)> | length 1.. | The document versions. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `ListDocuments`

- Returns all Systems Manager (SSM) documents in the current Amazon Web Services account and Amazon Web Services Region. You can limit the results of this request by using a filter.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListDocuments`
- CLI: `aws ssm list-documents`
- boto3: `list_documents` (client `ssm`)
- IAM actions: `ssm:ListDocuments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DocumentIdentifiers`, pageSize `MaxResults`

Request (`ListDocumentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentFilterList` | list<[DocumentFilter](shapes-1.md#documentfilter)> | no | length 1.. | This data type is deprecated. Instead, use `Filters`. |
| `Filters` | list<[DocumentKeyValuesFilter](shapes-1.md#documentkeyvaluesfilter)> | no | length 0..6 | One or more `DocumentKeyValuesFilter` objects. Use a filter to return a more specific list of results. For keys, you can specify one or more key-value pair tags that have been applied to a document. Other valid keys include `Owner`, `Name`, `PlatformTypes`, `DocumentType`, `TargetType`, and `CloudProviders`. For example, to return documents you own use `Key=Owner,Values=Self`. To specify a custom key-value pair, use the format `Key=tag:tagName,Values=valueName`.<br>Note:<br>This API operation only supports filtering documents by using a single tag key and one or more tag values. For example: `Key=tag:tagName,Values=valueName1,valueName2` |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListDocumentsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentIdentifiers` | list<[DocumentIdentifier](shapes-4.md#documentidentifier)> |  | The names of the SSM documents. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilterKey`](shapes-2.md#invalidfilterkey), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `ListInventoryEntries`

- A list of inventory items returned by the request.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListInventoryEntries`
- CLI: `aws ssm list-inventory-entries`
- boto3: `list_inventory_entries` (client `ssm`)
- IAM actions: `ssm:ListInventoryEntries`

Request (`ListInventoryEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID for which you want inventory information. |
| `TypeName` | string | yes | length 1..100; pattern `^(AWS\|Custom):.*$` | The type of inventory item for which you want information. |
| `Filters` | list<[InventoryFilter](shapes-2.md#inventoryfilter)> | no | length 1..5 | One or more filters. Use a filter to return a more specific list of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListInventoryEntriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TypeName` | string | length 1..100; pattern `^(AWS\|Custom):.*$` | The type of inventory item returned by the request. |
| `InstanceId` | string | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID targeted by the request to query inventory information. |
| `SchemaVersion` | string | pattern `^([0-9]{1,6})(\.[0-9]{1,6})$` | The inventory schema version used by the managed nodes. |
| `CaptureTime` | string | pattern `^(20)[0-9][0-9]-(0[1-9]\|1[012])-([12][0-9]\|3[01]\|0[1-9])(T)(2[0-3]\|[0-1][0-9])(:[0-5][0-9])(:[0-5][0-9])(Z)$` | The time that inventory information was collected for the managed nodes. |
| `Entries` | list<map<string, string>> | length 0..10000 | A list of inventory items on the managed nodes. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidNextToken`](shapes-2.md#invalidnexttoken), [`InvalidTypeNameException`](shapes-2.md#invalidtypenameexception)

### `ListNodes`

- Takes in filters and returns a list of managed nodes matching the filter criteria.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListNodes`
- CLI: `aws ssm list-nodes`
- boto3: `list_nodes` (client `ssm`)
- IAM actions: `ssm:ListNodes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Nodes`, pageSize `MaxResults`

Request (`ListNodesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncName` | string | no | length 1..64 | The name of the Amazon Web Services managed resource data sync to retrieve information about.<br>For cross-account/cross-Region configurations, this parameter is required, and the name of the supported resource data sync is `AWS-QuickSetup-ManagedNode`.<br>For single account/single-Region configurations, the parameter is not required. |
| `Filters` | list<[NodeFilter](shapes-2.md#nodefilter)> | no | length 1..5 | One or more filters. Use a filter to return a more specific list of managed nodes. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListNodesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Nodes` | list<[Node](shapes-3.md#node)> | length 0..50 | A list of managed nodes that match the specified filter criteria. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidNextToken`](shapes-2.md#invalidnexttoken), [`ResourceDataSyncNotFoundException`](shapes-3.md#resourcedatasyncnotfoundexception), [`UnsupportedOperationException`](shapes-4.md#unsupportedoperationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `DescribeParameters`: the model description of `Filters` says "This data type is deprecated. Instead, use ParameterFilters.".
- Deprecated: output members of the operation `GetMaintenanceWindowExecutionTask`: the model description of `TaskParameters` says "TaskParameters has been deprecated. To specify parameters to pass to a task when it runs, instead use the Parameters option in the TaskInvocationParameters structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.".
- Deprecated: output members of the operation `GetMaintenanceWindowTask`: the model description of `TaskParameters` says "TaskParameters has been deprecated. To specify parameters to pass to a task when it runs, instead use the Parameters option in the TaskInvocationParameters structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters."; the model description of `LoggingInfo` says "LoggingInfo has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the OutputS3BucketName and OutputS3KeyPrefix options in the TaskInvocationParameters structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.".
- Deprecated: input members of the operation `ListDocuments`: the model description of `DocumentFilterList` says "This data type is deprecated. Instead, use Filters.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ssm/2014-11-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
