---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 3/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L24534-L24544 (shape `DataSetUseAs`, lines 24534-24544 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#DataSetUseAs": {
      "type": "enum",
      "members": {
        "RLS_RULES": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "RLS_RULES"
          }
        }
      }
    },
```

## Options / Props

### AccountInfo

- Kind: structure
- A structure that contains the following account information elements:<br>- Your Quick Sight account name.<br>- The edition of Quick Sight that your account is using.<br>- The notification email address that is associated with the Quick Sight account.<br>- The authentication type of the Quick Sight account.<br>- The status of the Quick Sight account's subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountName` | string | no |  | The account name that you provided for the Amazon Quick Sight subscription in your Amazon Web Services account. You create this name when you sign up for Quick. It's unique over all of Amazon Web Services, and it appears only when users sign in. |
| `Edition` | [Edition](shapes-3.md#edition) | no |  | The edition of your Quick Sight account. |
| `NotificationEmail` | string | no |  | The email address that will be used for Quick Sight to send notifications regarding your Amazon Web Services account or Quick Sight subscription. |
| `AuthenticationType` | string | no |  | The way that your Amazon Quick Sight account is authenticated. |
| `AccountSubscriptionStatus` | string | no |  | The status of your account subscription. |
| `IAMIdentityCenterInstanceArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM Identity Center instance. |

### AccountSettings

- Kind: structure
- The Quick Sight settings associated with your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountName` | string | no |  | The "account name" you provided for the Quick Sight subscription in your Amazon Web Services account. You create this name when you sign up for Quick Sight. It is unique in all of Amazon Web Services and it appears only when users sign in. |
| `Edition` | [Edition](shapes-3.md#edition) | no |  | The edition of Quick Sight that you're currently subscribed to: Enterprise edition or Standard edition. |
| `DefaultNamespace` | string | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The default Quick Sight namespace for your Amazon Web Services account. |
| `NotificationEmail` | string | no |  | The main notification email for your Quick Sight subscription. |
| `PublicSharingEnabled` | boolean | no | model default `false` | A Boolean value that indicates whether public sharing is turned on for an Quick account. For more information about turning on public sharing, see [UpdatePublicSharingSettings](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_UpdatePublicSharingSettings.html). |
| `TerminationProtectionEnabled` | boolean | no | model default `false` | A boolean value that determines whether or not an Quick Sight account can be deleted. A `True` value doesn't allow the account to be deleted and results in an error message if a user tries to make a `DeleteAccountSubsctiption` request. A `False` value will allow the ccount to be deleted. |

### ActionConnectorSearchFilter

- Kind: structure
- A filter used to search for action connectors based on specific criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ActionConnectorSearchFilterNameEnum](shapes-1.md#actionconnectorsearchfilternameenum) | yes | length 1.. | The name of the filter attribute (e.g., ACTION_CONNECTOR_NAME, ACTION_CONNECTOR_TYPE, QUICKSIGHT_VIEWER_OR_OWNER). |
| `Operator` | [FilterOperator](shapes-3.md#filteroperator) | yes |  | The comparison operator to use for the filter (e.g., StringEquals, StringLike). |
| `Value` | string | yes |  | The value to compare against using the specified operator. |

### Aggregation

- Kind: structure
- Defines an aggregation function to be applied to grouped data, creating a new column with the calculated result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AggregationFunction` | [DataPrepAggregationFunction](shapes-3.md#dataprepaggregationfunction) | yes |  | The aggregation function to apply, such as `SUM`, `COUNT`, `AVERAGE`, `MIN`, `MAX` |
| `NewColumnName` | string | yes | length 1..128 | The name for the new column that will contain the aggregated values. |
| `NewColumnId` | string | yes | length 1..256 | A unique identifier for the new column that will contain the aggregated values. |

### AmazonQInQuickSightDashboardConfigurations

- Kind: structure
- A collection of Amazon Q feature configurations in an embedded Quick Sight dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutiveSummary` | [ExecutiveSummaryConfigurations](shapes-3.md#executivesummaryconfigurations) | no |  | A generated executive summary of an embedded Quick Sight dashboard. |

### AnalysisError

- Kind: structure
- Analysis error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AnalysisErrorType](shapes-1.md#analysiserrortype) | no |  | The type of the analysis error. |
| `Message` | string | no | pattern `\S` | The message associated with the analysis error. |
| `ViolatedEntities` | list<[Entity](shapes-3.md#entity)> | no | length 0..200 | Lists the violated entities that caused the analysis error |

### AnalysisSearchFilter

- Kind: structure
- A filter that you apply when searching for one or more analyses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [FilterOperator](shapes-3.md#filteroperator) | no |  | The comparison operator that you want to use as a filter, for example `"Operator": "StringEquals"`. Valid values are `"StringEquals"` and `"StringLike"`.<br>If you set the operator value to `"StringEquals"`, you need to provide an ownership related filter in the `"NAME"` field and the arn of the user or group whose folders you want to search in the `"Value"` field. For example, `"Name":"DIRECT_QUICKSIGHT_OWNER", "Operator": "StringEquals", "Value": "arn:aws:quicksight:us-east-1:1:user/default/UserName1"`.<br>If you set the value to `"StringLike"`, you need to provide the name of the folders you are searching for. For example, `"Name":"ANALYSIS_NAME", "Operator": "StringLike", "Value": "Test"`. The `"StringLike"` operator only supports the `NAME` value `ANALYSIS_NAME`. |
| `Name` | [AnalysisFilterAttribute](shapes-1.md#analysisfilterattribute) | no |  | The name of the value that you want to use as a filter, for example `"Name": "QUICKSIGHT_OWNER"`.<br>Valid values are defined as follows:<br>- `QUICKSIGHT_VIEWER_OR_OWNER`: Provide an ARN of a user or group, and any analyses with that ARN listed as one of the analysis' owners or viewers are returned. Implicit permissions from folders or groups are considered.<br>- `QUICKSIGHT_OWNER`: Provide an ARN of a user or group, and any analyses with that ARN listed as one of the owners of the analyses are returned. Implicit permissions from folders or groups are considered.<br>- `DIRECT_QUICKSIGHT_SOLE_OWNER`: Provide an ARN of a user or group, and any analyses with that ARN listed as the only owner of the analysis are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_OWNER`: Provide an ARN of a user or group, and any analyses with that ARN listed as one of the owners of the analyses are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER`: Provide an ARN of a user or group, and any analyses with that ARN listed as one of the owners or viewers of the analyses are returned. Implicit permissions from folders or groups are not considered.<br>- `ANALYSIS_NAME`: Any analyses whose names have a substring match to this value will be returned. |
| `Value` | string | no |  | The value of the named item, in this case `QUICKSIGHT_USER`, that you want to use as a filter, for example `"Value"`. An example is `"arn:aws:quicksight:us-east-1:1:user/default/UserName1"`. |

### AnonymousUserDashboardVisualEmbeddingConfiguration

- Kind: structure
- The experience that you are embedding. You can use this object to generate a url that embeds a visual into your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialDashboardVisualId` | [DashboardVisualId](shapes-3.md#dashboardvisualid) | yes |  | The visual ID for the visual that you want the user to see. This ID is included in the output URL. When the URL in response is accessed, Amazon Quick Sight renders this visual.<br>The Amazon Resource Name (ARN) of the dashboard that the visual belongs to must be included in the `AuthorizedResourceArns` parameter. Otherwise, the request will fail with `InvalidParameterValueException`. |

### CategoryFilterConfiguration

- Kind: structure
- The configuration for a `CategoryFilter`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterListConfiguration` | [FilterListConfiguration](shapes-3.md#filterlistconfiguration) | no |  | A list of filter configurations. In the Quick Sight console, this filter type is called a filter list. |
| `CustomFilterListConfiguration` | [CustomFilterListConfiguration](shapes-3.md#customfilterlistconfiguration) | no |  | A list of custom filter values. In the Quick Sight console, this filter type is called a custom filter list. |
| `CustomFilterConfiguration` | [CustomFilterConfiguration](shapes-3.md#customfilterconfiguration) | no |  | A custom filter that filters based on a single value. This filter can be partially matched. |

### ColorScale

- Kind: structure
- Determines the color scale that is applied to the visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Colors` | list<[DataColor](shapes-3.md#datacolor)> | yes | length 2..3 | Determines the list of colors that are applied to the visual. |
| `ColorFillType` | [ColorFillType](shapes-2.md#colorfilltype) | yes |  | Determines the color fill type. |
| `NullValueColor` | [DataColor](shapes-3.md#datacolor) | no |  | Determines the color that is applied to null values. |

### CustomFilterConfiguration

- Kind: structure
- A custom filter that filters based on a single value. This filter can be partially matched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchOperator` | [CategoryFilterMatchOperator](shapes-2.md#categoryfiltermatchoperator) | yes |  | The match operator that is used to determine if a filter should be applied. |
| `CategoryValue` | string | no | length 0..512 | The category value for the filter.<br>This field is mutually exclusive to `ParameterName`. |
| `SelectAllOptions` | [CategoryFilterSelectAllOptions](shapes-2.md#categoryfilterselectalloptions) | no |  | Select all of the values. Null is not the assigned value of select all.<br>- `FILTER_ALL_VALUES` |
| `ParameterName` | string | no | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The parameter whose value should be used for the filter value.<br>This field is mutually exclusive to `CategoryValue`. |
| `NullOption` | [FilterNullOption](shapes-3.md#filternulloption) | yes |  | This option determines how null values should be treated when filtering data.<br>- `ALL_VALUES`: Include null values in filtered results.<br>- `NULLS_ONLY`: Only include null values in filtered results.<br>- `NON_NULLS_ONLY`: Exclude null values from filtered results. |

### CustomFilterListConfiguration

- Kind: structure
- A list of custom filter values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchOperator` | [CategoryFilterMatchOperator](shapes-2.md#categoryfiltermatchoperator) | yes |  | The match operator that is used to determine if a filter should be applied. |
| `CategoryValues` | list<string> | no | length 0..100000 | The list of category values for the filter. |
| `SelectAllOptions` | [CategoryFilterSelectAllOptions](shapes-2.md#categoryfilterselectalloptions) | no |  | Select all of the values. Null is not the assigned value of select all.<br>- `FILTER_ALL_VALUES` |
| `NullOption` | [FilterNullOption](shapes-3.md#filternulloption) | yes |  | This option determines how null values should be treated when filtering data.<br>- `ALL_VALUES`: Include null values in filtered results.<br>- `NULLS_ONLY`: Only include null values in filtered results.<br>- `NON_NULLS_ONLY`: Exclude null values from filtered results. |

### DashboardCustomizationSummaryConfigurations

- Kind: structure
- The dashboard customization summary configuration for an embedded Quick Sight dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | The enabled status of the dashboard customization summary configuration for an embedded Quick Sight dashboard. |

### DashboardError

- Kind: structure
- Dashboard error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [DashboardErrorType](shapes-3.md#dashboarderrortype) | no |  | Type. |
| `Message` | string | no | pattern `\S` | Message. |
| `ViolatedEntities` | list<[Entity](shapes-3.md#entity)> | no | length 0..200 | Lists the violated entities that caused the dashboard error. |

### DashboardErrorType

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

### DashboardFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `QUICKSIGHT_USER` |  |
| `QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `DASHBOARD_NAME` |  |

### DashboardSearchFilter

- Kind: structure
- A filter that you apply when searching for dashboards.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [FilterOperator](shapes-3.md#filteroperator) | yes |  | The comparison operator that you want to use as a filter, for example `"Operator": "StringEquals"`. Valid values are `"StringEquals"` and `"StringLike"`.<br>If you set the operator value to `"StringEquals"`, you need to provide an ownership related filter in the `"NAME"` field and the arn of the user or group whose folders you want to search in the `"Value"` field. For example, `"Name":"DIRECT_QUICKSIGHT_OWNER", "Operator": "StringEquals", "Value": "arn:aws:quicksight:us-east-1:1:user/default/UserName1"`.<br>If you set the value to `"StringLike"`, you need to provide the name of the folders you are searching for. For example, `"Name":"DASHBOARD_NAME", "Operator": "StringLike", "Value": "Test"`. The `"StringLike"` operator only supports the `NAME` value `DASHBOARD_NAME`. |
| `Name` | [DashboardFilterAttribute](shapes-3.md#dashboardfilterattribute) | no |  | The name of the value that you want to use as a filter, for example, `"Name": "QUICKSIGHT_OWNER"`.<br>Valid values are defined as follows:<br>- `QUICKSIGHT_VIEWER_OR_OWNER`: Provide an ARN of a user or group, and any dashboards with that ARN listed as one of the dashboards's owners or viewers are returned. Implicit permissions from folders or groups are considered.<br>- `QUICKSIGHT_OWNER`: Provide an ARN of a user or group, and any dashboards with that ARN listed as one of the owners of the dashboards are returned. Implicit permissions from folders or groups are considered.<br>- `DIRECT_QUICKSIGHT_SOLE_OWNER`: Provide an ARN of a user or group, and any dashboards with that ARN listed as the only owner of the dashboard are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_OWNER`: Provide an ARN of a user or group, and any dashboards with that ARN listed as one of the owners of the dashboards are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER`: Provide an ARN of a user or group, and any dashboards with that ARN listed as one of the owners or viewers of the dashboards are returned. Implicit permissions from folders or groups are not considered.<br>- `DASHBOARD_NAME`: Any dashboards whose names have a substring match to this value will be returned. |
| `Value` | string | no |  | The value of the named item, in this case `QUICKSIGHT_USER`, that you want to use as a filter, for example, `"Value": "arn:aws:quicksight:us-east-1:1:user/default/UserName1"`. |

### DashboardSummary

- Kind: structure
- Dashboard summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `DashboardId` | string | no | length 1..512; pattern `^[\w\-]+$` | Dashboard ID. |
| `Name` | string | no | length 1..2048 | A display name for the dashboard. |
| `CreatedTime` | timestamp | no |  | The time that this dashboard was created. |
| `LastUpdatedTime` | timestamp | no |  | The last time that this dashboard was updated. |
| `PublishedVersionNumber` | long | no | range 1.. | Published version number. |
| `LastPublishedTime` | timestamp | no |  | The last time that this dashboard was published. |

### DashboardUIState

- Kind: enum

| Value | Description |
|---|---|
| `EXPANDED` |  |
| `COLLAPSED` |  |

### DashboardVisualId

- Kind: structure
- A structure that contains the following elements:<br>- The `DashboardId` of the dashboard that has the visual that you want to embed.<br>- The `SheetId` of the sheet that has the visual that you want to embed.<br>- The `VisualId` of the visual that you want to embed.<br>The `DashboardId`, `SheetId`, and `VisualId` can be found in the `IDs for developers` section of the `Embed visual` pane of the visual's on-visual menu of the Amazon Quick Sight console. You can also get the `DashboardId` with a `ListDashboards` API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the dashboard that has the visual that you want to embed. The `DashboardId` can be found in the `IDs for developers` section of the `Embed visual` pane of the visual's on-visual menu of the Quick console. You can also get the `DashboardId` with a `ListDashboards` API operation. |
| `SheetId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the sheet that the has visual that you want to embed. The `SheetId` can be found in the `IDs for developers` section of the `Embed visual` pane of the visual's on-visual menu of the Quick console. |
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the visual that you want to embed. The `VisualID` can be found in the `IDs for developers` section of the `Embed visual` pane of the visual's on-visual menu of the Amazon Quick Sight console. |

### DashboardVisualPublishOptions

- Kind: structure
- The visual publish options of a visual in a dashboard

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportHiddenFieldsOption` | [ExportHiddenFieldsOption](shapes-3.md#exporthiddenfieldsoption) | no |  | Determines if hidden fields are included in an exported dashboard. |

### DashboardVisualResult

- Kind: structure
- The QA result that is made from dashboard visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the dashboard. |
| `DashboardName` | string | no | length 1..2048 | The name of the dashboard. |
| `SheetId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the sheet. |
| `SheetName` | string | no | length 1..2048 | The name of the sheet. |
| `VisualId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the visual. |
| `VisualTitle` | string | no | length 1..1024 | The title of the visual. |
| `VisualSubtitle` | string | no | length 1..1024 | The subtitle of the visual. |
| `DashboardUrl` | string | no |  | The URL of the dashboard. |

### DashboardsQAStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DataBarsOptions

- Kind: structure
- The options for data bars.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The field ID for the data bars options. |
| `PositiveColor` | string | no | pattern `^#[A-F0-9]{6}$` | The color of the positive data bar. |
| `NegativeColor` | string | no | pattern `^#[A-F0-9]{6}$` | The color of the negative data bar. |

### DataColor

- Kind: structure
- Determines the color that is applied to a particular data value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Color` | string | no | pattern `^#[A-F0-9]{6}$` | The color that is applied to the data value. |
| `DataValue` | double | no |  | The data value that the color is applied to. |

### DataColorPalette

- Kind: structure
- The theme colors that are used for data colors in charts. The colors description is a hexadecimal color code that consists of six alphanumerical characters, prefixed with `#`, for example #37BFF5.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Colors` | list<string> | no | length 0..100 | The hexadecimal codes for the colors. |
| `MinMaxGradient` | list<string> | no | length 0..100 | The minimum and maximum hexadecimal codes that describe a color gradient. |
| `EmptyFillColor` | string | no | pattern `^#[A-F0-9]{6}$` | The hexadecimal code of a color that applies to charts where a lack of data is highlighted. |

### DataLabelContent

- Kind: enum

| Value | Description |
|---|---|
| `VALUE` |  |
| `PERCENT` |  |
| `VALUE_AND_PERCENT` |  |

### DataLabelOverlap

- Kind: enum

| Value | Description |
|---|---|
| `DISABLE_OVERLAP` |  |
| `ENABLE_OVERLAP` |  |

### DataLabelPosition

- Kind: enum

| Value | Description |
|---|---|
| `INSIDE` |  |
| `OUTSIDE` |  |
| `LEFT` |  |
| `TOP` |  |
| `BOTTOM` |  |
| `RIGHT` |  |

### DataPointDrillUpDownOption

- Kind: structure
- The drill down options for data points in a dashbaord.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The status of the drill down options of data points. |

### DataPointMenuLabelOption

- Kind: structure
- The data point menu options of a dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The status of the data point menu options. |

### DataPointTooltipOption

- Kind: structure
- The data point tooltip options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The status of the data point tool tip options. |

### DataPrepAggregationFunction

- Kind: structure
- Defines the type of aggregation function to apply to data during data preparation, supporting simple and list aggregations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SimpleAggregation` | [DataPrepSimpleAggregationFunction](shapes-3.md#dataprepsimpleaggregationfunction) | no |  | A simple aggregation function such as `SUM`, `COUNT`, `AVERAGE`, `MIN`, `MAX`, `MEDIAN`, `VARIANCE`, or `STANDARD_DEVIATION`. |
| `ListAggregation` | [DataPrepListAggregationFunction](shapes-3.md#datapreplistaggregationfunction) | no |  | A list aggregation function that concatenates values from multiple rows into a single delimited string. |

### DataPrepListAggregationFunction

- Kind: structure
- An aggregation function that concatenates values from multiple rows into a single string with a specified separator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputColumnName` | string | no | length 1..128 | The name of the column containing values to be concatenated. |
| `Separator` | string | yes |  | The string used to separate values in the concatenated result. |
| `Distinct` | boolean | yes | model default `false` | Whether to include only distinct values in the concatenated result, removing duplicates. |

### DataPrepSimpleAggregationFunction

- Kind: structure
- A simple aggregation function that performs standard statistical operations on a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputColumnName` | string | no | length 1..128 | The name of the column on which to perform the aggregation function. |
| `FunctionType` | [DataPrepSimpleAggregationFunctionType](shapes-3.md#dataprepsimpleaggregationfunctiontype) | yes |  | The type of aggregation function to perform, such as `COUNT`, `SUM`, `AVERAGE`, `MIN`, `MAX`, `MEDIAN`, `VARIANCE`, or `STANDARD_DEVIATION`. |

### DataPrepSimpleAggregationFunctionType

- Kind: enum

| Value | Description |
|---|---|
| `COUNT` |  |
| `DISTINCT_COUNT` |  |
| `SUM` |  |
| `AVERAGE` |  |
| `MAX` |  |
| `MIN` |  |

### DataQAEnabledOption

- Kind: structure
- Adds Q&A capabilities to a dashboard. If no topic is linked, Dashboard Q&A uses the data values that are rendered on the dashboard. End users can use Dashboard Q&A to ask for different slices of the data that they see on the dashboard. If a topic is linked, Topic Q&A is enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The status of the Data Q&A option on the dashboard. |

### DataQnAConfigurations

- Kind: structure
- The generative Q&A settings of an embedded Quick Sight console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | The generative Q&A settings of an embedded Quick Sight console. |

### DataSetColumnIdMapping

- Kind: structure
- Maps a source column identifier to a target column identifier during transform operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceColumnId` | string | yes | length 1..256 | Source column ID. |
| `TargetColumnId` | string | yes | length 1..256 | Target column ID. |

### DataSetConfiguration

- Kind: structure
- Dataset configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Placeholder` | string | no |  | Placeholder. |
| `DataSetSchema` | [DataSetSchema](shapes-3.md#datasetschema) | no |  | Dataset schema. |
| `ColumnGroupSchemaList` | list<[ColumnGroupSchema](shapes-2.md#columngroupschema)> | no | length 0..500 | A structure containing the list of column group schemas. |

### DataSetDateComparisonFilterCondition

- Kind: structure
- A filter condition that compares date values using operators like `BEFORE`, `AFTER`, or their inclusive variants.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [DataSetDateComparisonFilterOperator](shapes-3.md#datasetdatecomparisonfilteroperator) | yes |  | The comparison operator to use, such as `BEFORE`, `BEFORE_OR_EQUALS_TO`, `AFTER`, or `AFTER_OR_EQUALS_TO`. |
| `Value` | [DataSetDateFilterValue](shapes-3.md#datasetdatefiltervalue) | no |  | The date value to compare against. |

### DataSetDateComparisonFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `BEFORE` |  |
| `BEFORE_OR_EQUALS_TO` |  |
| `AFTER` |  |
| `AFTER_OR_EQUALS_TO` |  |

### DataSetDateFilterCondition

- Kind: structure
- A filter condition for date columns, supporting both comparison and range-based filtering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | no | length 1..128 | The name of the date column to filter. |
| `ComparisonFilterCondition` | [DataSetDateComparisonFilterCondition](shapes-3.md#datasetdatecomparisonfiltercondition) | no |  | A comparison-based filter condition for the date column. |
| `RangeFilterCondition` | [DataSetDateRangeFilterCondition](shapes-3.md#datasetdaterangefiltercondition) | no |  | A range-based filter condition for the date column, filtering values between minimum and maximum dates. |

### DataSetDateFilterValue

- Kind: structure
- Represents a date value used in filter conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticValue` | timestamp | no | sensitive | A static date value used for filtering. |

### DataSetDateRangeFilterCondition

- Kind: structure
- A filter condition that filters date values within a specified range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RangeMinimum` | [DataSetDateFilterValue](shapes-3.md#datasetdatefiltervalue) | no |  | The minimum date value for the range filter. |
| `RangeMaximum` | [DataSetDateFilterValue](shapes-3.md#datasetdatefiltervalue) | no |  | The maximum date value for the range filter. |
| `IncludeMinimum` | boolean | no |  | Whether to include the minimum value in the filter range. |
| `IncludeMaximum` | boolean | no |  | Whether to include the maximum value in the filter range. |

### DataSetFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `DATASET_NAME` |  |

### DataSetIdentifierDeclaration

- Kind: structure
- A data set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 0..2048 | The identifier of the data set, typically the data set's name. |
| `DataSetArn` | string | yes |  | The Amazon Resource Name (ARN) of the data set. |

### DataSetImportMode

- Kind: enum

| Value | Description |
|---|---|
| `SPICE` |  |
| `DIRECT_QUERY` |  |

### DataSetNumericComparisonFilterCondition

- Kind: structure
- A filter condition that compares numeric values using operators like `EQUALS`, `GREATER_THAN`, or `LESS_THAN`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [DataSetNumericComparisonFilterOperator](shapes-3.md#datasetnumericcomparisonfilteroperator) | yes |  | The comparison operator to use, such as `EQUALS`, `GREATER_THAN`, `LESS_THAN`, or their variants. |
| `Value` | [DataSetNumericFilterValue](shapes-3.md#datasetnumericfiltervalue) | no |  | The numeric value to compare against. |

### DataSetNumericComparisonFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `DOES_NOT_EQUAL` |  |
| `GREATER_THAN` |  |
| `GREATER_THAN_OR_EQUALS_TO` |  |
| `LESS_THAN` |  |
| `LESS_THAN_OR_EQUALS_TO` |  |

### DataSetNumericFilterCondition

- Kind: structure
- A filter condition for numeric columns, supporting both comparison and range-based filtering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | no | length 1..128 | The name of the numeric column to filter. |
| `ComparisonFilterCondition` | [DataSetNumericComparisonFilterCondition](shapes-3.md#datasetnumericcomparisonfiltercondition) | no |  | A comparison-based filter condition for the numeric column. |
| `RangeFilterCondition` | [DataSetNumericRangeFilterCondition](shapes-3.md#datasetnumericrangefiltercondition) | no |  | A range-based filter condition for the numeric column, filtering values between minimum and maximum numbers. |

### DataSetNumericFilterValue

- Kind: structure
- Represents a numeric value used in filter conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticValue` | double | no | sensitive | A static numeric value used for filtering. |

### DataSetNumericRangeFilterCondition

- Kind: structure
- A filter condition that filters numeric values within a specified range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RangeMinimum` | [DataSetNumericFilterValue](shapes-3.md#datasetnumericfiltervalue) | no |  | The minimum numeric value for the range filter. |
| `RangeMaximum` | [DataSetNumericFilterValue](shapes-3.md#datasetnumericfiltervalue) | no |  | The maximum numeric value for the range filter. |
| `IncludeMinimum` | boolean | no |  | Whether to include the minimum value in the filter range. |
| `IncludeMaximum` | boolean | no |  | Whether to include the maximum value in the filter range. |

### DataSetReference

- Kind: structure
- Dataset reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetPlaceholder` | string | yes | pattern `\S` | Dataset placeholder. |
| `DataSetArn` | string | yes |  | Dataset Amazon Resource Name (ARN). |

### DataSetSchema

- Kind: structure
- Dataset schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnSchemaList` | list<[ColumnSchema](shapes-2.md#columnschema)> | no | length 0..500 | A structure containing the list of column schemas. |

### DataSetSearchFilter

- Kind: structure
- A filter that you apply when searching for datasets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [FilterOperator](shapes-3.md#filteroperator) | yes |  | The comparison operator that you want to use as a filter, for example `"Operator": "StringEquals"`. Valid values are `"StringEquals"` and `"StringLike"`.<br>If you set the operator value to `"StringEquals"`, you need to provide an ownership related filter in the `"NAME"` field and the arn of the user or group whose datasets you want to search in the `"Value"` field. For example, `"Name":"QUICKSIGHT_OWNER", "Operator": "StringEquals", "Value": "arn:aws:quicksight:us-east- 1:1:user/default/UserName1"`.<br>If you set the value to `"StringLike"`, you need to provide the name of the datasets you are searching for. For example, `"Name":"DATASET_NAME", "Operator": "StringLike", "Value": "Test"`. The `"StringLike"` operator only supports the `NAME` value `DATASET_NAME`. |
| `Name` | [DataSetFilterAttribute](shapes-3.md#datasetfilterattribute) | yes |  | The name of the value that you want to use as a filter, for example, `"Name": "QUICKSIGHT_OWNER"`.<br>Valid values are defined as follows:<br>- `QUICKSIGHT_VIEWER_OR_OWNER`: Provide an ARN of a user or group, and any datasets with that ARN listed as one of the dataset owners or viewers are returned. Implicit permissions from folders or groups are considered.<br>- `QUICKSIGHT_OWNER`: Provide an ARN of a user or group, and any datasets with that ARN listed as one of the owners of the dataset are returned. Implicit permissions from folders or groups are considered.<br>- `DIRECT_QUICKSIGHT_SOLE_OWNER`: Provide an ARN of a user or group, and any datasets with that ARN listed as the only owner of the dataset are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_OWNER`: Provide an ARN of a user or group, and any datasets with that ARN listed as one of the owners if the dataset are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER`: Provide an ARN of a user or group, and any datasets with that ARN listed as one of the owners or viewers of the dataset are returned. Implicit permissions from folders or groups are not considered.<br>- `DATASET_NAME`: Any datasets whose names have a substring match to this value will be returned. |
| `Value` | string | yes |  | The value of the named item, in this case `QUICKSIGHT_OWNER`, that you want to use as a filter, for example, `"Value": "arn:aws:quicksight:us-east-1:1:user/default/UserName1"`. |

### DataSetSemanticDescription

- Kind: structure
- A description structure for dataset-level semantic metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1..500; sensitive | The descriptive text for the dataset. |

### DataSetStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `ACTIVE` |  |
| `FAILED` |  |
| `DELETING` |  |

### DataSetStringComparisonFilterCondition

- Kind: structure
- A filter condition that compares string values using operators like `EQUALS`, `CONTAINS`, or `STARTS_WITH`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [DataSetStringComparisonFilterOperator](shapes-3.md#datasetstringcomparisonfilteroperator) | yes |  | The comparison operator to use, such as `EQUALS`, `CONTAINS`, `STARTS_WITH`, `ENDS_WITH`, or their negations. |
| `Value` | [DataSetStringFilterValue](shapes-3.md#datasetstringfiltervalue) | no |  | The string value to compare against. |

### DataSetStringComparisonFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `DOES_NOT_EQUAL` |  |
| `CONTAINS` |  |
| `DOES_NOT_CONTAIN` |  |
| `STARTS_WITH` |  |
| `ENDS_WITH` |  |

### DataSetStringFilterCondition

- Kind: structure
- A filter condition for string columns, supporting both comparison and list-based filtering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | no | length 1..128 | The name of the string column to filter. |
| `ComparisonFilterCondition` | [DataSetStringComparisonFilterCondition](shapes-3.md#datasetstringcomparisonfiltercondition) | no |  | A comparison-based filter condition for the string column. |
| `ListFilterCondition` | [DataSetStringListFilterCondition](shapes-3.md#datasetstringlistfiltercondition) | no |  | A list-based filter condition that includes or excludes values from a specified list. |

### DataSetStringFilterValue

- Kind: structure
- Represents a string value used in filter conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticValue` | string | no | length 0..512; sensitive | A static string value used for filtering. |

### DataSetStringListFilterCondition

- Kind: structure
- A filter condition that includes or excludes string values from a specified list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [DataSetStringListFilterOperator](shapes-3.md#datasetstringlistfilteroperator) | yes |  | The list operator to use, either `INCLUDE` to match values in the list or `EXCLUDE` to filter out values in the list. |
| `Values` | [DataSetStringListFilterValue](shapes-3.md#datasetstringlistfiltervalue) | no |  | The list of string values to include or exclude in the filter. |

### DataSetStringListFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `INCLUDE` |  |
| `EXCLUDE` |  |

### DataSetStringListFilterValue

- Kind: structure
- Represents a list of string values used in filter conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticValues` | list<string> | no | length 0..1000 | A list of static string values used for filtering. |

### DataSetUsageConfiguration

- Kind: structure
- The usage configuration to apply to child datasets that reference this dataset as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisableUseAsDirectQuerySource` | boolean | no | model default `false` | An option that controls whether a child dataset of a direct query can use this dataset as a source. |
| `DisableUseAsImportedSource` | boolean | no | model default `false` | An option that controls whether a child dataset that's stored in Quick Sight can use this dataset as a source. |

### DataSetUseAs

- Kind: enum

| Value | Description |
|---|---|
| `RLS_RULES` |  |

### DataSourceErrorInfo

- Kind: structure
- Error information for the data source creation or update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [DataSourceErrorInfoType](shapes-3.md#datasourceerrorinfotype) | no |  | Error type. |
| `Message` | string | no |  | Error message. |

### DataSourceErrorInfoType

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_DENIED` |  |
| `COPY_SOURCE_NOT_FOUND` |  |
| `TIMEOUT` |  |
| `ENGINE_VERSION_NOT_SUPPORTED` |  |
| `UNKNOWN_HOST` |  |
| `GENERIC_SQL_FAILURE` |  |
| `CONFLICT` |  |
| `UNKNOWN` |  |

### DataSourceFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `DATASOURCE_NAME` |  |

### DataSourceSearchFilter

- Kind: structure
- A filter that you apply when searching for data sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [FilterOperator](shapes-3.md#filteroperator) | yes |  | The comparison operator that you want to use as a filter, for example `"Operator": "StringEquals"`. Valid values are `"StringEquals"` and `"StringLike"`.<br>If you set the operator value to `"StringEquals"`, you need to provide an ownership related filter in the `"NAME"` field and the arn of the user or group whose data sources you want to search in the `"Value"` field. For example, `"Name":"DIRECT_QUICKSIGHT_OWNER", "Operator": "StringEquals", "Value": "arn:aws:quicksight:us-east-1:1:user/default/UserName1"`.<br>If you set the value to `"StringLike"`, you need to provide the name of the data sources you are searching for. For example, `"Name":"DATASOURCE_NAME", "Operator": "StringLike", "Value": "Test"`. The `"StringLike"` operator only supports the `NAME` value `DATASOURCE_NAME`. |
| `Name` | [DataSourceFilterAttribute](shapes-3.md#datasourcefilterattribute) | yes |  | The name of the value that you want to use as a filter, for example, `"Name": "DIRECT_QUICKSIGHT_OWNER"`.<br>Valid values are defined as follows:<br>- `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER`: Provide an ARN of a user or group, and any data sources with that ARN listed as one of the owners or viewers of the data sources are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_OWNER`: Provide an ARN of a user or group, and any data sources with that ARN listed as one of the owners if the data source are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_SOLE_OWNER`: Provide an ARN of a user or group, and any data sources with that ARN listed as the only owner of the data source are returned. Implicit permissions from folders or groups are not considered.<br>- `DATASOURCE_NAME`: Any data sources whose names have a substring match to the provided value are returned. |
| `Value` | string | yes |  | The value of the named item, for example `DIRECT_QUICKSIGHT_OWNER`, that you want to use as a filter, for example, `"Value": "arn:aws:quicksight:us-east-1:1:user/default/UserName1"`. |

### DataSourceSummary

- Kind: structure
- A `DataSourceSummary` object that returns a summary of a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The arn of the datasource. |
| `DataSourceId` | string | no |  | The unique ID of the data source. |
| `Name` | string | no | length 1..128 | The name of the data source. |
| `Type` | [DataSourceType](shapes-3.md#datasourcetype) | no |  | The type of the data source. |
| `CreatedTime` | timestamp | no |  | The date and time that the data source was created. This value is expressed in MM-DD-YYYY HH:MM:SS format. |
| `LastUpdatedTime` | timestamp | no |  | The date and time the data source was last updated. This value is expressed in MM-DD-YYYY HH:MM:SS format. |

### DataSourceType

- Kind: enum

| Value | Description |
|---|---|
| `ADOBE_ANALYTICS` |  |
| `AMAZON_ELASTICSEARCH` |  |
| `ATHENA` |  |
| `AURORA` |  |
| `AURORA_POSTGRESQL` |  |
| `AWS_IOT_ANALYTICS` |  |
| `GITHUB` |  |
| `JIRA` |  |
| `MARIADB` |  |
| `MYSQL` |  |
| `ORACLE` |  |
| `POSTGRESQL` |  |
| `PRESTO` |  |
| `REDSHIFT` |  |
| `S3` |  |
| `S3_TABLES` |  |
| `SALESFORCE` |  |
| `SERVICENOW` |  |
| `SNOWFLAKE` |  |
| `SPARK` |  |
| `SQLSERVER` |  |
| `TERADATA` |  |
| `TWITTER` |  |
| `TIMESTREAM` |  |
| `AMAZON_OPENSEARCH` |  |
| `EXASOL` |  |
| `DATABRICKS` |  |
| `STARBURST` |  |
| `TRINO` |  |
| `BIGQUERY` |  |
| `GOOGLESHEETS` |  |
| `GOOGLE_DRIVE` |  |
| `CONFLUENCE` |  |
| `SHAREPOINT` |  |
| `ONE_DRIVE` |  |
| `WEB_CRAWLER` |  |
| `S3_KNOWLEDGE_BASE` |  |
| `QBUSINESS` |  |

### DataStoriesConfigurations

- Kind: structure
- The data story settings of an embedded Quick Sight console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | The data story settings of an embedded Quick Sight console. |

### DataStoriesSharingOption

- Kind: structure
- Executive summary option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | Availability status. |

### DatasetParameterValueType

- Kind: enum
- The value type of the parameter. The value type is used to validate the parameter before it is evaluated.

| Value | Description |
|---|---|
| `MULTI_VALUED` |  |
| `SINGLE_VALUED` |  |

### DateAggregationFunction

- Kind: enum

| Value | Description |
|---|---|
| `COUNT` |  |
| `DISTINCT_COUNT` |  |
| `MIN` |  |
| `MAX` |  |

### DateTimeDatasetParameterDefaultValues

- Kind: structure
- The default values of a date time parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticValues` | list<timestamp> | no | length 1..32 | A list of static default values for a given date time parameter. |

### DateTimeParameter

- Kind: structure
- A date-time parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `\S` | A display name for the date-time parameter. |
| `Values` | list<timestamp> | yes |  | The values for the date-time parameter. |

### DayOfTheWeek

- Kind: enum

| Value | Description |
|---|---|
| `SUNDAY` |  |
| `MONDAY` |  |
| `TUESDAY` |  |
| `WEDNESDAY` |  |
| `THURSDAY` |  |
| `FRIDAY` |  |
| `SATURDAY` |  |

### DayOfWeek

- Kind: enum

| Value | Description |
|---|---|
| `SUNDAY` |  |
| `MONDAY` |  |
| `TUESDAY` |  |
| `WEDNESDAY` |  |
| `THURSDAY` |  |
| `FRIDAY` |  |
| `SATURDAY` |  |

### DecalPatternType

- Kind: enum

| Value | Description |
|---|---|
| `SOLID` |  |
| `DIAGONAL_MEDIUM` |  |
| `CIRCLE_MEDIUM` |  |
| `DIAMOND_GRID_MEDIUM` |  |
| `CHECKERBOARD_MEDIUM` |  |
| `TRIANGLE_MEDIUM` |  |
| `DIAGONAL_OPPOSITE_MEDIUM` |  |
| `DIAMOND_MEDIUM` |  |
| `DIAGONAL_LARGE` |  |
| `CIRCLE_LARGE` |  |
| `DIAMOND_GRID_LARGE` |  |
| `CHECKERBOARD_LARGE` |  |
| `TRIANGLE_LARGE` |  |
| `DIAGONAL_OPPOSITE_LARGE` |  |
| `DIAMOND_LARGE` |  |
| `DIAGONAL_SMALL` |  |
| `CIRCLE_SMALL` |  |
| `DIAMOND_GRID_SMALL` |  |
| `CHECKERBOARD_SMALL` |  |
| `TRIANGLE_SMALL` |  |
| `DIAGONAL_OPPOSITE_SMALL` |  |
| `DIAMOND_SMALL` |  |

### DecalStyleType

- Kind: enum

| Value | Description |
|---|---|
| `Manual` |  |
| `Auto` |  |

### DecimalDatasetParameter

- Kind: structure
- A decimal parameter for a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | An identifier for the decimal parameter created in the dataset. |
| `Name` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the decimal parameter that is created in the dataset. |
| `ValueType` | [DatasetParameterValueType](shapes-3.md#datasetparametervaluetype) | yes |  | The value type of the dataset parameter. Valid values are `single value` or `multi value`. |
| `DefaultValues` | [DecimalDatasetParameterDefaultValues](shapes-3.md#decimaldatasetparameterdefaultvalues) | no |  | A list of default values for a given decimal parameter. This structure only accepts static values. |

### DecimalDatasetParameterDefaultValues

- Kind: structure
- The default values of a decimal parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticValues` | list<double> | no | length 1..32 | A list of static default values for a given decimal parameter. |

### DecimalDefaultValues

- Kind: structure
- The default values of the `DecimalParameterDeclaration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamicValue` | [DynamicDefaultValue](shapes-3.md#dynamicdefaultvalue) | no |  | The dynamic value of the `DecimalDefaultValues`. Different defaults are displayed according to users, groups, and values mapping. |
| `StaticValues` | list<double> | no | length 0..50000 | The static values of the `DecimalDefaultValues`. |

### DecimalParameter

- Kind: structure
- A decimal parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `\S` | A display name for the decimal parameter. |
| `Values` | list<double> | yes |  | The values for the decimal parameter. |

### DecimalPlacesConfiguration

- Kind: structure
- The option that determines the decimal places configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DecimalPlaces` | long | yes | range 0..20 | The values of the decimal places. |

### DefaultAggregation

- Kind: enum

| Value | Description |
|---|---|
| `SUM` |  |
| `MAX` |  |
| `MIN` |  |
| `COUNT` |  |
| `DISTINCT_COUNT` |  |
| `AVERAGE` |  |
| `MEDIAN` |  |
| `STDEV` |  |
| `STDEVP` |  |
| `VAR` |  |
| `VARP` |  |

### DefaultCategoryEffect

- Kind: enum
- The default effect that Amazon Quick applies to capabilities in a governed category when you do not explicitly list those capabilities in `Capabilities`. Valid values:<br>- `DENY_BY_DEFAULT` – Amazon Quick denies any capability access in the given category that the profile does not explicitly set to `ALLOW`.

| Value | Description |
|---|---|
| `DENY_BY_DEFAULT` |  |

### DestinationTable

- Kind: structure
- Defines a destination table in data preparation that receives the final transformed data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for the destination table. |
| `Source` | [DestinationTableSource](shapes-3.md#destinationtablesource) | yes |  | The source configuration that specifies which transform operation provides data to this destination table. |

### DestinationTableSource

- Kind: structure
- Specifies the source of data for a destination table, including the transform operation and column mappings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformOperationId` | string | yes | length 1..64; pattern `^[0-9a-zA-Z-]*$` | The identifier of the transform operation that provides data to the destination table. |

### DigitGroupingStyle

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `LAKHS` |  |

### DisplayFormat

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `PERCENT` |  |
| `CURRENCY` |  |
| `NUMBER` |  |
| `DATE` |  |
| `STRING` |  |

### DlpAction

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `WARN` |  |
| `BLOCK` |  |

### DlpProviderType

- Kind: enum

| Value | Description |
|---|---|
| `MICROSOFT_PURVIEW` |  |

### DlpSettingStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### DlpSettingSummary

- Kind: structure
- A summary of a DLP setting returned by list operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DlpSettingId` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the DLP setting. |
| `Name` | string | yes | length 1..255; pattern `^[A-Za-z0-9](?:[\w- &]*[A-Za-z0-9])?$` | The display name of the DLP setting. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the DLP setting. |
| `Status` | [DlpSettingStatus](shapes-3.md#dlpsettingstatus) | yes |  | The status of the DLP setting. Valid values are `ACTIVE` and `INACTIVE`. |
| `ProviderType` | [DlpProviderType](shapes-3.md#dlpprovidertype) | yes |  | The type of external DLP provider used for sensitivity label classification. |
| `CreatedAt` | timestamp | yes |  | The date and time that the DLP setting was created, in ISO 8601 format. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the DLP setting was most recently updated, in ISO 8601 format. |

### DomainNotWhitelistedException

- Kind: structure (error, client, HTTP 403)
- The domain specified isn't on the allow list. All domains for embedded dashboards must be added to the approved list by an Amazon Quick Suite admin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### DynamicDefaultValue

- Kind: structure
- Defines different defaults to the users or groups based on mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserNameColumn` | [ColumnIdentifier](shapes-2.md#columnidentifier) | no |  | The column that contains the username. |
| `GroupNameColumn` | [ColumnIdentifier](shapes-2.md#columnidentifier) | no |  | The column that contains the group name. |
| `DefaultValueColumn` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that contains the default value of each user or group. |

### Edition

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `ENTERPRISE` |  |
| `ENTERPRISE_AND_Q` |  |

### EmbeddingIdentityType

- Kind: enum

| Value | Description |
|---|---|
| `IAM` |  |
| `QUICKSIGHT` |  |
| `ANONYMOUS` |  |

### Entity

- Kind: structure
- An object, structure, or sub-structure of an analysis, template, or dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | pattern `\S` | The hierarchical path of the entity within the analysis, template, or dashboard definition tree. |

### ExasolParameters

- Kind: structure
- The required parameters for connecting to an Exasol data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | The hostname or IP address of the Exasol data source. |
| `Port` | integer | yes | range 1..65535 | The port for the Exasol data source. |

### ExceptionResourceType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `GROUP` |  |
| `NAMESPACE` |  |
| `ACCOUNT_SETTINGS` |  |
| `IAMPOLICY_ASSIGNMENT` |  |
| `DATA_SOURCE` |  |
| `DATA_SET` |  |
| `VPC_CONNECTION` |  |
| `INGESTION` |  |

### ExecutiveSummaryConfigurations

- Kind: structure
- The executive summary settings of an embedded Quick Sight console or dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | The executive summary settings of an embedded Quick Sight console or dashboard. |

### ExecutiveSummaryOption

- Kind: structure
- Data stories sharing option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | Availability status. |

### ExportHiddenFieldsOption

- Kind: structure
- Determines if hidden fields are included in an exported dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The status of the export hidden fields options of a dashbaord. |

### ExportToCSVOption

- Kind: structure
- Export to .csv option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | Availability status. |

### ExportWithHiddenFieldsOption

- Kind: structure
- Determines whether or not hidden fields are visible on exported dashbaords.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The status of the export with hidden fields options. |

### ExternalIdpConfidentialAuthCodeAuthorizingConfig

- Kind: structure
- The configuration for an external OpenID Connect IdP that uses the authorization code flow with a confidential client. Client secret values are never included.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..256 | The OAuth 2.0 client ID. |
| `IssuerUrl` | string | yes | length 1..2048; pattern `^https?://[-a-zA-Z0-9+&@/%=~_\|!:,.;]*[-a-zA-Z0-9+&@/%=~_\|]$` | The issuer URL of the external OpenID Connect IdP. |
| `ClientSecrets` | list<[ExternalIdpConfidentialClientSecret](shapes-3.md#externalidpconfidentialclientsecret)> | no | length 1..2 | The client secrets of the confidential client, with the Amazon Web Services Secrets Manager ARN for each Region. Secret values are never included. |

### ExternalIdpConfidentialAuthCodeAuthorizingConfigSummary

- Kind: structure
- A summary of the configuration for an external OpenID Connect IdP that uses a confidential client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..256 | The OAuth 2.0 client ID. |
| `IssuerUrl` | string | yes | length 1..2048; pattern `^https?://[-a-zA-Z0-9+&@/%=~_\|!:,.;]*[-a-zA-Z0-9+&@/%=~_\|]$` | The issuer URL of the external OpenID Connect IdP. |

### ExternalIdpConfidentialAuthCodeAuthorizingConfigUpdateInput

- Kind: structure
- The external IdP settings to update for a confidential client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..256 | The OAuth 2.0 client ID. |
| `IssuerUrl` | string | yes | length 1..2048; pattern `^https?://[-a-zA-Z0-9+&@/%=~_\|!:,.;]*[-a-zA-Z0-9+&@/%=~_\|]$` | The issuer URL of the external OpenID Connect IdP. |

### ExternalIdpConfidentialClientSecret

- Kind: structure
- A client secret of a confidential external IdP client. Secret values are never included.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientSecretId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the client secret. |
| `RegionalSecretManagerArns` | map<string, string> | no | length 1..10 | The ARN of the Amazon Web Services Secrets Manager secret that holds the client secret, for each Region. |
| `CreatedAt` | timestamp | yes |  | The time when the client secret was created. |
| `UpdatedAt` | timestamp | no |  | The time when the secret's Region ARNs were last updated. This value is present only after you call `UpdateAccessControlApplicationSecret`. |
| `Description` | string | no | length 1..256; pattern `^[A-Za-z0-9 _.,!?\-]*$` | The description of the client secret. |

### ExternalIdpPublicAuthCodeAuthorizingConfig

- Kind: structure
- The configuration for an external OpenID Connect IdP that uses the authorization code flow with PKCE and a public client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..256 | The OAuth 2.0 client ID. |
| `IssuerUrl` | string | yes | length 1..2048; pattern `^https?://[-a-zA-Z0-9+&@/%=~_\|!:,.;]*[-a-zA-Z0-9+&@/%=~_\|]$` | The issuer URL of the external OpenID Connect IdP. |

### FMKBParameters

- Kind: structure
- The connection parameters for a fully managed knowledge base data source. Provide these parameters in the `DataSourceParameters` object when you create or update a data source that uses a fully managed knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseArn` | string | yes | length 47..128; pattern `^arn:aws(-cn\|-us-gov)?:bedrock:[a-zA-Z0-9-]*:[0-9]{12}:knowledge-base/[0-9a-zA-Z]+$` | The Amazon Resource Name (ARN) of the Amazon Bedrock knowledge base. |
| `LinkedDataSourceIds` | list<string> | no | length 0..5 | The IDs of the linked data sources. |

### FailedKeyRegistrationEntry

- Kind: structure
- An entry that appears when a `KeyRegistration` update to Quick Sight fails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | no |  | The ARN of the KMS key that failed to update. |
| `Message` | string | yes | pattern `\S` | A message that provides information about why a `FailedKeyRegistrationEntry` error occurred. |
| `StatusCode` | integer | yes | model default `0` | The HTTP status of a `FailedKeyRegistrationEntry` error. |
| `SenderFault` | boolean | yes | model default `false` | A boolean that indicates whether a `FailedKeyRegistrationEntry` resulted from user error. If the value of this property is `True`, the error was caused by user error. If the value of this property is `False`, the error occurred on the backend. If your job continues fail and with a `False` `SenderFault` value, contact Amazon Web Services Support. |

### FailedToUpdateAssociation

- Kind: structure
- Information about a per-ARN failure when updating agent associations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The ARN that could not be added or removed. |
| `ErrorMessage` | string | no |  | A description of the failure. |
| `ErrorCode` | string | no |  | The error code for the failure. |

### FieldFolder

- Kind: structure
- A FieldFolder element is a folder that contains fields and nested subfolders.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..500 | The description for a field folder. |
| `columns` | list<string> | no | length 0..5000 | A folder has a list of columns. A column can only be in one folder. |

### FieldName

- Kind: enum

| Value | Description |
|---|---|
| `assetName` |  |
| `assetDescription` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |

### FileFormat

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `TSV` |  |
| `CLF` |  |
| `ELF` |  |
| `XLSX` |  |
| `JSON` |  |

### FilterClass

- Kind: enum

| Value | Description |
|---|---|
| `ENFORCED_VALUE_FILTER` |  |
| `CONDITIONAL_VALUE_FILTER` |  |
| `NAMED_VALUE_FILTER` |  |
| `DASHBOARD_DEFAULT_FILTER` |  |

### FilterCrossSheetControl

- Kind: structure
- A control from a filter that is scoped across more than one sheet. This represents your filter control on a sheet

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterControlId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the `FilterCrossSheetControl`. |
| `SourceFilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The source filter ID of the `FilterCrossSheetControl`. |
| `CascadingControlConfiguration` | [CascadingControlConfiguration](shapes-2.md#cascadingcontrolconfiguration) | no |  | The values that are displayed in a control can be configured to only show values that are valid based on what's selected in other controls. |

### FilterListConfiguration

- Kind: structure
- A list of filter configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchOperator` | [CategoryFilterMatchOperator](shapes-2.md#categoryfiltermatchoperator) | yes |  | The match operator that is used to determine if a filter should be applied. |
| `CategoryValues` | list<string> | no | length 0..100000 | The list of category values for the filter. |
| `SelectAllOptions` | [CategoryFilterSelectAllOptions](shapes-2.md#categoryfilterselectalloptions) | no |  | Select all of the values. Null is not the assigned value of select all.<br>- `FILTER_ALL_VALUES` |
| `NullOption` | [FilterNullOption](shapes-3.md#filternulloption) | no |  | This option determines how null values should be treated when filtering data.<br>- `ALL_VALUES`: Include null values in filtered results.<br>- `NULLS_ONLY`: Only include null values in filtered results.<br>- `NON_NULLS_ONLY`: Exclude null values from filtered results. |

### FilterNullOption

- Kind: enum

| Value | Description |
|---|---|
| `ALL_VALUES` |  |
| `NULLS_ONLY` |  |
| `NON_NULLS_ONLY` |  |

### FilterOperation

- Kind: structure
- A transform operation that filters rows based on a condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionExpression` | string | no | length 1..4096; sensitive | An expression that must evaluate to a Boolean value. Rows for which the expression evaluates to true are kept in the dataset. |
| `StringFilterCondition` | [DataSetStringFilterCondition](shapes-3.md#datasetstringfiltercondition) | no |  | A string-based filter condition within a filter operation. |
| `NumericFilterCondition` | [DataSetNumericFilterCondition](shapes-3.md#datasetnumericfiltercondition) | no |  | A numeric-based filter condition within a filter operation. |
| `DateFilterCondition` | [DataSetDateFilterCondition](shapes-3.md#datasetdatefiltercondition) | no |  | A date-based filter condition within a filter operation. |

### FilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `StringEquals` |  |
| `StringLike` |  |

### FilterSelectableValues

- Kind: structure
- A list of selectable values that are used in a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | no | length 0..50000 | The values that are used in the `FilterSelectableValues`. |

### FilterVisualScope

- Kind: enum

| Value | Description |
|---|---|
| `ALL_VISUALS` |  |
| `SELECTED_VISUALS` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
