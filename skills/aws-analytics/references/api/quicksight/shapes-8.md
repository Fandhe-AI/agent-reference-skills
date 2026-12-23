---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 8/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L77982-L77992 (shape `TableFieldIconSetType`, lines 77982-77992 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#TableFieldIconSetType": {
      "type": "enum",
      "members": {
        "LINK": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "LINK"
          }
        }
      }
    },
```

## Options / Props

### AggregationPartitionBy

- Kind: structure
- The definition of an `AggregationPartitionBy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | string | no | length 0..256 | The field Name for an `AggregationPartitionBy`. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The `TimeGranularity` for an `AggregationPartitionBy`. |

### AnalysisDefaults

- Kind: structure
- The configuration for default analysis settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultNewSheetConfiguration` | [DefaultNewSheetConfiguration](shapes-8.md#defaultnewsheetconfiguration) | yes |  | The configuration for default new sheet settings. |

### Anchor

- Kind: structure
- The definition of the Anchor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnchorType` | [AnchorType](shapes-1.md#anchortype) | no |  | The `AnchorType` for the Anchor. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The `TimeGranularity` of the Anchor. |
| `Offset` | integer | no | model default `0` | The offset of the Anchor. |

### AssetBundleImportJobAnalysisOverrideTags

- Kind: structure
- An object that contains a list of tags to be assigned to a list of analysis IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnalysisIds` | list<string> | yes | length 1..50 | A list of analysis IDs that you want to apply overrides to. You can use `*` to override all analyses in this asset bundle. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | yes | length 1..200 | A list of tags for the analyses that you want to apply overrides to. |

### AssetBundleImportJobDashboardOverrideTags

- Kind: structure
- An object that contains a list of tags to be assigned to a list of dashboard IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardIds` | list<string> | yes | length 1..50 | A list of dashboard IDs that you want to apply overrides to. You can use `*` to override all dashboards in this asset bundle. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | yes | length 1..200 | A list of tags for the dashboards that you want to apply overrides to. |

### AssetBundleImportJobDataSetOverrideTags

- Kind: structure
- An object that contains a list of tags to be assigned to a list of dataset IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetIds` | list<string> | yes | length 1..50 | A list of dataset IDs that you want to apply overrides to. You can use `*` to override all datasets in this asset bundle. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | yes | length 1..200 | A list of tags for the datasets that you want to apply overrides to. |

### AssetBundleImportJobDataSourceOverrideTags

- Kind: structure
- An object that contains a list of tags to be assigned to a list of data source IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceIds` | list<string> | yes | length 1..50 | A list of data source IDs that you want to apply overrides to. You can use `*` to override all data sources in this asset bundle. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | yes | length 1..200 | A list of tags for the data source that you want to apply overrides to. |

### AssetBundleImportJobFolderOverrideTags

- Kind: structure
- An object that contains a list of tags to be assigned to a list of folder IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FolderIds` | list<string> | yes | length 1..50 | A list of folder IDs that you want to apply overrides to. You can use `*` to override all folders in this asset bundle. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | yes | length 1..200 | A list of tags for the folders that you want to apply overrides to. |

### AssetBundleImportJobOverrideTags

- Kind: structure
- A structure that contains the override tag configuration that modify the tags that are assigned to specified resources before the resource is imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VPCConnections` | list<[AssetBundleImportJobVPCConnectionOverrideTags](shapes-8.md#assetbundleimportjobvpcconnectionoverridetags)> | no | length 1..5 | A list of tag overrides for any `VPCConnection` resources that are present in the asset bundle that is imported. |
| `DataSources` | list<[AssetBundleImportJobDataSourceOverrideTags](shapes-8.md#assetbundleimportjobdatasourceoverridetags)> | no | length 1..5 | A list of tag overrides for any `DataSource` resources that are present in the asset bundle that is imported. |
| `DataSets` | list<[AssetBundleImportJobDataSetOverrideTags](shapes-8.md#assetbundleimportjobdatasetoverridetags)> | no | length 1..5 | A list of tag overrides for any `DataSet` resources that are present in the asset bundle that is imported. |
| `Themes` | list<[AssetBundleImportJobThemeOverrideTags](shapes-8.md#assetbundleimportjobthemeoverridetags)> | no | length 1..5 | A list of tag overrides for any `Theme` resources that are present in the asset bundle that is imported. |
| `Analyses` | list<[AssetBundleImportJobAnalysisOverrideTags](shapes-8.md#assetbundleimportjobanalysisoverridetags)> | no | length 1..5 | A list of tag overrides for any `Analysis` resources that are present in the asset bundle that is imported. |
| `Dashboards` | list<[AssetBundleImportJobDashboardOverrideTags](shapes-8.md#assetbundleimportjobdashboardoverridetags)> | no | length 1..5 | A list of tag overrides for any `Dashboard` resources that are present in the asset bundle that is imported. |
| `Folders` | list<[AssetBundleImportJobFolderOverrideTags](shapes-8.md#assetbundleimportjobfolderoverridetags)> | no | length 1..5 | A list of tag overrides for any `Folder` resources that are present in the asset bundle that is imported. |
| `TopicsV2` | list<[AssetBundleImportJobTopicV2OverrideTags](shapes-8.md#assetbundleimportjobtopicv2overridetags)> | no | length 1..5 | A list of tag overrides for any `Topic` resources that are present in the asset bundle that is imported. |

### AssetBundleImportJobThemeOverrideTags

- Kind: structure
- An object that contains a list of tags to be assigned to a list of theme IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThemeIds` | list<string> | yes | length 1..50 | A list of theme IDs that you want to apply overrides to. You can use `*` to override all themes in this asset bundle. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | yes | length 1..200 | A list of tags for the themes that you want to apply overrides to. |

### AssetBundleImportJobTopicV2OverrideTags

- Kind: structure
- An object that contains a list of tags to be assigned to a list of topic IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicIds` | list<string> | yes | length 1..50 | A list of topic IDs that you want to apply overrides to. You can use `*` to override all topics in this asset bundle. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | yes | length 1..200 | A list of tags for the topics that you want to apply overrides to. |

### AssetBundleImportJobVPCConnectionOverrideTags

- Kind: structure
- An object that contains a list of tags to be assigned to a list of VPC connection IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VPCConnectionIds` | list<string> | yes | length 1..50 | A list of VPC connection IDs that you want to apply overrides to. You can use `*` to override all VPC connections in this asset bundle. |
| `Tags` | list<[Tag](shapes-8.md#tag)> | yes | length 1..200 | A list of tags for the VPC connections that you want to apply overrides to. |

### ColorsConfiguration

- Kind: structure
- The color configurations for a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomColors` | list<[CustomColor](shapes-8.md#customcolor)> | no | length 0..50 | A list of up to 50 custom colors. |

### CustomActionFilterOperation

- Kind: structure
- The filter operation that filters data included in a visual or in an entire sheet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectedFieldsConfiguration` | [FilterOperationSelectedFieldsConfiguration](shapes-7.md#filteroperationselectedfieldsconfiguration) | yes |  | The configuration that chooses the fields to be filtered. |
| `TargetVisualsConfiguration` | [FilterOperationTargetVisualsConfiguration](shapes-8.md#filteroperationtargetvisualsconfiguration) | yes |  | The configuration that chooses the target visuals to be filtered. |

### CustomColor

- Kind: structure
- Determines the color that's applied to a particular data value in a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldValue` | string | no | length 0..2048; sensitive | The data value that the color is applied to. |
| `Color` | string | yes | pattern `^#[A-F0-9]{6}$` | The color that is applied to the data value. |
| `SpecialValue` | [SpecialValue](shapes-8.md#specialvalue) | no |  | The value of a special data value. |

### DataPathColor

- Kind: structure
- The color map that determines the color options for a particular element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Element` | [DataPathValue](shapes-6.md#datapathvalue) | yes |  | The element that the color needs to be applied to. |
| `Color` | string | yes | pattern `^#[A-F0-9]{6}$` | The color that needs to be applied to the element. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The time granularity of the field that the color needs to be applied to. |

### DataSetSummary

- Kind: structure
- Dataset summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the dataset. |
| `DataSetId` | string | no |  | The ID of the dataset. |
| `Name` | string | no | length 1..128 | A display name for the dataset. |
| `CreatedTime` | timestamp | no |  | The time that this dataset was created. |
| `LastUpdatedTime` | timestamp | no |  | The last time that this dataset was updated. |
| `ImportMode` | [DataSetImportMode](shapes-3.md#datasetimportmode) | no |  | A value that indicates whether you want to import the data into SPICE. |
| `RowLevelPermissionDataSet` | [RowLevelPermissionDataSet](shapes-8.md#rowlevelpermissiondataset) | no |  | The row-level security configuration for the dataset in the legacy data preparation experience. |
| `RowLevelPermissionDataSetMap` | map<string, [RowLevelPermissionDataSet](shapes-8.md#rowlevelpermissiondataset)> | no |  | The row-level security configuration for the dataset in the new data preparation experience. |
| `RowLevelPermissionTagConfigurationApplied` | boolean | no | model default `false` | Whether or not the row level permission tags are applied. |
| `ColumnLevelPermissionRulesApplied` | boolean | no | model default `false` | A value that indicates if the dataset has column level permission configured. |
| `UseAs` | [DataSetUseAs](shapes-3.md#datasetuseas) | no |  | The usage of the dataset. |

### DatasetParameter

- Kind: structure
- A parameter that is created in a dataset. The parameter can be a string, integer, decimal, or datetime data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringDatasetParameter` | [StringDatasetParameter](shapes-8.md#stringdatasetparameter) | no |  | A string parameter that is created in the dataset. |
| `DecimalDatasetParameter` | [DecimalDatasetParameter](shapes-3.md#decimaldatasetparameter) | no |  | A decimal parameter that is created in the dataset. |
| `IntegerDatasetParameter` | [IntegerDatasetParameter](shapes-5.md#integerdatasetparameter) | no |  | An integer parameter that is created in the dataset. |
| `DateTimeDatasetParameter` | [DateTimeDatasetParameter](shapes-8.md#datetimedatasetparameter) | no |  | A date time parameter that is created in the dataset. |

### DateTimeDatasetParameter

- Kind: structure
- A date time parameter for a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | An identifier for the parameter that is created in the dataset. |
| `Name` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the date time parameter that is created in the dataset. |
| `ValueType` | [DatasetParameterValueType](shapes-3.md#datasetparametervaluetype) | yes |  | The value type of the dataset parameter. Valid values are `single value` or `multi value`. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The time granularity of the date time parameter. |
| `DefaultValues` | [DateTimeDatasetParameterDefaultValues](shapes-3.md#datetimedatasetparameterdefaultvalues) | no |  | A list of default values for a given date time parameter. This structure only accepts static values. |

### DateTimeHierarchy

- Kind: structure
- The option that determines the hierarchy of any `DateTime` fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HierarchyId` | string | yes | length 1..512 | The hierarchy ID of the `DateTime` hierarchy. |
| `DrillDownFilters` | list<[DrillDownFilter](shapes-8.md#drilldownfilter)> | no | length 0..10 | The option that determines the drill down filters for the `DateTime` hierarchy. |

### DefaultNewSheetConfiguration

- Kind: structure
- The configuration for default new sheet settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InteractiveLayoutConfiguration` | [DefaultInteractiveLayoutConfiguration](shapes-6.md#defaultinteractivelayoutconfiguration) | no |  | The options that determine the default settings for interactive layout configuration. |
| `PaginatedLayoutConfiguration` | [DefaultPaginatedLayoutConfiguration](shapes-8.md#defaultpaginatedlayoutconfiguration) | no |  | The options that determine the default settings for a paginated layout configuration. |
| `SheetContentType` | [SheetContentType](shapes-7.md#sheetcontenttype) | no |  | The option that determines the sheet content type. |

### DefaultPaginatedLayoutConfiguration

- Kind: structure
- The options that determine the default settings for a paginated layout configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SectionBased` | [DefaultSectionBasedLayoutConfiguration](shapes-8.md#defaultsectionbasedlayoutconfiguration) | no |  | The options that determine the default settings for a section-based layout configuration. |

### DefaultSectionBasedLayoutConfiguration

- Kind: structure
- The options that determine the default settings for a section-based layout configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CanvasSizeOptions` | [SectionBasedLayoutCanvasSizeOptions](shapes-8.md#sectionbasedlayoutcanvassizeoptions) | yes |  | Determines the screen canvas size options for a section-based layout. |

### DrillDownFilter

- Kind: structure
- The drill down filter for the column hierarchies.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumericEqualityFilter` | [NumericEqualityDrillDownFilter](shapes-5.md#numericequalitydrilldownfilter) | no |  | The numeric equality type drill down filter. This filter is used for number type columns. |
| `CategoryFilter` | [CategoryDrillDownFilter](shapes-2.md#categorydrilldownfilter) | no |  | The category type drill down filter. This filter is used for string type columns. |
| `TimeRangeFilter` | [TimeRangeDrillDownFilter](shapes-8.md#timerangedrilldownfilter) | no |  | The time range drill down filter. This filter is used for date time columns. |

### ExplicitHierarchy

- Kind: structure
- The option that determines the hierarchy of the fields that are built within a visual's field wells. These fields can't be duplicated to other visuals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HierarchyId` | string | yes | length 1..512 | The hierarchy ID of the explicit hierarchy. |
| `Columns` | list<[ColumnIdentifier](shapes-2.md#columnidentifier)> | yes | length 2..10 | The list of columns that define the explicit hierarchy. |
| `DrillDownFilters` | list<[DrillDownFilter](shapes-8.md#drilldownfilter)> | no | length 0..10 | The option that determines the drill down filters for the explicit hierarchy. |

### FailedSpaceResourceOperation

- Kind: structure
- A resource operation that failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [SpaceQuickSightResourceType](shapes-8.md#spacequicksightresourcetype) | yes |  | The type of the resource. |
| `ResourceDetails` | [SpaceQuickSightResourceDetails](shapes-7.md#spacequicksightresourcedetails) | no |  | The details of the resource. |
| `ErrorMessage` | string | yes |  | The error message that describes why the operation failed. |

### FilterOperationTargetVisualsConfiguration

- Kind: structure
- The configuration of target visuals that you want to be filtered.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SameSheetTargetVisualConfiguration` | [SameSheetTargetVisualConfiguration](shapes-8.md#samesheettargetvisualconfiguration) | no |  | The configuration of the same-sheet target visuals that you want to be filtered. |

### FlowDetail

- Kind: structure
- The full details of a flow, including its definition specifying the steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the flow. |
| `FlowId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow. |
| `Name` | string | yes | length 1..128 | The display name of the flow. |
| `Description` | string | no | length 0..1024 | The description of the flow. |
| `PublishState` | [FlowPublishState](shapes-4.md#flowpublishstate) | yes |  | The publish state of the flow. Valid values are `DRAFT`, `PUBLISHED`, or `PENDING_APPROVAL`. |
| `CreatedTime` | timestamp | yes |  | The time this flow was created. |
| `CreatedBy` | string | no |  | The identifier of the principal who created the flow. |
| `LastUpdatedTime` | timestamp | no |  | The last time this flow was modified. |
| `LastUpdatedBy` | string | no |  | The identifier of the last principal who updated the flow. |
| `FlowDefinition` | document | yes | sensitive | The definition of the flow, specifying the steps and configurations. This is the flow definition in Quick Flow's internal format. The format is subject to change. |
| `StepAliases` | list<[StepAliasMapping](shapes-8.md#stepaliasmapping)> | no |  | A list of step alias mappings for the flow. |

### GlobalTableBorderOptions

- Kind: structure
- Determines the border options for a table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UniformBorder` | [TableBorderOptions](shapes-8.md#tableborderoptions) | no |  | Determines the options for uniform border. |
| `SideSpecificBorder` | [TableSideBorderOptions](shapes-8.md#tablesideborderoptions) | no |  | Determines the options for side specific border. |

### ImageStaticFile

- Kind: structure
- A static file that contains an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticFileId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the static file that contains an image. |
| `Source` | [StaticFileSource](shapes-8.md#staticfilesource) | no |  | The source of the image static file. |

### Parameters

- Kind: structure
- A list of Quick Sight parameters and the list's override values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringParameters` | list<[StringParameter](shapes-8.md#stringparameter)> | no | length 0..100 | The parameters that have a data type of string. |
| `IntegerParameters` | list<[IntegerParameter](shapes-5.md#integerparameter)> | no | length 0..100 | The parameters that have a data type of integer. |
| `DecimalParameters` | list<[DecimalParameter](shapes-3.md#decimalparameter)> | no | length 0..100 | The parameters that have a data type of decimal. |
| `DateTimeParameters` | list<[DateTimeParameter](shapes-3.md#datetimeparameter)> | no | length 0..100 | The parameters that have a data type of date-time. |

### PivotTableCellConditionalFormatting

- Kind: structure
- The cell conditional formatting option for a pivot table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field ID of the cell for conditional formatting. |
| `TextFormat` | [TextConditionalFormat](shapes-8.md#textconditionalformat) | no |  | The text format of the cell for conditional formatting. |
| `Scope` | [PivotTableConditionalFormattingScope](shapes-6.md#pivottableconditionalformattingscope) | no |  | The scope of the cell for conditional formatting. |
| `Scopes` | list<[PivotTableConditionalFormattingScope](shapes-6.md#pivottableconditionalformattingscope)> | no | length 0..3 | A list of cell scopes for conditional formatting. |

### PivotTableConditionalFormatting

- Kind: structure
- The conditional formatting for a `PivotTableVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionalFormattingOptions` | list<[PivotTableConditionalFormattingOption](shapes-8.md#pivottableconditionalformattingoption)> | no | length 0..500 | Conditional formatting options for a `PivotTableVisual`. |

### PivotTableConditionalFormattingOption

- Kind: structure
- Conditional formatting options for a `PivotTableVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cell` | [PivotTableCellConditionalFormatting](shapes-8.md#pivottablecellconditionalformatting) | no |  | The cell conditional formatting option for a pivot table. |

### RegisteredUserConsoleFeatureConfigurations

- Kind: structure
- The feature configurations of an embedded Amazon Quick Sight console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatePersistence` | [StatePersistenceConfigurations](shapes-8.md#statepersistenceconfigurations) | no |  | The state persistence configurations of an embedded Amazon Quick Sight console. |
| `SharedView` | [SharedViewConfigurations](shapes-7.md#sharedviewconfigurations) | no |  | The shared view settings of an embedded dashboard. |
| `AmazonQInQuickSight` | [AmazonQInQuickSightConsoleConfigurations](shapes-4.md#amazonqinquicksightconsoleconfigurations) | no |  | The Amazon Q configurations of an embedded Amazon Quick Sight console. |
| `Schedules` | [SchedulesConfigurations](shapes-7.md#schedulesconfigurations) | no |  | The schedules configuration for an embedded Quick Sight dashboard. |
| `RecentSnapshots` | [RecentSnapshotsConfigurations](shapes-6.md#recentsnapshotsconfigurations) | no |  | The recent snapshots configuration for an embedded Quick Sight dashboard. |
| `ThresholdAlerts` | [ThresholdAlertsConfigurations](shapes-8.md#thresholdalertsconfigurations) | no |  | The threshold alerts configuration for an embedded Quick Sight dashboard. |
| `DashboardCustomizationSummary` | [DashboardCustomizationSummaryConfigurations](shapes-3.md#dashboardcustomizationsummaryconfigurations) | no |  | The dashboard customization summary configuration for an embedded Quick Sight console. |

### RegisteredUserDashboardEmbeddingConfiguration

- Kind: structure
- Information about the dashboard you want to embed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialDashboardId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The dashboard ID for the dashboard that you want the user to see first. This ID is included in the output URL. When the URL in response is accessed, Amazon Quick Sight renders this dashboard if the user has permissions to view it.<br>If the user does not have permission to view this dashboard, they see a permissions error message. |
| `FeatureConfigurations` | [RegisteredUserDashboardFeatureConfigurations](shapes-8.md#registereduserdashboardfeatureconfigurations) | no |  | The feature configurations of an embbedded Amazon Quick Sight dashboard. |

### RegisteredUserDashboardFeatureConfigurations

- Kind: structure
- The feature configuration for an embedded dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatePersistence` | [StatePersistenceConfigurations](shapes-8.md#statepersistenceconfigurations) | no |  | The state persistence settings of an embedded dashboard. |
| `Bookmarks` | [BookmarksConfigurations](shapes-1.md#bookmarksconfigurations) | no |  | The bookmarks configuration for an embedded dashboard in Amazon Quick Sight. |
| `SharedView` | [SharedViewConfigurations](shapes-7.md#sharedviewconfigurations) | no |  | The shared view settings of an embedded dashboard. |
| `AmazonQInQuickSight` | [AmazonQInQuickSightDashboardConfigurations](shapes-3.md#amazonqinquicksightdashboardconfigurations) | no |  | The Amazon Q configurations of an embedded Amazon Quick Sight dashboard. |
| `Schedules` | [SchedulesConfigurations](shapes-7.md#schedulesconfigurations) | no |  | The schedules configuration for an embedded Quick Sight dashboard. |
| `RecentSnapshots` | [RecentSnapshotsConfigurations](shapes-6.md#recentsnapshotsconfigurations) | no |  | The recent snapshots configuration for an Quick Sight embedded dashboard |
| `ThresholdAlerts` | [ThresholdAlertsConfigurations](shapes-8.md#thresholdalertsconfigurations) | no |  | The threshold alerts configuration for an Quick Sight embedded dashboard. |
| `DashboardCustomizationSummary` | [DashboardCustomizationSummaryConfigurations](shapes-3.md#dashboardcustomizationsummaryconfigurations) | no |  | The dashboard customization summary configuration for an embedded Quick Sight dashboard. |

### RegisteredUserEmbeddingExperienceConfiguration

- Kind: structure
- The type of experience you want to embed. For registered users, you can embed Quick dashboards or the Amazon Quick Sight console.<br>Note:<br>Exactly one of the experience configurations is required. You can choose `Dashboard` or `QuickSightConsole`. You cannot choose more than one experience configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dashboard` | [RegisteredUserDashboardEmbeddingConfiguration](shapes-8.md#registereduserdashboardembeddingconfiguration) | no |  | The configuration details for providing a dashboard embedding experience. |
| `QuickSightConsole` | [RegisteredUserQuickSightConsoleEmbeddingConfiguration](shapes-8.md#registereduserquicksightconsoleembeddingconfiguration) | no |  | The configuration details for providing each Amazon Quick Sight console embedding experience. This can be used along with custom permissions to restrict access to certain features. For more information, see [Customizing Access to the Amazon Quick Sight Console](https://docs.aws.amazon.com/quicksight/latest/user/customizing-permissions-to-the-quicksight-console.html) in the Quick User Guide.<br>Use `[GenerateEmbedUrlForRegisteredUser](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_GenerateEmbedUrlForRegisteredUser.html)` where you want to provide an authoring portal that allows users to create data sources, datasets, analyses, and dashboards. The users who accesses an embedded Amazon Quick Sight console needs to belong to the author or admin security cohort. If you want to restrict permissions to some of these features, add a custom permissions profile to the user with the `[UpdateUser](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_UpdateUser.html)` API operation. Use the `[RegisterUser](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_RegisterUser.html)` API operation to add a new user with a custom permission profile attached. For more information, see the following sections in the Quick User Guide:<br>- [Embedding the Full Functionality of the Amazon Quick Sight Console for Authenticated Users](https://docs.aws.amazon.com/quicksight/latest/user/embedded-analytics-full-console-for-authenticated-users.html)<br>- [Customizing Access to the Quick Console](https://docs.aws.amazon.com/quicksight/latest/user/customizing-permissions-to-the-quicksight-console.html)<br>For more information about the high-level steps for embedding and for an interactive demo of the ways you can customize embedding, visit the [Quick Developer Portal](https://docs.aws.amazon.com/quicksight/latest/user/quicksight-dev-portal.html). |
| `QSearchBar` | [RegisteredUserQSearchBarEmbeddingConfiguration](shapes-6.md#registereduserqsearchbarembeddingconfiguration) | no |  | The configuration details for embedding the Q search bar.<br>For more information about embedding the Q search bar, see [Embedding Overview](https://docs.aws.amazon.com/quicksight/latest/user/embedding-overview.html) in the Amazon Quick Sight User Guide. |
| `DashboardVisual` | [RegisteredUserDashboardVisualEmbeddingConfiguration](shapes-6.md#registereduserdashboardvisualembeddingconfiguration) | no |  | The type of embedding experience. In this case, Amazon Quick Sight visuals. |
| `GenerativeQnA` | [RegisteredUserGenerativeQnAEmbeddingConfiguration](shapes-6.md#registeredusergenerativeqnaembeddingconfiguration) | no |  | The configuration details for embedding the Generative Q&A experience.<br>For more information about embedding the Generative Q&A experience, see [Embedding Overview](https://docs.aws.amazon.com/quicksight/latest/user/embedding-overview.html) in the Amazon Quick Sight User Guide. |
| `QuickChat` | [RegisteredUserQuickChatEmbeddingConfiguration](shapes-6.md#registereduserquickchatembeddingconfiguration) | no |  | The configuration details for embedding the Quick chat agent. |

### RegisteredUserQuickSightConsoleEmbeddingConfiguration

- Kind: structure
- Information about the Amazon Quick Sight console that you want to embed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialPath` | string | no | length 1..1000 | The initial URL path for the Amazon Quick Sight console. `InitialPath` is required.<br>The entry point URL is constrained to the following paths:<br>- `/start`<br>- `/start/analyses`<br>- `/start/dashboards`<br>- `/start/favorites`<br>- `/dashboards/DashboardId`. DashboardId is the actual ID key from the Amazon Quick Sight console URL of the dashboard.<br>- `/analyses/AnalysisId`. AnalysisId is the actual ID key from the Amazon Quick Sight console URL of the analysis. |
| `FeatureConfigurations` | [RegisteredUserConsoleFeatureConfigurations](shapes-8.md#registereduserconsolefeatureconfigurations) | no |  | The embedding configuration of an embedded Amazon Quick Sight console. |

### RowLevelPermissionConfiguration

- Kind: structure
- Configuration for row level security.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagConfiguration` | [RowLevelPermissionTagConfiguration](shapes-8.md#rowlevelpermissiontagconfiguration) | no |  |  |
| `RowLevelPermissionDataSet` | [RowLevelPermissionDataSet](shapes-8.md#rowlevelpermissiondataset) | no |  |  |

### RowLevelPermissionDataSet

- Kind: structure
- Information about a dataset that contains permissions for row-level security (RLS). The permissions dataset maps fields to users or groups. For more information, see [Using Row-Level Security (RLS) to Restrict Access to a Dataset](https://docs.aws.amazon.com/quicksight/latest/user/restrict-access-to-a-data-set-using-row-level-security.html) in the Quick Sight User Guide.<br>The option to deny permissions by setting `PermissionPolicy` to `DENY_ACCESS` is not supported for new RLS datasets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The namespace associated with the dataset that contains permissions for RLS. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the dataset that contains permissions for RLS. |
| `PermissionPolicy` | [RowLevelPermissionPolicy](shapes-6.md#rowlevelpermissionpolicy) | yes |  | The type of permissions to use when interpreting the permissions for RLS. `DENY_ACCESS` is included for backward compatibility only. |
| `FormatVersion` | [RowLevelPermissionFormatVersion](shapes-6.md#rowlevelpermissionformatversion) | no |  | The user or group rules associated with the dataset that contains permissions for RLS.<br>By default, `FormatVersion` is `VERSION_1`. When `FormatVersion` is `VERSION_1`, `UserName` and `GroupName` are required. When `FormatVersion` is `VERSION_2`, `UserARN` and `GroupARN` are required, and `Namespace` must not exist. |
| `Status` | [Status](shapes-8.md#status) | no |  | The status of the row-level security permission dataset. If enabled, the status is `ENABLED`. If disabled, the status is `DISABLED`. |

### RowLevelPermissionTagConfiguration

- Kind: structure
- The configuration of tags on a dataset to set row-level security.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [Status](shapes-8.md#status) | no |  | The status of row-level security tags. If enabled, the status is `ENABLED`. If disabled, the status is `DISABLED`. |
| `TagRules` | list<[RowLevelPermissionTagRule](shapes-6.md#rowlevelpermissiontagrule)> | yes | length 1..50 | A set of rules associated with row-level security, such as the tag names and columns that they are assigned to. |
| `TagRuleConfigurations` | list<list<string>> | no | length 1..50 | A list of tag configuration rules to apply to a dataset. All tag configurations have the OR condition. Tags within each tile will be joined (AND). At least one rule in this structure must have all tag values assigned to it to apply Row-level security (RLS) to the dataset. |

### SaaSTable

- Kind: structure
- A table from a Software-as-a-Service (SaaS) data source, including connection details and column definitions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the SaaS data source. |
| `TablePath` | list<[TablePathElement](shapes-8.md#tablepathelement)> | yes | length 1..32 | The hierarchical path to the table within the SaaS data source. |
| `InputColumns` | list<[InputColumn](shapes-4.md#inputcolumn)> | yes | length 0..2048 | The list of input columns available from the SaaS table. |

### SameSheetTargetVisualConfiguration

- Kind: structure
- The configuration of the same-sheet target visuals that you want to be filtered.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetVisuals` | list<string> | no | length 0..75 | A list of the target visual IDs that are located in the same sheet of the analysis. |
| `TargetVisualOptions` | [TargetVisualOptions](shapes-8.md#targetvisualoptions) | no |  | The options that choose the target visual in the same sheet.<br>Valid values are defined as follows:<br>- `ALL_VISUALS`: Applies the filter operation to all visuals in the same sheet. |

### SectionBasedLayoutCanvasSizeOptions

- Kind: structure
- The options for the canvas of a section-based layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PaperCanvasSizeOptions` | [SectionBasedLayoutPaperCanvasSizeOptions](shapes-8.md#sectionbasedlayoutpapercanvassizeoptions) | no |  | The options for a paper canvas of a section-based layout. |

### SectionBasedLayoutPaperCanvasSizeOptions

- Kind: structure
- The options for a paper canvas of a section-based layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PaperSize` | [PaperSize](shapes-5.md#papersize) | no |  | The paper size that is used to define canvas dimensions. |
| `PaperOrientation` | [PaperOrientation](shapes-5.md#paperorientation) | no |  | The paper orientation that is used to define canvas dimensions. Choose one of the following options:<br>- PORTRAIT<br>- LANDSCAPE |
| `PaperMargin` | [Spacing](shapes-8.md#spacing) | no |  | Defines the spacing between the canvas content and the top, bottom, left, and right edges. |

### SectionStyle

- Kind: structure
- The options that style a section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Height` | string | no |  | The height of a section.<br>Heights can only be defined for header and footer sections. The default height margin is 0.5 inches. |
| `Padding` | [Spacing](shapes-8.md#spacing) | no |  | The spacing between section content and its top, bottom, left, and right edges.<br>There is no padding by default. |

### SemanticTable

- Kind: structure
- A semantic table that represents the final analytical structure of the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for the semantic table. |
| `DestinationTableId` | string | yes | length 1..64; pattern `^[0-9a-zA-Z-]*$` | The identifier of the destination table from data preparation that provides data to this semantic table. |
| `RowLevelPermissionConfiguration` | [RowLevelPermissionConfiguration](shapes-8.md#rowlevelpermissionconfiguration) | no |  | Configuration for row level security that control data access for this semantic table. |
| `SemanticMetadata` | [TableSemanticMetadata](shapes-8.md#tablesemanticmetadata) | no |  | The column-level semantic metadata for this semantic table. |

### SheetStyle

- Kind: structure
- The theme display options for sheets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tile` | [TileStyle](shapes-8.md#tilestyle) | no |  | The display options for tiles. |
| `TileLayout` | [TileLayoutStyle](shapes-8.md#tilelayoutstyle) | no |  | The layout options for tiles. |
| `Background` | [SheetBackgroundStyle](shapes-7.md#sheetbackgroundstyle) | no |  | The background for sheets. |

### SheetTextBox

- Kind: structure
- A text box.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetTextBoxId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier for a text box. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have text boxes that share identifiers. |
| `Content` | string | no | length 0..150000 | The content that is displayed in the text box. |
| `Interactions` | [TextBoxInteractionOptions](shapes-8.md#textboxinteractionoptions) | no |  | The general textbox interactions setup for a textbox. |

### SnapshotConfiguration

- Kind: structure
- Describes the configuration of the dashboard snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileGroups` | list<[SnapshotFileGroup](shapes-7.md#snapshotfilegroup)> | yes | length 1..7 | A list of `SnapshotJobResultFileGroup` objects that contain information about the snapshot that is generated. This list can hold a maximum of 6 `FileGroup` configurations. |
| `DestinationConfiguration` | [SnapshotDestinationConfiguration](shapes-7.md#snapshotdestinationconfiguration) | no |  | A structure that contains information on the Amazon S3 bucket that the generated snapshot is stored in. |
| `Parameters` | [Parameters](shapes-8.md#parameters) | no |  |  |

### SpaceDetails

- Kind: structure
- The details of an Amazon QuickSight space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..1000; pattern `^[\P{C}\n\r\t\f\v\p{Cf}]*$` | The display name of the space. |
| `description` | string | no | length 0..1000; pattern `^[\P{C}\n\r\t\f\v\p{Cf}]*$`; sensitive | The description of the space. |
| `resources` | list<[SpaceQuickSightResource](shapes-8.md#spacequicksightresource)> | no |  | The resources in the space. |
| `createdAt` | timestamp | no |  | The date and time that the space was created. |
| `updatedAt` | timestamp | no |  | The date and time that the space was last updated. |
| `consumedSourceSize` | long | no |  | The total consumed source size in bytes. |
| `consumedSourceDocCount` | integer | no |  | The number of consumed source documents. |
| `createdBy` | string | no |  | The user who created the space. |
| `createdByArn` | string | no |  | The ARN of the user who created the space. |

### SpaceQuickSightResource

- Kind: structure
- A QuickSight resource that is associated with a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [SpaceQuickSightResourceType](shapes-8.md#spacequicksightresourcetype) | yes |  | The type of the QuickSight resource. |
| `resourceDetails` | [SpaceQuickSightResourceDetails](shapes-7.md#spacequicksightresourcedetails) | yes |  | The details of the QuickSight resource. |

### SpaceQuickSightResourceType

- Kind: enum

| Value | Description |
|---|---|
| `TOPIC` |  |
| `DASHBOARD` |  |
| `KNOWLEDGE_BASE` |  |
| `ACTION_CONNECTOR` |  |
| `DATA_SET` |  |

### SpaceQuickSightSearchFilterName

- Kind: enum

| Value | Description |
|---|---|
| `SPACE_ID` |  |
| `SPACE_NAME` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `CONTRIBUTED_BY` |  |
| `CONSUMED_SOURCE_SIZE` |  |
| `CREATED_BY` |  |

### SpaceQuicksightSearchFilter

- Kind: structure
- A filter to use when searching for spaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SpaceQuickSightSearchFilterName](shapes-8.md#spacequicksightsearchfiltername) | yes |  | The name of the filter field to use. |
| `operator` | [SpaceSearchOperator](shapes-8.md#spacesearchoperator) | yes |  | The comparison operator to use for the filter. |
| `value` | string | yes |  | The value to use for the filter. |

### SpaceResourceOperation

- Kind: structure
- An operation to perform on a resource in a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [SpaceQuickSightResourceType](shapes-8.md#spacequicksightresourcetype) | yes |  | The type of the resource. |
| `ResourceDetails` | [SpaceQuickSightResourceDetails](shapes-7.md#spacequicksightresourcedetails) | yes |  | The details of the resource. |

### SpaceResourceSummary

- Kind: structure
- A summary of a resource in a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [SpaceQuickSightResourceType](shapes-8.md#spacequicksightresourcetype) | yes |  | The type of the resource. |
| `ResourceDetails` | [SpaceQuickSightResourceDetails](shapes-7.md#spacequicksightresourcedetails) | yes |  | The details of the resource. |
| `ResourceName` | string | no |  | The name of the resource. |
| `UpdatedAt` | timestamp | no |  | The date and time that the resource was last updated. |

### SpaceSearchOperator

- Kind: enum

| Value | Description |
|---|---|
| `STRING_EQUALS` |  |
| `STRING_LIKE` |  |
| `NUMBER_RANGE` |  |

### SpaceSummary

- Kind: structure
- A summary of an Amazon QuickSight space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | length 1..256; pattern `^[0-9a-zA-Z-_=.+]+$` | The ID of the space. |
| `spaceArn` | string | no | length 0..512; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the space. |
| `name` | string | no | length 1..1000; pattern `^[\P{C}\n\r\t\f\v\p{Cf}]*$` | The display name of the space. |
| `description` | string | no | length 0..1000; pattern `^[\P{C}\n\r\t\f\v\p{Cf}]*$`; sensitive | The description of the space. |
| `updatedAt` | timestamp | no |  | The date and time that the space was last updated. |
| `consumedSourceSize` | long | no |  | The total consumed source size in bytes. |
| `consumedSourceDocCount` | integer | no |  | The number of consumed source documents. |
| `createdAt` | timestamp | no |  | The date and time that the space was created. |
| `createdBy` | string | no |  | The user who created the space. |
| `createdByArn` | string | no |  | The ARN of the user who created the space. |
| `resourcesCount` | integer | no |  | The number of resources in the space. |

### Spacing

- Kind: structure
- The configuration of spacing (often a margin or padding).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Top` | string | no |  | Define the top spacing. |
| `Bottom` | string | no |  | Define the bottom spacing. |
| `Left` | string | no |  | Define the left spacing. |
| `Right` | string | no |  | Define the right spacing. |

### SparkParameters

- Kind: structure
- The parameters for Spark.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | Host. |
| `Port` | integer | yes | range 1..65535 | Port. |

### SparklineAxisBehavior

- Kind: enum

| Value | Description |
|---|---|
| `SHARED` |  |
| `INDEPENDENT` |  |

### SparklineVisualType

- Kind: enum

| Value | Description |
|---|---|
| `LINE` |  |
| `AREA_LINE` |  |

### SpatialStaticFile

- Kind: structure
- A static file that contains the geospatial data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticFileId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the spatial static file. |
| `Source` | [StaticFileSource](shapes-8.md#staticfilesource) | no |  | The source of the spatial static file. |

### SpecialValue

- Kind: enum

| Value | Description |
|---|---|
| `EMPTY` |  |
| `NULL` |  |
| `OTHER` |  |

### SqlServerParameters

- Kind: structure
- The parameters for SQL Server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | Host. |
| `Port` | integer | yes | range 1..65535 | Port. |
| `Database` | string | yes | length 1..128 | Database. |

### SslProperties

- Kind: structure
- Secure Socket Layer (SSL) properties that apply when Quick Sight connects to your underlying data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisableSsl` | boolean | no | model default `false` | A Boolean option to control whether SSL should be disabled. |

### StarburstProductType

- Kind: enum

| Value | Description |
|---|---|
| `GALAXY` |  |
| `ENTERPRISE` |  |

### StatePersistenceConfigurations

- Kind: structure
- The state perssitence configuration of an embedded dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | Determines if a Quick Sight dashboard's state persistence settings are turned on or off. |

### StaticFile

- Kind: structure
- The static file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageStaticFile` | [ImageStaticFile](shapes-8.md#imagestaticfile) | no |  | The image static file. |
| `SpatialStaticFile` | [SpatialStaticFile](shapes-8.md#spatialstaticfile) | no |  | The spacial static file. |

### StaticFileS3SourceOptions

- Kind: structure
- The structure that contains the Amazon S3 location to download the static file from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | yes |  | The name of the Amazon S3 bucket. |
| `ObjectKey` | string | yes |  | The identifier of the static file in the Amazon S3 bucket. |
| `Region` | string | yes |  | The Region of the Amazon S3 account that contains the bucket. |

### StaticFileSource

- Kind: structure
- The source of the static file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UrlOptions` | [StaticFileUrlSourceOptions](shapes-8.md#staticfileurlsourceoptions) | no |  | The structure that contains the URL to download the static file from. |
| `S3Options` | [StaticFileS3SourceOptions](shapes-8.md#staticfiles3sourceoptions) | no |  | The structure that contains the Amazon S3 location to download the static file from. |

### StaticFileUrlSourceOptions

- Kind: structure
- The structure that contains the URL to download the static file from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | yes |  | The URL to download the static file from. |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### StepAliasMapping

- Kind: structure
- A mapping between a step identifier and its alias in a flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepId` | string | yes | length 1..64 | The unique identifier of the step. |
| `StepAlias` | string | yes |  | The alias for the step. |

### StringDatasetParameter

- Kind: structure
- A string parameter for a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | An identifier for the string parameter that is created in the dataset. |
| `Name` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the string parameter that is created in the dataset. |
| `ValueType` | [DatasetParameterValueType](shapes-3.md#datasetparametervaluetype) | yes |  | The value type of the dataset parameter. Valid values are `single value` or `multi value`. |
| `DefaultValues` | [StringDatasetParameterDefaultValues](shapes-8.md#stringdatasetparameterdefaultvalues) | no |  | A list of default values for a given string dataset parameter type. This structure only accepts static values. |

### StringDatasetParameterDefaultValues

- Kind: structure
- The default values of a string parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticValues` | list<string> | no | length 1..32 | A list of static default values for a given string parameter. |

### StringDefaultValues

- Kind: structure
- The default values of the `StringParameterDeclaration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamicValue` | [DynamicDefaultValue](shapes-3.md#dynamicdefaultvalue) | no |  | The dynamic value of the `StringDefaultValues`. Different defaults displayed according to users, groups, and values mapping. |
| `StaticValues` | list<string> | no | length 0..50000 | The static values of the `DecimalDefaultValues`. |

### StringParameter

- Kind: structure
- A string parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `\S` | A display name for a string parameter. |
| `Values` | list<string> | yes |  | The values of a string parameter. |

### StyledCellType

- Kind: enum

| Value | Description |
|---|---|
| `TOTAL` |  |
| `METRIC_HEADER` |  |
| `VALUE` |  |

### SucceededTopicReviewedAnswer

- Kind: structure
- The definition for a `SucceededTopicReviewedAnswer`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnswerId` | string | no | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The answer ID for the `SucceededTopicReviewedAnswer`. |

### SuccessfulKeyRegistrationEntry

- Kind: structure
- A success entry that occurs when a `KeyRegistration` job is successfully applied to the Quick Sight account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | yes |  | The ARN of the KMS key that is associated with the `SuccessfulKeyRegistrationEntry` entry. |
| `StatusCode` | integer | yes | model default `0` | The HTTP status of a `SuccessfulKeyRegistrationEntry` entry. |

### TableBorderOptions

- Kind: structure
- The border options for a table border.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Color` | string | no | pattern `^#[A-F0-9]{6}$` | The color of a table border. |
| `Thickness` | integer | no | range 1..4 | The thickness of a table border. |
| `Style` | [TableBorderStyle](shapes-8.md#tableborderstyle) | no |  | The style (none, solid) of a table border. |

### TableBorderStyle

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `SOLID` |  |

### TableCellConditionalFormatting

- Kind: structure
- The cell conditional formatting option for a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field ID of the cell for conditional formatting. |
| `TextFormat` | [TextConditionalFormat](shapes-8.md#textconditionalformat) | no |  | The text format of the cell for conditional formatting. |

### TableCellImageScalingConfiguration

- Kind: enum

| Value | Description |
|---|---|
| `FIT_TO_CELL_HEIGHT` |  |
| `FIT_TO_CELL_WIDTH` |  |
| `DO_NOT_SCALE` |  |

### TableCellImageSizingConfiguration

- Kind: structure
- The sizing options for the table image configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableCellImageScalingConfiguration` | [TableCellImageScalingConfiguration](shapes-8.md#tablecellimagescalingconfiguration) | no |  | The cell scaling configuration of the sizing options for the table image configuration. |

### TableConditionalFormatting

- Kind: structure
- The conditional formatting for a `PivotTableVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionalFormattingOptions` | list<[TableConditionalFormattingOption](shapes-8.md#tableconditionalformattingoption)> | no | length 0..500 | Conditional formatting options for a `PivotTableVisual`. |

### TableConditionalFormattingOption

- Kind: structure
- Conditional formatting options for a `PivotTableVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cell` | [TableCellConditionalFormatting](shapes-8.md#tablecellconditionalformatting) | no |  | The cell conditional formatting option for a table. |
| `Row` | [TableRowConditionalFormatting](shapes-8.md#tablerowconditionalformatting) | no |  | The row conditional formatting option for a table. |

### TableFieldCustomIconContent

- Kind: structure
- The custom icon content for the table link content configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Icon` | [TableFieldIconSetType](shapes-8.md#tablefieldiconsettype) | no |  | The icon set type (link) of the custom icon content for table URL link content. |

### TableFieldCustomTextContent

- Kind: structure
- The custom text content (value, font configuration) for the table link content configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The string value of the custom text content for the table URL link content. |
| `FontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | yes |  | The font configuration of the custom text content for the table URL link content. |

### TableFieldIconSetType

- Kind: enum

| Value | Description |
|---|---|
| `LINK` |  |

### TableFieldImageConfiguration

- Kind: structure
- The image configuration of a table field URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizingOptions` | [TableCellImageSizingConfiguration](shapes-8.md#tablecellimagesizingconfiguration) | no |  | The sizing options for the table image configuration. |

### TableFieldLinkContentConfiguration

- Kind: structure
- The URL content (text, icon) for the table link configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomTextContent` | [TableFieldCustomTextContent](shapes-8.md#tablefieldcustomtextcontent) | no |  | The custom text content (value, font configuration) for the table link content configuration. |
| `CustomIconContent` | [TableFieldCustomIconContent](shapes-8.md#tablefieldcustomiconcontent) | no |  | The custom icon content for the table link content configuration. |

### TableOrientation

- Kind: enum

| Value | Description |
|---|---|
| `VERTICAL` |  |
| `HORIZONTAL` |  |

### TablePathElement

- Kind: structure
- An element in the hierarchical path to a table within a data source, containing both name and identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..256 | The name of the path element. |
| `Id` | string | no | length 1..256 | The unique identifier of the path element. |

### TablePinnedFieldOptions

- Kind: structure
- The settings for the pinned columns of a table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PinnedLeftFields` | list<string> | no | length 0..201 | A list of columns to be pinned to the left of a table visual. |

### TableRowConditionalFormatting

- Kind: structure
- The conditional formatting of a table row.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackgroundColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | no |  | The conditional formatting color (solid, gradient) of the background for a table row. |
| `TextColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | no |  | The conditional formatting color (solid, gradient) of the text for a table row. |

### TableSemanticMetadata

- Kind: structure
- Column-level semantic metadata for a semantic table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnMetadata` | list<[SharedColumnSemanticMetadata](shapes-7.md#sharedcolumnsemanticmetadata)> | no | length 1..2000 | A list of column semantic metadata entries. |

### TableSideBorderOptions

- Kind: structure
- The side border options for a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InnerVertical` | [TableBorderOptions](shapes-8.md#tableborderoptions) | no |  | The table border options of the inner vertical border. |
| `InnerHorizontal` | [TableBorderOptions](shapes-8.md#tableborderoptions) | no |  | The table border options of the inner horizontal border. |
| `Left` | [TableBorderOptions](shapes-8.md#tableborderoptions) | no |  | The table border options of the left border. |
| `Right` | [TableBorderOptions](shapes-8.md#tableborderoptions) | no |  | The table border options of the right border. |
| `Top` | [TableBorderOptions](shapes-8.md#tableborderoptions) | no |  | The table border options of the top border. |
| `Bottom` | [TableBorderOptions](shapes-8.md#tableborderoptions) | no |  | The table border options of the bottom border. |

### TableSortConfiguration

- Kind: structure
- The sort configuration for a `TableVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RowSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The field sort options for rows in the table. |
| `PaginationConfiguration` | [PaginationConfiguration](shapes-5.md#paginationconfiguration) | no |  | The pagination configuration (page size, page number) for the table. |

### TableStyleTarget

- Kind: structure
- The table style target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CellType` | [StyledCellType](shapes-8.md#styledcelltype) | yes |  | The cell type of the table style target. |

### TableTotalsPlacement

- Kind: enum

| Value | Description |
|---|---|
| `START` |  |
| `END` |  |
| `AUTO` |  |

### TableTotalsScrollStatus

- Kind: enum

| Value | Description |
|---|---|
| `PINNED` |  |
| `SCROLLED` |  |

### Tag

- Kind: structure
- The key or keys of the key-value pairs for the resource tag or tags assigned to the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | Tag key. |
| `Value` | string | yes | length 1..256 | Tag value. |

### TagColumnOperation

- Kind: structure
- A transform operation that tags a column with additional information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | yes | length 1..128 | The column that this operation acts on. |
| `Tags` | list<[ColumnTag](shapes-4.md#columntag)> | yes | length 1..16 | The dataset column tag, currently only used for geospatial type tagging.<br>Note:<br>This is not tags for the Amazon Web Services tagging feature. |

### TargetVisualOptions

- Kind: enum

| Value | Description |
|---|---|
| `ALL_VISUALS` |  |

### TemplateAlias

- Kind: structure
- The template alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | no | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The display name of the template alias. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the template alias. |
| `TemplateVersionNumber` | long | no | range 1.. | The version number of the template alias. |

### TemplateError

- Kind: structure
- List of errors that occurred when the template version creation failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [TemplateErrorType](shapes-8.md#templateerrortype) | no |  | Type of error. |
| `Message` | string | no | pattern `\S` | Description of the error type. |
| `ViolatedEntities` | list<[Entity](shapes-3.md#entity)> | no | length 0..200 | An error path that shows which entities caused the template error. |

### TemplateErrorType

- Kind: enum

| Value | Description |
|---|---|
| `SOURCE_NOT_FOUND` |  |
| `DATA_SET_NOT_FOUND` |  |
| `INTERNAL_FAILURE` |  |
| `ACCESS_DENIED` |  |

### TemplateSourceTemplate

- Kind: structure
- The source template of the template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the resource. |

### TemplateSummary

- Kind: structure
- The template summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | A summary of a template. |
| `TemplateId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the template. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | no | length 1..2048 | A display name for the template. |
| `LatestVersionNumber` | long | no | range 1.. | A structure containing a list of version numbers for the template summary. |
| `CreatedTime` | timestamp | no |  | The last time that this template was created. |
| `LastUpdatedTime` | timestamp | no |  | The last time that this template was updated. |

### TemplateVersionSummary

- Kind: structure
- The template version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the template version. |
| `VersionNumber` | long | no | range 1.. | The version number of the template version. |
| `CreatedTime` | timestamp | no |  | The time that this template version was created. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | The status of the template version. |
| `Description` | string | no | length 1..512 | The description of the template version. |

### TeradataParameters

- Kind: structure
- The parameters for Teradata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | Host. |
| `Port` | integer | yes | range 1..65535 | Port. |
| `Database` | string | yes | length 1..128 | Database. |

### TextBoxInteractionOptions

- Kind: structure
- The general textbox interactions setup for textbox publish options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextBoxMenuOption` | [TextBoxMenuOption](shapes-8.md#textboxmenuoption) | no |  | The menu options for the textbox. |

### TextBoxMenuOption

- Kind: structure
- The menu options for the interactions of a textbox.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The availability status of the textbox menu. If the value of this property is set to `ENABLED`, dashboard readers can interact with the textbox menu. |

### TextConditionalFormat

- Kind: structure
- The conditional formatting for the text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackgroundColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | no |  | The conditional formatting for the text background color. |
| `TextColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | no |  | The conditional formatting for the text color. |
| `Icon` | [ConditionalFormattingIcon](shapes-4.md#conditionalformattingicon) | no |  | The conditional formatting for the icon. |

### TextQualifier

- Kind: enum

| Value | Description |
|---|---|
| `DOUBLE_QUOTE` |  |
| `SINGLE_QUOTE` |  |

### TextTransform

- Kind: enum

| Value | Description |
|---|---|
| `CAPITALIZE` |  |

### TextWrap

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `WRAP` |  |

### ThemeAlias

- Kind: structure
- An alias for a theme.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the theme alias. |
| `AliasName` | string | no | length 1..2048; pattern `^[\w\-]+\|(\$LATEST)\|(\$PUBLISHED)$` | The display name of the theme alias. |
| `ThemeVersionNumber` | long | no | range 1.. | The version number of the theme alias. |

### ThemeError

- Kind: structure
- Theme error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ThemeErrorType](shapes-8.md#themeerrortype) | no |  | The type of error. |
| `Message` | string | no | pattern `\S` | The error message. |

### ThemeErrorType

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_FAILURE` |  |

### ThemeSummary

- Kind: structure
- The theme summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `Name` | string | no | length 1..2048 | the display name for the theme. |
| `ThemeId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the theme. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `LatestVersionNumber` | long | no | range 1.. | The latest version number for the theme. |
| `CreatedTime` | timestamp | no |  | The date and time that this theme was created. |
| `LastUpdatedTime` | timestamp | no |  | The last date and time that this theme was updated. |

### ThemeType

- Kind: enum

| Value | Description |
|---|---|
| `QUICKSIGHT` |  |
| `CUSTOM` |  |
| `ALL` |  |

### ThemeVersionSummary

- Kind: structure
- The theme version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VersionNumber` | long | no | range 1.. | The version number of the theme version. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the theme version. |
| `Description` | string | no | length 1..512 | The description of the theme version. |
| `CreatedTime` | timestamp | no |  | The date and time that this theme version was created. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | The status of the theme version. |

### ThresholdAlertsConfigurations

- Kind: structure
- The threshold alerts configuration for an embedded Quick Sight dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | The threshold alerts configuration for an embedded Quick Sight dashboard. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Access is throttled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### TileLayoutStyle

- Kind: structure
- The display options for the layout of tiles on a sheet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Gutter` | [GutterStyle](shapes-4.md#gutterstyle) | no |  | The gutter settings that apply between tiles. |
| `Margin` | [MarginStyle](shapes-5.md#marginstyle) | no |  | The margin settings that apply around the outside edge of sheets. |

### TileStyle

- Kind: structure
- Display options related to tiles on a sheet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackgroundColor` | string | no |  | The background color of a tile. |
| `Border` | [BorderStyle](shapes-1.md#borderstyle) | no |  | The border around a tile. |
| `BorderRadius` | string | no | length 0..50 | The border radius of a tile. |
| `Padding` | string | no | length 0..200 | The padding of a tile. |

### TimeBasedForecastProperties

- Kind: structure
- The forecast properties setup of a forecast in the line chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeriodsForward` | integer | no | range 1..1000 | The periods forward setup of a forecast computation. |
| `PeriodsBackward` | integer | no | range 0..1000 | The periods backward setup of a forecast computation. |
| `UpperBoundary` | double | no |  | The upper boundary setup of a forecast computation. |
| `LowerBoundary` | double | no |  | The lower boundary setup of a forecast computation. |
| `PredictionInterval` | integer | no | range 50..95 | The prediction interval setup of a forecast computation. |
| `Seasonality` | integer | no | range 1..180 | The seasonality setup of a forecast computation. Choose one of the following options:<br>- `NULL`: The input is set to `NULL`.<br>- `NON_NULL`: The input is set to a custom value. |

### TimeGranularity

- Kind: enum

| Value | Description |
|---|---|
| `YEAR` |  |
| `QUARTER` |  |
| `MONTH` |  |
| `WEEK` |  |
| `DAY` |  |
| `HOUR` |  |
| `MINUTE` |  |
| `SECOND` |  |
| `MILLISECOND` |  |

### TimeRangeDrillDownFilter

- Kind: structure
- The time range drill down filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `RangeMinimum` | timestamp | yes |  | The minimum value for the filter value range. |
| `RangeMaximum` | timestamp | yes |  | The maximum value for the filter value range. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | yes |  | The level of time precision that is used to aggregate `DateTime` values. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
