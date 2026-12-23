---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight operations (quicksight) (part 2/7)

## Signature / Usage

Operations of `quicksight` (sdkId `QuickSight`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteAccountCustomPermission`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /accounts/{AwsAccountId}/custom-permission HTTP/1.1
```

## Options / Props

### `DeleteAccountCustomPermission`

- Unapplies a custom permissions profile from an account.
- HTTP: `DELETE /accounts/{AwsAccountId}/custom-permission` (success 200)
- CLI: `aws quicksight delete-account-custom-permission`
- boto3: `delete_account_custom_permission` (client `quicksight`)
- IAM actions: `quicksight:DeleteAccountCustomPermission`

Request (`DeleteAccountCustomPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account from which you want to unapply the custom permissions profile. |

Response (`DeleteAccountCustomPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | body | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteAccountCustomization`

- Important:<br>This API permanently deletes all Quick Sight customizations for the specified Amazon Web Services account and namespace. When you delete account customizations:<br>- All customizations are removed including themes, branding, and visual settings<br>- This action cannot be undone through the API<br>- Users will see default Quick Sight styling after customizations are deleted<br>Before proceeding: Ensure you have backups of any custom themes or branding elements you may want to recreate.<br>Deletes all Amazon Quick Sight customizations for the specified Amazon Web Services account and Quick Sight namespace.
- HTTP: `DELETE /accounts/{AwsAccountId}/customizations` (success 200)
- CLI: `aws quicksight delete-account-customization`
- boto3: `delete_account_customization` (client `quicksight`)
- IAM actions: `quicksight:DeleteAccountCustomization`

Request (`DeleteAccountCustomizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to delete Quick Sight customizations from. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick Sight namespace that you're deleting the customizations from. |

Response (`DeleteAccountCustomizationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteAccountSubscription`

- Important:<br>Deleting your Quick Sight account subscription has permanent, irreversible consequences across all Amazon Web Services regions:<br>- Global deletion – Running this operation from any single region will delete your Quick Sight account and all data in every Amazon Web Services region where you have Quick Sight resources.<br>- Complete data loss – All dashboards, analyses, datasets, data sources, and custom visuals will be permanently deleted across all regions.<br>- Embedded content failure – All embedded dashboards and visuals in your applications will immediately stop working and display errors to end users.<br>- Shared resources removed – All shared dashboards, folders, and resources will become inaccessible to other users and external recipients.<br>- User access terminated – All Quick Sight users in your account will lose access immediately, including authors, readers, and administrators.<br>- No recovery possible – Once deleted, your Quick Sight account and all associated data cannot be restored.<br>Consider exporting critical dashboards and data before proceeding with account deletion.<br>Use the `DeleteAccountSubscription` operation to delete an Quick Sight account. This operation will result in an error message if you have configured your account termination protection settings to `True`. To change this setting and delete your account, call the `UpdateAccountSettings` API and set the value of the `TerminationProtectionEnabled` parameter to `False`, then make another call to the `DeleteAccountSubscription` API.
- HTTP: `DELETE /account/{AwsAccountId}` (success 200)
- CLI: `aws quicksight delete-account-subscription`
- boto3: `delete_account_subscription` (client `quicksight`)
- IAM actions: `quicksight:DeleteAccountSubscription`, `quicksight:Unsubscribe`

Request (`DeleteAccountSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the account that you want to delete. |

Response (`DeleteAccountSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteActionConnector`

- Hard deletes an action connector, making it unrecoverable. This operation removes the connector and all its associated configurations. Any resources currently using this action connector will no longer be able to perform actions through it.
- HTTP: `DELETE /accounts/{AwsAccountId}/action-connectors/{ActionConnectorId}` (success 200)
- CLI: `aws quicksight delete-action-connector`
- boto3: `delete_action_connector` (client `quicksight`)
- IAM actions: `quicksight:DeleteActionConnector`

Request (`DeleteActionConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that contains the action connector to delete. |
| `ActionConnectorId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the action connector to delete. |

Response (`DeleteActionConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the deleted action connector. |
| `ActionConnectorId` | string | body | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the deleted action connector. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status code of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteAgent`

- Deletes an agent.
- HTTP: `DELETE /accounts/{AwsAccountId}/agents/{AgentId}` (success 200)
- CLI: `aws quicksight delete-agent`
- boto3: `delete_agent` (client `quicksight`)
- IAM actions: `quicksight:DeleteAgent`
- Idempotent

Request (`DeleteAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AgentId` | string | uri | yes |  | The unique identifier for the agent to delete. |
| `AwsAccountId` | string | uri | yes |  | The ID of the Amazon Web Services account that contains the agent. |

Response (`DeleteAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteAnalysis`

- Deletes an analysis from Amazon Quick Sight. You can optionally include a recovery window during which you can restore the analysis. If you don't specify a recovery window value, the operation defaults to 30 days. Amazon Quick Sight attaches a `DeletionTime` stamp to the response that specifies the end of the recovery window. At the end of the recovery window, Amazon Quick Sight deletes the analysis permanently.<br>At any time before recovery window ends, you can use the `RestoreAnalysis` API operation to remove the `DeletionTime` stamp and cancel the deletion of the analysis. The analysis remains visible in the API until it's deleted, so you can describe it but you can't make a template from it.<br>An analysis that's scheduled for deletion isn't accessible in the Amazon Quick Sight console. To access it in the console, restore it. Deleting an analysis doesn't delete the dashboards that you publish from it.
- HTTP: `DELETE /accounts/{AwsAccountId}/analyses/{AnalysisId}` (success 200)
- CLI: `aws quicksight delete-analysis`
- boto3: `delete_analysis` (client `quicksight`)
- IAM actions: `quicksight:DeleteAnalysis`

Request (`DeleteAnalysisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account where you want to delete an analysis. |
| `AnalysisId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis that you're deleting. |
| `RecoveryWindowInDays` | long | query `recovery-window-in-days` | no | range 7..30 | A value that specifies the number of days that Amazon Quick Sight waits before it deletes the analysis. You can't use this parameter with the `ForceDeleteWithoutRecovery` option in the same API call. The default value is 30. |
| `ForceDeleteWithoutRecovery` | boolean | query `force-delete-without-recovery` | no | model default `false` | This option defaults to the value `NoForceDeleteWithoutRecovery`. To immediately delete the analysis, add the `ForceDeleteWithoutRecovery` option. You can't restore an analysis after it's deleted. |

Response (`DeleteAnalysisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the deleted analysis. |
| `AnalysisId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the deleted analysis. |
| `DeletionTime` | timestamp | body |  | The date and time that the analysis is scheduled to be deleted. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DeleteApp`

- Deletes an app.
- HTTP: `DELETE /accounts/{AwsAccountId}/apps/{AppId}` (success 200)
- CLI: `aws quicksight delete-app`
- boto3: `delete_app` (client `quicksight`)
- IAM actions: `quicksight:DeleteApp`
- Idempotent

Request (`DeleteAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the app. |
| `AppId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the app that you want to delete. |

Response (`DeleteAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterException`](shapes-5.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteApprovalPolicy`

- Deletes an approval policy in Quick Sight.
- HTTP: `DELETE /governance/approvalworkflows/policies/{PolicyId}` (success 200)
- CLI: `aws quicksight delete-approval-policy`
- boto3: `delete_approval_policy` (client `quicksight`)
- IAM actions: `quicksight:DeleteApprovalPolicy`
- Idempotent

Request (`DeleteApprovalPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The unique identifier of the approval policy to delete. |

Response (`DeleteApprovalPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteBrand`

- Important:<br>This API permanently deletes the specified Quick Sight brand. When you delete a brand:<br>- The brand and all its associated branding elements are permanently removed<br>- Any applications or dashboards using this brand will revert to default styling<br>- This action cannot be undone through the API<br>Before proceeding: Verify that the brand is no longer needed and consider the impact on any applications currently using this brand.<br>Deletes an Quick Sight brand.
- HTTP: `DELETE /accounts/{AwsAccountId}/brands/{BrandId}` (success 200)
- CLI: `aws quicksight delete-brand`
- boto3: `delete_brand` (client `quicksight`)
- IAM actions: `quicksight:DeleteBrand`
- Idempotent

Request (`DeleteBrandRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the brand. |
| `BrandId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the Quick brand. |

Response (`DeleteBrandResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalServerException`](shapes-5.md#internalserverexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteBrandAssignment`

- Deletes a brand assignment.
- HTTP: `DELETE /accounts/{AwsAccountId}/brandassignments` (success 200)
- CLI: `aws quicksight delete-brand-assignment`
- boto3: `delete_brand_assignment` (client `quicksight`)
- IAM actions: `quicksight:DeleteBrandAssignment`
- Idempotent

Request (`DeleteBrandAssignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the brand assignment. |

Response (`DeleteBrandAssignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalServerException`](shapes-5.md#internalserverexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteCustomPermissions`

- Deletes a custom permissions profile.
- HTTP: `DELETE /accounts/{AwsAccountId}/custom-permissions/{CustomPermissionsName}` (success 200)
- CLI: `aws quicksight delete-custom-permissions`
- boto3: `delete_custom_permissions` (client `quicksight`)
- IAM actions: `quicksight:DeleteCustomPermissions`

Request (`DeleteCustomPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the custom permissions profile that you want to delete. |
| `CustomPermissionsName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The name of the custom permissions profile that you want to delete. |

Response (`DeleteCustomPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | body | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the custom permissions profile. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteDashboard`

- Deletes a dashboard.
- HTTP: `DELETE /accounts/{AwsAccountId}/dashboards/{DashboardId}` (success 200)
- CLI: `aws quicksight delete-dashboard`
- boto3: `delete_dashboard` (client `quicksight`)
- IAM actions: `quicksight:DeleteDashboard`

Request (`DeleteDashboardRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard that you're deleting. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `VersionNumber` | long | query `version-number` | no | range 1.. | The version number of the dashboard. If the version number property is provided, only the specified version of the dashboard is deleted. |

Response (`DeleteDashboardResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Secure Socket Layer (SSL) properties that apply for the resource. |
| `DashboardId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the dashboard. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DeleteDataSet`

- Deletes a dataset.
- HTTP: `DELETE /accounts/{AwsAccountId}/data-sets/{DataSetId}` (success 200)
- CLI: `aws quicksight delete-data-set`
- boto3: `delete_data_set` (client `quicksight`)
- IAM actions: `quicksight:DeleteDataSet`

Request (`DeleteDataSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID for the dataset that you want to delete. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DeleteDataSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the dataset. |
| `DataSetId` | string | body |  | The ID for the dataset that you want to delete. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteDataSetRefreshProperties`

- Deletes the dataset refresh properties of the dataset.
- HTTP: `DELETE /accounts/{AwsAccountId}/data-sets/{DataSetId}/refresh-properties` (success 200)
- CLI: `aws quicksight delete-data-set-refresh-properties`
- boto3: `delete_data_set_refresh_properties` (client `quicksight`)
- IAM actions: `quicksight:DeleteDataSetRefreshProperties`

Request (`DeleteDataSetRefreshPropertiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID of the dataset. |

Response (`DeleteDataSetRefreshPropertiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteDataSource`

- Deletes the data source permanently. This operation breaks all the datasets that reference the deleted data source.
- HTTP: `DELETE /accounts/{AwsAccountId}/data-sources/{DataSourceId}` (success 200)
- CLI: `aws quicksight delete-data-source`
- boto3: `delete_data_source` (client `quicksight`)
- IAM actions: `quicksight:DeleteDataSource`

Request (`DeleteDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSourceId` | string | uri | yes |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DeleteDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the data source that you deleted. |
| `DataSourceId` | string | body |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteDefaultQBusinessApplication`

- Deletes a linked Amazon Q Business application from an Quick Sight account
- HTTP: `DELETE /accounts/{AwsAccountId}/default-qbusiness-application` (success 200)
- CLI: `aws quicksight delete-default-q-business-application`
- boto3: `delete_default_q_business_application` (client `quicksight`)
- IAM actions: `quicksight:DeleteDefaultQBusinessApplication`

Request (`DeleteDefaultQBusinessApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Quick Sight account that you want to disconnect from a Amazon Q Business application. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick Sight namespace that you want to delete a linked Amazon Q Business application from. If this field is left blank, the Amazon Q Business application is deleted from the default namespace. Currently, the default namespace is the only valid value for this parameter. |

Response (`DeleteDefaultQBusinessApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteDlpSetting`

- Deletes a DLP setting configuration from an Amazon Web Services account.
- HTTP: `DELETE /accounts/{AwsAccountId}/data-loss-prevention/settings/{DlpSettingId}` (success 200)
- CLI: `aws quicksight delete-dlp-setting`
- boto3: `delete_dlp_setting` (client `quicksight`)
- IAM actions: `quicksight:DeleteDlpSetting`
- Idempotent

Request (`DeleteDlpSettingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the DLP setting that you want to delete. |
| `DlpSettingId` | string | uri | yes | length 1..256; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the DLP setting that you want to delete. |

Response (`DeleteDlpSettingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the deleted DLP setting. |
| `DlpSettingId` | string | body | length 1..256; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the deleted DLP setting. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteFlow`

- Permanently deletes a flow from the specified Amazon Web Services account. This operation cannot be undone.
- HTTP: `DELETE /accounts/{AwsAccountId}/flows/{FlowId}` (success 200)
- CLI: `aws quicksight delete-flow`
- boto3: `delete_flow` (client `quicksight`)
- IAM actions: `quicksight:DeleteFlow`
- Idempotent

Request (`DeleteFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the flow that you are deleting. |
| `FlowId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow to delete. |

Response (`DeleteFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteFolder`

- Deletes an empty folder.
- HTTP: `DELETE /accounts/{AwsAccountId}/folders/{FolderId}` (success 200)
- CLI: `aws quicksight delete-folder`
- boto3: `delete_folder` (client `quicksight`)
- IAM actions: `quicksight:DeleteFolder`

Request (`DeleteFolderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder. |
| `FolderId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |

Response (`DeleteFolderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `Arn` | string | body |  | The Amazon Resource Name of the deleted folder. |
| `FolderId` | string | body | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DeleteFolderMembership`

- Removes an asset, such as a dashboard, analysis, or dataset, from a folder.
- HTTP: `DELETE /accounts/{AwsAccountId}/folders/{FolderId}/members/{MemberType}/{MemberId}` (success 200)
- CLI: `aws quicksight delete-folder-membership`
- boto3: `delete_folder_membership` (client `quicksight`)
- IAM actions: `quicksight:DeleteFolderMembership`, `quicksight:UpdateAnalysisPermissions`, `quicksight:UpdateDashboardPermissions`, `quicksight:UpdateDataSetPermissions`, `quicksight:UpdateDataSourcePermissions`, `quicksight:UpdateTopicPermissions`

Request (`DeleteFolderMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder. |
| `FolderId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The Folder ID. |
| `MemberId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the asset that you want to delete. |
| `MemberType` | [MemberType](shapes-5.md#membertype) | uri | yes |  | The member type of the asset that you want to delete from a folder. |

Response (`DeleteFolderMembershipResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | body | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DeleteGroup`

- Removes a user group from Amazon Quick Sight.
- HTTP: `DELETE /accounts/{AwsAccountId}/namespaces/{Namespace}/groups/{GroupName}` (success 200)
- CLI: `aws quicksight delete-group`
- boto3: `delete_group` (client `quicksight`)
- IAM actions: `quicksight:DeleteGroup`

Request (`DeleteGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the group that you want to delete. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the group that you want to delete. |

Response (`DeleteGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteGroupMembership`

- Removes a user from a group so that the user is no longer a member of the group.
- HTTP: `DELETE /accounts/{AwsAccountId}/namespaces/{Namespace}/groups/{GroupName}/members/{MemberName}` (success 200)
- CLI: `aws quicksight delete-group-membership`
- boto3: `delete_group_membership` (client `quicksight`)
- IAM actions: `quicksight:DeleteGroupMembership`

Request (`DeleteGroupMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MemberName` | string | uri | yes | length 1..256; pattern `^[\u0020-\u00FF]+$` | The name of the user that you want to delete from the group membership. |
| `GroupName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the group that you want to delete the user from. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the group that you want to remove a user from. |

Response (`DeleteGroupMembershipResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteIAMPolicyAssignment`

- Deletes an existing IAM policy assignment.
- HTTP: `DELETE /accounts/{AwsAccountId}/namespace/{Namespace}/iam-policy-assignments/{AssignmentName}` (success 200)
- CLI: `aws quicksight delete-iam-policy-assignment`
- boto3: `delete_iam_policy_assignment` (client `quicksight`)
- IAM actions: `quicksight:DeleteIAMPolicyAssignment`

Request (`DeleteIAMPolicyAssignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID where you want to delete the IAM policy assignment. |
| `AssignmentName` | string | uri | yes | length 1..; pattern `^(?=^.{2,256}$)(?!.*\s)[0-9a-zA-Z-_.:=+@]*$` | The name of the assignment. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that contains the assignment. |

Response (`DeleteIAMPolicyAssignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssignmentName` | string | body | length 1..; pattern `^(?=^.{2,256}$)(?!.*\s)[0-9a-zA-Z-_.:=+@]*$` | The name of the assignment. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentUpdatingException`](shapes-2.md#concurrentupdatingexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteIdentityPropagationConfig`

- Deletes all access scopes and authorized targets that are associated with a service from the Quick Sight IAM Identity Center application.<br>This operation is only supported for Quick Sight accounts that use IAM Identity Center.
- HTTP: `DELETE /accounts/{AwsAccountId}/identity-propagation-config/{Service}` (success 200)
- CLI: `aws quicksight delete-identity-propagation-config`
- boto3: `delete_identity_propagation_config` (client `quicksight`)
- IAM actions: `quicksight:DeleteIdentityPropagationConfig`

Request (`DeleteIdentityPropagationConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that you want to delete an identity propagation configuration from. |
| `Service` | [ServiceType](shapes-7.md#servicetype) | uri | yes |  | The name of the Amazon Web Services service that you want to delete the associated access scopes and authorized targets from. |

Response (`DeleteIdentityPropagationConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteInboundConnector`

- Deletes an inbound connector. You must disable the connector before you can delete it. When you delete a connector, Quick Sight doesn't delete the access control applications that are associated with it.
- HTTP: `DELETE /accounts/{AwsAccountId}/inbound-connectors/{InboundConnectorId}` (success 200)
- CLI: `aws quicksight delete-inbound-connector`
- boto3: `delete_inbound_connector` (client `quicksight`)
- IAM actions: `quicksight:DeleteInboundConnector`
- Idempotent

Request (`DeleteInboundConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `InboundConnectorId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the inbound connector. |

Response (`DeleteInboundConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `InboundConnectorId` | string | body |  | The ID of the deleted inbound connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteKnowledgeBase`

- Deletes a knowledge base.
- HTTP: `DELETE /v1/accounts/{AwsAccountId}/knowledge-bases/{KnowledgeBaseId}` (success 202)
- CLI: `aws quicksight delete-knowledge-base`
- boto3: `delete_knowledge_base` (client `quicksight`)
- IAM actions: `quicksight:DeleteKnowledgeBase`

Request (`DeleteKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |

Response (`DeleteKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the deleted knowledge base. |
| `KnowledgeBaseId` | string | body | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the deleted knowledge base. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteKnowledgeBaseRefreshSchedule`

- Deletes the refresh schedule for an Amazon Quick Sight knowledge base. Delete the schedule when you no longer want the knowledge base to refresh automatically.
- HTTP: `DELETE /v1/accounts/{AwsAccountId}/knowledge-bases/{KnowledgeBaseId}/kb-refresh-schedules/{ScheduleId}` (success 200)
- CLI: `aws quicksight delete-knowledge-base-refresh-schedule`
- boto3: `delete_knowledge_base_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:DeleteKnowledgeBaseRefreshSchedule`
- Idempotent

Request (`DeleteKnowledgeBaseRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `ScheduleId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z_=-][0-9a-zA-Z_=.-]*$` | The unique identifier for the refresh schedule to delete. |

Response (`DeleteKnowledgeBaseRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScheduleId` | string | body | length 1..1024; pattern `^[0-9a-zA-Z_=-][0-9a-zA-Z_=.-]*$` | The unique identifier for the deleted refresh schedule. |
| `KnowledgeBaseArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base that the schedule applied to. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteLimitsProfile`

- Deletes a limits profile.
- HTTP: `DELETE /governance/limits/accounts/{accountId}/profiles/{profileId}` (success 200)
- CLI: `aws quicksight delete-limits-profile`
- boto3: `delete_limits_profile` (client `quicksight`)
- IAM actions: `quicksight:DeleteLimitsProfile`
- Idempotent

Request (`DeleteLimitsProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | length 1..128; pattern `^lp-[a-f0-9-]+$` | The unique identifier for the limits profile to delete. |
| `accountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the limits profile. |

Response (`DeleteLimitsProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the deleted limits profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteNamespace`

- Deletes a namespace and the users and groups that are associated with the namespace. This is an asynchronous process. Assets including dashboards, analyses, datasets and data sources are not deleted. To delete these assets, you use the API operations for the relevant asset.
- HTTP: `DELETE /accounts/{AwsAccountId}/namespaces/{Namespace}` (success 200)
- CLI: `aws quicksight delete-namespace`
- boto3: `delete_namespace` (client `quicksight`)
- IAM actions: `quicksight:DeleteNamespace`

Request (`DeleteNamespaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to delete the Quick Sight namespace from. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that you want to delete. |

Response (`DeleteNamespaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteOAuthClientApplication`

- Deletes an OAuthClientApplication.
- HTTP: `DELETE /accounts/{AwsAccountId}/oauth-client-applications/{OAuthClientApplicationId}` (success 200)
- CLI: `aws quicksight delete-o-auth-client-application`
- boto3: `delete_o_auth_client_application` (client `quicksight`)
- IAM actions: `quicksight:DeleteOAuthClientApplication`

Request (`DeleteOAuthClientApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `OAuthClientApplicationId` | string | uri | yes | length 1..256; pattern `^[^/][^\p{Cc}]*$` | The ID of the OAuthClientApplication that you want to delete. |

Response (`DeleteOAuthClientApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the OAuthClientApplication that you deleted. |
| `OAuthClientApplicationId` | string | body | length 1..256; pattern `^[^/][^\p{Cc}]*$` | The ID of the OAuthClientApplication. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeletePolicyAssignment`

- Removes a governance policy from an Amazon Quick Sight principal. If the principal doesn't have the specified policy, the request succeeds and makes no change. If the principal has a different policy of the same type, the request fails with a `ConflictException`.
- HTTP: `DELETE /governance-policy-mgmt/accounts/{AccountId}/policy-assignments` (success 200)
- CLI: `aws quicksight delete-policy-assignment`
- boto3: `delete_policy_assignment` (client `quicksight`)
- IAM actions: `quicksight:DeletePolicyAssignment`
- Idempotent

Request (`DeletePolicyAssignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the principal. |
| `PolicyArn` | string | query `PolicyArn` | yes | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy to remove. The operation removes the assignment only if the principal currently has this policy. |
| `PrincipalArn` | string | query `PrincipalArn` | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the user, group, or account to remove the policy from. |
| `Revision` | long | query `Revision` | no | range 1.. | The revision of the assignment from your most recent read. If the assignment has changed since that revision, the request fails with a `ConflictException`. If you don't specify a value, the operation doesn't check the revision. |

Response (`DeletePolicyAssignmentResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-10.md#validationexception)

### `DeleteRefreshSchedule`

- Deletes a refresh schedule from a dataset.
- HTTP: `DELETE /accounts/{AwsAccountId}/data-sets/{DataSetId}/refresh-schedules/{ScheduleId}` (success 200)
- CLI: `aws quicksight delete-refresh-schedule`
- boto3: `delete_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:DeleteRefreshSchedule`

Request (`DeleteRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSetId` | string | uri | yes |  | The ID of the dataset. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `ScheduleId` | string | uri | yes |  | The ID of the refresh schedule. |

Response (`DeleteRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `ScheduleId` | string | body |  | The ID of the refresh schedule. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the refresh schedule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteRoleCustomPermission`

- Removes custom permissions from the role.
- HTTP: `DELETE /accounts/{AwsAccountId}/namespaces/{Namespace}/roles/{Role}/custom-permission` (success 200)
- CLI: `aws quicksight delete-role-custom-permission`
- boto3: `delete_role_custom_permission` (client `quicksight`)
- IAM actions: `quicksight:DeleteRoleCustomPermission`

Request (`DeleteRoleCustomPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Role` | [Role](shapes-6.md#role) | uri | yes |  | The role that you want to remove permissions from. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that includes the role. |

Response (`DeleteRoleCustomPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | body | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteRoleMembership`

- Removes a group from a role.
- HTTP: `DELETE /accounts/{AwsAccountId}/namespaces/{Namespace}/roles/{Role}/members/{MemberName}` (success 200)
- CLI: `aws quicksight delete-role-membership`
- boto3: `delete_role_membership` (client `quicksight`)
- IAM actions: `quicksight:DeleteRoleMembership`, `quicksight:SetGroupMapping`

Request (`DeleteRoleMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MemberName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the group. |
| `Role` | [Role](shapes-6.md#role) | uri | yes |  | The role that you want to remove permissions from. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to create a group in. The Amazon Web Services account ID that you provide must be the same Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that contains the role. |

Response (`DeleteRoleMembershipResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteSpace`

- Deletes an Amazon QuickSight space.
- HTTP: `DELETE /v1/accounts/{AwsAccountId}/spaces/{SpaceId}` (success 204)
- CLI: `aws quicksight delete-space`
- boto3: `delete_space` (client `quicksight`)
- IAM actions: `quicksight:DeleteSpace`
- Idempotent

Request (`DeleteSpaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the space. |
| `SpaceId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space that you want to delete. |

Response (`DeleteSpaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | body | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteTemplate`

- Deletes a template.
- HTTP: `DELETE /accounts/{AwsAccountId}/templates/{TemplateId}` (success 200)
- CLI: `aws quicksight delete-template`
- boto3: `delete_template` (client `quicksight`)
- IAM actions: `quicksight:DeleteTemplate`

Request (`DeleteTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the template that you're deleting. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | An ID for the template you want to delete. |
| `VersionNumber` | long | query `version-number` | no | range 1.. | Specifies the version of the template that you want to delete. If you don't provide a version number, `DeleteTemplate` deletes all versions of the template. |

Response (`DeleteTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the resource. |
| `TemplateId` | string | body | length 1..512; pattern `^[\w\-]+$` | An ID for the template. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DeleteTemplateAlias`

- Deletes the item that the specified template alias points to. If you provide a specific alias, you delete the version of the template that the alias points to.
- HTTP: `DELETE /accounts/{AwsAccountId}/templates/{TemplateId}/aliases/{AliasName}` (success 200)
- CLI: `aws quicksight delete-template-alias`
- boto3: `delete_template_alias` (client `quicksight`)
- IAM actions: `quicksight:DeleteTemplateAlias`

Request (`DeleteTemplateAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the item to delete. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the template that the specified alias is for. |
| `AliasName` | string | uri | yes | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The name for the template alias. To delete a specific alias, you delete the version that the alias points to. You can specify the alias name, or specify the latest version of the template by providing the keyword `$LATEST` in the `AliasName` parameter. |

Response (`DeleteTemplateAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `TemplateId` | string | body | length 1..512; pattern `^[\w\-]+$` | An ID for the template associated with the deletion. |
| `AliasName` | string | body | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The name for the template alias. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the template you want to delete. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DeleteTheme`

- Deletes a theme.
- HTTP: `DELETE /accounts/{AwsAccountId}/themes/{ThemeId}` (success 200)
- CLI: `aws quicksight delete-theme`
- boto3: `delete_theme` (client `quicksight`)
- IAM actions: `quicksight:DeleteTheme`

Request (`DeleteThemeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the theme that you're deleting. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | An ID for the theme that you want to delete. |
| `VersionNumber` | long | query `version-number` | no | range 1.. | The version of the theme that you want to delete.<br>Note: If you don't provide a version number, you're using this call to `DeleteTheme` to delete all versions of the theme. |

Response (`DeleteThemeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the resource. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `ThemeId` | string | body | length 1..512; pattern `^[\w\-]+$` | An ID for the theme. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DeleteThemeAlias`

- Deletes the version of the theme that the specified theme alias points to. If you provide a specific alias, you delete the version of the theme that the alias points to.
- HTTP: `DELETE /accounts/{AwsAccountId}/themes/{ThemeId}/aliases/{AliasName}` (success 200)
- CLI: `aws quicksight delete-theme-alias`
- boto3: `delete_theme_alias` (client `quicksight`)
- IAM actions: `quicksight:DeleteThemeAlias`

Request (`DeleteThemeAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the theme alias to delete. |
| `ThemeId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the theme that the specified alias is for. |
| `AliasName` | string | uri | yes | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The unique name for the theme alias to delete. |

Response (`DeleteThemeAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | body | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The name for the theme alias. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the theme resource using the deleted alias. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `ThemeId` | string | body | length 1..512; pattern `^[\w\-]+$` | An ID for the theme associated with the deletion. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DeleteTopic`

- Deletes a topic.
- HTTP: `DELETE /accounts/{AwsAccountId}/topics/{TopicId}` (success 200)
- CLI: `aws quicksight delete-topic`
- boto3: `delete_topic` (client `quicksight`)
- IAM actions: `quicksight:DeleteTopic`

Request (`DeleteTopicRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want to delete. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to delete. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DeleteTopicResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to delete. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteTopicRefreshSchedule`

- Deletes a topic refresh schedule.
- HTTP: `DELETE /accounts/{AwsAccountId}/topics/{TopicId}/schedules/{DatasetId}` (success 200)
- CLI: `aws quicksight delete-topic-refresh-schedule`
- boto3: `delete_topic_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:DeleteTopicRefreshSchedule`

Request (`DeleteTopicRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `DatasetId` | string | uri | yes |  | The ID of the dataset. |

Response (`DeleteTopicRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `DatasetArn` | string | body |  | The Amazon Resource Name (ARN) of the dataset. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteTopicV2`

- Deletes a Q topic.
- HTTP: `DELETE /accounts/{AwsAccountId}/topicsV2/{TopicId}` (success 200)
- CLI: `aws quicksight delete-topic-v2`
- boto3: `delete_topic_v2` (client `quicksight`)
- IAM actions: `quicksight:DeleteTopic`

Request (`DeleteTopicV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the topic that you want to delete. |
| `TopicId` | string | uri | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to delete. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DeleteTopicV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicId` | string | body | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic that you want to delete. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteUser`

- Deletes the Amazon Quick Sight user that is associated with the identity of the IAM user or role that's making the call. The IAM user isn't deleted as a result of this call.
- HTTP: `DELETE /accounts/{AwsAccountId}/namespaces/{Namespace}/users/{UserName}` (success 200)
- CLI: `aws quicksight delete-user`
- boto3: `delete_user` (client `quicksight`)
- IAM actions: `quicksight:DeleteUser`

Request (`DeleteUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UserName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the user that you want to delete. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the user is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace. Currently, you should set this to `default`. |

Response (`DeleteUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteUserByPrincipalId`

- Deletes a user identified by its principal ID.
- HTTP: `DELETE /accounts/{AwsAccountId}/namespaces/{Namespace}/user-principals/{PrincipalId}` (success 200)
- CLI: `aws quicksight delete-user-by-principal-id`
- boto3: `delete_user_by_principal_id` (client `quicksight`)
- IAM actions: `quicksight:DeleteUserByPrincipalId`

Request (`DeleteUserByPrincipalIdRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PrincipalId` | string | uri | yes |  | The principal ID of the user. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the user is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace. Currently, you should set this to `default`. |

Response (`DeleteUserByPrincipalIdResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteUserCustomPermission`

- Deletes a custom permissions profile from a user.
- HTTP: `DELETE /accounts/{AwsAccountId}/namespaces/{Namespace}/users/{UserName}/custom-permission` (success 200)
- CLI: `aws quicksight delete-user-custom-permission`
- boto3: `delete_user_custom_permission` (client `quicksight`)
- IAM actions: `quicksight:DeleteUserCustomPermission`, `quicksight:UpdateUser`

Request (`DeleteUserCustomPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UserName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The username of the user that you want to remove custom permissions from. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the custom permission configuration that you want to delete. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that the user belongs to. |

Response (`DeleteUserCustomPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DeleteVPCConnection`

- Deletes a VPC connection.
- HTTP: `DELETE /accounts/{AwsAccountId}/vpc-connections/{VPCConnectionId}` (success 200)
- CLI: `aws quicksight delete-vpc-connection`
- boto3: `delete_vpc_connection` (client `quicksight`)
- IAM actions: `quicksight:DeleteVPCConnection`, `iam:PassRole`

Request (`DeleteVPCConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the account where you want to delete a VPC connection. |
| `VPCConnectionId` | string | uri | yes | length 1..1000 | The ID of the VPC connection that you're creating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account. |

Response (`DeleteVPCConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the deleted VPC connection. |
| `VPCConnectionId` | string | body | length 1..1000 | The ID of the VPC connection that you're creating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account. |
| `DeletionStatus` | [VPCConnectionResourceStatus](shapes-10.md#vpcconnectionresourcestatus) | body |  | The deletion status of the VPC connection. |
| `AvailabilityStatus` | [VPCConnectionAvailabilityStatus](shapes-10.md#vpcconnectionavailabilitystatus) | body |  | The availability status of the VPC connection. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeAccessControlApplication`

- Describes an access control application. The response includes client secret metadata, but never client secret values.
- HTTP: `GET /accounts/{AwsAccountId}/access-control-applications/{ApplicationId}` (success 200)
- CLI: `aws quicksight describe-access-control-application`
- boto3: `describe_access_control_application` (client `quicksight`)
- IAM actions: `quicksight:DescribeAccessControlApplication`
- Read-only

Request (`DescribeAccessControlApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `ApplicationId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the access control application. |

Response (`DescribeAccessControlApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `AccessControlApplication` | [AccessControlApplication](shapes-6.md#accesscontrolapplication) | body |  | The access control application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeAccountCustomPermission`

- Describes the custom permissions profile that is applied to an account.
- HTTP: `GET /accounts/{AwsAccountId}/custom-permission` (success 200)
- CLI: `aws quicksight describe-account-custom-permission`
- boto3: `describe_account_custom_permission` (client `quicksight`)
- IAM actions: `quicksight:DescribeAccountCustomPermission`

Request (`DescribeAccountCustomPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account for which you want to describe the applied custom permissions profile. |

Response (`DescribeAccountCustomPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomPermissionsName` | string | body | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The name of the custom permissions profile. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | body | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeAccountCustomization`

- Describes the customizations associated with the provided Amazon Web Services account and Amazon Quick Sight namespace. The Quick Sight console evaluates which customizations to apply by running this API operation with the `Resolved` flag included.<br>To determine what customizations display when you run this command, it can help to visualize the relationship of the entities involved.<br>- `Amazon Web Services account` - The Amazon Web Services account exists at the top of the hierarchy. It has the potential to use all of the Amazon Web Services Regions and Amazon Web Services Services. When you subscribe to Quick Sight, you choose one Amazon Web Services Region to use as your home Region. That's where your free SPICE capacity is located. You can use Quick Sight in any supported Amazon Web Services Region.<br>- `Amazon Web Services Region` - You can sign in to Quick Sight in any Amazon Web Services Region. If you have a user directory, it resides in us-east-1, which is US East (N. Virginia). Generally speaking, these users have access to Quick Sight in any Amazon Web Services Region, unless they are constrained to a namespace.<br>To run the command in a different Amazon Web Services Region, you change your Region settings. If you're using the CLI, you can use one of the following options:<br>- Use [command line options](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.html).<br>- Use [named profiles](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-profiles.html).<br>- Run `aws configure` to change your default Amazon Web Services Region. Use Enter to key the same settings for your keys. For more information, see [Configuring the CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html).<br>- `Namespace` - A Quick Sight namespace is a partition that contains users and assets (data sources, datasets, dashboards, and so on). To access assets that are in a specific namespace, users and groups must also be part of the same namespace. People who share a namespace are completely isolated from users and assets in other namespaces, even if they are in the same Amazon Web Services account and Amazon Web Services Region.<br>- `Applied customizations` - Quick Sight customizations can apply to an Amazon Web Services account or to a namespace. Settings that you apply to a namespace override settings that you apply to an Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/customizations` (success 200)
- CLI: `aws quicksight describe-account-customization`
- boto3: `describe_account_customization` (client `quicksight`)
- IAM actions: `quicksight:DescribeAccountCustomization`

Request (`DescribeAccountCustomizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to describe Quick Sight customizations for. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick Sight namespace that you want to describe Quick Sight customizations for. |
| `Resolved` | boolean | query `resolved` | no | model default `false` | The `Resolved` flag works with the other parameters to determine which view of Quick Sight customizations is returned. You can add this flag to your command to use the same view that Quick Sight uses to identify which customizations to apply to the console. Omit this flag, or set it to `no-resolved`, to reveal customizations that are configured at different levels. |

Response (`DescribeAccountCustomizationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the customization that's associated with this Amazon Web Services account. |
| `AwsAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you're describing. |
| `Namespace` | string | body | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick Sight namespace that you're describing. |
| `AccountCustomization` | [AccountCustomization](shapes-1.md#accountcustomization) | body |  | The Quick Sight customizations that exist. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeAccountSettings`

- Describes the settings that were used when your Quick Sight subscription was first created in this Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/settings` (success 200)
- CLI: `aws quicksight describe-account-settings`
- boto3: `describe_account_settings` (client `quicksight`)
- IAM actions: `quicksight:DescribeAccountSettings`

Request (`DescribeAccountSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the settings that you want to list. |

Response (`DescribeAccountSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountSettings` | [AccountSettings](shapes-3.md#accountsettings) | body |  | The Amazon Quick Sight settings for this Amazon Web Services account. This information includes the edition of Amazon Quick Sight that you subscribed to (Standard or Enterprise) and the notification email for the Amazon Quick Sight subscription.<br>In the Quick Sight console, the Amazon Quick Sight subscription is sometimes referred to as a Quick Sight "account" even though it's technically not an account by itself. Instead, it's a subscription to the Amazon Quick Sight service for your Amazon Web Services account. The edition that you subscribe to applies to Quick in every Amazon Web Services Region where you use it. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeAccountSubscription`

- Use the DescribeAccountSubscription operation to receive a description of an Quick Sight account's subscription. A successful API call returns an `AccountInfo` object that includes an account's name, subscription status, authentication type, edition, and notification email address.
- HTTP: `GET /account/{AwsAccountId}` (success 200)
- CLI: `aws quicksight describe-account-subscription`
- boto3: `describe_account_subscription` (client `quicksight`)
- IAM actions: `quicksight:DescribeAccountSubscription`

Request (`DescribeAccountSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with your Quick Sight account. |

Response (`DescribeAccountSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountInfo` | [AccountInfo](shapes-3.md#accountinfo) | body |  | A structure that contains the following elements:<br>- Your Quick Sight account name.<br>- The edition of Quick Sight that your account is using.<br>- The notification email address that is associated with the Amazon Quick Sight account.<br>- The authentication type of the Quick Sight account.<br>- The status of the Quick Sight account's subscription. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeActionConnector`

- Retrieves detailed information about an action connector, including its configuration, authentication settings, enabled actions, and current status.
- HTTP: `GET /accounts/{AwsAccountId}/action-connectors/{ActionConnectorId}` (success 200)
- CLI: `aws quicksight describe-action-connector`
- boto3: `describe_action_connector` (client `quicksight`)
- IAM actions: `quicksight:DescribeActionConnector`
- Read-only

Request (`DescribeActionConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that contains the action connector. |
| `ActionConnectorId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the action connector to describe. |

Response (`DescribeActionConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ActionConnector` | [ActionConnector](shapes-6.md#actionconnector) | body |  | The detailed information about the action connector, including its configuration and current state. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status code of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeActionConnectorPermissions`

- Retrieves the permissions configuration for an action connector, showing which users, groups, and namespaces have access and what operations they can perform.
- HTTP: `GET /accounts/{AwsAccountId}/action-connectors/{ActionConnectorId}/permissions` (success 200)
- CLI: `aws quicksight describe-action-connector-permissions`
- boto3: `describe_action_connector_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeActionConnectorPermissions`
- Read-only

Request (`DescribeActionConnectorPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that contains the action connector. |
| `ActionConnectorId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the action connector whose permissions you want to describe. |

Response (`DescribeActionConnectorPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the action connector. |
| `ActionConnectorId` | string | body | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the action connector. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | The list of permissions associated with the action connector, including the principals and their allowed actions. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status code of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeAgent`

- Describes an agent.
- HTTP: `GET /accounts/{AwsAccountId}/agents/{AgentId}` (success 200)
- CLI: `aws quicksight describe-agent`
- boto3: `describe_agent` (client `quicksight`)
- IAM actions: `quicksight:DescribeAgent`
- Read-only

Request (`DescribeAgentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AgentId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | The unique identifier for the agent. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the agent. |

Response (`DescribeAgentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Agent` | [Agent](shapes-13.md#agent) | body |  | The full details of the agent, including its configuration, status, and associations. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeAgentPermissions`

- Describes the resource permissions for an agent.
- HTTP: `GET /accounts/{AwsAccountId}/agents/{AgentId}/permissions` (success 200)
- CLI: `aws quicksight describe-agent-permissions`
- boto3: `describe_agent_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeAgentPermissions`
- Read-only

Request (`DescribeAgentPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AgentId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | The unique identifier for the agent. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the agent. |

Response (`DescribeAgentPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the agent. |
| `AgentId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | The unique identifier for the agent. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | The resource permissions for the agent. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeAnalysis`

- Provides a summary of the metadata for an analysis.
- HTTP: `GET /accounts/{AwsAccountId}/analyses/{AnalysisId}` (success 200)
- CLI: `aws quicksight describe-analysis`
- boto3: `describe_analysis` (client `quicksight`)
- IAM actions: `quicksight:DescribeAnalysis`

Request (`DescribeAnalysisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the analysis. You must be using the Amazon Web Services account that the analysis is in. |
| `AnalysisId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis that you're describing. The ID is part of the URL of the analysis. |

Response (`DescribeAnalysisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Analysis` | [Analysis](shapes-13.md#analysis) | body |  | A metadata structure that contains summary information for the analysis that you're describing. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeAnalysisDefinition`

- Provides a detailed description of the definition of an analysis.<br>Note:<br>If you do not need to know details about the content of an Analysis, for instance if you are trying to check the status of a recently created or updated Analysis, use the [`DescribeAnalysis`](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_DescribeAnalysis.html) instead.
- HTTP: `GET /accounts/{AwsAccountId}/analyses/{AnalysisId}/definition` (success 200)
- CLI: `aws quicksight describe-analysis-definition`
- boto3: `describe_analysis_definition` (client `quicksight`)
- IAM actions: `quicksight:DescribeAnalysis`

Request (`DescribeAnalysisDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the analysis. You must be using the Amazon Web Services account that the analysis is in. |
| `AnalysisId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis that you're describing. The ID is part of the URL of the analysis. |

Response (`DescribeAnalysisDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AnalysisId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis described. |
| `Name` | string | body | length 1..2048 | The descriptive name of the analysis. |
| `Errors` | list<[AnalysisError](shapes-3.md#analysiserror)> | body | length 1.. | Errors associated with the analysis. |
| `ResourceStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | Status associated with the analysis.<br>- `CREATION_IN_PROGRESS`<br>- `CREATION_SUCCESSFUL`<br>- `CREATION_FAILED`<br>- `UPDATE_IN_PROGRESS`<br>- `UPDATE_SUCCESSFUL`<br>- `UPDATE_FAILED`<br>- `DELETED` |
| `ThemeArn` | string | body |  | The ARN of the theme of the analysis. |
| `Definition` | [AnalysisDefinition](shapes-13.md#analysisdefinition) | body |  | The definition of an analysis.<br>A definition is the data model of all features in a Dashboard, Template, or Analysis. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/quicksight/2018-04-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/quicksight/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
