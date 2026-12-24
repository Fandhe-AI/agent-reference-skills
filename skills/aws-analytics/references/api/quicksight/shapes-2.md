---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 2/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L13123-L13133 (shape `CategoryFilterSelectAllOptions`, lines 13123-13133 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#CategoryFilterSelectAllOptions": {
      "type": "enum",
      "members": {
        "FILTER_ALL_VALUES": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "FILTER_ALL_VALUES"
          }
        }
      }
    },
```

## Options / Props

### AgentSearchFilter

- Kind: structure
- A filter to apply when searching agents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [AgentOwnershipFilterAttribute](shapes-1.md#agentownershipfilterattribute) | no |  | The name of the field to filter on. |
| `Operator` | [ComparisonOperator](shapes-2.md#comparisonoperator) | no |  | The comparison operator to use for the filter. |
| `Value` | string | no |  | The value to filter on. |

### AxisLabelReferenceOptions

- Kind: structure
- The reference that specifies where the axis label is applied to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field that the axis label is targeted to. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the axis label is targeted to. |

### BoxPlotStyleOptions

- Kind: structure
- The style options of the box plot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FillStyle` | [BoxPlotFillStyle](shapes-1.md#boxplotfillstyle) | no |  | The fill styles (solid, transparent) of the box plot. |

### BrandStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_SUCCEEDED` |  |
| `CREATE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |

### BrandSummary

- Kind: structure
- A summary of the brand.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the brand. |
| `BrandId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the Quick brand. |
| `BrandName` | string | no | length 1..512; pattern `^[ -ÿ]+$` | The name of the brand. |
| `Description` | string | no | length 1..2048; pattern `^[ -ÿ]+$` | The description of the brand. |
| `BrandStatus` | [BrandStatus](shapes-2.md#brandstatus) | no |  | The status of the brand. |
| `CreatedTime` | timestamp | no |  | The time that the brand was created. |
| `LastUpdatedTime` | timestamp | no |  | The time when the brand was last updated. |

### BrandVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_SUCCEEDED` |  |
| `CREATE_FAILED` |  |

### CalculatedColumn

- Kind: structure
- A calculated column for a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | yes | length 1..128 | Column name. |
| `ColumnId` | string | yes | length 1..256 | A unique ID to identify a calculated column. During a dataset update, if the column ID of a calculated column matches that of an existing calculated column, Quick Sight preserves the existing calculated column. |
| `Expression` | string | yes | length 1..250000; sensitive | An expression that defines the calculated column. |

### CalculatedField

- Kind: structure
- The calculated field of an analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetIdentifier` | string | no | length 0..2048; model default `""` | The data set that is used in this calculated field. |
| `TopicIdentifier` | string | no | length 1..2048 | The topic that is used in this calculated field. |
| `Name` | string | yes | length 1..128 | The name of the calculated field. |
| `Expression` | string | yes | length 1..32000; sensitive | The expression of the calculated field. |

### CalculatedMeasureField

- Kind: structure
- The table calculation measure field for pivot tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The custom field ID. |
| `Expression` | string | yes | length 1..4096; sensitive | The expression in the table calculation. |

### Capabilities

- Kind: structure
- A set of actions that correspond to Amazon Quick Sight permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportToCsv` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to export to CSV files from the UI. |
| `ExportToExcel` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to export to Excel files from the UI. |
| `ExportToPdf` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to export to PDF files from the UI. |
| `PrintReports` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to print reports. |
| `CreateAndUpdateThemes` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to export to Create and Update themes. |
| `AddOrRunAnomalyDetectionForAnalyses` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to add or run anomaly detection. |
| `ShareAnalyses` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share analyses. |
| `CreateAndUpdateDatasets` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update datasets. |
| `ShareDatasets` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share datasets. |
| `SubscribeDashboardEmailReports` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to subscribe to email reports. |
| `CreateAndUpdateDashboardEmailReports` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update email reports. |
| `ShareDashboards` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share dashboards. |
| `CreateAndUpdateThresholdAlerts` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update threshold alerts. |
| `RenameSharedFolders` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to rename shared folders. |
| `CreateSharedFolders` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create shared folders. |
| `CreateAndUpdateDataSources` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update data sources. |
| `ShareDataSources` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share data sources. |
| `ViewAccountSPICECapacity` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to view account SPICE capacity. |
| `CreateSPICEDataset` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create a SPICE dataset. |
| `ExportToPdfInScheduledReports` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to export to PDF files in scheduled email reports. |
| `ExportToCsvInScheduledReports` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to export to CSV files in scheduled email reports. |
| `ExportToExcelInScheduledReports` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to export to Excel files in scheduled email reports. |
| `IncludeContentInScheduledReportsEmail` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to include content in scheduled email reports. |
| `Dashboard` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform dashboard-related actions. |
| `Analysis` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform analysis-related actions. |
| `Automate` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform automate-related actions. |
| `Flow` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform flow-related actions. |
| `Apps` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform apps-related actions. |
| `CreateAndUpdateApps` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create or update apps. |
| `ShareApps` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share apps with other users. |
| `InvokeAppsAIInference` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to add and invoke AI inference in new and existing apps. |
| `AccessAppsNativeDataStore` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to access the native data store for new and existing apps. |
| `PublishWithoutApproval` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to enable approvals for flow share. |
| `UseBedrockModels` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Bedrock models for general knowledge step in flows. |
| `PerformFlowUiTask` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use UI Agent step to perform tasks on public websites. |
| `ApproveFlowShareRequests` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to review and approve sharing requests of Flows. |
| `UseAgentWebSearch` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use internet to enhance results in Chat Agents, Flows, and Quick Research. Web search queries will be processed securely in an Amazon Web Services region `us-east-1`. |
| `KnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use knowledge bases to specify content from external applications. |
| `CreateAndUpdateKnowledgeBases` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareKnowledgeBases` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `SharePointKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `CreateAndUpdateSharePointKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareSharePointKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `UseSharePointKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `GoogleDriveKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `CreateAndUpdateGoogleDriveKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareGoogleDriveKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `UseGoogleDriveKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `WebCrawlerKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `CreateAndUpdateWebCrawlerKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareWebCrawlerKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `UseWebCrawlerKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `S3KnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `CreateAndUpdateS3KnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareS3KnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `UseS3KnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ConfluenceKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `CreateAndUpdateConfluenceKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareConfluenceKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `UseConfluenceKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `OneDriveKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `CreateAndUpdateOneDriveKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareOneDriveKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `UseOneDriveKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `QBusinessKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `CreateAndUpdateQBusinessKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareQBusinessKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `UseQBusinessKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `BedrockManagedKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `CreateAndUpdateBedrockManagedKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareBedrockManagedKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `UseBedrockManagedKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `BoxKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `CreateAndUpdateBoxKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareBoxKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `UseBoxKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `IDCKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `CreateAndUpdateIDCKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `ShareIDCKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `UseIDCKnowledgeBase` | [CapabilityState](shapes-2.md#capabilitystate) | no |  |  |
| `Action` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions in external services through Action connectors. Actions allow users to interact with third-party systems. |
| `GenericHTTPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using REST API connection connectors. |
| `CreateAndUpdateGenericHTTPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update REST API connection actions. |
| `ShareGenericHTTPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share REST API connection actions. |
| `UseGenericHTTPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use REST API connection actions. |
| `AsanaAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Asana connectors. |
| `CreateAndUpdateAsanaAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Asana actions. |
| `ShareAsanaAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Asana actions. |
| `UseAsanaAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Asana actions. |
| `SlackAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Slack connectors. |
| `CreateAndUpdateSlackAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Slack actions. |
| `ShareSlackAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Slack actions. |
| `UseSlackAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Slack actions. |
| `ServiceNowAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using ServiceNow connectors. |
| `CreateAndUpdateServiceNowAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update ServiceNow actions. |
| `ShareServiceNowAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share ServiceNow actions. |
| `UseServiceNowAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use ServiceNow actions. |
| `SalesforceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Salesforce connectors. |
| `CreateAndUpdateSalesforceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Salesforce actions. |
| `ShareSalesforceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Salesforce actions. |
| `UseSalesforceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Salesforce actions. |
| `MSExchangeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Microsoft Outlook connectors. |
| `CreateAndUpdateMSExchangeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Microsoft Outlook actions. |
| `ShareMSExchangeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Microsoft Outlook actions. |
| `UseMSExchangeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Microsoft Outlook actions. |
| `PagerDutyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using PagerDuty Advance connectors. |
| `CreateAndUpdatePagerDutyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update PagerDuty Advance actions. |
| `SharePagerDutyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share PagerDuty Advance actions. |
| `UsePagerDutyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use PagerDuty Advance actions. |
| `JiraAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Jira connectors. |
| `CreateAndUpdateJiraAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Jira actions. |
| `ShareJiraAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Jira actions. |
| `UseJiraAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Jira actions. |
| `ConfluenceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Atlassian Confluence Cloud connectors. |
| `CreateAndUpdateConfluenceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Atlassian Confluence Cloud actions. |
| `ShareConfluenceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Atlassian Confluence Cloud actions. |
| `UseConfluenceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Atlassian Confluence Cloud actions. |
| `OneDriveAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Microsoft OneDrive connectors. |
| `CreateAndUpdateOneDriveAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Microsoft OneDrive actions. |
| `ShareOneDriveAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Microsoft OneDrive actions. |
| `UseOneDriveAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Microsoft OneDrive actions. |
| `SharePointAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Microsoft SharePoint Online connectors. |
| `CreateAndUpdateSharePointAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Microsoft SharePoint Online actions. |
| `ShareSharePointAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Microsoft SharePoint Online actions. |
| `UseSharePointAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Microsoft SharePoint Online actions. |
| `MSTeamsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Microsoft Teams connectors. |
| `CreateAndUpdateMSTeamsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Microsoft Teams actions. |
| `ShareMSTeamsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Microsoft Teams actions. |
| `UseMSTeamsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Microsoft Teams actions. |
| `GoogleCalendarAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Google Calendar connectors. |
| `CreateAndUpdateGoogleCalendarAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Google Calendar actions. |
| `ShareGoogleCalendarAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google Calendar actions. |
| `UseGoogleCalendarAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Google Calendar actions. |
| `ZendeskAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Zendesk connectors. |
| `CreateAndUpdateZendeskAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Zendesk actions. |
| `ShareZendeskAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Zendesk actions. |
| `UseZendeskAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Zendesk actions. |
| `SmartsheetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Smartsheet connectors. |
| `CreateAndUpdateSmartsheetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Smartsheet actions. |
| `ShareSmartsheetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Smartsheet actions. |
| `UseSmartsheetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Smartsheet actions. |
| `SAPBusinessPartnerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using SAP Business Partner connectors. |
| `CreateAndUpdateSAPBusinessPartnerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update SAP Business Partner actions. |
| `ShareSAPBusinessPartnerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share SAP Business Partner actions. |
| `UseSAPBusinessPartnerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use SAP Business Partner actions. |
| `SAPProductMasterDataAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using SAP Product Master connectors. |
| `CreateAndUpdateSAPProductMasterDataAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update SAP Product Master actions. |
| `ShareSAPProductMasterDataAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share SAP Product Master actions. |
| `UseSAPProductMasterDataAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use SAP Product Master actions. |
| `SAPPhysicalInventoryAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using SAP Physical Inventory connectors. |
| `CreateAndUpdateSAPPhysicalInventoryAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update SAP Physical Inventory actions. |
| `ShareSAPPhysicalInventoryAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share SAP Physical Inventory actions. |
| `UseSAPPhysicalInventoryAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use SAP Physical Inventory actions. |
| `SAPBillOfMaterialAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using SAP Bill of Materials connectors. |
| `CreateAndUpdateSAPBillOfMaterialAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update SAP Bill of Materials actions. |
| `ShareSAPBillOfMaterialAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share SAP Bill of Materials actions. |
| `UseSAPBillOfMaterialAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use SAP Bill of Materials actions. |
| `SAPMaterialStockAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using SAP Material Stock connectors. |
| `CreateAndUpdateSAPMaterialStockAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update SAP Material Stock actions. |
| `ShareSAPMaterialStockAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share SAP Material Stock actions. |
| `UseSAPMaterialStockAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use SAP Material Stock actions. |
| `FactSetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using FactSet connectors. |
| `CreateAndUpdateFactSetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update FactSet actions. |
| `ShareFactSetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share FactSet actions. |
| `UseFactSetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use FactSet actions. |
| `AmazonSThreeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Amazon S3 connectors. |
| `CreateAndUpdateAmazonSThreeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Amazon S3 actions. |
| `ShareAmazonSThreeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon S3 actions. |
| `UseAmazonSThreeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Amazon S3 actions. |
| `TextractAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Textract connectors. |
| `CreateAndUpdateTextractAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Textract actions. |
| `ShareTextractAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Textract actions. |
| `UseTextractAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Textract actions. |
| `ComprehendAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Comprehend connectors. |
| `CreateAndUpdateComprehendAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Comprehend actions. |
| `ShareComprehendAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Comprehend actions. |
| `UseComprehendAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Comprehend actions. |
| `ComprehendMedicalAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Comprehend Medical connectors. |
| `CreateAndUpdateComprehendMedicalAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Comprehend Medical actions. |
| `ShareComprehendMedicalAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Comprehend Medical actions. |
| `UseComprehendMedicalAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Comprehend Medical actions. |
| `AmazonBedrockARSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Bedrock Agent connectors. |
| `CreateAndUpdateAmazonBedrockARSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Bedrock Agent actions. |
| `ShareAmazonBedrockARSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Bedrock Agent actions. |
| `UseAmazonBedrockARSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Bedrock Agent actions. |
| `AmazonBedrockFSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Bedrock Runtime connectors. |
| `CreateAndUpdateAmazonBedrockFSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Bedrock Runtime actions. |
| `ShareAmazonBedrockFSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Bedrock Runtime actions. |
| `UseAmazonBedrockFSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Bedrock Runtime actions. |
| `AmazonBedrockKRSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Bedrock Data Automation Runtime connectors. |
| `CreateAndUpdateAmazonBedrockKRSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Bedrock Data Automation Runtime actions. |
| `ShareAmazonBedrockKRSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Bedrock Data Automation Runtime actions. |
| `UseAmazonBedrockKRSAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Bedrock Data Automation Runtime actions. |
| `MCPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Model Context Protocol connectors. |
| `CreateAndUpdateMCPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Model Context Protocol actions. |
| `ShareMCPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Model Context Protocol actions. |
| `UseMCPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Model Context Protocol actions. |
| `LocalMCPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and use local Model Context Protocol (MCP) actions. This capability includes `CreateAndUpdateLocalMCPAction` and `UseLocalMCPAction`. |
| `CreateAndUpdateLocalMCPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update local Model Context Protocol (MCP) server configurations. Denying this capability does not by itself deny use of previously configured local MCP servers. |
| `UseLocalMCPAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to start local Model Context Protocol (MCP) servers and use their actions, including actions from previously configured local MCP servers. |
| `OpenAPIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using OpenAPI Specification connectors. |
| `CreateAndUpdateOpenAPIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update OpenAPI Specification actions. |
| `ShareOpenAPIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share OpenAPI Specification actions. |
| `UseOpenAPIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use OpenAPI Specification actions. |
| `SandPGMIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using S&P Global Market Intelligence connectors. |
| `CreateAndUpdateSandPGMIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update S&P Global Market Intelligence actions. |
| `ShareSandPGMIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share S&P Global Market Intelligence actions. |
| `UseSandPGMIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use S&P Global Market Intelligence actions. |
| `SandPGlobalEnergyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using S&P Global Energy connectors. |
| `CreateAndUpdateSandPGlobalEnergyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update S&P Global Energy actions. |
| `ShareSandPGlobalEnergyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share S&P Global Energy actions. |
| `UseSandPGlobalEnergyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use S&P Global Energy actions. |
| `BambooHRAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using BambooHR connectors. |
| `CreateAndUpdateBambooHRAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update BambooHR actions. |
| `ShareBambooHRAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share BambooHR actions. |
| `UseBambooHRAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use BambooHR actions. |
| `BoxAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Box Agent connectors. |
| `CreateAndUpdateBoxAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Box Agent actions. |
| `ShareBoxAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Box Agent actions. |
| `UseBoxAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Box Agent actions. |
| `CanvaAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Canva Agent connectors. |
| `CreateAndUpdateCanvaAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Canva Agent actions. |
| `ShareCanvaAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Canva Agent actions. |
| `UseCanvaAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Canva Agent actions. |
| `GithubAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using GitHub connectors. |
| `CreateAndUpdateGithubAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update GitHub actions. |
| `ShareGithubAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share GitHub actions. |
| `UseGithubAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use GitHub actions. |
| `NotionAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Notion connectors. |
| `CreateAndUpdateNotionAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Notion actions. |
| `ShareNotionAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Notion actions. |
| `UseNotionAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Notion actions. |
| `LinearAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Linear connectors. |
| `CreateAndUpdateLinearAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Linear actions. |
| `ShareLinearAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Linear actions. |
| `UseLinearAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Linear actions. |
| `HuggingFaceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using HuggingFace connectors. |
| `CreateAndUpdateHuggingFaceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update HuggingFace actions. |
| `ShareHuggingFaceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share HuggingFace actions. |
| `UseHuggingFaceAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use HuggingFace actions. |
| `MondayAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Monday connectors. |
| `CreateAndUpdateMondayAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Monday actions. |
| `ShareMondayAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Monday actions. |
| `UseMondayAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Monday actions. |
| `HubspotAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Hubspot connectors. |
| `CreateAndUpdateHubspotAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Hubspot actions. |
| `ShareHubspotAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Hubspot actions. |
| `UseHubspotAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Hubspot actions. |
| `IntercomAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Intercom connectors. |
| `CreateAndUpdateIntercomAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Intercom actions. |
| `ShareIntercomAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Intercom actions. |
| `UseIntercomAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Intercom actions. |
| `NewRelicAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using New Relic connectors. |
| `CreateAndUpdateNewRelicAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update New Relic actions. |
| `ShareNewRelicAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share New Relic actions. |
| `UseNewRelicAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use New Relic actions. |
| `PagerDutyAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using PagerDuty Agent connectors. |
| `CreateAndUpdatePagerDutyAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update PagerDuty Agent actions. |
| `SharePagerDutyAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share PagerDuty Agent actions. |
| `UsePagerDutyAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use PagerDuty Agent actions. |
| `VisierAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Visier Agent connectors. |
| `CreateAndUpdateVisierAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Visier Agent actions. |
| `ShareVisierAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Visier Agent actions. |
| `UseVisierAgentAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Visier Agent actions. |
| `ZoomAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Zoom connectors. |
| `CreateAndUpdateZoomAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Zoom actions. |
| `ShareZoomAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Zoom actions. |
| `UseZoomAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Zoom actions. |
| `SnowFlakeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Snowflake Cortex Agent connectors. |
| `CreateAndUpdateSnowFlakeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Snowflake Cortex Agent actions. |
| `ShareSnowFlakeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Snowflake Cortex Agent actions. |
| `UseSnowFlakeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Snowflake Cortex Agent actions. |
| `ZapierAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Zapier Agent connectors. |
| `CreateAndUpdateZapierAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Zapier Agent actions. |
| `ShareZapierAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Zapier Agent actions. |
| `UseZapierAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Zapier Agent actions. |
| `AirtableAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Airtable connectors. |
| `CreateAndUpdateAirtableAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Airtable actions. |
| `ShareAirtableAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Airtable actions. |
| `UseAirtableAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Airtable actions. |
| `DropboxAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Dropbox connectors. |
| `CreateAndUpdateDropboxAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Dropbox actions. |
| `ShareDropboxAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Dropbox actions. |
| `UseDropboxAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Dropbox actions. |
| `GmailAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Gmail connectors. |
| `CreateAndUpdateGmailAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Gmail actions. |
| `ShareGmailAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Gmail actions. |
| `UseGmailAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Gmail actions. |
| `GoogleAnalyticsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Google Analytics connectors. |
| `CreateAndUpdateGoogleAnalyticsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Google Analytics actions. |
| `ShareGoogleAnalyticsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google Analytics actions. |
| `UseGoogleAnalyticsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Google Analytics actions. |
| `GoogleDocsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Google Docs connectors. |
| `CreateAndUpdateGoogleDocsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Google Docs actions. |
| `ShareGoogleDocsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google Docs actions. |
| `UseGoogleDocsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Google Docs actions. |
| `GoogleDriveAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Google Drive connectors. |
| `CreateAndUpdateGoogleDriveAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Google Drive actions. |
| `ShareGoogleDriveAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google Drive actions. |
| `UseGoogleDriveAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Google Drive actions. |
| `GoogleMeetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Google Meet connectors. |
| `CreateAndUpdateGoogleMeetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Google Meet actions. |
| `ShareGoogleMeetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google Meet actions. |
| `UseGoogleMeetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Google Meet actions. |
| `GoogleSheetsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Google Sheets connectors. |
| `CreateAndUpdateGoogleSheetsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Google Sheets actions. |
| `ShareGoogleSheetsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google Sheets actions. |
| `UseGoogleSheetsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Google Sheets actions. |
| `GoogleSlidesAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Google Slides connectors. |
| `CreateAndUpdateGoogleSlidesAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Google Slides actions. |
| `ShareGoogleSlidesAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google Slides actions. |
| `UseGoogleSlidesAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Google Slides actions. |
| `QuickBooksAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using QuickBooks connectors. |
| `CreateAndUpdateQuickBooksAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update QuickBooks actions. |
| `ShareQuickBooksAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share QuickBooks actions. |
| `UseQuickBooksAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use QuickBooks actions. |
| `FigmaAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Figma connectors. |
| `CreateAndUpdateFigmaAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Figma actions. |
| `ShareFigmaAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Figma actions. |
| `UseFigmaAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Figma actions. |
| `WhatsAppAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using WhatsApp connectors. |
| `CreateAndUpdateWhatsAppAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update WhatsApp actions. |
| `ShareWhatsAppAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share WhatsApp actions. |
| `UseWhatsAppAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use WhatsApp actions. |
| `GoogleChatAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Google Chat connectors. |
| `CreateAndUpdateGoogleChatAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Google Chat actions. |
| `ShareGoogleChatAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google Chat actions. |
| `UseGoogleChatAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Google Chat actions. |
| `OneNoteAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Microsoft OneNote connectors. |
| `CreateAndUpdateOneNoteAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Microsoft OneNote actions. |
| `ShareOneNoteAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Microsoft OneNote actions. |
| `UseOneNoteAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Microsoft OneNote actions. |
| `ShopifyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Shopify connectors. |
| `CreateAndUpdateShopifyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Shopify actions. |
| `ShareShopifyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Shopify actions. |
| `UseShopifyAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Shopify actions. |
| `AdobeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Adobe Marketing Agent connectors. |
| `CreateAndUpdateAdobeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Adobe Marketing Agent actions. |
| `ShareAdobeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Adobe Marketing Agent actions. |
| `UseAdobeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Adobe Marketing Agent actions. |
| `CiscoWebexVidcastAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Cisco Webex Video Messaging Agent connectors. |
| `CreateAndUpdateCiscoWebexVidcastAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Cisco Webex Video Messaging Agent actions. |
| `ShareCiscoWebexVidcastAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Cisco Webex Video Messaging Agent actions. |
| `UseCiscoWebexVidcastAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Cisco Webex Video Messaging Agent actions. |
| `CiscoWebexMeetingsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Cisco Webex Meetings connectors. |
| `CreateAndUpdateCiscoWebexMeetingsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Cisco Webex Meetings actions. |
| `ShareCiscoWebexMeetingsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Cisco Webex Meetings actions. |
| `UseCiscoWebexMeetingsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Cisco Webex Meetings actions. |
| `DunAndBradstreetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Dun and Bradstreet connectors. |
| `CreateAndUpdateDunAndBradstreetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Dun and Bradstreet actions. |
| `ShareDunAndBradstreetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Dun and Bradstreet actions. |
| `UseDunAndBradstreetAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Dun and Bradstreet actions. |
| `HGInsightsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using HG Insights Agent connectors. |
| `CreateAndUpdateHGInsightsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update HG Insights Agent actions. |
| `ShareHGInsightsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share HG Insights Agent actions. |
| `UseHGInsightsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use HG Insights Agent actions. |
| `ZoomInfoAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using ZoomInfo Agent connectors. |
| `CreateAndUpdateZoomInfoAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update ZoomInfo Agent actions. |
| `ShareZoomInfoAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share ZoomInfo Agent actions. |
| `UseZoomInfoAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use ZoomInfo Agent actions. |
| `MoodysAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Moody's GenAI Ready Data connectors. |
| `CreateAndUpdateMoodysAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Moody's GenAI Ready Data actions. |
| `ShareMoodysAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Moody's GenAI Ready Data actions. |
| `UseMoodysAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Moody's GenAI Ready Data actions. |
| `BeeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Bee connectors. |
| `CreateAndUpdateBeeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Bee actions. |
| `ShareBeeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Bee actions. |
| `UseBeeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Bee actions. |
| `GongAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Gong connectors. |
| `CreateAndUpdateGongAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Gong actions. |
| `ShareGongAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Gong actions. |
| `UseGongAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Gong actions. |
| `AmplitudeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Amplitude connectors. |
| `CreateAndUpdateAmplitudeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Amplitude actions. |
| `ShareAmplitudeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amplitude actions. |
| `UseAmplitudeAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Amplitude actions. |
| `AmazonSellingPartnerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Amazon Selling Partner connectors. |
| `CreateAndUpdateAmazonSellingPartnerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Amazon Selling Partner actions. |
| `ShareAmazonSellingPartnerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon Selling Partner actions. |
| `UseAmazonSellingPartnerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Amazon Selling Partner actions. |
| `DocusignAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Docusign connectors. |
| `CreateAndUpdateDocusignAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Docusign actions. |
| `ShareDocusignAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Docusign actions. |
| `UseDocusignAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Docusign actions. |
| `EpiqAIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Epiq AI connectors. |
| `CreateAndUpdateEpiqAIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Epiq AI actions. |
| `ShareEpiqAIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Epiq AI actions. |
| `UseEpiqAIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Epiq AI actions. |
| `InformaticaCatalogDiscoveryAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Informatica Catalog Discovery connectors. |
| `CreateAndUpdateInformaticaCatalogDiscoveryAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Informatica Catalog Discovery actions. |
| `ShareInformaticaCatalogDiscoveryAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Informatica Catalog Discovery actions. |
| `UseInformaticaCatalogDiscoveryAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Informatica Catalog Discovery actions. |
| `InformaticaDataExplorerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Informatica Data Exploration Agent connectors. |
| `CreateAndUpdateInformaticaDataExplorerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Informatica Data Exploration Agent actions. |
| `ShareInformaticaDataExplorerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Informatica Data Exploration Agent actions. |
| `UseInformaticaDataExplorerAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Informatica Data Exploration Agent actions. |
| `NetDocumentsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using NetDocuments connectors. |
| `CreateAndUpdateNetDocumentsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update NetDocuments actions. |
| `ShareNetDocumentsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share NetDocuments actions. |
| `UseNetDocumentsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use NetDocuments actions. |
| `VeriskAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Verisk Underwriting Intelligence connectors. |
| `CreateAndUpdateVeriskAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Verisk Underwriting Intelligence actions. |
| `ShareVeriskAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Verisk Underwriting Intelligence actions. |
| `UseVeriskAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Verisk Underwriting Intelligence actions. |
| `HarveyLegalAIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Harvey Legal AI connectors. |
| `CreateAndUpdateHarveyLegalAIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Harvey Legal AI actions. |
| `ShareHarveyLegalAIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Harvey Legal AI actions. |
| `UseHarveyLegalAIAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Harvey Legal AI actions. |
| `AWSEventsCentralAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using AWS Events Central connectors. |
| `CreateAndUpdateAWSEventsCentralAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update AWS Events Central actions. |
| `ShareAWSEventsCentralAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share AWS Events Central actions. |
| `UseAWSEventsCentralAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use AWS Events Central actions. |
| `TableauAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Tableau connectors. |
| `CreateAndUpdateTableauAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Tableau actions. |
| `ShareTableauAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Tableau actions. |
| `UseTableauAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Tableau actions. |
| `ClioAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Clio connectors. |
| `CreateAndUpdateClioAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Clio actions. |
| `ShareClioAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Clio actions. |
| `UseClioAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Clio actions. |
| `LegoraAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Legora connectors. |
| `CreateAndUpdateLegoraAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Legora actions. |
| `ShareLegoraAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Legora actions. |
| `UseLegoraAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Legora actions. |
| `MetaAdsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform actions using Meta Ads connectors. |
| `CreateAndUpdateMetaAdsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update Meta Ads actions. |
| `ShareMetaAdsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Meta Ads actions. |
| `UseMetaAdsAction` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Meta Ads actions. |
| `Topic` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform Topic-related actions. |
| `EditVisualWithQ` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to Edit Visual with AI |
| `BuildCalculatedFieldWithQ` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to Build Calculation with AI |
| `CreateDashboardExecutiveSummaryWithQ` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to Create Executive Summary |
| `Space` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform space-related actions. |
| `CreateSpaces` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create spaces. |
| `ShareSpaces` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share spaces with other users and groups. |
| `ChatAgent` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform chat-related actions. |
| `CreateChatAgents` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create chat agents. |
| `ShareChatAgents` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share chat agents with other users and groups. |
| `Research` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform research-related actions. |
| `SelfUpgradeUserRole` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to enable users to upgrade their user role. |
| `Extension` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform Extension-related actions. |
| `UseBrowserExtension` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Amazon Quick through the browser extension for Chrome, Firefox, and Edge. |
| `UseWordAddInExtension` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Amazon Quick through the Microsoft Word add-in. |
| `UseOutlookAddInExtension` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Amazon Quick through the Microsoft Outlook add-in. |
| `UseExcelAddInExtension` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Amazon Quick through the Microsoft Excel add-in. |
| `UsePowerpointAddInExtension` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use Amazon Quick through the Microsoft PowerPoint add-in. |
| `ManageSharedFolders` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, delete and view shared folders (both restricted and unrestricted), ability to add any asset to shared folders, and ability to share the folders.<br>Note: This does not prevent inheriting access to assets that others share with them through folder membership. |
| `GenerateAnalyses` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to generate analysis using AI |
| `Story` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform Story-related actions. |
| `Scenario` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to perform Scenario-related actions. |
| `Trigger` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to manage trigger-related settings for flows and automations. |
| `ScheduleTrigger` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, view, edit, delete, and run schedule triggers for flows and automations. |
| `InboundEmailTrigger` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, view, edit, delete, and run inbound email triggers for flows and automations. |
| `QuickEventTrigger` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, view, edit, delete, and run Quick event triggers for flows and automations. |
| `FileDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share file data sources. |
| `CreateFileDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create file data sources. |
| `UpdateFileDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update file data sources. |
| `ShareFileDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share file data sources. |
| `S3DataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Amazon S3 data sources. |
| `CreateS3DataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Amazon S3 data sources. |
| `UpdateS3DataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Amazon S3 data sources. |
| `ShareS3DataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon S3 data sources. |
| `S3AnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Amazon S3 Analytics data sources. |
| `CreateS3AnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Amazon S3 Analytics data sources. |
| `UpdateS3AnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Amazon S3 Analytics data sources. |
| `ShareS3AnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon S3 Analytics data sources. |
| `S3TablesDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Amazon S3 Tables data sources. |
| `CreateS3TablesDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Amazon S3 Tables data sources. |
| `UpdateS3TablesDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Amazon S3 Tables data sources. |
| `ShareS3TablesDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon S3 Tables data sources. |
| `AthenaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Amazon Athena data sources. |
| `CreateAthenaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Amazon Athena data sources. |
| `UpdateAthenaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Amazon Athena data sources. |
| `ShareAthenaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon Athena data sources. |
| `RdsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share auto-discovered Amazon RDS data sources. |
| `CreateRdsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create auto-discovered Amazon RDS data sources. |
| `UpdateRdsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update auto-discovered Amazon RDS data sources. |
| `ShareRdsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share auto-discovered Amazon RDS data sources. |
| `RedshiftAutoDiscoveredDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share auto-discovered Amazon Redshift data sources. |
| `CreateRedshiftAutoDiscoveredDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create auto-discovered Amazon Redshift data sources. |
| `UpdateRedshiftAutoDiscoveredDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update auto-discovered Amazon Redshift data sources. |
| `ShareRedshiftAutoDiscoveredDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share auto-discovered Amazon Redshift data sources. |
| `RedshiftManualDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share manually configured Amazon Redshift data sources. |
| `CreateRedshiftManualDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create manually configured Amazon Redshift data sources. |
| `UpdateRedshiftManualDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update manually configured Amazon Redshift data sources. |
| `ShareRedshiftManualDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share manually configured Amazon Redshift data sources. |
| `OpenSearchDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Amazon OpenSearch Service data sources. |
| `CreateOpenSearchDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Amazon OpenSearch Service data sources. |
| `UpdateOpenSearchDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Amazon OpenSearch Service data sources. |
| `ShareOpenSearchDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon OpenSearch Service data sources. |
| `TimestreamDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Amazon Timestream data sources. |
| `CreateTimestreamDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Amazon Timestream data sources. |
| `UpdateTimestreamDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Amazon Timestream data sources. |
| `ShareTimestreamDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon Timestream data sources. |
| `AuroraDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Amazon Aurora data sources. |
| `CreateAuroraDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Amazon Aurora data sources. |
| `UpdateAuroraDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Amazon Aurora data sources. |
| `ShareAuroraDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon Aurora data sources. |
| `MySqlDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share MySQL data sources. |
| `CreateMySqlDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create MySQL data sources. |
| `UpdateMySqlDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update MySQL data sources. |
| `ShareMySqlDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share MySQL data sources. |
| `PostgreSqlDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share PostgreSQL data sources. |
| `CreatePostgreSqlDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create PostgreSQL data sources. |
| `UpdatePostgreSqlDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update PostgreSQL data sources. |
| `SharePostgreSqlDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share PostgreSQL data sources. |
| `OracleDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Oracle data sources. |
| `CreateOracleDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Oracle data sources. |
| `UpdateOracleDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Oracle data sources. |
| `ShareOracleDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Oracle data sources. |
| `SqlServerDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share SQL Server data sources. |
| `CreateSqlServerDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create SQL Server data sources. |
| `UpdateSqlServerDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update SQL Server data sources. |
| `ShareSqlServerDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share SQL Server data sources. |
| `MariaDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share MariaDB data sources. |
| `CreateMariaDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create MariaDB data sources. |
| `UpdateMariaDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update MariaDB data sources. |
| `ShareMariaDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share MariaDB data sources. |
| `SnowflakeDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Snowflake data sources. |
| `CreateSnowflakeDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Snowflake data sources. |
| `UpdateSnowflakeDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Snowflake data sources. |
| `ShareSnowflakeDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Snowflake data sources. |
| `GoogleBigQueryDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Google BigQuery data sources. |
| `CreateGoogleBigQueryDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Google BigQuery data sources. |
| `UpdateGoogleBigQueryDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Google BigQuery data sources. |
| `ShareGoogleBigQueryDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google BigQuery data sources. |
| `DatabricksDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Databricks data sources. |
| `CreateDatabricksDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Databricks data sources. |
| `UpdateDatabricksDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Databricks data sources. |
| `ShareDatabricksDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Databricks data sources. |
| `StarburstDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Starburst data sources. |
| `CreateStarburstDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Starburst data sources. |
| `UpdateStarburstDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Starburst data sources. |
| `ShareStarburstDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Starburst data sources. |
| `TrinoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Trino data sources. |
| `CreateTrinoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Trino data sources. |
| `UpdateTrinoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Trino data sources. |
| `ShareTrinoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Trino data sources. |
| `ImpalaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Impala data sources. |
| `CreateImpalaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Impala data sources. |
| `UpdateImpalaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Impala data sources. |
| `ShareImpalaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Impala data sources. |
| `TeradataDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Teradata data sources. |
| `CreateTeradataDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Teradata data sources. |
| `UpdateTeradataDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Teradata data sources. |
| `ShareTeradataDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Teradata data sources. |
| `PrestoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Presto data sources. |
| `CreatePrestoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Presto data sources. |
| `UpdatePrestoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Presto data sources. |
| `SharePrestoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Presto data sources. |
| `SparkDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Spark data sources. |
| `CreateSparkDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Spark data sources. |
| `UpdateSparkDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Spark data sources. |
| `ShareSparkDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Spark data sources. |
| `ExasolDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Exasol data sources. |
| `CreateExasolDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Exasol data sources. |
| `UpdateExasolDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Exasol data sources. |
| `ShareExasolDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Exasol data sources. |
| `Db2DataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Db2 data sources. |
| `CreateDb2DataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Db2 data sources. |
| `UpdateDb2DataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Db2 data sources. |
| `ShareDb2DataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Db2 data sources. |
| `SapHanaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share SAP HANA data sources. |
| `CreateSapHanaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create SAP HANA data sources. |
| `UpdateSapHanaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update SAP HANA data sources. |
| `ShareSapHanaDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share SAP HANA data sources. |
| `DenodoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Denodo data sources. |
| `CreateDenodoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Denodo data sources. |
| `UpdateDenodoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Denodo data sources. |
| `ShareDenodoDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Denodo data sources. |
| `DremioDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Dremio data sources. |
| `CreateDremioDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Dremio data sources. |
| `UpdateDremioDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Dremio data sources. |
| `ShareDremioDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Dremio data sources. |
| `SalesforceDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Salesforce data sources. |
| `CreateSalesforceDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Salesforce data sources. |
| `UpdateSalesforceDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Salesforce data sources. |
| `ShareSalesforceDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Salesforce data sources. |
| `RadiantDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Amazon QuickSight data sources. |
| `CreateRadiantDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Amazon QuickSight data sources. |
| `UpdateRadiantDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Amazon QuickSight data sources. |
| `ShareRadiantDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon QuickSight data sources. |
| `PayPalDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share PayPal data sources. |
| `CreatePayPalDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create PayPal data sources. |
| `UpdatePayPalDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update PayPal data sources. |
| `SharePayPalDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share PayPal data sources. |
| `SquareDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Square data sources. |
| `CreateSquareDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Square data sources. |
| `UpdateSquareDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Square data sources. |
| `ShareSquareDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Square data sources. |
| `GitHubDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share GitHub data sources. |
| `CreateGitHubDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create GitHub data sources. |
| `UpdateGitHubDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update GitHub data sources. |
| `ShareGitHubDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share GitHub data sources. |
| `TwitterDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Twitter data sources. |
| `CreateTwitterDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Twitter data sources. |
| `UpdateTwitterDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Twitter data sources. |
| `ShareTwitterDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Twitter data sources. |
| `JiraDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Jira data sources. |
| `CreateJiraDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Jira data sources. |
| `UpdateJiraDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Jira data sources. |
| `ShareJiraDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Jira data sources. |
| `ServiceNowDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share ServiceNow data sources. |
| `CreateServiceNowDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create ServiceNow data sources. |
| `UpdateServiceNowDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update ServiceNow data sources. |
| `ShareServiceNowDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share ServiceNow data sources. |
| `AdobeAnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Adobe Analytics data sources. |
| `CreateAdobeAnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Adobe Analytics data sources. |
| `UpdateAdobeAnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Adobe Analytics data sources. |
| `ShareAdobeAnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Adobe Analytics data sources. |
| `GoogleAnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Google Analytics data sources. |
| `CreateGoogleAnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Google Analytics data sources. |
| `UpdateGoogleAnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Google Analytics data sources. |
| `ShareGoogleAnalyticsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google Analytics data sources. |
| `GoogleSheetsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Google Sheets data sources. |
| `CreateGoogleSheetsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Google Sheets data sources. |
| `UpdateGoogleSheetsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Google Sheets data sources. |
| `ShareGoogleSheetsDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Google Sheets data sources. |
| `DocumentDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Amazon DocumentDB data sources. |
| `CreateDocumentDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Amazon DocumentDB data sources. |
| `UpdateDocumentDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Amazon DocumentDB data sources. |
| `ShareDocumentDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon DocumentDB data sources. |
| `MongoDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share MongoDB data sources. |
| `CreateMongoDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create MongoDB data sources. |
| `UpdateMongoDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update MongoDB data sources. |
| `ShareMongoDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share MongoDB data sources. |
| `MongoAtlasDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share MongoDB Atlas data sources. |
| `CreateMongoAtlasDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create MongoDB Atlas data sources. |
| `UpdateMongoAtlasDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update MongoDB Atlas data sources. |
| `ShareMongoAtlasDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share MongoDB Atlas data sources. |
| `DynamoDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create, update, and share Amazon DynamoDB data sources. |
| `CreateDynamoDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create Amazon DynamoDB data sources. |
| `UpdateDynamoDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to update Amazon DynamoDB data sources. |
| `ShareDynamoDbDataSource` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share Amazon DynamoDB data sources. |
| `RemoteManagedBrowserAutomation` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to automate remote managed browser actions. |
| `BrowserAutomation` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to automate browser actions. |
| `EngramBuilder` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to build and manage engrams. |
| `KnowledgeMemory` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and access knowledge memory. |
| `CreateAndUpdateBrandKit` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to create and update brand kits. |
| `CodeExecution` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to execute code locally. |
| `ShareFlows` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share flows. |
| `ShareFlowsWithNamespace` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share flows with all users in the namespace. |
| `ImageGeneration` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to generate images. |
| `TaskManagement` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to manage tasks. |
| `QuickDesktop` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use desktop features. |
| `ChatNotifications` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to receive chat notifications. |
| `Skill` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use skills. |
| `ShareSkill` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share skills. |
| `ShareSkillWithNamespace` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share skills with all users in the namespace. |
| `Plugin` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use plugins. |
| `SharePlugin` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to share plugins. |
| `UseSmartApprovals` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use smart approvals. |
| `UseVoiceMode` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use voice mode. |
| `ManageTriggers` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to manage triggers. |
| `Briefing` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use briefings. |
| `ACPAgents` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to use coding agents. |
| `SetSkillDefaultInstall` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to publish skills that are installed by default for other users. |
| `SetSkillDefaultInstallForNamespace` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to publish skills that are installed by default for all users in the namespace. |
| `SetChatAgentDefaultInstall` | [CapabilityState](shapes-2.md#capabilitystate) | no |  | The ability to publish chat agents that are installed by default for other users. |

### CapabilityState

- Kind: enum
- The permission state of a capability in a custom permissions profile. Valid values:<br>- `DENY` – Amazon Quick denies this capability for users assigned to the profile.<br>- `ALLOW` – Amazon Quick grants this capability to users assigned to the profile. This value is only relevant when governance is enabled for the capability's category. Without governance, the default effect is always `ALLOW`. In a governed category, this value overrides the category-level deny-by-default behavior for that capability only.

| Value | Description |
|---|---|
| `DENY` |  |
| `ALLOW` |  |

### CapacityBytesRangeFilter

- Kind: structure
- A filter that matches users by total capacity range in bytes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minBytes` | long | no | range 1.. | The minimum capacity in bytes (inclusive). At least one of minBytes or maxBytes is required. |
| `maxBytes` | long | no | range 1.. | The maximum capacity in bytes (inclusive). At least one of minBytes or maxBytes is required. |

### CascadingControlConfiguration

- Kind: structure
- The values that are displayed in a control can be configured to only show values that are valid based on what's selected in other controls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceControls` | list<[CascadingControlSource](shapes-2.md#cascadingcontrolsource)> | no | length 0..200 | A list of source controls that determine the values that are used in the current control. |

### CascadingControlSource

- Kind: structure
- The source controls that are used in a `CascadingControlConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceSheetControlId` | string | no |  | The source sheet control ID of a `CascadingControlSource`. |
| `ColumnToMatch` | [ColumnIdentifier](shapes-2.md#columnidentifier) | no |  | The column identifier that determines which column to look up for the source sheet control. |

### CastColumnTypeOperation

- Kind: structure
- A transform operation that casts a column to a different type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | yes | length 1..128 | Column name. |
| `NewColumnType` | [ColumnDataType](shapes-2.md#columndatatype) | yes |  | New column data type. |
| `SubType` | [ColumnDataSubType](shapes-2.md#columndatasubtype) | no |  | The sub data type of the new column. Sub types are only available for decimal columns that are part of a SPICE dataset. |
| `Format` | string | no | length 0..32 | When casting a column from string to datetime type, you can supply a string in a format supported by Quick Sight to denote the source data format. |

### CategoricalAggregationFunction

- Kind: enum

| Value | Description |
|---|---|
| `COUNT` |  |
| `DISTINCT_COUNT` |  |

### CategoryDrillDownFilter

- Kind: structure
- The category drill down filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `CategoryValues` | list<string> | yes | length 0..100000 | A list of the string inputs that are the values of the category drill down filter. |

### CategoryFilterFunction

- Kind: enum

| Value | Description |
|---|---|
| `EXACT` |  |
| `CONTAINS` |  |

### CategoryFilterMatchOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `DOES_NOT_EQUAL` |  |
| `CONTAINS` |  |
| `DOES_NOT_CONTAIN` |  |
| `STARTS_WITH` |  |
| `ENDS_WITH` |  |

### CategoryFilterSelectAllOptions

- Kind: enum

| Value | Description |
|---|---|
| `FILTER_ALL_VALUES` |  |

### CategoryFilterType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOM_FILTER` |  |
| `CUSTOM_FILTER_LIST` |  |
| `FILTER_LIST` |  |

### CellValueSynonym

- Kind: structure
- A structure that represents the cell value synonym.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CellValue` | string | no | length 0..256; sensitive | The cell value. |
| `Synonyms` | list<string> | no |  | Other names or aliases for the cell value. |

### ClientCredentialsDetails

- Kind: union
- Details for OAuth 2.0 client credentials grant authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientCredentialsGrantDetails` | [ClientCredentialsGrantDetails](shapes-2.md#clientcredentialsgrantdetails) | no |  | The OAuth2 client credentials grant configuration details for authentication. |

### ClientCredentialsGrantDetails

- Kind: structure
- Configuration details for OAuth2 client credentials grant flow, including client ID, client secret, token endpoint, and optional scopes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 0..1024 | The client identifier issued to the client during the registration process with the authorization server. |
| `ClientSecret` | string | yes | length 0..2048; sensitive | The client secret issued to the client during the registration process with the authorization server. |
| `TokenEndpoint` | string | yes | length 1..8192; pattern `^https://` | The authorization server endpoint used to obtain access tokens via the client credentials grant flow. |

### ClientCredentialsGrantMetadata

- Kind: structure
- Configuration for OAuth 2.0 client credentials grant authentication, including client ID, client secret, token endpoint, and optional scopes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseEndpoint` | string | yes | length 1..8192; pattern `^https://` | The base endpoint URL for the external service. |
| `ClientCredentialsSource` | [ClientCredentialsSource](shapes-2.md#clientcredentialssource) | no |  | The source of the client credentials configuration. |
| `ClientCredentialsDetails` | [ClientCredentialsDetails](shapes-2.md#clientcredentialsdetails) | no |  | The detailed client credentials configuration including client ID, client secret, and token endpoint. |

### ClientCredentialsSource

- Kind: enum

| Value | Description |
|---|---|
| `PLAIN_CREDENTIALS` |  |

### ClientSecretSourceType

- Kind: enum
- The source of a client secret. The only valid value is `IDP_PROVIDED`: Your IdP issued the secret value, and you store it in Amazon Web Services Secrets Manager.

| Value | Description |
|---|---|
| `IDP_PROVIDED` |  |

### CollectiveConstant

- Kind: structure
- A structure that represents a collective constant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValueList` | list<string> | no |  | A list of values for the collective constant. |

### CollectiveConstantEntry

- Kind: structure
- The definition for a `CollectiveConstantEntry`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConstantType` | [ConstantType](shapes-2.md#constanttype) | no |  | The `ConstantType` of a `CollectiveConstantEntry`. |
| `Value` | string | no | length 0..1024 | The value of a `CollectiveConstantEntry`. |

### ColorFillType

- Kind: enum

| Value | Description |
|---|---|
| `DISCRETE` |  |
| `GRADIENT` |  |

### ColumnDataRole

- Kind: enum

| Value | Description |
|---|---|
| `DIMENSION` |  |
| `MEASURE` |  |

### ColumnDataSubType

- Kind: enum

| Value | Description |
|---|---|
| `FLOAT` |  |
| `FIXED` |  |

### ColumnDataType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `INTEGER` |  |
| `DECIMAL` |  |
| `DATETIME` |  |

### ColumnDescription

- Kind: structure
- Metadata that contains a description for a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no | length 0..500; sensitive | The text of a description for a column. |

### ColumnGroupColumnSchema

- Kind: structure
- A structure describing the name, data type, and geographic role of the columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the column group's column schema. |

### ColumnGroupSchema

- Kind: structure
- The column group schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the column group schema. |
| `ColumnGroupColumnSchemaList` | list<[ColumnGroupColumnSchema](shapes-2.md#columngroupcolumnschema)> | no | length 0..500 | A structure containing the list of schemas for column group columns. |

### ColumnIdentifier

- Kind: structure
- A column of a data set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetIdentifier` | string | no | length 0..2048; model default `""` | The data set that the column belongs to. |
| `TopicIdentifier` | string | no | length 1..2048 | The topic that the column belongs to. |
| `ColumnName` | string | yes | length 1..128 | The name of the column. |

### ColumnLevelPermissionRule

- Kind: structure
- A rule defined to grant access on one or more restricted columns. Each dataset can have multiple rules. To create a restricted column, you add it to one or more rules. Each rule must contain at least one column and at least one user or group. To be able to see a restricted column, a user or group needs to be added to a rule for that column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principals` | list<string> | no | length 1..100 | An array of Amazon Resource Names (ARNs) for Quick Sight users or groups. |
| `ColumnNames` | list<string> | no | length 1.. | An array of column names. |

### ColumnOrderingType

- Kind: enum

| Value | Description |
|---|---|
| `GREATER_IS_BETTER` |  |
| `LESSER_IS_BETTER` |  |
| `SPECIFIED` |  |

### ColumnRole

- Kind: enum

| Value | Description |
|---|---|
| `DIMENSION` |  |
| `MEASURE` |  |

### ColumnSchema

- Kind: structure
- The column schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the column schema. |
| `DataType` | string | no |  | The data type of the column schema. |
| `GeographicRole` | string | no |  | The geographic role of the column schema. |

### ColumnTagName

- Kind: enum

| Value | Description |
|---|---|
| `COLUMN_GEOGRAPHIC_ROLE` |  |
| `COLUMN_DESCRIPTION` |  |

### ColumnToUnpivot

- Kind: structure
- Specifies a column to be unpivoted, transforming it from a column into rows with associated values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | no | length 1..128 | The name of the column to unpivot from the source data. |
| `NewValue` | string | no | length 0..2047 | The value to assign to this column in the unpivoted result, typically the column name or a descriptive label. |

### CommitMode

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `MANUAL` |  |

### ComparisonMethod

- Kind: enum

| Value | Description |
|---|---|
| `DIFFERENCE` |  |
| `PERCENT_DIFFERENCE` |  |
| `PERCENT` |  |

### ComparisonMethodType

- Kind: enum

| Value | Description |
|---|---|
| `DIFF` |  |
| `PERC_DIFF` |  |
| `DIFF_AS_PERC` |  |
| `POP_CURRENT_DIFF_AS_PERC` |  |
| `POP_CURRENT_DIFF` |  |
| `POP_OVERTIME_DIFF_AS_PERC` |  |
| `POP_OVERTIME_DIFF` |  |
| `PERCENT_OF_TOTAL` |  |
| `RUNNING_SUM` |  |
| `MOVING_AVERAGE` |  |

### ComparisonOperator

- Kind: enum

| Value | Description |
|---|---|
| `StringEquals` |  |
| `StringLike` |  |

### ConcurrentUpdatingException

- Kind: structure (error, server, HTTP 500)
- A resource is already in a state that indicates an operation is happening that must complete before a new update can be applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  |  |

### ConditionalFormattingIconDisplayConfiguration

- Kind: structure
- Determines the icon display configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IconDisplayOption` | [ConditionalFormattingIconDisplayOption](shapes-2.md#conditionalformattingicondisplayoption) | no |  | Determines the icon display configuration. |

### ConditionalFormattingIconDisplayOption

- Kind: enum

| Value | Description |
|---|---|
| `ICON_ONLY` |  |

### ConditionalFormattingIconSet

- Kind: structure
- Formatting configuration for icon set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..4096; sensitive | The expression that determines the formatting configuration for the icon set. |
| `IconSetType` | [ConditionalFormattingIconSetType](shapes-2.md#conditionalformattingiconsettype) | no |  | Determines the icon set type. |

### ConditionalFormattingIconSetType

- Kind: enum

| Value | Description |
|---|---|
| `PLUS_MINUS` |  |
| `CHECK_X` |  |
| `THREE_COLOR_ARROW` |  |
| `THREE_GRAY_ARROW` |  |
| `CARET_UP_MINUS_DOWN` |  |
| `THREE_SHAPE` |  |
| `THREE_CIRCLE` |  |
| `FLAGS` |  |
| `BARS` |  |
| `FOUR_COLOR_ARROW` |  |
| `FOUR_GRAY_ARROW` |  |

### ConditionalFormattingSolidColor

- Kind: structure
- Formatting configuration for solid color.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..4096; sensitive | The expression that determines the formatting configuration for solid color. |
| `Color` | string | no | pattern `^#[A-F0-9]{6}$` | Determines the color. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting a resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### ConfluenceParameters

- Kind: structure
- The parameters that are required to connect to a Confluence data source

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfluenceUrl` | string | yes | length 1..1024 | The URL of the Confluence site to connect to. |

### ConnectionAuthType

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `API_KEY` |  |
| `OAUTH2_CLIENT_CREDENTIALS` |  |
| `NONE` |  |
| `IAM` |  |
| `OAUTH2_AUTHORIZATION_CODE` |  |

### ConstantType

- Kind: enum

| Value | Description |
|---|---|
| `SINGULAR` |  |
| `RANGE` |  |
| `COLLECTIVE` |  |

### ContributionAnalysisDefault

- Kind: structure
- The contribution analysis visual display for a line, pie, or bar chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MeasureFieldId` | string | yes | length 1..512 | The measure field that is used in the contribution analysis. |
| `ContributorDimensions` | list<[ColumnIdentifier](shapes-2.md#columnidentifier)> | yes | length 1..4 | The dimensions columns that are used in the contribution analysis, usually a list of `ColumnIdentifiers`. |

### ContributionAnalysisDirection

- Kind: enum

| Value | Description |
|---|---|
| `INCREASE` |  |
| `DECREASE` |  |
| `NEUTRAL` |  |

### ContributionAnalysisFactor

- Kind: structure
- The definition for the `ContributionAnalysisFactor`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | string | no | length 0..256 | The field name of the `ContributionAnalysisFactor`. |

### ContributionAnalysisSortType

- Kind: enum

| Value | Description |
|---|---|
| `ABSOLUTE_DIFFERENCE` |  |
| `CONTRIBUTION_PERCENTAGE` |  |
| `DEVIATION_FROM_EXPECTED` |  |
| `PERCENTAGE_DIFFERENCE` |  |

### ControlSortDirection

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |
| `USER_DEFINED_ORDER` |  |

### ControlTitleFormatText

- Kind: structure
- The title format text configuration for a sheet control. This is a tagged union type. Specify either `PlainText` or `RichText`, but not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlainText` | string | no | length 1..2048 | The plain text format of the title text. |
| `RichText` | string | no | length 1..4096 | The rich text format of the title text. |

### Coordinate

- Kind: structure
- The preference coordinate for the geocode preference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Latitude` | double | yes | range -90.0..90.0 | The latitude coordinate value for the geocode preference. |
| `Longitude` | double | yes | range -180.0..180.0 | The longitude coordinate value for the geocode preference. |

### CredentialStatus

- Kind: enum

| Value | Description |
|---|---|
| `CONNECTED` |  |
| `AUTH_FAILED` |  |
| `NOT_VERIFIED` |  |

### CrossDatasetTypes

- Kind: enum

| Value | Description |
|---|---|
| `ALL_DATASETS` |  |
| `SINGLE_DATASET` |  |

### CustomConnectionParameters

- Kind: structure
- The parameters that are required to connect to a custom connection data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionType` | string | no |  | The type of custom connector. |

### CustomContentImageScalingConfiguration

- Kind: enum

| Value | Description |
|---|---|
| `FIT_TO_HEIGHT` |  |
| `FIT_TO_WIDTH` |  |
| `DO_NOT_SCALE` |  |
| `SCALE_TO_VISUAL` |  |

### CustomContentType

- Kind: enum

| Value | Description |
|---|---|
| `IMAGE` |  |
| `OTHER_EMBEDDED_CONTENT` |  |

### CustomInstructions

- Kind: structure
- Instructions that provide additional guidance and context for response generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomInstructionsString` | string | yes | length 0..50000; sensitive | A text field for providing additional guidance or context for response generation. |

### CustomNarrativeOptions

- Kind: structure
- The custom narrative options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Narrative` | string | yes | length 0..150000 | The string input of custom narrative. |

### CustomParameterValues

- Kind: structure
- The customized parameter values.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringValues` | list<string> | no | length 0..50000 | A list of string-type parameter values. |
| `IntegerValues` | list<long> | no | length 0..50000 | A list of integer-type parameter values. |
| `DecimalValues` | list<double> | no | length 0..50000 | A list of decimal-type parameter values. |
| `DateTimeValues` | list<timestamp> | no | length 0..50000 | A list of datetime-type parameter values. |

### CustomPromptInputParameters

- Kind: structure
- The parameters for configuring a custom prompt for an agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResponseLength` | string | no | length 5..350000; pattern `^[\s\S]*$`; sensitive | Instructions for the desired response length. |
| `OutputStyle` | string | no | length 5..350000; pattern `^[\s\S]*$`; sensitive | Instructions for the desired output style. |
| `Identity` | string | no | length 5..350000; pattern `^[\s\S]*$`; sensitive | Instructions that define the agent's identity and persona. |
| `Tone` | string | no | length 5..350000; pattern `^[\s\S]*$`; sensitive | Instructions for the desired tone of responses. |
| `CustomInstructions` | string | no | length 5..350000; pattern `^[\s\S]*$`; sensitive | Custom instructions for the agent's behavior. |

### CustomPromptInterface

- Kind: structure
- The custom prompt interface configuration that defines how an agent's prompt is configured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelProfileId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the model profile. |
| `SubscriptionId` | string | yes | length 32..32; pattern `^[a-z0-9]+$` | The subscription identifier. |
| `QbsAwsAccountId` | string | yes | length 15..15; pattern `^QBS[0-9]{12}$` | The Amazon Web Services account ID for the Q Business service. |
| `ResponseLength` | string | no | length 5..350000; pattern `^[\s\S]*$`; sensitive | Instructions for the desired response length. |
| `OutputStyle` | string | no | length 5..350000; pattern `^[\s\S]*$`; sensitive | Instructions for the desired output style. |
| `Identity` | string | no | length 5..350000; pattern `^[\s\S]*$`; sensitive | Instructions that define the agent's identity and persona. |
| `Tone` | string | no | length 5..350000; pattern `^[\s\S]*$`; sensitive | Instructions for the desired tone of responses. |
| `CustomInstructions` | string | no | length 5..350000; pattern `^[\s\S]*$`; sensitive | Custom instructions for the agent's behavior. |
| `promptSummary` | string | no | sensitive | A summary of the custom prompt configuration. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
