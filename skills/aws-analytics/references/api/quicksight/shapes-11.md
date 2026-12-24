---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 11/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L6568-L6581 (shape `BarChartFieldWells`, lines 6568-6581 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#BarChartFieldWells": {
      "type": "structure",
      "members": {
        "BarChartAggregatedFieldWells": {
          "target": "com.amazonaws.quicksight#BarChartAggregatedFieldWells",
          "traits": {
            "smithy.api#documentation": "<p>The aggregated field wells of a bar chart.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The field wells of a <code>BarChartVisual</code>.</p>\n         <p>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.</p>"
      }
    },
```

## Options / Props

### BarChartAggregatedFieldWells

- Kind: structure
- The aggregated field wells of a bar chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The category (y-axis) field well of a bar chart. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The value field wells of a bar chart. Values are aggregated by category. |
| `Colors` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The color (group/color) field well of a bar chart. |
| `SmallMultiples` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The small multiples field well of a bar chart. |

### BarChartFieldWells

- Kind: structure
- The field wells of a `BarChartVisual`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BarChartAggregatedFieldWells` | [BarChartAggregatedFieldWells](shapes-11.md#barchartaggregatedfieldwells) | no |  | The aggregated field wells of a bar chart. |

### BodySectionConfiguration

- Kind: structure
- The configuration of a body section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SectionId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a body section. |
| `Content` | [BodySectionContent](shapes-11.md#bodysectioncontent) | yes |  | The configuration of content in a body section. |
| `Style` | [SectionStyle](shapes-8.md#sectionstyle) | no |  | The style options of a body section. |
| `PageBreakConfiguration` | [SectionPageBreakConfiguration](shapes-7.md#sectionpagebreakconfiguration) | no |  | The configuration of a page break for a section. |
| `RepeatConfiguration` | [BodySectionRepeatConfiguration](shapes-7.md#bodysectionrepeatconfiguration) | no |  | Describes the configurations that are required to declare a section as repeating. |

### BodySectionContent

- Kind: structure
- The configuration of content in a body section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Layout` | [SectionLayoutConfiguration](shapes-11.md#sectionlayoutconfiguration) | no |  | The layout configuration of a body section. |

### BoxPlotAggregatedFieldWells

- Kind: structure
- The aggregated field well for a box plot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupBy` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The group by field well of a box plot chart. Values are grouped based on group by fields. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..5 | The value field well of a box plot chart. Values are aggregated based on group by fields. |

### BoxPlotFieldWells

- Kind: structure
- The field wells of a `BoxPlotVisual`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoxPlotAggregatedFieldWells` | [BoxPlotAggregatedFieldWells](shapes-11.md#boxplotaggregatedfieldwells) | no |  | The aggregated field wells of a box plot. |

### CategoricalDimensionField

- Kind: structure
- The dimension type field with categorical type columns..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The custom field ID. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that is used in the `CategoricalDimensionField`. |
| `HierarchyId` | string | no | length 1..512 | The custom hierarchy ID. |
| `FormatConfiguration` | [StringFormatConfiguration](shapes-11.md#stringformatconfiguration) | no |  | The format configuration of the field. |

### CategoricalMeasureField

- Kind: structure
- The measure type field with categorical type columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The custom field ID. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that is used in the `CategoricalMeasureField`. |
| `AggregationFunction` | [CategoricalAggregationFunction](shapes-2.md#categoricalaggregationfunction) | no |  | The aggregation function of the measure field. |
| `FormatConfiguration` | [StringFormatConfiguration](shapes-11.md#stringformatconfiguration) | no |  | The format configuration of the field. |

### CategoryFilter

- Kind: structure
- A `CategoryFilter` filters text values.<br>For more information, see [Adding text filters](https://docs.aws.amazon.com/quicksight/latest/user/add-a-text-filter-data-prep.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | An identifier that uniquely identifies a filter within a dashboard, analysis, or template. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `Configuration` | [CategoryFilterConfiguration](shapes-3.md#categoryfilterconfiguration) | yes |  | The configuration for a `CategoryFilter`. |
| `DefaultFilterControlConfiguration` | [DefaultFilterControlConfiguration](shapes-11.md#defaultfiltercontrolconfiguration) | no |  | The default configurations for the associated controls. This applies only for filters that are scoped to multiple sheets. |

### CategoryInnerFilter

- Kind: structure
- A `CategoryInnerFilter` filters text values for the `NestedFilter`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  |  |
| `Configuration` | [CategoryFilterConfiguration](shapes-3.md#categoryfilterconfiguration) | yes |  |  |
| `DefaultFilterControlConfiguration` | [DefaultFilterControlConfiguration](shapes-11.md#defaultfiltercontrolconfiguration) | no |  |  |

### ColumnConfiguration

- Kind: structure
- The general configuration of a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column. |
| `FormatConfiguration` | [FormatConfiguration](shapes-11.md#formatconfiguration) | no |  | The format configuration of a column. |
| `Role` | [ColumnRole](shapes-2.md#columnrole) | no |  | The role of the column. |
| `ColorsConfiguration` | [ColorsConfiguration](shapes-8.md#colorsconfiguration) | no |  | The color configurations of the column. |
| `DecalSettingsConfiguration` | [DecalSettingsConfiguration](shapes-10.md#decalsettingsconfiguration) | no |  | Decal configuration of the column. |

### ComboChartAggregatedFieldWells

- Kind: structure
- The aggregated field wells of a combo chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The aggregated category field wells of a combo chart. |
| `BarValues` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The aggregated `BarValues` field well of a combo chart. |
| `Colors` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The aggregated colors field well of a combo chart. |
| `LineValues` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The aggregated `LineValues` field well of a combo chart. |

### ComboChartFieldWells

- Kind: structure
- The field wells of the visual.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComboChartAggregatedFieldWells` | [ComboChartAggregatedFieldWells](shapes-11.md#combochartaggregatedfieldwells) | no |  | The aggregated field wells of a combo chart. Combo charts only have aggregated field wells. Columns in a combo chart are aggregated by category. |

### ComparisonConfiguration

- Kind: structure
- The comparison display configuration of a KPI or gauge chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComparisonMethod` | [ComparisonMethod](shapes-2.md#comparisonmethod) | no |  | The method of the comparison. Choose from the following options:<br>- `DIFFERENCE`<br>- `PERCENT_DIFFERENCE`<br>- `PERCENT` |
| `ComparisonFormat` | [ComparisonFormatConfiguration](shapes-11.md#comparisonformatconfiguration) | no |  | The format of the comparison. |

### ComparisonFormatConfiguration

- Kind: structure
- The format of the comparison.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberDisplayFormatConfiguration` | [NumberDisplayFormatConfiguration](shapes-11.md#numberdisplayformatconfiguration) | no |  | The number display format. |
| `PercentageDisplayFormatConfiguration` | [PercentageDisplayFormatConfiguration](shapes-11.md#percentagedisplayformatconfiguration) | no |  | The percentage display format. |

### CurrencyDisplayFormatConfiguration

- Kind: structure
- The options that determine the currency display format configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no | length 1..128; sensitive | Determines the prefix value of the currency format. |
| `Suffix` | string | no | length 1..128; sensitive | Determines the suffix value of the currency format. |
| `SeparatorConfiguration` | [NumericSeparatorConfiguration](shapes-11.md#numericseparatorconfiguration) | no |  | The options that determine the numeric separator configuration. |
| `Symbol` | string | no | pattern `^[A-Z]{3}$` | Determines the symbol for the currency format. |
| `DecimalPlacesConfiguration` | [DecimalPlacesConfiguration](shapes-3.md#decimalplacesconfiguration) | no |  | The option that determines the decimal places configuration. |
| `NumberScale` | [NumberScale](shapes-5.md#numberscale) | no |  | Determines the number scale value for the currency format. |
| `NegativeValueConfiguration` | [NegativeValueConfiguration](shapes-5.md#negativevalueconfiguration) | no |  | The options that determine the negative value configuration. |
| `NullValueFormatConfiguration` | [NullValueFormatConfiguration](shapes-5.md#nullvalueformatconfiguration) | no |  | The options that determine the null value format configuration. |

### DateDimensionField

- Kind: structure
- The dimension type field with date type columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The custom field ID. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that is used in the `DateDimensionField`. |
| `DateGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The date granularity of the `DateDimensionField`. Choose one of the following options:<br>- `YEAR`<br>- `QUARTER`<br>- `MONTH`<br>- `WEEK`<br>- `DAY`<br>- `HOUR`<br>- `MINUTE`<br>- `SECOND`<br>- `MILLISECOND` |
| `HierarchyId` | string | no | length 1..512 | The custom hierarchy ID. |
| `FormatConfiguration` | [DateTimeFormatConfiguration](shapes-11.md#datetimeformatconfiguration) | no |  | The format configuration of the field. |

### DateMeasureField

- Kind: structure
- The measure type field with date type columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The custom field ID. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that is used in the `DateMeasureField`. |
| `AggregationFunction` | [DateAggregationFunction](shapes-3.md#dateaggregationfunction) | no |  | The aggregation function of the measure field. |
| `FormatConfiguration` | [DateTimeFormatConfiguration](shapes-11.md#datetimeformatconfiguration) | no |  | The format configuration of the field. |

### DateTimeFormatConfiguration

- Kind: structure
- Formatting configuration for `DateTime` fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DateTimeFormat` | string | no | length 1..128 | Determines the `DateTime` format. |
| `NullValueFormatConfiguration` | [NullValueFormatConfiguration](shapes-5.md#nullvalueformatconfiguration) | no |  | The options that determine the null value format configuration. |
| `NumericFormatConfiguration` | [NumericFormatConfiguration](shapes-11.md#numericformatconfiguration) | no |  | The formatting configuration for numeric `DateTime` fields. |

### DefaultFilterControlConfiguration

- Kind: structure
- The default configuration for all dependent controls of the filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Title` | string | no | length 0..2048; model default `""` | The title of the `DefaultFilterControlConfiguration`. This title is shared by all controls that are tied to this filter. |
| `ControlOptions` | [DefaultFilterControlOptions](shapes-11.md#defaultfiltercontroloptions) | yes |  | The control option for the `DefaultFilterControlConfiguration`. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the default filter control. |

### DefaultFilterControlOptions

- Kind: structure
- The option that corresponds to the control type of the filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultDateTimePickerOptions` | [DefaultDateTimePickerControlOptions](shapes-10.md#defaultdatetimepickercontroloptions) | no |  | The default options that correspond to the filter control type of a `DateTimePicker`. |
| `DefaultListOptions` | [DefaultFilterListControlOptions](shapes-10.md#defaultfilterlistcontroloptions) | no |  | The default options that correspond to the `List` filter control type. |
| `DefaultDropdownOptions` | [DefaultFilterDropDownControlOptions](shapes-10.md#defaultfilterdropdowncontroloptions) | no |  | The default options that correspond to the `Dropdown` filter control type. |
| `DefaultTextFieldOptions` | [DefaultTextFieldControlOptions](shapes-11.md#defaulttextfieldcontroloptions) | no |  | The default options that correspond to the `TextField` filter control type. |
| `DefaultTextAreaOptions` | [DefaultTextAreaControlOptions](shapes-11.md#defaulttextareacontroloptions) | no |  | The default options that correspond to the `TextArea` filter control type. |
| `DefaultSliderOptions` | [DefaultSliderControlOptions](shapes-11.md#defaultslidercontroloptions) | no |  | The default options that correspond to the `Slider` filter control type. |
| `DefaultRelativeDateTimeOptions` | [DefaultRelativeDateTimeControlOptions](shapes-11.md#defaultrelativedatetimecontroloptions) | no |  | The default options that correspond to the `RelativeDateTime` filter control type. |
| `DefaultHierarchyList` | [DefaultHierarchyFilterListControlOptions](shapes-10.md#defaulthierarchyfilterlistcontroloptions) | no |  | The default options that correspond to the `HierarchyList` filter control type. |
| `DefaultHierarchyDropdown` | [DefaultHierarchyFilterDropDownControlOptions](shapes-10.md#defaulthierarchyfilterdropdowncontroloptions) | no |  | The default options that correspond to the `HierarchyDropdown` filter control type. |

### DefaultRelativeDateTimeControlOptions

- Kind: structure
- The default options that correspond to the `RelativeDateTime` filter control type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayOptions` | [RelativeDateTimeControlDisplayOptions](shapes-11.md#relativedatetimecontroldisplayoptions) | no |  | The display options of a control. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configuration of the Apply button on a `RelativeDateTimeControl`. |

### DefaultSliderControlOptions

- Kind: structure
- The default options that correspond to the `Slider` filter control type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayOptions` | [SliderControlDisplayOptions](shapes-11.md#slidercontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlSliderType](shapes-7.md#sheetcontrolslidertype) | no |  | The type of the `DefaultSliderControlOptions`. Choose one of the following options:<br>- `SINGLE_POINT`: Filter against(equals) a single data point.<br>- `RANGE`: Filter data that is in a specified range. |
| `MaximumValue` | double | yes | model default `0` | The larger value that is displayed at the right of the slider. |
| `MinimumValue` | double | yes | model default `0` | The smaller value that is displayed at the left of the slider. |
| `StepSize` | double | yes | model default `0` | The number of increments that the slider bar is divided into. |

### DefaultTextAreaControlOptions

- Kind: structure
- The default options that correspond to the `TextArea` filter control type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Delimiter` | string | no | length 1..2048 | The delimiter that is used to separate the lines in text. |
| `DisplayOptions` | [TextAreaControlDisplayOptions](shapes-11.md#textareacontroldisplayoptions) | no |  | The display options of a control. |

### DefaultTextFieldControlOptions

- Kind: structure
- The default options that correspond to the `TextField` filter control type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayOptions` | [TextFieldControlDisplayOptions](shapes-11.md#textfieldcontroldisplayoptions) | no |  | The display options of a control. |

### DimensionField

- Kind: structure
- The dimension type field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumericalDimensionField` | [NumericalDimensionField](shapes-11.md#numericaldimensionfield) | no |  | The dimension type field with numerical type columns. |
| `CategoricalDimensionField` | [CategoricalDimensionField](shapes-11.md#categoricaldimensionfield) | no |  | The dimension type field with categorical type columns. |
| `DateDimensionField` | [DateDimensionField](shapes-11.md#datedimensionfield) | no |  | The dimension type field with date type columns. |

### FieldBasedTooltip

- Kind: structure
- The setup for the detailed tooltip.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AggregationVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of `Show aggregations`. |
| `TooltipTitleType` | [TooltipTitleType](shapes-9.md#tooltiptitletype) | no |  | The type for the >tooltip title. Choose one of the following options:<br>- `NONE`: Doesn't use the primary value as the title.<br>- `PRIMARY_VALUE`: Uses primary value as the title. |
| `TooltipFields` | list<[TooltipItem](shapes-11.md#tooltipitem)> | no | length 0..100 | The fields configuration in the tooltip. |

### FilledMapAggregatedFieldWells

- Kind: structure
- The aggregated field well of the filled map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Geospatial` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The aggregated location field well of the filled map. Values are grouped by location fields. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..1 | The aggregated color field well of a filled map. Values are aggregated based on location fields. |

### FilledMapFieldWells

- Kind: structure
- The field wells of a `FilledMapVisual`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilledMapAggregatedFieldWells` | [FilledMapAggregatedFieldWells](shapes-11.md#filledmapaggregatedfieldwells) | no |  | The aggregated field well of the filled map. |

### FilterControl

- Kind: structure
- The control of a filter that is used to interact with a dashboard or an analysis.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DateTimePicker` | [FilterDateTimePickerControl](shapes-10.md#filterdatetimepickercontrol) | no |  | A control from a date filter that is used to specify date and time. |
| `List` | [FilterListControl](shapes-10.md#filterlistcontrol) | no |  | A control to display a list of buttons or boxes. This is used to select either a single value or multiple values. |
| `Dropdown` | [FilterDropDownControl](shapes-10.md#filterdropdowncontrol) | no |  | A control to display a dropdown list with buttons that are used to select a single value. |
| `TextField` | [FilterTextFieldControl](shapes-11.md#filtertextfieldcontrol) | no |  | A control to display a text box that is used to enter a single entry. |
| `TextArea` | [FilterTextAreaControl](shapes-11.md#filtertextareacontrol) | no |  | A control to display a text box that is used to enter multiple entries. |
| `Slider` | [FilterSliderControl](shapes-11.md#filterslidercontrol) | no |  | A control to display a horizontal toggle bar. This is used to change a value by sliding the toggle. |
| `RelativeDateTime` | [FilterRelativeDateTimeControl](shapes-11.md#filterrelativedatetimecontrol) | no |  | A control from a date filter that is used to specify the relative date. |
| `CrossSheet` | [FilterCrossSheetControl](shapes-3.md#filtercrosssheetcontrol) | no |  | A control from a filter that is scoped across more than one sheet. This represents your filter control on a sheet |
| `HierarchyList` | [HierarchyFilterListControl](shapes-10.md#hierarchyfilterlistcontrol) | no |  | A control from a hierarchy filter that displays the hierarchy as a list. You can expand a value to see and select the values beneath it, and select either a single value or multiple values. |
| `HierarchyDropdown` | [HierarchyFilterDropDownControl](shapes-10.md#hierarchyfilterdropdowncontrol) | no |  | A control from a hierarchy filter that displays the hierarchy as a dropdown list. You can expand a value to see and select the values beneath it, and select either a single value or multiple values. |

### FilterRelativeDateTimeControl

- Kind: structure
- A control from a date filter that is used to specify the relative date.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `FilterTextAreaControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `FilterTextAreaControl`. |
| `SourceFilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The source filter ID of the `FilterTextAreaControl`. |
| `DisplayOptions` | [RelativeDateTimeControlDisplayOptions](shapes-11.md#relativedatetimecontroldisplayoptions) | no |  | The display options of a control. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configuration of the Apply button on a `FilterRelativeDateTimeControl`. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### FilterSliderControl

- Kind: structure
- A control to display a horizontal toggle bar. This is used to change a value by sliding the toggle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `FilterSliderControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `FilterSliderControl`. |
| `SourceFilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The source filter ID of the `FilterSliderControl`. |
| `DisplayOptions` | [SliderControlDisplayOptions](shapes-11.md#slidercontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlSliderType](shapes-7.md#sheetcontrolslidertype) | no |  | The type of the `FilterSliderControl`. Choose one of the following options:<br>- `SINGLE_POINT`: Filter against(equals) a single data point.<br>- `RANGE`: Filter data that is in a specified range. |
| `MaximumValue` | double | yes | model default `0` | The larger value that is displayed at the right of the slider. |
| `MinimumValue` | double | yes | model default `0` | The smaller value that is displayed at the left of the slider. |
| `StepSize` | double | yes | model default `0` | The number of increments that the slider bar is divided into. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### FilterTextAreaControl

- Kind: structure
- A control to display a text box that is used to enter multiple entries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `FilterTextAreaControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `FilterTextAreaControl`. |
| `SourceFilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The source filter ID of the `FilterTextAreaControl`. |
| `Delimiter` | string | no | length 1..2048 | The delimiter that is used to separate the lines in text. |
| `DisplayOptions` | [TextAreaControlDisplayOptions](shapes-11.md#textareacontroldisplayoptions) | no |  | The display options of a control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### FilterTextFieldControl

- Kind: structure
- A control to display a text box that is used to enter a single entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `FilterTextFieldControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `FilterTextFieldControl`. |
| `SourceFilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The source filter ID of the `FilterTextFieldControl`. |
| `DisplayOptions` | [TextFieldControlDisplayOptions](shapes-11.md#textfieldcontroldisplayoptions) | no |  | The display options of a control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### ForecastComputation

- Kind: structure
- The forecast computation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID for a computation. |
| `Name` | string | no |  | The name of a computation. |
| `Time` | [DimensionField](shapes-11.md#dimensionfield) | no |  | The time field that is used in a computation. |
| `Value` | [MeasureField](shapes-11.md#measurefield) | no |  | The value field that is used in a computation. |
| `PeriodsForward` | integer | no | range 1..1000 | The periods forward setup of a forecast computation. |
| `PeriodsBackward` | integer | no | range 0..1000 | The periods backward setup of a forecast computation. |
| `UpperBoundary` | double | no |  | The upper boundary setup of a forecast computation. |
| `LowerBoundary` | double | no |  | The lower boundary setup of a forecast computation. |
| `PredictionInterval` | integer | no | range 50..95 | The prediction interval setup of a forecast computation. |
| `Seasonality` | [ForecastComputationSeasonality](shapes-4.md#forecastcomputationseasonality) | no |  | The seasonality setup of a forecast computation. Choose one of the following options:<br>- `AUTOMATIC`<br>- `CUSTOM`: Checks the custom seasonality value. |
| `CustomSeasonalityValue` | integer | no | range 1..180 | The custom seasonality value setup of a forecast computation. |

### FormatConfiguration

- Kind: structure
- The formatting configuration for all types of field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringFormatConfiguration` | [StringFormatConfiguration](shapes-11.md#stringformatconfiguration) | no |  | Formatting configuration for string fields. |
| `NumberFormatConfiguration` | [NumberFormatConfiguration](shapes-11.md#numberformatconfiguration) | no |  | Formatting configuration for number fields. |
| `DateTimeFormatConfiguration` | [DateTimeFormatConfiguration](shapes-11.md#datetimeformatconfiguration) | no |  | Formatting configuration for `DateTime` fields. |

### FreeFormLayoutConfiguration

- Kind: structure
- The configuration of a free-form layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Elements` | list<[FreeFormLayoutElement](shapes-11.md#freeformlayoutelement)> | yes | length 0..430 | The elements that are included in a free-form layout. |
| `CanvasSizeOptions` | [FreeFormLayoutCanvasSizeOptions](shapes-4.md#freeformlayoutcanvassizeoptions) | no |  |  |
| `Groups` | list<[SheetLayoutGroup](shapes-7.md#sheetlayoutgroup)> | no | length 0..215 | The groups that are included in a free-form layout. |

### FreeFormLayoutElement

- Kind: structure
- An element within a free-form layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElementId` | string | yes | length 1..512; pattern `^[\w\-]+$` | A unique identifier for an element within a free-form layout. |
| `ElementType` | [LayoutElementType](shapes-5.md#layoutelementtype) | yes |  | The type of element. |
| `XAxisLocation` | string | yes |  | The x-axis coordinate of the element. |
| `YAxisLocation` | string | yes |  | The y-axis coordinate of the element. |
| `Width` | string | yes |  | The width of an element within a free-form layout. |
| `Height` | string | yes |  | The height of an element within a free-form layout. |
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of an element within a free-form layout. |
| `RenderingRules` | list<[SheetElementRenderingRule](shapes-11.md#sheetelementrenderingrule)> | no | length 0..10000 | The rendering rules that determine when an element should be displayed within a free-form layout. |
| `BorderStyle` | [FreeFormLayoutElementBorderStyle](shapes-10.md#freeformlayoutelementborderstyle) | no |  | The border style configuration of a free-form layout element. |
| `SelectedBorderStyle` | [FreeFormLayoutElementBorderStyle](shapes-10.md#freeformlayoutelementborderstyle) | no |  | The border style configuration of a free-form layout element. This border style is used when the element is selected. |
| `BackgroundStyle` | [FreeFormLayoutElementBackgroundStyle](shapes-10.md#freeformlayoutelementbackgroundstyle) | no |  | The background style configuration of a free-form layout element. |
| `LoadingAnimation` | [LoadingAnimation](shapes-10.md#loadinganimation) | no |  | The loading animation configuration of a free-form layout element. |
| `BorderRadius` | string | no | length 0..50 | The border radius of a free-form layout element. |
| `Padding` | string | no | length 0..200 | The padding of a free-form layout element. |

### FreeFormSectionLayoutConfiguration

- Kind: structure
- The free-form layout configuration of a section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Elements` | list<[FreeFormLayoutElement](shapes-11.md#freeformlayoutelement)> | yes | length 0..430 | The elements that are included in the free-form layout. |

### FunnelChartAggregatedFieldWells

- Kind: structure
- The field well configuration of a `FunnelChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The category field wells of a funnel chart. Values are grouped by category fields. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..1 | The value field wells of a funnel chart. Values are aggregated based on categories. |

### FunnelChartFieldWells

- Kind: structure
- The field well configuration of a `FunnelChartVisual`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunnelChartAggregatedFieldWells` | [FunnelChartAggregatedFieldWells](shapes-11.md#funnelchartaggregatedfieldwells) | no |  | The field well configuration of a `FunnelChartVisual`. |

### GaugeChartFieldWells

- Kind: structure
- The field well configuration of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The value field wells of a `GaugeChartVisual`. |
| `TargetValues` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The target value field wells of a `GaugeChartVisual`. |

### GaugeChartOptions

- Kind: structure
- The options that determine the presentation of the `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryValueDisplayType` | [PrimaryValueDisplayType](shapes-6.md#primaryvaluedisplaytype) | no |  | The options that determine the primary value display type. |
| `Comparison` | [ComparisonConfiguration](shapes-11.md#comparisonconfiguration) | no |  | The comparison configuration of a `GaugeChartVisual`. |
| `ArcAxis` | [ArcAxisConfiguration](shapes-1.md#arcaxisconfiguration) | no |  | The arc axis configuration of a `GaugeChartVisual`. |
| `Arc` | [ArcConfiguration](shapes-1.md#arcconfiguration) | no |  | The arc configuration of a `GaugeChartVisual`. |
| `PrimaryValueFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  | The options that determine the primary value font configuration. |

### GeospatialLayerColorField

- Kind: structure
- The color field that defines a gradient or categorical style.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColorDimensionsFields` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | A list of color dimension fields. |
| `ColorValuesFields` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..1 | A list of color measure fields. |

### GeospatialMapAggregatedFieldWells

- Kind: structure
- The aggregated field wells for a geospatial map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Geospatial` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The geospatial field wells of a geospatial map. Values are grouped by geospatial fields. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The size field wells of a geospatial map. Values are aggregated based on geospatial fields. |
| `Colors` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The color field wells of a geospatial map. |

### GeospatialMapFieldWells

- Kind: structure
- The field wells of a `GeospatialMapVisual`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeospatialMapAggregatedFieldWells` | [GeospatialMapAggregatedFieldWells](shapes-11.md#geospatialmapaggregatedfieldwells) | no |  | The aggregated field well for a geospatial map. |

### GrowthRateComputation

- Kind: structure
- The growth rate computation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID for a computation. |
| `Name` | string | no |  | The name of a computation. |
| `Time` | [DimensionField](shapes-11.md#dimensionfield) | no |  | The time field that is used in a computation. |
| `Value` | [MeasureField](shapes-11.md#measurefield) | no |  | The value field that is used in a computation. |
| `PeriodSize` | integer | no | range 2..52 | The period size setup of a growth rate computation. |

### HeaderFooterSectionConfiguration

- Kind: structure
- The configuration of a header or footer section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SectionId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the header or footer section. |
| `Layout` | [SectionLayoutConfiguration](shapes-11.md#sectionlayoutconfiguration) | yes |  | The layout configuration of the header or footer section. |
| `Style` | [SectionStyle](shapes-8.md#sectionstyle) | no |  | The style options of a header or footer section. |

### HeatMapAggregatedFieldWells

- Kind: structure
- The aggregated field wells of a heat map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rows` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The rows field well of a heat map. |
| `Columns` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The columns field well of a heat map. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..1 | The values field well of a heat map. |

### HeatMapFieldWells

- Kind: structure
- The field well configuration of a heat map.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeatMapAggregatedFieldWells` | [HeatMapAggregatedFieldWells](shapes-11.md#heatmapaggregatedfieldwells) | no |  | The aggregated field wells of a heat map. |

### HierarchyFilter

- Kind: structure
- A `HierarchyFilter` filters data by drilling down through an ordered list of columns. Each level in the list narrows the data by one column, and the selected values at each level determine which values are available at the next.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | An identifier that uniquely identifies a filter within a dashboard, analysis, or template. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that anchors the filter. This column determines the dataset that the whole filter applies to, so every column in `HierarchyLevels` and in `HierarchyTree` must belong to the same dataset. |
| `HierarchyLevels` | list<[HierarchyFilterLevel](shapes-4.md#hierarchyfilterlevel)> | yes | length 1..5 | The ordered list of columns that defines the drill-down path of the filter. The first level is the top of the hierarchy. You can specify a maximum of 5 levels. |
| `HierarchyTree` | [HierarchyFilterNode](shapes-4.md#hierarchyfilternode) | no |  | The tree of selected values for the filter. Each node records the values that are selected at one level of the hierarchy, and its children record the selections beneath those values. Omit this attribute to define the drill-down path without restricting any values. |
| `NullOption` | [FilterNullOption](shapes-3.md#filternulloption) | yes |  | This option determines how null values should be treated when filtering data.<br>- `ALL_VALUES`: Include null values in filtered results.<br>- `NULLS_ONLY`: Only include null values in filtered results.<br>- `NON_NULLS_ONLY`: Exclude null values from filtered results. |
| `MatchOperator` | [HierarchyFilterMatchOperator](shapes-4.md#hierarchyfiltermatchoperator) | yes |  | Determines whether the values selected in `HierarchyTree` are kept or removed. Choose one of the following options:<br>- `INCLUDE`: Keep only the selected values.<br>- `EXCLUDE`: Remove the selected values. |
| `DefaultFilterControlConfiguration` | [DefaultFilterControlConfiguration](shapes-11.md#defaultfiltercontrolconfiguration) | no |  | The default configurations for the associated controls. This applies only for filters that are scoped to multiple sheets. |

### HistogramAggregatedFieldWells

- Kind: structure
- The field well configuration of a histogram.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..1 | The value field wells of a histogram. Values are aggregated by `COUNT` or `DISTINCT_COUNT`. |

### HistogramFieldWells

- Kind: structure
- The field well configuration of a histogram.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HistogramAggregatedFieldWells` | [HistogramAggregatedFieldWells](shapes-11.md#histogramaggregatedfieldwells) | no |  | The field well configuration of a histogram. |

### InnerFilter

- Kind: structure
- The `InnerFilter` defines the subset of data to be used with the `NestedFilter`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoryInnerFilter` | [CategoryInnerFilter](shapes-11.md#categoryinnerfilter) | no |  | A `CategoryInnerFilter` filters text values for the `NestedFilter`. |

### KPIFieldWells

- Kind: structure
- The field well configuration of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The value field wells of a KPI visual. |
| `TargetValues` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The target value field wells of a KPI visual. |
| `TrendGroups` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The trend group field wells of a KPI visual. |

### Layout

- Kind: structure
- A `Layout` defines the placement of elements within a sheet.<br>For more information, see [Types of layout](https://docs.aws.amazon.com/quicksight/latest/user/types-of-layout.html) in the Amazon Quick Suite User Guide.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Configuration` | [LayoutConfiguration](shapes-11.md#layoutconfiguration) | yes |  | The configuration that determines what the type of layout for a sheet. |

### LayoutConfiguration

- Kind: structure
- The configuration that determines what the type of layout will be used on a sheet.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GridLayout` | [GridLayoutConfiguration](shapes-10.md#gridlayoutconfiguration) | no |  | A type of layout that can be used on a sheet. In a grid layout, visuals snap to a grid with standard spacing and alignment. Dashboards are displayed as designed, with options to fit to screen or view at actual size. A grid layout can be configured to behave in one of two ways when the viewport is resized: `FIXED` or `RESPONSIVE`. |
| `FreeFormLayout` | [FreeFormLayoutConfiguration](shapes-11.md#freeformlayoutconfiguration) | no |  | A free-form is optimized for a fixed width and has more control over the exact placement of layout elements. |
| `SectionBasedLayout` | [SectionBasedLayoutConfiguration](shapes-11.md#sectionbasedlayoutconfiguration) | no |  | A section based layout organizes visuals into multiple sections and has customized header, footer and page break. |

### LineChartAggregatedFieldWells

- Kind: structure
- The field well configuration of a line chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The category field wells of a line chart. Values are grouped by category fields. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The value field wells of a line chart. Values are aggregated based on categories. |
| `Colors` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The color field wells of a line chart. Values are grouped by category fields. |
| `SmallMultiples` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The small multiples field well of a line chart. |

### LineChartFieldWells

- Kind: structure
- The field well configuration of a line chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineChartAggregatedFieldWells` | [LineChartAggregatedFieldWells](shapes-11.md#linechartaggregatedfieldwells) | no |  | The field well configuration of a line chart. |

### MaximumMinimumComputation

- Kind: structure
- The maximum and minimum computation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID for a computation. |
| `Name` | string | no |  | The name of a computation. |
| `Time` | [DimensionField](shapes-11.md#dimensionfield) | no |  | The time field that is used in a computation. |
| `Value` | [MeasureField](shapes-11.md#measurefield) | no |  | The value field that is used in a computation. |
| `Type` | [MaximumMinimumComputationType](shapes-5.md#maximumminimumcomputationtype) | yes |  | The type of computation. Choose one of the following options:<br>- MAXIMUM: A maximum computation.<br>- MINIMUM: A minimum computation. |

### MeasureField

- Kind: structure
- The measure (metric) type field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumericalMeasureField` | [NumericalMeasureField](shapes-11.md#numericalmeasurefield) | no |  | The measure type field with numerical type columns. |
| `CategoricalMeasureField` | [CategoricalMeasureField](shapes-11.md#categoricalmeasurefield) | no |  | The measure type field with categorical type columns. |
| `DateMeasureField` | [DateMeasureField](shapes-11.md#datemeasurefield) | no |  | The measure type field with date type columns. |
| `CalculatedMeasureField` | [CalculatedMeasureField](shapes-2.md#calculatedmeasurefield) | no |  | The calculated measure field only used in pivot tables. |

### MetricComparisonComputation

- Kind: structure
- The metric comparison computation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID for a computation. |
| `Name` | string | no |  | The name of a computation. |
| `Time` | [DimensionField](shapes-11.md#dimensionfield) | no |  | The time field that is used in a computation. |
| `FromValue` | [MeasureField](shapes-11.md#measurefield) | no |  | The field that is used in a metric comparison from value setup. |
| `TargetValue` | [MeasureField](shapes-11.md#measurefield) | no |  | The field that is used in a metric comparison to value setup. |

### NestedFilter

- Kind: structure
- A `NestedFilter` filters data with a subset of data that is defined by the nested inner filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | An identifier that uniquely identifies a filter within a dashboard, analysis, or template. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `IncludeInnerSet` | boolean | yes | model default `false` | A boolean condition to include or exclude the subset that is defined by the values of the nested inner filter. |
| `InnerFilter` | [InnerFilter](shapes-11.md#innerfilter) | yes |  | The `InnerFilter` defines the subset of data to be used with the `NestedFilter`. |

### NumberDisplayFormatConfiguration

- Kind: structure
- The options that determine the number display format configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no | length 1..128; sensitive | Determines the prefix value of the number format. |
| `Suffix` | string | no | length 1..128; sensitive | Determines the suffix value of the number format. |
| `SeparatorConfiguration` | [NumericSeparatorConfiguration](shapes-11.md#numericseparatorconfiguration) | no |  | The options that determine the numeric separator configuration. |
| `DecimalPlacesConfiguration` | [DecimalPlacesConfiguration](shapes-3.md#decimalplacesconfiguration) | no |  | The option that determines the decimal places configuration. |
| `NumberScale` | [NumberScale](shapes-5.md#numberscale) | no |  | Determines the number scale value of the number format. |
| `NegativeValueConfiguration` | [NegativeValueConfiguration](shapes-5.md#negativevalueconfiguration) | no |  | The options that determine the negative value configuration. |
| `NullValueFormatConfiguration` | [NullValueFormatConfiguration](shapes-5.md#nullvalueformatconfiguration) | no |  | The options that determine the null value format configuration. |

### NumberFormatConfiguration

- Kind: structure
- Formatting configuration for number fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FormatConfiguration` | [NumericFormatConfiguration](shapes-11.md#numericformatconfiguration) | no |  | The options that determine the numeric format configuration. |

### NumericEqualityFilter

- Kind: structure
- A `NumericEqualityFilter` filters values that are equal to the specified value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | An identifier that uniquely identifies a filter within a dashboard, analysis, or template. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `Value` | double | no |  | The input value. |
| `SelectAllOptions` | [NumericFilterSelectAllOptions](shapes-5.md#numericfilterselectalloptions) | no |  | Select all of the values. Null is not the assigned value of select all.<br>- `FILTER_ALL_VALUES` |
| `MatchOperator` | [NumericEqualityMatchOperator](shapes-5.md#numericequalitymatchoperator) | yes |  | The match operator that is used to determine if a filter should be applied. |
| `AggregationFunction` | [AggregationFunction](shapes-7.md#aggregationfunction) | no |  | The aggregation function of the filter. |
| `ParameterName` | string | no | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The parameter whose value should be used for the filter value. |
| `NullOption` | [FilterNullOption](shapes-3.md#filternulloption) | yes |  | This option determines how null values should be treated when filtering data.<br>- `ALL_VALUES`: Include null values in filtered results.<br>- `NULLS_ONLY`: Only include null values in filtered results.<br>- `NON_NULLS_ONLY`: Exclude null values from filtered results. |
| `DefaultFilterControlConfiguration` | [DefaultFilterControlConfiguration](shapes-11.md#defaultfiltercontrolconfiguration) | no |  | The default configurations for the associated controls. This applies only for filters that are scoped to multiple sheets. |

### NumericFormatConfiguration

- Kind: structure
- The options that determine the numeric format configuration.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberDisplayFormatConfiguration` | [NumberDisplayFormatConfiguration](shapes-11.md#numberdisplayformatconfiguration) | no |  | The options that determine the number display format configuration. |
| `CurrencyDisplayFormatConfiguration` | [CurrencyDisplayFormatConfiguration](shapes-11.md#currencydisplayformatconfiguration) | no |  | The options that determine the currency display format configuration. |
| `PercentageDisplayFormatConfiguration` | [PercentageDisplayFormatConfiguration](shapes-11.md#percentagedisplayformatconfiguration) | no |  | The options that determine the percentage display format configuration. |

### NumericRangeFilter

- Kind: structure
- A `NumericRangeFilter` filters values that are within the value range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | An identifier that uniquely identifies a filter within a dashboard, analysis, or template. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `IncludeMinimum` | boolean | no |  | Determines whether the minimum value in the filter value range should be included in the filtered results. |
| `IncludeMaximum` | boolean | no |  | Determines whether the maximum value in the filter value range should be included in the filtered results. |
| `RangeMinimum` | [NumericRangeFilterValue](shapes-5.md#numericrangefiltervalue) | no |  | The minimum value for the filter value range. |
| `RangeMaximum` | [NumericRangeFilterValue](shapes-5.md#numericrangefiltervalue) | no |  | The maximum value for the filter value range. |
| `SelectAllOptions` | [NumericFilterSelectAllOptions](shapes-5.md#numericfilterselectalloptions) | no |  | Select all of the values. Null is not the assigned value of select all.<br>- `FILTER_ALL_VALUES` |
| `AggregationFunction` | [AggregationFunction](shapes-7.md#aggregationfunction) | no |  | The aggregation function of the filter. |
| `NullOption` | [FilterNullOption](shapes-3.md#filternulloption) | yes |  | This option determines how null values should be treated when filtering data.<br>- `ALL_VALUES`: Include null values in filtered results.<br>- `NULLS_ONLY`: Only include null values in filtered results.<br>- `NON_NULLS_ONLY`: Exclude null values from filtered results. |
| `DefaultFilterControlConfiguration` | [DefaultFilterControlConfiguration](shapes-11.md#defaultfiltercontrolconfiguration) | no |  | The default configurations for the associated controls. This applies only for filters that are scoped to multiple sheets. |

### NumericSeparatorConfiguration

- Kind: structure
- The options that determine the numeric separator configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DecimalSeparator` | [NumericSeparatorSymbol](shapes-5.md#numericseparatorsymbol) | no |  | Determines the decimal separator. |
| `ThousandsSeparator` | [ThousandSeparatorOptions](shapes-11.md#thousandseparatoroptions) | no |  | The options that determine the thousands separator configuration. |

### NumericalDimensionField

- Kind: structure
- The dimension type field with numerical type columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The custom field ID. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that is used in the `NumericalDimensionField`. |
| `HierarchyId` | string | no | length 1..512 | The custom hierarchy ID. |
| `FormatConfiguration` | [NumberFormatConfiguration](shapes-11.md#numberformatconfiguration) | no |  | The format configuration of the field. |

### NumericalMeasureField

- Kind: structure
- The measure type field with numerical type columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The custom field ID. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that is used in the `NumericalMeasureField`. |
| `AggregationFunction` | [NumericalAggregationFunction](shapes-7.md#numericalaggregationfunction) | no |  | The aggregation function of the measure field. |
| `FormatConfiguration` | [NumberFormatConfiguration](shapes-11.md#numberformatconfiguration) | no |  | The format configuration of the field. |

### ParameterControl

- Kind: structure
- The control of a parameter that users can interact with in a dashboard or an analysis.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DateTimePicker` | [ParameterDateTimePickerControl](shapes-11.md#parameterdatetimepickercontrol) | no |  | A control from a date parameter that specifies date and time. |
| `List` | [ParameterListControl](shapes-11.md#parameterlistcontrol) | no |  | A control to display a list with buttons or boxes that are used to select either a single value or multiple values. |
| `Dropdown` | [ParameterDropDownControl](shapes-11.md#parameterdropdowncontrol) | no |  | A control to display a dropdown list with buttons that are used to select a single value. |
| `TextField` | [ParameterTextFieldControl](shapes-11.md#parametertextfieldcontrol) | no |  | A control to display a text box that is used to enter a single entry. |
| `TextArea` | [ParameterTextAreaControl](shapes-11.md#parametertextareacontrol) | no |  | A control to display a text box that is used to enter multiple entries. |
| `Slider` | [ParameterSliderControl](shapes-11.md#parameterslidercontrol) | no |  | A control to display a horizontal toggle bar. This is used to change a value by sliding the toggle. |

### ParameterDateTimePickerControl

- Kind: structure
- A control from a date parameter that specifies date and time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `ParameterDateTimePickerControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `ParameterDateTimePickerControl`. |
| `SourceParameterName` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the `ParameterDateTimePickerControl`. |
| `DisplayOptions` | [DateTimePickerControlDisplayOptions](shapes-10.md#datetimepickercontroldisplayoptions) | no |  | The display options of a control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### ParameterDropDownControl

- Kind: structure
- A control to display a dropdown list with buttons that are used to select a single value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `ParameterDropDownControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `ParameterDropDownControl`. |
| `SourceParameterName` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The source parameter name of the `ParameterDropDownControl`. |
| `DisplayOptions` | [DropDownControlDisplayOptions](shapes-10.md#dropdowncontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlListType](shapes-7.md#sheetcontrollisttype) | no |  | The type parameter name of the `ParameterDropDownControl`. |
| `SelectableValues` | [ParameterSelectableValues](shapes-5.md#parameterselectablevalues) | no |  | A list of selectable values that are used in a control. |
| `CascadingControlConfiguration` | [CascadingControlConfiguration](shapes-2.md#cascadingcontrolconfiguration) | no |  | The values that are displayed in a control can be configured to only show values that are valid based on what's selected in other controls. |
| `CommitMode` | [CommitMode](shapes-2.md#commitmode) | no |  | The visibility configuration of the Apply button on a `ParameterDropDownControl`. |
| `ControlSortConfigurations` | list<[ControlSortConfiguration](shapes-7.md#controlsortconfiguration)> | no | length 0..1 | The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### ParameterListControl

- Kind: structure
- A control to display a list with buttons or boxes that are used to select either a single value or multiple values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `ParameterListControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `ParameterListControl`. |
| `SourceParameterName` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The source parameter name of the `ParameterListControl`. |
| `DisplayOptions` | [ListControlDisplayOptions](shapes-10.md#listcontroldisplayoptions) | no |  | The display options of a control. |
| `Type` | [SheetControlListType](shapes-7.md#sheetcontrollisttype) | no |  | The type of `ParameterListControl`. |
| `SelectableValues` | [ParameterSelectableValues](shapes-5.md#parameterselectablevalues) | no |  | A list of selectable values that are used in a control. |
| `CascadingControlConfiguration` | [CascadingControlConfiguration](shapes-2.md#cascadingcontrolconfiguration) | no |  | The values that are displayed in a control can be configured to only show values that are valid based on what's selected in other controls. |
| `ControlSortConfigurations` | list<[ControlSortConfiguration](shapes-7.md#controlsortconfiguration)> | no | length 0..1 | The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### ParameterSliderControl

- Kind: structure
- A control to display a horizontal toggle bar. This is used to change a value by sliding the toggle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `ParameterSliderControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `ParameterSliderControl`. |
| `SourceParameterName` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The source parameter name of the `ParameterSliderControl`. |
| `DisplayOptions` | [SliderControlDisplayOptions](shapes-11.md#slidercontroldisplayoptions) | no |  | The display options of a control. |
| `MaximumValue` | double | yes | model default `0` | The larger value that is displayed at the right of the slider. |
| `MinimumValue` | double | yes | model default `0` | The smaller value that is displayed at the left of the slider. |
| `StepSize` | double | yes | model default `0` | The number of increments that the slider bar is divided into. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### ParameterTextAreaControl

- Kind: structure
- A control to display a text box that is used to enter multiple entries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `ParameterTextAreaControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `ParameterTextAreaControl`. |
| `SourceParameterName` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The source parameter name of the `ParameterTextAreaControl`. |
| `Delimiter` | string | no | length 1..2048 | The delimiter that is used to separate the lines in text. |
| `DisplayOptions` | [TextAreaControlDisplayOptions](shapes-11.md#textareacontroldisplayoptions) | no |  | The display options of a control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### ParameterTextFieldControl

- Kind: structure
- A control to display a text box that is used to enter a single entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `ParameterTextFieldControl`. |
| `Title` | string | no | length 0..2048; model default `""` | The title of the `ParameterTextFieldControl`. |
| `SourceParameterName` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The source parameter name of the `ParameterTextFieldControl`. |
| `DisplayOptions` | [TextFieldControlDisplayOptions](shapes-11.md#textfieldcontroldisplayoptions) | no |  | The display options of a control. |
| `ControlTitleFormatText` | [ControlTitleFormatText](shapes-2.md#controltitleformattext) | no |  | The title text format configuration for the control. |

### PercentageDisplayFormatConfiguration

- Kind: structure
- The options that determine the percentage display format configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no | length 1..128; sensitive | Determines the prefix value of the percentage format. |
| `Suffix` | string | no | length 1..128; sensitive | Determines the suffix value of the percentage format. |
| `SeparatorConfiguration` | [NumericSeparatorConfiguration](shapes-11.md#numericseparatorconfiguration) | no |  | The options that determine the numeric separator configuration. |
| `DecimalPlacesConfiguration` | [DecimalPlacesConfiguration](shapes-3.md#decimalplacesconfiguration) | no |  | The option that determines the decimal places configuration. |
| `NegativeValueConfiguration` | [NegativeValueConfiguration](shapes-5.md#negativevalueconfiguration) | no |  | The options that determine the negative value configuration. |
| `NullValueFormatConfiguration` | [NullValueFormatConfiguration](shapes-5.md#nullvalueformatconfiguration) | no |  | The options that determine the null value format configuration. |

### PeriodOverPeriodComputation

- Kind: structure
- The period over period computation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID for a computation. |
| `Name` | string | no |  | The name of a computation. |
| `Time` | [DimensionField](shapes-11.md#dimensionfield) | no |  | The time field that is used in a computation. |
| `Value` | [MeasureField](shapes-11.md#measurefield) | no |  | The value field that is used in a computation. |

### PeriodToDateComputation

- Kind: structure
- The period to date computation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID for a computation. |
| `Name` | string | no |  | The name of a computation. |
| `Time` | [DimensionField](shapes-11.md#dimensionfield) | no |  | The time field that is used in a computation. |
| `Value` | [MeasureField](shapes-11.md#measurefield) | no |  | The value field that is used in a computation. |
| `PeriodTimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The time granularity setup of period to date computation. Choose from the following options:<br>- YEAR: Year to date.<br>- MONTH: Month to date. |

### PieChartAggregatedFieldWells

- Kind: structure
- The field well configuration of a pie chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The category (group/color) field wells of a pie chart. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The value field wells of a pie chart. Values are aggregated based on categories. |
| `SmallMultiples` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The small multiples field well of a pie chart. |

### PieChartFieldWells

- Kind: structure
- The field well configuration of a pie chart.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PieChartAggregatedFieldWells` | [PieChartAggregatedFieldWells](shapes-11.md#piechartaggregatedfieldwells) | no |  | The field well configuration of a pie chart. |

### PivotTableAggregatedFieldWells

- Kind: structure
- The aggregated field well for the pivot table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rows` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..40 | The rows field well for a pivot table. Values are grouped by rows fields. |
| `Columns` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..40 | The columns field well for a pivot table. Values are grouped by columns fields. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..40 | The values field well for a pivot table. Values are aggregated based on rows and columns fields. |

### PivotTableFieldWells

- Kind: structure
- The field wells for a pivot table visual.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PivotTableAggregatedFieldWells` | [PivotTableAggregatedFieldWells](shapes-11.md#pivottableaggregatedfieldwells) | no |  | The aggregated field well for the pivot table. |

### PivotTableTotalOptions

- Kind: structure
- The total options for a pivot table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RowSubtotalOptions` | [SubtotalOptions](shapes-11.md#subtotaloptions) | no |  | The row subtotal options. |
| `ColumnSubtotalOptions` | [SubtotalOptions](shapes-11.md#subtotaloptions) | no |  | The column subtotal options. |
| `RowTotalOptions` | [PivotTotalOptions](shapes-11.md#pivottotaloptions) | no |  | The row total options. |
| `ColumnTotalOptions` | [PivotTotalOptions](shapes-11.md#pivottotaloptions) | no |  | The column total options. |

### PivotTotalOptions

- Kind: structure
- The optional configuration of totals cells in a `PivotTableVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalsVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility configuration for the total cells. |
| `Placement` | [TableTotalsPlacement](shapes-8.md#tabletotalsplacement) | no |  | The placement (start, end) for the total cells. |
| `ScrollStatus` | [TableTotalsScrollStatus](shapes-8.md#tabletotalsscrollstatus) | no |  | The scroll status (pinned, scrolled) for the total cells. |
| `CustomLabel` | string | no |  | The custom label string for the total cells. |
| `TotalCellStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The cell styling options for the total cells. |
| `ValueCellStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The cell styling options for the totals of value cells. |
| `MetricHeaderCellStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The cell styling options for the total of header cells. |
| `TotalAggregationOptions` | list<[TotalAggregationOption](shapes-9.md#totalaggregationoption)> | no | length 0..200 | The total aggregation options for each value field. |

### RadarChartAggregatedFieldWells

- Kind: structure
- The aggregated field well configuration of a `RadarChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The aggregated field well categories of a radar chart. |
| `Color` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The color that are assigned to the aggregated field wells of a radar chart. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..20 | The values that are assigned to the aggregated field wells of a radar chart. |

### RadarChartFieldWells

- Kind: structure
- The field wells of a radar chart visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RadarChartAggregatedFieldWells` | [RadarChartAggregatedFieldWells](shapes-11.md#radarchartaggregatedfieldwells) | no |  | The aggregated field wells of a radar chart visual. |

### ReferenceLineLabelConfiguration

- Kind: structure
- The label configuration of a reference line.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValueLabelConfiguration` | [ReferenceLineValueLabelConfiguration](shapes-11.md#referencelinevaluelabelconfiguration) | no |  | The value label configuration of the label in a reference line. |
| `CustomLabelConfiguration` | [ReferenceLineCustomLabelConfiguration](shapes-6.md#referencelinecustomlabelconfiguration) | no |  | The custom label configuration of the label in a reference line. |
| `FontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  | The font configuration of the label in a reference line. |
| `FontColor` | string | no | pattern `^#[A-F0-9]{6}$` | The font color configuration of the label in a reference line. |
| `HorizontalPosition` | [ReferenceLineLabelHorizontalPosition](shapes-6.md#referencelinelabelhorizontalposition) | no |  | The horizontal position configuration of the label in a reference line. Choose one of the following options:<br>- `LEFT`<br>- `CENTER`<br>- `RIGHT` |
| `VerticalPosition` | [ReferenceLineLabelVerticalPosition](shapes-6.md#referencelinelabelverticalposition) | no |  | The vertical position configuration of the label in a reference line. Choose one of the following options:<br>- `ABOVE`<br>- `BELOW` |

### ReferenceLineValueLabelConfiguration

- Kind: structure
- The value label configuration of the label in a reference line.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RelativePosition` | [ReferenceLineValueLabelRelativePosition](shapes-6.md#referencelinevaluelabelrelativeposition) | no |  | The relative position of the value label. Choose one of the following options:<br>- `BEFORE_CUSTOM_LABEL`<br>- `AFTER_CUSTOM_LABEL` |
| `FormatConfiguration` | [NumericFormatConfiguration](shapes-11.md#numericformatconfiguration) | no |  | The format configuration of the value label. |

### RelativeDateTimeControlDisplayOptions

- Kind: structure
- The display options of a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TitleOptions` | [LabelOptions](shapes-10.md#labeloptions) | no |  | The options to configure the title visibility, name, and font size. |
| `DateTimeFormat` | string | no | length 1..128 | Customize how dates are formatted in controls. |
| `InfoIconLabelOptions` | [SheetControlInfoIconLabelOptions](shapes-10.md#sheetcontrolinfoiconlabeloptions) | no |  | The configuration of info icon label options. |

### SankeyDiagramAggregatedFieldWells

- Kind: structure
- The field well configuration of a sankey diagram.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The source field wells of a sankey diagram. |
| `Destination` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The destination field wells of a sankey diagram. |
| `Weight` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The weight field wells of a sankey diagram. |

### SankeyDiagramFieldWells

- Kind: structure
- The field well configuration of a sankey diagram.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SankeyDiagramAggregatedFieldWells` | [SankeyDiagramAggregatedFieldWells](shapes-11.md#sankeydiagramaggregatedfieldwells) | no |  | The field well configuration of a sankey diagram. |

### ScatterPlotCategoricallyAggregatedFieldWells

- Kind: structure
- The aggregated field well of a scatter plot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `XAxis` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The x-axis field well of a scatter plot.<br>The x-axis is aggregated by category. |
| `YAxis` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The y-axis field well of a scatter plot.<br>The y-axis is aggregated by category. |
| `Category` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The category field well of a scatter plot. |
| `Size` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The size field well of a scatter plot. |
| `Label` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The label field well of a scatter plot. |

### ScatterPlotFieldWells

- Kind: structure
- The field well configuration of a scatter plot.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScatterPlotCategoricallyAggregatedFieldWells` | [ScatterPlotCategoricallyAggregatedFieldWells](shapes-11.md#scatterplotcategoricallyaggregatedfieldwells) | no |  | The aggregated field wells of a scatter plot. The x and y-axes of scatter plots with aggregated field wells are aggregated by category, label, or both. |
| `ScatterPlotUnaggregatedFieldWells` | [ScatterPlotUnaggregatedFieldWells](shapes-11.md#scatterplotunaggregatedfieldwells) | no |  | The unaggregated field wells of a scatter plot. The x and y-axes of these scatter plots are unaggregated. |

### ScatterPlotUnaggregatedFieldWells

- Kind: structure
- The unaggregated field wells of a scatter plot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `XAxis` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The x-axis field well of a scatter plot.<br>The x-axis is a dimension field and cannot be aggregated. |
| `YAxis` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The y-axis field well of a scatter plot.<br>The y-axis is a dimension field and cannot be aggregated. |
| `Size` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The size field well of a scatter plot. |
| `Category` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The category field well of a scatter plot. |
| `Label` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The label field well of a scatter plot. |

### SectionBasedLayoutConfiguration

- Kind: structure
- The configuration for a section-based layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeaderSections` | list<[HeaderFooterSectionConfiguration](shapes-11.md#headerfootersectionconfiguration)> | yes | length 0..1 | A list of header section configurations. |
| `BodySections` | list<[BodySectionConfiguration](shapes-11.md#bodysectionconfiguration)> | yes | length 0..28 | A list of body section configurations. |
| `FooterSections` | list<[HeaderFooterSectionConfiguration](shapes-11.md#headerfootersectionconfiguration)> | yes | length 0..1 | A list of footer section configurations. |
| `CanvasSizeOptions` | [SectionBasedLayoutCanvasSizeOptions](shapes-8.md#sectionbasedlayoutcanvassizeoptions) | yes |  | The options for the canvas of a section-based layout. |

### SectionLayoutConfiguration

- Kind: structure
- The layout configuration of a section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FreeFormLayout` | [FreeFormSectionLayoutConfiguration](shapes-11.md#freeformsectionlayoutconfiguration) | yes |  | The free-form layout configuration of a section. |

### SheetControlLayout

- Kind: structure
- A grid layout to define the placement of sheet control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Configuration` | [SheetControlLayoutConfiguration](shapes-11.md#sheetcontrollayoutconfiguration) | yes |  | The configuration that determines the elements and canvas size options of sheet control. |

### SheetControlLayoutConfiguration

- Kind: structure
- The configuration that determines the elements and canvas size options of sheet control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GridLayout` | [GridLayoutConfiguration](shapes-10.md#gridlayoutconfiguration) | no |  | The configuration that determines the elements and canvas size options of sheet control. |

### SheetElementConfigurationOverrides

- Kind: structure
- The override configuration of the rendering rules of a sheet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not the overrides are visible. Choose one of the following options:<br>- `VISIBLE`<br>- `HIDDEN` |

### SheetElementRenderingRule

- Kind: structure
- The rendering rules of a sheet that uses a free-form layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..4096; sensitive | The expression of the rendering rules of a sheet. |
| `ConfigurationOverrides` | [SheetElementConfigurationOverrides](shapes-11.md#sheetelementconfigurationoverrides) | yes |  | The override configuration of the rendering rules of a sheet. |

### SheetImageTooltipConfiguration

- Kind: structure
- The tooltip configuration for a sheet image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TooltipText` | [SheetImageTooltipText](shapes-7.md#sheetimagetooltiptext) | no |  | The text that appears in the tooltip. |
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the tooltip. |

### SliderControlDisplayOptions

- Kind: structure
- The display options of a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TitleOptions` | [LabelOptions](shapes-10.md#labeloptions) | no |  | The options to configure the title visibility, name, and font size. |
| `InfoIconLabelOptions` | [SheetControlInfoIconLabelOptions](shapes-10.md#sheetcontrolinfoiconlabeloptions) | no |  | The configuration of info icon label options. |

### SmallMultiplesOptions

- Kind: structure
- Options that determine the layout and display options of a chart's small multiples.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxVisibleRows` | long | no | range 1..10 | Sets the maximum number of visible rows to display in the grid of small multiples panels.<br>The default value is `Auto`, which automatically adjusts the rows in the grid to fit the overall layout and size of the given chart. |
| `MaxVisibleColumns` | long | no | range 1..10 | Sets the maximum number of visible columns to display in the grid of small multiples panels.<br>The default is `Auto`, which automatically adjusts the columns in the grid to fit the overall layout and size of the given chart. |
| `PanelConfiguration` | [PanelConfiguration](shapes-10.md#panelconfiguration) | no |  | Configures the display options for each small multiples panel. |
| `XAxis` | [SmallMultiplesAxisProperties](shapes-7.md#smallmultiplesaxisproperties) | no |  | The properties of a small multiples X axis. |
| `YAxis` | [SmallMultiplesAxisProperties](shapes-7.md#smallmultiplesaxisproperties) | no |  | The properties of a small multiples Y axis. |

### SparklinesOptions

- Kind: structure
- The options for sparklines in a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field ID of the value column that the sparkline is applied to. |
| `XAxisField` | [DimensionField](shapes-11.md#dimensionfield) | yes |  |  |
| `YAxisBehavior` | [SparklineAxisBehavior](shapes-8.md#sparklineaxisbehavior) | no |  | Determines whether the Y axis is shared across all sparklines or independent for each sparkline. |
| `VisualType` | [SparklineVisualType](shapes-8.md#sparklinevisualtype) | no |  | The type of the sparkline. Valid values are `LINE` and `AREA_LINE`. |
| `LineColor` | string | no | pattern `^#[A-F0-9]{6}$` | The color of the sparkline line. |
| `LineInterpolation` | [LineInterpolation](shapes-5.md#lineinterpolation) | no |  | The interpolation style for the sparkline line. |
| `AllPointsMarker` | [LineChartMarkerStyleSettings](shapes-10.md#linechartmarkerstylesettings) | no |  |  |
| `MaxValueMarker` | [LineChartMarkerStyleSettings](shapes-10.md#linechartmarkerstylesettings) | no |  |  |
| `MinValueMarker` | [LineChartMarkerStyleSettings](shapes-10.md#linechartmarkerstylesettings) | no |  |  |

### StringFormatConfiguration

- Kind: structure
- Formatting configuration for string fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NullValueFormatConfiguration` | [NullValueFormatConfiguration](shapes-5.md#nullvalueformatconfiguration) | no |  | The options that determine the null value format configuration. |
| `NumericFormatConfiguration` | [NumericFormatConfiguration](shapes-11.md#numericformatconfiguration) | no |  | The formatting configuration for numeric strings. |

### SubtotalOptions

- Kind: structure
- The subtotal options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalsVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility configuration for the subtotal cells. |
| `CustomLabel` | string | no |  | The custom label string for the subtotal cells. |
| `FieldLevel` | [PivotTableSubtotalLevel](shapes-6.md#pivottablesubtotallevel) | no |  | The field level (all, custom, last) for the subtotal cells. |
| `FieldLevelOptions` | list<[PivotTableFieldSubtotalOptions](shapes-6.md#pivottablefieldsubtotaloptions)> | no | length 0..100 | The optional configuration of subtotal cells. |
| `TotalCellStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The cell styling options for the subtotal cells. |
| `ValueCellStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The cell styling options for the subtotals of value cells. |
| `MetricHeaderCellStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The cell styling options for the subtotals of header cells. |
| `StyleTargets` | list<[TableStyleTarget](shapes-8.md#tablestyletarget)> | no | length 0..3 | The style targets options for subtotals. |

### TableAggregatedFieldWells

- Kind: structure
- The aggregated field well for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupBy` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The group by field well for a pivot table. Values are grouped by group by fields. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The values field well for a pivot table. Values are aggregated based on group by fields. |

### TableCellStyle

- Kind: structure
- The table cell style for a cell in pivot table or table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the table cells. |
| `FontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  | The font configuration of the table cells. |
| `TextWrap` | [TextWrap](shapes-8.md#textwrap) | no |  | The text wrap (none, wrap) for the table cells. |
| `HorizontalTextAlignment` | [HorizontalTextAlignment](shapes-4.md#horizontaltextalignment) | no |  | The horizontal text alignment (left, center, right, auto) for the table cells. |
| `VerticalTextAlignment` | [VerticalTextAlignment](shapes-10.md#verticaltextalignment) | no |  | The vertical text alignment (top, middle, bottom) for the table cells. |
| `BackgroundColor` | string | no | pattern `^#[A-F0-9]{6}$` | The background color for the table cells. |
| `Height` | integer | no | range 8..500 | The height color for the table cells. |
| `Border` | [GlobalTableBorderOptions](shapes-8.md#globaltableborderoptions) | no |  | The borders for the table cells. |

### TableFieldOption

- Kind: structure
- The options for a table field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field ID for a table field. |
| `Width` | string | no |  | The width for a table field. |
| `CustomLabel` | string | no | length 1..2048 | The custom label for a table field. |
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of a table field. |
| `URLStyling` | [TableFieldURLConfiguration](shapes-9.md#tablefieldurlconfiguration) | no |  | The URL configuration for a table field. |

### TableFieldOptions

- Kind: structure
- The field options of a table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectedFieldOptions` | list<[TableFieldOption](shapes-11.md#tablefieldoption)> | no | length 0..201 | The field options to be configured to a table. |
| `Order` | list<string> | no | length 0..200 | The order of the field IDs that are configured as field options for a table visual. |
| `PinnedFieldOptions` | [TablePinnedFieldOptions](shapes-8.md#tablepinnedfieldoptions) | no |  | The settings for the pinned columns of a table visual. |
| `TransposedTableOptions` | list<[TransposedTableOption](shapes-9.md#transposedtableoption)> | no | length 0..10001 | The `TableOptions` of a transposed table. |

### TableInlineVisualization

- Kind: structure
- The inline visualization of a specific type to display within a chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataBars` | [DataBarsOptions](shapes-3.md#databarsoptions) | no |  | The configuration of the inline visualization of the data bars within a chart. |
| `Sparklines` | [SparklinesOptions](shapes-11.md#sparklinesoptions) | no |  | The configuration of the inline visualization of the sparklines within a chart. |

### TablePaginatedReportOptions

- Kind: structure
- The paginated report options for a table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerticalOverflowVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of printing table overflow across pages. |
| `OverflowColumnHeaderVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of repeating header rows on each page. |

### TextAreaControlDisplayOptions

- Kind: structure
- The display options of a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TitleOptions` | [LabelOptions](shapes-10.md#labeloptions) | no |  | The options to configure the title visibility, name, and font size. |
| `PlaceholderOptions` | [TextControlPlaceholderOptions](shapes-11.md#textcontrolplaceholderoptions) | no |  | The configuration of the placeholder options in a text area control. |
| `InfoIconLabelOptions` | [SheetControlInfoIconLabelOptions](shapes-10.md#sheetcontrolinfoiconlabeloptions) | no |  | The configuration of info icon label options. |

### TextControlPlaceholderOptions

- Kind: structure
- The configuration of the placeholder options in a text control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility configuration of the placeholder options in a text control. |

### TextFieldControlDisplayOptions

- Kind: structure
- The display options of a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TitleOptions` | [LabelOptions](shapes-10.md#labeloptions) | no |  | The options to configure the title visibility, name, and font size. |
| `PlaceholderOptions` | [TextControlPlaceholderOptions](shapes-11.md#textcontrolplaceholderoptions) | no |  | The configuration of the placeholder options in a text field control. |
| `InfoIconLabelOptions` | [SheetControlInfoIconLabelOptions](shapes-10.md#sheetcontrolinfoiconlabeloptions) | no |  | The configuration of info icon label options. |

### ThousandSeparatorOptions

- Kind: structure
- The options that determine the thousands separator configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Symbol` | [NumericSeparatorSymbol](shapes-5.md#numericseparatorsymbol) | no |  | Determines the thousands separator symbol. |
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of the thousands separator. |
| `GroupingStyle` | [DigitGroupingStyle](shapes-3.md#digitgroupingstyle) | no |  | Determines the way numbers are styled to accommodate different readability standards. The `DEFAULT` value uses the standard international grouping system and groups numbers by the thousands. The `LAKHS` value uses the Indian numbering system and groups numbers by lakhs and crores. |

### TimeEqualityFilter

- Kind: structure
- A `TimeEqualityFilter` filters values that are equal to a given value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | An identifier that uniquely identifies a filter within a dashboard, analysis, or template. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `Value` | timestamp | no |  | The value of a `TimeEquality` filter.<br>This field is mutually exclusive to `RollingDate` and `ParameterName`. |
| `ParameterName` | string | no | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The parameter whose value should be used for the filter value.<br>This field is mutually exclusive to `Value` and `RollingDate`. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The level of time precision that is used to aggregate `DateTime` values. |
| `RollingDate` | [RollingDateConfiguration](shapes-6.md#rollingdateconfiguration) | no |  | The rolling date input for the `TimeEquality` filter.<br>This field is mutually exclusive to `Value` and `ParameterName`. |
| `DefaultFilterControlConfiguration` | [DefaultFilterControlConfiguration](shapes-11.md#defaultfiltercontrolconfiguration) | no |  | The default configurations for the associated controls. This applies only for filters that are scoped to multiple sheets. |

### TooltipItem

- Kind: structure
- The tooltip.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldTooltipItem` | [FieldTooltipItem](shapes-10.md#fieldtooltipitem) | no |  | The tooltip item for the fields. |
| `ColumnTooltipItem` | [ColumnTooltipItem](shapes-10.md#columntooltipitem) | no |  | The tooltip item for the columns that are not part of a field well. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
