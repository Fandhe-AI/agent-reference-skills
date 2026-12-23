---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 9/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L2287-L2300 (shape `AnalysisSourceEntity`, lines 2287-2300 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#AnalysisSourceEntity": {
      "type": "structure",
      "members": {
        "SourceTemplate": {
          "target": "com.amazonaws.quicksight#AnalysisSourceTemplate",
          "traits": {
            "smithy.api#documentation": "<p>The source template for the source entity of the analysis.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The source entity of an analysis.</p>"
      }
    },
```

## Options / Props

### AggFunction

- Kind: structure
- The definition of an Agg function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Aggregation` | [AggType](shapes-1.md#aggtype) | no |  | The aggregation of an Agg function. |
| `AggregationFunctionParameters` | map<string, string> | no |  | The aggregation parameters for an Agg function. |
| `Period` | [TopicTimeGranularity](shapes-9.md#topictimegranularity) | no |  | The period of an Agg function. |
| `PeriodField` | string | no | length 0..256 | The period field for an Agg function. |

### AggregateOperation

- Kind: structure
- A transform operation that groups rows by specified columns and applies aggregation functions to calculate summary values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for this operation. |
| `Source` | [TransformOperationSource](shapes-9.md#transformoperationsource) | yes |  | The source transform operation that provides input data for the aggregation. |
| `GroupByColumnNames` | list<string> | no | length 0..128 | The list of column names to group by when performing the aggregation. Rows with the same values in these columns will be grouped together. |
| `Aggregations` | list<[Aggregation](shapes-3.md#aggregation)> | yes | length 0..128 | The list of aggregation functions to apply to the grouped data, such as `SUM`, `COUNT`, or `AVERAGE`. |

### AnalysisSourceEntity

- Kind: structure
- The source entity of an analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceTemplate` | [AnalysisSourceTemplate](shapes-9.md#analysissourcetemplate) | no |  | The source template for the source entity of the analysis. |

### AnalysisSourceTemplate

- Kind: structure
- The source template of an analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetReferences` | list<[DataSetReference](shapes-3.md#datasetreference)> | yes | length 0.. | The dataset references of the source template of an analysis. |
| `TopicReferences` | list<[TopicReference](shapes-9.md#topicreference)> | no | length 1.. | The topic references of the source template of an analysis. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the source template of an analysis. |

### AppendOperation

- Kind: structure
- A transform operation that combines rows from two data sources by stacking them vertically (union operation).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for this operation. |
| `FirstSource` | [TransformOperationSource](shapes-9.md#transformoperationsource) | no |  | The first data source to be included in the append operation. |
| `SecondSource` | [TransformOperationSource](shapes-9.md#transformoperationsource) | no |  | The second data source to be appended to the first source. |
| `AppendedColumns` | list<[AppendedColumn](shapes-1.md#appendedcolumn)> | yes | length 0..2048 | The list of columns to include in the appended result, mapping columns from both sources. |

### CastColumnTypesOperation

- Kind: structure
- A transform operation that changes the data types of one or more columns in the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for this operation. |
| `Source` | [TransformOperationSource](shapes-9.md#transformoperationsource) | yes |  | The source transform operation that provides input data for the type casting. |
| `CastColumnTypeOperations` | list<[CastColumnTypeOperation](shapes-2.md#castcolumntypeoperation)> | yes | length 0..2048 | The list of column type casting operations to perform. |

### ColumnHierarchy

- Kind: structure
- The option that determines the hierarchy of the fields for a visual element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExplicitHierarchy` | [ExplicitHierarchy](shapes-8.md#explicithierarchy) | no |  | The option that determines the hierarchy of the fields that are built within a visual's field wells. These fields can't be duplicated to other visuals. |
| `DateTimeHierarchy` | [DateTimeHierarchy](shapes-8.md#datetimehierarchy) | no |  | The option that determines the hierarchy of any `DateTime` fields. |
| `PredefinedHierarchy` | [PredefinedHierarchy](shapes-9.md#predefinedhierarchy) | no |  | The option that determines the hierarchy of the fields that are defined during data preparation. These fields are available to use in any analysis that uses the data source. |

### ComparativeOrder

- Kind: structure
- A structure that represents a comparative order.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UseOrdering` | [ColumnOrderingType](shapes-2.md#columnorderingtype) | no |  | The ordering type for a column. Valid values for this structure are `GREATER_IS_BETTER`, `LESSER_IS_BETTER` and `SPECIFIED`. |
| `SpecifedOrder` | list<string> | no |  | The list of columns to be used in the ordering. |
| `TreatUndefinedSpecifiedValues` | [UndefinedSpecifiedValueType](shapes-9.md#undefinedspecifiedvaluetype) | no |  | The treat of undefined specified values. Valid values for this structure are `LEAST` and `MOST`. |

### ContributionAnalysisTimeRanges

- Kind: structure
- The definition for the `ContributionAnalysisTimeRanges`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartRange` | [TopicIRFilterOption](shapes-9.md#topicirfilteroption) | no |  | The start range for the `ContributionAnalysisTimeRanges`. |
| `EndRange` | [TopicIRFilterOption](shapes-9.md#topicirfilteroption) | no |  | The end range for the `ContributionAnalysisTimeRanges`. |

### CreateColumnsOperation

- Kind: structure
- A transform operation that creates calculated columns. Columns created in one such operation form a lexical closure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | no | length 1..64 | Alias for this operation. |
| `Source` | [TransformOperationSource](shapes-9.md#transformoperationsource) | no |  | The source transform operation that provides input data for creating new calculated columns. |
| `Columns` | list<[CalculatedColumn](shapes-2.md#calculatedcolumn)> | yes | length 0..256 | Calculated columns to create. |

### CustomActionURLOperation

- Kind: structure
- The URL operation that opens a link to another webpage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `URLTemplate` | string | yes | length 1..2048 | THe URL link of the `CustomActionURLOperation`. |
| `URLTarget` | [URLTargetConfiguration](shapes-9.md#urltargetconfiguration) | yes |  | The target of the `CustomActionURLOperation`.<br>Valid values are defined as follows:<br>- `NEW_TAB`: Opens the target URL in a new browser tab.<br>- `NEW_WINDOW`: Opens the target URL in a new browser window.<br>- `SAME_TAB`: Opens the target URL in the same browser tab. |

### CustomInstruction

- Kind: structure
- A custom instruction that provides guidance on how the dataset should be consumed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InlineCustomInstruction` | [InlineCustomInstruction](shapes-9.md#inlinecustominstruction) | no |  | An inline custom instruction containing text and optional uploaded document metadata. |

### DashboardSourceEntity

- Kind: structure
- Dashboard source entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceTemplate` | [DashboardSourceTemplate](shapes-9.md#dashboardsourcetemplate) | no |  | Source template. |

### DashboardSourceTemplate

- Kind: structure
- Dashboard source template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetReferences` | list<[DataSetReference](shapes-3.md#datasetreference)> | yes | length 0.. | Dataset references. |
| `TopicReferences` | list<[TopicReference](shapes-9.md#topicreference)> | no | length 1.. | The topic references for the source template of a dashboard. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the resource. |

### DataAggregation

- Kind: structure
- A structure that represents a data aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetRowDateGranularity` | [TopicTimeGranularity](shapes-9.md#topictimegranularity) | no |  | The level of time precision that is used to aggregate `DateTime` values. |
| `DefaultDateColumnName` | string | no | length 0..256 | The column name for the default date. |

### DataSetSemanticMetadata

- Kind: structure
- Semantic metadata for a dataset, including a description and custom instructions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | [DataSetSemanticDescription](shapes-3.md#datasetsemanticdescription) | no |  | A description of the dataset. |
| `CustomInstructions` | list<[CustomInstruction](shapes-9.md#custominstruction)> | no | length 1..2 | A list of custom instructions that guide how the dataset should be consumed. |

### DatasetMetadata

- Kind: structure
- A structure that represents a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | yes |  | The Amazon Resource Name (ARN) of the dataset. |
| `DatasetName` | string | no | length 0..256 | The name of the dataset. |
| `DatasetDescription` | string | no | length 0..256 | The description of the dataset. |
| `DataAggregation` | [DataAggregation](shapes-9.md#dataaggregation) | no |  | The definition of a data aggregation. |
| `Filters` | list<[TopicFilter](shapes-9.md#topicfilter)> | no |  | The list of filter definitions. |
| `Columns` | list<[TopicColumn](shapes-9.md#topiccolumn)> | no |  | The list of column definitions. |
| `CalculatedFields` | list<[TopicCalculatedField](shapes-9.md#topiccalculatedfield)> | no |  | The list of calculated field definitions. |
| `NamedEntities` | list<[TopicNamedEntity](shapes-9.md#topicnamedentity)> | no |  | The list of named entities definitions. |

### DefaultFormatting

- Kind: structure
- A structure that represents a default formatting definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayFormat` | [DisplayFormat](shapes-3.md#displayformat) | no |  | The display format. Valid values for this structure are `AUTO`, `PERCENT`, `CURRENCY`, `NUMBER`, `DATE`, and `STRING`. |
| `DisplayFormatOptions` | [DisplayFormatOptions](shapes-9.md#displayformatoptions) | no |  | The additional options for display formatting. |

### DisplayFormatOptions

- Kind: structure
- A structure that represents additional options for display formatting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UseBlankCellFormat` | boolean | no | model default `false` | A Boolean value that indicates whether to use blank cell format. |
| `BlankCellFormat` | string | no | length 0..256 | Determines the blank cell format. |
| `DateFormat` | string | no | length 0..256 | Determines the `DateTime` format. |
| `DecimalSeparator` | [TopicNumericSeparatorSymbol](shapes-9.md#topicnumericseparatorsymbol) | no |  | Determines the decimal separator. |
| `GroupingSeparator` | string | no | length 0..256 | Determines the grouping separator. |
| `UseGrouping` | boolean | no | model default `false` | A Boolean value that indicates whether to use grouping. |
| `FractionDigits` | integer | no | model default `0` | Determines the number of fraction digits. |
| `Prefix` | string | no | length 0..256 | The prefix value for a display format. |
| `Suffix` | string | no | length 0..256 | The suffix value for a display format. |
| `UnitScaler` | [NumberScale](shapes-5.md#numberscale) | no |  | The unit scaler. Valid values for this structure are: `NONE`, `AUTO`, `THOUSANDS`, `MILLIONS`, `BILLIONS`, and `TRILLIONS`. |
| `NegativeFormat` | [NegativeFormat](shapes-5.md#negativeformat) | no |  | The negative format. |
| `CurrencySymbol` | string | no | length 0..256 | The currency symbol, such as `USD`. |

### FileSource

- Kind: structure
- A physical table type that contains the schema and upload settings for a file-based data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceArn` | string | yes |  | The Amazon Resource Name (ARN) for the data source. |
| `UploadSettings` | [UploadSettings](shapes-9.md#uploadsettings) | no |  | Information about the format for the source file. |
| `SheetIndex` | integer | yes | model default `0` | The zero-based index of the sheet to use within the file. For files that contain multiple sheets, this identifies which sheet to read. Files that contain a single sheet, or that have no concept of sheets, use sheet 0. |
| `InputColumns` | list<[InputColumn](shapes-4.md#inputcolumn)> | yes | length 0..2048 | The column schema of the file. |

### FilterAggMetrics

- Kind: structure
- The definition for the `FilterAggMetrics`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricOperand` | [Identifier](shapes-4.md#identifier) | no |  | The metric operand of the `FilterAggMetrics`. |
| `Function` | [AggType](shapes-1.md#aggtype) | no |  | The function for the `FilterAggMetrics`. |
| `SortDirection` | [TopicSortDirection](shapes-9.md#topicsortdirection) | no |  | The sort direction for `FilterAggMetrics`. |

### FiltersOperation

- Kind: structure
- A transform operation that applies one or more filter conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for this operation. |
| `Source` | [TransformOperationSource](shapes-9.md#transformoperationsource) | yes |  | The source transform operation that provides input data for filtering. |
| `FilterOperations` | list<[FilterOperation](shapes-3.md#filteroperation)> | yes | length 0..128 | The list of filter operations to apply. |

### ImageCustomActionOperation

- Kind: structure
- The operation that is defined by the custom action.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NavigationOperation` | [CustomActionNavigationOperation](shapes-5.md#customactionnavigationoperation) | no |  |  |
| `URLOperation` | [CustomActionURLOperation](shapes-9.md#customactionurloperation) | no |  |  |
| `SetParametersOperation` | [CustomActionSetParametersOperation](shapes-7.md#customactionsetparametersoperation) | no |  |  |

### InlineCustomInstruction

- Kind: structure
- An inline custom instruction with text content and optional file upload metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstructionText` | string | yes | length 0..50000; sensitive | The instruction text content. |
| `UploadedDocumentMetadata` | [UploadedDocumentMetadata](shapes-9.md#uploadeddocumentmetadata) | no |  | Metadata about an uploaded document associated with this instruction. |

### JoinOperation

- Kind: structure
- A transform operation that combines data from two sources based on specified join conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for this operation. |
| `LeftOperand` | [TransformOperationSource](shapes-9.md#transformoperationsource) | yes |  | The left operand for the join operation. |
| `RightOperand` | [TransformOperationSource](shapes-9.md#transformoperationsource) | yes |  | The right operand for the join operation. |
| `Type` | [JoinOperationType](shapes-5.md#joinoperationtype) | yes |  | The type of join to perform, such as `INNER`, `LEFT`, `RIGHT`, or `OUTER`. |
| `OnClause` | string | yes | length 1..512; sensitive | The join condition that specifies how to match rows between the left and right operands. |
| `LeftOperandProperties` | [JoinOperandProperties](shapes-5.md#joinoperandproperties) | no |  | Properties that control how the left operand's columns are handled in the join result. |
| `RightOperandProperties` | [JoinOperandProperties](shapes-5.md#joinoperandproperties) | no |  | Properties that control how the right operand's columns are handled in the join result. |

### LayerCustomActionOperation

- Kind: structure
- The operation that is defined by the custom action.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterOperation` | [CustomActionFilterOperation](shapes-8.md#customactionfilteroperation) | no |  |  |
| `NavigationOperation` | [CustomActionNavigationOperation](shapes-5.md#customactionnavigationoperation) | no |  |  |
| `URLOperation` | [CustomActionURLOperation](shapes-9.md#customactionurloperation) | no |  |  |
| `SetParametersOperation` | [CustomActionSetParametersOperation](shapes-7.md#customactionsetparametersoperation) | no |  |  |

### LogicalTable

- Kind: structure
- A logical table is a unit that joins and that data transformations operate on. A logical table has a source, which can be either a physical table or result of a join. When a logical table points to a physical table, the logical table acts as a mutable copy of that physical table through transform operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | A display name for the logical table. |
| `DataTransforms` | list<[TransformOperation](shapes-9.md#transformoperation)> | no | length 1..2048 | Transform operations that act on this logical table. For this structure to be valid, only one of the attributes can be non-null. |
| `Source` | [LogicalTableSource](shapes-5.md#logicaltablesource) | yes |  | Source of this logical table. |

### NamedEntitySort

- Kind: structure
- A structure that represents a sort for a named entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | string | yes | length 0..256 | The name of the field that is used for the sort. |
| `Direction` | [TopicSortDirection](shapes-9.md#topicsortdirection) | yes |  | The direction of the sort. Valid values are `ASCENDING` and `DESCENDING`. |

### PerformanceConfiguration

- Kind: structure
- The configuration for the performance optimization of the dataset that contains a `UniqueKey` configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UniqueKeys` | list<[UniqueKey](shapes-9.md#uniquekey)> | no | length 1..1 | A `UniqueKey` configuration. |

### PhysicalTable

- Kind: union
- A view of a data source that contains information about the shape of the data in the underlying source. This is a variant type structure. For this structure to be valid, only one of the attributes can be non-null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RelationalTable` | [RelationalTable](shapes-6.md#relationaltable) | no |  | A physical table type for relational data sources. |
| `CustomSql` | [CustomSql](shapes-4.md#customsql) | no |  | A physical table type built from the results of the custom SQL query. |
| `S3Source` | [S3Source](shapes-9.md#s3source) | no |  | A physical table type for an S3 data source. |
| `SaaSTable` | [SaaSTable](shapes-8.md#saastable) | no |  | A physical table type for Software-as-a-Service (SaaS) sources. |
| `FileSource` | [FileSource](shapes-9.md#filesource) | no |  | A physical table type for a file data source. |

### PredefinedHierarchy

- Kind: structure
- The option that determines the hierarchy of the fields that are defined during data preparation. These fields are available to use in any analysis that uses the data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HierarchyId` | string | yes | length 1..512 | The hierarchy ID of the predefined hierarchy. |
| `Columns` | list<[ColumnIdentifier](shapes-2.md#columnidentifier)> | yes | length 1..10 | The list of columns that define the predefined hierarchy. |
| `DrillDownFilters` | list<[DrillDownFilter](shapes-8.md#drilldownfilter)> | no | length 0..10 | The option that determines the drill down filters for the predefined hierarchy. |

### ProjectOperation

- Kind: structure
- A transform operation that projects columns. Operations that come after a projection can only refer to projected columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | no | length 1..64 | Alias for this operation. |
| `Source` | [TransformOperationSource](shapes-9.md#transformoperationsource) | no |  | The source transform operation that provides input data for column projection. |
| `ProjectedColumns` | list<string> | yes | length 0..2048 | Projected columns. |

### RenameColumnsOperation

- Kind: structure
- A transform operation that renames one or more columns in the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for this operation. |
| `Source` | [TransformOperationSource](shapes-9.md#transformoperationsource) | yes |  | The source transform operation that provides input data for column renaming. |
| `RenameColumnOperations` | list<[RenameColumnOperation](shapes-6.md#renamecolumnoperation)> | yes | length 0..2048 | The list of column rename operations to perform, specifying old and new column names. |

### S3Source

- Kind: structure
- A physical table type for an S3 data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceArn` | string | yes |  | The Amazon Resource Name (ARN) for the data source. |
| `UploadSettings` | [UploadSettings](shapes-9.md#uploadsettings) | no |  | Information about the format for the S3 source file or files. |
| `InputColumns` | list<[InputColumn](shapes-4.md#inputcolumn)> | yes | length 0..2048 | A physical table type for an S3 data source.<br>Note:<br>For files that aren't JSON, only `STRING` data types are supported in input columns. |

### SemanticModelConfiguration

- Kind: structure
- Configuration for the semantic model that defines how prepared data is structured for analysis and reporting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableMap` | map<string, [SemanticTable](shapes-8.md#semantictable)> | no | length 1..1 | A map of semantic tables that define the analytical structure. |
| `SemanticMetadata` | list<[DataSetSemanticMetadata](shapes-9.md#datasetsemanticmetadata)> | no | length 1..1 | The dataset-level semantic metadata, including a description and custom instructions. |

### TableFieldLinkConfiguration

- Kind: structure
- The link configuration of a table field URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | [URLTargetConfiguration](shapes-9.md#urltargetconfiguration) | yes |  | The URL target (new tab, new window, same tab) for the table link configuration. |
| `Content` | [TableFieldLinkContentConfiguration](shapes-8.md#tablefieldlinkcontentconfiguration) | yes |  | The URL content (text, icon) for the table link configuration. |

### TableFieldURLConfiguration

- Kind: structure
- The URL configuration for a table field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LinkConfiguration` | [TableFieldLinkConfiguration](shapes-9.md#tablefieldlinkconfiguration) | no |  | The link configuration of a table field URL. |
| `ImageConfiguration` | [TableFieldImageConfiguration](shapes-8.md#tablefieldimageconfiguration) | no |  | The image configuration of a table field URL. |

### TemplateSourceAnalysis

- Kind: structure
- The source analysis of the template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the resource. |
| `DataSetReferences` | list<[DataSetReference](shapes-3.md#datasetreference)> | yes | length 0.. | A structure containing information about the dataset references used as placeholders in the template. |
| `TopicReferences` | list<[TopicReference](shapes-9.md#topicreference)> | no | length 1.. | A structure containing information about the topic references used as placeholders in the template. |

### TemplateSourceEntity

- Kind: structure
- The source entity of the template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceAnalysis` | [TemplateSourceAnalysis](shapes-9.md#templatesourceanalysis) | no |  | The source analysis, if it is based on an analysis. |
| `SourceTemplate` | [TemplateSourceTemplate](shapes-8.md#templatesourcetemplate) | no |  | The source template, if it is based on an template. |

### TimeRangeFilterValue

- Kind: structure
- The value of a time range filter.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticValue` | timestamp | no |  | The static input value. |
| `RollingDate` | [RollingDateConfiguration](shapes-6.md#rollingdateconfiguration) | no |  | The rolling date input value. |
| `Parameter` | string | no | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The parameter type input value. |

### TooltipTarget

- Kind: enum

| Value | Description |
|---|---|
| `BOTH` |  |
| `BAR` |  |
| `LINE` |  |

### TooltipTitleType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `PRIMARY_VALUE` |  |

### TopBottomComputationType

- Kind: enum

| Value | Description |
|---|---|
| `TOP` |  |
| `BOTTOM` |  |

### TopBottomSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `PERCENT_DIFFERENCE` |  |
| `ABSOLUTE_DIFFERENCE` |  |

### TopicCalculatedField

- Kind: structure
- A structure that represents a calculated field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CalculatedFieldName` | string | yes | length 0..256; sensitive | The calculated field name. |
| `CalculatedFieldDescription` | string | no | length 0..500; sensitive | The calculated field description. |
| `Expression` | string | yes | length 1..4096; sensitive | The calculated field expression. |
| `CalculatedFieldSynonyms` | list<string> | no |  | The other names or aliases for the calculated field. |
| `IsIncludedInTopic` | boolean | no | model default `false` | A boolean value that indicates if a calculated field is included in the topic. |
| `DisableIndexing` | boolean | no |  | A Boolean value that indicates if a calculated field is visible in the autocomplete. |
| `ColumnDataRole` | [ColumnDataRole](shapes-2.md#columndatarole) | no |  | The column data role for a calculated field. Valid values for this structure are `DIMENSION` and `MEASURE`. |
| `TimeGranularity` | [TopicTimeGranularity](shapes-9.md#topictimegranularity) | no |  | The level of time precision that is used to aggregate `DateTime` values. |
| `DefaultFormatting` | [DefaultFormatting](shapes-9.md#defaultformatting) | no |  | The default formatting definition. |
| `Aggregation` | [DefaultAggregation](shapes-3.md#defaultaggregation) | no |  | The default aggregation. Valid values for this structure are `SUM`, `MAX`, `MIN`, `COUNT`, `DISTINCT_COUNT`, and `AVERAGE`. |
| `ComparativeOrder` | [ComparativeOrder](shapes-9.md#comparativeorder) | no |  | The order in which data is displayed for the calculated field when it's used in a comparative context. |
| `SemanticType` | [SemanticType](shapes-7.md#semantictype) | no |  | The semantic type. |
| `AllowedAggregations` | list<[AuthorSpecifiedAggregation](shapes-1.md#authorspecifiedaggregation)> | no |  | The list of aggregation types that are allowed for the calculated field. Valid values for this structure are `COUNT`, `DISTINCT_COUNT`, `MIN`, `MAX`, `MEDIAN`, `SUM`, `AVERAGE`, `STDEV`, `STDEVP`, `VAR`, `VARP`, and `PERCENTILE`. |
| `NotAllowedAggregations` | list<[AuthorSpecifiedAggregation](shapes-1.md#authorspecifiedaggregation)> | no |  | The list of aggregation types that are not allowed for the calculated field. Valid values for this structure are `COUNT`, `DISTINCT_COUNT`, `MIN`, `MAX`, `MEDIAN`, `SUM`, `AVERAGE`, `STDEV`, `STDEVP`, `VAR`, `VARP`, and `PERCENTILE`. |
| `NeverAggregateInFilter` | boolean | no | model default `false` | A Boolean value that indicates whether to never aggregate calculated field in filters. |
| `CellValueSynonyms` | list<[CellValueSynonym](shapes-2.md#cellvaluesynonym)> | no |  | The other names or aliases for the calculated field cell value. |
| `NonAdditive` | boolean | no |  | The non additive for the table style target. |

### TopicCategoryFilter

- Kind: structure
- A structure that represents a category filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoryFilterFunction` | [CategoryFilterFunction](shapes-2.md#categoryfilterfunction) | no |  | The category filter function. Valid values for this structure are `EXACT` and `CONTAINS`. |
| `CategoryFilterType` | [CategoryFilterType](shapes-2.md#categoryfiltertype) | no |  | The category filter type. This element is used to specify whether a filter is a simple category filter or an inverse category filter. |
| `Constant` | [TopicCategoryFilterConstant](shapes-9.md#topiccategoryfilterconstant) | no | sensitive | The constant used in a category filter. |
| `Inverse` | boolean | no | model default `false` | A Boolean value that indicates if the filter is inverse. |
| `NullFilter` | [NullFilterType](shapes-5.md#nullfiltertype) | no |  | The `null` filter that is applied to the category filter. |

### TopicCategoryFilterConstant

- Kind: structure
- A constant used in a category filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConstantType` | [ConstantType](shapes-2.md#constanttype) | no |  | The type of category filter constant. This element is used to specify whether a constant is a singular or collective. Valid values are `SINGULAR` and `COLLECTIVE`. |
| `SingularConstant` | string | no | length 0..256; sensitive | A singular constant used in a category filter. This element is used to specify a single value for the constant. |
| `CollectiveConstant` | [CollectiveConstant](shapes-2.md#collectiveconstant) | no |  | A collective constant used in a category filter. This element is used to specify a list of values for the constant. |

### TopicColumn

- Kind: structure
- Represents a column in a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | yes | length 0..256 | The name of the column. |
| `ColumnFriendlyName` | string | no | length 0..256; sensitive | A user-friendly name for the column. |
| `ColumnDescription` | string | no | length 0..500; sensitive | A description of the column and its contents. |
| `ColumnSynonyms` | list<string> | no |  | The other names or aliases for the column. |
| `ColumnDataRole` | [ColumnDataRole](shapes-2.md#columndatarole) | no |  | The role of the column in the data. Valid values are `DIMENSION` and `MEASURE`. |
| `Aggregation` | [DefaultAggregation](shapes-3.md#defaultaggregation) | no |  | The type of aggregation that is performed on the column data when it's queried. |
| `IsIncludedInTopic` | boolean | no | model default `false` | A Boolean value that indicates whether the column is included in the query results. |
| `DisableIndexing` | boolean | no |  | A Boolean value that indicates whether the column shows in the autocomplete functionality. |
| `ComparativeOrder` | [ComparativeOrder](shapes-9.md#comparativeorder) | no |  | The order in which data is displayed for the column when it's used in a comparative context. |
| `SemanticType` | [SemanticType](shapes-7.md#semantictype) | no |  | The semantic type of data contained in the column. |
| `TimeGranularity` | [TopicTimeGranularity](shapes-9.md#topictimegranularity) | no |  | The level of time precision that is used to aggregate `DateTime` values. |
| `AllowedAggregations` | list<[AuthorSpecifiedAggregation](shapes-1.md#authorspecifiedaggregation)> | no |  | The list of aggregation types that are allowed for the column. Valid values for this structure are `COUNT`, `DISTINCT_COUNT`, `MIN`, `MAX`, `MEDIAN`, `SUM`, `AVERAGE`, `STDEV`, `STDEVP`, `VAR`, `VARP`, and `PERCENTILE`. |
| `NotAllowedAggregations` | list<[AuthorSpecifiedAggregation](shapes-1.md#authorspecifiedaggregation)> | no |  | The list of aggregation types that are not allowed for the column. Valid values for this structure are `COUNT`, `DISTINCT_COUNT`, `MIN`, `MAX`, `MEDIAN`, `SUM`, `AVERAGE`, `STDEV`, `STDEVP`, `VAR`, `VARP`, and `PERCENTILE`. |
| `DefaultFormatting` | [DefaultFormatting](shapes-9.md#defaultformatting) | no |  | The default formatting used for values in the column. |
| `NeverAggregateInFilter` | boolean | no | model default `false` | A Boolean value that indicates whether to aggregate the column data when it's used in a filter context. |
| `CellValueSynonyms` | list<[CellValueSynonym](shapes-2.md#cellvaluesynonym)> | no |  | The other names or aliases for the column cell value. |
| `NonAdditive` | boolean | no |  | The non additive value for the column. |

### TopicConfigOptions

- Kind: structure
- Configuration options for a `Topic`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QBusinessInsightsEnabled` | boolean | no |  | Enables Amazon Q Business Insights for a `Topic`. |

### TopicConfiguration

- Kind: structure
- The configuration of a topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Placeholder` | string | no |  | The placeholder for the topic configuration. |
| `DataSetSchema` | [DataSetSchema](shapes-3.md#datasetschema) | no |  | Topic schema. |
| `ColumnGroupSchemaList` | list<[ColumnGroupSchema](shapes-2.md#columngroupschema)> | no | length 0..500 | The list of column group schemas in the topic configuration. |

### TopicConstantValue

- Kind: structure
- The definition for a `TopicConstantValue`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConstantType` | [ConstantType](shapes-2.md#constanttype) | no |  | The constant type of a `TopicConstantValue`. |
| `Value` | string | no | length 0..1024 | The value of the `TopicConstantValue`. |
| `Minimum` | string | no | length 0..1024 | The minimum for the `TopicConstantValue`. |
| `Maximum` | string | no | length 0..1024 | The maximum for the `TopicConstantValue`. |
| `ValueList` | list<[CollectiveConstantEntry](shapes-2.md#collectiveconstantentry)> | no | length 0..2000 | The value list of the `TopicConstantValue`. |

### TopicDateRangeFilter

- Kind: structure
- A filter used to restrict data based on a range of dates or times.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Inclusive` | boolean | no | model default `false` | A Boolean value that indicates whether the date range filter should include the boundary values. If set to true, the filter includes the start and end dates. If set to false, the filter excludes them. |
| `Constant` | [TopicRangeFilterConstant](shapes-9.md#topicrangefilterconstant) | no | sensitive | The constant used in a date range filter. |
| `NullFilter` | [NullFilterType](shapes-5.md#nullfiltertype) | no |  | The `null` filter that is applied to the date range filter. |

### TopicDetails

- Kind: structure
- A structure that describes the details of a topic, such as its name, description, and associated data sets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128 | The name of the topic. |
| `Description` | string | no | length 0..256 | The description of the topic. |
| `UserExperienceVersion` | [TopicUserExperienceVersion](shapes-9.md#topicuserexperienceversion) | no |  | The user experience version of a topic. |
| `DataSets` | list<[DatasetMetadata](shapes-9.md#datasetmetadata)> | no |  | The data sets that the topic is associated with. |
| `ConfigOptions` | [TopicConfigOptions](shapes-9.md#topicconfigoptions) | no |  | Configuration options for a `Topic`. |

### TopicFilter

- Kind: structure
- A structure that represents a filter used to select items for a topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterDescription` | string | no | length 0..500; sensitive | A description of the filter used to select items for a topic. |
| `FilterClass` | [FilterClass](shapes-3.md#filterclass) | no |  | The class of the filter. Valid values for this structure are `ENFORCED_VALUE_FILTER`, `CONDITIONAL_VALUE_FILTER`, and `NAMED_VALUE_FILTER`. |
| `FilterName` | string | yes | length 0..256 | The name of the filter. |
| `FilterSynonyms` | list<string> | no |  | The other names or aliases for the filter. |
| `OperandFieldName` | string | yes | length 0..256 | The name of the field that the filter operates on. |
| `FilterType` | [NamedFilterType](shapes-5.md#namedfiltertype) | no |  | The type of the filter. Valid values for this structure are `CATEGORY_FILTER`, `NUMERIC_EQUALITY_FILTER`, `NUMERIC_RANGE_FILTER`, `DATE_RANGE_FILTER`, and `RELATIVE_DATE_FILTER`. |
| `CategoryFilter` | [TopicCategoryFilter](shapes-9.md#topiccategoryfilter) | no |  | The category filter that is associated with this filter. |
| `NumericEqualityFilter` | [TopicNumericEqualityFilter](shapes-9.md#topicnumericequalityfilter) | no |  | The numeric equality filter. |
| `NumericRangeFilter` | [TopicNumericRangeFilter](shapes-9.md#topicnumericrangefilter) | no |  | The numeric range filter. |
| `DateRangeFilter` | [TopicDateRangeFilter](shapes-9.md#topicdaterangefilter) | no |  | The date range filter. |
| `RelativeDateFilter` | [TopicRelativeDateFilter](shapes-9.md#topicrelativedatefilter) | no |  | The relative date filter. |
| `NullFilter` | [TopicNullFilter](shapes-9.md#topicnullfilter) | no |  | The null filter. |

### TopicFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `QUICKSIGHT_USER` |  |
| `QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `TOPIC_NAME` |  |

### TopicFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `StringEquals` |  |
| `StringLike` |  |

### TopicIRComparisonMethod

- Kind: structure
- The definition of a `TopicIRComparisonMethod`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ComparisonMethodType](shapes-2.md#comparisonmethodtype) | no |  | The type for the `TopicIRComparisonMethod`. |
| `Period` | [TopicTimeGranularity](shapes-9.md#topictimegranularity) | no |  | The period for the `TopicIRComparisonMethod`. |
| `WindowSize` | integer | no | model default `0` | The window size for the `TopicIRComparisonMethod`. |

### TopicIRContributionAnalysis

- Kind: structure
- The definition for a `TopicIRContributionAnalysis`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Factors` | list<[ContributionAnalysisFactor](shapes-2.md#contributionanalysisfactor)> | no | length 0..50 | The factors for a `TopicIRContributionAnalysis`. |
| `TimeRanges` | [ContributionAnalysisTimeRanges](shapes-9.md#contributionanalysistimeranges) | no |  | The time ranges for the `TopicIRContributionAnalysis`. |
| `Direction` | [ContributionAnalysisDirection](shapes-2.md#contributionanalysisdirection) | no |  | The direction for the `TopicIRContributionAnalysis`. |
| `SortType` | [ContributionAnalysisSortType](shapes-2.md#contributionanalysissorttype) | no |  | The sort type for the `TopicIRContributionAnalysis`. |

### TopicIRFilterFunction

- Kind: enum

| Value | Description |
|---|---|
| `CONTAINS` |  |
| `EXACT` |  |
| `STARTS_WITH` |  |
| `ENDS_WITH` |  |
| `CONTAINS_STRING` |  |
| `PREVIOUS` |  |
| `THIS` |  |
| `LAST` |  |
| `NEXT` |  |
| `NOW` |  |

### TopicIRFilterOption

- Kind: structure
- The definition for a `TopicIRFilterOption`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterType` | [TopicIRFilterType](shapes-9.md#topicirfiltertype) | no |  | The filter type for the `TopicIRFilterOption`. |
| `FilterClass` | [FilterClass](shapes-3.md#filterclass) | no |  | The filter class for the `TopicIRFilterOption`. |
| `OperandField` | [Identifier](shapes-4.md#identifier) | no |  | The operand field for the `TopicIRFilterOption`. |
| `Function` | [TopicIRFilterFunction](shapes-9.md#topicirfilterfunction) | no |  | The function for the `TopicIRFilterOption`. |
| `Constant` | [TopicConstantValue](shapes-9.md#topicconstantvalue) | no |  | The constant for the `TopicIRFilterOption`. |
| `Inverse` | boolean | no | model default `false` | The inverse for the `TopicIRFilterOption`. |
| `NullFilter` | [NullFilterOption](shapes-5.md#nullfilteroption) | no |  | The null filter for the `TopicIRFilterOption`. |
| `Aggregation` | [AggType](shapes-1.md#aggtype) | no |  | The aggregation for the `TopicIRFilterOption`. |
| `AggregationFunctionParameters` | map<string, string> | no |  | The aggregation function parameters for the `TopicIRFilterOption`. |
| `AggregationPartitionBy` | list<[AggregationPartitionBy](shapes-8.md#aggregationpartitionby)> | no | length 0..50 | The `AggregationPartitionBy` for the `TopicIRFilterOption`. |
| `Range` | [TopicConstantValue](shapes-9.md#topicconstantvalue) | no |  | The range for the `TopicIRFilterOption`. |
| `Inclusive` | boolean | no | model default `false` | The inclusive for the `TopicIRFilterOption`. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The time granularity for the `TopicIRFilterOption`. |
| `LastNextOffset` | [TopicConstantValue](shapes-9.md#topicconstantvalue) | no |  | The last next offset for the `TopicIRFilterOption`. |
| `AggMetrics` | list<[FilterAggMetrics](shapes-9.md#filteraggmetrics)> | no | length 0..100 | The agg metrics for the `TopicIRFilterOption`. |
| `TopBottomLimit` | [TopicConstantValue](shapes-9.md#topicconstantvalue) | no |  | The `TopBottomLimit` for the `TopicIRFilterOption`. |
| `SortDirection` | [TopicSortDirection](shapes-9.md#topicsortdirection) | no |  | The sort direction for the `TopicIRFilterOption`. |
| `Anchor` | [Anchor](shapes-8.md#anchor) | no |  | The anchor for the `TopicIRFilterOption`. |

### TopicIRFilterType

- Kind: enum

| Value | Description |
|---|---|
| `CATEGORY_FILTER` |  |
| `NUMERIC_EQUALITY_FILTER` |  |
| `NUMERIC_RANGE_FILTER` |  |
| `DATE_RANGE_FILTER` |  |
| `RELATIVE_DATE_FILTER` |  |
| `TOP_BOTTOM_FILTER` |  |
| `EQUALS` |  |
| `RANK_LIMIT_FILTER` |  |
| `ACCEPT_ALL_FILTER` |  |

### TopicIRGroupBy

- Kind: structure
- The definition for a `TopicIRGroupBy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [Identifier](shapes-4.md#identifier) | no |  | The field name for the `TopicIRGroupBy`. |
| `TimeGranularity` | [TopicTimeGranularity](shapes-9.md#topictimegranularity) | no |  | The time granularity for the `TopicIRGroupBy`. |
| `Sort` | [TopicSortClause](shapes-9.md#topicsortclause) | no |  | The sort for the `TopicIRGroupBy`. |
| `DisplayFormat` | [DisplayFormat](shapes-3.md#displayformat) | no |  | The display format for the `TopicIRGroupBy`. |
| `DisplayFormatOptions` | [DisplayFormatOptions](shapes-9.md#displayformatoptions) | no |  |  |
| `NamedEntity` | [NamedEntityRef](shapes-5.md#namedentityref) | no |  | The named entity for the `TopicIRGroupBy`. |

### TopicIRMetric

- Kind: structure
- The definition for a `TopicIRMetric`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricId` | [Identifier](shapes-4.md#identifier) | no |  | The metric ID for the `TopicIRMetric`. |
| `Function` | [AggFunction](shapes-9.md#aggfunction) | no |  | The function for the `TopicIRMetric`. |
| `Operands` | list<[Identifier](shapes-4.md#identifier)> | no | length 0..25 | The operands for the `TopicIRMetric`. |
| `ComparisonMethod` | [TopicIRComparisonMethod](shapes-9.md#topicircomparisonmethod) | no |  | The comparison method for the `TopicIRMetric`. |
| `Expression` | string | no | length 1..4096; sensitive | The expression for the `TopicIRMetric`. |
| `CalculatedFieldReferences` | list<[Identifier](shapes-4.md#identifier)> | no | length 0..250 | The calculated field references for the `TopicIRMetric`. |
| `DisplayFormat` | [DisplayFormat](shapes-3.md#displayformat) | no |  | The display format for the `TopicIRMetric`. |
| `DisplayFormatOptions` | [DisplayFormatOptions](shapes-9.md#displayformatoptions) | no |  |  |
| `NamedEntity` | [NamedEntityRef](shapes-5.md#namedentityref) | no |  | The named entity for the `TopicIRMetric`. |

### TopicIdentifierDeclaration

- Kind: structure
- A topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..2048 | The identifier of the topic, typically the topic's name. |
| `TopicArn` | string | yes |  | The Amazon Resource Name (ARN) of the topic. |

### TopicNamedEntity

- Kind: structure
- A structure that represents a named entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityName` | string | yes | length 0..256 | The name of the named entity. |
| `EntityDescription` | string | no | length 0..500; sensitive | The description of the named entity. |
| `EntitySynonyms` | list<string> | no |  | The other names or aliases for the named entity. |
| `SemanticEntityType` | [SemanticEntityType](shapes-7.md#semanticentitytype) | no |  | The type of named entity that a topic represents. |
| `Definition` | list<[NamedEntityDefinition](shapes-6.md#namedentitydefinition)> | no |  | The definition of a named entity. |
| `Sort` | list<[NamedEntitySort](shapes-9.md#namedentitysort)> | no | length 0..1 | The sort configuration of the named entity. |
| `RankOrder` | integer | no |  | The rank order of the named entity. |
| `PresentationOrder` | integer | no |  | The presentation order of the named entity. |

### TopicNullFilter

- Kind: structure
- The structure that represents a null filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NullFilterType` | [NullFilterType](shapes-5.md#nullfiltertype) | no |  | The type of the null filter. Valid values for this type are `NULLS_ONLY`, `NON_NULLS_ONLY`, and `ALL_VALUES`. |
| `Constant` | [TopicSingularFilterConstant](shapes-9.md#topicsingularfilterconstant) | no | sensitive |  |
| `Inverse` | boolean | no | model default `false` | A Boolean value that indicates if the filter is inverse. |

### TopicNumericEqualityFilter

- Kind: structure
- A filter that filters topics based on the value of a numeric field. The filter includes only topics whose numeric field value matches the specified value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Constant` | [TopicSingularFilterConstant](shapes-9.md#topicsingularfilterconstant) | no | sensitive | The constant used in a numeric equality filter. |
| `Aggregation` | [NamedFilterAggType](shapes-5.md#namedfilteraggtype) | no |  | An aggregation function that specifies how to calculate the value of a numeric field for a topic. Valid values for this structure are `NO_AGGREGATION`, `SUM`, `AVERAGE`, `COUNT`, `DISTINCT_COUNT`, `MAX`, `MEDIAN`, `MIN`, `STDEV`, `STDEVP`, `VAR`, and `VARP`. |
| `Inverse` | boolean | no | model default `false` | A Boolean value that indicates if the filter is inverse. |
| `NullFilter` | [NullFilterType](shapes-5.md#nullfiltertype) | no |  | The `null` filter that is applied to the numeric equality filter. |

### TopicNumericRangeFilter

- Kind: structure
- A filter that filters topics based on the value of a numeric field. The filter includes only topics whose numeric field value falls within the specified range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Inclusive` | boolean | no | model default `false` | A Boolean value that indicates whether the endpoints of the numeric range are included in the filter. If set to true, topics whose numeric field value is equal to the endpoint values will be included in the filter. If set to false, topics whose numeric field value is equal to the endpoint values will be excluded from the filter. |
| `Constant` | [TopicRangeFilterConstant](shapes-9.md#topicrangefilterconstant) | no | sensitive | The constant used in a numeric range filter. |
| `Aggregation` | [NamedFilterAggType](shapes-5.md#namedfilteraggtype) | no |  | An aggregation function that specifies how to calculate the value of a numeric field for a topic, Valid values for this structure are `NO_AGGREGATION`, `SUM`, `AVERAGE`, `COUNT`, `DISTINCT_COUNT`, `MAX`, `MEDIAN`, `MIN`, `STDEV`, `STDEVP`, `VAR`, and `VARP`. |
| `Inverse` | boolean | no | model default `false` | A Boolean value that indicates if the filter is inverse. |
| `NullFilter` | [NullFilterType](shapes-5.md#nullfiltertype) | no |  | The `null` filter that is applied to the numeric range filter. |

### TopicNumericSeparatorSymbol

- Kind: enum

| Value | Description |
|---|---|
| `COMMA` |  |
| `DOT` |  |

### TopicRangeFilterConstant

- Kind: structure
- A constant value that is used in a range filter to specify the endpoints of the range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConstantType` | [ConstantType](shapes-2.md#constanttype) | no |  | The data type of the constant value that is used in a range filter. Valid values for this structure are `RANGE`. |
| `RangeConstant` | [RangeConstant](shapes-6.md#rangeconstant) | no |  | The value of the constant that is used to specify the endpoints of a range filter. |

### TopicReference

- Kind: structure
- Topic reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicPlaceholder` | string | yes | length 1..2048 | Topic placeholder. |
| `TopicArn` | string | yes |  | Topic Amazon Resource Name (ARN). |

### TopicRefreshDetails

- Kind: structure
- The details about the refresh of a topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RefreshArn` | string | no |  | The Amazon Resource Name (ARN) of the topic refresh. |
| `RefreshId` | string | no |  | The ID of the refresh, which occurs as a result of topic creation or topic update. |
| `RefreshStatus` | [TopicRefreshStatus](shapes-9.md#topicrefreshstatus) | no |  | The status of the refresh job that indicates whether the job is still running, completed successfully, or failed. |

### TopicRefreshSchedule

- Kind: structure
- A structure that represents a topic refresh schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEnabled` | boolean | yes |  | A Boolean value that controls whether to schedule is enabled. |
| `BasedOnSpiceSchedule` | boolean | yes | model default `false` | A Boolean value that controls whether to schedule runs at the same schedule that is specified in SPICE dataset. |
| `StartingAt` | timestamp | no |  | The starting date and time for the refresh schedule. |
| `Timezone` | string | no | length 0..256 | The timezone that you want the refresh schedule to use. |
| `RepeatAt` | string | no | length 0..256 | The time of day when the refresh should run, for example, Monday-Sunday. |
| `TopicScheduleType` | [TopicScheduleType](shapes-9.md#topicscheduletype) | no |  | The type of refresh schedule. Valid values for this structure are `HOURLY`, `DAILY`, `WEEKLY`, and `MONTHLY`. |

### TopicRefreshScheduleSummary

- Kind: structure
- A summary of the refresh schedule details for a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetId` | string | no | length 0..256 | The ID of the dataset. |
| `DatasetArn` | string | no |  | The Amazon Resource Name (ARN) of the dataset. |
| `DatasetName` | string | no | length 0..256 | The name of the dataset. |
| `RefreshSchedule` | [TopicRefreshSchedule](shapes-9.md#topicrefreshschedule) | no |  | The definition of a refresh schedule. |

### TopicRefreshStatus

- Kind: enum

| Value | Description |
|---|---|
| `INITIALIZED` |  |
| `RUNNING` |  |
| `FAILED` |  |
| `COMPLETED` |  |
| `CANCELLED` |  |

### TopicRelativeDateFilter

- Kind: structure
- A structure that represents a relative date filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeGranularity` | [TopicTimeGranularity](shapes-9.md#topictimegranularity) | no |  | The level of time precision that is used to aggregate `DateTime` values. |
| `RelativeDateFilterFunction` | [TopicRelativeDateFilterFunction](shapes-9.md#topicrelativedatefilterfunction) | no |  | The function to be used in a relative date filter to determine the range of dates to include in the results. Valid values for this structure are `BEFORE`, `AFTER`, and `BETWEEN`. |
| `Constant` | [TopicSingularFilterConstant](shapes-9.md#topicsingularfilterconstant) | no | sensitive | The constant used in a relative date filter. |
| `NullFilter` | [NullFilterType](shapes-5.md#nullfiltertype) | no |  | The `null` filter that is applied to the relative date filter. |

### TopicRelativeDateFilterFunction

- Kind: enum

| Value | Description |
|---|---|
| `PREVIOUS` |  |
| `THIS` |  |
| `LAST` |  |
| `NEXT` |  |
| `NOW` |  |

### TopicScheduleType

- Kind: enum

| Value | Description |
|---|---|
| `HOURLY` |  |
| `DAILY` |  |
| `WEEKLY` |  |
| `MONTHLY` |  |

### TopicSearchFilter

- Kind: structure
- The filter that is used to search for a topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [TopicFilterOperator](shapes-9.md#topicfilteroperator) | yes |  | The operator like equals or like. |
| `Name` | [TopicFilterAttribute](shapes-9.md#topicfilterattribute) | yes |  | The name of the topic search filter. |
| `Value` | string | yes | sensitive | The value of the topic search filter. |

### TopicSingularFilterConstant

- Kind: structure
- A structure that represents a singular filter constant, used in filters to specify a single value to match against.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConstantType` | [ConstantType](shapes-2.md#constanttype) | no |  | The type of the singular filter constant. Valid values for this structure are `SINGULAR`. |
| `SingularConstant` | string | no | length 0..256; sensitive | The value of the singular filter constant. |

### TopicSortClause

- Kind: structure
- The definition for a `TopicSortClause`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operand` | [Identifier](shapes-4.md#identifier) | no |  | The operand for a `TopicSortClause`. |
| `SortDirection` | [TopicSortDirection](shapes-9.md#topicsortdirection) | no |  | The sort direction for the `TopicSortClause`. |

### TopicSortDirection

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### TopicSummary

- Kind: structure
- A topic summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicId` | string | no | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID for the topic. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | no | length 1..128 | The name of the topic. |
| `UserExperienceVersion` | [TopicUserExperienceVersion](shapes-9.md#topicuserexperienceversion) | no |  | The user experience version of the topic. |

### TopicTemplate

- Kind: structure
- The definition for a `TopicTemplate`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateType` | string | no | length 0..256 | The template type for the `TopicTemplate`. |
| `Slots` | list<[Slot](shapes-7.md#slot)> | no |  | The slots for the `TopicTemplate`. |

### TopicTimeGranularity

- Kind: enum

| Value | Description |
|---|---|
| `SECOND` |  |
| `MINUTE` |  |
| `HOUR` |  |
| `DAY` |  |
| `WEEK` |  |
| `MONTH` |  |
| `QUARTER` |  |
| `YEAR` |  |

### TopicUserExperienceVersion

- Kind: enum

| Value | Description |
|---|---|
| `LEGACY` |  |
| `NEW_READER_EXPERIENCE` |  |

### TopicV2DataSetReference

- Kind: structure
- A structure that represents a data set reference of a topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetArn` | string | yes |  | The Amazon Resource Name (ARN) of the data set. |
| `DataSetName` | string | no | length 0..256 | The name of the data set. |

### TopicV2DataSetRelation

- Kind: structure
- A structure that represents a relation between two data sets of a topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Left` | [TopicV2DataSetRelationEndpoint](shapes-9.md#topicv2datasetrelationendpoint) | yes |  | The left endpoint of the data set relation. |
| `Right` | [TopicV2DataSetRelationEndpoint](shapes-9.md#topicv2datasetrelationendpoint) | yes |  | The right endpoint of the data set relation. |

### TopicV2DataSetRelationEndpoint

- Kind: structure
- A structure that represents an endpoint of a data set relation of a topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetArn` | string | yes |  | The Amazon Resource Name (ARN) of the data set at this endpoint of the relation. |
| `ColumnNames` | list<string> | yes | length 1..5 | The names of the columns that are used in the data set relation. |

### TopicV2Details

- Kind: structure
- The definition of a topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The name of the topic. |
| `Description` | string | no | length 0..256 | The description of the topic. |
| `DataSets` | list<[TopicV2DataSetReference](shapes-9.md#topicv2datasetreference)> | no | length 1..100 | The data sets that the topic is associated with. |
| `DataSetRelations` | list<[TopicV2DataSetRelation](shapes-9.md#topicv2datasetrelation)> | no | length 0..100 | The relations between the data sets that the topic is associated with. |

### TopicV2PublishOption

- Kind: enum

| Value | Description |
|---|---|
| `DRAFT` |  |
| `PUBLISH` |  |

### TopicV2Summary

- Kind: structure
- A summary of the topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicId` | string | no | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | no | length 1..128 | The name of the topic. |

### TotalAggregationFunction

- Kind: structure
- An aggregation function that aggregates the total values of a measure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SimpleTotalAggregationFunction` | [SimpleTotalAggregationFunction](shapes-7.md#simpletotalaggregationfunction) | no |  | A built in aggregation function for total values. |

### TotalAggregationOption

- Kind: structure
- The total aggregation settings map of a field id.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field id that's associated with the total aggregation option. |
| `TotalAggregationFunction` | [TotalAggregationFunction](shapes-9.md#totalaggregationfunction) | yes |  | The total aggregation function that you want to set for a specified field id. |

### TransformOperation

- Kind: union
- A data transformation on a logical table. This is a variant type structure. For this structure to be valid, only one of the attributes can be non-null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectOperation` | [ProjectOperation](shapes-9.md#projectoperation) | no |  | An operation that projects columns. Operations that come after a projection can only refer to projected columns. |
| `FilterOperation` | [FilterOperation](shapes-3.md#filteroperation) | no |  | An operation that filters rows based on some condition. |
| `CreateColumnsOperation` | [CreateColumnsOperation](shapes-9.md#createcolumnsoperation) | no |  | An operation that creates calculated columns. Columns created in one such operation form a lexical closure. |
| `RenameColumnOperation` | [RenameColumnOperation](shapes-6.md#renamecolumnoperation) | no |  | An operation that renames a column. |
| `CastColumnTypeOperation` | [CastColumnTypeOperation](shapes-2.md#castcolumntypeoperation) | no |  | A transform operation that casts a column to a different type. |
| `TagColumnOperation` | [TagColumnOperation](shapes-8.md#tagcolumnoperation) | no |  | An operation that tags a column with additional information. |
| `UntagColumnOperation` | [UntagColumnOperation](shapes-9.md#untagcolumnoperation) | no |  |  |
| `OverrideDatasetParameterOperation` | [OverrideDatasetParameterOperation](shapes-5.md#overridedatasetparameteroperation) | no |  |  |

### TransformOperationSource

- Kind: structure
- Specifies the source of data for a transform operation, including the source operation and column mappings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformOperationId` | string | yes | length 1..64; pattern `^[0-9a-zA-Z-]*$` | The identifier of the transform operation that provides input data. |
| `ColumnIdMappings` | list<[DataSetColumnIdMapping](shapes-3.md#datasetcolumnidmapping)> | no | length 1..2048 | The mappings between source column identifiers and target column identifiers for this transformation. |

### TransposedColumnType

- Kind: enum

| Value | Description |
|---|---|
| `ROW_HEADER_COLUMN` |  |
| `VALUE_COLUMN` |  |

### TransposedTableOption

- Kind: structure
- The column option of the transposed table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnIndex` | integer | no | range 0..9999 | The index of a columns in a transposed table. The index range is 0-9999. |
| `ColumnWidth` | string | no |  | The width of a column in a transposed table. |
| `ColumnType` | [TransposedColumnType](shapes-9.md#transposedcolumntype) | yes |  | The column type of the column in a transposed table. Choose one of the following options:<br>- `ROW_HEADER_COLUMN`: Refers to the leftmost column of the row header in the transposed table.<br>- `VALUE_COLUMN`: Refers to all value columns in the transposed table. |

### TreeMapSortConfiguration

- Kind: structure
- The sort configuration of a tree map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TreeMapSort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of group by fields. |
| `TreeMapGroupItemsLimitConfiguration` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of groups that are displayed. |

### TrinoParameters

- Kind: structure
- The parameters that are required to connect to a Trino data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | The host name of the Trino data source. |
| `Port` | integer | yes | range 1..65535 | The port for the Trino data source. |
| `Catalog` | string | yes | length 0..128 | The catalog name for the Trino data source. |

### TwitterParameters

- Kind: structure
- The parameters for Twitter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Query` | string | yes | length 1..256 | Twitter query string. |
| `MaxRows` | integer | yes | range 1.. | Maximum number of rows to query Twitter. |

### UIColorPalette

- Kind: structure
- The theme colors that apply to UI and to charts, excluding data colors. The colors description is a hexadecimal color code that consists of six alphanumerical characters, prefixed with `#`, for example #37BFF5. For more information, see [Using Themes in Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/themes-in-quicksight.html) in the Quick Sight User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryForeground` | string | no | pattern `^#[A-F0-9]{6}$` | The color of text and other foreground elements that appear over the primary background regions, such as grid lines, borders, table banding, icons, and so on. |
| `PrimaryBackground` | string | no | pattern `^#[A-F0-9]{6}$` | The background color that applies to visuals and other high emphasis UI. |
| `SecondaryForeground` | string | no | pattern `^#[A-F0-9]{6}$` | The foreground color that applies to any sheet title, sheet control text, or UI that appears over the secondary background. |
| `SecondaryBackground` | string | no | pattern `^#[A-F0-9]{6}$` | The background color that applies to the sheet background and sheet controls. |
| `Accent` | string | no | pattern `^#[A-F0-9]{6}$` | This color is that applies to selected states and buttons. |
| `AccentForeground` | string | no | pattern `^#[A-F0-9]{6}$` | The foreground color that applies to any text or other elements that appear over the accent color. |
| `Danger` | string | no | pattern `^#[A-F0-9]{6}$` | The color that applies to error messages. |
| `DangerForeground` | string | no | pattern `^#[A-F0-9]{6}$` | The foreground color that applies to any text or other elements that appear over the error color. |
| `Warning` | string | no | pattern `^#[A-F0-9]{6}$` | This color that applies to warning and informational messages. |
| `WarningForeground` | string | no | pattern `^#[A-F0-9]{6}$` | The foreground color that applies to any text or other elements that appear over the warning color. |
| `Success` | string | no | pattern `^#[A-F0-9]{6}$` | The color that applies to success messages, for example the check mark for a successful download. |
| `SuccessForeground` | string | no | pattern `^#[A-F0-9]{6}$` | The foreground color that applies to any text or other elements that appear over the success color. |
| `Dimension` | string | no | pattern `^#[A-F0-9]{6}$` | The color that applies to the names of fields that are identified as dimensions. |
| `DimensionForeground` | string | no | pattern `^#[A-F0-9]{6}$` | The foreground color that applies to any text or other elements that appear over the dimension color. |
| `Measure` | string | no | pattern `^#[A-F0-9]{6}$` | The color that applies to the names of fields that are identified as measures. |
| `MeasureForeground` | string | no | pattern `^#[A-F0-9]{6}$` | The foreground color that applies to any text or other elements that appear over the measure color. |

### URLTargetConfiguration

- Kind: enum

| Value | Description |
|---|---|
| `NEW_TAB` |  |
| `NEW_WINDOW` |  |
| `SAME_TAB` |  |

### UndefinedSpecifiedValueType

- Kind: enum

| Value | Description |
|---|---|
| `LEAST` |  |
| `MOST` |  |

### UniqueKey

- Kind: structure
- A `UniqueKey` configuration that references a dataset column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnNames` | list<string> | yes | length 1..1 | The name of the column that is referenced in the `UniqueKey` configuration. |

### UnmaterializedCalculatedColumn

- Kind: structure
- A calculated column that is not materialized in the prepared data. The column is computed at analysis time and can use aggregate expressions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnId` | string | yes | length 1..256 | A unique ID to identify the unmaterialized calculated column. |
| `ColumnName` | string | yes | length 1..128 | The name of the unmaterialized calculated column. |
| `Expression` | string | yes | length 1..250000; sensitive | An expression that defines the unmaterialized calculated column. |
| `Type` | [ColumnDataType](shapes-2.md#columndatatype) | no |  | The data type of the unmaterialized calculated column. |
| `SubType` | [ColumnDataSubType](shapes-2.md#columndatasubtype) | no |  | The sub data type of the unmaterialized calculated column. |

### UnpivotOperation

- Kind: structure
- A transform operation that converts columns into rows, normalizing the data structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for this operation. |
| `Source` | [TransformOperationSource](shapes-9.md#transformoperationsource) | yes |  | The source transform operation that provides input data for unpivoting. |
| `ColumnsToUnpivot` | list<[ColumnToUnpivot](shapes-2.md#columntounpivot)> | yes | length 0..100 | The list of columns to unpivot from the source data. |
| `UnpivotedLabelColumnName` | string | yes | length 1..128 | The name for the new column that will contain the unpivoted column names. |
| `UnpivotedLabelColumnId` | string | yes | length 1..256 | A unique identifier for the new column that will contain the unpivoted column names. |
| `UnpivotedValueColumnName` | string | yes | length 1..128 | The name for the new column that will contain the unpivoted values. |
| `UnpivotedValueColumnId` | string | yes | length 1..256 | A unique identifier for the new column that will contain the unpivoted values. |

### UnsupportedPricingPlanException

- Kind: structure (error, client, HTTP 403)
- This error indicates that you are calling an embedding operation in Amazon Quick Sight without the required pricing plan on your Amazon Web Services account. Before you can use embedding for anonymous users, a Quick Suite administrator needs to add capacity pricing to Quick Sight. You can do this on the Manage Quick Suite page.<br>After capacity pricing is added, you can use the `[GetDashboardEmbedUrl](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_GetDashboardEmbedUrl.html)` API operation with the `--identity-type ANONYMOUS` option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### UnsupportedUserEditionException

- Kind: structure (error, client, HTTP 403)
- This error indicates that you are calling an operation on an Amazon Quick Suite subscription where the edition doesn't include support for that operation. Amazon Quick Suite currently has Standard Edition and Enterprise Edition. Not every operation and capability is available in every edition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### UntagColumnOperation

- Kind: structure
- A transform operation that removes tags associated with a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | yes | length 1..128 | The column that this operation acts on. |
| `TagNames` | list<[ColumnTagName](shapes-2.md#columntagname)> | yes |  | The column tags to remove from this column. |

### UploadSettings

- Kind: structure
- Information about the format for a source file or files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [FileFormat](shapes-3.md#fileformat) | no |  | File format. |
| `StartFromRow` | integer | no | range 1.. | A row number to start reading data from. |
| `ContainsHeader` | boolean | no |  | Whether the file has a header row, or the files each have a header row. |
| `TextQualifier` | [TextQualifier](shapes-8.md#textqualifier) | no |  | Text qualifier. |
| `Delimiter` | string | no | length 1..1 | The delimiter between values in the file. |
| `CustomCellAddressRange` | string | no |  | A custom cell address range for Excel files, specifying which cells to import from the spreadsheet. |

### UploadedDocumentMetadata

- Kind: structure
- Metadata for an uploaded document associated with a custom instruction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..127 | The name of the uploaded document. |

### UserIdentifier

- Kind: union
- A structure that contains information to identify a user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | sensitive | The name of the user that you want to get identity context for. |
| `Email` | string | no | sensitive | The email address of the user that you want to get identity context for. |
| `UserArn` | string | no |  | The Amazon Resource Name (ARN) of the user that you want to get identity context for. |

### UserIndexCapacity

- Kind: structure
- A summary of a user's index capacity consumption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userArn` | string | no |  | The ARN of the user. |
| `userName` | string | no |  | The username of the user. |
| `email` | string | no |  | The email address of the user. |
| `role` | string | no |  | The role of the user. |
| `totalCapacityBytes` | long | no |  | The total index capacity consumed by the user in bytes. |
| `totalKBCapacityBytes` | long | no |  | The total index capacity consumed by the user's knowledge bases in bytes. |
| `totalSpaceCapacityBytes` | long | no |  | The total index capacity consumed by the user's spaces in bytes. |
| `kbCount` | integer | no |  | The number of knowledge bases owned by the user. |
| `spaceCount` | integer | no |  | The number of spaces owned by the user. |

### UserIndexCapacityFilter

- Kind: union
- A filter for user index capacity queries. Only one filter type can be specified per request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userNameOrEmail` | [UserNameOrEmailFilter](shapes-9.md#usernameoremailfilter) | no |  | Filter users by username or email prefix. |
| `totalCapacityBytes` | [CapacityBytesRangeFilter](shapes-2.md#capacitybytesrangefilter) | no |  | Filter users by total capacity range in bytes. |

### UserIndexCapacitySortBy

- Kind: enum
- The field to sort user index capacity results by.

| Value | Description |
|---|---|
| `TOTAL_CAPACITY_BYTES` |  |

### UserIndexCapacitySortOrder

- Kind: enum
- The sort order for user index capacity results.

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### UserLimits

- Kind: structure
- The effective limits for an Amazon Quick Sight user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userName` | string | yes |  | The name of the user. |
| `namespace` | string | yes |  | The namespace of the user. |
| `effectiveLimits` | list<[EffectiveLimit](shapes-6.md#effectivelimit)> | yes |  | A list of effective limits for the user. |

### UserLimitsEntry

- Kind: structure
- Identifies a user for the `BatchDescribeUserLimits` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userName` | string | yes |  | The name of the user. |
| `namespace` | string | yes |  | The namespace of the user. |

### UserNameOrEmailFilter

- Kind: structure
- A filter that matches users by username or email prefix.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | string | yes | length 0..256 | The prefix to match against username or email (starts-with match). |

### UserRole

- Kind: enum

| Value | Description |
|---|---|
| `ADMIN` |  |
| `AUTHOR` |  |
| `READER` |  |
| `RESTRICTED_AUTHOR` |  |
| `RESTRICTED_READER` |  |
| `ADMIN_PRO` |  |
| `AUTHOR_PRO` |  |
| `READER_PRO` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
