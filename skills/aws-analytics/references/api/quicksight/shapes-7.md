---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 7/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L7976-L7986 (shape `BodySectionRepeatPageBreakConfiguration`, lines 7976-7986 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#BodySectionRepeatPageBreakConfiguration": {
      "type": "structure",
      "members": {
        "After": {
          "target": "com.amazonaws.quicksight#SectionAfterPageBreak"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The page break configuration to apply for each repeating instance.</p>"
      }
    },
```

## Options / Props

### AggregationFunction

- Kind: structure
- An aggregation function aggregates values from a dimension or measure.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumericalAggregationFunction` | [NumericalAggregationFunction](shapes-7.md#numericalaggregationfunction) | no |  | Aggregation for numerical values. |
| `CategoricalAggregationFunction` | [CategoricalAggregationFunction](shapes-2.md#categoricalaggregationfunction) | no |  | Aggregation for categorical values.<br>- `COUNT`: Aggregate by the total number of values, including duplicates.<br>- `DISTINCT_COUNT`: Aggregate by the total number of distinct values. |
| `DateAggregationFunction` | [DateAggregationFunction](shapes-3.md#dateaggregationfunction) | no |  | Aggregation for date values.<br>- `COUNT`: Aggregate by the total number of values, including duplicates.<br>- `DISTINCT_COUNT`: Aggregate by the total number of distinct values.<br>- `MIN`: Select the smallest date value.<br>- `MAX`: Select the largest date value. |
| `AttributeAggregationFunction` | [AttributeAggregationFunction](shapes-7.md#attributeaggregationfunction) | no |  | Aggregation for attributes. |

### AggregationSortConfiguration

- Kind: structure
- The configuration options to sort aggregated values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that determines the sort order of aggregated values. |
| `SortDirection` | [SortDirection](shapes-7.md#sortdirection) | yes |  | The sort direction of values.<br>- `ASC`: Sort in ascending order.<br>- `DESC`: Sort in descending order. |
| `AggregationFunction` | [AggregationFunction](shapes-7.md#aggregationfunction) | no |  | The function that aggregates the values in `Column`. |

### AnonymousUserDashboardEmbeddingConfiguration

- Kind: structure
- Information about the dashboard that you want to embed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialDashboardId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The dashboard ID for the dashboard that you want the user to see first. This ID is included in the output URL. When the URL in response is accessed, Amazon Quick Sight renders this dashboard.<br>The Amazon Resource Name (ARN) of this dashboard must be included in the `AuthorizedResourceArns` parameter. Otherwise, the request will fail with `InvalidParameterValueException`. |
| `EnabledFeatures` | list<[AnonymousUserDashboardEmbeddingConfigurationEnabledFeature](shapes-1.md#anonymoususerdashboardembeddingconfigurationenabledfeature)> | no |  | A list of all enabled features of a specified anonymous dashboard. |
| `DisabledFeatures` | list<[AnonymousUserDashboardEmbeddingConfigurationDisabledFeature](shapes-1.md#anonymoususerdashboardembeddingconfigurationdisabledfeature)> | no |  | A list of all disabled features of a specified anonymous dashboard. |
| `FeatureConfigurations` | [AnonymousUserDashboardFeatureConfigurations](shapes-7.md#anonymoususerdashboardfeatureconfigurations) | no |  | The feature configuration for an embedded dashboard. |

### AnonymousUserDashboardFeatureConfigurations

- Kind: structure
- The feature configuration for an embedded dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharedView` | [SharedViewConfigurations](shapes-7.md#sharedviewconfigurations) | no |  | The shared view settings of an embedded dashboard. |

### AnonymousUserEmbeddingExperienceConfiguration

- Kind: structure
- The type of experience you want to embed. For anonymous users, you can embed Quick dashboards.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dashboard` | [AnonymousUserDashboardEmbeddingConfiguration](shapes-7.md#anonymoususerdashboardembeddingconfiguration) | no |  | The type of embedding experience. In this case, Amazon Quick Sight dashboards. |
| `DashboardVisual` | [AnonymousUserDashboardVisualEmbeddingConfiguration](shapes-3.md#anonymoususerdashboardvisualembeddingconfiguration) | no |  | The type of embedding experience. In this case, Amazon Quick Sight visuals. |
| `QSearchBar` | [AnonymousUserQSearchBarEmbeddingConfiguration](shapes-1.md#anonymoususerqsearchbarembeddingconfiguration) | no |  | The Q search bar that you want to use for anonymous user embedding. |
| `GenerativeQnA` | [AnonymousUserGenerativeQnAEmbeddingConfiguration](shapes-1.md#anonymoususergenerativeqnaembeddingconfiguration) | no |  | The Generative Q&A experience that you want to use for anonymous user embedding. |

### AnonymousUserSnapshotJobResult

- Kind: structure
- A structure that contains the file groups that are requested for the artifact generation in a `StartDashboardSnapshotJob` API call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileGroups` | list<[SnapshotJobResultFileGroup](shapes-7.md#snapshotjobresultfilegroup)> | no |  | A list of `SnapshotJobResultFileGroup` objects that contain information on the files that are requested during a `StartDashboardSnapshotJob` API call. If the job succeeds, these objects contain the location where the snapshot artifacts are stored. If the job fails, the objects contain information about the error that caused the job to fail. |

### AttributeAggregationFunction

- Kind: structure
- Aggregation for attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SimpleAttributeAggregation` | [SimpleAttributeAggregationFunction](shapes-7.md#simpleattributeaggregationfunction) | no |  | The built-in aggregation functions for attributes.<br>- `UNIQUE_VALUE`: Returns the unique value for a field, aggregated by the dimension fields. |
| `ValueForMultipleValues` | string | no |  | Used by the `UNIQUE_VALUE` aggregation function. If there are multiple values for the field used by the aggregation, the value for this property will be returned instead. Defaults to '\*'. |

### AuthorizedTargetsByService

- Kind: structure
- The authorized targets that are associated with a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Service` | [ServiceType](shapes-7.md#servicetype) | no |  | The name of the Amazon Web Services service. |
| `AuthorizedTargets` | list<string> | no |  | Aist of authorized targets that are represented by IAM Identity Center application ARNs. |

### BarChartSortConfiguration

- Kind: structure
- sort-configuration-description

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategorySort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of category fields. |
| `CategoryItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of categories displayed in a bar chart. |
| `ColorSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of color fields in a bar chart. |
| `ColorItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of values displayed in a bar chart. |
| `SmallMultiplesSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the small multiples field. |
| `SmallMultiplesLimitConfiguration` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of small multiples panels that are displayed. |

### BodySectionDynamicCategoryDimensionConfiguration

- Kind: structure
- Describes the Category dataset column and constraints for the dynamic values used to repeat the contents of a section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  |  |
| `Limit` | integer | no | range 1..1000 | Number of values to use from the column for repetition. |
| `SortByMetrics` | list<[ColumnSort](shapes-7.md#columnsort)> | no | length 0..100 | Sort criteria on the column values that you use for repetition. |

### BodySectionDynamicNumericDimensionConfiguration

- Kind: structure
- Describes the Numeric dataset column and constraints for the dynamic values used to repeat the contents of a section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  |  |
| `Limit` | integer | no | range 1..1000 | Number of values to use from the column for repetition. |
| `SortByMetrics` | list<[ColumnSort](shapes-7.md#columnsort)> | no | length 0..100 | Sort criteria on the column values that you use for repetition. |

### BodySectionRepeatConfiguration

- Kind: structure
- Describes the configurations that are required to declare a section as repeating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DimensionConfigurations` | list<[BodySectionRepeatDimensionConfiguration](shapes-7.md#bodysectionrepeatdimensionconfiguration)> | no | length 0..3 | List of `BodySectionRepeatDimensionConfiguration` values that describe the dataset column and constraints for the column used to repeat the contents of a section. |
| `PageBreakConfiguration` | [BodySectionRepeatPageBreakConfiguration](shapes-7.md#bodysectionrepeatpagebreakconfiguration) | no |  | Page break configuration to apply for each repeating instance. |
| `NonRepeatingVisuals` | list<string> | no | length 0..20 | List of visuals to exclude from repetition in repeating sections. The visuals will render identically, and ignore the repeating configurations in all repeating instances. |

### BodySectionRepeatDimensionConfiguration

- Kind: structure
- Describes the dataset column and constraints for the dynamic values used to repeat the contents of a section. The dataset column is either Category or Numeric column configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamicCategoryDimensionConfiguration` | [BodySectionDynamicCategoryDimensionConfiguration](shapes-7.md#bodysectiondynamiccategorydimensionconfiguration) | no |  | Describes the Category dataset column and constraints around the dynamic values that will be used in repeating the section contents. |
| `DynamicNumericDimensionConfiguration` | [BodySectionDynamicNumericDimensionConfiguration](shapes-7.md#bodysectiondynamicnumericdimensionconfiguration) | no |  | Describes the Numeric dataset column and constraints around the dynamic values used to repeat the contents of a section. |

### BodySectionRepeatPageBreakConfiguration

- Kind: structure
- The page break configuration to apply for each repeating instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `After` | [SectionAfterPageBreak](shapes-7.md#sectionafterpagebreak) | no |  |  |

### BoxPlotSortConfiguration

- Kind: structure
- The sort configuration of a `BoxPlotVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategorySort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of a group by fields. |
| `PaginationConfiguration` | [PaginationConfiguration](shapes-5.md#paginationconfiguration) | no |  | The pagination configuration of a table visual or box plot. |

### ClusterMarker

- Kind: structure
- The cluster marker that is a part of the cluster marker configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SimpleClusterMarker` | [SimpleClusterMarker](shapes-7.md#simpleclustermarker) | no |  | The simple cluster marker of the cluster marker. |

### ClusterMarkerConfiguration

- Kind: structure
- The cluster marker configuration of the geospatial map selected point style.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterMarker` | [ClusterMarker](shapes-7.md#clustermarker) | no |  | The cluster marker that is a part of the cluster marker configuration. |

### ColumnSort

- Kind: structure
- The sort configuration for a column that is not used in a field well.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SortBy` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  |  |
| `Direction` | [SortDirection](shapes-7.md#sortdirection) | yes |  | The sort direction. |
| `AggregationFunction` | [AggregationFunction](shapes-7.md#aggregationfunction) | no |  | The aggregation function that is defined in the column sort. |

### ComboChartSortConfiguration

- Kind: structure
- The sort configuration of a `ComboChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategorySort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the category field well in a combo chart. |
| `CategoryItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The item limit configuration for the category field well of a combo chart. |
| `ColorSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the color field well in a combo chart. |
| `ColorItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The item limit configuration of the color field well in a combo chart. |

### ControlSortConfiguration

- Kind: structure
- The sort configuration for control values. This is a tagged union type. Specify either `SelectableValuesSort` or `ControlColumnSort`, but not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectableValuesSort` | [SelectableValuesSort](shapes-7.md#selectablevaluessort) | no |  | The sort configuration for user-specified values in the control. Use this option to sort values that are manually entered by users in a dropdown or list control. |
| `ControlColumnSort` | [AggregationSortConfiguration](shapes-7.md#aggregationsortconfiguration) | no |  | The sort configuration for controls that are tied to a dataset column. Use this option to sort control values by an aggregate of a column. |

### CustomActionSetParametersOperation

- Kind: structure
- The set parameter operation that sets parameters in custom action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterValueConfigurations` | list<[SetParameterValueConfiguration](shapes-7.md#setparametervalueconfiguration)> | yes | length 1..200 | The parameter that determines the value configuration. |

### DataPathSort

- Kind: structure
- Allows data paths to be sorted by a specific data value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Direction` | [SortDirection](shapes-7.md#sortdirection) | yes |  | Determines the sort direction. |
| `SortPaths` | list<[DataPathValue](shapes-6.md#datapathvalue)> | yes | length 0..20 | The list of data paths that need to be sorted. |

### DestinationParameterValueConfiguration

- Kind: structure
- The configuration of destination parameter values.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomValuesConfiguration` | [CustomValuesConfiguration](shapes-13.md#customvaluesconfiguration) | no |  | The configuration of custom values for destination parameter in `DestinationParameterValueConfiguration`. |
| `SelectAllValueOptions` | [SelectAllValueOptions](shapes-7.md#selectallvalueoptions) | no |  | The configuration that selects all options. |
| `SourceParameterName` | string | no |  | The source parameter name of the destination parameter. |
| `SourceField` | string | no | length 1..512 | The source field ID of the destination parameter. |
| `SourceColumn` | [ColumnIdentifier](shapes-2.md#columnidentifier) | no |  |  |

### FieldSort

- Kind: structure
- The sort configuration for a field in a field well.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The sort configuration target field. |
| `Direction` | [SortDirection](shapes-7.md#sortdirection) | yes |  | The sort direction. Choose one of the following options:<br>- `ASC`: Ascending<br>- `DESC`: Descending |

### FieldSortOptions

- Kind: structure
- The field sort options in a chart configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldSort` | [FieldSort](shapes-7.md#fieldsort) | no |  | The sort configuration for a field in a field well. |
| `ColumnSort` | [ColumnSort](shapes-7.md#columnsort) | no |  | The sort configuration for a column that is not used in a field well. |

### FilledMapConditionalFormatting

- Kind: structure
- The conditional formatting of a `FilledMapVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionalFormattingOptions` | list<[FilledMapConditionalFormattingOption](shapes-7.md#filledmapconditionalformattingoption)> | yes | length 0..200 | Conditional formatting options of a `FilledMapVisual`. |

### FilledMapConditionalFormattingOption

- Kind: structure
- Conditional formatting options of a `FilledMapVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Shape` | [FilledMapShapeConditionalFormatting](shapes-7.md#filledmapshapeconditionalformatting) | yes |  | The conditional formatting that determines the shape of the filled map. |

### FilledMapShapeConditionalFormatting

- Kind: structure
- The conditional formatting that determines the shape of the filled map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field ID of the filled map shape. |
| `Format` | [ShapeConditionalFormat](shapes-7.md#shapeconditionalformat) | no |  | The conditional formatting that determines the background color of a filled map's shape. |

### FilledMapSortConfiguration

- Kind: structure
- The sort configuration of a `FilledMapVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategorySort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the location fields. |

### FilterOperationSelectedFieldsConfiguration

- Kind: structure
- The configuration of selected fields in the`CustomActionFilterOperation`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectedFields` | list<string> | no | length 1..20 | Chooses the fields that are filtered in `CustomActionFilterOperation`. |
| `SelectedFieldOptions` | [SelectedFieldOptions](shapes-7.md#selectedfieldoptions) | no |  | A structure that contains the options that choose which fields are filtered in the `CustomActionFilterOperation`.<br>Valid values are defined as follows:<br>- `ALL_FIELDS`: Applies the filter operation to all fields. |
| `SelectedColumns` | list<[ColumnIdentifier](shapes-2.md#columnidentifier)> | no | length 0..10 | The selected columns of a dataset. |

### FilterScopeConfiguration

- Kind: structure
- The scope configuration for a `FilterGroup`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectedSheets` | [SelectedSheetsFilterScopeConfiguration](shapes-7.md#selectedsheetsfilterscopeconfiguration) | no |  | The configuration for applying a filter to specific sheets. |
| `AllSheets` | [AllSheetsFilterScopeConfiguration](shapes-1.md#allsheetsfilterscopeconfiguration) | no |  | The configuration that applies a filter to all sheets. When you choose `AllSheets` as the value for a `FilterScopeConfiguration`, this filter is applied to all visuals of all sheets in an Analysis, Dashboard, or Template. The `AllSheetsFilterScopeConfiguration` is chosen. |

### Folder

- Kind: structure
- A folder in Quick Sight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FolderId` | string | no | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) for the folder. |
| `Name` | string | no | length 1..200 | A display name for the folder. |
| `FolderType` | [FolderType](shapes-4.md#foldertype) | no |  | The type of folder it is. |
| `FolderPath` | list<string> | no | length 1..10 | An array of ancestor ARN strings for the folder. |
| `CreatedTime` | timestamp | no |  | The time that the folder was created. |
| `LastUpdatedTime` | timestamp | no |  | The time that the folder was last updated. |
| `SharingModel` | [SharingModel](shapes-7.md#sharingmodel) | no |  | The sharing scope of the folder. |

### FolderSummary

- Kind: structure
- A summary of information about an existing Quick Sight folder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the folder. |
| `FolderId` | string | no | length 1..2048; pattern `^[\w\-]+$` | The ID of the folder. |
| `Name` | string | no | length 1..200 | The display name of the folder. |
| `FolderType` | [FolderType](shapes-4.md#foldertype) | no |  | The type of folder. |
| `CreatedTime` | timestamp | no |  | The time that the folder was created. |
| `LastUpdatedTime` | timestamp | no |  | The time that the folder was last updated. |
| `SharingModel` | [SharingModel](shapes-7.md#sharingmodel) | no |  | The sharing scope of the folder. |

### FunnelChartSortConfiguration

- Kind: structure
- The sort configuration of a `FunnelChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategorySort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the category fields. |
| `CategoryItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of categories displayed. |

### GeospatialPointStyleOptions

- Kind: structure
- The point style of the geospatial map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectedPointStyle` | [GeospatialSelectedPointStyle](shapes-4.md#geospatialselectedpointstyle) | no |  | The selected point styles (point, cluster) of the geospatial map. |
| `ClusterMarkerConfiguration` | [ClusterMarkerConfiguration](shapes-7.md#clustermarkerconfiguration) | no |  | The cluster marker configuration of the geospatial point style. |
| `HeatmapConfiguration` | [GeospatialHeatmapConfiguration](shapes-4.md#geospatialheatmapconfiguration) | no |  | The heatmap configuration of the geospatial point style. |

### HeatMapSortConfiguration

- Kind: structure
- The sort configuration of a heat map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeatMapRowSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The field sort configuration of the rows fields. |
| `HeatMapColumnSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The column sort configuration for heat map for columns that aren't a part of a field well. |
| `HeatMapRowItemsLimitConfiguration` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of rows that are displayed in a heat map. |
| `HeatMapColumnItemsLimitConfiguration` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of columns that are displayed in a heat map. |

### KPISortConfiguration

- Kind: structure
- The sort configuration of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrendGroupSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the trend group fields. |

### KnowledgeBaseRefreshScheduleSummary

- Kind: structure
- A summary of a knowledge base refresh schedule, including its identifier, frequency, start time, and state. The `DescribeKnowledgeBaseRefreshSchedule` and `ListKnowledgeBaseRefreshSchedules` operations return this summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleId` | string | yes | length 1..1024; pattern `^[0-9a-zA-Z_=-][0-9a-zA-Z_=.-]*$` | The unique identifier for the refresh schedule. |
| `ScheduleFrequency` | [KnowledgeBaseRefreshFrequency](shapes-5.md#knowledgebaserefreshfrequency) | yes |  | The frequency configuration for the refresh schedule. The frequency configuration specifies how often the schedule runs and, for weekly or monthly schedules, the day on which it runs. |
| `StartTime` | timestamp | no |  | The date and time, in ISO 8601 format, after which the schedule can start refreshing the knowledge base. |
| `State` | [ScheduleState](shapes-7.md#schedulestate) | no |  | The current state of the refresh schedule. A schedule that isn't `ENABLED` doesn't run refreshes. |

### KnowledgeBaseSortBy

- Kind: structure
- The sort configuration for searching knowledge bases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sortByField` | [KnowledgeBaseSortByField](shapes-5.md#knowledgebasesortbyfield) | yes |  | The field to sort by. |
| `sortOrder` | [SortOrder](shapes-7.md#sortorder) | yes |  | The sort order (ascending or descending). |

### LineChartSortConfiguration

- Kind: structure
- The sort configuration of a line chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategorySort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the category fields. |
| `CategoryItemsLimitConfiguration` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of categories that are displayed in a line chart. |
| `ColorItemsLimitConfiguration` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of lines that are displayed in a line chart. |
| `SmallMultiplesSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the small multiples field. |
| `SmallMultiplesLimitConfiguration` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of small multiples panels that are displayed. |

### NumericalAggregationFunction

- Kind: structure
- Aggregation for numerical values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SimpleNumericalAggregation` | [SimpleNumericalAggregationFunction](shapes-7.md#simplenumericalaggregationfunction) | no |  | Built-in aggregation functions for numerical values.<br>- `SUM`: The sum of a dimension or measure.<br>- `AVERAGE`: The average of a dimension or measure.<br>- `MIN`: The minimum value of a dimension or measure.<br>- `MAX`: The maximum value of a dimension or measure.<br>- `COUNT`: The count of a dimension or measure.<br>- `DISTINCT_COUNT`: The count of distinct values in a dimension or measure.<br>- `VAR`: The variance of a dimension or measure.<br>- `VARP`: The partitioned variance of a dimension or measure.<br>- `STDEV`: The standard deviation of a dimension or measure.<br>- `STDEVP`: The partitioned standard deviation of a dimension or measure.<br>- `MEDIAN`: The median value of a dimension or measure. |
| `PercentileAggregation` | [PercentileAggregation](shapes-5.md#percentileaggregation) | no |  | An aggregation based on the percentile of values in a dimension or measure. |

### PieChartSortConfiguration

- Kind: structure
- The sort configuration of a pie chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategorySort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the category fields. |
| `CategoryItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of categories that are displayed in a pie chart. |
| `SmallMultiplesSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the small multiples field. |
| `SmallMultiplesLimitConfiguration` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of small multiples panels that are displayed. |

### PivotFieldSortOptions

- Kind: structure
- The field sort options for a pivot table sort configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field ID for the field sort options. |
| `SortBy` | [PivotTableSortBy](shapes-7.md#pivottablesortby) | yes |  | The sort by field for the field sort options. |

### PivotTableSortBy

- Kind: structure
- The sort by field for the field sort options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | [FieldSort](shapes-7.md#fieldsort) | no |  | The field sort (field id, direction) for the pivot table sort by options. |
| `Column` | [ColumnSort](shapes-7.md#columnsort) | no |  | The column sort (field id, direction) for the pivot table sort by options. |
| `DataPath` | [DataPathSort](shapes-7.md#datapathsort) | no |  | The data path sort (data path value, direction) for the pivot table sort by options. |

### PivotTableSortConfiguration

- Kind: structure
- The sort configuration for a `PivotTableVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldSortOptions` | list<[PivotFieldSortOptions](shapes-7.md#pivotfieldsortoptions)> | no | length 0..200 | The field sort options for a pivot table sort configuration. |

### PluginVisualSortConfiguration

- Kind: structure
- Determines how the plugin visual sorts the data during query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PluginVisualTableQuerySort` | [PluginVisualTableQuerySort](shapes-7.md#pluginvisualtablequerysort) | no |  | The table query sorting options for the plugin visual. |

### PluginVisualTableQuerySort

- Kind: structure
- The table query sorting options for the plugin visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RowSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | Determines how data is sorted in the response. |
| `ItemsLimitConfiguration` | [PluginVisualItemsLimitConfiguration](shapes-6.md#pluginvisualitemslimitconfiguration) | no |  | The maximum amount of data to be returned by a query. |

### RadarChartSortConfiguration

- Kind: structure
- The sort configuration of a `RadarChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategorySort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The category sort options of a radar chart. |
| `CategoryItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The category items limit for a radar chart. |
| `ColorSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The color sort configuration of a radar chart. |
| `ColorItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The color items limit of a radar chart. |

### ReferenceLineDataConfiguration

- Kind: structure
- The data configuration of the reference line.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticConfiguration` | [ReferenceLineStaticDataConfiguration](shapes-6.md#referencelinestaticdataconfiguration) | no |  | The static data configuration of the reference line data configuration. |
| `DynamicConfiguration` | [ReferenceLineDynamicDataConfiguration](shapes-7.md#referencelinedynamicdataconfiguration) | no |  | The dynamic configuration of the reference line data configuration. |
| `AxisBinding` | [AxisBinding](shapes-1.md#axisbinding) | no |  | The axis binding type of the reference line. Choose one of the following options:<br>- `PrimaryY`<br>- `SecondaryY` |
| `SeriesType` | [ReferenceLineSeriesType](shapes-6.md#referencelineseriestype) | no |  | The series type of the reference line data configuration. Choose one of the following options:<br>- `BAR`<br>- `LINE` |

### ReferenceLineDynamicDataConfiguration

- Kind: structure
- The dynamic configuration of the reference line data configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the dynamic data targets. |
| `MeasureAggregationFunction` | [AggregationFunction](shapes-7.md#aggregationfunction) | no |  | The aggregation function that is used in the dynamic data. |
| `Calculation` | [NumericalAggregationFunction](shapes-7.md#numericalaggregationfunction) | yes |  | The calculation that is used in the dynamic data. |

### RefreshFrequency

- Kind: structure
- Specifies the interval between each scheduled refresh of a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Interval` | [RefreshInterval](shapes-6.md#refreshinterval) | yes |  | The interval between scheduled refreshes. Valid values are as follows:<br>- `MINUTE15`: The dataset refreshes every 15 minutes. This value is only supported for incremental refreshes. This interval can only be used for one schedule per dataset.<br>- `MINUTE30`:The dataset refreshes every 30 minutes. This value is only supported for incremental refreshes. This interval can only be used for one schedule per dataset.<br>- `HOURLY`: The dataset refreshes every hour. This interval can only be used for one schedule per dataset.<br>- `DAILY`: The dataset refreshes every day.<br>- `WEEKLY`: The dataset refreshes every week.<br>- `MONTHLY`: The dataset refreshes every month. |
| `RefreshOnDay` | [ScheduleRefreshOnEntity](shapes-7.md#schedulerefreshonentity) | no |  | The day of the week that you want to schedule the refresh on. This value is required for weekly and monthly refresh intervals. |
| `Timezone` | string | no |  | The timezone that you want the refresh schedule to use. The timezone ID must match a corresponding ID found on `java.util.time.getAvailableIDs()`. |
| `TimeOfTheDay` | string | no |  | The time of day that you want the datset to refresh. This value is expressed in HH:MM format. This field is not required for schedules that refresh hourly. |

### RefreshSchedule

- Kind: structure
- The refresh schedule of a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleId` | string | yes |  | An identifier for the refresh schedule. |
| `ScheduleFrequency` | [RefreshFrequency](shapes-7.md#refreshfrequency) | yes |  | The frequency for the refresh schedule. |
| `StartAfterDateTime` | timestamp | no |  | Time after which the refresh schedule can be started, expressed in `YYYY-MM-DDTHH:MM:SS` format. |
| `RefreshType` | [IngestionType](shapes-4.md#ingestiontype) | yes |  | The type of refresh that a datset undergoes. Valid values are as follows:<br>- `FULL_REFRESH`: A complete refresh of a dataset.<br>- `INCREMENTAL_REFRESH`: A partial refresh of some rows of a dataset, based on the time window specified.<br>For more information on full and incremental refreshes, see [Refreshing SPICE data](https://docs.aws.amazon.com/quicksight/latest/user/refreshing-imported-data.html) in the Amazon Quick Suite User Guide. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) for the refresh schedule. |

### RegisteredUserSnapshotJobResult

- Kind: structure
- A structure that contains information about files that are requested for registered user during a `StartDashboardSnapshotJob` API call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileGroups` | list<[SnapshotJobResultFileGroup](shapes-7.md#snapshotjobresultfilegroup)> | no |  | A list of `SnapshotJobResultFileGroup` objects that contain information on the files that are requested for registered user during a `StartDashboardSnapshotJob` API call. If the job succeeds, these objects contain the location where the snapshot artifacts are stored. If the job fails, the objects contain information about the error that caused the job to fail. |

### S3Parameters

- Kind: structure
- The parameters for S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManifestFileLocation` | [ManifestFileLocation](shapes-5.md#manifestfilelocation) | yes |  | Location of the Amazon S3 manifest file. This is NULL if the manifest file was uploaded into Quick Sight. |
| `RoleArn` | string | no | length 20..2048 | Use the `RoleArn` structure to override an account-wide role for a specific S3 data source. For example, say an account administrator has turned off all S3 access with an account-wide role. The administrator can then use `RoleArn` to bypass the account-wide role and allow S3 access for the single S3 data source that is specified in the structure, even if the account-wide role forbidding S3 access is still active. |

### S3TablesParameters

- Kind: structure
- The parameters for S3 Tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableBucketArn` | string | no | pattern `^(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-zA-Z0-9-_]{3,63})$` | The Amazon Resource Name (ARN) of the S3 Tables bucket. |

### SankeyDiagramSortConfiguration

- Kind: structure
- The sort configuration of a sankey diagram.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WeightSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the weight fields. |
| `SourceItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of source nodes that are displayed in a sankey diagram. |
| `DestinationItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of destination nodes that are displayed in a sankey diagram. |

### ScatterPlotSortConfiguration

- Kind: structure
- The sort configuration of a scatter plot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScatterPlotLimitConfiguration` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  |  |

### ScheduleRefreshOnEntity

- Kind: structure
- The refresh on entity for weekly or monthly schedules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DayOfWeek` | [DayOfWeek](shapes-3.md#dayofweek) | no |  | The day of the week that you want to schedule a refresh on. |
| `DayOfMonth` | string | no | length 1..17; pattern `^(?:LAST_DAY_OF_MONTH\|1[0-9]\|2[0-8]\|[12]\|[3-9])$` | The day of the month that you want to schedule refresh on. |

### ScheduleState

- Kind: enum
- The state of a knowledge base refresh schedule. Valid values include:<br>- `ENABLED` – The schedule is active and runs refreshes at the configured frequency.<br>- `DISABLED` – The schedule is inactive and doesn't run refreshes.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### SchedulesConfigurations

- Kind: structure
- The schedules configuration for an embedded Quick Sight dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | The schedules configuration for an embedded Quick Sight dashboard. |

### SearchAppsFilter

- Kind: structure
- A filter to apply when searching for apps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [SearchAppsFilterName](shapes-7.md#searchappsfiltername) | yes |  | The name of the filter attribute. |
| `Operator` | [FilterOperator](shapes-3.md#filteroperator) | yes |  | The comparison operator for the filter. |
| `Value` | string | yes |  | The value to filter on. |

### SearchAppsFilterName

- Kind: enum
- The name of a field that you can use to filter app search results. Valid values are:<br>- `APP_ID` – The unique identifier of the app.<br>- `APP_NAME` – The display name of the app.<br>- `DIRECT_QUICKSIGHT_SOLE_OWNER` – An Amazon QuickSight user or group that is the sole direct owner.<br>- `DIRECT_QUICKSIGHT_OWNER` – An Amazon QuickSight user or group with direct owner permissions.<br>- `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` – An Amazon QuickSight user or group with direct viewer or owner permissions.

| Value | Description |
|---|---|
| `APP_ID` |  |
| `APP_NAME` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |

### SearchFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `StringEquals` |  |
| `StringLike` |  |

### SearchFlowsFilter

- Kind: structure
- A structure that contains the filter information when searching flows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [FieldName](shapes-3.md#fieldname) | yes |  | The name of the value that you want to use as a filter, for example `"Name": "DIRECT_QUICKSIGHT_SOLE_OWNER"`.<br>Valid values are defined as follows:<br>- `assetName`: Any flows whose names have a substring match to this value will be returned.<br>- `assetDescription`: Any flows whose descriptions have a substring match to this value will be returned.<br>- `DIRECT_QUICKSIGHT_SOLE_OWNER`: Provide an ARN of a user or group, and any analyses with that ARN listed as the only owner of the analysis are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_OWNER`: Provide an ARN of a user or group, and any analyses with that ARN listed as one of the owners of the analyses are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER`: Provide an ARN of a user or group, and any analyses with that ARN listed as one of the owners or viewers of the analyses are returned. Implicit permissions from folders or groups are not considered. |
| `Operator` | [SearchFilterOperator](shapes-7.md#searchfilteroperator) | yes |  | The comparison operator that you want to use as a filter, for example `"Operator": "StringEquals"`. Valid values are `"StringEquals"` and `"StringLike"`. |
| `Value` | string | yes |  | The value of the named item, in this case `DIRECT_QUICKSIGHT_SOLE_OWNER`, that you want to use as a filter, for example `"Value"`. An example is `"arn:aws:quicksight:us-east-1:1:user/default/UserName1"`. |

### SectionAfterPageBreak

- Kind: structure
- The configuration of a page break after a section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SectionPageBreakStatus](shapes-7.md#sectionpagebreakstatus) | no |  | The option that enables or disables a page break at the end of a section. |

### SectionPageBreakConfiguration

- Kind: structure
- The configuration of a page break for a section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `After` | [SectionAfterPageBreak](shapes-7.md#sectionafterpagebreak) | no |  | The configuration of a page break after a section. |

### SectionPageBreakStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### SelectAllValueOptions

- Kind: enum

| Value | Description |
|---|---|
| `ALL_VALUES` |  |

### SelectableValuesSort

- Kind: structure
- The sort configuration for selectable values in a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Direction` | [ControlSortDirection](shapes-2.md#controlsortdirection) | yes |  | The sort direction for the selectable values. Choose one of the following options:<br>- `ASC`: Sort in ascending order.<br>- `DESC`: Sort in descending order.<br>- `USER_DEFINED_ORDER`: Preserve the order in which the values were entered. |

### SelectedFieldOptions

- Kind: enum

| Value | Description |
|---|---|
| `ALL_FIELDS` |  |

### SelectedSheetsFilterScopeConfiguration

- Kind: structure
- The configuration for applying a filter to specific sheets or visuals. You can apply this filter to multiple visuals that are on one sheet or to all visuals on a sheet.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetVisualScopingConfigurations` | list<[SheetVisualScopingConfiguration](shapes-7.md#sheetvisualscopingconfiguration)> | no | length 1..75 | The sheet ID and visual IDs of the sheet and visuals that the filter is applied to. |

### SelectedTooltipType

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `DETAILED` |  |
| `SHEET` |  |

### SelfUpgradeAdminAction

- Kind: enum

| Value | Description |
|---|---|
| `APPROVE` |  |
| `DENY` |  |
| `VERIFY` |  |

### SelfUpgradeConfiguration

- Kind: structure
- The self-upgrade configuration for the Quick account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelfUpgradeStatus` | [SelfUpgradeStatus](shapes-7.md#selfupgradestatus) | no |  | Status set for the self-upgrade configuration for the Quick account. It can contain the following values:<br>- `AUTO_APPROVAL`: All the self-upgrade requests will be auto approved.<br>- `ADMIN_APPROVAL`: All the self-upgrade requests will require admin approval. |

### SelfUpgradeRequestStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `APPROVED` |  |
| `DENIED` |  |
| `UPDATE_FAILED` |  |
| `VERIFY_FAILED` |  |

### SelfUpgradeStatus

- Kind: enum

| Value | Description |
|---|---|
| `AUTO_APPROVAL` |  |
| `ADMIN_APPROVAL` |  |

### SemanticEntityType

- Kind: structure
- A structure that represents a semantic entity type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | no | length 0..256 | The semantic entity type name. |
| `SubTypeName` | string | no | length 0..256 | The semantic entity sub type name. |
| `TypeParameters` | map<string, string> | no |  | The semantic entity type parameters. |

### SemanticType

- Kind: structure
- A structure that represents a semantic type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | no | length 0..256 | The semantic type name. |
| `SubTypeName` | string | no | length 0..256 | The semantic type sub type name. |
| `TypeParameters` | map<string, string> | no |  | The semantic type parameters. |
| `TruthyCellValue` | string | no | sensitive | The semantic type truthy cell value. |
| `TruthyCellValueSynonyms` | list<string> | no |  | The other names or aliases for the true cell value. |
| `FalseyCellValue` | string | no | sensitive | The semantic type falsey cell value. |
| `FalseyCellValueSynonyms` | list<string> | no |  | The other names or aliases for the false cell value. |

### ServiceAccountCredentials

- Kind: structure
- The service account credentials used for Google Workspace domain-wide delegation. Use this structure when you authenticate a data source connection using domain-wide delegation across your Google Workspace domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdminAccountEmail` | string | yes | length 1..256 | The email address of the Google Workspace administrator account that the service account impersonates through domain-wide delegation. This field is required. |
| `ServiceAccountPrivateKey` | string | yes | length 1600..8000; pattern `^-{5}BEGIN (ENCRYPTED )?PRIVATE KEY-{5}\u000D?\u000A([A-Za-z0-9/+]{64}\u000D?\u000A)*[A-Za-z0-9/+]{1,64}={0,2}\u000D?\u000A-{5}END (ENCRYPTED )?PRIVATE KEY-{5}(\u000D?\u000A)?$`; sensitive | The private key of the Google service account used for domain-wide delegation. This field is required. |
| `ClientEmail` | string | yes | length 1..256 | The client email address of the Google service account used for domain-wide delegation. This field is required. |

### ServiceNowParameters

- Kind: structure
- The parameters for ServiceNow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SiteBaseUrl` | string | yes | length 1..1024 | URL of the base site. |

### ServiceRoleType

- Kind: enum
- The type of service role that Amazon Quick Sight uses to access resources in an Amazon Web Services account. Valid values:<br>- `QUICKSIGHT_MANAGED`: Amazon Quick Sight manages the role.<br>- `CUSTOMER_MANAGED`: You manage the role and its permissions.

| Value | Description |
|---|---|
| `QUICKSIGHT_MANAGED` |  |
| `CUSTOMER_MANAGED` |  |

### ServiceType

- Kind: enum

| Value | Description |
|---|---|
| `REDSHIFT` |  |
| `QBUSINESS` |  |
| `ATHENA` |  |
| `GLUE_DATA_CATALOG` |  |
| `KIRO` |  |

### SessionLifetimeInMinutesInvalidException

- Kind: structure (error, client, HTTP 400)
- The number of minutes specified for the lifetime of a session isn't valid. The session lifetime must be 15-600 minutes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### SessionTag

- Kind: structure
- The key-value pair used for the row-level security tags feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key for the tag. |
| `Value` | string | yes | length 1..256; sensitive | The value that you want to assign the tag. |

### SetParameterValueConfiguration

- Kind: structure
- The configuration of adding parameters in action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationParameterName` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The destination parameter name of the `SetParameterValueConfiguration`. |
| `Value` | [DestinationParameterValueConfiguration](shapes-7.md#destinationparametervalueconfiguration) | yes |  |  |

### ShapeConditionalFormat

- Kind: structure
- The shape conditional formatting of a filled map visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackgroundColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | yes |  | The conditional formatting for the shape background color of a filled map visual. |

### SharePointClientCredentials

- Kind: structure
- The client credentials for connecting to a Microsoft SharePoint data source using two-legged OAuth (2LO) certificate-based authentication. SharePoint connections access documents stored in SharePoint sites and libraries. The tenant ID and client ID are supplied through `SharePointParameters`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyArn` | string | yes | length 1..2048; pattern `^arn:[-a-z0-9]*:kms:[-a-z0-9]*:[0-9]{12}:key/.+$`; sensitive | The Amazon Resource Name (ARN) of the Key Management Service (KMS) key used to encrypt the SharePoint certificate credentials. This field is required. |
| `CertThumbprint` | string | yes | length 1..128; sensitive | The thumbprint of the certificate used for two-legged OAuth (2LO) authentication to SharePoint. This field is required. |

### SharePointParameters

- Kind: structure
- The connection parameters for a SharePoint data source. Provide these parameters in the `DataSourceParameters` object when you create or update a data source that uses SharePoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharePointDomain` | string | yes | length 1..1024 | The SharePoint domain for the data source. |
| `TenantId` | string | no | length 1..100 | The tenant ID for the SharePoint data source. |
| `ClientId` | string | no | length 1..100 | The client ID for the SharePoint data source. |
| `AuthType` | [AuthType](shapes-1.md#authtype) | no |  | The authentication type for the SharePoint data source. Valid values include:<br>- `TWO_LEGGED_OAUTH` – Server-to-server authentication using client credentials that do not require user interaction.<br>- `THREE_LEGGED_OAUTH` – Interactive OAuth that requires user consent. |

### SharedColumnSemanticMetadata

- Kind: structure
- Semantic metadata shared across one or more columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnNames` | list<string> | no | length 1..2000 | The names of the columns this metadata applies to. |
| `ColumnProperties` | list<[ColumnSemanticProperty](shapes-4.md#columnsemanticproperty)> | yes | length 1..3 | The semantic properties for the specified columns. |

### SharedViewConfigurations

- Kind: structure
- The shared view settings of an embedded dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | The shared view settings of an embedded dashboard. |

### SharingModel

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `NAMESPACE` |  |

### SheetBackgroundStyle

- Kind: structure
- The background configuration for sheets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Color` | string | no |  | The solid color background option for sheets. |
| `Gradient` | string | no |  | The gradient background option for sheets. |

### SheetContentType

- Kind: enum

| Value | Description |
|---|---|
| `PAGINATED` |  |
| `INTERACTIVE` |  |

### SheetControlDateTimePickerType

- Kind: enum

| Value | Description |
|---|---|
| `SINGLE_VALUED` |  |
| `DATE_RANGE` |  |

### SheetControlListType

- Kind: enum

| Value | Description |
|---|---|
| `MULTI_SELECT` |  |
| `SINGLE_SELECT` |  |

### SheetControlSliderType

- Kind: enum

| Value | Description |
|---|---|
| `SINGLE_POINT` |  |
| `RANGE` |  |

### SheetControlsOption

- Kind: structure
- Sheet controls option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisibilityState` | [DashboardUIState](shapes-3.md#dashboarduistate) | no |  | Visibility state. |

### SheetImageScalingConfiguration

- Kind: structure
- Determines how the image is scaled

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalingType` | [SheetImageScalingType](shapes-7.md#sheetimagescalingtype) | no |  | The scaling option to use when fitting the image inside the container.<br>Valid values are defined as follows:<br>- `SCALE_TO_WIDTH`: The image takes up the entire width of the container. The image aspect ratio is preserved.<br>- `SCALE_TO_HEIGHT`: The image takes up the entire height of the container. The image aspect ratio is preserved.<br>- `SCALE_TO_CONTAINER`: The image takes up the entire width and height of the container. The image aspect ratio is not preserved.<br>- `SCALE_NONE`: The image is displayed in its original size and is not scaled to the container. |

### SheetImageScalingType

- Kind: enum

| Value | Description |
|---|---|
| `SCALE_TO_WIDTH` |  |
| `SCALE_TO_HEIGHT` |  |
| `SCALE_TO_CONTAINER` |  |
| `SCALE_NONE` |  |

### SheetImageSource

- Kind: structure
- The source of the image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetImageStaticFileSource` | [SheetImageStaticFileSource](shapes-7.md#sheetimagestaticfilesource) | no |  | The source of the static file that contains the image. |

### SheetImageStaticFileSource

- Kind: structure
- The source of the static file that contains the image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticFileId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the static file that contains the image. |

### SheetImageTooltipText

- Kind: structure
- The text that appears in the sheet image tooltip.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlainText` | string | no | length 1..1024 | The plain text format. |

### SheetLayoutElementMaximizationOption

- Kind: structure
- The sheet layout maximization options of a dashbaord.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The status of the sheet layout maximization options of a dashbaord. |

### SheetLayoutGroup

- Kind: structure
- A group of elements within a sheet layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..512; pattern `^[\w\-]+$` | A unique identifier for the group. |
| `Members` | list<[SheetLayoutGroupMember](shapes-7.md#sheetlayoutgroupmember)> | yes | length 2..430 | The members of the group. |

### SheetLayoutGroupMember

- Kind: structure
- A member of a sheet layout group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the group member. |
| `Type` | [SheetLayoutGroupMemberType](shapes-7.md#sheetlayoutgroupmembertype) | yes |  | The type of the group member. |

### SheetLayoutGroupMemberType

- Kind: enum

| Value | Description |
|---|---|
| `ELEMENT` |  |
| `GROUP` |  |

### SheetTooltip

- Kind: structure
- The configuration of the sheet tooltip.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetId` | string | no | length 1..512; pattern `^[\w\-]+$` | The sheet ID of the tooltip sheet that is used by the tooltip. |

### SheetVisualScopingConfiguration

- Kind: structure
- The filter that is applied to the options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The selected sheet that the filter is applied to. |
| `Scope` | [FilterVisualScope](shapes-3.md#filtervisualscope) | yes |  | The scope of the applied entities. Choose one of the following options:<br>- `ALL_VISUALS`<br>- `SELECTED_VISUALS` |
| `VisualIds` | list<string> | no | length 0..75 | The selected visuals that the filter is applied to. |

### ShortFormatText

- Kind: structure
- The text format for the title.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlainText` | string | no | length 1..512 | Plain text format. |
| `RichText` | string | no | length 1..1024 | Rich text. Examples of rich text include bold, underline, and italics. |

### SignupResponse

- Kind: structure
- A `SignupResponse` object that contains a summary of a newly created account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IAMUser` | boolean | no | model default `false` | A Boolean that is `TRUE` if the Amazon Quick Sight uses IAM as an authentication method. |
| `userLoginName` | string | no |  | The user login name for your Amazon Quick Sight account. |
| `accountName` | string | no |  | The name of your Quick Sight account. |
| `directoryType` | string | no |  | The type of Active Directory that is being used to authenticate the Amazon Quick Sight account. Valid values are `SIMPLE_AD`, `AD_CONNECTOR`, and `MICROSOFT_AD`. |

### SimpleAttributeAggregationFunction

- Kind: enum

| Value | Description |
|---|---|
| `UNIQUE_VALUE` |  |

### SimpleClusterMarker

- Kind: structure
- The simple cluster marker of the cluster marker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Color` | string | no | pattern `^#[A-F0-9]{6}$` | The color of the simple cluster marker. |

### SimpleNumericalAggregationFunction

- Kind: enum

| Value | Description |
|---|---|
| `SUM` |  |
| `AVERAGE` |  |
| `MIN` |  |
| `MAX` |  |
| `COUNT` |  |
| `DISTINCT_COUNT` |  |
| `VAR` |  |
| `VARP` |  |
| `STDEV` |  |
| `STDEVP` |  |
| `MEDIAN` |  |

### SimpleTotalAggregationFunction

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `SUM` |  |
| `AVERAGE` |  |
| `MIN` |  |
| `MAX` |  |
| `NONE` |  |

### SingleYAxisOption

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY_Y_AXIS` |  |

### Slot

- Kind: structure
- The definition for the slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SlotId` | string | no | length 0..256 | The slot ID of the slot. |
| `VisualId` | string | no | length 0..256 | The visual ID for the slot. |

### SmallMultiplesAxisPlacement

- Kind: enum

| Value | Description |
|---|---|
| `OUTSIDE` |  |
| `INSIDE` |  |

### SmallMultiplesAxisProperties

- Kind: structure
- Configures the properties of a chart's axes that are used by small multiples panels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scale` | [SmallMultiplesAxisScale](shapes-7.md#smallmultiplesaxisscale) | no |  | Determines whether scale of the axes are shared or independent. The default value is `SHARED`. |
| `Placement` | [SmallMultiplesAxisPlacement](shapes-7.md#smallmultiplesaxisplacement) | no |  | Defines the placement of the axis. By default, axes are rendered `OUTSIDE` of the panels. Axes with `INDEPENDENT` scale are rendered `INSIDE` the panels. |

### SmallMultiplesAxisScale

- Kind: enum

| Value | Description |
|---|---|
| `SHARED` |  |
| `INDEPENDENT` |  |

### SnapshotAnonymousUser

- Kind: structure
- A structure that contains information on the anonymous user configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RowLevelPermissionTags` | list<[SessionTag](shapes-7.md#sessiontag)> | no | length 1..50 | The tags to be used for row-level security (RLS). Make sure that the relevant datasets have RLS tags configured before you start a snapshot export job. You can configure the RLS tags of a dataset with a `DataSet$RowLevelPermissionTagConfiguration` API call.<br>These are not the tags that are used for Amazon Web Services resource tagging. For more information on row level security in Amazon Quick Sight, see [Using Row-Level Security (RLS) with Tags](https://docs.aws.amazon.com/quicksight/latest/user/quicksight-dev-rls-tags.html)in the Quick User Guide. |

### SnapshotAnonymousUserRedacted

- Kind: structure
- Use this structure to redact sensitive information that you provide about an anonymous user from the snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RowLevelPermissionTagKeys` | list<string> | no | length 1..50 | The tag keys for the `RowLevelPermissionTags`. |

### SnapshotDestinationConfiguration

- Kind: structure
- A structure that contains information on the Amazon S3 destinations of the generated snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Destinations` | list<[SnapshotS3DestinationConfiguration](shapes-7.md#snapshots3destinationconfiguration)> | no | length 1..1 | A list of `SnapshotS3DestinationConfiguration` objects that contain Amazon S3 destination configurations. This structure can hold a maximum of 1 `S3DestinationConfiguration`. |

### SnapshotFile

- Kind: structure
- A structure that contains the information for the snapshot that you want to generate. This information is provided by you when you start a new snapshot job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetSelections` | list<[SnapshotFileSheetSelection](shapes-7.md#snapshotfilesheetselection)> | yes | length 1..5 | A list of `SnapshotFileSheetSelection` objects that contain information on the dashboard sheet that is exported. These objects provide information about the snapshot artifacts that are generated during the job. This structure can hold a maximum of 5 CSV configurations, 5 Excel configurations, or 1 configuration for PDF. |
| `FormatType` | [SnapshotFileFormatType](shapes-7.md#snapshotfileformattype) | yes |  | The format of the snapshot file to be generated. You can choose between `CSV`, `Excel`, or `PDF`. |

### SnapshotFileFormatType

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `PDF` |  |
| `EXCEL` |  |

### SnapshotFileGroup

- Kind: structure
- A structure that contains the information on the snapshot files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Files` | list<[SnapshotFile](shapes-7.md#snapshotfile)> | no | length 1..1 | A list of `SnapshotFile` objects that contain the information on the snapshot files that need to be generated. This structure can hold 1 configuration at a time. |

### SnapshotFileSheetSelection

- Kind: structure
- A structure that contains information that identifies the snapshot that needs to be generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The sheet ID of the dashboard to generate the snapshot artifact from. This value is required for CSV, Excel, and PDF format types. |
| `SelectionScope` | [SnapshotFileSheetSelectionScope](shapes-7.md#snapshotfilesheetselectionscope) | yes |  | The selection scope of the visuals on a sheet of a dashboard that you are generating a snapthot of. You can choose one of the following options.<br>- `ALL_VISUALS` - Selects all visuals that are on the sheet. This value is required if the snapshot is a PDF.<br>- `SELECTED_VISUALS` - Select the visual that you want to add to the snapshot. This value is required if the snapshot is a CSV or Excel workbook. |
| `VisualIds` | list<string> | no | length 1..5 | A structure that lists the IDs of the visuals in the selected sheet. Supported visual types are table, pivot table visuals. This value is required if you are generating a CSV or Excel workbook. This value supports a maximum of 1 visual ID for CSV and 5 visual IDs across up to 5 sheet selections for Excel. If you are generating an Excel workbook, the order of the visual IDs provided in this structure determines the order of the worksheets in the Excel file. |

### SnapshotFileSheetSelectionScope

- Kind: enum

| Value | Description |
|---|---|
| `ALL_VISUALS` |  |
| `SELECTED_VISUALS` |  |

### SnapshotJobErrorInfo

- Kind: structure
- An object that contains information on the error that caused the snapshot job to fail.<br>For more information, see [DescribeDashboardSnapshotJobResult API](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_DescribeDashboardSnapshotJobResult.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorMessage` | string | no |  | The error message. |
| `ErrorType` | string | no |  | The error type. |

### SnapshotJobResult

- Kind: structure
- An object that provides information on the result of a snapshot job. This object provides information about the job, the job status, and the location of the generated file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnonymousUsers` | list<[AnonymousUserSnapshotJobResult](shapes-7.md#anonymoususersnapshotjobresult)> | no |  | A list of `AnonymousUserSnapshotJobResult` objects that contain information on anonymous users and their user configurations. This data provided by you when you make a `StartDashboardSnapshotJob` API call. |
| `RegisteredUsers` | list<[RegisteredUserSnapshotJobResult](shapes-7.md#registeredusersnapshotjobresult)> | no |  | A list of `RegisteredUserSnapshotJobResult` objects that contain information about files that are requested for registered user during a `StartDashboardSnapshotJob` API call. |

### SnapshotJobResultErrorInfo

- Kind: structure
- Information on the error that caused the snapshot job to fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorMessage` | string | no |  | The error message. |
| `ErrorType` | string | no |  | The error type. |

### SnapshotJobResultFileGroup

- Kind: structure
- A structure that contains information on the generated snapshot file groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Files` | list<[SnapshotFile](shapes-7.md#snapshotfile)> | no | length 1..1 | A list of `SnapshotFile` objects. |
| `S3Results` | list<[SnapshotJobS3Result](shapes-7.md#snapshotjobs3result)> | no |  | A list of `SnapshotJobS3Result` objects. |

### SnapshotJobS3Result

- Kind: structure
- The Amazon S3 result from the snapshot job. The result includes the `DestinationConfiguration` and the Amazon S3 Uri. If an error occured during the job, the result returns information on the error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DestinationConfiguration` | [SnapshotS3DestinationConfiguration](shapes-7.md#snapshots3destinationconfiguration) | no |  | A list of Amazon S3 bucket configurations that are provided when you make a `StartDashboardSnapshotJob` API call. |
| `S3Uri` | string | no | pattern `^(https\|s3)://([^/]+)/?(.*)$`; sensitive | The Amazon S3 Uri. |
| `ErrorInfo` | list<[SnapshotJobResultErrorInfo](shapes-7.md#snapshotjobresulterrorinfo)> | no |  | An array of error records that describe any failures that occur while the dashboard snapshot job runs. |

### SnapshotJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `RUNNING` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### SnapshotS3DestinationConfiguration

- Kind: structure
- A structure that describes the Amazon S3 settings to use to save the generated dashboard snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketConfiguration` | [S3BucketConfiguration](shapes-6.md#s3bucketconfiguration) | yes |  | A structure that contains details about the Amazon S3 bucket that the generated dashboard snapshot is saved in. |

### SnapshotUserConfiguration

- Kind: structure
- A structure that contains information about the users that the dashboard snapshot is generated for.<br>Important:<br>When using identity-enhanced session credentials, set the UserConfiguration request attribute to null. Otherwise, the request will be invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnonymousUsers` | list<[SnapshotAnonymousUser](shapes-7.md#snapshotanonymoususer)> | no | length 1..1 | An array of records that describe the anonymous users that the dashboard snapshot is generated for. |

### SnapshotUserConfigurationRedacted

- Kind: structure
- A structure that contains information about the users that the dashboard snapshot is generated for. Sensitive user information is excluded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnonymousUsers` | list<[SnapshotAnonymousUserRedacted](shapes-7.md#snapshotanonymoususerredacted)> | no | length 1..1 | An array of records that describe anonymous users that the dashboard snapshot is generated for. Sensitive user information is excluded. |

### SortDirection

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### SourceTable

- Kind: structure
- A source table that provides initial data from either a physical table or parent dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PhysicalTableId` | string | no | length 1..64; pattern `^[0-9a-zA-Z-]*$` | The identifier of the physical table that serves as the data source. |
| `DataSet` | [ParentDataSet](shapes-5.md#parentdataset) | no |  | A parent dataset that serves as the data source instead of a physical table. |

### SpaceContributor

- Kind: structure
- A contributor to an Amazon QuickSight space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userName` | string | no |  | The user name of the contributor. |
| `rawFileSizeBytes` | long | yes |  | The raw file size in bytes contributed by the user. |
| `percentage` | double | no |  | The percentage of total contributions made by the user. |

### SpaceQuickSightResourceDetails

- Kind: union
- The details of a QuickSight resource in a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no |  | The ARN of the QuickSight resource. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
