---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 1/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L1834-L1840 (shape `AllSheetsFilterScopeConfiguration`, lines 1834-1840 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#AllSheetsFilterScopeConfiguration": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>An empty object that represents that the <code>AllSheets</code> option is the chosen value for the <code>FilterScopeConfiguration</code> parameter. This structure applies the filter to all visuals on all sheets of an Analysis, Dashboard, or Template.</p>\n         <p>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.</p>"
      }
    },
```

## Options / Props

### APIKeyConnectionMetadata

- Kind: structure
- Configuration for API key-based authentication to external services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseEndpoint` | string | yes | length 1..8192; pattern `^https://` | The base URL endpoint for the external service. |
| `ApiKey` | string | yes | sensitive | The API key used for authentication. |
| `Email` | string | no | pattern `^[\w.%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$`; sensitive | The email address associated with the API key, if required. |

### AccessControlApplicationAuthenticationType

- Kind: enum
- The authentication protocol that the access control application uses. Valid values are `OIDC`.

| Value | Description |
|---|---|
| `OIDC` |  |

### AccessControlApplicationStatus

- Kind: enum
- The status of an access control application. Valid values are `ENABLED` and `DISABLED`.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AccessControlConfiguration

- Kind: structure
- The access control settings for a knowledge base. Use this structure to enable or disable document-level access control lists (ACLs) that filter query results based on the permissions from the source data connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isACLEnabled` | boolean | no |  | Specifies whether ACLs are enabled for the knowledge base.<br>This setting works together with the data source connector's ACL crawling. To enforce document-level access control end to end, set `isACLEnabled` to `true` and enable ACL crawling on the connector. For example, for an Amazon S3 data source, set `accessControlConfiguration.crawlAcl` to `true` in the connector template. For more information, see `KbTemplateConfiguration`. Enabling only one of the two settings does not produce a fully ACL-enforced knowledge base. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 401)
- You don't have access to this item. The provided credentials couldn't be validated. You might not be authorized to carry out the request. Make sure that your account is authorized to use the Amazon Quick Sight service, that your policies have the correct permissions, and that you are using the correct credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### AccountCustomization

- Kind: structure
- The Quick Sight customizations associated with your Amazon Web Services account or a Quick Sight namespace in a specific Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultTheme` | string | no |  | The default theme for this Quick Sight subscription. |
| `DefaultEmailCustomizationTemplate` | string | no |  | The default email customization template. |

### ActionConnectorError

