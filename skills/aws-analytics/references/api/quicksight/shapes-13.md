---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 13/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L1027-L1040 (shape `AdHocFilteringOption`, lines 1027-1040 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#AdHocFilteringOption": {
      "type": "structure",
      "members": {
        "AvailabilityStatus": {
          "target": "com.amazonaws.quicksight#DashboardBehavior",
          "traits": {
            "smithy.api#documentation": "<p>Availability status.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>An ad hoc (one-time) filtering option.</p>"
      }
    },
```

## Options / Props

### AdHocFilteringOption

- Kind: structure
- An ad hoc (one-time) filtering option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | Availability status. |

### Agent

- Kind: structure
- An agent resource in Amazon QuickSight that provides AI-powered conversational experiences.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Spaces` | list<string> | no | length 0..10 | The Amazon Resource Names (ARNs) of the spaces attached to the agent. |
| `ActionConnectors` | list<string> | no | length 0..10 | The Amazon Resource Names (ARNs) of the action connectors attached to the agent. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A description of the agent. |
| `IconId` | string | no | length 1..200 | The icon identifier for the agent. |
| `Name` | string | yes | length 1..50; pattern `^(?!\s*$).+$` | The name of the agent. |
| `StarterPrompts` | list<string> | no | length 0..3; sensitive | A list of starter prompts that are displayed to users when they begin interacting with the agent. |
| `WelcomeMessage` | string | no | length 0..300; sensitive | The welcome message that is displayed when a user starts a conversation with the agent. |
| `Arn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the agent. |
| `AgentId` | string | yes | length 1..256; pattern `^[0-9a-zA-Z-_.+]+$` | The unique identifier for the agent. |
| `AgentLifecycle` | [AgentLifecycle](shapes-1.md#agentlifecycle) | yes |  | The lifecycle state of the agent. Valid values are `PREVIEW` and `PUBLISHED`. |
| `AgentStatus` | [AgentStatus](shapes-1.md#agentstatus) | yes |  | The status of the agent. |
| `CreatedAt` | timestamp | yes |  | The date and time that the agent was created. |
| `Creator` | string | yes |  | The identity of the user who created the agent. |
| `CustomPromptInterface` | [CustomPromptInterface](shapes-2.md#custompromptinterface) | no |  | The custom prompt interface configuration for the agent. |
| `ErrorMessage` | string | no |  | An error message associated with the agent, if applicable. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the agent was last updated. |

### Analysis

- Kind: structure
- Metadata structure for an analysis in Quick Sight

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnalysisId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the analysis. |
| `Name` | string | no | length 1..2048 | The descriptive name of the analysis. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | Status associated with the analysis. |
| `Errors` | list<[AnalysisError](shapes-3.md#analysiserror)> | no | length 1.. | Errors associated with the analysis. |
| `DataSetArns` | list<string> | no | length 0..100 | The ARNs of the datasets of the analysis. |
| `TopicArns` | list<string> | no | length 0..100 | The ARNs of the topics associated with the analysis. |
| `ThemeArn` | string | no |  | The ARN of the theme of the analysis. |
| `CreatedTime` | timestamp | no |  | The time that the analysis was created. |
| `LastUpdatedTime` | timestamp | no |  | The time that the analysis was last updated. |
| `Sheets` | list<[Sheet](shapes-13.md#sheet)> | no | length 0..20 | A list of the associated sheets with the unique identifier and name of each sheet. |

### AnalysisDefinition

- Kind: structure
- The definition of an analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetIdentifierDeclarations` | list<[DataSetIdentifierDeclaration](shapes-3.md#datasetidentifierdeclaration)> | yes | length 0..50 | An array of dataset identifier declarations. This mapping allows the usage of dataset identifiers instead of dataset ARNs throughout analysis sub-structures. |
| `TopicIdentifierDeclarations` | list<[TopicIdentifierDeclaration](shapes-9.md#topicidentifierdeclaration)> | no | length 0..50 | An array of topic identifier declarations. This mapping allows the usage of topic identifiers instead of topic ARNs throughout analysis sub-structures. |
| `Sheets` | list<[SheetDefinition](shapes-13.md#sheetdefinition)> | no | length 0..20 | An array of sheet definitions for an analysis. Each `SheetDefinition` provides detailed information about a sheet within this analysis. |
| `TooltipSheets` | list<[TooltipSheetDefinition](shapes-13.md#tooltipsheetdefinition)> | no | length 0..50 | An array of tooltip sheet definitions for an analysis. Each `TooltipSheetDefinition` provides detailed information about a tooltip sheet within this analysis. |
| `CalculatedFields` | list<[CalculatedField](shapes-2.md#calculatedfield)> | no | length 0..2000 | An array of calculated field definitions for the analysis. |
| `ParameterDeclarations` | list<[ParameterDeclaration](shapes-10.md#parameterdeclaration)> | no | length 0..400 | An array of parameter declarations for an analysis.<br>Parameters are named variables that can transfer a value for use by an action or an object.<br>For more information, see [Parameters in Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/parameters-in-quicksight.html) in the Amazon Quick Suite User Guide. |
| `FilterGroups` | list<[FilterGroup](shapes-13.md#filtergroup)> | no | length 0..2000 | Filter definitions for an analysis.<br>For more information, see [Filtering Data in Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/adding-a-filter.html) in the Amazon Quick Suite User Guide. |
| `ColumnConfigurations` | list<[ColumnConfiguration](shapes-11.md#columnconfiguration)> | no | length 0..2000 | An array of analysis-level column configurations. Column configurations can be used to set default formatting for a column to be used throughout an analysis. |
| `AnalysisDefaults` | [AnalysisDefaults](shapes-8.md#analysisdefaults) | no |  |  |
| `Options` | [AssetOptions](shapes-12.md#assetoptions) | no |  | An array of option definitions for an analysis. |
| `QueryExecutionOptions` | [QueryExecutionOptions](shapes-6.md#queryexecutionoptions) | no |  |  |
| `StaticFiles` | list<[StaticFile](shapes-8.md#staticfile)> | no | length 0..200 | The static files for the definition. |

### BarChartVisual

- Kind: structure
- A bar chart.<br>The `BarChartVisual` structure describes a visual that is a member of the bar chart family. The following charts can be described using this structure:<br>- Horizontal bar chart<br>- Vertical bar chart<br>- Horizontal stacked bar chart<br>- Vertical stacked bar chart<br>- Horizontal stacked 100% bar chart<br>- Vertical stacked 100% bar chart<br>For more information, see [Using bar charts](https://docs.aws.amazon.com/quicksight/latest/user/bar-charts.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [BarChartConfiguration](shapes-12.md#barchartconfiguration) | no |  | The configuration settings of the visual. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### BoxPlotVisual

- Kind: structure
- A box plot.<br>For more information, see [Using box plots](https://docs.aws.amazon.com/quicksight/latest/user/box-plots.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers.. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [BoxPlotChartConfiguration](shapes-12.md#boxplotchartconfiguration) | no |  | The configuration settings of the visual. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### ComboChartConfiguration

- Kind: structure
- The configuration of a `ComboChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [ComboChartFieldWells](shapes-11.md#combochartfieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [ComboChartSortConfiguration](shapes-7.md#combochartsortconfiguration) | no |  | The sort configuration of a `ComboChartVisual`. |
| `BarsArrangement` | [BarsArrangement](shapes-1.md#barsarrangement) | no |  | Determines the bar arrangement in a combo chart. The following are valid values in this structure:<br>- `CLUSTERED`: For clustered bar combo charts.<br>- `STACKED`: For stacked bar combo charts.<br>- `STACKED_PERCENT`: Do not use. If you use this value, the operation returns a validation error. |
| `CategoryAxis` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The category axis of a combo chart. |
| `CategoryLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility, and sort icon visibility) of a combo chart category (group/color) field well. |
| `PrimaryYAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The label display options (grid line, range, scale, and axis step) of a combo chart's primary y-axis (bar) field well. |
| `PrimaryYAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility, and sort icon visibility) of a combo chart's primary y-axis (bar) field well. |
| `SecondaryYAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The label display options (grid line, range, scale, axis step) of a combo chart's secondary y-axis (line) field well. |
| `SecondaryYAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility, and sort icon visibility) of a combo chart's secondary y-axis(line) field well. |
| `SingleAxisOptions` | [SingleAxisOptions](shapes-13.md#singleaxisoptions) | no |  |  |
| `ColorLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility, and sort icon visibility) of a combo chart's color field well. |
| `DefaultSeriesSettings` | [ComboChartDefaultSeriesSettings](shapes-10.md#combochartdefaultseriessettings) | no |  | The options that determine the default presentation of all series in `ComboChartVisual`. |
| `Series` | list<[ComboSeriesItem](shapes-10.md#comboseriesitem)> | no | length 0..2000 | The series item configuration of a `ComboChartVisual`. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend display setup of the visual. |
| `BarDataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The options that determine if visual data labels are displayed.<br>The data label options for a bar in a combo chart. |
| `LineDataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The options that determine if visual data labels are displayed.<br>The data label options for a line in a combo chart. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The legend display setup of the visual. |
| `ReferenceLines` | list<[ReferenceLine](shapes-12.md#referenceline)> | no | length 0..20 | The reference line setup of the visual. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The palette (chart color) display setup of the visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### ComboChartVisual

- Kind: structure
- A combo chart.<br>The `ComboChartVisual` includes stacked bar combo charts and clustered bar combo charts<br>For more information, see [Using combo charts](https://docs.aws.amazon.com/quicksight/latest/user/combo-charts.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [ComboChartConfiguration](shapes-13.md#combochartconfiguration) | no |  | The configuration settings of the visual. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### ContextMenuOption

- Kind: structure
- The context menu options for a visual's interactions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The availability status of the context menu options. If the value of this property is set to `ENABLED`, dashboard readers can interact with the context menu. |

### CustomContentVisual

- Kind: structure
- A visual that contains custom content.<br>For more information, see [Using custom visual content](https://docs.aws.amazon.com/quicksight/latest/user/custom-visual-content.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [CustomContentConfiguration](shapes-12.md#customcontentconfiguration) | no |  | The configuration of a `CustomContentVisual`. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `DataSetIdentifier` | string | no | length 0..2048; model default `""` | The dataset that is used to create the custom content visual. You can't create a visual without a dataset or a topic. |
| `TopicIdentifier` | string | no | length 1..2048 | The topic that is used in the custom content visual. You can't create a visual without a dataset or a topic. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### CustomPromptInput

- Kind: union
- The custom prompt input for an agent. This is a union type that can be either an existing prompt profile or new prompt parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExistingPrompt` | [CustomPromptProfile](shapes-13.md#custompromptprofile) | no |  | An existing custom prompt profile to use for the agent. |
| `NewPrompt` | [CustomPromptInputParameters](shapes-2.md#custompromptinputparameters) | no |  | New custom prompt parameters to configure for the agent. |

### CustomPromptProfile

- Kind: structure
- A reference to an existing custom prompt profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelProfileId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the model profile. |
| `SubscriptionId` | string | yes | length 32..32; pattern `^[a-z0-9]+$` | The subscription identifier. |
| `QbsAwsAccountId` | string | yes | length 15..15; pattern `^QBS[0-9]{12}$` | The Amazon Web Services account ID for the Q Business service. |

### CustomValuesConfiguration

- Kind: structure
- The configuration of custom values for the destination parameter in `DestinationParameterValueConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeNullValue` | boolean | no |  | Includes the null value in custom action parameter values. |
| `CustomValues` | [CustomParameterValues](shapes-2.md#customparametervalues) | yes |  |  |

### CustomerManagedKeyUnavailableException

- Kind: structure (error, client, HTTP 400)
- The customer managed key that is registered to your Amazon Quick Sight account is unavailable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this operation. |

### Dashboard

- Kind: structure
- Dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | no | length 1..512; pattern `^[\w\-]+$` | Dashboard ID. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `Name` | string | no | length 1..2048 | A display name for the dashboard. |
| `Version` | [DashboardVersion](shapes-13.md#dashboardversion) | no |  | Version. |
| `CreatedTime` | timestamp | no |  | The time that this dashboard was created. |
| `LastPublishedTime` | timestamp | no |  | The last time that this dashboard was published. |
| `LastUpdatedTime` | timestamp | no |  | The last time that this dashboard was updated. |
| `LinkEntities` | list<string> | no | length 0..5 | A list of analysis Amazon Resource Names (ARNs) to be linked to the dashboard. |

### DashboardBehavior

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DashboardCustomizationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DashboardVersion

- Kind: structure
- Dashboard version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedTime` | timestamp | no |  | The time that this dashboard version was created. |
| `Errors` | list<[DashboardError](shapes-3.md#dashboarderror)> | no | length 1.. | Errors associated with this dashboard version. |
| `VersionNumber` | long | no | range 1.. | Version number for this version of the dashboard. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | The HTTP status of the request. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `SourceEntityArn` | string | no |  | Source entity ARN. |
| `DataSetArns` | list<string> | no | length 0..100 | The Amazon Resource Names (ARNs) for the datasets that are associated with this version of the dashboard. |
| `TopicArns` | list<string> | no | length 0..100 | The Amazon Resource Names (ARNs) for the topics that are associated with this version of the dashboard. |
| `Description` | string | no | length 1..512 | Description. |
| `ThemeArn` | string | no |  | The ARN of the theme associated with a version of the dashboard. |
| `Sheets` | list<[Sheet](shapes-13.md#sheet)> | no | length 0..20 | A list of the associated sheets with the unique identifier and name of each sheet. |

### DashboardVersionDefinition

- Kind: structure
- The contents of a dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetIdentifierDeclarations` | list<[DataSetIdentifierDeclaration](shapes-3.md#datasetidentifierdeclaration)> | yes | length 0..50 | An array of dataset identifier declarations. With this mapping,you can use dataset identifiers instead of dataset Amazon Resource Names (ARNs) throughout the dashboard's sub-structures. |
| `TopicIdentifierDeclarations` | list<[TopicIdentifierDeclaration](shapes-9.md#topicidentifierdeclaration)> | no | length 0..50 | An array of topic identifier declarations. With this mapping, you can use topic identifiers instead of topic Amazon Resource Names (ARNs) throughout the dashboard's sub-structures. |
| `Sheets` | list<[SheetDefinition](shapes-13.md#sheetdefinition)> | no | length 0..20 | An array of sheet definitions for a dashboard. |
| `TooltipSheets` | list<[TooltipSheetDefinition](shapes-13.md#tooltipsheetdefinition)> | no | length 0..50 | An array of tooltip sheet definitions for a dashboard. |
| `CalculatedFields` | list<[CalculatedField](shapes-2.md#calculatedfield)> | no | length 0..2000 | An array of calculated field definitions for the dashboard. |
| `ParameterDeclarations` | list<[ParameterDeclaration](shapes-10.md#parameterdeclaration)> | no | length 0..400 | The parameter declarations for a dashboard. Parameters are named variables that can transfer a value for use by an action or an object.<br>For more information, see [Parameters in Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/parameters-in-quicksight.html) in the Amazon Quick Suite User Guide. |
| `FilterGroups` | list<[FilterGroup](shapes-13.md#filtergroup)> | no | length 0..2000 | The filter definitions for a dashboard.<br>For more information, see [Filtering Data in Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/adding-a-filter.html) in the Amazon Quick Suite User Guide. |
| `ColumnConfigurations` | list<[ColumnConfiguration](shapes-11.md#columnconfiguration)> | no | length 0..2000 | An array of dashboard-level column configurations. Column configurations are used to set the default formatting for a column that is used throughout a dashboard. |
| `AnalysisDefaults` | [AnalysisDefaults](shapes-8.md#analysisdefaults) | no |  |  |
| `Options` | [AssetOptions](shapes-12.md#assetoptions) | no |  | An array of option definitions for a dashboard. |
| `StaticFiles` | list<[StaticFile](shapes-8.md#staticfile)> | no | length 0..200 | The static files for the definition. |

### EmptyVisual

- Kind: structure
- An empty visual.<br>Empty visuals are used in layouts but have not been configured to show any data. A new visual created in the Quick Sight console is considered an `EmptyVisual` until a visual type is selected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `DataSetIdentifier` | string | no | length 0..2048; model default `""` | The data set that is used in the empty visual. Every visual requires a dataset or a topic to render. |
| `TopicIdentifier` | string | no | length 1..2048 | The topic that is used in the empty visual. Every visual requires a dataset or a topic to render. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |

### FilledMapVisual

- Kind: structure
- A filled map.<br>For more information, see [Creating filled maps](https://docs.aws.amazon.com/quicksight/latest/user/filled-maps.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers.. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [FilledMapConfiguration](shapes-12.md#filledmapconfiguration) | no |  | The configuration settings of the visual. |
| `ConditionalFormatting` | [FilledMapConditionalFormatting](shapes-7.md#filledmapconditionalformatting) | no |  | The conditional formatting of a `FilledMapVisual`. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |
| `GeocodingPreferences` | list<[GeocodePreference](shapes-4.md#geocodepreference)> | no | length 0..200 | The geocoding prefences for filled map visual. |

### Filter

- Kind: structure
- With a `Filter`, you can remove portions of data from a particular visual or view.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoryFilter` | [CategoryFilter](shapes-11.md#categoryfilter) | no |  | A `CategoryFilter` filters text values.<br>For more information, see [Adding text filters](https://docs.aws.amazon.com/quicksight/latest/user/add-a-text-filter-data-prep.html) in the Amazon Quick Suite User Guide. |
| `NumericRangeFilter` | [NumericRangeFilter](shapes-11.md#numericrangefilter) | no |  | A `NumericRangeFilter` filters numeric values that are either inside or outside a given numeric range. |
| `NumericEqualityFilter` | [NumericEqualityFilter](shapes-11.md#numericequalityfilter) | no |  | A `NumericEqualityFilter` filters numeric values that equal or do not equal a given numeric value. |
| `TimeEqualityFilter` | [TimeEqualityFilter](shapes-11.md#timeequalityfilter) | no |  | A `TimeEqualityFilter` filters date-time values that equal or do not equal a given date/time value. |
| `TimeRangeFilter` | [TimeRangeFilter](shapes-13.md#timerangefilter) | no |  | A `TimeRangeFilter` filters date-time values that are either inside or outside a given date/time range. |
| `RelativeDatesFilter` | [RelativeDatesFilter](shapes-12.md#relativedatesfilter) | no |  | A `RelativeDatesFilter` filters date values that are relative to a given date. |
| `TopBottomFilter` | [TopBottomFilter](shapes-12.md#topbottomfilter) | no |  | A `TopBottomFilter` filters data to the top or bottom values for a given column. |
| `NestedFilter` | [NestedFilter](shapes-11.md#nestedfilter) | no |  | A `NestedFilter` filters data with a subset of data that is defined by the nested inner filter. |
| `HierarchyFilter` | [HierarchyFilter](shapes-11.md#hierarchyfilter) | no |  | A `HierarchyFilter` filters data by drilling down through an ordered list of columns. Each level in the list narrows the data by one column, and the selected values at each level determine which values are available at the next. |

### FilterGroup

- Kind: structure
- A grouping of individual filters. Filter groups are applied to the same group of visuals.<br>For more information, see [Adding filter conditions (group filters) with AND and OR operators](https://docs.aws.amazon.com/quicksight/latest/user/add-a-compound-filter.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterGroupId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The value that uniquely identifies a `FilterGroup` within a dashboard, template, or analysis. |
| `Filters` | list<[Filter](shapes-13.md#filter)> | yes | length 0..20 | The list of filters that are present in a `FilterGroup`. |
| `ScopeConfiguration` | [FilterScopeConfiguration](shapes-7.md#filterscopeconfiguration) | yes |  | The configuration that specifies what scope to apply to a `FilterGroup`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined. |
| `Status` | [WidgetStatus](shapes-12.md#widgetstatus) | no |  | The status of the `FilterGroup`. |
| `CrossDataset` | [CrossDatasetTypes](shapes-2.md#crossdatasettypes) | yes |  | The filter new feature which can apply filter group to all data sets. Choose one of the following options:<br>- `ALL_DATASETS`<br>- `SINGLE_DATASET` |

### FunnelChartVisual

- Kind: structure
- A funnel chart.<br>For more information, see [Using funnel charts](https://docs.aws.amazon.com/quicksight/latest/user/funnel-visual-content.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers.. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [FunnelChartConfiguration](shapes-12.md#funnelchartconfiguration) | no |  | The configuration of a `FunnelChartVisual`. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### GaugeChartVisual

- Kind: structure
- A gauge chart.<br>For more information, see [Using gauge charts](https://docs.aws.amazon.com/quicksight/latest/user/gauge-chart.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [GaugeChartConfiguration](shapes-12.md#gaugechartconfiguration) | no |  | The configuration of a `GaugeChartVisual`. |
| `ConditionalFormatting` | [GaugeChartConditionalFormatting](shapes-4.md#gaugechartconditionalformatting) | no |  | The conditional formatting of a `GaugeChartVisual`. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### GeospatialMapVisual

- Kind: structure
- A geospatial map or a points on map visual.<br>For more information, see [Creating point maps](https://docs.aws.amazon.com/quicksight/latest/user/point-maps.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers.. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [GeospatialMapConfiguration](shapes-12.md#geospatialmapconfiguration) | no |  | The configuration settings of the visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |
| `GeocodingPreferences` | list<[GeocodePreference](shapes-4.md#geocodepreference)> | no | length 0..200 | The geocoding prefences for geospatial map. |

### HeatMapVisual

- Kind: structure
- A heat map.<br>For more information, see [Using heat maps](https://docs.aws.amazon.com/quicksight/latest/user/heat-map.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [HeatMapConfiguration](shapes-12.md#heatmapconfiguration) | no |  | The configuration of a heat map. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### HistogramVisual

- Kind: structure
- A histogram.<br>For more information, see [Using histograms](https://docs.aws.amazon.com/quicksight/latest/user/histogram-charts.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [HistogramConfiguration](shapes-12.md#histogramconfiguration) | no |  | The configuration for a `HistogramVisual`. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### InsightVisual

- Kind: structure
- An insight visual.<br>For more information, see [Working with insights](https://docs.aws.amazon.com/quicksight/latest/user/computational-insights.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `InsightConfiguration` | [InsightConfiguration](shapes-12.md#insightconfiguration) | no |  | The configuration of an insight visual. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `DataSetIdentifier` | string | no | length 0..2048; model default `""` | The dataset that is used in the insight visual. |
| `TopicIdentifier` | string | no | length 1..2048 | The topic that is used in the insight visual. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### KPIVisual

- Kind: structure
- A key performance indicator (KPI).<br>For more information, see [Using KPIs](https://docs.aws.amazon.com/quicksight/latest/user/kpi.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [KPIConfiguration](shapes-12.md#kpiconfiguration) | no |  | The configuration of a KPI visual. |
| `ConditionalFormatting` | [KPIConditionalFormatting](shapes-5.md#kpiconditionalformatting) | no |  | The conditional formatting of a KPI visual. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### LineChartConfiguration

- Kind: structure
- The configuration of a line chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [LineChartFieldWells](shapes-11.md#linechartfieldwells) | no |  | The field well configuration of a line chart. |
| `SortConfiguration` | [LineChartSortConfiguration](shapes-7.md#linechartsortconfiguration) | no |  | The sort configuration of a line chart. |
| `ForecastConfigurations` | list<[ForecastConfiguration](shapes-12.md#forecastconfiguration)> | no | length 0..10 | The forecast configuration of a line chart. |
| `Type` | [LineChartType](shapes-5.md#linecharttype) | no |  | Determines the type of the line chart. |
| `SmallMultiplesOptions` | [SmallMultiplesOptions](shapes-11.md#smallmultiplesoptions) | no |  | The small multiples setup for the visual. |
| `XAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The options that determine the presentation of the x-axis. |
| `XAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The options that determine the presentation of the x-axis label. |
| `PrimaryYAxisDisplayOptions` | [LineSeriesAxisDisplayOptions](shapes-12.md#lineseriesaxisdisplayoptions) | no |  | The series axis configuration of a line chart. |
| `PrimaryYAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The options that determine the presentation of the y-axis label. |
| `SecondaryYAxisDisplayOptions` | [LineSeriesAxisDisplayOptions](shapes-12.md#lineseriesaxisdisplayoptions) | no |  | The series axis configuration of a line chart. |
| `SecondaryYAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The options that determine the presentation of the secondary y-axis label. |
| `SingleAxisOptions` | [SingleAxisOptions](shapes-13.md#singleaxisoptions) | no |  |  |
| `DefaultSeriesSettings` | [LineChartDefaultSeriesSettings](shapes-10.md#linechartdefaultseriessettings) | no |  | The options that determine the default presentation of all line series in `LineChartVisual`. |
| `Series` | list<[SeriesItem](shapes-10.md#seriesitem)> | no | length 0..2000 | The series item configuration of a line chart. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend configuration of a line chart. |
| `DataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The data label configuration of a line chart. |
| `ReferenceLines` | list<[ReferenceLine](shapes-12.md#referenceline)> | no | length 0..20 | The reference lines configuration of a line chart. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip configuration of a line chart. |
| `ContributionAnalysisDefaults` | list<[ContributionAnalysisDefault](shapes-2.md#contributionanalysisdefault)> | no | length 1..200 | The default configuration of a line chart's contribution analysis. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The visual palette configuration of a line chart. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### LineChartVisual

- Kind: structure
- A line chart.<br>For more information, see [Using line charts](https://docs.aws.amazon.com/quicksight/latest/user/line-charts.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [LineChartConfiguration](shapes-13.md#linechartconfiguration) | no |  | The configuration of a line chart. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### PieChartVisual

- Kind: structure
- A pie or donut chart.<br>The `PieChartVisual` structure describes a visual that is a member of the pie chart family.<br>The following charts can be described by using this structure:<br>- Pie charts<br>- Donut charts<br>For more information, see [Using pie charts](https://docs.aws.amazon.com/quicksight/latest/user/pie-chart.html) in the Amazon Quick Suite User Guide.<br>For more information, see [Using donut charts](https://docs.aws.amazon.com/quicksight/latest/user/donut-chart.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [PieChartConfiguration](shapes-12.md#piechartconfiguration) | no |  | The configuration of a pie chart. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### PivotTableVisual

- Kind: structure
- A pivot table.<br>For more information, see [Using pivot tables](https://docs.aws.amazon.com/quicksight/latest/user/pivot-table.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers.. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [PivotTableConfiguration](shapes-12.md#pivottableconfiguration) | no |  | The configuration settings of the visual. |
| `ConditionalFormatting` | [PivotTableConditionalFormatting](shapes-8.md#pivottableconditionalformatting) | no |  | The conditional formatting for a `PivotTableVisual`. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### PluginVisual

- Kind: structure
- A flexible visualization type that allows engineers to create new custom charts in Quick Sight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the visual that you want to use. |
| `PluginArn` | string | yes |  | The Amazon Resource Name (ARN) that reflects the plugin and version. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  |  |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  |  |
| `ChartConfiguration` | [PluginVisualConfiguration](shapes-12.md#pluginvisualconfiguration) | no |  | A description of the plugin field wells and their persisted properties. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### RadarChartVisual

- Kind: structure
- A radar chart visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [RadarChartConfiguration](shapes-12.md#radarchartconfiguration) | no |  | The configuration settings of the visual. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### SankeyDiagramVisual

- Kind: structure
- A sankey diagram.<br>For more information, see [Using Sankey diagrams](https://docs.aws.amazon.com/quicksight/latest/user/sankey-diagram.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [SankeyDiagramChartConfiguration](shapes-12.md#sankeydiagramchartconfiguration) | no |  | The configuration of a sankey diagram. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### ScatterPlotVisual

- Kind: structure
- A scatter plot.<br>For more information, see [Using scatter plots](https://docs.aws.amazon.com/quicksight/latest/user/scatter-plot.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [ScatterPlotConfiguration](shapes-12.md#scatterplotconfiguration) | no |  | The configuration settings of the visual. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### Sheet

- Kind: structure
- A sheet, which is an object that contains a set of visuals that are viewed together on one page in Quick Sight. Every analysis and dashboard contains at least one sheet. Each sheet contains at least one visualization widget, for example a chart, pivot table, or narrative insight. Sheets can be associated with other components, such as controls, filters, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetId` | string | no | length 1..512; pattern `^[\w\-]+$` | The unique identifier associated with a sheet. |
| `Name` | string | no | length 1..2048 | The name of a sheet. This name is displayed on the sheet's tab in the Quick Sight console. |
| `Images` | list<[SheetImage](shapes-13.md#sheetimage)> | no | length 0..10 | A list of images on a sheet. |

### SheetDefinition

- Kind: structure
- A sheet is an object that contains a set of visuals that are viewed together on one page in a paginated report. Every analysis and dashboard must contain at least one sheet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a sheet. |
| `Title` | string | no | length 1..1024 | The title of the sheet. |
| `Description` | string | no | length 1..1024 | A description of the sheet. |
| `Name` | string | no | length 1..2048 | The name of the sheet. This name is displayed on the sheet's tab in the Quick console. |
| `ParameterControls` | list<[ParameterControl](shapes-11.md#parametercontrol)> | no | length 0..200 | The list of parameter controls that are on a sheet.<br>For more information, see [Using a Control with a Parameter in Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/parameters-controls.html) in the Amazon Quick Suite User Guide. |
| `FilterControls` | list<[FilterControl](shapes-11.md#filtercontrol)> | no | length 0..200 | The list of filter controls that are on a sheet.<br>For more information, see [Adding filter controls to analysis sheets](https://docs.aws.amazon.com/quicksight/latest/user/filter-controls.html) in the Amazon Quick Suite User Guide. |
| `Visuals` | list<[Visual](shapes-13.md#visual)> | no | length 0..75 | A list of the visuals that are on a sheet. Visual placement is determined by the layout of the sheet. |
| `TextBoxes` | list<[SheetTextBox](shapes-8.md#sheettextbox)> | no | length 0..100 | The text boxes that are on a sheet. |
| `Images` | list<[SheetImage](shapes-13.md#sheetimage)> | no | length 0..10 | A list of images on a sheet. |
| `Layouts` | list<[Layout](shapes-11.md#layout)> | no | length 1..1 | Layouts define how the components of a sheet are arranged.<br>For more information, see [Types of layout](https://docs.aws.amazon.com/quicksight/latest/user/types-of-layout.html) in the Amazon Quick Suite User Guide. |
| `SheetControlLayouts` | list<[SheetControlLayout](shapes-11.md#sheetcontrollayout)> | no | length 0..1 | The control layouts of the sheet. |
| `ContentType` | [SheetContentType](shapes-7.md#sheetcontenttype) | no |  | The layout content type of the sheet. Choose one of the following options:<br>- `PAGINATED`: Creates a sheet for a paginated report.<br>- `INTERACTIVE`: Creates a sheet for an interactive dashboard. |
| `CustomActionDefaults` | [VisualCustomActionDefaults](shapes-12.md#visualcustomactiondefaults) | no |  | A list of visual custom actions for the sheet. |

### SheetImage

- Kind: structure
- An image that is located on a sheet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetImageId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the sheet image. |
| `Source` | [SheetImageSource](shapes-7.md#sheetimagesource) | yes |  | The source of the image. |
| `Scaling` | [SheetImageScalingConfiguration](shapes-7.md#sheetimagescalingconfiguration) | no |  | Determines how the image is scaled. |
| `Tooltip` | [SheetImageTooltipConfiguration](shapes-11.md#sheetimagetooltipconfiguration) | no |  | The tooltip to be shown when hovering over the image. |
| `ImageContentAltText` | string | no | length 1..1024 | The alt text for the image. |
| `Interactions` | [ImageInteractionOptions](shapes-4.md#imageinteractionoptions) | no |  | The general image interactions setup for an image. |
| `Actions` | list<[ImageCustomAction](shapes-12.md#imagecustomaction)> | no | length 0..10 | A list of custom actions that are configured for an image. |

### SingleAxisOptions

- Kind: structure
- The settings of a chart's single axis configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `YAxisOptions` | [YAxisOptions](shapes-13.md#yaxisoptions) | no |  | The Y axis options of a single axis configuration. |

### TableConfiguration

- Kind: structure
- The configuration for a `TableVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [TableFieldWells](shapes-12.md#tablefieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [TableSortConfiguration](shapes-8.md#tablesortconfiguration) | no |  | The sort configuration for a `TableVisual`. |
| `TableOptions` | [TableOptions](shapes-13.md#tableoptions) | no |  | The table options for a table visual. |
| `TotalOptions` | [TotalOptions](shapes-12.md#totaloptions) | no |  | The total options for a table visual. |
| `FieldOptions` | [TableFieldOptions](shapes-11.md#tablefieldoptions) | no |  | The field options for a table visual. |
| `PaginatedReportOptions` | [TablePaginatedReportOptions](shapes-11.md#tablepaginatedreportoptions) | no |  | The paginated report options for a table visual. |
| `TableInlineVisualizations` | list<[TableInlineVisualization](shapes-11.md#tableinlinevisualization)> | no | length 0..200 | A collection of inline visualizations to display within a chart. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  |  |
| `DashboardCustomizationVisualOptions` | [DashboardCustomizationVisualOptions](shapes-12.md#dashboardcustomizationvisualoptions) | no |  | The options that define customizations available to dashboard readers for a specific visual |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### TableOptions

- Kind: structure
- The table options for a table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Orientation` | [TableOrientation](shapes-8.md#tableorientation) | no |  | The orientation (vertical, horizontal) for a table. |
| `HeaderStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The table cell style of a table header. |
| `CellStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The table cell style of table cells. |
| `RowAlternateColorOptions` | [RowAlternateColorOptions](shapes-12.md#rowalternatecoloroptions) | no |  | The row alternate color options (widget status, row alternate colors) for a table. |

### TableVisual

- Kind: structure
- A table visual.<br>For more information, see [Using tables as visuals](https://docs.aws.amazon.com/quicksight/latest/user/tabular.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers.. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [TableConfiguration](shapes-13.md#tableconfiguration) | no |  | The configuration settings of the visual. |
| `ConditionalFormatting` | [TableConditionalFormatting](shapes-8.md#tableconditionalformatting) | no |  | The conditional formatting for a `PivotTableVisual`. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### Template

- Kind: structure
- A template object. A template is an entity in Quick Sight that encapsulates the metadata required to create an analysis and that you can use to create a dashboard. A template adds a layer of abstraction by using placeholders to replace the dataset associated with an analysis. You can use templates to create dashboards by replacing dataset placeholders with datasets that follow the same schema that was used to create the source analysis and template.<br>You can share templates across Amazon Web Services accounts by allowing users in other Amazon Web Services accounts to create a template or a dashboard from an existing template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the template. |
| `Name` | string | no | length 1..2048 | The display name of the template. |
| `Version` | [TemplateVersion](shapes-13.md#templateversion) | no |  | A structure describing the versions of the template. |
| `TemplateId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID for the template. This is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `LastUpdatedTime` | timestamp | no |  | Time when this was last updated. |
| `CreatedTime` | timestamp | no |  | Time when this was created. |

### TemplateVersion

- Kind: structure
- A version of a template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedTime` | timestamp | no |  | The time that this template version was created. |
| `Errors` | list<[TemplateError](shapes-8.md#templateerror)> | no | length 1.. | Errors associated with this template version. |
| `VersionNumber` | long | no | range 1.. | The version number of the template version. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | The status that is associated with the template.<br>- `CREATION_IN_PROGRESS`<br>- `CREATION_SUCCESSFUL`<br>- `CREATION_FAILED`<br>- `UPDATE_IN_PROGRESS`<br>- `UPDATE_SUCCESSFUL`<br>- `UPDATE_FAILED`<br>- `DELETED` |
| `DataSetConfigurations` | list<[DataSetConfiguration](shapes-3.md#datasetconfiguration)> | no | length 0..30 | Schema of the dataset identified by the placeholder. Any dashboard created from this template should be bound to new datasets matching the same schema described through this API operation. |
| `TopicConfigurations` | list<[TopicConfiguration](shapes-9.md#topicconfiguration)> | no | length 0..30 | Schema of the topic identified by the placeholder. Any dashboard created from this template should be bound to new topics matching the same schema described through this API operation. |
| `Description` | string | no | length 1..512 | The description of the template. |
| `SourceEntityArn` | string | no |  | The Amazon Resource Name (ARN) of an analysis or template that was used to create this template. |
| `ThemeArn` | string | no |  | The ARN of the theme associated with this version of the template. |
| `Sheets` | list<[Sheet](shapes-13.md#sheet)> | no | length 0..20 | A list of the associated sheets with the unique identifier and name of each sheet. |

### TemplateVersionDefinition

- Kind: structure
- The detailed definition of a template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetConfigurations` | list<[DataSetConfiguration](shapes-3.md#datasetconfiguration)> | yes | length 0..30 | An array of dataset configurations. These configurations define the required columns for each dataset used within a template. |
| `TopicConfigurations` | list<[TopicConfiguration](shapes-9.md#topicconfiguration)> | no | length 0..30 | An array of topic configurations. These configurations define the required columns for each topic used within a template. |
| `Sheets` | list<[SheetDefinition](shapes-13.md#sheetdefinition)> | no | length 0..20 | An array of sheet definitions for a template. |
| `TooltipSheets` | list<[TooltipSheetDefinition](shapes-13.md#tooltipsheetdefinition)> | no | length 0..50 | An array of tooltip sheet definitions for a template. |
| `CalculatedFields` | list<[CalculatedField](shapes-2.md#calculatedfield)> | no | length 0..2000 | An array of calculated field definitions for the template. |
| `ParameterDeclarations` | list<[ParameterDeclaration](shapes-10.md#parameterdeclaration)> | no | length 0..400 | An array of parameter declarations for a template.<br>Parameters are named variables that can transfer a value for use by an action or an object.<br>For more information, see [Parameters in Amazon Quick Sight](https://docs.aws.amazon.com/quicksight/latest/user/parameters-in-quicksight.html) in the Amazon Quick Suite User Guide. |
| `FilterGroups` | list<[FilterGroup](shapes-13.md#filtergroup)> | no | length 0..2000 | Filter definitions for a template.<br>For more information, see [Filtering Data](https://docs.aws.amazon.com/quicksight/latest/user/filtering-visual-data.html) in the Amazon Quick Suite User Guide. |
| `ColumnConfigurations` | list<[ColumnConfiguration](shapes-11.md#columnconfiguration)> | no | length 0..2000 | An array of template-level column configurations. Column configurations are used to set default formatting for a column that's used throughout a template. |
| `AnalysisDefaults` | [AnalysisDefaults](shapes-8.md#analysisdefaults) | no |  |  |
| `Options` | [AssetOptions](shapes-12.md#assetoptions) | no |  | An array of option definitions for a template. |
| `QueryExecutionOptions` | [QueryExecutionOptions](shapes-6.md#queryexecutionoptions) | no |  |  |
| `StaticFiles` | list<[StaticFile](shapes-8.md#staticfile)> | no | length 0..200 | The static files for the definition. |

### TimeRangeFilter

- Kind: structure
- A `TimeRangeFilter` filters values that are between two specified values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | An identifier that uniquely identifies a filter within a dashboard, analysis, or template. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `IncludeMinimum` | boolean | no |  | Determines whether the minimum value in the filter value range should be included in the filtered results. |
| `IncludeMaximum` | boolean | no |  | Determines whether the maximum value in the filter value range should be included in the filtered results. |
| `RangeMinimumValue` | [TimeRangeFilterValue](shapes-9.md#timerangefiltervalue) | no |  | The minimum value for the filter value range. |
| `RangeMaximumValue` | [TimeRangeFilterValue](shapes-9.md#timerangefiltervalue) | no |  | The maximum value for the filter value range. |
| `NullOption` | [FilterNullOption](shapes-3.md#filternulloption) | yes |  | This option determines how null values should be treated when filtering data.<br>- `ALL_VALUES`: Include null values in filtered results.<br>- `NULLS_ONLY`: Only include null values in filtered results.<br>- `NON_NULLS_ONLY`: Exclude null values from filtered results. |
| `ExcludePeriodConfiguration` | [ExcludePeriodConfiguration](shapes-12.md#excludeperiodconfiguration) | no |  | The exclude period of the time range filter. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The level of time precision that is used to aggregate `DateTime` values. |
| `DefaultFilterControlConfiguration` | [DefaultFilterControlConfiguration](shapes-11.md#defaultfiltercontrolconfiguration) | no |  | The default configurations for the associated controls. This applies only for filters that are scoped to multiple sheets. |

### TooltipSheetDefinition

- Kind: structure
- A tooltip sheet is an object that contains a set of visuals that are used as a tooltip. Every analysis and dashboard must contain at least one non-tooltip sheet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a tooltip sheet. |
| `Name` | string | no | length 1..2048 | The name of the tooltip sheet. This name is displayed on the sheet's tab in the Quick console. |
| `Visuals` | list<[Visual](shapes-13.md#visual)> | no | length 0..5 | A list of the visuals that are on a tooltip sheet. |
| `TextBoxes` | list<[SheetTextBox](shapes-8.md#sheettextbox)> | no | length 0..5 | The text boxes that are on a tooltip sheet. |
| `Images` | list<[SheetImage](shapes-13.md#sheetimage)> | no | length 0..5 | A list of images on a tooltip sheet. |
| `Layouts` | list<[Layout](shapes-11.md#layout)> | no | length 1..1 | Layouts define how the components of a tooltip sheet are arranged.<br>For more information, see [Types of layout](https://docs.aws.amazon.com/quicksight/latest/user/types-of-layout.html) in the Amazon Quick Suite User Guide. |

### TreeMapVisual

- Kind: structure
- A tree map.<br>For more information, see [Using tree maps](https://docs.aws.amazon.com/quicksight/latest/user/tree-map.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers.. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [TreeMapConfiguration](shapes-12.md#treemapconfiguration) | no |  | The configuration settings of the visual. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### Visual

- Kind: structure
- A visual displayed on a sheet in an analysis, dashboard, or template.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableVisual` | [TableVisual](shapes-13.md#tablevisual) | no |  | A table visual.<br>For more information, see [Using tables as visuals](https://docs.aws.amazon.com/quicksight/latest/user/tabular.html) in the Amazon Quick Suite User Guide. |
| `PivotTableVisual` | [PivotTableVisual](shapes-13.md#pivottablevisual) | no |  | A pivot table.<br>For more information, see [Using pivot tables](https://docs.aws.amazon.com/quicksight/latest/user/pivot-table.html) in the Amazon Quick Suite User Guide. |
| `BarChartVisual` | [BarChartVisual](shapes-13.md#barchartvisual) | no |  | A bar chart.<br>For more information, see [Using bar charts](https://docs.aws.amazon.com/quicksight/latest/user/bar-charts.html) in the Amazon Quick Suite User Guide. |
| `KPIVisual` | [KPIVisual](shapes-13.md#kpivisual) | no |  | A key performance indicator (KPI).<br>For more information, see [Using KPIs](https://docs.aws.amazon.com/quicksight/latest/user/kpi.html) in the Amazon Quick Suite User Guide. |
| `PieChartVisual` | [PieChartVisual](shapes-13.md#piechartvisual) | no |  | A pie or donut chart.<br>For more information, see [Using pie charts](https://docs.aws.amazon.com/quicksight/latest/user/pie-chart.html) in the Amazon Quick Suite User Guide. |
| `GaugeChartVisual` | [GaugeChartVisual](shapes-13.md#gaugechartvisual) | no |  | A gauge chart.<br>For more information, see [Using gauge charts](https://docs.aws.amazon.com/quicksight/latest/user/gauge-chart.html) in the Amazon Quick Suite User Guide. |
| `LineChartVisual` | [LineChartVisual](shapes-13.md#linechartvisual) | no |  | A line chart.<br>For more information, see [Using line charts](https://docs.aws.amazon.com/quicksight/latest/user/line-charts.html) in the Amazon Quick Suite User Guide. |
| `HeatMapVisual` | [HeatMapVisual](shapes-13.md#heatmapvisual) | no |  | A heat map.<br>For more information, see [Using heat maps](https://docs.aws.amazon.com/quicksight/latest/user/heat-map.html) in the Amazon Quick Suite User Guide. |
| `TreeMapVisual` | [TreeMapVisual](shapes-13.md#treemapvisual) | no |  | A tree map.<br>For more information, see [Using tree maps](https://docs.aws.amazon.com/quicksight/latest/user/tree-map.html) in the Amazon Quick Suite User Guide. |
| `GeospatialMapVisual` | [GeospatialMapVisual](shapes-13.md#geospatialmapvisual) | no |  | A geospatial map or a points on map visual.<br>For more information, see [Creating point maps](https://docs.aws.amazon.com/quicksight/latest/user/point-maps.html) in the Amazon Quick Suite User Guide. |
| `FilledMapVisual` | [FilledMapVisual](shapes-13.md#filledmapvisual) | no |  | A filled map.<br>For more information, see [Creating filled maps](https://docs.aws.amazon.com/quicksight/latest/user/filled-maps.html) in the Amazon Quick Suite User Guide. |
| `LayerMapVisual` | [LayerMapVisual](shapes-12.md#layermapvisual) | no |  | The properties for a layer map visual |
| `FunnelChartVisual` | [FunnelChartVisual](shapes-13.md#funnelchartvisual) | no |  | A funnel chart.<br>For more information, see [Using funnel charts](https://docs.aws.amazon.com/quicksight/latest/user/funnel-visual-content.html) in the Amazon Quick Suite User Guide. |
| `ScatterPlotVisual` | [ScatterPlotVisual](shapes-13.md#scatterplotvisual) | no |  | A scatter plot.<br>For more information, see [Using scatter plots](https://docs.aws.amazon.com/quicksight/latest/user/scatter-plot.html) in the Amazon Quick Suite User Guide. |
| `ComboChartVisual` | [ComboChartVisual](shapes-13.md#combochartvisual) | no |  | A combo chart.<br>For more information, see [Using combo charts](https://docs.aws.amazon.com/quicksight/latest/user/combo-charts.html) in the Amazon Quick Suite User Guide. |
| `BoxPlotVisual` | [BoxPlotVisual](shapes-13.md#boxplotvisual) | no |  | A box plot.<br>For more information, see [Using box plots](https://docs.aws.amazon.com/quicksight/latest/user/box-plots.html) in the Amazon Quick Suite User Guide. |
| `WaterfallVisual` | [WaterfallVisual](shapes-13.md#waterfallvisual) | no |  | A waterfall chart.<br>For more information, see [Using waterfall charts](https://docs.aws.amazon.com/quicksight/latest/user/waterfall-chart.html) in the Amazon Quick Suite User Guide. |
| `HistogramVisual` | [HistogramVisual](shapes-13.md#histogramvisual) | no |  | A histogram.<br>For more information, see [Using histograms](https://docs.aws.amazon.com/quicksight/latest/user/histogram-charts.html) in the Amazon Quick Suite User Guide. |
| `WordCloudVisual` | [WordCloudVisual](shapes-13.md#wordcloudvisual) | no |  | A word cloud.<br>For more information, see [Using word clouds](https://docs.aws.amazon.com/quicksight/latest/user/word-cloud.html) in the Amazon Quick Suite User Guide. |
| `InsightVisual` | [InsightVisual](shapes-13.md#insightvisual) | no |  | An insight visual.<br>For more information, see [Working with insights](https://docs.aws.amazon.com/quicksight/latest/user/computational-insights.html) in the Amazon Quick Suite User Guide. |
| `SankeyDiagramVisual` | [SankeyDiagramVisual](shapes-13.md#sankeydiagramvisual) | no |  | A sankey diagram.<br>For more information, see [Using Sankey diagrams](https://docs.aws.amazon.com/quicksight/latest/user/sankey-diagram.html) in the Amazon Quick Suite User Guide. |
| `CustomContentVisual` | [CustomContentVisual](shapes-13.md#customcontentvisual) | no |  | A visual that contains custom content.<br>For more information, see [Using custom visual content](https://docs.aws.amazon.com/quicksight/latest/user/custom-visual-content.html) in the Amazon Quick Suite User Guide. |
| `EmptyVisual` | [EmptyVisual](shapes-13.md#emptyvisual) | no |  | An empty visual. |
| `RadarChartVisual` | [RadarChartVisual](shapes-13.md#radarchartvisual) | no |  | A radar chart visual.<br>For more information, see [Using radar charts](https://docs.aws.amazon.com/quicksight/latest/user/radar-chart.html) in the Amazon Quick Suite User Guide. |
| `PluginVisual` | [PluginVisual](shapes-13.md#pluginvisual) | no |  | The custom plugin visual type. |

### VisualCustomAction

- Kind: structure
- A custom action defined on a visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomActionId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `VisualCustomAction`. |
| `Name` | string | yes | length 1..256 | The name of the `VisualCustomAction`. |
| `Status` | [WidgetStatus](shapes-12.md#widgetstatus) | no |  | The status of the `VisualCustomAction`. |
| `Trigger` | [VisualCustomActionTrigger](shapes-12.md#visualcustomactiontrigger) | yes |  | The trigger of the `VisualCustomAction`.<br>Valid values are defined as follows:<br>- `DATA_POINT_CLICK`: Initiates a custom action by a left pointer click on a data point.<br>- `DATA_POINT_MENU`: Initiates a custom action by right pointer click from the menu. |
| `ActionOperations` | list<[VisualCustomActionOperation](shapes-12.md#visualcustomactionoperation)> | yes | length 1..2 | A list of `VisualCustomActionOperations`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined. |

### WaterfallVisual

- Kind: structure
- A waterfall chart.<br>For more information, see [Using waterfall charts](https://docs.aws.amazon.com/quicksight/latest/user/waterfall-chart.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [WaterfallChartConfiguration](shapes-12.md#waterfallchartconfiguration) | no |  | The configuration for a waterfall visual. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### WordCloudAggregatedFieldWells

- Kind: structure
- The aggregated field wells of a word cloud.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupBy` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..10 | The group by field well of a word cloud. Values are grouped by group by fields. |
| `Size` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..1 | The size field well of a word cloud. Values are aggregated based on group by fields. |

### WordCloudChartConfiguration

- Kind: structure
- The configuration of a word cloud visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [WordCloudFieldWells](shapes-13.md#wordcloudfieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [WordCloudSortConfiguration](shapes-13.md#wordcloudsortconfiguration) | no |  | The sort configuration of a word cloud visual. |
| `CategoryLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility, and sort icon visibility) for the word cloud category. |
| `WordCloudOptions` | [WordCloudOptions](shapes-13.md#wordcloudoptions) | no |  | The options for a word cloud visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### WordCloudCloudLayout

- Kind: enum

| Value | Description |
|---|---|
| `FLUID` |  |
| `NORMAL` |  |

### WordCloudFieldWells

- Kind: structure
- The field wells of a word cloud visual.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WordCloudAggregatedFieldWells` | [WordCloudAggregatedFieldWells](shapes-13.md#wordcloudaggregatedfieldwells) | no |  | The aggregated field wells of a word cloud. |

### WordCloudOptions

- Kind: structure
- The word cloud options for a word cloud visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WordOrientation` | [WordCloudWordOrientation](shapes-13.md#wordcloudwordorientation) | no |  | The word orientation options (horizontal, horizontal_and_vertical) for the words in a word cloud. |
| `WordScaling` | [WordCloudWordScaling](shapes-13.md#wordcloudwordscaling) | no |  | The word scaling options (emphasize, normal) for the words in a word cloud. |
| `CloudLayout` | [WordCloudCloudLayout](shapes-13.md#wordcloudcloudlayout) | no |  | The cloud layout options (fluid, normal) of a word cloud. |
| `WordCasing` | [WordCloudWordCasing](shapes-13.md#wordcloudwordcasing) | no |  | The word casing options (lower_case, existing_case) for the words in a word cloud. |
| `WordPadding` | [WordCloudWordPadding](shapes-13.md#wordcloudwordpadding) | no |  | The word padding options (none, small, medium, large) for the words in a word cloud. |
| `MaximumStringLength` | integer | no | range 1..100 | The length limit of each word from 1-100. |

### WordCloudSortConfiguration

- Kind: structure
- The sort configuration of a word cloud visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoryItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of groups that are displayed in a word cloud. |
| `CategorySort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of group by fields. |

### WordCloudVisual

- Kind: structure
- A word cloud.<br>For more information, see [Using word clouds](https://docs.aws.amazon.com/quicksight/latest/user/word-cloud.html) in the Amazon Quick Suite User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of a visual. This identifier must be unique within the context of a dashboard, template, or analysis. Two dashboards, analyses, or templates can have visuals with the same identifiers.. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  | The title that is displayed on the visual. |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  | The subtitle that is displayed on the visual. |
| `ChartConfiguration` | [WordCloudChartConfiguration](shapes-13.md#wordcloudchartconfiguration) | no |  | The configuration settings of the visual. |
| `Actions` | list<[VisualCustomAction](shapes-13.md#visualcustomaction)> | no | length 0..10 | The list of custom actions that are configured for a visual. |
| `ColumnHierarchies` | list<[ColumnHierarchy](shapes-9.md#columnhierarchy)> | no | length 0..2 | The column hierarchy that is used during drill-downs and drill-ups. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### WordCloudWordCasing

- Kind: enum

| Value | Description |
|---|---|
| `LOWER_CASE` |  |
| `EXISTING_CASE` |  |

### WordCloudWordOrientation

- Kind: enum

| Value | Description |
|---|---|
| `HORIZONTAL` |  |
| `HORIZONTAL_AND_VERTICAL` |  |

### WordCloudWordPadding

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `SMALL` |  |
| `MEDIUM` |  |
| `LARGE` |  |

### WordCloudWordScaling

- Kind: enum

| Value | Description |
|---|---|
| `EMPHASIZE` |  |
| `NORMAL` |  |

### YAxisOptions

- Kind: structure
- The options that are available for a single Y axis in a chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `YAxis` | [SingleYAxisOption](shapes-7.md#singleyaxisoption) | yes |  | The Y axis type to be used in the chart.<br>If you choose `PRIMARY_Y_AXIS`, the primary Y Axis is located on the leftmost vertical axis of the chart. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
