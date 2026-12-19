---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight operations (quicksight) (part 3/7)

## Signature / Usage

Operations of `quicksight` (sdkId `QuickSight`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DescribeAnalysisPermissions`, built from the `smithy.api#http` trait; no values or body.

```http
GET /accounts/{AwsAccountId}/analyses/{AnalysisId}/permissions HTTP/1.1
```

## Options / Props

### `DescribeAnalysisPermissions`

- Provides the read and write permissions for an analysis.
- HTTP: `GET /accounts/{AwsAccountId}/analyses/{AnalysisId}/permissions` (success 200)
- CLI: `aws quicksight describe-analysis-permissions`
- boto3: `describe_analysis_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeAnalysisPermissions`

Request (`DescribeAnalysisPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the analysis whose permissions you're describing. You must be using the Amazon Web Services account that the analysis is in. |
| `AnalysisId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis whose permissions you're describing. The ID is part of the analysis URL. |

Response (`DescribeAnalysisPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AnalysisId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis whose permissions you're describing. |
| `AnalysisArn` | string | body |  | The Amazon Resource Name (ARN) of the analysis whose permissions you're describing. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 0..100 | A structure that describes the principals and the resource-level permissions on an analysis. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeApp`

- Describes an app.
- HTTP: `GET /accounts/{AwsAccountId}/apps/{AppId}` (success 200)
- CLI: `aws quicksight describe-app`
- boto3: `describe_app` (client `quicksight`)
- IAM actions: `quicksight:DescribeApp`
- Read-only

Request (`DescribeAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the app. |
| `AppId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the app that you want to describe. |

Response (`DescribeAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `App` | [AppSummary](shapes-1.md#appsummary) | body |  | The information about the app. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterException`](shapes-5.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeAppPermissions`

- Describes the resource permissions for an app.
- HTTP: `GET /accounts/{AwsAccountId}/apps/{AppId}/permissions` (success 200)
- CLI: `aws quicksight describe-app-permissions`
- boto3: `describe_app_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeAppPermissions`
- Read-only

Request (`DescribeAppPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the app. |
| `AppId` | string | uri | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the app. |

Response (`DescribeAppPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the app. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the app. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | The resource permissions for the app. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterException`](shapes-5.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeApprovalPolicy`

- Describes an approval policy in Quick Sight.
- HTTP: `GET /governance/approvalworkflows/policies/{PolicyId}` (success 200)
- CLI: `aws quicksight describe-approval-policy`
- boto3: `describe_approval_policy` (client `quicksight`)
- IAM actions: `quicksight:DescribeApprovalPolicy`
- Read-only

Request (`DescribeApprovalPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The unique identifier of the approval policy to describe. |

Response (`DescribeApprovalPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | [ApprovalPolicy](shapes-4.md#approvalpolicy) | body |  | The approval policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeAssetBundleExportJob`

- Describes an existing export job.<br>Poll job descriptions after a job starts to know the status of the job. When a job succeeds, a URL is provided to download the exported assets' data from. Download URLs are valid for five minutes after they are generated. You can call the `DescribeAssetBundleExportJob` API for a new download URL as needed.<br>Job descriptions are available for 14 days after the job starts.
- HTTP: `GET /accounts/{AwsAccountId}/asset-bundle-export-jobs/{AssetBundleExportJobId}` (success 200)
- CLI: `aws quicksight describe-asset-bundle-export-job`
- boto3: `describe_asset_bundle_export_job` (client `quicksight`)
- IAM actions: `quicksight:DescribeAssetBundleExportJob`

Request (`DescribeAssetBundleExportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account the export job is executed in. |
| `AssetBundleExportJobId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the job that you want described. The job ID is set when you start a new job with a `StartAssetBundleExportJob` API call. |

Response (`DescribeAssetBundleExportJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobStatus` | [AssetBundleExportJobStatus](shapes-1.md#assetbundleexportjobstatus) | body |  | Indicates the status of a job through its queuing and execution.<br>Poll this `DescribeAssetBundleExportApi` until `JobStatus` is either `SUCCESSFUL` or `FAILED`. |
| `DownloadUrl` | string | body | pattern `^(https\|s3)://([^/]+)/?(.*)$`; sensitive | The URL to download the exported asset bundle data from.<br>This URL is available only after the job has succeeded. This URL is valid for 5 minutes after issuance. Call `DescribeAssetBundleExportJob` again for a fresh URL if needed.<br>The downloaded asset bundle is a zip file named `assetbundle-{jobId}.qs`. The file has a `.qs` extension.<br>This URL can't be used in a `StartAssetBundleImportJob` API call and should only be used for download purposes. |
| `Errors` | list<[AssetBundleExportJobError](shapes-1.md#assetbundleexportjoberror)> | body |  | An array of error records that describes any failures that occurred during the export job processing.<br>Error records accumulate while the job runs. The complete set of error records is available after the job has completed and failed. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the export job. |
| `CreatedTime` | timestamp | body |  | The time that the export job was created. |
| `AssetBundleExportJobId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the job. The job ID is set when you start a new job with a `StartAssetBundleExportJob` API call. |
| `AwsAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that the export job was executed in. |
| `ResourceArns` | list<string> | body | length 1..100 | A list of resource ARNs that exported with the job. |
| `IncludeAllDependencies` | boolean | body | model default `false` | The include dependencies flag. |
| `ExportFormat` | [AssetBundleExportFormat](shapes-1.md#assetbundleexportformat) | body |  | The format of the exported asset bundle. A `QUICKSIGHT_JSON` formatted file can be used to make a `StartAssetBundleImportJob` API call. A `CLOUDFORMATION_JSON` formatted file can be used in the CloudFormation console and with the CloudFormation APIs. |
| `CloudFormationOverridePropertyConfiguration` | [AssetBundleCloudFormationOverridePropertyConfiguration](shapes-1.md#assetbundlecloudformationoverridepropertyconfiguration) | body |  | The CloudFormation override property configuration for the export job. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the response. |
| `IncludePermissions` | boolean | body | model default `false` | The include permissions flag. |
| `IncludeTags` | boolean | body | model default `false` | The include tags flag. |
| `ValidationStrategy` | [AssetBundleExportJobValidationStrategy](shapes-1.md#assetbundleexportjobvalidationstrategy) | body |  | The validation strategy that is used to export the analysis or dashboard. |
| `Warnings` | list<[AssetBundleExportJobWarning](shapes-1.md#assetbundleexportjobwarning)> | body |  | An array of warning records that describe the analysis or dashboard that is exported. This array includes UI errors that can be skipped during the validation process.<br>This property only appears if `StrictModeForAllResources` in `ValidationStrategy` is set to `FALSE`. |
| `IncludeFolderMemberships` | boolean | body | model default `false` | The include folder memberships flag. |
| `IncludeFolderMembers` | [IncludeFolderMembers](shapes-4.md#includefoldermembers) | body |  | A setting that determines whether folder members are included. |

Errors: [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeAssetBundleImportJob`

- Describes an existing import job.<br>Poll job descriptions after starting a job to know when it has succeeded or failed. Job descriptions are available for 14 days after job starts.
- HTTP: `GET /accounts/{AwsAccountId}/asset-bundle-import-jobs/{AssetBundleImportJobId}` (success 200)
- CLI: `aws quicksight describe-asset-bundle-import-job`
- boto3: `describe_asset_bundle_import_job` (client `quicksight`)
- IAM actions: `quicksight:DescribeAssetBundleImportJob`

Request (`DescribeAssetBundleImportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account the import job was executed in. |
| `AssetBundleImportJobId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the job. The job ID is set when you start a new job with a `StartAssetBundleImportJob` API call. |

Response (`DescribeAssetBundleImportJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobStatus` | [AssetBundleImportJobStatus](shapes-1.md#assetbundleimportjobstatus) | body |  | Indicates the status of a job through its queuing and execution.<br>Poll the `DescribeAssetBundleImport` API until `JobStatus` returns one of the following values:<br>- `SUCCESSFUL`<br>- `FAILED`<br>- `FAILED_ROLLBACK_COMPLETED`<br>- `FAILED_ROLLBACK_ERROR` |
| `Errors` | list<[AssetBundleImportJobError](shapes-1.md#assetbundleimportjoberror)> | body |  | An array of error records that describes any failures that occurred during the export job processing.<br>Error records accumulate while the job is still running. The complete set of error records is available after the job has completed and failed. |
| `RollbackErrors` | list<[AssetBundleImportJobError](shapes-1.md#assetbundleimportjoberror)> | body |  | An array of error records that describes any failures that occurred while an import job was attempting a rollback.<br>Error records accumulate while the job is still running. The complete set of error records is available after the job has completed and failed. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the import job. |
| `CreatedTime` | timestamp | body |  | The time that the import job was created. |
| `AssetBundleImportJobId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the job. The job ID is set when you start a new job with a `StartAssetBundleImportJob` API call. |
| `AwsAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account the import job was executed in. |
| `AssetBundleImportSource` | [AssetBundleImportSourceDescription](shapes-1.md#assetbundleimportsourcedescription) | body |  | The source of the asset bundle zip file that contains the data that is imported by the job. |
| `OverrideParameters` | [AssetBundleImportJobOverrideParameters](shapes-12.md#assetbundleimportjoboverrideparameters) | body |  | Optional overrides that are applied to the resource configuration before import. |
| `FailureAction` | [AssetBundleImportFailureAction](shapes-1.md#assetbundleimportfailureaction) | body |  | The failure action for the import job. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the response. |
| `OverridePermissions` | [AssetBundleImportJobOverridePermissions](shapes-1.md#assetbundleimportjoboverridepermissions) | body |  | Optional permission overrides that are applied to the resource configuration before import. |
| `OverrideTags` | [AssetBundleImportJobOverrideTags](shapes-8.md#assetbundleimportjoboverridetags) | body |  | Optional tag overrides that are applied to the resource configuration before import. |
| `OverrideValidationStrategy` | [AssetBundleImportJobOverrideValidationStrategy](shapes-1.md#assetbundleimportjoboverridevalidationstrategy) | body |  | An optional validation strategy override for all analyses and dashboards to be applied to the resource configuration before import. |
| `Warnings` | list<[AssetBundleImportJobWarning](shapes-1.md#assetbundleimportjobwarning)> | body |  | An array of warning records that describe all permitted errors that are encountered during the import job. |

Errors: [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeAutomationJob`

- Retrieves the status and details of a specified automation job, including its status and outputs.
- HTTP: `GET /accounts/{AwsAccountId}/automation-groups/{AutomationGroupId}/automations/{AutomationId}/jobs/{JobId}` (success 200)
- CLI: `aws quicksight describe-automation-job`
- boto3: `describe_automation_job` (client `quicksight`)
- IAM actions: `quicksight:DescribeAutomationJob`
- Read-only

Request (`DescribeAutomationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the automation job. |
| `AutomationGroupId` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-([0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}$` | The ID of the automation group that contains the automation. |
| `AutomationId` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-([0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}$` | The ID of the automation that the job belongs to. |
| `IncludeInputPayload` | boolean | query `includeInputPayload` | no | model default `false` | A Boolean value that indicates whether to include the input payload in the response. If set to `true`, the input payload will be included. If set to `false`, the input payload will be returned as `null`. |
| `IncludeOutputPayload` | boolean | query `includeOutputPayload` | no | model default `false` | A Boolean value that indicates whether to include the output payload in the response. If set to `true`, the output payload will be included. If set to `false`, the output payload will be returned as `null`. |
| `JobId` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-([0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}$` | The ID of the automation job to describe. |

Response (`DescribeAutomationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the automation job. |
| `CreatedAt` | timestamp | body |  | The time that the automation job was created. |
| `StartedAt` | timestamp | body |  | The time that the automation job started running. |
| `EndedAt` | timestamp | body |  | The time that the automation job finished running. |
| `JobStatus` | [AutomationJobStatus](shapes-1.md#automationjobstatus) | body |  | The current status of the automation job. |
| `InputPayload` | string | body | length 1..7000000; pattern `^[\s\S]*[{\[].*[}\]]\s*$`; sensitive | The input payload that was provided when the automation job was started. This field is only included when `IncludeInputPayload` is set to `true` in the request. |
| `OutputPayload` | string | body | length 1..7000000; pattern `^[\s\S]*[{\[].*[}\]]\s*$`; sensitive | The output payload that was generated by the automation job. This field is only included when `IncludeOutputPayload` is set to `true` in the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeBrand`

- Describes a brand.
- HTTP: `GET /accounts/{AwsAccountId}/brands/{BrandId}` (success 200)
- CLI: `aws quicksight describe-brand`
- boto3: `describe_brand` (client `quicksight`)
- IAM actions: `quicksight:DescribeBrand`
- Read-only

Request (`DescribeBrandRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the brand. |
| `BrandId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the Quick brand. |
| `VersionId` | string | query `versionId` | no | length 1..512; pattern `^[\w\-]+$` | The ID of the specific version. The default value is the latest version. |

Response (`DescribeBrandResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `BrandDetail` | [BrandDetail](shapes-5.md#branddetail) | body |  | The details of the brand. |
| `BrandDefinition` | [BrandDefinition](shapes-5.md#branddefinition) | body |  | The definition of the brand. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalServerException`](shapes-5.md#internalserverexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeBrandAssignment`

- Describes a brand assignment.
- HTTP: `GET /accounts/{AwsAccountId}/brandassignments` (success 200)
- CLI: `aws quicksight describe-brand-assignment`
- boto3: `describe_brand_assignment` (client `quicksight`)
- IAM actions: `quicksight:DescribeBrandAssignment`
- Read-only

Request (`DescribeBrandAssignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the brand assignment. |

Response (`DescribeBrandAssignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `BrandArn` | string | body |  | The Amazon Resource Name (ARN) of the brand. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalServerException`](shapes-5.md#internalserverexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeBrandPublishedVersion`

- Describes the published version of the brand.
- HTTP: `GET /accounts/{AwsAccountId}/brands/{BrandId}/publishedversion` (success 200)
- CLI: `aws quicksight describe-brand-published-version`
- boto3: `describe_brand_published_version` (client `quicksight`)
- IAM actions: `quicksight:DescribeBrandPublishedVersion`
- Read-only

Request (`DescribeBrandPublishedVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the brand. |
| `BrandId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the Quick brand. |

Response (`DescribeBrandPublishedVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `BrandDetail` | [BrandDetail](shapes-5.md#branddetail) | body |  | The details of the brand. |
| `BrandDefinition` | [BrandDefinition](shapes-5.md#branddefinition) | body |  | The definition of the brand. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalServerException`](shapes-5.md#internalserverexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeCustomPermissions`

- Describes a custom permissions profile.
- HTTP: `GET /accounts/{AwsAccountId}/custom-permissions/{CustomPermissionsName}` (success 200)
- CLI: `aws quicksight describe-custom-permissions`
- boto3: `describe_custom_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeCustomPermissions`

Request (`DescribeCustomPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the custom permissions profile that you want described. |
| `CustomPermissionsName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The name of the custom permissions profile to describe. |

Response (`DescribeCustomPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | body | model default `0` | The HTTP status of the request. |
| `CustomPermissions` | [CustomPermissions](shapes-4.md#custompermissions) | body |  | The custom permissions profile. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeDashboard`

- Provides a summary for a dashboard.
- HTTP: `GET /accounts/{AwsAccountId}/dashboards/{DashboardId}` (success 200)
- CLI: `aws quicksight describe-dashboard`
- boto3: `describe_dashboard` (client `quicksight`)
- IAM actions: `quicksight:DescribeDashboard`

Request (`DescribeDashboardRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard that you're describing. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `VersionNumber` | long | query `version-number` | no | range 1.. | The version number for the dashboard. If a version number isn't passed, the latest published dashboard version is described. |
| `AliasName` | string | query `alias-name` | no | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The alias name. |

Response (`DescribeDashboardResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Dashboard` | [Dashboard](shapes-13.md#dashboard) | body |  | Information about the dashboard. |
| `Status` | integer | status code | model default `0` | The HTTP status of this request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeDashboardDefinition`

- Provides a detailed description of the definition of a dashboard.<br>Note:<br>If you do not need to know details about the content of a dashboard, for instance if you are trying to check the status of a recently created or updated dashboard, use the [`DescribeDashboard`](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_DescribeDashboard.html) instead.
- HTTP: `GET /accounts/{AwsAccountId}/dashboards/{DashboardId}/definition` (success 200)
- CLI: `aws quicksight describe-dashboard-definition`
- boto3: `describe_dashboard_definition` (client `quicksight`)
- IAM actions: `quicksight:DescribeDashboard`

Request (`DescribeDashboardDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard that you're describing. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `VersionNumber` | long | query `version-number` | no | range 1.. | The version number for the dashboard. If a version number isn't passed, the latest published dashboard version is described. |
| `AliasName` | string | query `alias-name` | no | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The alias name. |

Response (`DescribeDashboardDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the dashboard described. |
| `Errors` | list<[DashboardError](shapes-3.md#dashboarderror)> | body | length 1.. | Errors associated with this dashboard version. |
| `Name` | string | body | length 1..2048 | The display name of the dashboard. |
| `ResourceStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | Status associated with the dashboard version.<br>- `CREATION_IN_PROGRESS`<br>- `CREATION_SUCCESSFUL`<br>- `CREATION_FAILED`<br>- `UPDATE_IN_PROGRESS`<br>- `UPDATE_SUCCESSFUL`<br>- `UPDATE_FAILED`<br>- `DELETED` |
| `ThemeArn` | string | body |  | The ARN of the theme of the dashboard. |
| `Definition` | [DashboardVersionDefinition](shapes-13.md#dashboardversiondefinition) | body |  | The definition of a dashboard.<br>A definition is the data model of all features in a Dashboard, Template, or Analysis. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `DashboardPublishOptions` | [DashboardPublishOptions](shapes-12.md#dashboardpublishoptions) | body |  | Options for publishing the dashboard:<br>- `AvailabilityStatus` for `AdHocFilteringOption` - This status can be either `ENABLED` or `DISABLED`. When this is set to `DISABLED`, Amazon Quick Sight disables the left filter pane on the published dashboard, which can be used for ad hoc (one-time) filtering. This option is `ENABLED` by default.<br>- `AvailabilityStatus` for `ExportToCSVOption` - This status can be either `ENABLED` or `DISABLED`. The visual option to export data to .CSV format isn't enabled when this is set to `DISABLED`. This option is `ENABLED` by default.<br>- `VisibilityState` for `SheetControlsOption` - This visibility state can be either `COLLAPSED` or `EXPANDED`. This option is `COLLAPSED` by default.<br>- `AvailabilityStatus` for `QuickSuiteActionsOption` - This status can be either `ENABLED` or `DISABLED`. Features related to Actions in Amazon Quick Suite on dashboards are disabled when this is set to `DISABLED`. This option is `DISABLED` by default.<br>- `AvailabilityStatus` for `ExecutiveSummaryOption` - This status can be either `ENABLED` or `DISABLED`. The option to build an executive summary is disabled when this is set to `DISABLED`. This option is `ENABLED` by default.<br>- `AvailabilityStatus` for `DataStoriesSharingOption` - This status can be either `ENABLED` or `DISABLED`. The option to share a data story is disabled when this is set to `DISABLED`. This option is `ENABLED` by default. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeDashboardPermissions`

- Describes read and write permissions for a dashboard.
- HTTP: `GET /accounts/{AwsAccountId}/dashboards/{DashboardId}/permissions` (success 200)
- CLI: `aws quicksight describe-dashboard-permissions`
- boto3: `describe_dashboard_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeDashboardPermissions`

Request (`DescribeDashboardPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard that you're describing permissions for. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard, also added to the IAM policy. |

Response (`DescribeDashboardPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the dashboard. |
| `DashboardArn` | string | body |  | The Amazon Resource Name (ARN) of the dashboard. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 0..100 | A structure that contains the permissions for the dashboard. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `LinkSharingConfiguration` | [LinkSharingConfiguration](shapes-6.md#linksharingconfiguration) | body |  | A structure that contains the configuration of a shareable link that grants access to the dashboard. Your users can use the link to view and interact with the dashboard, if the dashboard has been shared with them. For more information about sharing dashboards, see [Sharing Dashboards](https://docs.aws.amazon.com/quicksight/latest/user/sharing-a-dashboard.html). |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeDashboardSnapshotJob`

- Describes an existing snapshot job.<br>Poll job descriptions after a job starts to know the status of the job. For information on available status codes, see `JobStatus`.<br>Registered user support<br>This API can be called as before to get status of a job started by the same Quick Sight user.<br>Possible error scenarios<br>Request will fail with an Access Denied error in the following scenarios:<br>- The credentials have expired.<br>- Job has been started by a different user.<br>- Impersonated Quick Sight user doesn't have access to the specified dashboard in the job.
- HTTP: `GET /accounts/{AwsAccountId}/dashboards/{DashboardId}/snapshot-jobs/{SnapshotJobId}` (success 200)
- CLI: `aws quicksight describe-dashboard-snapshot-job`
- boto3: `describe_dashboard_snapshot_job` (client `quicksight`)
- IAM actions: `quicksight:DescribeDashboardSnapshotJob`

Request (`DescribeDashboardSnapshotJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that the dashboard snapshot job is executed in. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the dashboard that you have started a snapshot job for. |
| `SnapshotJobId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the job to be described. The job ID is set when you start a new job with a `StartDashboardSnapshotJob` API call. |

Response (`DescribeDashboardSnapshotJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AwsAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that the dashboard snapshot job is executed in. |
| `DashboardId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the dashboard that you have started a snapshot job for. |
| `SnapshotJobId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the job to be described. The job ID is set when you start a new job with a `StartDashboardSnapshotJob` API call. |
| `UserConfiguration` | [SnapshotUserConfigurationRedacted](shapes-7.md#snapshotuserconfigurationredacted) | body |  | The user configuration for the snapshot job. This information is provided when you make a `StartDashboardSnapshotJob` API call. |
| `SnapshotConfiguration` | [SnapshotConfiguration](shapes-8.md#snapshotconfiguration) | body |  | The snapshot configuration of the job. This information is provided when you make a `StartDashboardSnapshotJob` API call. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the snapshot job. The job ARN is generated when you start a new job with a `StartDashboardSnapshotJob` API call. |
| `JobStatus` | [SnapshotJobStatus](shapes-7.md#snapshotjobstatus) | body |  | Indicates the status of a job. The status updates as the job executes. This shows one of the following values.<br>- `COMPLETED` - The job was completed successfully.<br>- `FAILED` - The job failed to execute.<br>- `QUEUED` - The job is queued and hasn't started yet.<br>- `RUNNING` - The job is still running. |
| `CreatedTime` | timestamp | body |  | The time that the snapshot job was created. |
| `LastUpdatedTime` | timestamp | body |  | The time that the snapshot job status was last updated. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services request ID for this operation. |
| `Status` | integer | body | model default `0` | The HTTP status of the request |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeDashboardSnapshotJobResult`

- Describes the result of an existing snapshot job that has finished running.<br>A finished snapshot job will return a `COMPLETED` or `FAILED` status when you poll the job with a `DescribeDashboardSnapshotJob` API call.<br>If the job has not finished running, this operation returns a message that says `Dashboard Snapshot Job with id <SnapshotjobId> has not reached a terminal state.`.<br>Registered user support<br>This API can be called as before to get the result of a job started by the same Quick Sight user. The result for the user will be returned in `RegisteredUsers` response attribute. The attribute will contain a list with at most one object in it.<br>Possible error scenarios<br>The request fails with an Access Denied error in the following scenarios:<br>- The credentials have expired.<br>- The job was started by a different user.<br>- The registered user doesn't have access to the specified dashboard.<br>The request succeeds but the job fails in the following scenarios:<br>- `DASHBOARD_ACCESS_DENIED` - The registered user lost access to the dashboard.<br>- `CAPABILITY_RESTRICTED` - The registered user is restricted from exporting data in all selected formats.<br>The request succeeds but the response contains an error code in the following scenarios:<br>- `CAPABILITY_RESTRICTED` - The registered user is restricted from exporting data in some selected formats.<br>- `RLS_CHANGED` - Row-level security settings have changed. Re-run the job with current settings.<br>- `CLS_CHANGED` - Column-level security settings have changed. Re-run the job with current settings.<br>- `DATASET_DELETED` - The dataset has been deleted. Verify the dataset exists before re-running the job.
- HTTP: `GET /accounts/{AwsAccountId}/dashboards/{DashboardId}/snapshot-jobs/{SnapshotJobId}/result` (success 200)
- CLI: `aws quicksight describe-dashboard-snapshot-job-result`
- boto3: `describe_dashboard_snapshot_job_result` (client `quicksight`)
- IAM actions: `quicksight:DescribeDashboardSnapshotJobResult`

Request (`DescribeDashboardSnapshotJobResultRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that the dashboard snapshot job is executed in. |
| `DashboardId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the dashboard that you have started a snapshot job for. |
| `SnapshotJobId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the job to be described. The job ID is set when you start a new job with a `StartDashboardSnapshotJob` API call. |

Response (`DescribeDashboardSnapshotJobResultResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the snapshot job. The job ARN is generated when you start a new job with a `StartDashboardSnapshotJob` API call. |
| `JobStatus` | [SnapshotJobStatus](shapes-7.md#snapshotjobstatus) | body |  | Indicates the status of a job after it has reached a terminal state. A finished snapshot job will retuen a `COMPLETED` or `FAILED` status. |
| `CreatedTime` | timestamp | body |  | The time that a snapshot job was created. |
| `LastUpdatedTime` | timestamp | body |  | The time that a snapshot job status was last updated. |
| `Result` | [SnapshotJobResult](shapes-7.md#snapshotjobresult) | body |  | The result of the snapshot job. Jobs that have successfully completed will return the S3Uri where they are located. Jobs that have failedwill return information on the error that caused the job to fail. |
| `ErrorInfo` | [SnapshotJobErrorInfo](shapes-7.md#snapshotjoberrorinfo) | body |  | Displays information for the error that caused a job to fail. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeDashboardsQAConfiguration`

- Describes an existing dashboard QA configuration.
- HTTP: `GET /accounts/{AwsAccountId}/dashboards-qa-configuration` (success 200)
- CLI: `aws quicksight describe-dashboards-qa-configuration`
- boto3: `describe_dashboards_qa_configuration` (client `quicksight`)
- IAM actions: `quicksight:DescribeDashboardsQAConfiguration`

Request (`DescribeDashboardsQAConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the dashboard QA configuration that you want described. |

Response (`DescribeDashboardsQAConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardsQAStatus` | [DashboardsQAStatus](shapes-3.md#dashboardsqastatus) | body |  | The status of dashboards QA configuration that you want described. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeDataSet`

- Describes a dataset.
- HTTP: `GET /accounts/{AwsAccountId}/data-sets/{DataSetId}` (success 200)
- CLI: `aws quicksight describe-data-set`
- boto3: `describe_data_set` (client `quicksight`)
- IAM actions: `quicksight:DescribeDataSet`

Request (`DescribeDataSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID for the dataset that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DescribeDataSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSet` | [DataSet](shapes-10.md#dataset) | body |  | Information on the dataset. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeDataSetPermissions`

- Describes the permissions on a dataset.<br>The permissions resource is `arn:aws:quicksight:region:aws-account-id:dataset/data-set-id`.
- HTTP: `GET /accounts/{AwsAccountId}/data-sets/{DataSetId}/permissions` (success 200)
- CLI: `aws quicksight describe-data-set-permissions`
- boto3: `describe_data_set_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeDataSetPermissions`

Request (`DescribeDataSetPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID for the dataset that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DescribeDataSetPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSetArn` | string | body |  | The Amazon Resource Name (ARN) of the dataset. |
| `DataSetId` | string | body |  | The ID for the dataset that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | A list of resource permissions on the dataset. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeDataSetRefreshProperties`

- Describes the refresh properties of a dataset.
- HTTP: `GET /accounts/{AwsAccountId}/data-sets/{DataSetId}/refresh-properties` (success 200)
- CLI: `aws quicksight describe-data-set-refresh-properties`
- boto3: `describe_data_set_refresh_properties` (client `quicksight`)
- IAM actions: `quicksight:DescribeDataSetRefreshProperties`

Request (`DescribeDataSetRefreshPropertiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID of the dataset. |

Response (`DescribeDataSetRefreshPropertiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `DataSetRefreshProperties` | [DataSetRefreshProperties](shapes-6.md#datasetrefreshproperties) | body |  | The dataset refresh properties. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeDataSource`

- Describes a data source.
- HTTP: `GET /accounts/{AwsAccountId}/data-sources/{DataSourceId}` (success 200)
- CLI: `aws quicksight describe-data-source`
- boto3: `describe_data_source` (client `quicksight`)
- IAM actions: `quicksight:DescribeDataSource`

Request (`DescribeDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSourceId` | string | uri | yes |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DescribeDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [DataSource](shapes-12.md#datasource) | body |  | The information on the data source. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeDataSourcePermissions`

- Describes the resource permissions for a data source.
- HTTP: `GET /accounts/{AwsAccountId}/data-sources/{DataSourceId}/permissions` (success 200)
- CLI: `aws quicksight describe-data-source-permissions`
- boto3: `describe_data_source_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeDataSourcePermissions`

Request (`DescribeDataSourcePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSourceId` | string | uri | yes |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |

Response (`DescribeDataSourcePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSourceArn` | string | body |  | The Amazon Resource Name (ARN) of the data source. |
| `DataSourceId` | string | body |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | A list of resource permissions on the data source. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeDefaultQBusinessApplication`

- Describes a Amazon Q Business application that is linked to an Quick Sight account.
- HTTP: `GET /accounts/{AwsAccountId}/default-qbusiness-application` (success 200)
- CLI: `aws quicksight describe-default-q-business-application`
- boto3: `describe_default_q_business_application` (client `quicksight`)
- IAM actions: `quicksight:DescribeDefaultQBusinessApplication`

Request (`DescribeDefaultQBusinessApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Quick Sight account that is linked to the Amazon Q Business application that you want described. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick Sight namespace that contains the linked Amazon Q Business application. If this field is left blank, the default namespace is used. Currently, the default namespace is the only valid value for this parameter. |

Response (`DescribeDefaultQBusinessApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `ApplicationId` | string | body |  | The ID of the Amazon Q Business application that is linked to the Quick Sight account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeDlpSetting`

- Describes the full configuration of a DLP setting in an Amazon Web Services account.
- HTTP: `GET /accounts/{AwsAccountId}/data-loss-prevention/settings/{DlpSettingId}` (success 200)
- CLI: `aws quicksight describe-dlp-setting`
- boto3: `describe_dlp_setting` (client `quicksight`)
- IAM actions: `quicksight:DescribeDlpSetting`
- Read-only

Request (`DescribeDlpSettingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the DLP setting that you want to describe. |
| `DlpSettingId` | string | uri | yes | length 1..256; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the DLP setting that you want to describe. |

Response (`DescribeDlpSettingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DlpSetting` | [DlpSettingDetails](shapes-6.md#dlpsettingdetails) | body |  | The full configuration of the requested DLP setting, returned as a `DlpSettingDetails` object. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeFlow`

- Returns the full details of a flow for the latest version of the requested publish state.
- HTTP: `GET /accounts/{AwsAccountId}/flows/{FlowId}` (success 200)
- CLI: `aws quicksight describe-flow`
- boto3: `describe_flow` (client `quicksight`)
- IAM actions: `quicksight:DescribeFlow`
- Read-only

Request (`DescribeFlowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the flow that you are describing. |
| `FlowId` | string | uri | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow. |
| `PublishState` | [FlowPublishState](shapes-4.md#flowpublishstate) | query `publish-state` | yes |  | The publish state of the flow version to describe. Valid values are `DRAFT`, `PUBLISHED`, or `PENDING_APPROVAL`. |

Response (`DescribeFlowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Flow` | [FlowDetail](shapes-8.md#flowdetail) | body |  | The full details of the flow. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeFolder`

- Describes a folder.
- HTTP: `GET /accounts/{AwsAccountId}/folders/{FolderId}` (success 200)
- CLI: `aws quicksight describe-folder`
- boto3: `describe_folder` (client `quicksight`)
- IAM actions: `quicksight:DescribeFolder`

Request (`DescribeFolderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder. |
| `FolderId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |

Response (`DescribeFolderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `Folder` | [Folder](shapes-7.md#folder) | body |  | Information about the folder. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeFolderPermissions`

- Describes permissions for a folder.
- HTTP: `GET /accounts/{AwsAccountId}/folders/{FolderId}/permissions` (success 200)
- CLI: `aws quicksight describe-folder-permissions`
- boto3: `describe_folder_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeFolderPermissions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Permissions`, pageSize `MaxResults`

Request (`DescribeFolderPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder. |
| `FolderId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the folder whose permissions you want described. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |
| `NextToken` | string | query `next-token` | no |  | A pagination token for the next set of results. |

Response (`DescribeFolderPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `FolderId` | string | body | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the folder. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | Information about the permissions on the folder. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `NextToken` | string | body |  | The pagination token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeFolderResolvedPermissions`

- Describes the folder resolved permissions. Permissions consists of both folder direct permissions and the inherited permissions from the ancestor folders.
- HTTP: `GET /accounts/{AwsAccountId}/folders/{FolderId}/resolved-permissions` (success 200)
- CLI: `aws quicksight describe-folder-resolved-permissions`
- boto3: `describe_folder_resolved_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeFolderResolvedPermissions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Permissions`, pageSize `MaxResults`

Request (`DescribeFolderResolvedPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the folder. |
| `FolderId` | string | uri | yes | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `Namespace` | string | query `namespace` | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the folder whose permissions you want described. |
| `MaxResults` | integer | query `max-results` | no | range 1..100 | The maximum number of results to be returned per request. |
| `NextToken` | string | query `next-token` | no |  | A pagination token for the next set of results. |

Response (`DescribeFolderResolvedPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `FolderId` | string | body | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the folder. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | Information about the permissions for the folder. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `NextToken` | string | body |  | A pagination token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeGroup`

- Returns an Amazon Quick Sight group's description and Amazon Resource Name (ARN).
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/groups/{GroupName}` (success 200)
- CLI: `aws quicksight describe-group`
- boto3: `describe_group` (client `quicksight`)
- IAM actions: `quicksight:DescribeGroup`

Request (`DescribeGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the group that you want to describe. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace of the group that you want described. |

Response (`DescribeGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Group` | [Group](shapes-4.md#group) | body |  | The name of the group. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeGroupMembership`

- Use the `DescribeGroupMembership` operation to determine if a user is a member of the specified group. If the user exists and is a member of the specified group, an associated `GroupMember` object is returned.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/groups/{GroupName}/members/{MemberName}` (success 200)
- CLI: `aws quicksight describe-group-membership`
- boto3: `describe_group_membership` (client `quicksight`)
- IAM actions: `quicksight:DescribeGroupMembership`

Request (`DescribeGroupMembershipRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MemberName` | string | uri | yes | length 1..256; pattern `^[\u0020-\u00FF]+$` | The user name of the user that you want to search for. |
| `GroupName` | string | uri | yes | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the group that you want to search. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that includes the group you are searching within. |

Response (`DescribeGroupMembershipResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupMember` | [GroupMember](shapes-4.md#groupmember) | body |  |  |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeIAMPolicyAssignment`

- Describes an existing IAM policy assignment, as specified by the assignment name.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/iam-policy-assignments/{AssignmentName}` (success 200)
- CLI: `aws quicksight describe-iam-policy-assignment`
- boto3: `describe_iam_policy_assignment` (client `quicksight`)
- IAM actions: `quicksight:DescribeIAMPolicyAssignment`

Request (`DescribeIAMPolicyAssignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the assignment that you want to describe. |
| `AssignmentName` | string | uri | yes | length 1..; pattern `^(?=^.{2,256}$)(?!.*\s)[0-9a-zA-Z-_.:=+@]*$` | The name of the assignment, also called a rule. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that contains the assignment. |

Response (`DescribeIAMPolicyAssignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IAMPolicyAssignment` | [IAMPolicyAssignment](shapes-4.md#iampolicyassignment) | body |  | Information describing the IAM policy assignment. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidNextTokenException`](shapes-5.md#invalidnexttokenexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeInboundConnector`

- Describes an inbound connector.
- HTTP: `GET /accounts/{AwsAccountId}/inbound-connectors/{InboundConnectorId}` (success 200)
- CLI: `aws quicksight describe-inbound-connector`
- boto3: `describe_inbound_connector` (client `quicksight`)
- IAM actions: `quicksight:DescribeInboundConnector`
- Read-only

Request (`DescribeInboundConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight account. |
| `InboundConnectorId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the inbound connector. |

Response (`DescribeInboundConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | integer | status code |  | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `InboundConnector` | [InboundConnector](shapes-4.md#inboundconnector) | body |  | The inbound connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeIngestion`

- Describes a SPICE ingestion.
- HTTP: `GET /accounts/{AwsAccountId}/data-sets/{DataSetId}/ingestions/{IngestionId}` (success 200)
- CLI: `aws quicksight describe-ingestion`
- boto3: `describe_ingestion` (client `quicksight`)
- IAM actions: `quicksight:DescribeIngestion`

Request (`DescribeIngestionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID of the dataset used in the ingestion. |
| `IngestionId` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | An ID for the ingestion. |

Response (`DescribeIngestionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Ingestion` | [Ingestion](shapes-6.md#ingestion) | body |  | Information about the ingestion. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeIpRestriction`

- Provides a summary and status of IP rules.
- HTTP: `GET /accounts/{AwsAccountId}/ip-restriction` (success 200)
- CLI: `aws quicksight describe-ip-restriction`
- boto3: `describe_ip_restriction` (client `quicksight`)
- IAM actions: `quicksight:DescribeIpRestriction`

Request (`DescribeIpRestrictionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the IP rules. |

Response (`DescribeIpRestrictionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AwsAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the IP rules. |
| `IpRestrictionRuleMap` | map<string, string> | body |  | A map that describes the IP rules with CIDR range and description. |
| `VpcIdRestrictionRuleMap` | map<string, string> | body |  | A map of allowed VPC IDs and their rule descriptions. |
| `VpcEndpointIdRestrictionRuleMap` | map<string, string> | body |  | A map of allowed VPC endpoint IDs and their rule descriptions. |
| `Enabled` | boolean | body |  | A value that specifies whether IP rules are turned on. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeKeyRegistration`

- Describes all customer managed key registrations in a Quick Sight account.
- HTTP: `GET /accounts/{AwsAccountId}/key-registration` (success 200)
- CLI: `aws quicksight describe-key-registration`
- boto3: `describe_key_registration` (client `quicksight`)
- IAM actions: `quicksight:DescribeKeyRegistration`, `quicksight:ListCustomerManagedKeys`

Request (`DescribeKeyRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the customer managed key registration that you want to describe. |
| `DefaultKeyOnly` | boolean | query `default-key-only` | no | model default `false` | Determines whether the request returns the default key only. |

Response (`DescribeKeyRegistrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AwsAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the customer managed key registration specified in the request. |
| `KeyRegistration` | list<[RegisteredCustomerManagedKey](shapes-6.md#registeredcustomermanagedkey)> | body |  | A list of `RegisteredCustomerManagedKey` objects in a Quick Sight account. |
| `QDataKey` | [QDataKey](shapes-6.md#qdatakey) | body |  | A list of `QDataKey` objects in a Quick Sight account. |
| `RequestId` | string | body | pattern `\S` | The Amazon Web Services request ID for this operation. |
| `Status` | integer | body | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeKnowledgeBase`

- Describes a knowledge base.
- HTTP: `GET /v1/accounts/{AwsAccountId}/knowledge-bases/{KnowledgeBaseId}` (success 200)
- CLI: `aws quicksight describe-knowledge-base`
- boto3: `describe_knowledge_base` (client `quicksight`)
- IAM actions: `quicksight:DescribeKnowledgeBase`
- Read-only

Request (`DescribeKnowledgeBaseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |

Response (`DescribeKnowledgeBaseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBase` | [KnowledgeBase](shapes-10.md#knowledgebase) | body |  | The knowledge base. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeKnowledgeBasePermissions`

- Describes the resource permissions for a knowledge base.
- HTTP: `GET /v1/accounts/{AwsAccountId}/knowledge-bases/{KnowledgeBaseId}/permissions` (success 200)
- CLI: `aws quicksight describe-knowledge-base-permissions`
- boto3: `describe_knowledge_base_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeKnowledgeBasePermissions`
- Read-only

Request (`DescribeKnowledgeBasePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |

Response (`DescribeKnowledgeBasePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base. |
| `KnowledgeBaseId` | string | body | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | The resource permissions for the knowledge base. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeKnowledgeBaseRefreshSchedule`

- Describes the refresh schedule for an Amazon Quick Sight knowledge base, including the schedule's frequency, start time, and state.
- HTTP: `GET /v1/accounts/{AwsAccountId}/knowledge-bases/{KnowledgeBaseId}/kb-refresh-schedules/{ScheduleId}` (success 200)
- CLI: `aws quicksight describe-knowledge-base-refresh-schedule`
- boto3: `describe_knowledge_base_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:DescribeKnowledgeBaseRefreshSchedule`
- Read-only

Request (`DescribeKnowledgeBaseRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]*$` | The ID of the Amazon Web Services account that contains the knowledge base. |
| `KnowledgeBaseId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `ScheduleId` | string | uri | yes | length 1..1024; pattern `^[0-9a-zA-Z_=-][0-9a-zA-Z_=.-]*$` | The unique identifier for the refresh schedule. |

Response (`DescribeKnowledgeBaseRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Schedule` | [KnowledgeBaseRefreshScheduleSummary](shapes-7.md#knowledgebaserefreshschedulesummary) | body |  | The refresh schedule for the knowledge base. |
| `KnowledgeBaseArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base that the schedule applies to. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code |  | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-5.md#invalidrequestexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeLimitsProfile`

- Describes the properties of an existing limits profile.
- HTTP: `GET /governance/limits/accounts/{accountId}/profiles/{profileId}` (success 200)
- CLI: `aws quicksight describe-limits-profile`
- boto3: `describe_limits_profile` (client `quicksight`)
- IAM actions: `quicksight:DescribeLimitsProfile`
- Read-only

Request (`DescribeLimitsProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | length 1..128; pattern `^lp-[a-f0-9-]+$` | The unique identifier for the limits profile. |
| `accountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the limits profile. |

Response (`DescribeLimitsProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profile` | [LimitsProfile](shapes-6.md#limitsprofile) | body |  | The details of the requested limits profile, including its name, description, resource limits, and metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeNamespace`

- Describes the current namespace.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}` (success 200)
- CLI: `aws quicksight describe-namespace`
- boto3: `describe_namespace` (client `quicksight`)
- IAM actions: `quicksight:DescribeNamespace`

Request (`DescribeNamespaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that contains the Quick Sight namespace that you want to describe. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that you want to describe. |

Response (`DescribeNamespaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | [NamespaceInfoV2](shapes-5.md#namespaceinfov2) | body |  | The information about the namespace that you're describing. The response includes the namespace ARN, name, Amazon Web Services Region, creation status, and identity store. `DescribeNamespace` also works for namespaces that are in the process of being created. For incomplete namespaces, this API operation lists the namespace error types and messages associated with the creation process. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeOAuthClientApplication`

- Describes an OAuthClientApplication.
- HTTP: `GET /accounts/{AwsAccountId}/oauth-client-applications/{OAuthClientApplicationId}` (success 200)
- CLI: `aws quicksight describe-o-auth-client-application`
- boto3: `describe_o_auth_client_application` (client `quicksight`)
- IAM actions: `quicksight:DescribeOAuthClientApplication`

Request (`DescribeOAuthClientApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `OAuthClientApplicationId` | string | uri | yes | length 1..256; pattern `^[^/][^\p{Cc}]*$` | The ID of the OAuthClientApplication that you want to describe. |

Response (`DescribeOAuthClientApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OAuthClientApplication` | [OAuthClientApplication](shapes-12.md#oauthclientapplication) | body |  | The information about the OAuthClientApplication. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeQPersonalizationConfiguration`

- Describes a personalization configuration.
- HTTP: `GET /accounts/{AwsAccountId}/q-personalization-configuration` (success 200)
- CLI: `aws quicksight describe-q-personalization-configuration`
- boto3: `describe_q_personalization_configuration` (client `quicksight`)
- IAM actions: `quicksight:DescribeQPersonalizationConfiguration`

Request (`DescribeQPersonalizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the personalization configuration that the user wants described. |

Response (`DescribeQPersonalizationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PersonalizationMode` | [PersonalizationMode](shapes-6.md#personalizationmode) | body |  | A value that indicates whether personalization is enabled or not. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeQuickSightQSearchConfiguration`

- Describes the state of a Quick Sight Q Search configuration.
- HTTP: `GET /accounts/{AwsAccountId}/quicksight-q-search-configuration` (success 200)
- CLI: `aws quicksight describe-quick-sight-q-search-configuration`
- boto3: `describe_quick_sight_q_search_configuration` (client `quicksight`)
- IAM actions: `quicksight:DescribeQuickSightQSearchConfiguration`

Request (`DescribeQuickSightQSearchConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick Sight Q Search configuration that the user wants described. |

Response (`DescribeQuickSightQSearchConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QSearchStatus` | [QSearchStatus](shapes-6.md#qsearchstatus) | body |  | The status of Quick Sight Q Search configuration. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeRefreshSchedule`

- Provides a summary of a refresh schedule.
- HTTP: `GET /accounts/{AwsAccountId}/data-sets/{DataSetId}/refresh-schedules/{ScheduleId}` (success 200)
- CLI: `aws quicksight describe-refresh-schedule`
- boto3: `describe_refresh_schedule` (client `quicksight`)
- IAM actions: `quicksight:DescribeRefreshSchedule`

Request (`DescribeRefreshScheduleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `DataSetId` | string | uri | yes |  | The ID of the dataset. |
| `ScheduleId` | string | uri | yes |  | The ID of the refresh schedule. |

Response (`DescribeRefreshScheduleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RefreshSchedule` | [RefreshSchedule](shapes-7.md#refreshschedule) | body |  | The refresh schedule. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Arn` | string | body |  | The Amazon Resource Name (ARN) for the refresh schedule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`LimitExceededException`](shapes-5.md#limitexceededexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeResourcePermissions`

- Describes the service role configuration for your Amazon Quick Sight account.<br>Call this operation in the Amazon Web Services Region where your Amazon Quick Sight account is registered (the home Region).
- HTTP: `GET /accounts/{AwsAccountId}/account-resource-permissions` (success 200)
- CLI: `aws quicksight describe-resource-permissions`
- boto3: `describe_resource_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeResourcePermissions`

Request (`DescribeResourcePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account whose service role configuration you want to describe. |

Response (`DescribeResourcePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RoleType` | [ServiceRoleType](shapes-7.md#serviceroletype) | body |  | The type of service role that Amazon Quick Sight uses for your account. |
| `CustomerManagedRoleArn` | string | body |  | The ARN of the customer-managed role that Amazon Quick Sight uses for your account. Amazon Quick Sight returns this value only when `RoleType` is `CUSTOMER_MANAGED`. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeRoleCustomPermission`

- Describes all custom permissions that are mapped to a role.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/roles/{Role}/custom-permission` (success 200)
- CLI: `aws quicksight describe-role-custom-permission`
- boto3: `describe_role_custom_permission` (client `quicksight`)
- IAM actions: `quicksight:DescribeRoleCustomPermission`

Request (`DescribeRoleCustomPermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Role` | [Role](shapes-6.md#role) | uri | yes |  | The name of the role whose permissions you want described. |
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID for the Amazon Web Services account that you want to create a group in. The Amazon Web Services account ID that you provide must be the same Amazon Web Services account that contains your Amazon Quick Sight account. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace that contains the role. |

Response (`DescribeRoleCustomPermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomPermissionsName` | string | body | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The name of the custom permission that is described. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | body | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeSelfUpgradeConfiguration`

- Describes the self-upgrade configuration for a Quick account.
- HTTP: `GET /accounts/{AwsAccountId}/namespaces/{Namespace}/self-upgrade-configuration` (success 200)
- CLI: `aws quicksight describe-self-upgrade-configuration`
- boto3: `describe_self_upgrade_configuration` (client `quicksight`)
- IAM actions: `quicksight:DescribeSelfUpgradeConfiguration`

Request (`DescribeSelfUpgradeConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the Quick self-upgrade configuration. |
| `Namespace` | string | uri | yes | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The Quick namespace that you want to describe the Quick self-upgrade configuration for. |

Response (`DescribeSelfUpgradeConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SelfUpgradeConfiguration` | [SelfUpgradeConfiguration](shapes-7.md#selfupgradeconfiguration) | body |  | The self-upgrade configuration for the Quick account. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterException`](shapes-5.md#invalidparameterexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`PreconditionNotMetException`](shapes-6.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-6.md#resourceunavailableexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeSpace`

- Describes an Amazon QuickSight space.
- HTTP: `GET /v1/accounts/{AwsAccountId}/spaces/{SpaceId}` (success 200)
- CLI: `aws quicksight describe-space`
- boto3: `describe_space` (client `quicksight`)
- IAM actions: `quicksight:DescribeSpace`
- Read-only

Request (`DescribeSpaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the space. |
| `SpaceId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space that you want to describe. |
| `MaxContributors` | integer | query `maxContributors` | no | range 1..100 | The maximum number of contributors to include in the response. |

Response (`DescribeSpaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | body | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `Space` | [SpaceDetails](shapes-8.md#spacedetails) | body |  | The details of the space. |
| `Contributors` | list<[SpaceContributor](shapes-7.md#spacecontributor)> | body |  | A list of contributors to the space. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeSpacePermissions`

- Describes the permissions for an Amazon QuickSight space.
- HTTP: `GET /v1/accounts/{AwsAccountId}/spaces/{SpaceId}/permissions` (success 200)
- CLI: `aws quicksight describe-space-permissions`
- boto3: `describe_space_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeSpacePermissions`
- Read-only

Request (`DescribeSpacePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the space. |
| `SpaceId` | string | uri | yes | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space that you want to describe permissions for. |

Response (`DescribeSpacePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | body | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | body | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 1..64 | A list of resource permissions for the space. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception)

### `DescribeTemplate`

- Describes a template's metadata.
- HTTP: `GET /accounts/{AwsAccountId}/templates/{TemplateId}` (success 200)
- CLI: `aws quicksight describe-template`
- boto3: `describe_template` (client `quicksight`)
- IAM actions: `quicksight:DescribeTemplate`

Request (`DescribeTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the template that you're describing. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |
| `VersionNumber` | long | query `version-number` | no | range 1.. | (Optional) The number for the version to describe. If a `VersionNumber` parameter value isn't provided, the latest version of the template is described. |
| `AliasName` | string | query `alias-name` | no | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The alias of the template that you want to describe. If you name a specific alias, you describe the version that the alias points to. You can specify the latest version of the template by providing the keyword `$LATEST` in the `AliasName` parameter. The keyword `$PUBLISHED` doesn't apply to templates. |

Response (`DescribeTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Template` | [Template](shapes-13.md#template) | body |  | The template structure for the object you want to describe. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeTemplateAlias`

- Describes the template alias for a template.
- HTTP: `GET /accounts/{AwsAccountId}/templates/{TemplateId}/aliases/{AliasName}` (success 200)
- CLI: `aws quicksight describe-template-alias`
- boto3: `describe_template_alias` (client `quicksight`)
- IAM actions: `quicksight:DescribeTemplateAlias`

Request (`DescribeTemplateAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the template alias that you're describing. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |
| `AliasName` | string | uri | yes | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The name of the template alias that you want to describe. If you name a specific alias, you describe the version that the alias points to. You can specify the latest version of the template by providing the keyword `$LATEST` in the `AliasName` parameter. The keyword `$PUBLISHED` doesn't apply to templates. |

Response (`DescribeTemplateAliasResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateAlias` | [TemplateAlias](shapes-8.md#templatealias) | body |  | Information about the template alias. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`InternalFailureException`](shapes-5.md#internalfailureexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeTemplateDefinition`

- Provides a detailed description of the definition of a template.<br>Note:<br>If you do not need to know details about the content of a template, for instance if you are trying to check the status of a recently created or updated template, use the [`DescribeTemplate`](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_DescribeTemplate.html) instead.
- HTTP: `GET /accounts/{AwsAccountId}/templates/{TemplateId}/definition` (success 200)
- CLI: `aws quicksight describe-template-definition`
- boto3: `describe_template_definition` (client `quicksight`)
- IAM actions: `quicksight:DescribeTemplate`

Request (`DescribeTemplateDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the template. You must be using the Amazon Web Services account that the template is in. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the template that you're describing. |
| `VersionNumber` | long | query `version-number` | no | range 1.. | The version number of the template. |
| `AliasName` | string | query `alias-name` | no | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The alias of the template that you want to describe. If you name a specific alias, you describe the version that the alias points to. You can specify the latest version of the template by providing the keyword `$LATEST` in the `AliasName` parameter. The keyword `$PUBLISHED` doesn't apply to templates. |

Response (`DescribeTemplateDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..2048 | The descriptive name of the template. |
| `TemplateId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID of the template described. |
| `Errors` | list<[TemplateError](shapes-8.md#templateerror)> | body | length 1.. | Errors associated with the template version. |
| `ResourceStatus` | [ResourceStatus](shapes-6.md#resourcestatus) | body |  | Status associated with the template.<br>- `CREATION_IN_PROGRESS`<br>- `CREATION_SUCCESSFUL`<br>- `CREATION_FAILED`<br>- `UPDATE_IN_PROGRESS`<br>- `UPDATE_SUCCESSFUL`<br>- `UPDATE_FAILED`<br>- `DELETED` |
| `ThemeArn` | string | body |  | The ARN of the theme of the template. |
| `Definition` | [TemplateVersionDefinition](shapes-13.md#templateversiondefinition) | body |  | The definition of the template.<br>A definition is the data model of all features in a Dashboard, Template, or Analysis. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceExistsException`](shapes-6.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

### `DescribeTemplatePermissions`

- Describes read and write permissions on a template.
- HTTP: `GET /accounts/{AwsAccountId}/templates/{TemplateId}/permissions` (success 200)
- CLI: `aws quicksight describe-template-permissions`
- boto3: `describe_template_permissions` (client `quicksight`)
- IAM actions: `quicksight:DescribeTemplatePermissions`

Request (`DescribeTemplatePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AwsAccountId` | string | uri | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the template that you're describing. |
| `TemplateId` | string | uri | yes | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |

Response (`DescribeTemplatePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateId` | string | body | length 1..512; pattern `^[\w\-]+$` | The ID for the template. |
| `TemplateArn` | string | body |  | The Amazon Resource Name (ARN) of the template. |
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | body | length 0..100 | A list of resource permissions to be set on the template. |
| `RequestId` | string | body |  | The Amazon Web Services request ID for this operation. |
| `Status` | integer | status code | model default `0` | The HTTP status of the request. |

Errors: [`ConflictException`](shapes-2.md#conflictexception), [`InternalFailureException`](shapes-5.md#internalfailureexception), [`InvalidParameterValueException`](shapes-5.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-6.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`UnsupportedUserEditionException`](shapes-9.md#unsupportedusereditionexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `DescribeResourcePermissions`: `quicksight:DescribeResourcePermissions` (linked to https://docs.aws.amazon.com/quicksight/latest/APIReference/API_DescribeResourcePermissions.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/quicksight/2018-04-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/quicksight/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