- Kind: structure
- Contains error information for an action connector that is in an error state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The error message describing what went wrong with the action connector. |
| `Type` | [ActionConnectorErrorType](shapes-1.md#actionconnectorerrortype) | no |  | The type or category of the error. |

### ActionConnectorErrorType

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_FAILURE` |  |

### ActionConnectorSearchFilterNameEnum

- Kind: enum

| Value | Description |
|---|---|
| `ACTION_CONNECTOR_NAME` |  |
| `ACTION_CONNECTOR_TYPE` |  |
| `QUICKSIGHT_OWNER` |  |
| `QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |

### ActionConnectorType

- Kind: enum

| Value | Description |
|---|---|
| `GENERIC_HTTP` |  |
| `SERVICENOW_NOW_PLATFORM` |  |
| `SALESFORCE_CRM` |  |
| `MICROSOFT_OUTLOOK` |  |
| `PAGERDUTY_ADVANCE` |  |
| `JIRA_CLOUD` |  |
| `ATLASSIAN_CONFLUENCE` |  |
| `AMAZON_S3` |  |
| `AMAZON_BEDROCK_AGENT_RUNTIME` |  |
| `AMAZON_BEDROCK_RUNTIME` |  |
| `AMAZON_BEDROCK_DATA_AUTOMATION_RUNTIME` |  |
| `AMAZON_TEXTRACT` |  |
| `AMAZON_COMPREHEND` |  |
| `AMAZON_COMPREHEND_MEDICAL` |  |
| `MICROSOFT_ONEDRIVE` |  |
| `MICROSOFT_SHAREPOINT` |  |
| `MICROSOFT_TEAMS` |  |
| `SAP_BUSINESSPARTNER` |  |
| `SAP_PRODUCTMASTERDATA` |  |
| `SAP_PHYSICALINVENTORY` |  |
| `SAP_BILLOFMATERIALS` |  |
| `SAP_MATERIALSTOCK` |  |
| `ZENDESK_SUITE` |  |
| `SMARTSHEET` |  |
| `SLACK` |  |
| `ASANA` |  |
| `BAMBOO_HR` |  |

### ActiveIAMPolicyAssignment

- Kind: structure
- The active Identity and Access Management (IAM) policy assignment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssignmentName` | string | no | length 1..; pattern `^(?=^.{2,256}$)(?!.*\s)[0-9a-zA-Z-_.:=+@]*$` | A name for the IAM policy assignment. |
| `PolicyArn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |

### AdditionalNotes

- Kind: structure
- Additional notes that provide supplementary context for a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no | length 0..2000; sensitive | The additional notes text. |

### AgentLifecycle

- Kind: enum

| Value | Description |
|---|---|
| `PREVIEW` |  |
| `PUBLISHED` |  |

### AgentOwnershipFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `AGENT_NAME` |  |

### AgentStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `UPDATING` |  |
| `FAILED` |  |
| `CREATING` |  |

### AgentSummary

- Kind: structure
- A summary of an agent, including its identifier, name, and metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the agent. |
| `AgentId` | string | yes | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | The unique identifier for the agent. |
| `Name` | string | yes | length 1..50; pattern `^(?!\s*$).+$` | The name of the agent. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description of the agent. |
| `CreatedAt` | timestamp | yes |  | The date and time that the agent was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the agent was last updated. |
| `IconId` | string | no | length 1..200 | The icon identifier for the agent. |

### AggType

- Kind: enum

| Value | Description |
|---|---|
| `SUM` |  |
| `MIN` |  |
| `MAX` |  |
| `COUNT` |  |
| `AVERAGE` |  |
| `DISTINCT_COUNT` |  |
| `STDEV` |  |
| `STDEVP` |  |
| `VAR` |  |
| `VARP` |  |
| `PERCENTILE` |  |
| `MEDIAN` |  |
| `PTD_SUM` |  |
| `PTD_MIN` |  |
| `PTD_MAX` |  |
| `PTD_COUNT` |  |
| `PTD_DISTINCT_COUNT` |  |
| `PTD_AVERAGE` |  |
| `COLUMN` |  |
| `CUSTOM` |  |

### AllSheetsFilterScopeConfiguration

- Kind: structure
- An empty object that represents that the `AllSheets` option is the chosen value for the `FilterScopeConfiguration` parameter. This structure applies the filter to all visuals on all sheets of an Analysis, Dashboard, or Template.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

(no members)

### AmazonElasticsearchParameters

- Kind: structure
- The parameters for OpenSearch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes | length 1..64 | The OpenSearch domain. |

### AmazonOpenSearchParameters

- Kind: structure
- The parameters for OpenSearch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes | length 1..64 | The OpenSearch domain. |

### AnalysisErrorType

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_DENIED` |  |
| `SOURCE_NOT_FOUND` |  |
| `DATA_SET_NOT_FOUND` |  |
| `INTERNAL_FAILURE` |  |
| `PARAMETER_VALUE_INCOMPATIBLE` |  |
| `PARAMETER_TYPE_INVALID` |  |
| `PARAMETER_NOT_FOUND` |  |
| `COLUMN_TYPE_MISMATCH` |  |
| `COLUMN_GEOGRAPHIC_ROLE_MISMATCH` |  |
| `COLUMN_REPLACEMENT_MISSING` |  |

### AnalysisFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `QUICKSIGHT_USER` |  |
| `QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `ANALYSIS_NAME` |  |

### AnchorDateConfiguration

- Kind: structure
- The date configuration of the filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnchorOption` | [AnchorOption](shapes-1.md#anchoroption) | no |  | The options for the date configuration. Choose one of the options below:<br>- `NOW` |
| `ParameterName` | string | no | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the parameter that is used for the anchor date configuration. |

### AnchorOption

- Kind: enum

| Value | Description |
|---|---|
| `NOW` |  |

### AnchorType

- Kind: enum

| Value | Description |
|---|---|
| `TODAY` |  |

### AnonymousUserDashboardEmbeddingConfigurationDisabledFeature

- Kind: enum

| Value | Description |
|---|---|
| `SHARED_VIEW` |  |

### AnonymousUserDashboardEmbeddingConfigurationEnabledFeature

- Kind: enum

| Value | Description |
|---|---|
| `SHARED_VIEW` |  |

### AnonymousUserGenerativeQnAEmbeddingConfiguration

- Kind: structure
- The settings that you want to use for the Generative Q&A experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialTopicId` | string | yes | length 1..2048; pattern `^[\w\-]+$` | The Quick Sight Q topic ID of the new reader experience topic that you want the anonymous user to see first. This ID is included in the output URL. When the URL in response is accessed, Quick Sight renders the Generative Q&A experience with this new reader experience topic pre selected.<br>The Amazon Resource Name (ARN) of this Q new reader experience topic must be included in the `AuthorizedResourceArns` parameter. Otherwise, the request fails with an `InvalidParameterValueException` error. |

### AnonymousUserQSearchBarEmbeddingConfiguration

- Kind: structure
- The settings that you want to use with the Q search bar.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialTopicId` | string | yes | length 1..2048; pattern `^[\w\-]+$` | The Quick Sight Q topic ID of the legacy topic that you want the anonymous user to see first. This ID is included in the output URL. When the URL in response is accessed, Quick Sight renders the Q search bar with this legacy topic pre-selected.<br>The Amazon Resource Name (ARN) of this Q legacy topic must be included in the `AuthorizedResourceArns` parameter. Otherwise, the request fails with an `InvalidParameterValueException` error. |

### AppSummary

- Kind: structure
- A summary of an app, including its identifier, name, and metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the app. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the app. |
| `Name` | string | no | length 1..255; pattern `^[\S\s]+$` | The display name of the app. |
| `CreatedTime` | timestamp | no |  | The time that the app was created. |
| `LastUpdatedTime` | timestamp | no |  | The time that the app was last updated. |
| `Visibility` | [AppVisibility](shapes-1.md#appvisibility) | no |  | The sharing status of the app: `PUBLIC` if the app is shared publicly, or `PRIVATE` if it is private. |

### AppVisibility

- Kind: enum
- The visibility of an app. Valid values are:<br>- `PRIVATE` – The app is reachable only by authorized Amazon QuickSight principals.<br>- `PUBLIC` – The published app is reachable by anyone on the internet without signing in.

| Value | Description |
|---|---|
| `PRIVATE` |  |
| `PUBLIC` |  |

### AppendedColumn

- Kind: structure
- Represents a column that will be included in the result of an append operation, combining data from multiple sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | yes | length 1..128 | The name of the column to include in the appended result. |
| `NewColumnId` | string | yes | length 1..256 | A unique identifier for the column in the appended result. |

### ApplicableTo

- Kind: structure
- The scoping configuration that determines which principals an approval policy applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ApplicableToType](shapes-1.md#applicabletotype) | yes |  | The type of scoping that determines which principals the approval policy applies to. Valid values are defined as follows:<br>- `GROUP`: The policy applies only to principals in the groups specified by `GroupArns`. When you use `GROUP`, you must also provide a value for `GroupArns`. |
| `GroupArns` | list<string> | no | length 1.. | The list of group ARNs that the policy applies to. Required when type is GROUP. |

### ApplicableToType

- Kind: enum

| Value | Description |
|---|---|
| `GROUP` |  |

### ArcAxisConfiguration

- Kind: structure
- The arc axis configuration of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Range` | [ArcAxisDisplayRange](shapes-1.md#arcaxisdisplayrange) | no |  | The arc axis range of a `GaugeChartVisual`. |
| `ReserveRange` | integer | no | model default `0` | The reserved range of the arc axis. |

### ArcAxisDisplayRange

- Kind: structure
- The arc axis range of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | double | no |  | The minimum value of the arc axis range. |
| `Max` | double | no |  | The maximum value of the arc axis range. |

### ArcConfiguration

- Kind: structure
- The arc configuration of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArcAngle` | double | no |  | The option that determines the arc angle of a `GaugeChartVisual`. |
| `ArcThickness` | [ArcThicknessOptions](shapes-1.md#arcthicknessoptions) | no |  | The options that determine the arc thickness of a `GaugeChartVisual`. |

### ArcOptions

- Kind: structure
- The options that determine the arc thickness of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArcThickness` | [ArcThickness](shapes-1.md#arcthickness) | no |  | The arc thickness of a `GaugeChartVisual`. |

### ArcThickness

- Kind: enum

| Value | Description |
|---|---|
| `SMALL` |  |
| `MEDIUM` |  |
| `LARGE` |  |
| `WHOLE` |  |

### ArcThicknessOptions

- Kind: enum

| Value | Description |
|---|---|
| `SMALL` |  |
| `MEDIUM` |  |
| `LARGE` |  |

### AssetBundleCloudFormationOverridePropertyConfiguration

- Kind: structure
- An optional collection of CloudFormation property configurations that control how the export job is generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdOverrideConfiguration` | [AssetBundleExportJobResourceIdOverrideConfiguration](shapes-1.md#assetbundleexportjobresourceidoverrideconfiguration) | no |  | An optional list of structures that control how resource IDs are parameterized in the returned CloudFormation template. |
| `VPCConnections` | list<[AssetBundleExportJobVPCConnectionOverrideProperties](shapes-1.md#assetbundleexportjobvpcconnectionoverrideproperties)> | no | length 1..50 | An optional list of structures that control how `VPCConnection` resources are parameterized in the returned CloudFormation template. |
| `RefreshSchedules` | list<[AssetBundleExportJobRefreshScheduleOverrideProperties](shapes-1.md#assetbundleexportjobrefreshscheduleoverrideproperties)> | no | length 1..50 | An optional list of structures that control how `RefreshSchedule` resources are parameterized in the returned CloudFormation template. |
| `DataSources` | list<[AssetBundleExportJobDataSourceOverrideProperties](shapes-1.md#assetbundleexportjobdatasourceoverrideproperties)> | no | length 1..50 | An optional list of structures that control how `DataSource` resources are parameterized in the returned CloudFormation template. |
| `DataSets` | list<[AssetBundleExportJobDataSetOverrideProperties](shapes-1.md#assetbundleexportjobdatasetoverrideproperties)> | no | length 1..50 | An optional list of structures that control how `DataSet` resources are parameterized in the returned CloudFormation template. |
| `Themes` | list<[AssetBundleExportJobThemeOverrideProperties](shapes-1.md#assetbundleexportjobthemeoverrideproperties)> | no | length 1..50 | An optional list of structures that control how `Theme` resources are parameterized in the returned CloudFormation template. |
| `Analyses` | list<[AssetBundleExportJobAnalysisOverrideProperties](shapes-1.md#assetbundleexportjobanalysisoverrideproperties)> | no | length 1..50 | An optional list of structures that control how `Analysis` resources are parameterized in the returned CloudFormation template. |
| `Dashboards` | list<[AssetBundleExportJobDashboardOverrideProperties](shapes-1.md#assetbundleexportjobdashboardoverrideproperties)> | no | length 1..50 | An optional list of structures that control how `Dashboard` resources are parameterized in the returned CloudFormation template. |
| `Folders` | list<[AssetBundleExportJobFolderOverrideProperties](shapes-1.md#assetbundleexportjobfolderoverrideproperties)> | no | length 1..50 | An optional list of structures that controls how `Folder` resources are parameterized in the returned CloudFormation template. |
| `TopicsV2` | list<[AssetBundleExportJobTopicV2OverrideProperties](shapes-1.md#assetbundleexportjobtopicv2overrideproperties)> | no | length 1..50 | An optional list of structures that controls how `Topic` resources are parameterized in the returned CloudFormation template. |

### AssetBundleExportFormat

- Kind: enum

| Value | Description |
|---|---|
| `CLOUDFORMATION_JSON` |  |
| `QUICKSIGHT_JSON` |  |

### AssetBundleExportJobAnalysisOverrideProperties

- Kind: structure
- Controls how a specific `Analysis` resource is parameterized in the returned CloudFormation template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN of the specific `Analysis` resource whose override properties are configured in this structure. |
| `Properties` | list<[AssetBundleExportJobAnalysisPropertyToOverride](shapes-1.md#assetbundleexportjobanalysispropertytooverride)> | yes | length 1..10 | A list of `Analysis` resource properties to generate variables for in the returned CloudFormation template. |

### AssetBundleExportJobAnalysisPropertyToOverride

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |

### AssetBundleExportJobDashboardOverrideProperties

- Kind: structure
- Controls how a specific `Dashboard` resource is parameterized in the returned CloudFormation template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN of the specific `Dashboard` resource whose override properties are configured in this structure. |
| `Properties` | list<[AssetBundleExportJobDashboardPropertyToOverride](shapes-1.md#assetbundleexportjobdashboardpropertytooverride)> | yes | length 1..10 | A list of `Dashboard` resource properties to generate variables for in the returned CloudFormation template. |

### AssetBundleExportJobDashboardPropertyToOverride

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |

### AssetBundleExportJobDataSetOverrideProperties

- Kind: structure
- Controls how a specific `DataSet` resource is parameterized in the returned CloudFormation template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN of the specific `DataSet` resource whose override properties are configured in this structure. |
| `Properties` | list<[AssetBundleExportJobDataSetPropertyToOverride](shapes-1.md#assetbundleexportjobdatasetpropertytooverride)> | yes | length 1..10 | A list of `DataSet` resource properties to generate variables for in the returned CloudFormation template. |

### AssetBundleExportJobDataSetPropertyToOverride

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `RefreshFailureEmailAlertStatus` |  |

### AssetBundleExportJobDataSourceOverrideProperties

- Kind: structure
- Controls how a specific `DataSource` resource is parameterized in the returned CloudFormation template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN of the specific `DataSource` resource whose override properties are configured in this structure. |
| `Properties` | list<[AssetBundleExportJobDataSourcePropertyToOverride](shapes-1.md#assetbundleexportjobdatasourcepropertytooverride)> | yes | length 1..10 | A list of `DataSource` resource properties to generate variables for in the returned CloudFormation template. |

### AssetBundleExportJobDataSourcePropertyToOverride

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `DisableSsl` |  |
| `SecretArn` |  |
| `Username` |  |
| `Password` |  |
| `Domain` |  |
| `WorkGroup` |  |
| `Host` |  |
| `Port` |  |
| `Database` |  |
| `DataSetName` |  |
| `Catalog` |  |
| `InstanceId` |  |
| `ClusterId` |  |
| `ManifestFileLocation` |  |
| `Warehouse` |  |
| `RoleArn` |  |
| `ProductType` |  |

### AssetBundleExportJobError

- Kind: structure
- Describes an error that occurred during an Asset Bundle export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The ARN of the resource whose processing caused an error. |
| `Type` | string | no | pattern `\S` | The specific error type of the error that occurred. |
| `Message` | string | no | pattern `\S` | A description of the error. |

### AssetBundleExportJobFolderOverrideProperties

- Kind: structure
- Controls how a specific `Folder` resource is parameterized in the returned CloudFormation template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN of the specific `Folder` resource whose override properties are configured in this structure. |
| `Properties` | list<[AssetBundleExportJobFolderPropertyToOverride](shapes-1.md#assetbundleexportjobfolderpropertytooverride)> | yes | length 1..10 | A list of `Folder` resource properties to generate variables for in the returned CloudFormation template. |

### AssetBundleExportJobFolderPropertyToOverride

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `ParentFolderArn` |  |

### AssetBundleExportJobRefreshScheduleOverrideProperties

- Kind: structure
- Controls how a specific `RefreshSchedule` resource is parameterized in the returned CloudFormation template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN of the specific `RefreshSchedule` resource whose override properties are configured in this structure. |
| `Properties` | list<[AssetBundleExportJobRefreshSchedulePropertyToOverride](shapes-1.md#assetbundleexportjobrefreshschedulepropertytooverride)> | yes | length 1..10 | A list of `RefreshSchedule` resource properties to generate variables for in the returned CloudFormation template. |

### AssetBundleExportJobRefreshSchedulePropertyToOverride

- Kind: enum

| Value | Description |
|---|---|
| `StartAfterDateTime` |  |

### AssetBundleExportJobResourceIdOverrideConfiguration

- Kind: structure
- An optional structure that configures resource ID overrides for the export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrefixForAllResources` | boolean | no | model default `false` | An option to request a CloudFormation variable for a prefix to be prepended to each resource's ID before import. The prefix is only added to the asset IDs and does not change the name of the asset. |

### AssetBundleExportJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED_FOR_IMMEDIATE_EXECUTION` |  |
| `IN_PROGRESS` |  |
| `SUCCESSFUL` |  |
| `FAILED` |  |

### AssetBundleExportJobSummary

- Kind: structure
- A summary of the export job that includes details of the job's configuration and its current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobStatus` | [AssetBundleExportJobStatus](shapes-1.md#assetbundleexportjobstatus) | no |  | The current status of the export job. |
| `Arn` | string | no |  | The ARN of the export job. |
| `CreatedTime` | timestamp | no |  | The time that the export job was created. |
| `AssetBundleExportJobId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the export job. |
| `IncludeAllDependencies` | boolean | no | model default `false` | The flag that determines the inclusion of resource dependencies in the returned asset bundle. |
| `ExportFormat` | [AssetBundleExportFormat](shapes-1.md#assetbundleexportformat) | no |  | The format for the export job. |
| `IncludePermissions` | boolean | no | model default `false` | The flag that determines the inclusion of permissions associated with each resource ARN. |
| `IncludeTags` | boolean | no | model default `false` | The flag that determines the inclusion of tags associated with each resource ARN. |

### AssetBundleExportJobThemeOverrideProperties

- Kind: structure
- Controls how a specific `Theme` resource is parameterized in the returned CloudFormation template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN of the specific `Theme` resource whose override properties are configured in this structure. |
| `Properties` | list<[AssetBundleExportJobThemePropertyToOverride](shapes-1.md#assetbundleexportjobthemepropertytooverride)> | yes | length 1..10 | A list of `Theme` resource properties to generate variables for in the returned CloudFormation template. |

### AssetBundleExportJobThemePropertyToOverride

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |

### AssetBundleExportJobTopicV2OverrideProperties

- Kind: structure
- Controls how a specific `Topic` resource is parameterized in the returned CloudFormation template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN of the specific `Topic` resource whose override properties are configured in this structure. |
| `Properties` | list<[AssetBundleExportJobTopicV2PropertyToOverride](shapes-1.md#assetbundleexportjobtopicv2propertytooverride)> | yes | length 1..10 | A list of `Topic` resource properties to generate variables for in the returned CloudFormation template. |

### AssetBundleExportJobTopicV2PropertyToOverride

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `Description` |  |

### AssetBundleExportJobVPCConnectionOverrideProperties

- Kind: structure
- Controls how a specific `VPCConnection` resource is parameterized in the outputted CloudFormation template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The ARN of the specific `VPCConnection` resource whose override properties are configured in this structure. |
| `Properties` | list<[AssetBundleExportJobVPCConnectionPropertyToOverride](shapes-1.md#assetbundleexportjobvpcconnectionpropertytooverride)> | yes | length 1..10 | A list of `VPCConnection` resource properties to generate variables for in the returned CloudFormation template. |

### AssetBundleExportJobVPCConnectionPropertyToOverride

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `DnsResolvers` |  |
| `RoleArn` |  |

### AssetBundleExportJobValidationStrategy

- Kind: structure
- The option to relax the validation that is required to export each asset. When `StrictModeForAllResource` is set to `false`, validation is skipped for specific UI errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StrictModeForAllResources` | boolean | no | model default `false` | A Boolean value that indicates whether to export resources under strict or lenient mode. |

### AssetBundleExportJobWarning

- Kind: structure
- Describes a warning that occurred during an Asset Bundle export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The ARN of the resource whose processing caused a warning. |
| `Message` | string | no | pattern `\S` | A description of the warning. |

### AssetBundleImportFailureAction

- Kind: enum

| Value | Description |
|---|---|
| `DO_NOTHING` |  |
| `ROLLBACK` |  |

### AssetBundleImportJobAnalysisOverrideParameters

- Kind: structure
- The override parameters for a single analysis that is being imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnalysisId` | string | yes |  | The ID of the analysis that you ant to apply overrides to. |
| `Name` | string | no | length 1..128 | A new name for the analysis. |

### AssetBundleImportJobAnalysisOverridePermissions

- Kind: structure
- An object that contains a list of permissions to be applied to a list of analysis IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnalysisIds` | list<string> | yes | length 1..50 | A list of analysis IDs that you want to apply overrides to. You can use `*` to override all analyses in this asset bundle. |
| `Permissions` | [AssetBundleResourcePermissions](shapes-1.md#assetbundleresourcepermissions) | yes |  | A list of permissions for the analyses that you want to apply overrides to. |

### AssetBundleImportJobDashboardOverrideParameters

- Kind: structure
- The override parameters for a single dashboard that is being imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | yes |  | The ID of the dashboard that you want to apply overrides to. |
| `Name` | string | no | length 1..128 | A new name for the dashboard. |

### AssetBundleImportJobDashboardOverridePermissions

- Kind: structure
- An object that contains a list of permissions to be applied to a list of dashboard IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardIds` | list<string> | yes | length 1..50 | A list of dashboard IDs that you want to apply overrides to. You can use `*` to override all dashboards in this asset bundle. |
| `Permissions` | [AssetBundleResourcePermissions](shapes-1.md#assetbundleresourcepermissions) | no |  | A list of permissions for the dashboards that you want to apply overrides to. |
| `LinkSharingConfiguration` | [AssetBundleResourceLinkSharingConfiguration](shapes-1.md#assetbundleresourcelinksharingconfiguration) | no |  | A structure that contains the link sharing configurations that you want to apply overrides to. |

### AssetBundleImportJobDataSetOverridePermissions

- Kind: structure
- An object that contains a list of permissions to be applied to a list of dataset IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetIds` | list<string> | yes | length 1..50 | A list of dataset IDs that you want to apply overrides to. You can use `*` to override all datasets in this asset bundle. |
| `Permissions` | [AssetBundleResourcePermissions](shapes-1.md#assetbundleresourcepermissions) | yes |  | A list of permissions for the datasets that you want to apply overrides to. |

### AssetBundleImportJobDataSourceCredentialPair

- Kind: structure
- A username and password credential pair to use to import a data source resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | yes | length 1..64 | The username for the data source connection. |
| `Password` | string | yes | length 1..1024 | The password for the data source connection. |

### AssetBundleImportJobDataSourceCredentials

- Kind: structure
- The login credentials to use to import a data source resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CredentialPair` | [AssetBundleImportJobDataSourceCredentialPair](shapes-1.md#assetbundleimportjobdatasourcecredentialpair) | no | sensitive | A username and password credential pair to be used to create the imported data source. Keep this field blank if you are using a Secrets Manager secret to provide credentials. |
| `SecretArn` | string | no | length 1..2048; pattern `^arn:[-a-z0-9]*:secretsmanager:[-a-z0-9]*:[0-9]{12}:secret:.+$` | The ARN of the Secrets Manager secret that's used to create the imported data source. Keep this field blank, unless you are using a secret in place of a credential pair. |

### AssetBundleImportJobDataSourceOverridePermissions

- Kind: structure
- An object that contains a list of permissions to be applied to a list of data source IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceIds` | list<string> | yes | length 1..50 | A list of data source IDs that you want to apply overrides to. You can use `*` to override all data sources in this asset bundle. |
| `Permissions` | [AssetBundleResourcePermissions](shapes-1.md#assetbundleresourcepermissions) | yes |  | A list of permissions for the data source that you want to apply overrides to. |

### AssetBundleImportJobError

- Kind: structure
- Describes an error that occurred within an Asset Bundle import execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The ARN of the resource whose processing caused an error. |
| `Type` | string | no | pattern `\S` | The specific error type or the error that occurred. |
| `Message` | string | no | pattern `\S` | A description of the error. |

### AssetBundleImportJobFolderOverrideParameters

- Kind: structure
- The override parameters for a single folder that is being imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FolderId` | string | yes |  | The ID of the folder that you want to apply overrides to. |
| `Name` | string | no | length 1..128 | A new name for the folder. |
| `ParentFolderArn` | string | no |  | A new parent folder arn. This change can only be applied if the import creates a brand new folder. Existing folders cannot be moved. |

### AssetBundleImportJobFolderOverridePermissions

- Kind: structure
- An object that contains a list of permissions to be applied to a list of folder IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FolderIds` | list<string> | yes | length 1..50 | A list of folder IDs that you want to apply overrides to. You can use `*` to override all folders in this asset bundle. |
| `Permissions` | [AssetBundleResourcePermissions](shapes-1.md#assetbundleresourcepermissions) | no |  |  |

### AssetBundleImportJobOverridePermissions

- Kind: structure
- A structure that contains the override permission configurations that modify the permissions for specified resources before the resource is imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSources` | list<[AssetBundleImportJobDataSourceOverridePermissions](shapes-1.md#assetbundleimportjobdatasourceoverridepermissions)> | no | length 1..2 | A list of permissions overrides for any `DataSource` resources that are present in the asset bundle that is imported. |
| `DataSets` | list<[AssetBundleImportJobDataSetOverridePermissions](shapes-1.md#assetbundleimportjobdatasetoverridepermissions)> | no | length 1..2 | A list of permissions overrides for any `DataSet` resources that are present in the asset bundle that is imported. |
| `Themes` | list<[AssetBundleImportJobThemeOverridePermissions](shapes-1.md#assetbundleimportjobthemeoverridepermissions)> | no | length 1..2 | A list of permissions overrides for any `Theme` resources that are present in the asset bundle that is imported. |
| `Analyses` | list<[AssetBundleImportJobAnalysisOverridePermissions](shapes-1.md#assetbundleimportjobanalysisoverridepermissions)> | no | length 1..1 | A list of permissions overrides for any `Analysis` resources that are present in the asset bundle that is imported. |
| `Dashboards` | list<[AssetBundleImportJobDashboardOverridePermissions](shapes-1.md#assetbundleimportjobdashboardoverridepermissions)> | no | length 1..2 | A list of permissions overrides for any `Dashboard` resources that are present in the asset bundle that is imported. |
| `Folders` | list<[AssetBundleImportJobFolderOverridePermissions](shapes-1.md#assetbundleimportjobfolderoverridepermissions)> | no | length 1..2 | A list of permissions for the folders that you want to apply overrides to. |
| `TopicsV2` | list<[AssetBundleImportJobTopicV2OverridePermissions](shapes-1.md#assetbundleimportjobtopicv2overridepermissions)> | no | length 1..2 | A list of permissions for the topics that you want to apply overrides to. |

### AssetBundleImportJobOverrideValidationStrategy

- Kind: structure
- An optional parameter that overrides the validation strategy for all analyses and dashboards before the resource is imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StrictModeForAllResources` | boolean | no | model default `false` | A Boolean value that indicates whether to import all analyses and dashboards under strict or lenient mode. |

### AssetBundleImportJobRefreshScheduleOverrideParameters

- Kind: structure
- A list of overrides for a specific `RefreshsSchedule` resource that is present in the asset bundle that is imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetId` | string | yes |  | A partial identifier for the specific `RefreshSchedule` resource that is being overridden. This structure is used together with the `ScheduleID` structure. |
| `ScheduleId` | string | yes |  | A partial identifier for the specific `RefreshSchedule` resource being overridden. This structure is used together with the `DataSetId` structure. |
| `StartAfterDateTime` | timestamp | no |  | An override for the `StartAfterDateTime` of a `RefreshSchedule`. Make sure that the `StartAfterDateTime` is set to a time that takes place in the future. |

### AssetBundleImportJobResourceIdOverrideConfiguration

- Kind: structure
- An optional structure that configures resource ID overrides for the import job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrefixForAllResources` | string | no |  | An option to request a CloudFormation variable for a prefix to be prepended to each resource's ID before import. The prefix is only added to the asset IDs and does not change the name of the asset. |

### AssetBundleImportJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED_FOR_IMMEDIATE_EXECUTION` |  |
| `IN_PROGRESS` |  |
| `SUCCESSFUL` |  |
| `FAILED` |  |
| `FAILED_ROLLBACK_IN_PROGRESS` |  |
| `FAILED_ROLLBACK_COMPLETED` |  |
| `FAILED_ROLLBACK_ERROR` |  |

### AssetBundleImportJobSummary

- Kind: structure
- A summary of the import job that includes details of the requested job's configuration and its current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobStatus` | [AssetBundleImportJobStatus](shapes-1.md#assetbundleimportjobstatus) | no |  | The current status of the import job. |
| `Arn` | string | no |  | The ARN of the import job. |
| `CreatedTime` | timestamp | no |  | The time that the import job was created. |
| `AssetBundleImportJobId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the job. This ID is unique while the job is running. After the job is completed, you can reuse this ID for another job. |
| `FailureAction` | [AssetBundleImportFailureAction](shapes-1.md#assetbundleimportfailureaction) | no |  | The failure action for the import job. |

### AssetBundleImportJobThemeOverrideParameters

- Kind: structure
- The override parameters for a single theme that is imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThemeId` | string | yes |  | The ID of the theme to apply overrides to. |
| `Name` | string | no | length 1..128 | A new name for the theme. |

### AssetBundleImportJobThemeOverridePermissions

- Kind: structure
- An object that contains a list of permissions to be applied to a list of theme IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThemeIds` | list<string> | yes | length 1..50 | A list of theme IDs that you want to apply overrides to. You can use `*` to override all themes in this asset bundle. |
| `Permissions` | [AssetBundleResourcePermissions](shapes-1.md#assetbundleresourcepermissions) | yes |  | A list of permissions for the themes that you want to apply overrides to. |

### AssetBundleImportJobTopicV2OverrideParameters

- Kind: structure
- The override parameters for a single topic that is being imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicId` | string | yes |  | The ID of the topic that you want to apply overrides to. |
| `Name` | string | no | length 1..128 | A new name for the topic. |
| `Description` | string | no | length 1..256; pattern `\S` | A new description for the topic. |

### AssetBundleImportJobTopicV2OverridePermissions

- Kind: structure
- An object that contains a list of permissions to be applied to a list of topic IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicIds` | list<string> | yes | length 1..50 | A list of topic IDs that you want to apply overrides to. You can use `*` to override all topics in this asset bundle. |
| `Permissions` | [AssetBundleResourcePermissions](shapes-1.md#assetbundleresourcepermissions) | yes |  | A list of permissions for the topics that you want to apply overrides to. |

### AssetBundleImportJobVPCConnectionOverrideParameters

- Kind: structure
- The override parameters for a single VPC connection that is imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VPCConnectionId` | string | yes | length 1..1000 | The ID of the VPC Connection to apply overrides to. |
| `Name` | string | no | length 1..128 | A new name for the VPC connection. |
| `SubnetIds` | list<string> | no | length 2..15 | A list of new subnet IDs for the VPC connection you are importing. This field is required if you are importing the VPC connection from another Amazon Web Services account or Region. |
| `SecurityGroupIds` | list<string> | no | length 1..16 | A new security group ID for the VPC connection you are importing. This field is required if you are importing the VPC connection from another Amazon Web Services account or Region. |
| `DnsResolvers` | list<string> | no | length 0..15 | An optional override of DNS resolvers to be used by the VPC connection. |
| `RoleArn` | string | no | length 20..2048 | An optional override of the role ARN to be used by the VPC connection. |

### AssetBundleImportJobWarning

- Kind: structure
- Describes a warning that occurred during an Asset Bundle import job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The ARN of the resource that the warning occurred for. |
| `Message` | string | no | pattern `\S` | A description of the warning that occurred during an Asset Bundle import job. |

### AssetBundleImportSource

- Kind: structure
- The source of the asset bundle zip file that contains the data that you want to import. The file must be in `QUICKSIGHT_JSON` format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Body` | blob | no | length 0..20971520; sensitive | The bytes of the base64 encoded asset bundle import zip file. This file can't exceed 20 MB. If the size of the file that you want to upload is more than 20 MB, add the file to your Amazon S3 bucket and use `S3Uri` of the file for this operation.<br>If you are calling the API operations from the Amazon Web Services SDK for Java, JavaScript, Python, or PHP, the SDK encodes base64 automatically to allow the direct setting of the zip file's bytes. If you are using an SDK for a different language or receiving related errors, try to base64 encode your data. |
| `S3Uri` | string | no | pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI for an asset bundle import file that exists in an Amazon S3 bucket that the caller has read access to. The file must be a zip format file and can't exceed 1 GB. |

### AssetBundleImportSourceDescription

- Kind: structure
- A description of the import source that you provide at the start of an import job. This value is set to either `Body` or `S3Uri`, depending on how the `StartAssetBundleImportJobRequest` is configured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Body` | string | no | pattern `^(https\|s3)://([^/]+)/?(.*)$`; sensitive | An HTTPS download URL for the provided asset bundle that you optionally provided at the start of the import job. This URL is valid for five minutes after issuance. Call `DescribeAssetBundleExportJob` again for a fresh URL if needed. The downloaded asset bundle is a `.qs` zip file. |
| `S3Uri` | string | no | pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI that you provided at the start of the import job. |

### AssetBundleResourceLinkSharingConfiguration

- Kind: structure
- A structure that contains the configuration of a shared link to an Amazon Quick Sight dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Permissions` | [AssetBundleResourcePermissions](shapes-1.md#assetbundleresourcepermissions) | no |  | A list of link sharing permissions for the dashboards that you want to apply overrides to. |

### AssetBundleResourcePermissions

- Kind: structure
- A structure that contains the permissions for the resource that you want to override in an asset bundle import job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principals` | list<string> | yes | length 1..64 | A list of principals to grant permissions on. |
| `Actions` | list<string> | yes | length 1..20 | A list of IAM actions to grant permissions on. |

### AssetType

- Kind: enum

| Value | Description |
|---|---|
| `AGENT` |  |
| `SPACE` |  |
| `KNOWLEDGE_BASE` |  |
| `FLOW` |  |

### AssignmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DRAFT` |  |
| `DISABLED` |  |

### AudioExtractionConfiguration

- Kind: structure
- The configuration for audio extraction from knowledge base documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `audioExtractionStatus` | [AudioExtractionStatus](shapes-1.md#audioextractionstatus) | yes |  | The status of audio extraction. Valid values are ENABLED and DISABLED. |

### AudioExtractionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AuroraParameters

- Kind: structure
- Parameters for Amazon Aurora.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | Host. |
| `Port` | integer | yes | range 1..65535 | Port. |
| `Database` | string | yes | length 1..128 | Database. |

### AuroraPostgreSqlParameters

- Kind: structure
- Parameters for Amazon Aurora PostgreSQL-Compatible Edition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | The Amazon Aurora PostgreSQL-Compatible host to connect to. |
| `Port` | integer | yes | range 1..65535 | The port that Amazon Aurora PostgreSQL is listening on. |
| `Database` | string | yes | length 1..128 | The Amazon Aurora PostgreSQL database to connect to. |

### AuthType

- Kind: enum

| Value | Description |
|---|---|
| `THREE_LEGGED_OAUTH` |  |
| `TWO_LEGGED_OAUTH` |  |
| `SERVICE_ACCOUNT` |  |

### AuthenticationMethodOption

- Kind: enum

| Value | Description |
|---|---|
| `IAM_AND_QUICKSIGHT` |  |
| `IAM_ONLY` |  |
| `ACTIVE_DIRECTORY` |  |
| `IAM_IDENTITY_CENTER` |  |

### AuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `PASSWORD` |  |
| `KEYPAIR` |  |
| `TOKEN` |  |
| `X509` |  |

### AuthorSpecifiedAggregation

- Kind: enum

| Value | Description |
|---|---|
| `COUNT` |  |
| `DISTINCT_COUNT` |  |
| `MIN` |  |
| `MAX` |  |
| `MEDIAN` |  |
| `SUM` |  |
| `AVERAGE` |  |
| `STDEV` |  |
| `STDEVP` |  |
| `VAR` |  |
| `VARP` |  |
| `PERCENTILE` |  |

### AuthorizationCodeGrantCredentialsDetails

- Kind: union
- Details for OAuth 2.0 authorization code grant credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizationCodeGrantDetails` | [AuthorizationCodeGrantDetails](shapes-1.md#authorizationcodegrantdetails) | no |  | The authorization code grant configuration details. |

### AuthorizationCodeGrantCredentialsSource

- Kind: enum

| Value | Description |
|---|---|
| `PLAIN_CREDENTIALS` |  |

### AuthorizationCodeGrantDetails

- Kind: structure
- Configuration details for OAuth 2.0 authorization code grant flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 0..1024 | The client ID for the OAuth application. |
| `ClientSecret` | string | yes | length 0..2048; sensitive | The client secret for the OAuth application. |
| `TokenEndpoint` | string | yes | length 1..8192; pattern `^https://` | The token endpoint URL for obtaining access tokens. |
| `AuthorizationEndpoint` | string | yes | length 1..8192; pattern `^https://` | The authorization endpoint URL for the OAuth flow. |

### AuthorizationCodeGrantMetadata

- Kind: structure
- Metadata for OAuth 2.0 authorization code grant authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseEndpoint` | string | yes | length 1..8192; pattern `^https://` | The base URL endpoint for the external service. |
| `RedirectUrl` | string | yes | length 1..8192; pattern `^https://` | The redirect URL for the OAuth authorization flow. |
| `AuthorizationCodeGrantCredentialsSource` | [AuthorizationCodeGrantCredentialsSource](shapes-1.md#authorizationcodegrantcredentialssource) | no |  | The source of the authorization code grant credentials. |
| `AuthorizationCodeGrantCredentialsDetails` | [AuthorizationCodeGrantCredentialsDetails](shapes-1.md#authorizationcodegrantcredentialsdetails) | no |  | The detailed credentials configuration for authorization code grant. |

### AutomationJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `QUEUED` |  |
| `STOPPED` |  |

### AwsIotAnalyticsParameters

- Kind: structure
- The parameters for IoT Analytics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetName` | string | yes | length 1..128 | Dataset name. |

### AxisBinding

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY_YAXIS` |  |
| `SECONDARY_YAXIS` |  |

### AxisDisplayDataDrivenRange

- Kind: structure
- The options that are saved for future extension.

(no members)

### AxisDisplayMinMaxRange

- Kind: structure
- The minimum and maximum setup for an axis display range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Minimum` | double | no |  | The minimum setup for an axis display range. |
| `Maximum` | double | no |  | The maximum setup for an axis display range. |

### AxisDisplayRange

- Kind: structure
- The range setup of a numeric axis display range.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinMax` | [AxisDisplayMinMaxRange](shapes-1.md#axisdisplayminmaxrange) | no |  | The minimum and maximum setup of an axis display range. |
| `DataDriven` | [AxisDisplayDataDrivenRange](shapes-1.md#axisdisplaydatadrivenrange) | no |  | The data-driven setup of an axis display range. |

### AxisLinearScale

- Kind: structure
- The liner axis scale setup.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepCount` | integer | no |  | The step count setup of a linear axis. |
| `StepSize` | double | no |  | The step size setup of a linear axis. |

### AxisLogarithmicScale

- Kind: structure
- The logarithmic axis scale setup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Base` | double | no |  | The base setup of a logarithmic axis scale. |

### AxisScale

- Kind: structure
- The scale setup options for a numeric axis display.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Linear` | [AxisLinearScale](shapes-1.md#axislinearscale) | no |  | The linear axis scale setup. |
| `Logarithmic` | [AxisLogarithmicScale](shapes-1.md#axislogarithmicscale) | no |  | The logarithmic axis scale setup. |

### BarChartOrientation

- Kind: enum

| Value | Description |
|---|---|
| `HORIZONTAL` |  |
| `VERTICAL` |  |

### BarsArrangement

- Kind: enum

| Value | Description |
|---|---|
| `CLUSTERED` |  |
| `STACKED` |  |
| `STACKED_PERCENT` |  |

### BaseMapStyleType

- Kind: enum

| Value | Description |
|---|---|
| `LIGHT_GRAY` |  |
| `DARK_GRAY` |  |
| `STREET` |  |
| `IMAGERY` |  |

### BasicAuthConnectionMetadata

- Kind: structure
- Metadata for basic authentication using username and password.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseEndpoint` | string | yes | length 1..8192; pattern `^https://` | The base URL endpoint for the external service. |
| `Username` | string | yes | sensitive | The username for basic authentication. |
| `Password` | string | yes | sensitive | The password for basic authentication. |

### BatchDeleteKnowledgeBaseFailure

- Kind: structure
- Information about a knowledge base that failed to be deleted in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseId` | string | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier of the knowledge base that failed to be deleted. |
| `ErrorCode` | string | yes |  | The error code for the deletion failure. |
| `ErrorMessage` | string | yes |  | The error message for the deletion failure. |

### BatchDeleteKnowledgeBaseSuccess

- Kind: structure
- Information about a knowledge base that was successfully deleted in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseId` | string | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier of the successfully deleted knowledge base. |
| `KnowledgeBaseArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the successfully deleted knowledge base. |

### BatchDeletePolicyAssignmentError

- Kind: structure
- A principal that a `BatchDeletePolicyAssignmentByPolicy` request couldn't remove the policy from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the principal. |
| `ErrorCode` | string | yes |  | The reason the entry failed. Possible values:<br>- `ValidationException` – The entry is not valid.<br>- `ResourceNotFoundException` – The principal doesn't exist.<br>- `ConflictException` – The principal has a different policy of the same type, or the assignment changed while this request was being processed.<br>- `ThrottlingException` – The entry was throttled. You can retry this entry.<br>- `InternalFailureException` – An internal error occurred. |
| `ErrorMessage` | string | yes |  | A description of the error. |

### BatchDeletePolicyAssignmentSuccess

- Kind: structure
- A principal that no longer has the policy after a `BatchDeletePolicyAssignmentByPolicy` request, including a principal that didn't have the policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the principal. |

### BatchDescribeUserLimitsError

- Kind: structure
- Information about a user whose limits could not be described in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userName` | string | no |  | The name of the user that failed. |
| `namespace` | string | no |  | The namespace of the user that failed. |
| `userArn` | string | no |  | The ARN of the user that failed. |
| `errorCode` | string | yes |  | The error code for the failure. |
| `message` | string | yes |  | The error message for the failure. |

### BatchPutPolicyAssignmentError

- Kind: structure
- A principal that a `BatchPutPolicyAssignmentByPolicy` request couldn't assign the policy to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the principal. |
| `ErrorCode` | string | yes |  | The reason the entry failed. Possible values:<br>- `ValidationException` – The entry is not valid.<br>- `ResourceNotFoundException` – The principal doesn't exist, or the policy was deleted while the request was being processed.<br>- `ConflictException` – The principal doesn't have the existing policy that you specified, or the assignment changed since the revision that you specified.<br>- `ThrottlingException` – The entry was throttled. You can retry this entry.<br>- `InternalFailureException` – An internal error occurred. |
| `ErrorMessage` | string | yes |  | A description of the error. |

### BatchPutPolicyAssignmentSuccess

- Kind: structure
- A principal that a `BatchPutPolicyAssignmentByPolicy` request assigned the policy to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the principal. |
| `ReplacedPolicyArn` | string | no | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy that this assignment replaced. This value is absent if the principal had no policy of this type before the request. |
| `Revision` | long | yes | range 1.. | The revision of the assignment after this request. |

### BigQueryParameters

- Kind: structure
- The parameters that are required to connect to a Google BigQuery data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectId` | string | yes | length 1..256 | The Google Cloud Platform project ID where your datasource was created. |
| `DataSetRegion` | string | no | length 1..256 | The storage location where you create a Google BigQuery data source. |

### BinCountOptions

- Kind: structure
- The options that determine the bin count of a histogram.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | integer | no | range 0.. | The options that determine the bin count value. |

### BinWidthOptions

- Kind: structure
- The options that determine the bin width of a histogram.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | double | no | range 0.. | The options that determine the bin width value. |
| `BinCountLimit` | long | no | range 0..1000 | The options that determine the bin count limit. |

### BookmarksConfigurations

- Kind: structure
- The bookmarks configuration of an embedded dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | A Boolean value that determines whether a user can bookmark an embedded dashboard. |

### BorderStyle

- Kind: structure
- The display options for tile borders for visuals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Color` | string | no |  | The option to add color for tile borders for visuals. |
| `Show` | boolean | no |  | The option to enable display of borders for visuals. |
| `Width` | string | no | length 0..50 | The option to set the width of tile borders for visuals. |

### BoxPlotFillStyle

- Kind: enum

| Value | Description |
|---|---|
| `SOLID` |  |
| `TRANSPARENT` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
