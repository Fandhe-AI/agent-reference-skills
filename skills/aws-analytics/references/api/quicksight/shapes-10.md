---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 10/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L25706-L25719 (shape `DateAxisOptions`, lines 25706-25719 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#DateAxisOptions": {
      "type": "structure",
      "members": {
        "MissingDateVisibility": {
          "target": "com.amazonaws.quicksight#Visibility",
          "traits": {
            "smithy.api#documentation": "<p>Determines whether or not missing dates are displayed.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The options that determine how a date axis is displayed.</p>"
      }
    },
```

## Options / Props

### AxisDataOptions

- Kind: structure
- The data options for an axis.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumericAxisOptions` | [NumericAxisOptions](shapes-5.md#numericaxisoptions) | no |  | The options for an axis with a numeric field. |
| `DateAxisOptions` | [DateAxisOptions](shapes-10.md#dateaxisoptions) | no |  | The options for an axis with a date field. |

### AxisTickLabelOptions

- Kind: structure
- The tick label options of an axis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelOptions` | [LabelOptions](shapes-10.md#labeloptions) | no |  | Determines whether or not the axis ticks are visible. |
| `RotationAngle` | double | no |  | The rotation angle of the axis tick labels. |

### BarChartDefaultSeriesSettings

- Kind: structure
- The options that determine the default presentation of all bar series in `BarChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DecalSettings` | [DecalSettings](shapes-10.md#decalsettings) | no |  | Decal settings for all bar series in the visual. |
| `BorderSettings` | [BorderSettings](shapes-10.md#bordersettings) | no |  | Border settings for all bar series in the visual. |

### BarChartSeriesSettings

- Kind: structure
- Options that determine the presentation of a bar series in the visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DecalSettings` | [DecalSettings](shapes-10.md#decalsettings) | no |  | Decal settings for the bar series. |
| `BorderSettings` | [BorderSettings](shapes-10.md#bordersettings) | no |  | Border settings for the bar series. |

### BarSeriesItem

- Kind: structure
- The series item configuration of a `BarChartVisual`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldBarSeriesItem` | [FieldBarSeriesItem](shapes-10.md#fieldbarseriesitem) | no |  | The field series item configuration of a `BarChartVisual`. |
| `DataFieldBarSeriesItem` | [DataFieldBarSeriesItem](shapes-10.md#datafieldbarseriesitem) | no |  | The data field series item configuration of a `BarChartVisual`. |

### BorderSettings

- Kind: structure
- Border settings configuration for visual elements, including visibility, width, and color properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BorderVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Visibility setting for the border. |
| `BorderWidth` | string | no |  | Width of the border. Valid range is from 1px to 8px. |
| `BorderColor` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | Color of the border. |

### BoxPlotOptions

- Kind: structure
- The options of a box plot visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StyleOptions` | [BoxPlotStyleOptions](shapes-2.md#boxplotstyleoptions) | no |  | The style options of the box plot. |
| `OutlierVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of the outlier in a box plot. |
| `AllDataPointsVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of all data points of the box plot. |

### ChartAxisLabelOptions

- Kind: structure
- The label options for an axis on a chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of an axis label on a chart. Choose one of the following options:<br>- `VISIBLE`: Shows the axis.<br>- `HIDDEN`: Hides the axis. |
| `SortIconVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility configuration of the sort icon on a chart's axis label. |
| `AxisLabelOptions` | list<[AxisLabelOptions](shapes-6.md#axislabeloptions)> | no | length 0..100 | The label options for a chart axis. |

### ColumnTooltipItem

- Kind: structure
- The tooltip item for the columns that are not part of a field well.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The target column of the tooltip item. |
| `Label` | string | no |  | The label of the tooltip item. |
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the tooltip item. |
| `Aggregation` | [AggregationFunction](shapes-7.md#aggregationfunction) | no |  | The aggregation function of the column tooltip item. |
| `TooltipTarget` | [TooltipTarget](shapes-9.md#tooltiptarget) | no |  | Determines the target of the column tooltip item in a combo chart visual. |

### ComboChartDefaultSeriesSettings

- Kind: structure
- The options that determine the default presentation of all series in `ComboChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineStyleSettings` | [LineChartLineStyleSettings](shapes-10.md#linechartlinestylesettings) | no |  | Line styles options for all line series in the visual. |
| `MarkerStyleSettings` | [LineChartMarkerStyleSettings](shapes-10.md#linechartmarkerstylesettings) | no |  | Marker styles options for all line series in the visual. |
| `DecalSettings` | [DecalSettings](shapes-10.md#decalsettings) | no |  | Decal settings for all series in the visual. |
| `BorderSettings` | [BorderSettings](shapes-10.md#bordersettings) | no |  | Border settings for all bar series in the visual. |

### ComboChartSeriesSettings

- Kind: structure
- Options that determine the presentation of a series in the visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineStyleSettings` | [LineChartLineStyleSettings](shapes-10.md#linechartlinestylesettings) | no |  | Line styles options for the line series in the visual. |
| `MarkerStyleSettings` | [LineChartMarkerStyleSettings](shapes-10.md#linechartmarkerstylesettings) | no |  | Marker styles options for the line series in the visual. |
| `DecalSettings` | [DecalSettings](shapes-10.md#decalsettings) | no |  | Decal settings for the series in the visual. |
| `BorderSettings` | [BorderSettings](shapes-10.md#bordersettings) | no |  | Border settings for the bar series in the visual. |

### ComboSeriesItem

- Kind: structure
- The series item configuration of a `ComboChartVisual`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldComboSeriesItem` | [FieldComboSeriesItem](shapes-10.md#fieldcomboseriesitem) | no |  | The field series item configuration of a `ComboChartVisual`. |
| `DataFieldComboSeriesItem` | [DataFieldComboSeriesItem](shapes-10.md#datafieldcomboseriesitem) | no |  | The data field series item configuration of a `ComboChartVisual`. |

### DataFieldBarSeriesItem

- Kind: structure
- The data field series item configuration of a `BarChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | Field ID of the field that you are setting the series configuration for. |
| `FieldValue` | string | no | sensitive | Field value of the field that you are setting the series configuration for. |
| `Settings` | [BarChartSeriesSettings](shapes-10.md#barchartseriessettings) | no |  | Options that determine the presentation of bar series associated to the field. |

### DataFieldComboSeriesItem

- Kind: structure
- The data field series item configuration of a `ComboChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | Field ID of the field that you are setting the series configuration for. |
| `FieldValue` | string | no | sensitive | Field value of the field that you are setting the series configuration for. |
| `Settings` | [ComboChartSeriesSettings](shapes-10.md#combochartseriessettings) | no |  | Options that determine the presentation of series associated to the field. |

### DataFieldSeriesItem

- Kind: structure
- The data field series item configuration of a line chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field ID of the field that you are setting the axis binding to. |
| `FieldValue` | string | no | sensitive | The field value of the field that you are setting the axis binding to. |
| `AxisBinding` | [AxisBinding](shapes-1.md#axisbinding) | yes |  | The axis that you are binding the field to. |
| `Settings` | [LineChartSeriesSettings](shapes-10.md#linechartseriessettings) | no |  | The options that determine the presentation of line series associated to the field. |

### DataLabelOptions

- Kind: structure
- The options that determine the presentation of the data labels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of the data labels. |
| `CategoryLabelVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of the category field labels. |
| `MeasureLabelVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of the measure field labels. |
| `DataLabelTypes` | list<[DataLabelType](shapes-10.md#datalabeltype)> | no | length 0..100 | The option that determines the data label type. |
| `Position` | [DataLabelPosition](shapes-3.md#datalabelposition) | no |  | Determines the position of the data labels. |
| `LabelContent` | [DataLabelContent](shapes-3.md#datalabelcontent) | no |  | Determines the content of the data labels. |
| `LabelFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  | Determines the font configuration of the data labels. |
| `LabelColor` | string | no | pattern `^#[A-F0-9]{6}$` | Determines the color of the data labels. |
| `Overlap` | [DataLabelOverlap](shapes-3.md#datalabeloverlap) | no |  | Determines whether overlap is enabled or disabled for the data labels. |
| `TotalsVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of the total. |

### DataLabelType

- Kind: structure
- The option that determines the data label type.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldLabelType` | [FieldLabelType](shapes-10.md#fieldlabeltype) | no |  | Determines the label configuration for the entire field. |
| `DataPathLabelType` | [DataPathLabelType](shapes-10.md#datapathlabeltype) | no |  | The option that specifies individual data values for labels. |
| `RangeEndsLabelType` | [RangeEndsLabelType](shapes-10.md#rangeendslabeltype) | no |  | Determines the label configuration for range end value in a visual. |
| `MinimumLabelType` | [MinimumLabelType](shapes-10.md#minimumlabeltype) | no |  | Determines the label configuration for the minimum value in a visual. |
| `MaximumLabelType` | [MaximumLabelType](shapes-10.md#maximumlabeltype) | no |  | Determines the label configuration for the maximum value in a visual. |

### DataPathLabelType

- Kind: structure
- The option that specifies individual data values for labels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | no | length 1..512 | The field ID of the field that the data label needs to be applied to. |
| `FieldValue` | string | no | length 0..2048; sensitive | The actual value of the field that is labeled. |
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the data label. |

### DataPrepConfiguration

- Kind: structure
- Configuration for data preparation operations, defining the complete pipeline from source tables through transformations to destination tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceTableMap` | map<string, [SourceTable](shapes-7.md#sourcetable)> | yes | length 1..32 | A map of source tables that provide information about underlying sources. |
| `TransformStepMap` | map<string, [TransformStep](shapes-10.md#transformstep)> | yes | length 1..256 | A map of transformation steps that process the data. |
| `DestinationTableMap` | map<string, [DestinationTable](shapes-3.md#destinationtable)> | yes | length 1..1 | A map of destination tables that receive the final prepared data. |

### DataSet

- Kind: structure
- Dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `DataSetId` | string | no |  | The ID of the dataset. Limited to 96 characters. |
| `Name` | string | no | length 1..128 | A display name for the dataset. |
| `CreatedTime` | timestamp | no |  | The time that this dataset was created. |
| `LastUpdatedTime` | timestamp | no |  | The last time that this dataset was updated. |
| `PhysicalTableMap` | map<string, [PhysicalTable](shapes-9.md#physicaltable)> | no | length 0..32 | Declares the physical tables that are available in the underlying data sources. |
| `LogicalTableMap` | map<string, [LogicalTable](shapes-9.md#logicaltable)> | no | length 1..64 | Configures the combination and transformation of the data from the physical tables. |
| `OutputColumns` | list<[OutputColumn](shapes-5.md#outputcolumn)> | no |  | The list of columns after all transforms. These columns are available in templates, analyses, and dashboards. |
| `ImportMode` | [DataSetImportMode](shapes-3.md#datasetimportmode) | no |  | A value that indicates whether you want to import the data into SPICE. |
| `ConsumedSpiceCapacityInBytes` | long | no | model default `0` | The amount of SPICE capacity used by this dataset. This is 0 if the dataset isn't imported into SPICE. |
| `ColumnGroups` | list<[ColumnGroup](shapes-4.md#columngroup)> | no | length 1..8 | Groupings of columns that work together in certain Quick Sight features. Currently, only geospatial hierarchy is supported. |
| `FieldFolders` | map<string, [FieldFolder](shapes-3.md#fieldfolder)> | no |  | The folder that contains fields and nested subfolders for your dataset. |
| `RowLevelPermissionDataSet` | [RowLevelPermissionDataSet](shapes-8.md#rowlevelpermissiondataset) | no |  | The row-level security configuration for the dataset. |
| `RowLevelPermissionTagConfiguration` | [RowLevelPermissionTagConfiguration](shapes-8.md#rowlevelpermissiontagconfiguration) | no |  | The element you can use to define tags for row-level security. |
| `ColumnLevelPermissionRules` | list<[ColumnLevelPermissionRule](shapes-2.md#columnlevelpermissionrule)> | no | length 1.. | A set of one or more definitions of a `[ColumnLevelPermissionRule](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_ColumnLevelPermissionRule.html)`. |
| `DataSetUsageConfiguration` | [DataSetUsageConfiguration](shapes-3.md#datasetusageconfiguration) | no |  | The usage configuration to apply to child datasets that reference this dataset as a source. |
| `DatasetParameters` | list<[DatasetParameter](shapes-8.md#datasetparameter)> | no | length 1..32 | The parameters that are declared in a dataset. |
| `PerformanceConfiguration` | [PerformanceConfiguration](shapes-9.md#performanceconfiguration) | no |  | The performance optimization configuration of a dataset. |
| `UseAs` | [DataSetUseAs](shapes-3.md#datasetuseas) | no |  | The usage of the dataset. |
| `DataPrepConfiguration` | [DataPrepConfiguration](shapes-10.md#dataprepconfiguration) | no |  | The data preparation configuration associated with this dataset. |
| `SemanticModelConfiguration` | [SemanticModelConfiguration](shapes-9.md#semanticmodelconfiguration) | no |  | The semantic model configuration associated with this dataset. |
| `UnmaterializedCalculatedColumns` | list<[UnmaterializedCalculatedColumn](shapes-9.md#unmaterializedcalculatedcolumn)> | no | length 0..512 | The unmaterialized calculated columns associated with this dataset. You can only use this with the new data preparation experience. |

### DateAxisOptions

- Kind: structure
- The options that determine how a date axis is displayed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MissingDateVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not missing dates are displayed. |

### DateTimeParameterDeclaration

- Kind: structure
- A parameter declaration for the `DateTime` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the parameter that is being declared. |
| `DefaultValues` | [DateTimeDefaultValues](shapes-6.md#datetimedefaultvalues) | no |  | The default values of a parameter. If the parameter is a single-value parameter, a maximum of one default value can be provided. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The level of time precision that is used to aggregate `DateTime` values. |
| `ValueWhenUnset` | [DateTimeValueWhenUnsetConfiguration](shapes-10.md#datetimevaluewhenunsetconfiguration) | no |  | The configuration that defines the default value of a `DateTime` parameter when a value has not been set. |
| `MappedDataSetParameters` | list<[MappedDataSetParameter](shapes-5.md#mappeddatasetparameter)> | no | length 0..150 |  |

### DateTimePickerControlDisplayOptions

- Kind: structure
- The display options of a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TitleOptions` | [LabelOptions](shapes-10.md#labeloptions) | no |  | The options to configure the title visibility, name, and font size. |
| `DateTimeFormat` | string | no | length 1..128 | Customize how dates are formatted in controls. |
| `InfoIconLabelOptions` | [SheetControlInfoIconLabelOptions](shapes-10.md#sheetcontrolinfoiconlabeloptions) | no |  | The configuration of info icon label options. |
| `HelperTextVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The helper text visibility of the `DateTimePickerControlDisplayOptions`. |
| `DateIconVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The date icon visibility of the `DateTimePickerControlDisplayOptions`. |

### DateTimeValueWhenUnsetConfiguration

- Kind: structure
- The configuration that defines the default value of a `DateTime` parameter when a value has not been set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValueWhenUnsetOption` | [ValueWhenUnsetOption](shapes-10.md#valuewhenunsetoption) | no |  | The built-in options for default values. The value can be one of the following:<br>- `RECOMMENDED`: The recommended value.<br>- `NULL`: The `NULL` value. |
| `CustomValue` | timestamp | no | sensitive | A custom value that's used when the value of a parameter isn't set. |

### DecalSettings

- Kind: structure
- Decal settings for accessibility features that define visual patterns and styling for data elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElementValue` | string | no | length 0..1024 | Field value of the field that you are setting the decal pattern to. Applicable only for field level settings. |
| `DecalVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Visibility setting for the decal pattern. |
| `DecalColor` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | Color configuration for the decal pattern. |
| `DecalPatternType` | [DecalPatternType](shapes-3.md#decalpatterntype) | no |  | Type of pattern used for the decal, such as solid, diagonal, or circular patterns in various sizes.<br>- `SOLID`: Solid fill pattern.<br>- `DIAGONAL_SMALL`: Small diagonal stripes pattern.<br>- `DIAGONAL_MEDIUM`: Medium diagonal stripes pattern.<br>- `DIAGONAL_LARGE`: Large diagonal stripes pattern.<br>- `DIAGONAL_OPPOSITE_SMALL`: Small cross-diagonal stripes pattern.<br>- `DIAGONAL_OPPOSITE_MEDIUM`: Medium cross-diagonal stripes pattern.<br>- `DIAGONAL_OPPOSITE_LARGE`: Large cross-diagonal stripes pattern.<br>- `CIRCLE_SMALL`: Small circle pattern.<br>- `CIRCLE_MEDIUM`: Medium circle pattern.<br>- `CIRCLE_LARGE`: Large circle pattern.<br>- `DIAMOND_SMALL`: Small diamonds pattern.<br>- `DIAMOND_MEDIUM`: Medium diamonds pattern.<br>- `DIAMOND_LARGE`: Large diamonds pattern.<br>- `DIAMOND_GRID_SMALL`: Small diamond grid pattern.<br>- `DIAMOND_GRID_MEDIUM`: Medium diamond grid pattern.<br>- `DIAMOND_GRID_LARGE`: Large diamond grid pattern.<br>- `CHECKERBOARD_SMALL`: Small checkerboard pattern.<br>- `CHECKERBOARD_MEDIUM`: Medium checkerboard pattern.<br>- `CHECKERBOARD_LARGE`: Large checkerboard pattern.<br>- `TRIANGLE_SMALL`: Small triangles pattern.<br>- `TRIANGLE_MEDIUM`: Medium triangles pattern.<br>- `TRIANGLE_LARGE`: Large triangles pattern. |
| `DecalStyleType` | [DecalStyleType](shapes-3.md#decalstyletype) | no |  | Style type for the decal, which can be either manual or automatic. This field is only applicable for line series.<br>- `Manual`: Apply manual line and marker configuration for line series.<br>- `Auto`: Apply automatic line and marker configuration for line series. |

### DecalSettingsConfiguration

- Kind: structure
- Decal settings configuration for a column

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomDecalSettings` | list<[DecalSettings](shapes-10.md#decalsettings)> | no | length 0..50 | A list of up to 50 decal settings. |

### DecimalParameterDeclaration

- Kind: structure
- A parameter declaration for the `Decimal` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterValueType` | [ParameterValueType](shapes-5.md#parametervaluetype) | yes |  | The value type determines whether the parameter is a single-value or multi-value parameter. |
| `Name` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the parameter that is being declared. |
| `DefaultValues` | [DecimalDefaultValues](shapes-3.md#decimaldefaultvalues) | no |  | The default values of a parameter. If the parameter is a single-value parameter, a maximum of one default value can be provided. |
| `ValueWhenUnset` | [DecimalValueWhenUnsetConfiguration](shapes-10.md#decimalvaluewhenunsetconfiguration) | no |  | The configuration that defines the default value of a `Decimal` parameter when a value has not been set. |
| `MappedDataSetParameters` | list<[MappedDataSetParameter](shapes-5.md#mappeddatasetparameter)> | no | length 0..150 |  |

### DecimalValueWhenUnsetConfiguration

- Kind: structure
- The configuration that defines the default value of a `Decimal` parameter when a value has not been set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValueWhenUnsetOption` | [ValueWhenUnsetOption](shapes-10.md#valuewhenunsetoption) | no |  | The built-in options for default values. The value can be one of the following:<br>- `RECOMMENDED`: The recommended value.<br>- `NULL`: The `NULL` value. |
| `CustomValue` | double | no | sensitive | A custom value that's used when the value of a parameter isn't set. |

### DefaultDateTimePickerControlOptions

- Kind: structure
- The default options that correspond to the filter control type of a `DateTimePicker`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SheetControlDateTimePickerType](shapes-7.md#sheetcontroldatetimepickertype) | no |  | The date time picker type of the `DefaultDateTimePickerControlOptions`. Choose one of the following options:<br>- `SINGLE_VALUED`: The filter condition is a fixed date.<br>- `DATE_RANGE`: The filter condition is a date time range. |
| `DisplayOptions` | [DateTimePickerControlDisplayOptions](shapes-10.md#datetimepickercontroldisplayoptions) | no |  | The display options of a control. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configuration of the Apply button on a `DateTimePickerControl`. |

### DefaultFilterDropDownControlOptions

- Kind: structure
- The default options that correspond to the `Dropdown` filter control type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayOptions` | [DropDownControlDisplayOptions](shapes-10.md#dropdowncontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlListType](shapes-7.md#sheetcontrollisttype) | no |  | The type of the `FilterDropDownControl`. Choose one of the following options:<br>- `MULTI_SELECT`: The user can select multiple entries from a dropdown menu.<br>- `SINGLE_SELECT`: The user can select a single entry from a dropdown menu. |
| `SelectableValues` | [FilterSelectableValues](shapes-3.md#filterselectablevalues) | no |  | A list of selectable values that are used in a control. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configuration of the Apply button on a `FilterDropDownControl`. |
| `ControlSortConfigurations` | list<[ControlSortConfiguration](shapes-7.md#controlsortconfiguration)> | no | length 0..1 | The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control. |

### DefaultFilterListControlOptions

- Kind: structure
- The default options that correspond to the `List` filter control type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayOptions` | [ListControlDisplayOptions](shapes-10.md#listcontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlListType](shapes-7.md#sheetcontrollisttype) | no |  | The type of the `DefaultFilterListControlOptions`. Choose one of the following options:<br>- `MULTI_SELECT`: The user can select multiple entries from the list.<br>- `SINGLE_SELECT`: The user can select a single entry from the list. |
| `SelectableValues` | [FilterSelectableValues](shapes-3.md#filterselectablevalues) | no |  | A list of selectable values that are used in a control. |
| `ControlSortConfigurations` | list<[ControlSortConfiguration](shapes-7.md#controlsortconfiguration)> | no | length 0..1 | The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control. |

### DefaultHierarchyFilterDropDownControlOptions

- Kind: structure
- The default options that correspond to the `HierarchyDropdown` filter control type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayOptions` | [HierarchyFilterDropDownControlDisplayOptions](shapes-10.md#hierarchyfilterdropdowncontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlListType](shapes-7.md#sheetcontrollisttype) | no |  | The type of the `DefaultHierarchyFilterDropDownControlOptions`. Choose one of the following options:<br>- `MULTI_SELECT`: The user can select multiple entries from a dropdown menu.<br>- `SINGLE_SELECT`: The user can select a single entry from a dropdown menu. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configuration of the Apply button on a `HierarchyFilterDropDownControl`. |
| `ControlSortConfigurations` | list<[ControlSortConfiguration](shapes-7.md#controlsortconfiguration)> | no | length 0..1 | The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### DefaultHierarchyFilterListControlOptions

- Kind: structure
- The default options that correspond to the `HierarchyList` filter control type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayOptions` | [HierarchyFilterListControlDisplayOptions](shapes-10.md#hierarchyfilterlistcontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlListType](shapes-7.md#sheetcontrollisttype) | no |  | The type of the `DefaultHierarchyFilterListControlOptions`. Choose one of the following options:<br>- `MULTI_SELECT`: The user can select multiple entries from the list.<br>- `SINGLE_SELECT`: The user can select a single entry from the list. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configuration of the Apply button on a `HierarchyFilterListControl`. |
| `ControlSortConfigurations` | list<[ControlSortConfiguration](shapes-7.md#controlsortconfiguration)> | no | length 0..1 | The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### DonutCenterOptions

- Kind: structure
- The label options of the label that is displayed in the center of a donut chart. This option isn't available for pie charts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of the label in a donut chart. In the Quick Sight console, this option is called `'Show total'`. |

### DonutOptions

- Kind: structure
- The options for configuring a donut chart or pie chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArcOptions` | [ArcOptions](shapes-1.md#arcoptions) | no |  | The option for define the arc of the chart shape. Valid values are as follows:<br>- `WHOLE` - A pie chart<br>- `SMALL`- A small-sized donut chart<br>- `MEDIUM`- A medium-sized donut chart<br>- `LARGE`- A large-sized donut chart |
| `DonutCenterOptions` | [DonutCenterOptions](shapes-10.md#donutcenteroptions) | no |  | The label options of the label that is displayed in the center of a donut chart. This option isn't available for pie charts. |

### DropDownControlDisplayOptions

- Kind: structure
- The display options of a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectAllOptions` | [ListControlSelectAllOptions](shapes-10.md#listcontrolselectalloptions) | no |  | The configuration of the `Select all` options in a dropdown control. |
| `TitleOptions` | [LabelOptions](shapes-10.md#labeloptions) | no |  | The options to configure the title visibility, name, and font size. |
| `InfoIconLabelOptions` | [SheetControlInfoIconLabelOptions](shapes-10.md#sheetcontrolinfoiconlabeloptions) | no |  | The configuration of info icon label options. |

### FieldBarSeriesItem

- Kind: structure
- The field series item configuration of a `BarChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | Field ID of the field for which you are setting the series configuration. |
| `Settings` | [BarChartSeriesSettings](shapes-10.md#barchartseriessettings) | no |  | Options that determine the presentation of bar series associated to the field. |

### FieldComboSeriesItem

- Kind: structure
- The field series item configuration of a `ComboChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | Field ID of the field for which you are setting the series configuration. |
| `Settings` | [ComboChartSeriesSettings](shapes-10.md#combochartseriessettings) | no |  | Options that determine the presentation of series associated to the field. |

### FieldLabelType

- Kind: structure
- The field label type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | no | length 1..512 | Indicates the field that is targeted by the field label. |
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the field label. |

### FieldSeriesItem

- Kind: structure
- The field series item configuration of a line chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field ID of the field for which you are setting the axis binding. |
| `AxisBinding` | [AxisBinding](shapes-1.md#axisbinding) | yes |  | The axis that you are binding the field to. |
| `Settings` | [LineChartSeriesSettings](shapes-10.md#linechartseriessettings) | no |  | The options that determine the presentation of line series associated to the field. |

### FieldTooltipItem

- Kind: structure
- The tooltip item for the fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The unique ID of the field that is targeted by the tooltip. |
| `Label` | string | no |  | The label of the tooltip item. |
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the tooltip item. |
| `TooltipTarget` | [TooltipTarget](shapes-9.md#tooltiptarget) | no |  | Determines the target of the field tooltip item in a combo chart visual. |

### FilterDateTimePickerControl

- Kind: structure
- A control from a date filter that is used to specify date and time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `FilterDateTimePickerControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `FilterDateTimePickerControl`. |
| `SourceFilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The source filter ID of the `FilterDateTimePickerControl`. |
| `DisplayOptions` | [DateTimePickerControlDisplayOptions](shapes-10.md#datetimepickercontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlDateTimePickerType](shapes-7.md#sheetcontroldatetimepickertype) | no |  | The type of the `FilterDropDownControl`. Choose one of the following options:<br>- `MULTI_SELECT`: The user can select multiple entries from a dropdown menu.<br>- `SINGLE_SELECT`: The user can select a single entry from a dropdown menu. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configurationof the Apply button on a `DateTimePickerControl`. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### FilterDropDownControl

- Kind: structure
- A control to display a dropdown list with buttons that are used to select a single value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `FilterDropDownControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `FilterDropDownControl`. |
| `SourceFilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The source filter ID of the `FilterDropDownControl`. |
| `DisplayOptions` | [DropDownControlDisplayOptions](shapes-10.md#dropdowncontroldisplayoptions) | no |  | The display options of the `FilterDropDownControl`. |
| `Type` | [SheetControlListType](shapes-7.md#sheetcontrollisttype) | no |  | The type of the `FilterDropDownControl`. Choose one of the following options:<br>- `MULTI_SELECT`: The user can select multiple entries from a dropdown menu.<br>- `SINGLE_SELECT`: The user can select a single entry from a dropdown menu. |
| `SelectableValues` | [FilterSelectableValues](shapes-3.md#filterselectablevalues) | no |  | A list of selectable values that are used in a control. |
| `CascadingControlConfiguration` | [CascadingControlConfiguration](shapes-2.md#cascadingcontrolconfiguration) | no |  | The values that are displayed in a control can be configured to only show values that are valid based on what's selected in other controls. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configuration of the Apply button on a `FilterDropDownControl`. |
| `ControlSortConfigurations` | list<[ControlSortConfiguration](shapes-7.md#controlsortconfiguration)> | no | length 0..1 | The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### FilterListControl

- Kind: structure
- A control to display a list of buttons or boxes. This is used to select either a single value or multiple values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `FilterListControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `FilterListControl`. |
| `SourceFilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The source filter ID of the `FilterListControl`. |
| `DisplayOptions` | [ListControlDisplayOptions](shapes-10.md#listcontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlListType](shapes-7.md#sheetcontrollisttype) | no |  | The type of the `FilterListControl`. Choose one of the following options:<br>- `MULTI_SELECT`: The user can select multiple entries from the list.<br>- `SINGLE_SELECT`: The user can select a single entry from the list. |
| `SelectableValues` | [FilterSelectableValues](shapes-3.md#filterselectablevalues) | no |  | A list of selectable values that are used in a control. |
| `CascadingControlConfiguration` | [CascadingControlConfiguration](shapes-2.md#cascadingcontrolconfiguration) | no |  | The values that are displayed in a control can be configured to only show values that are valid based on what's selected in other controls. |
| `ControlSortConfigurations` | list<[ControlSortConfiguration](shapes-7.md#controlsortconfiguration)> | no | length 0..1 | The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### FreeFormLayoutElementBackgroundStyle

- Kind: structure
- The background style configuration of a free-form layout element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The background visibility of a free-form layout element. |
| `Color` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | The background color of a free-form layout element. |

### FreeFormLayoutElementBorderStyle

- Kind: structure
- The background style configuration of a free-form layout element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The border visibility of a free-form layout element. |
| `Color` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | The border color of a free-form layout element. |
| `Width` | string | no | length 0..50 | The border width of a free-form layout element. |

### FunnelChartDataLabelOptions

- Kind: structure
- The options that determine the presentation of the data labels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility option that determines if data labels are displayed. |
| `CategoryLabelVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the category labels within the data labels. |
| `MeasureLabelVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the measure labels within the data labels. |
| `Position` | [DataLabelPosition](shapes-3.md#datalabelposition) | no |  | Determines the positioning of the data label relative to a section of the funnel. |
| `LabelFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  | The font configuration for the data labels.<br>Only the `FontSize` attribute of the font configuration is used for data labels. |
| `LabelColor` | string | no | pattern `^#[A-F0-9]{6}$` | The color of the data label text. |
| `MeasureDataLabelStyle` | [FunnelChartMeasureDataLabelStyle](shapes-4.md#funnelchartmeasuredatalabelstyle) | no |  | Determines the style of the metric labels. |

### GeospatialCategoricalColor

- Kind: structure
- The definition for a categorical color.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoryDataColors` | list<[GeospatialCategoricalDataColor](shapes-4.md#geospatialcategoricaldatacolor)> | yes |  | A list of categorical data colors for each category. |
| `NullDataVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The state of visibility for null data. |
| `NullDataSettings` | [GeospatialNullDataSettings](shapes-4.md#geospatialnulldatasettings) | no |  | The null data visualization settings. |
| `DefaultOpacity` | double | no | range 0..1 | The default opacity of a categorical color. |

### GeospatialCircleSymbolStyle

- Kind: structure
- The properties for a circle symbol style.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FillColor` | [GeospatialColor](shapes-10.md#geospatialcolor) | no |  | The color and opacity values for the fill color. |
| `StrokeColor` | [GeospatialColor](shapes-10.md#geospatialcolor) | no |  | The color and opacity values for the stroke color. |
| `StrokeWidth` | [GeospatialLineWidth](shapes-4.md#geospatiallinewidth) | no |  | The width of the stroke (border). |
| `CircleRadius` | [GeospatialCircleRadius](shapes-4.md#geospatialcircleradius) | no |  | The radius of the circle. |

### GeospatialColor

- Kind: structure
- The visualization properties for solid, gradient, and categorical colors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Solid` | [GeospatialSolidColor](shapes-4.md#geospatialsolidcolor) | no |  | The visualization properties for the solid color. |
| `Gradient` | [GeospatialGradientColor](shapes-10.md#geospatialgradientcolor) | no |  | The visualization properties for the gradient color. |
| `Categorical` | [GeospatialCategoricalColor](shapes-10.md#geospatialcategoricalcolor) | no |  | The visualization properties for the categorical color. |

### GeospatialGradientColor

- Kind: structure
- The definition for a gradient color.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepColors` | list<[GeospatialGradientStepColor](shapes-4.md#geospatialgradientstepcolor)> | yes | length 2..3 | A list of gradient step colors for the gradient. |
| `NullDataVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The state of visibility for null data. |
| `NullDataSettings` | [GeospatialNullDataSettings](shapes-4.md#geospatialnulldatasettings) | no |  | The null data visualization settings. |
| `DefaultOpacity` | double | no | range 0..1 | The default opacity for the gradient color. |

### GeospatialLayerDefinition

- Kind: structure
- The definition properties for a geospatial layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PointLayer` | [GeospatialPointLayer](shapes-10.md#geospatialpointlayer) | no |  | The definition for a point layer. |
| `LineLayer` | [GeospatialLineLayer](shapes-10.md#geospatiallinelayer) | no |  | The definition for a line layer. |
| `PolygonLayer` | [GeospatialPolygonLayer](shapes-10.md#geospatialpolygonlayer) | no |  | The definition for a polygon layer. |

### GeospatialLineLayer

- Kind: structure
- The geospatial Line layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Style` | [GeospatialLineStyle](shapes-10.md#geospatiallinestyle) | yes |  | The visualization style for a line layer. |

### GeospatialLineStyle

- Kind: structure
- The visualization style for a line layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineSymbolStyle` | [GeospatialLineSymbolStyle](shapes-10.md#geospatiallinesymbolstyle) | no |  | The symbol style for a line style. |

### GeospatialLineSymbolStyle

- Kind: structure
- The symbol style for a line layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FillColor` | [GeospatialColor](shapes-10.md#geospatialcolor) | no |  | The color and opacity values for the fill color. |
| `LineWidth` | [GeospatialLineWidth](shapes-4.md#geospatiallinewidth) | no |  | The width value for a line. |

### GeospatialMapStyle

- Kind: structure
- The map style properties for a map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseMapStyle` | [BaseMapStyleType](shapes-1.md#basemapstyletype) | no |  | The selected base map style. |
| `BackgroundColor` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | The background color and opacity values for a map. |
| `BaseMapVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The state of visibility for the base map. |

### GeospatialPointLayer

- Kind: structure
- The geospatial Point layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Style` | [GeospatialPointStyle](shapes-10.md#geospatialpointstyle) | yes |  | The visualization style for a point layer. |

### GeospatialPointStyle

- Kind: structure
- The point style for a point layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CircleSymbolStyle` | [GeospatialCircleSymbolStyle](shapes-10.md#geospatialcirclesymbolstyle) | no |  | The circle symbol style for a point layer. |

### GeospatialPolygonLayer

- Kind: structure
- The geospatial polygon layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Style` | [GeospatialPolygonStyle](shapes-10.md#geospatialpolygonstyle) | yes |  | The visualization style for a polygon layer. |

### GeospatialPolygonStyle

- Kind: structure
- The polygon style for a polygon layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolygonSymbolStyle` | [GeospatialPolygonSymbolStyle](shapes-10.md#geospatialpolygonsymbolstyle) | no |  | The polygon symbol style for a polygon layer. |

### GeospatialPolygonSymbolStyle

- Kind: structure
- The polygon symbol style for a polygon layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FillColor` | [GeospatialColor](shapes-10.md#geospatialcolor) | no |  | The color and opacity values for the fill color. |
| `StrokeColor` | [GeospatialColor](shapes-10.md#geospatialcolor) | no |  | The color and opacity values for the stroke color. |
| `StrokeWidth` | [GeospatialLineWidth](shapes-4.md#geospatiallinewidth) | no |  | The width of the border stroke. |

### GridLayoutConfiguration

- Kind: structure
- The configuration for a grid layout. Also called a tiled layout.<br>Visuals snap to a grid with standard spacing and alignment. Dashboards are displayed as designed, with options to fit to screen or view at actual size.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Elements` | list<[GridLayoutElement](shapes-10.md#gridlayoutelement)> | yes | length 0..430 | The elements that are included in a grid layout. |
| `CanvasSizeOptions` | [GridLayoutCanvasSizeOptions](shapes-6.md#gridlayoutcanvassizeoptions) | no |  |  |

### GridLayoutElement

- Kind: structure
- An element within a grid layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElementId` | string | yes | length 1..512; pattern `^[\w\-]+$` | A unique identifier for an element within a grid layout. |
| `ElementType` | [LayoutElementType](shapes-5.md#layoutelementtype) | yes |  | The type of element. |
| `ColumnIndex` | integer | no | range 0..35 | The column index for the upper left corner of an element. |
| `ColumnSpan` | integer | yes | range 1..36 | The width of a grid element expressed as a number of grid columns. |
| `RowIndex` | integer | no | range 0..9009 | The row index for the upper left corner of an element. |
| `RowSpan` | integer | yes | range 1..21 | The height of a grid element expressed as a number of grid rows. |
| `BorderStyle` | [GridLayoutElementBorderStyle](shapes-10.md#gridlayoutelementborderstyle) | no |  | The border style configuration of a grid layout element. |
| `SelectedBorderStyle` | [GridLayoutElementBorderStyle](shapes-10.md#gridlayoutelementborderstyle) | no |  | The border style configuration of a grid layout element. This border style is used when the element is selected. |
| `BackgroundStyle` | [GridLayoutElementBackgroundStyle](shapes-10.md#gridlayoutelementbackgroundstyle) | no |  | The background style configuration of a grid layout element. |
| `LoadingAnimation` | [LoadingAnimation](shapes-10.md#loadinganimation) | no |  |  |
| `BorderRadius` | string | no | length 0..50 | The border radius of a grid layout element. |
| `Padding` | string | no | length 0..200 | The padding of a grid layout element. |

### GridLayoutElementBackgroundStyle

- Kind: structure
- The background style configuration of a grid layout element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The background visibility of a grid layout element. |
| `Color` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | The background color of a grid layout element. |

### GridLayoutElementBorderStyle

- Kind: structure
- The border style configuration of a grid layout element.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The border visibility of a grid layout element. |
| `Color` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | The border color of a grid layout element. |
| `Width` | string | no | length 0..50 | The border width of a grid layout element. |

### HierarchyFilterDropDownControl

- Kind: structure
- A control from a hierarchy filter that displays the hierarchy as a dropdown list. You can expand a value to see and select the values beneath it, and select either a single value or multiple values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `HierarchyFilterDropDownControl`. |
| `SourceFilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The source filter ID of the `HierarchyFilterDropDownControl`. This must be the `FilterId` of a `HierarchyFilter`. |
| `Title` | string | no | length 0..2048 | The title of the `HierarchyFilterDropDownControl`. |
| `DisplayOptions` | [HierarchyFilterDropDownControlDisplayOptions](shapes-10.md#hierarchyfilterdropdowncontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlListType](shapes-7.md#sheetcontrollisttype) | no |  | The type of the `HierarchyFilterDropDownControl`. Choose one of the following options:<br>- `MULTI_SELECT`: The user can select multiple entries from a dropdown menu.<br>- `SINGLE_SELECT`: The user can select a single entry from a dropdown menu. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configuration of the Apply button on a `HierarchyFilterDropDownControl`. |
| `ControlSortConfigurations` | list<[ControlSortConfiguration](shapes-7.md#controlsortconfiguration)> | no | length 0..1 | The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### HierarchyFilterDropDownControlDisplayOptions

- Kind: structure
- The display options of a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TitleOptions` | [LabelOptions](shapes-10.md#labeloptions) | no |  | The options to configure the title visibility, name, and font size. |
| `InfoIconLabelOptions` | [SheetControlInfoIconLabelOptions](shapes-10.md#sheetcontrolinfoiconlabeloptions) | no |  | The configuration of info icon label options. |

### HierarchyFilterListControl

- Kind: structure
- A control from a hierarchy filter that displays the hierarchy as a list. You can expand a value to see and select the values beneath it, and select either a single value or multiple values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `HierarchyFilterListControl`. |
| `SourceFilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The source filter ID of the `HierarchyFilterListControl`. This must be the `FilterId` of a `HierarchyFilter`. |
| `Title` | string | no | length 0..2048 | The title of the `HierarchyFilterListControl`. |
| `DisplayOptions` | [HierarchyFilterListControlDisplayOptions](shapes-10.md#hierarchyfilterlistcontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlListType](shapes-7.md#sheetcontrollisttype) | no |  | The type of the `HierarchyFilterListControl`. Choose one of the following options:<br>- `MULTI_SELECT`: The user can select multiple entries from the list.<br>- `SINGLE_SELECT`: The user can select a single entry from the list. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configuration of the Apply button on a `HierarchyFilterListControl`. |
| `ControlSortConfigurations` | list<[ControlSortConfiguration](shapes-7.md#controlsortconfiguration)> | no | length 0..1 | The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### HierarchyFilterListControlDisplayOptions

- Kind: structure
- The display options of a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TitleOptions` | [LabelOptions](shapes-10.md#labeloptions) | no |  | The options to configure the title visibility, name, and font size. |
| `InfoIconLabelOptions` | [SheetControlInfoIconLabelOptions](shapes-10.md#sheetcontrolinfoiconlabeloptions) | no |  | The configuration of info icon label options. |
| `SearchOptions` | [HierarchyFilterListControlSearchOptions](shapes-10.md#hierarchyfilterlistcontrolsearchoptions) | no |  | The configuration of the search options in a hierarchy list control. |

### HierarchyFilterListControlSearchOptions

- Kind: structure
- The configuration of the search options in a hierarchy list control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility configuration of the search options in a hierarchy list control. |

### IntegerParameterDeclaration

- Kind: structure
- A parameter declaration for the `Integer` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterValueType` | [ParameterValueType](shapes-5.md#parametervaluetype) | yes |  | The value type determines whether the parameter is a single-value or multi-value parameter. |
| `Name` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the parameter that is being declared. |
| `DefaultValues` | [IntegerDefaultValues](shapes-5.md#integerdefaultvalues) | no |  | The default values of a parameter. If the parameter is a single-value parameter, a maximum of one default value can be provided. |
| `ValueWhenUnset` | [IntegerValueWhenUnsetConfiguration](shapes-10.md#integervaluewhenunsetconfiguration) | no |  | A parameter declaration for the `Integer` data type. |
| `MappedDataSetParameters` | list<[MappedDataSetParameter](shapes-5.md#mappeddatasetparameter)> | no | length 0..150 |  |

### IntegerValueWhenUnsetConfiguration

- Kind: structure
- A parameter declaration for the `Integer` data type.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValueWhenUnsetOption` | [ValueWhenUnsetOption](shapes-10.md#valuewhenunsetoption) | no |  | The built-in options for default values. The value can be one of the following:<br>- `RECOMMENDED`: The recommended value.<br>- `NULL`: The `NULL` value. |
| `CustomValue` | long | no | sensitive | A custom value that's used when the value of a parameter isn't set. |

### KPISparklineOptions

- Kind: structure
- The options that determine the visibility, color, type, and tooltip visibility of the sparkline of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the sparkline. |
| `Type` | [KPISparklineType](shapes-5.md#kpisparklinetype) | yes |  | The type of the sparkline. |
| `Color` | string | no | pattern `^#[A-F0-9]{6}$` | The color of the sparkline. |
| `TooltipVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The tooltip visibility of the sparkline. |

### KnowledgeBase

- Kind: structure
- A knowledge base resource that provides data from connected sources for AI-powered experiences in Amazon QuickSight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base. |
| `KnowledgeBaseId` | string | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `Name` | string | yes | length 0..128; pattern `^[\p{L}\p{N}][\p{L}\p{N} _\-\.]*$` | The name of the knowledge base. |
| `Status` | [DataSetStatus](shapes-3.md#datasetstatus) | yes |  | The status of the knowledge base. |
| `DataSourceArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the data source associated with the knowledge base. |
| `KnowledgeBaseConfiguration` | [KnowledgeBaseConfiguration](shapes-5.md#knowledgebaseconfiguration) | yes | sensitive | The configuration settings for the knowledge base. |
| `MediaExtractionConfiguration` | [MediaExtractionConfiguration](shapes-10.md#mediaextractionconfiguration) | no |  | The media extraction configuration for the knowledge base. |
| `AccessControlConfiguration` | [AccessControlConfiguration](shapes-1.md#accesscontrolconfiguration) | no |  | The access control configuration for the knowledge base. |
| `Type` | string | no |  | The type of the knowledge base. |
| `CreatedAt` | timestamp | no |  | The date and time that the knowledge base was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the knowledge base was last updated. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | The description of the knowledge base. |
| `IsEmailNotificationOptedForIngestionFailures` | boolean | no |  | Specifies whether email notifications are enabled for ingestion failures. |
| `FirstCompletedIngestionSummary` | [KnowledgeBaseIngestionSummary](shapes-5.md#knowledgebaseingestionsummary) | no |  | A summary of the first completed ingestion for the knowledge base. |
| `FirstIncompleteIngestionSummary` | [KnowledgeBaseIngestionSummary](shapes-5.md#knowledgebaseingestionsummary) | no |  | A summary of the first incomplete ingestion for the knowledge base. |
| `LatestIngestionSummary` | [KnowledgeBaseIngestionSummary](shapes-5.md#knowledgebaseingestionsummary) | no |  | A summary of the most recent ingestion for the knowledge base. |
| `KnowledgeBaseSizeBytes` | long | no |  | The size of the knowledge base in bytes. |
| `DocumentCount` | long | no |  | The number of documents in the knowledge base. |
| `PrimaryOwnerArn` | string | no |  | The ARN of the primary owner of the knowledge base. |
| `PrimaryOwnerUsername` | string | no | sensitive | The username of the primary owner of the knowledge base. |

### LabelOptions

- Kind: structure
- The share label options for the labels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not the label is visible. |
| `FontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  | The font configuration of the label. |
| `CustomLabel` | string | no |  | The text for the label. |

### LegendOptions

- Kind: structure
- The options for the legend setup of a visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not the legend is visible. |
| `Title` | [LabelOptions](shapes-10.md#labeloptions) | no |  | The custom title for the legend. |
| `Position` | [LegendPosition](shapes-5.md#legendposition) | no |  | The positions for the legend. Choose one of the following options:<br>- `AUTO`<br>- `RIGHT`<br>- `BOTTOM`<br>- `LEFT` |
| `Width` | string | no |  | The width of the legend. If this value is omitted, a default width is used when rendering. |
| `Height` | string | no |  | The height of the legend. If this value is omitted, a default height is used when rendering. |
| `ValueFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  |  |

### LineChartDefaultSeriesSettings

- Kind: structure
- The options that determine the default presentation of all line series in `LineChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AxisBinding` | [AxisBinding](shapes-1.md#axisbinding) | no |  | The axis to which you are binding all line series to. |
| `LineStyleSettings` | [LineChartLineStyleSettings](shapes-10.md#linechartlinestylesettings) | no |  | Line styles options for all line series in the visual. |
| `MarkerStyleSettings` | [LineChartMarkerStyleSettings](shapes-10.md#linechartmarkerstylesettings) | no |  | Marker styles options for all line series in the visual. |
| `DecalSettings` | [DecalSettings](shapes-10.md#decalsettings) | no |  | Decal settings options for all line series in the visual. |

### LineChartLineStyleSettings

- Kind: structure
- Line styles options for a line series in `LineChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Configuration option that determines whether to show the line for the series. |
| `LineInterpolation` | [LineInterpolation](shapes-5.md#lineinterpolation) | no |  | Interpolation style for line series.<br>- `LINEAR`: Show as default, linear style.<br>- `SMOOTH`: Show as a smooth curve.<br>- `STEPPED`: Show steps in line. |
| `LineStyle` | [LineChartLineStyle](shapes-5.md#linechartlinestyle) | no |  | Line style for line series.<br>- `SOLID`: Show as a solid line.<br>- `DOTTED`: Show as a dotted line.<br>- `DASHED`: Show as a dashed line. |
| `LineWidth` | string | no |  | Width that determines the line thickness. |

### LineChartMarkerStyleSettings

- Kind: structure
- Marker styles options for a line series in `LineChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MarkerVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Configuration option that determines whether to show the markers in the series. |
| `MarkerShape` | [LineChartMarkerShape](shapes-5.md#linechartmarkershape) | no |  | Shape option for markers in the series.<br>- `CIRCLE`: Show marker as a circle.<br>- `TRIANGLE`: Show marker as a triangle.<br>- `SQUARE`: Show marker as a square.<br>- `DIAMOND`: Show marker as a diamond.<br>- `ROUNDED_SQUARE`: Show marker as a rounded square. |
| `MarkerSize` | string | no |  | Size of marker in the series. |
| `MarkerColor` | string | no | pattern `^#[A-F0-9]{6}$` | Color of marker in the series. |

### LineChartSeriesSettings

- Kind: structure
- The options that determine the presentation of a line series in the visual

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineStyleSettings` | [LineChartLineStyleSettings](shapes-10.md#linechartlinestylesettings) | no |  | Line styles options for a line series in `LineChartVisual`. |
| `MarkerStyleSettings` | [LineChartMarkerStyleSettings](shapes-10.md#linechartmarkerstylesettings) | no |  | Marker styles options for a line series in `LineChartVisual`. |
| `DecalSettings` | [DecalSettings](shapes-10.md#decalsettings) | no |  | Decal settings for a line series in `LineChartVisual`. |

### ListControlDisplayOptions

- Kind: structure
- The display options of a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchOptions` | [ListControlSearchOptions](shapes-10.md#listcontrolsearchoptions) | no |  | The configuration of the search options in a list control. |
| `SelectAllOptions` | [ListControlSelectAllOptions](shapes-10.md#listcontrolselectalloptions) | no |  | The configuration of the `Select all` options in a list control. |
| `TitleOptions` | [LabelOptions](shapes-10.md#labeloptions) | no |  | The options to configure the title visibility, name, and font size. |
| `InfoIconLabelOptions` | [SheetControlInfoIconLabelOptions](shapes-10.md#sheetcontrolinfoiconlabeloptions) | no |  | The configuration of info icon label options. |

### ListControlSearchOptions

- Kind: structure
- The configuration of the search options in a list control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility configuration of the search options in a list control. |

### ListControlSelectAllOptions

- Kind: structure
- The configuration of the `Select all` options in a list control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility configuration of the `Select all` options in a list control. |

### LoadingAnimation

- Kind: structure
- The configuration of loading animation in free-form layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility configuration of `LoadingAnimation`. |

### MaximumLabelType

- Kind: structure
- The maximum label of a data path label.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the maximum label. |

### MediaExtractionConfiguration

- Kind: structure
- The configuration for media extraction from knowledge base documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageExtractionConfiguration` | [ImageExtractionConfiguration](shapes-4.md#imageextractionconfiguration) | no |  | The configuration for image extraction. |
| `audioExtractionConfiguration` | [AudioExtractionConfiguration](shapes-1.md#audioextractionconfiguration) | no |  | The configuration for audio extraction. |
| `videoExtractionConfiguration` | [VideoExtractionConfiguration](shapes-10.md#videoextractionconfiguration) | no |  | The configuration for video extraction. |

### MinimumLabelType

- Kind: structure
- The minimum label of a data path label.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the minimum label. |

### PanelConfiguration

- Kind: structure
- A collection of options that configure how each panel displays in a small multiples chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Title` | [PanelTitleOptions](shapes-10.md#paneltitleoptions) | no |  | Configures the title display within each small multiples panel. |
| `BorderVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not each panel displays a border. |
| `BorderThickness` | string | no |  | Sets the line thickness of panel borders. |
| `BorderStyle` | [PanelBorderStyle](shapes-5.md#panelborderstyle) | no |  | Sets the line style of panel borders. |
| `BorderColor` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | Sets the line color of panel borders. |
| `GutterVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not negative space between sibling panels is rendered. |
| `GutterSpacing` | string | no |  | Sets the total amount of negative space to display between sibling panels. |
| `BackgroundVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not a background for each small multiples panel is rendered. |
| `BackgroundColor` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | Sets the background color for each panel. |

### PanelTitleOptions

- Kind: structure
- The options that determine the title styles for each small multiples panel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not panel titles are displayed. |
| `FontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  |  |
| `HorizontalTextAlignment` | [HorizontalTextAlignment](shapes-4.md#horizontaltextalignment) | no |  | Sets the horizontal text alignment of the title within each panel. |

### ParameterDeclaration

- Kind: structure
- The declaration definition of a parameter.<br>For more information, see [Parameters in Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/parameters-in-quicksight.html) in the Amazon Quick Suite User Guide.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringParameterDeclaration` | [StringParameterDeclaration](shapes-10.md#stringparameterdeclaration) | no |  | A parameter declaration for the `String` data type. |
| `DecimalParameterDeclaration` | [DecimalParameterDeclaration](shapes-10.md#decimalparameterdeclaration) | no |  | A parameter declaration for the `Decimal` data type. |
| `IntegerParameterDeclaration` | [IntegerParameterDeclaration](shapes-10.md#integerparameterdeclaration) | no |  | A parameter declaration for the `Integer` data type. |
| `DateTimeParameterDeclaration` | [DateTimeParameterDeclaration](shapes-10.md#datetimeparameterdeclaration) | no |  | A parameter declaration for the `DateTime` data type. |

### PivotOperation

- Kind: structure
- A transform operation that pivots data by converting row values into columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for this operation. |
| `Source` | [TransformOperationSource](shapes-9.md#transformoperationsource) | yes |  | The source transform operation that provides input data for pivoting. |
| `GroupByColumnNames` | list<string> | no | length 0..128 | The list of column names to group by when performing the pivot operation. |
| `ValueColumnConfiguration` | [ValueColumnConfiguration](shapes-10.md#valuecolumnconfiguration) | yes |  | Configuration for how to aggregate values when multiple rows map to the same pivoted column. |
| `PivotConfiguration` | [PivotConfiguration](shapes-6.md#pivotconfiguration) | yes |  | Configuration that specifies which labels to pivot and how to structure the resulting columns. |

### PivotTableFieldOption

- Kind: structure
- The selected field options for the pivot table field options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field ID of the pivot table field. |
| `CustomLabel` | string | no | length 1..2048 | The custom label of the pivot table field. |
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the pivot table field. |

### PivotTableFieldOptions

- Kind: structure
- The field options for a pivot table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectedFieldOptions` | list<[PivotTableFieldOption](shapes-10.md#pivottablefieldoption)> | no | length 0..100 | The selected field options for the pivot table field options. |
| `DataPathOptions` | list<[PivotTableDataPathOption](shapes-6.md#pivottabledatapathoption)> | no | length 0..100 | The data path options for the pivot table field options. |
| `CollapseStateOptions` | list<[PivotTableFieldCollapseStateOption](shapes-6.md#pivottablefieldcollapsestateoption)> | no |  | The collapse state options for the pivot table field options. |

### PivotTablePaginatedReportOptions

- Kind: structure
- The paginated report options for a pivot table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerticalOverflowVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the printing table overflow across pages. |
| `OverflowColumnHeaderVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the repeating header rows on each page. |

### PivotTableRowsLabelOptions

- Kind: structure
- The options for the label thta is located above the row headers. This option is only applicable when `RowsLayout` is set to `HIERARCHY`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the rows label. |
| `CustomLabel` | string | no | length 1..1024 | The custom label string for the rows label. |

### ProgressBarOptions

- Kind: structure
- The options that determine the presentation of the progress bar of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the progress bar. |

### RadarChartAreaStyleSettings

- Kind: structure
- The configured style settings of a radar chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility settings of a radar chart. |

### RadarChartSeriesSettings

- Kind: structure
- The series settings of a radar chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AreaStyleSettings` | [RadarChartAreaStyleSettings](shapes-10.md#radarchartareastylesettings) | no |  | The area style settings of a radar chart. |

### RangeEndsLabelType

- Kind: structure
- The range ends label type of a data path label.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the range ends label. |

### SecondaryValueOptions

- Kind: structure
- The options that determine the presentation of the secondary value of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of the secondary value. |

### SelfUpgradeRequestDetail

- Kind: structure
- Details of a self-upgrade request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpgradeRequestId` | string | no |  | The ID of the self-upgrade request. |
| `UserName` | string | no | length 1..; pattern `^[\u0020-\u00FF]+$` | The username of the user who initiated the self-upgrade request. |
| `OriginalRole` | [UserRole](shapes-9.md#userrole) | no |  | The original role of the user before the upgrade. |
| `RequestedRole` | [UserRole](shapes-9.md#userrole) | no |  | The role that the user is requesting to upgrade to. |
| `RequestNote` | string | no |  | An optional note explaining the reason for the self-upgrade request. |
| `CreationTime` | long | no | model default `0` | The time when the self-upgrade request was created. |
| `RequestStatus` | [SelfUpgradeRequestStatus](shapes-7.md#selfupgraderequeststatus) | no |  | The status of the self-upgrade request. |
| `lastUpdateAttemptTime` | long | no | model default `0` | The time of the last update attempt for the self-upgrade request. |
| `lastUpdateFailureReason` | string | no |  | The reason for the last update failure, if applicable. |

### SeriesItem

- Kind: structure
- The series item configuration of a line chart.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldSeriesItem` | [FieldSeriesItem](shapes-10.md#fieldseriesitem) | no |  | The field series item configuration of a line chart. |
| `DataFieldSeriesItem` | [DataFieldSeriesItem](shapes-10.md#datafieldseriesitem) | no |  | The data field series item configuration of a line chart. |

### SheetControlInfoIconLabelOptions

- Kind: structure
- A control to display info icons for filters and parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility configuration of info icon label options. |
| `InfoIconText` | string | no | length 1..100 | The text content of info icon. |

### StringParameterDeclaration

- Kind: structure
- A parameter declaration for the `String` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterValueType` | [ParameterValueType](shapes-5.md#parametervaluetype) | yes |  | The value type determines whether the parameter is a single-value or multi-value parameter. |
| `Name` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the parameter that is being declared. |
| `DefaultValues` | [StringDefaultValues](shapes-8.md#stringdefaultvalues) | no |  | The default values of a parameter. If the parameter is a single-value parameter, a maximum of one default value can be provided. |
| `ValueWhenUnset` | [StringValueWhenUnsetConfiguration](shapes-10.md#stringvaluewhenunsetconfiguration) | no |  | The configuration that defines the default value of a `String` parameter when a value has not been set. |
| `MappedDataSetParameters` | list<[MappedDataSetParameter](shapes-5.md#mappeddatasetparameter)> | no | length 0..150 |  |

### StringValueWhenUnsetConfiguration

- Kind: structure
- The configuration that defines the default value of a `String` parameter when a value has not been set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValueWhenUnsetOption` | [ValueWhenUnsetOption](shapes-10.md#valuewhenunsetoption) | no |  | The built-in options for default values. The value can be one of the following:<br>- `RECOMMENDED`: The recommended value.<br>- `NULL`: The `NULL` value. |
| `CustomValue` | string | no | sensitive | A custom value that's used when the value of a parameter isn't set. |

### TransformStep

- Kind: structure
- A step in data preparation that performs a specific operation on the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportTableStep` | [ImportTableOperation](shapes-4.md#importtableoperation) | no |  | A transform step that brings data from a source table. |
| `ProjectStep` | [ProjectOperation](shapes-9.md#projectoperation) | no |  |  |
| `FiltersStep` | [FiltersOperation](shapes-9.md#filtersoperation) | no |  | A transform step that applies filter conditions. |
| `CreateColumnsStep` | [CreateColumnsOperation](shapes-9.md#createcolumnsoperation) | no |  |  |
| `RenameColumnsStep` | [RenameColumnsOperation](shapes-9.md#renamecolumnsoperation) | no |  | A transform step that changes the names of one or more columns. |
| `CastColumnTypesStep` | [CastColumnTypesOperation](shapes-9.md#castcolumntypesoperation) | no |  | A transform step that changes the data types of one or more columns. |
| `JoinStep` | [JoinOperation](shapes-9.md#joinoperation) | no |  | A transform step that combines data from two sources based on specified join conditions. |
| `AggregateStep` | [AggregateOperation](shapes-9.md#aggregateoperation) | no |  | A transform step that groups data and applies aggregation functions to calculate summary values. |
| `PivotStep` | [PivotOperation](shapes-10.md#pivotoperation) | no |  | A transform step that converts row values into columns to reshape the data structure. |
| `UnpivotStep` | [UnpivotOperation](shapes-9.md#unpivotoperation) | no |  | A transform step that converts columns into rows to normalize the data structure. |
| `AppendStep` | [AppendOperation](shapes-9.md#appendoperation) | no |  | A transform step that combines rows from multiple sources by stacking them vertically. |

### User

- Kind: structure
- A registered user of Quick Sight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) for the user. |
| `UserName` | string | no | length 1..; pattern `^[\u0020-\u00FF]+$` | The user's user name. This value is required if you are registering a user that will be managed in Quick Sight. In the output, the value for `UserName` is `N/A` when the value for `IdentityType` is `IAM` and the corresponding IAM user is deleted. |
| `Email` | string | no |  | The user's email address. |
| `Role` | [UserRole](shapes-9.md#userrole) | no |  | The Quick Sight role for the user. The user role can be one of the following:.<br>- `READER`: A user who has read-only access to dashboards.<br>- `AUTHOR`: A user who can create data sources, datasets, analyses, and dashboards.<br>- `ADMIN`: A user who is an author, who can also manage Amazon Quick Sight settings.<br>- `READER_PRO`: Reader Pro adds Generative BI capabilities to the Reader role. Reader Pros have access to Amazon Q in Quick Sight, can build stories with Amazon Q, and can generate executive summaries from dashboards.<br>- `AUTHOR_PRO`: Author Pro adds Generative BI capabilities to the Author role. Author Pros can author dashboards with natural language with Amazon Q, build stories with Amazon Q, create Topics for Q&A, and generate executive summaries from dashboards.<br>- `ADMIN_PRO`: Admin Pros are Author Pros who can also manage Quick Sight administrative settings. Admin Pro users are billed at Author Pro pricing.<br>- `RESTRICTED_READER`: This role isn't currently available for use.<br>- `RESTRICTED_AUTHOR`: This role isn't currently available for use. |
| `IdentityType` | [IdentityType](shapes-4.md#identitytype) | no |  | The type of identity authentication used by the user. |
| `Active` | boolean | no | model default `false` | The active status of user. When you create an Quick Sight user that's not an IAM user or an Active Directory user, that user is inactive until they sign in and provide a password. |
| `PrincipalId` | string | no |  | The principal ID of the user. |
| `CustomPermissionsName` | string | no | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The custom permissions profile associated with this user. |
| `ExternalLoginFederationProviderType` | string | no |  | The type of supported external login provider that provides identity to let the user federate into Quick Sight with an associated IAM role. The type can be one of the following.<br>- `COGNITO`: Amazon Cognito. The provider URL is cognito-identity.amazonaws.com.<br>- `CUSTOM_OIDC`: Custom OpenID Connect (OIDC) provider. |
| `ExternalLoginFederationProviderUrl` | string | no |  | The URL of the external login provider. |
| `ExternalLoginId` | string | no |  | The identity ID for the user in the external login provider. |

### VPCConnection

- Kind: structure
- The structure of a VPC connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VPCConnectionId` | string | no | length 1..1000 | The ID of the VPC connection that you're creating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the VPC connection. |
| `Name` | string | no | length 1..128 | The display name for the VPC connection. |
| `VPCId` | string | no |  | The Amazon EC2 VPC ID associated with the VPC connection. |
| `SecurityGroupIds` | list<string> | no | length 1..16 | The Amazon EC2 security group IDs associated with the VPC connection. |
| `DnsResolvers` | list<string> | no |  | A list of IP addresses of DNS resolver endpoints for the VPC connection. |
| `Status` | [VPCConnectionResourceStatus](shapes-10.md#vpcconnectionresourcestatus) | no |  | The status of the VPC connection. |
| `AvailabilityStatus` | [VPCConnectionAvailabilityStatus](shapes-10.md#vpcconnectionavailabilitystatus) | no |  | The availability status of the VPC connection. |
| `NetworkInterfaces` | list<[NetworkInterface](shapes-5.md#networkinterface)> | no |  | A list of network interfaces. |
| `RoleArn` | string | no |  | The ARN of the IAM role associated with the VPC connection. |
| `CreatedTime` | timestamp | no |  | The time that the VPC connection was created. |
| `LastUpdatedTime` | timestamp | no |  | The time that the VPC connection was last updated. |

### VPCConnectionAvailabilityStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `UNAVAILABLE` |  |
| `PARTIALLY_AVAILABLE` |  |

### VPCConnectionResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATION_IN_PROGRESS` |  |
| `CREATION_SUCCESSFUL` |  |
| `CREATION_FAILED` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_SUCCESSFUL` |  |
| `UPDATE_FAILED` |  |
| `DELETION_IN_PROGRESS` |  |
| `DELETION_FAILED` |  |
| `DELETED` |  |

### VPCConnectionSummary

- Kind: structure
- The summary metadata that describes a VPC connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VPCConnectionId` | string | no | length 1..1000 | The ID of the VPC connection that you're creating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the VPC connection. |
| `Name` | string | no | length 1..128 | The display name for the VPC connection. |
| `VPCId` | string | no |  | The Amazon EC2 VPC ID associated with the VPC connection. |
| `SecurityGroupIds` | list<string> | no | length 1..16 | The Amazon EC2 security group IDs associated with the VPC connection. |
| `DnsResolvers` | list<string> | no |  | A list of IP addresses of DNS resolver endpoints for the VPC connection. |
| `Status` | [VPCConnectionResourceStatus](shapes-10.md#vpcconnectionresourcestatus) | no |  | The status of the VPC connection. |
| `AvailabilityStatus` | [VPCConnectionAvailabilityStatus](shapes-10.md#vpcconnectionavailabilitystatus) | no |  | The availability status of the VPC connection. |
| `NetworkInterfaces` | list<[NetworkInterface](shapes-5.md#networkinterface)> | no |  | A list of network interfaces. |
| `RoleArn` | string | no |  | The ARN of the IAM role associated with the VPC connection. |
| `CreatedTime` | timestamp | no |  | The time that the VPC connection was created. |
| `LastUpdatedTime` | timestamp | no |  | The time that the VPC connection was last updated. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |
| `FieldList` | list<[ValidationExceptionField](shapes-10.md#validationexceptionfield)> | no |  | A list of the request fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- A request field that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the field that failed validation. |
| `Message` | string | yes |  | A message that describes why the field failed validation. |

### ValidationStrategy

- Kind: structure
- The option to relax the validation that is required to create and update analyses, dashboards, and templates with definition objects. When you set this value to `LENIENT`, validation is skipped for specific errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [ValidationStrategyMode](shapes-10.md#validationstrategymode) | yes |  | The mode of validation for the asset to be created or updated. When you set this value to `STRICT`, strict validation for every error is enforced. When you set this value to `LENIENT`, validation is skipped for specific UI errors. |

### ValidationStrategyMode

- Kind: enum

| Value | Description |
|---|---|
| `STRICT` |  |
| `LENIENT` |  |

### ValueColumnConfiguration

- Kind: structure
- Configuration for how to handle value columns in pivot operations, including aggregation settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AggregationFunction` | [DataPrepAggregationFunction](shapes-3.md#dataprepaggregationfunction) | no |  | The aggregation function to apply when multiple values map to the same pivoted cell. |

### ValueWhenUnsetOption

- Kind: enum

| Value | Description |
|---|---|
| `RECOMMENDED_VALUE` |  |
| `NULL` |  |

### VerticalTextAlignment

- Kind: enum

| Value | Description |
|---|---|
| `TOP` |  |
| `MIDDLE` |  |
| `BOTTOM` |  |
| `AUTO` |  |

### VideoExtractionConfiguration

- Kind: structure
- The configuration for video extraction from knowledge base documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `videoExtractionStatus` | [VideoExtractionStatus](shapes-10.md#videoextractionstatus) | yes |  | The status of video extraction. Valid values are ENABLED and DISABLED. |
| `videoExtractionType` | [VideoExtractionType](shapes-10.md#videoextractiontype) | no |  | The type of video extraction to perform. |

### VideoExtractionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### VideoExtractionType

- Kind: enum

| Value | Description |
|---|---|
| `AUDIO_TRANSCRIPTION_ONLY` |  |
| `VISUAL_CONTENT_AND_AUDIO_TRANSCRIPTION` |  |

### Visibility

- Kind: enum

| Value | Description |
|---|---|
| `HIDDEN` |  |
| `VISIBLE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
