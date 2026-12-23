---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 12/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L21945-L21958 (shape `DashboardCustomizationVisualOptions`, lines 21945-21958 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#DashboardCustomizationVisualOptions": {
      "type": "structure",
      "members": {
        "FieldsConfiguration": {
          "target": "com.amazonaws.quicksight#VisualCustomizationFieldsConfiguration",
          "traits": {
            "smithy.api#documentation": "<p>The configuration that controls field customization options available to dashboard readers for a visual.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The options that define customizations available to dashboard readers for a specific visual</p>"
      }
    },
```

## Options / Props

### AssetBundleImportJobDataSourceOverrideParameters

- Kind: structure
- The override parameters for a single data source that is being imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceId` | string | yes |  | The ID of the data source to apply overrides to. |
| `Name` | string | no | length 1..128 | A new name for the data source. |
| `DataSourceParameters` | [DataSourceParameters](shapes-12.md#datasourceparameters) | no |  |  |
| `VpcConnectionProperties` | [VpcConnectionProperties](shapes-12.md#vpcconnectionproperties) | no |  |  |
| `SslProperties` | [SslProperties](shapes-8.md#sslproperties) | no |  |  |
| `Credentials` | [AssetBundleImportJobDataSourceCredentials](shapes-1.md#assetbundleimportjobdatasourcecredentials) | no |  | An optional structure that provides the credentials to be used to create the imported data source. |

### AssetBundleImportJobOverrideParameters

- Kind: structure
- A list of overrides that modify the asset bundle resource configuration before the resource is imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdOverrideConfiguration` | [AssetBundleImportJobResourceIdOverrideConfiguration](shapes-1.md#assetbundleimportjobresourceidoverrideconfiguration) | no |  | An optional structure that configures resource ID overrides to be applied within the import job. |
| `VPCConnections` | list<[AssetBundleImportJobVPCConnectionOverrideParameters](shapes-1.md#assetbundleimportjobvpcconnectionoverrideparameters)> | no | length 1..50 | A list of overrides for any `VPCConnection` resources that are present in the asset bundle that is imported. |
| `RefreshSchedules` | list<[AssetBundleImportJobRefreshScheduleOverrideParameters](shapes-1.md#assetbundleimportjobrefreshscheduleoverrideparameters)> | no | length 1..50 | A list of overrides for any `RefreshSchedule` resources that are present in the asset bundle that is imported. |
| `DataSources` | list<[AssetBundleImportJobDataSourceOverrideParameters](shapes-12.md#assetbundleimportjobdatasourceoverrideparameters)> | no | length 1..50 | A list of overrides for any `DataSource` resources that are present in the asset bundle that is imported. |
| `DataSets` | list<[AssetBundleImportJobDataSetOverrideParameters](shapes-6.md#assetbundleimportjobdatasetoverrideparameters)> | no | length 1..50 | A list of overrides for any `DataSet` resources that are present in the asset bundle that is imported. |
| `Themes` | list<[AssetBundleImportJobThemeOverrideParameters](shapes-1.md#assetbundleimportjobthemeoverrideparameters)> | no | length 1..50 | A list of overrides for any `Theme` resources that are present in the asset bundle that is imported. |
| `Analyses` | list<[AssetBundleImportJobAnalysisOverrideParameters](shapes-1.md#assetbundleimportjobanalysisoverrideparameters)> | no | length 1..50 | A list of overrides for any `Analysis` resources that are present in the asset bundle that is imported. |
| `Dashboards` | list<[AssetBundleImportJobDashboardOverrideParameters](shapes-1.md#assetbundleimportjobdashboardoverrideparameters)> | no | length 1..50 | A list of overrides for any `Dashboard` resources that are present in the asset bundle that is imported. |
| `Folders` | list<[AssetBundleImportJobFolderOverrideParameters](shapes-1.md#assetbundleimportjobfolderoverrideparameters)> | no | length 1..50 | A list of overrides for any `Folder` resources that are present in the asset bundle that is imported. |
| `TopicsV2` | list<[AssetBundleImportJobTopicV2OverrideParameters](shapes-1.md#assetbundleimportjobtopicv2overrideparameters)> | no | length 1..50 | A list of overrides for any `Topic` resources that are present in the asset bundle that is imported. |

### AssetOptions

- Kind: structure
- An array of analysis level configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timezone` | string | no |  | Determines the timezone for the analysis. |
| `WeekStart` | [DayOfTheWeek](shapes-3.md#dayoftheweek) | no |  | Determines the week start day for an analysis. |
| `QBusinessInsightsStatus` | [QBusinessInsightsStatus](shapes-6.md#qbusinessinsightsstatus) | no |  | Determines whether insight summaries from Amazon Q Business are allowed in Dashboard Q&A. |
| `ExcludedDataSetArns` | list<string> | no | length 0..100 | A list of dataset ARNS to exclude from Dashboard Q&A. |
| `CustomActionDefaults` | [VisualCustomActionDefaults](shapes-12.md#visualcustomactiondefaults) | no |  | A list of visual custom actions for the analysis. |
| `VisualMessages` | [VisualMessages](shapes-12.md#visualmessages) | no |  | The configuration options for the messages that are displayed on visuals in the analysis. |

### AxisDisplayOptions

- Kind: structure
- The display options for the axis label.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TickLabelOptions` | [AxisTickLabelOptions](shapes-10.md#axisticklabeloptions) | no |  | The tick label options of an axis. |
| `AxisLineVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not the axis line is visible. |
| `GridLineVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not the grid line is visible. |
| `DataOptions` | [AxisDataOptions](shapes-10.md#axisdataoptions) | no |  | The data options for an axis. |
| `ScrollbarOptions` | [ScrollBarOptions](shapes-12.md#scrollbaroptions) | no |  | The scroll bar options for an axis. |
| `AxisOffset` | string | no |  | The offset value that determines the starting placement of the axis within a visual's bounds. |

### BarChartConfiguration

- Kind: structure
- The configuration of a `BarChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [BarChartFieldWells](shapes-11.md#barchartfieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [BarChartSortConfiguration](shapes-7.md#barchartsortconfiguration) | no |  | The sort configuration of a `BarChartVisual`. |
| `Orientation` | [BarChartOrientation](shapes-1.md#barchartorientation) | no |  | The orientation of the bars in a bar chart visual. There are two valid values in this structure:<br>- `HORIZONTAL`: Used for charts that have horizontal bars. Visuals that use this value are horizontal bar charts, horizontal stacked bar charts, and horizontal stacked 100% bar charts.<br>- `VERTICAL`: Used for charts that have vertical bars. Visuals that use this value are vertical bar charts, vertical stacked bar charts, and vertical stacked 100% bar charts. |
| `BarsArrangement` | [BarsArrangement](shapes-1.md#barsarrangement) | no |  | Determines the arrangement of the bars. The orientation and arrangement of bars determine the type of bar that is used in the visual. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The palette (chart color) display setup of the visual. |
| `SmallMultiplesOptions` | [SmallMultiplesOptions](shapes-11.md#smallmultiplesoptions) | no |  | The small multiples setup for the visual. |
| `CategoryAxis` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The label display options (grid line, range, scale, axis step) for bar chart category. |
| `CategoryLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility and sort icon visibility) for a bar chart. |
| `ValueAxis` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The label display options (grid line, range, scale, axis step) for a bar chart value. |
| `ValueLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility and sort icon visibility) for a bar chart value. |
| `ColorLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility and sort icon visibility) for a color that is used in a bar chart. |
| `DefaultSeriesSettings` | [BarChartDefaultSeriesSettings](shapes-10.md#barchartdefaultseriessettings) | no |  | The options that determine the default presentation of all bar series in `BarChartVisual`. |
| `Series` | list<[BarSeriesItem](shapes-10.md#barseriesitem)> | no | length 0..2000 | The series item configuration of a `BarChartVisual`. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend display setup of the visual. |
| `DataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The options that determine if visual data labels are displayed. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip display setup of the visual. |
| `ReferenceLines` | list<[ReferenceLine](shapes-12.md#referenceline)> | no | length 0..20 | The reference line setup of the visual. |
| `ContributionAnalysisDefaults` | list<[ContributionAnalysisDefault](shapes-2.md#contributionanalysisdefault)> | no | length 1..200 | The contribution analysis (anomaly configuration) setup of the visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### BoxPlotChartConfiguration

- Kind: structure
- The configuration of a `BoxPlotVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [BoxPlotFieldWells](shapes-11.md#boxplotfieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [BoxPlotSortConfiguration](shapes-7.md#boxplotsortconfiguration) | no |  | The sort configuration of a `BoxPlotVisual`. |
| `BoxPlotOptions` | [BoxPlotOptions](shapes-10.md#boxplotoptions) | no |  | The box plot chart options for a box plot visual |
| `CategoryAxis` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The label display options (grid line, range, scale, axis step) of a box plot category. |
| `CategoryLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility and sort Icon visibility) of a box plot category. |
| `PrimaryYAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The label display options (grid line, range, scale, axis step) of a box plot category. |
| `PrimaryYAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility and sort icon visibility) of a box plot value. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  |  |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip display setup of the visual. |
| `ReferenceLines` | list<[ReferenceLine](shapes-12.md#referenceline)> | no | length 0..20 | The reference line setup of the visual. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The palette (chart color) display setup of the visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### Computation

- Kind: structure
- The computation union that is used in an insight visual.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopBottomRanked` | [TopBottomRankedComputation](shapes-12.md#topbottomrankedcomputation) | no |  | The top ranked and bottom ranked computation configuration. |
| `TopBottomMovers` | [TopBottomMoversComputation](shapes-12.md#topbottommoverscomputation) | no |  | The top movers and bottom movers computation configuration. |
| `TotalAggregation` | [TotalAggregationComputation](shapes-12.md#totalaggregationcomputation) | no |  | The total aggregation computation configuration. |
| `MaximumMinimum` | [MaximumMinimumComputation](shapes-11.md#maximumminimumcomputation) | no |  | The maximum and minimum computation configuration. |
| `MetricComparison` | [MetricComparisonComputation](shapes-11.md#metriccomparisoncomputation) | no |  | The metric comparison computation configuration. |
| `PeriodOverPeriod` | [PeriodOverPeriodComputation](shapes-11.md#periodoverperiodcomputation) | no |  | The period over period computation configuration. |
| `PeriodToDate` | [PeriodToDateComputation](shapes-11.md#periodtodatecomputation) | no |  | The period to `DataSetIdentifier` computation configuration. |
| `GrowthRate` | [GrowthRateComputation](shapes-11.md#growthratecomputation) | no |  | The growth rate computation configuration. |
| `UniqueValues` | [UniqueValuesComputation](shapes-12.md#uniquevaluescomputation) | no |  | The unique values computation configuration. |
| `Forecast` | [ForecastComputation](shapes-11.md#forecastcomputation) | no |  | The forecast computation configuration. |

### CreateTopicReviewedAnswer

- Kind: structure
- The definition for a `CreateTopicReviewedAnswer`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnswerId` | string | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The answer ID for the `CreateTopicReviewedAnswer`. |
| `DatasetArn` | string | yes |  | The Dataset arn for the `CreateTopicReviewedAnswer`. |
| `Question` | string | yes | length 0..256; sensitive | The Question to be created. |
| `Mir` | [TopicIR](shapes-12.md#topicir) | no |  | The Mir for the `CreateTopicReviewedAnswer`. |
| `PrimaryVisual` | [TopicVisual](shapes-12.md#topicvisual) | no |  | The `PrimaryVisual` for the `CreateTopicReviewedAnswer`. |
| `Template` | [TopicTemplate](shapes-9.md#topictemplate) | no |  | The template for the `CreateTopicReviewedAnswer`. |

### CredentialPair

- Kind: structure
- The combination of user name and password that are used as credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | yes | length 1..64 | User name. |
| `Password` | string | yes | length 1..1024 | Password. |
| `AlternateDataSourceParameters` | list<[DataSourceParameters](shapes-12.md#datasourceparameters)> | no | length 1..50 | A set of alternate data source parameters that you want to share for these credentials. The credentials are applied in tandem with the data source parameters when you copy a data source by using a create or update request. The API operation compares the `DataSourceParameters` structure that's in the request with the structures in the `AlternateDataSourceParameters` allow list. If the structures are an exact match, the request is allowed to use the new data source with the existing credentials. If the `AlternateDataSourceParameters` list is null, the `DataSourceParameters` originally used with these `Credentials` is automatically allowed. |

### CustomContentConfiguration

- Kind: structure
- The configuration of a `CustomContentVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentUrl` | string | no | length 1..2048 | The input URL that links to the custom content that you want in the custom visual. |
| `ContentType` | [CustomContentType](shapes-2.md#customcontenttype) | no |  | The content type of the custom content visual. You can use this to have the visual render as an image. |
| `ImageScaling` | [CustomContentImageScalingConfiguration](shapes-2.md#customcontentimagescalingconfiguration) | no |  | The sizing options for the size of the custom content visual. This structure is required when the `ContentType` of the visual is `'IMAGE'`. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### DashboardCustomizationVisualOptions

- Kind: structure
- The options that define customizations available to dashboard readers for a specific visual

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldsConfiguration` | [VisualCustomizationFieldsConfiguration](shapes-12.md#visualcustomizationfieldsconfiguration) | no |  | The configuration that controls field customization options available to dashboard readers for a visual. |

### DashboardPublishOptions

- Kind: structure
- Dashboard publish options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdHocFilteringOption` | [AdHocFilteringOption](shapes-13.md#adhocfilteringoption) | no |  | Ad hoc (one-time) filtering option. |
| `ExportToCSVOption` | [ExportToCSVOption](shapes-3.md#exporttocsvoption) | no |  | Export to .csv option. |
| `SheetControlsOption` | [SheetControlsOption](shapes-7.md#sheetcontrolsoption) | no |  | Sheet controls option. |
| `VisualPublishOptions` | [DashboardVisualPublishOptions](shapes-3.md#dashboardvisualpublishoptions) | no | deprecated: VisualPublishOptions property will reach its end of standard support in a future release. To perform this action, use ExportWithHiddenFields. | The visual publish options of a visual in a dashboard. |
| `SheetLayoutElementMaximizationOption` | [SheetLayoutElementMaximizationOption](shapes-7.md#sheetlayoutelementmaximizationoption) | no |  | The sheet layout maximization options of a dashbaord. |
| `VisualMenuOption` | [VisualMenuOption](shapes-12.md#visualmenuoption) | no |  | The menu options of a visual in a dashboard. |
| `VisualAxisSortOption` | [VisualAxisSortOption](shapes-12.md#visualaxissortoption) | no |  | The axis sort options of a dashboard. |
| `ExportWithHiddenFieldsOption` | [ExportWithHiddenFieldsOption](shapes-3.md#exportwithhiddenfieldsoption) | no |  | Determines if hidden fields are exported with a dashboard. |
| `DataPointDrillUpDownOption` | [DataPointDrillUpDownOption](shapes-3.md#datapointdrillupdownoption) | no |  | The drill-down options of data points in a dashboard. |
| `DataPointMenuLabelOption` | [DataPointMenuLabelOption](shapes-3.md#datapointmenulabeloption) | no |  | The data point menu label options of a dashboard. |
| `DataPointTooltipOption` | [DataPointTooltipOption](shapes-3.md#datapointtooltipoption) | no |  | The data point tool tip options of a dashboard. |
| `DataQAEnabledOption` | [DataQAEnabledOption](shapes-3.md#dataqaenabledoption) | no |  | Adds Q&A capabilities to an Quick Sight dashboard. If no topic is linked, Dashboard Q&A uses the data values that are rendered on the dashboard. End users can use Dashboard Q&A to ask for different slices of the data that they see on the dashboard. If a topic is linked, Topic Q&A is used. |
| `QuickSuiteActionsOption` | [QuickSuiteActionsOption](shapes-6.md#quicksuiteactionsoption) | no |  | Determines if Actions in Amazon Quick Suite are enabled in a dashboard. |
| `ExecutiveSummaryOption` | [ExecutiveSummaryOption](shapes-3.md#executivesummaryoption) | no |  | Executive summary option. |
| `DataStoriesSharingOption` | [DataStoriesSharingOption](shapes-3.md#datastoriessharingoption) | no |  | Data stories sharing option. |

### DataSource

- Kind: structure
- The structure of a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the data source. |
| `DataSourceId` | string | no |  | The ID of the data source. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | no | length 1..128 | A display name for the data source. |
| `Type` | [DataSourceType](shapes-3.md#datasourcetype) | no |  | The type of the data source. This type indicates which database engine the data source connects to. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | The HTTP status of the request. |
| `CreatedTime` | timestamp | no |  | The time that this data source was created. |
| `LastUpdatedTime` | timestamp | no |  | The last time that this data source was updated. |
| `DataSourceParameters` | [DataSourceParameters](shapes-12.md#datasourceparameters) | no |  | The parameters that Quick Sight uses to connect to your underlying source. This is a variant type structure. For this structure to be valid, only one of the attributes can be non-null. |
| `AlternateDataSourceParameters` | list<[DataSourceParameters](shapes-12.md#datasourceparameters)> | no | length 1..50 | A set of alternate data source parameters that you want to share for the credentials stored with this data source. The credentials are applied in tandem with the data source parameters when you copy a data source by using a create or update request. The API operation compares the `DataSourceParameters` structure that's in the request with the structures in the `AlternateDataSourceParameters` allow list. If the structures are an exact match, the request is allowed to use the credentials from this existing data source. If the `AlternateDataSourceParameters` list is null, the `Credentials` originally used with this `DataSourceParameters` are automatically allowed. |
| `VpcConnectionProperties` | [VpcConnectionProperties](shapes-12.md#vpcconnectionproperties) | no |  | The VPC connection information. You need to use this parameter only when you want Quick Sight to use a VPC connection when connecting to your underlying source. |
| `SslProperties` | [SslProperties](shapes-8.md#sslproperties) | no |  | Secure Socket Layer (SSL) properties that apply when Quick Sight connects to your underlying source. |
| `ErrorInfo` | [DataSourceErrorInfo](shapes-3.md#datasourceerrorinfo) | no |  | Error information from the last update or the creation of the data source. |
| `SecretArn` | string | no | length 1..2048; pattern `^arn:[-a-z0-9]*:secretsmanager:[-a-z0-9]*:[0-9]{12}:secret:.+$` | The Amazon Resource Name (ARN) of the secret associated with the data source in Amazon Secrets Manager. |
| `CredentialStatus` | [CredentialStatus](shapes-2.md#credentialstatus) | no |  | The credential verification status of the data source. Valid values include:<br>- `CONNECTED` – Credential validation succeeded.<br>- `AUTH_FAILED` – Credential validation failed.<br>- `NOT_VERIFIED` – Credential validation has not been performed. |
| `LastCredentialVerifiedAt` | timestamp | no |  | The time that the credentials were last verified. |

### DataSourceCredentials

- Kind: structure
- Data source credentials. This is a variant type structure. For this structure to be valid, only one of the attributes can be non-null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CredentialPair` | [CredentialPair](shapes-12.md#credentialpair) | no |  | Credential pair. For more information, see `[CredentialPair](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_CredentialPair.html)`. |
| `CopySourceArn` | string | no | pattern `^arn:[-a-z0-9]*:quicksight:[-a-z0-9]*:[0-9]{12}:datasource/.+$` | The Amazon Resource Name (ARN) of a data source that has the credential pair that you want to use. When `CopySourceArn` is not null, the credential pair from the data source in the ARN is used as the credentials for the `DataSourceCredentials` structure. |
| `SecretArn` | string | no | length 1..2048; pattern `^arn:[-a-z0-9]*:secretsmanager:[-a-z0-9]*:[0-9]{12}:secret:.+$` | The Amazon Resource Name (ARN) of the secret associated with the data source in Amazon Secrets Manager. |
| `KeyPairCredentials` | [KeyPairCredentials](shapes-5.md#keypaircredentials) | no |  | The credentials for connecting using key-pair. |
| `WebProxyCredentials` | [WebProxyCredentials](shapes-12.md#webproxycredentials) | no |  | The credentials for connecting through a web proxy server. |
| `OAuthClientCredentials` | [OAuthClientCredentials](shapes-5.md#oauthclientcredentials) | no |  | The OAuth client credentials for connecting to a data source using OAuth 2.0 client credentials (2LO) authentication. For more information, see `[OAuthClientCredentials](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_OAuthClientCredentials.html)`. |
| `ServiceAccountCredentials` | [ServiceAccountCredentials](shapes-7.md#serviceaccountcredentials) | no |  | The service account credentials for connecting to a data source that uses Google Workspace domain-wide delegation. |
| `SharePointClientCredentials` | [SharePointClientCredentials](shapes-7.md#sharepointclientcredentials) | no |  | The client credentials for connecting to a Microsoft SharePoint data source using two-legged OAuth (2LO) certificate-based authentication. |
| `OneDriveClientCredentials` | [OneDriveClientCredentials](shapes-5.md#onedriveclientcredentials) | no |  | The client credentials for connecting to a Microsoft OneDrive data source using two-legged OAuth (2LO) certificate-based authentication. |

### DataSourceParameters

- Kind: union
- The parameters that Quick Sight uses to connect to your underlying data source. This is a variant type structure. For this structure to be valid, only one of the attributes can be non-null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmazonElasticsearchParameters` | [AmazonElasticsearchParameters](shapes-1.md#amazonelasticsearchparameters) | no |  | The parameters for OpenSearch. |
| `AthenaParameters` | [AthenaParameters](shapes-4.md#athenaparameters) | no |  | The parameters for Amazon Athena. |
| `AuroraParameters` | [AuroraParameters](shapes-1.md#auroraparameters) | no |  | The parameters for Amazon Aurora MySQL. |
| `AuroraPostgreSqlParameters` | [AuroraPostgreSqlParameters](shapes-1.md#aurorapostgresqlparameters) | no |  | The parameters for Amazon Aurora. |
| `AwsIotAnalyticsParameters` | [AwsIotAnalyticsParameters](shapes-1.md#awsiotanalyticsparameters) | no |  | The parameters for IoT Analytics. |
| `JiraParameters` | [JiraParameters](shapes-5.md#jiraparameters) | no |  | The parameters for Jira. |
| `MariaDbParameters` | [MariaDbParameters](shapes-5.md#mariadbparameters) | no |  | The parameters for MariaDB. |
| `MySqlParameters` | [MySqlParameters](shapes-5.md#mysqlparameters) | no |  | The parameters for MySQL. |
| `OracleParameters` | [OracleParameters](shapes-5.md#oracleparameters) | no |  | The parameters for Oracle. |
| `PostgreSqlParameters` | [PostgreSqlParameters](shapes-6.md#postgresqlparameters) | no |  | The parameters for PostgreSQL. |
| `PrestoParameters` | [PrestoParameters](shapes-6.md#prestoparameters) | no |  | The parameters for Presto. |
| `RdsParameters` | [RdsParameters](shapes-6.md#rdsparameters) | no |  | The parameters for Amazon RDS. |
| `RedshiftParameters` | [RedshiftParameters](shapes-6.md#redshiftparameters) | no |  | The parameters for Amazon Redshift. |
| `S3Parameters` | [S3Parameters](shapes-7.md#s3parameters) | no |  | The parameters for S3. |
| `S3TablesParameters` | [S3TablesParameters](shapes-7.md#s3tablesparameters) | no |  | The parameters for S3 Tables. |
| `S3KnowledgeBaseParameters` | [S3KnowledgeBaseParameters](shapes-6.md#s3knowledgebaseparameters) | no |  | The parameters for S3 Knowledge Base. |
| `ServiceNowParameters` | [ServiceNowParameters](shapes-7.md#servicenowparameters) | no |  | The parameters for ServiceNow. |
| `SnowflakeParameters` | [SnowflakeParameters](shapes-12.md#snowflakeparameters) | no |  | The parameters for Snowflake. |
| `SparkParameters` | [SparkParameters](shapes-8.md#sparkparameters) | no |  | The parameters for Spark. |
| `SqlServerParameters` | [SqlServerParameters](shapes-8.md#sqlserverparameters) | no |  | The parameters for SQL Server. |
| `TeradataParameters` | [TeradataParameters](shapes-8.md#teradataparameters) | no |  | The parameters for Teradata. |
| `TwitterParameters` | [TwitterParameters](shapes-9.md#twitterparameters) | no |  | The parameters for Twitter. |
| `AmazonOpenSearchParameters` | [AmazonOpenSearchParameters](shapes-1.md#amazonopensearchparameters) | no |  | The parameters for OpenSearch. |
| `ExasolParameters` | [ExasolParameters](shapes-3.md#exasolparameters) | no |  | The parameters for Exasol. |
| `DatabricksParameters` | [DatabricksParameters](shapes-12.md#databricksparameters) | no |  | The parameters that are required to connect to a Databricks data source. |
| `StarburstParameters` | [StarburstParameters](shapes-12.md#starburstparameters) | no |  | The parameters that are required to connect to a Starburst data source. |
| `TrinoParameters` | [TrinoParameters](shapes-9.md#trinoparameters) | no |  | The parameters that are required to connect to a Trino data source. |
| `BigQueryParameters` | [BigQueryParameters](shapes-1.md#bigqueryparameters) | no |  | The parameters that are required to connect to a Google BigQuery data source. |
| `ImpalaParameters` | [ImpalaParameters](shapes-4.md#impalaparameters) | no |  | The parameters for Impala. |
| `CustomConnectionParameters` | [CustomConnectionParameters](shapes-2.md#customconnectionparameters) | no |  | The parameters for custom connectors. |
| `WebCrawlerParameters` | [WebCrawlerParameters](shapes-12.md#webcrawlerparameters) | no |  | The parameters for Web Crawler. |
| `ConfluenceParameters` | [ConfluenceParameters](shapes-2.md#confluenceparameters) | no |  | The parameters for Confluence. |
| `QBusinessParameters` | [QBusinessParameters](shapes-6.md#qbusinessparameters) | no |  | The parameters for Amazon Q Business. |
| `SharePointParameters` | [SharePointParameters](shapes-7.md#sharepointparameters) | no |  | The parameters for a SharePoint data source. |
| `GoogleDriveParameters` | [GoogleDriveParameters](shapes-4.md#googledriveparameters) | no |  | The parameters for a Google Drive data source. |
| `OneDriveParameters` | [OneDriveParameters](shapes-5.md#onedriveparameters) | no |  | The parameters for an OneDrive data source. |
| `FMKBParameters` | [FMKBParameters](shapes-3.md#fmkbparameters) | no |  | The parameters for a fully managed knowledge base data source. |

### DatabricksParameters

- Kind: structure
- The parameters that are required to connect to a Databricks data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | The host name of the Databricks data source. |
| `Port` | integer | yes | range 1..65535 | The port for the Databricks data source. |
| `SqlEndpointPath` | string | yes | length 1..4096 | The HTTP path of the Databricks data source. |
| `AuthenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | The authentication type that you want to use for your connection. This parameter accepts OAuth and non-OAuth authentication types. |
| `OAuthParameters` | [OAuthParameters](shapes-12.md#oauthparameters) | no |  | An object that contains information needed to create a data source connection between an Quick Sight account and Databricks. |

### ExcludePeriodConfiguration

- Kind: structure
- The exclude period of `TimeRangeFilter` or `RelativeDatesFilter`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amount` | integer | yes |  | The amount or number of the exclude period. |
| `Granularity` | [TimeGranularity](shapes-8.md#timegranularity) | yes |  | The granularity or unit (day, month, year) of the exclude period. |
| `Status` | [WidgetStatus](shapes-12.md#widgetstatus) | no |  | The status of the exclude period. Choose from the following options:<br>- `ENABLED`<br>- `DISABLED` |

### FilledMapConfiguration

- Kind: structure
- The configuration for a `FilledMapVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [FilledMapFieldWells](shapes-11.md#filledmapfieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [FilledMapSortConfiguration](shapes-7.md#filledmapsortconfiguration) | no |  | The sort configuration of a `FilledMapVisual`. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend display setup of the visual. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip display setup of the visual. |
| `WindowOptions` | [GeospatialWindowOptions](shapes-5.md#geospatialwindowoptions) | no |  | The window options of the filled map visual. |
| `MapStyleOptions` | [GeospatialMapStyleOptions](shapes-4.md#geospatialmapstyleoptions) | no |  | The map style options of the filled map visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### ForecastConfiguration

- Kind: structure
- The forecast configuration that is used in a line chart's display properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForecastProperties` | [TimeBasedForecastProperties](shapes-8.md#timebasedforecastproperties) | no |  | The forecast properties setup of a forecast in the line chart. |
| `Scenario` | [ForecastScenario](shapes-12.md#forecastscenario) | no |  | The forecast scenario of a forecast in the line chart. |

### ForecastScenario

- Kind: structure
- The forecast scenario of a forecast in the line chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WhatIfPointScenario` | [WhatIfPointScenario](shapes-12.md#whatifpointscenario) | no |  | The what-if analysis forecast setup with the target date. |
| `WhatIfRangeScenario` | [WhatIfRangeScenario](shapes-12.md#whatifrangescenario) | no |  | The what-if analysis forecast setup with the date range. |

### FunnelChartConfiguration

- Kind: structure
- The configuration of a `FunnelChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [FunnelChartFieldWells](shapes-11.md#funnelchartfieldwells) | no |  | The field well configuration of a `FunnelChartVisual`. |
| `SortConfiguration` | [FunnelChartSortConfiguration](shapes-7.md#funnelchartsortconfiguration) | no |  | The sort configuration of a `FunnelChartVisual`. |
| `CategoryLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options of the categories that are displayed in a `FunnelChartVisual`. |
| `ValueLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options for the values that are displayed in a `FunnelChartVisual`. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip configuration of a `FunnelChartVisual`. |
| `DataLabelOptions` | [FunnelChartDataLabelOptions](shapes-10.md#funnelchartdatalabeloptions) | no |  | The options that determine the presentation of the data labels. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The visual palette configuration of a `FunnelChartVisual`. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### GaugeChartConfiguration

- Kind: structure
- The configuration of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [GaugeChartFieldWells](shapes-11.md#gaugechartfieldwells) | no |  | The field well configuration of a `GaugeChartVisual`. |
| `GaugeChartOptions` | [GaugeChartOptions](shapes-11.md#gaugechartoptions) | no |  | The options that determine the presentation of the `GaugeChartVisual`. |
| `DataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The data label configuration of a `GaugeChartVisual`. |
| `TooltipOptions` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip configuration of a `GaugeChartVisual`. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The visual palette configuration of a `GaugeChartVisual`. |
| `ColorConfiguration` | [GaugeChartColorConfiguration](shapes-4.md#gaugechartcolorconfiguration) | no |  | The color configuration of a `GaugeChartVisual`. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### GeospatialLayerItem

- Kind: structure
- The properties for a single geospatial layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LayerId` | string | yes |  | The ID of the layer. |
| `LayerType` | [GeospatialLayerType](shapes-4.md#geospatiallayertype) | no |  | The layer type. |
| `DataSource` | [GeospatialDataSourceItem](shapes-4.md#geospatialdatasourceitem) | no |  | The data source for the layer. |
| `Label` | string | no |  | The label that is displayed for the layer. |
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The state of visibility for the layer. |
| `LayerDefinition` | [GeospatialLayerDefinition](shapes-10.md#geospatiallayerdefinition) | no |  | The definition properties for a layer. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  |  |
| `JoinDefinition` | [GeospatialLayerJoinDefinition](shapes-12.md#geospatiallayerjoindefinition) | no |  | The join definition properties for a layer. |
| `Actions` | list<[LayerCustomAction](shapes-12.md#layercustomaction)> | no | length 0..10 | A list of custom actions for a layer. |

### GeospatialLayerJoinDefinition

- Kind: structure
- The custom actions for a layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShapeKeyField` | string | no |  | The name of the field or property in the geospatial data source. |
| `DatasetKeyField` | [UnaggregatedField](shapes-12.md#unaggregatedfield) | no |  |  |
| `ColorField` | [GeospatialLayerColorField](shapes-11.md#geospatiallayercolorfield) | no |  | The geospatial color field for the join definition. |

### GeospatialLayerMapConfiguration

- Kind: structure
- The map definition that defines map state, map style, and geospatial layers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  |  |
| `MapLayers` | list<[GeospatialLayerItem](shapes-12.md#geospatiallayeritem)> | no |  | The geospatial layers to visualize on the map. |
| `MapState` | [GeospatialMapState](shapes-4.md#geospatialmapstate) | no |  | The map state properties for the map. |
| `MapStyle` | [GeospatialMapStyle](shapes-10.md#geospatialmapstyle) | no |  | The map style properties for the map. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  |  |

### GeospatialMapConfiguration

- Kind: structure
- The configuration of a `GeospatialMapVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [GeospatialMapFieldWells](shapes-11.md#geospatialmapfieldwells) | no |  | The field wells of the visual. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend display setup of the visual. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip display setup of the visual. |
| `WindowOptions` | [GeospatialWindowOptions](shapes-5.md#geospatialwindowoptions) | no |  | The window options of the geospatial map. |
| `MapStyleOptions` | [GeospatialMapStyleOptions](shapes-4.md#geospatialmapstyleoptions) | no |  | The map style options of the geospatial map. |
| `PointStyleOptions` | [GeospatialPointStyleOptions](shapes-7.md#geospatialpointstyleoptions) | no |  | The point style options of the geospatial map. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  |  |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### HeatMapConfiguration

- Kind: structure
- The configuration of a heat map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [HeatMapFieldWells](shapes-11.md#heatmapfieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [HeatMapSortConfiguration](shapes-7.md#heatmapsortconfiguration) | no |  | The sort configuration of a heat map. |
| `RowAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The options that determine the presentation of the row axis label. |
| `RowLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options of the row that is displayed in a `heat map`. |
| `ColumnAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The options that determine the presentation of the row axis label. |
| `ColumnLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options of the column that is displayed in a heat map. |
| `ColorScale` | [ColorScale](shapes-3.md#colorscale) | no |  | The color options (gradient color, point of divergence) in a heat map. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend display setup of the visual. |
| `DataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The options that determine if visual data labels are displayed. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip display setup of the visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### HistogramConfiguration

- Kind: structure
- The configuration for a `HistogramVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [HistogramFieldWells](shapes-11.md#histogramfieldwells) | no |  | The field well configuration of a histogram. |
| `XAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The options that determine the presentation of the x-axis. |
| `XAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The options that determine the presentation of the x-axis label. |
| `YAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The options that determine the presentation of the y-axis. |
| `BinOptions` | [HistogramBinOptions](shapes-4.md#histogrambinoptions) | no |  | The options that determine the presentation of histogram bins. |
| `DataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The data label configuration of a histogram. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip configuration of a histogram. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The visual palette configuration of a histogram. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### ImageCustomAction

- Kind: structure
- A custom action defined on an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomActionId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the custom action. |
| `Name` | string | yes | length 1..256 | The name of the custom action. |
| `Status` | [WidgetStatus](shapes-12.md#widgetstatus) | no |  | The status of the custom action. |
| `Trigger` | [ImageCustomActionTrigger](shapes-4.md#imagecustomactiontrigger) | yes |  | The trigger of the `VisualCustomAction`.<br>Valid values are defined as follows:<br>- `CLICK`: Initiates a custom action by a left pointer click on a data point.<br>- `MENU`: Initiates a custom action by right pointer click from the menu. |
| `ActionOperations` | list<[ImageCustomActionOperation](shapes-9.md#imagecustomactionoperation)> | yes | length 1..2 | A list of `ImageCustomActionOperations`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined. |

### InsightConfiguration

- Kind: structure
- The configuration of an insight visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Computations` | list<[Computation](shapes-12.md#computation)> | no | length 0..100 | The computations configurations of the insight visual |
| `CustomNarrative` | [CustomNarrativeOptions](shapes-2.md#customnarrativeoptions) | no |  | The custom narrative of the insight visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### KPIConfiguration

- Kind: structure
- The configuration of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [KPIFieldWells](shapes-11.md#kpifieldwells) | no |  | The field well configuration of a KPI visual. |
| `SortConfiguration` | [KPISortConfiguration](shapes-7.md#kpisortconfiguration) | no |  | The sort configuration of a KPI visual. |
| `KPIOptions` | [KPIOptions](shapes-12.md#kpioptions) | no |  | The options that determine the presentation of a KPI visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### KPIOptions

- Kind: structure
- The options that determine the presentation of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProgressBar` | [ProgressBarOptions](shapes-10.md#progressbaroptions) | no |  | The options that determine the presentation of the progress bar of a KPI visual. |
| `TrendArrows` | [TrendArrowOptions](shapes-12.md#trendarrowoptions) | no |  | The options that determine the presentation of trend arrows in a KPI visual. |
| `SecondaryValue` | [SecondaryValueOptions](shapes-10.md#secondaryvalueoptions) | no |  | The options that determine the presentation of the secondary value of a KPI visual. |
| `Comparison` | [ComparisonConfiguration](shapes-11.md#comparisonconfiguration) | no |  | The comparison configuration of a KPI visual. |
| `PrimaryValueDisplayType` | [PrimaryValueDisplayType](shapes-6.md#primaryvaluedisplaytype) | no |  | The options that determine the primary value display type. |
| `PrimaryValueFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  | The options that determine the primary value font configuration. |
| `SecondaryValueFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  | The options that determine the secondary value font configuration. |
| `Sparkline` | [KPISparklineOptions](shapes-10.md#kpisparklineoptions) | no |  | The options that determine the visibility, color, type, and tooltip visibility of the sparkline of a KPI visual. |
| `VisualLayoutOptions` | [KPIVisualLayoutOptions](shapes-5.md#kpivisuallayoutoptions) | no |  | The options that determine the layout a KPI visual. |

### LayerCustomAction

- Kind: structure
- A layer custom action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomActionId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the custom action. |
| `Name` | string | yes | length 1..256 | The name of the custom action. |
| `Status` | [WidgetStatus](shapes-12.md#widgetstatus) | no |  | The status of the `LayerCustomAction`. |
| `Trigger` | [LayerCustomActionTrigger](shapes-5.md#layercustomactiontrigger) | yes |  | The trigger of the `LayerCustomAction`.<br>Valid values are defined as follows:<br>- `DATA_POINT_CLICK`: Initiates a custom action by a left pointer click on a data point.<br>- `DATA_POINT_MENU`: Initiates a custom action by right pointer click from the menu. |
| `ActionOperations` | list<[LayerCustomActionOperation](shapes-9.md#layercustomactionoperation)> | yes | length 1..2 | A list of `LayerCustomActionOperations`.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined. |

### LayerMapVisual

- Kind: structure
- A layer map visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the visual. |
| `Title` | [VisualTitleLabelOptions](shapes-12.md#visualtitlelabeloptions) | no |  |  |
| `Subtitle` | [VisualSubtitleLabelOptions](shapes-12.md#visualsubtitlelabeloptions) | no |  |  |
| `ChartConfiguration` | [GeospatialLayerMapConfiguration](shapes-12.md#geospatiallayermapconfiguration) | no |  | The configuration settings of the visual. |
| `DataSetIdentifier` | string | no | length 0..2048; model default `""` | The dataset that is used to create the layer map visual. You can't create a visual without a dataset or a topic. |
| `TopicIdentifier` | string | no | length 1..2048 | The topic that is used in the layer map visual. You can't create a visual without a dataset or a topic. |
| `VisualContentAltText` | string | no | length 1..1024 | The alt text for the visual. |

### LineSeriesAxisDisplayOptions

- Kind: structure
- The series axis configuration of a line chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AxisOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The options that determine the presentation of the line series axis. |
| `MissingDataConfigurations` | list<[MissingDataConfiguration](shapes-5.md#missingdataconfiguration)> | no | length 0..100 | The configuration options that determine how missing data is treated during the rendering of a line chart. |

### OAuthClientApplication

- Kind: structure
- An OAuth client application that is used to authenticate connections to a data source through an OAuth identity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OAuthClientApplicationId` | string | no | length 1..256; pattern `^[^/][^\p{Cc}]*$` | The ID of the OAuthClientApplication. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | no | length 1..128 | The display name of the OAuthClientApplication. |
| `OAuthClientAuthenticationType` | [OAuthClientAuthenticationType](shapes-5.md#oauthclientauthenticationtype) | no |  | The OAuth client authentication type used by the OAuthClientApplication. Valid values are `TOKEN`. |
| `OAuthTokenEndpointUrl` | string | no | length 1..2048; pattern `^https://[^\p{Cc}]+$`; sensitive | The token endpoint URL of the identity provider that is used to obtain access tokens. |
| `OAuthAuthorizationEndpointUrl` | string | no | length 1..2048; pattern `^https://[^\p{Cc}]+$`; sensitive | The authorization endpoint URL of the identity provider that is used to obtain authorization codes. |
| `OAuthScopes` | string | no | length 1..4096; pattern `^[^\p{Cc}]+$` | The OAuth scopes that are requested when the OAuthClientApplication obtains an access token from the identity provider. |
| `DataSourceType` | [DataSourceType](shapes-3.md#datasourcetype) | no |  | The type of data source that the OAuthClientApplication is used with. Valid values are `SNOWFLAKE`. |
| `IdentityProviderVpcConnectionProperties` | [VpcConnectionProperties](shapes-12.md#vpcconnectionproperties) | no |  |  |
| `CreatedTime` | timestamp | no |  | The time that the OAuthClientApplication was created. |
| `LastUpdatedTime` | timestamp | no |  | The time that the OAuthClientApplication was last updated. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the OAuthClientApplication. |

### OAuthClientApplicationSummary

- Kind: structure
- A summary of an OAuthClientApplication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OAuthClientApplicationId` | string | no | length 1..256; pattern `^[^/][^\p{Cc}]*$` | The ID of the OAuthClientApplication. This ID is unique per Amazon Web Services Region for each Amazon Web Services account. |
| `Name` | string | no | length 1..128 | The display name of the OAuthClientApplication. |
| `OAuthClientAuthenticationType` | [OAuthClientAuthenticationType](shapes-5.md#oauthclientauthenticationtype) | no |  | The OAuth client authentication type used by the OAuthClientApplication. Valid values are `TOKEN`. |
| `DataSourceType` | [DataSourceType](shapes-3.md#datasourcetype) | no |  | The type of data source that the OAuthClientApplication is used with. Valid values are `SNOWFLAKE`. |
| `IdentityProviderVpcConnectionProperties` | [VpcConnectionProperties](shapes-12.md#vpcconnectionproperties) | no |  |  |
| `CreatedTime` | timestamp | no |  | The time that the OAuthClientApplication was created. |
| `LastUpdatedTime` | timestamp | no |  | The time that the OAuthClientApplication was last updated. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the OAuthClientApplication. |

### OAuthParameters

- Kind: structure
- An object that contains information needed to create a data source connection that uses OAuth client credentials. This option is available for data source connections that are made with Snowflake, Starburst, and Databricks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenProviderUrl` | string | yes | length 1..2048 | The token endpoint URL of the identity provider. |
| `OAuthScope` | string | no | length 1..128 | The OAuth scope. |
| `IdentityProviderVpcConnectionProperties` | [VpcConnectionProperties](shapes-12.md#vpcconnectionproperties) | no |  |  |
| `IdentityProviderResourceUri` | string | no | length 1..2048 | The resource uri of the identity provider. |
| `IdentityProviderCACertificatesBundleS3Uri` | string | no | length 1..2048; pattern `^s3://.+/.+$` | The S3 URI of the identity provider's CA certificates bundle in PEM format. Use this parameter to provide a custom CA certificate bundle for the identity provider when the default trust store does not include the required certificates. |

### PieChartConfiguration

- Kind: structure
- The configuration of a pie chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [PieChartFieldWells](shapes-11.md#piechartfieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [PieChartSortConfiguration](shapes-7.md#piechartsortconfiguration) | no |  | The sort configuration of a pie chart. |
| `DonutOptions` | [DonutOptions](shapes-10.md#donutoptions) | no |  | The options that determine the shape of the chart. This option determines whether the chart is a pie chart or a donut chart. |
| `SmallMultiplesOptions` | [SmallMultiplesOptions](shapes-11.md#smallmultiplesoptions) | no |  | The small multiples setup for the visual. |
| `CategoryLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options of the group/color that is displayed in a pie chart. |
| `ValueLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options for the value that is displayed in a pie chart. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend display setup of the visual. |
| `DataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The options that determine if visual data labels are displayed. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip display setup of the visual. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The palette (chart color) display setup of the visual. |
| `ContributionAnalysisDefaults` | list<[ContributionAnalysisDefault](shapes-2.md#contributionanalysisdefault)> | no | length 1..200 | The contribution analysis (anomaly configuration) setup of the visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### PivotTableConfiguration

- Kind: structure
- The configuration for a `PivotTableVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [PivotTableFieldWells](shapes-11.md#pivottablefieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [PivotTableSortConfiguration](shapes-7.md#pivottablesortconfiguration) | no |  | The sort configuration for a `PivotTableVisual`. |
| `TableOptions` | [PivotTableOptions](shapes-12.md#pivottableoptions) | no |  | The table options for a pivot table visual. |
| `TotalOptions` | [PivotTableTotalOptions](shapes-11.md#pivottabletotaloptions) | no |  | The total options for a pivot table visual. |
| `FieldOptions` | [PivotTableFieldOptions](shapes-10.md#pivottablefieldoptions) | no |  | The field options for a pivot table visual. |
| `PaginatedReportOptions` | [PivotTablePaginatedReportOptions](shapes-10.md#pivottablepaginatedreportoptions) | no |  | The paginated report options for a pivot table visual. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  |  |
| `DashboardCustomizationVisualOptions` | [DashboardCustomizationVisualOptions](shapes-12.md#dashboardcustomizationvisualoptions) | no |  | The options that define customizations available to dashboard readers for a specific visual |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### PivotTableOptions

- Kind: structure
- The table options for a pivot table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricPlacement` | [PivotTableMetricPlacement](shapes-6.md#pivottablemetricplacement) | no |  | The metric placement (row, column) options. |
| `SingleMetricVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the single metric options. |
| `ColumnNamesVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the column names. |
| `ToggleButtonsVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of the pivot table. |
| `ColumnHeaderStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The table cell style of the column header. |
| `RowHeaderStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The table cell style of the row headers. |
| `CellStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The table cell style of cells. |
| `RowFieldNamesStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | The table cell style of row field names. |
| `RowAlternateColorOptions` | [RowAlternateColorOptions](shapes-12.md#rowalternatecoloroptions) | no |  | The row alternate color options (widget status, row alternate colors). |
| `CollapsedRowDimensionsVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility setting of a pivot table's collapsed row dimension fields. If the value of this structure is `HIDDEN`, all collapsed columns in a pivot table are automatically hidden. The default value is `VISIBLE`. |
| `RowsLayout` | [PivotTableRowsLayout](shapes-6.md#pivottablerowslayout) | no |  | The layout for the row dimension headers of a pivot table. Choose one of the following options.<br>- `TABULAR`: (Default) Each row field is displayed in a separate column.<br>- `HIERARCHY`: All row fields are displayed in a single column. Indentation is used to differentiate row headers of different fields. |
| `RowsLabelOptions` | [PivotTableRowsLabelOptions](shapes-10.md#pivottablerowslabeloptions) | no |  | The options for the label that is located above the row headers. This option is only applicable when `RowsLayout` is set to `HIERARCHY`. |
| `DefaultCellWidth` | string | no |  | The default cell width of the pivot table. |

### PluginVisualConfiguration

- Kind: structure
- The plugin visual configuration. This includes the field wells, sorting options, and persisted options of the plugin visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | list<[PluginVisualFieldWell](shapes-12.md#pluginvisualfieldwell)> | no | length 0..10 | The field wells configuration of the plugin visual. |
| `VisualOptions` | [PluginVisualOptions](shapes-6.md#pluginvisualoptions) | no |  | The persisted properties of the plugin visual. |
| `SortConfiguration` | [PluginVisualSortConfiguration](shapes-7.md#pluginvisualsortconfiguration) | no |  | The sort configuration of the plugin visual. |

### PluginVisualFieldWell

- Kind: structure
- A collection of field wells for a plugin visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AxisName` | [PluginVisualAxisName](shapes-6.md#pluginvisualaxisname) | no |  | The semantic axis name for the field well. |
| `Dimensions` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | A list of dimensions for the field well. |
| `Measures` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | A list of measures that exist in the field well. |
| `Unaggregated` | list<[UnaggregatedField](shapes-12.md#unaggregatedfield)> | no | length 0..200 | A list of unaggregated fields that exist in the field well. |

### RadarChartConfiguration

- Kind: structure
- The configuration of a `RadarChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [RadarChartFieldWells](shapes-11.md#radarchartfieldwells) | no |  | The field well configuration of a `RadarChartVisual`. |
| `SortConfiguration` | [RadarChartSortConfiguration](shapes-7.md#radarchartsortconfiguration) | no |  | The sort configuration of a `RadarChartVisual`. |
| `Shape` | [RadarChartShape](shapes-6.md#radarchartshape) | no |  | The shape of the radar chart. |
| `BaseSeriesSettings` | [RadarChartSeriesSettings](shapes-10.md#radarchartseriessettings) | no |  | The base sreies settings of a radar chart. |
| `StartAngle` | double | no | range -360..360 | The start angle of a radar chart's axis. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The palette (chart color) display setup of the visual. |
| `AlternateBandColorsVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines the visibility of the colors of alternatign bands in a radar chart. |
| `AlternateBandEvenColor` | string | no | pattern `^#[A-F0-9]{6}$` | The color of the even-numbered alternate bands of a radar chart. |
| `AlternateBandOddColor` | string | no | pattern `^#[A-F0-9]{6}$` | The color of the odd-numbered alternate bands of a radar chart. |
| `CategoryAxis` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The category axis of a radar chart. |
| `CategoryLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The category label options of a radar chart. |
| `ColorAxis` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The color axis of a radar chart. |
| `ColorLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The color label options of a radar chart. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend display setup of the visual. |
| `AxesRangeScale` | [RadarChartAxesRangeScale](shapes-6.md#radarchartaxesrangescale) | no |  | The axis behavior options of a radar chart. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### ReferenceLine

- Kind: structure
- The reference line visual display options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [WidgetStatus](shapes-12.md#widgetstatus) | no |  | The status of the reference line. Choose one of the following options:<br>- `ENABLE`<br>- `DISABLE` |
| `DataConfiguration` | [ReferenceLineDataConfiguration](shapes-7.md#referencelinedataconfiguration) | yes |  | The data configuration of the reference line. |
| `StyleConfiguration` | [ReferenceLineStyleConfiguration](shapes-6.md#referencelinestyleconfiguration) | no |  | The style configuration of the reference line. |
| `LabelConfiguration` | [ReferenceLineLabelConfiguration](shapes-11.md#referencelinelabelconfiguration) | no |  | The label configuration of the reference line. |

### RelativeDatesFilter

- Kind: structure
- A `RelativeDatesFilter` filters relative dates values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | An identifier that uniquely identifies a filter within a dashboard, analysis, or template. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `AnchorDateConfiguration` | [AnchorDateConfiguration](shapes-1.md#anchordateconfiguration) | yes |  | The date configuration of the filter. |
| `MinimumGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The minimum granularity (period granularity) of the relative dates filter. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | yes |  | The level of time precision that is used to aggregate `DateTime` values. |
| `RelativeDateType` | [RelativeDateType](shapes-6.md#relativedatetype) | yes |  | The range date type of the filter. Choose one of the options below:<br>- `PREVIOUS`<br>- `THIS`<br>- `LAST`<br>- `NOW`<br>- `NEXT` |
| `RelativeDateValue` | integer | no |  | The date value of the filter. |
| `ParameterName` | string | no | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The parameter whose value should be used for the filter value. |
| `NullOption` | [FilterNullOption](shapes-3.md#filternulloption) | yes |  | This option determines how null values should be treated when filtering data.<br>- `ALL_VALUES`: Include null values in filtered results.<br>- `NULLS_ONLY`: Only include null values in filtered results.<br>- `NON_NULLS_ONLY`: Exclude null values from filtered results. |
| `ExcludePeriodConfiguration` | [ExcludePeriodConfiguration](shapes-12.md#excludeperiodconfiguration) | no |  | The configuration for the exclude period of the filter. |
| `DefaultFilterControlConfiguration` | [DefaultFilterControlConfiguration](shapes-11.md#defaultfiltercontrolconfiguration) | no |  | The default configurations for the associated controls. This applies only for filters that are scoped to multiple sheets. |

### RowAlternateColorOptions

- Kind: structure
- Determines the row alternate color options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [WidgetStatus](shapes-12.md#widgetstatus) | no |  | Determines the widget status. |
| `RowAlternateColors` | list<string> | no | length 0..1 | Determines the list of row alternate colors. |
| `UsePrimaryBackgroundColor` | [WidgetStatus](shapes-12.md#widgetstatus) | no |  | The primary background color options for alternate rows. |

### SankeyDiagramChartConfiguration

- Kind: structure
- The configuration of a sankey diagram.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [SankeyDiagramFieldWells](shapes-11.md#sankeydiagramfieldwells) | no |  | The field well configuration of a sankey diagram. |
| `SortConfiguration` | [SankeyDiagramSortConfiguration](shapes-7.md#sankeydiagramsortconfiguration) | no |  | The sort configuration of a sankey diagram. |
| `DataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The data label configuration of a sankey diagram. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### ScatterPlotConfiguration

- Kind: structure
- The configuration of a scatter plot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [ScatterPlotFieldWells](shapes-11.md#scatterplotfieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [ScatterPlotSortConfiguration](shapes-7.md#scatterplotsortconfiguration) | no |  | The sort configuration of a scatter plot. |
| `XAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility, and sort icon visibility) of the scatter plot's x-axis. |
| `XAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The label display options (grid line, range, scale, and axis step) of the scatter plot's x-axis. |
| `YAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility, and sort icon visibility) of the scatter plot's y-axis. |
| `YAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The label display options (grid line, range, scale, and axis step) of the scatter plot's y-axis. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend display setup of the visual. |
| `DataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The options that determine if visual data labels are displayed. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The legend display setup of the visual. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The palette (chart color) display setup of the visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### ScrollBarOptions

- Kind: structure
- The visual display options for a data zoom scroll bar.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the data zoom scroll bar. |
| `VisibleRange` | [VisibleRangeOptions](shapes-12.md#visiblerangeoptions) | no |  | The visibility range for the data zoom scroll bar. |

### SnowflakeParameters

- Kind: structure
- The parameters for Snowflake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | Host. |
| `Database` | string | yes | length 1..128 | Database. |
| `Warehouse` | string | yes | length 0..128 | Warehouse. |
| `AuthenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | The authentication type that you want to use for your connection. This parameter accepts OAuth and non-OAuth authentication types. |
| `DatabaseAccessControlRole` | string | no | length 0..128 | The database access control role. |
| `OAuthParameters` | [OAuthParameters](shapes-12.md#oauthparameters) | no |  | An object that contains information needed to create a data source connection between an Quick Sight account and Snowflake. |

### StarburstParameters

- Kind: structure
- The parameters that are required to connect to a Starburst data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | The host name of the Starburst data source. |
| `Port` | integer | yes | range 1..65535 | The port for the Starburst data source. |
| `Catalog` | string | yes | length 0..128 | The catalog name for the Starburst data source. |
| `ProductType` | [StarburstProductType](shapes-8.md#starburstproducttype) | no |  | The product type for the Starburst data source. |
| `DatabaseAccessControlRole` | string | no | length 0..128 | The database access control role. |
| `AuthenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | The authentication type that you want to use for your connection. This parameter accepts OAuth and non-OAuth authentication types. |
| `OAuthParameters` | [OAuthParameters](shapes-12.md#oauthparameters) | no |  | An object that contains information needed to create a data source connection between an Quick Sight account and Starburst. |

### TableFieldWells

- Kind: structure
- The field wells for a table visual.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableAggregatedFieldWells` | [TableAggregatedFieldWells](shapes-11.md#tableaggregatedfieldwells) | no |  | The aggregated field well for the table. |
| `TableUnaggregatedFieldWells` | [TableUnaggregatedFieldWells](shapes-12.md#tableunaggregatedfieldwells) | no |  | The unaggregated field well for the table. |

### TableUnaggregatedFieldWells

- Kind: structure
- The unaggregated field well for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<[UnaggregatedField](shapes-12.md#unaggregatedfield)> | no | length 0..201 | The values field well for a pivot table. Values are unaggregated for an unaggregated table. |

### Theme

- Kind: structure
- Summary information about a theme.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the theme. |
| `Name` | string | no | length 1..2048 | The name that the user gives to the theme. |
| `ThemeId` | string | no | length 1..512; pattern `^[\w\-]+$` | The identifier that the user gives to the theme. |
| `Version` | [ThemeVersion](shapes-12.md#themeversion) | no |  |  |
| `CreatedTime` | timestamp | no |  | The date and time that the theme was created. |
| `LastUpdatedTime` | timestamp | no |  | The date and time that the theme was last updated. |
| `Type` | [ThemeType](shapes-8.md#themetype) | no |  | The type of theme, based on how it was created. Valid values include: `QUICKSIGHT` and `CUSTOM`. |

### ThemeConfiguration

- Kind: structure
- The theme configuration. This configuration contains all of the display properties for a theme.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataColorPalette` | [DataColorPalette](shapes-3.md#datacolorpalette) | no |  | Color properties that apply to chart data colors. |
| `UIColorPalette` | [UIColorPalette](shapes-9.md#uicolorpalette) | no |  | Color properties that apply to the UI and to charts, excluding the colors that apply to data. |
| `Sheet` | [SheetStyle](shapes-8.md#sheetstyle) | no |  | Display options related to sheets. |
| `Typography` | [Typography](shapes-12.md#typography) | no |  |  |

### ThemeVersion

- Kind: structure
- A version of a theme.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VersionNumber` | long | no | range 1.. | The version number of the theme. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `Description` | string | no | length 1..512 | The description of the theme. |
| `BaseThemeId` | string | no | length 1..512; pattern `^[\w\-]+$` | The Quick Sight-defined ID of the theme that a custom theme inherits from. All themes initially inherit from a default Quick Sight theme. |
| `CreatedTime` | timestamp | no |  | The date and time that this theme version was created. |
| `Configuration` | [ThemeConfiguration](shapes-12.md#themeconfiguration) | no |  | The theme configuration, which contains all the theme display properties. |
| `Errors` | list<[ThemeError](shapes-8.md#themeerror)> | no | length 1.. | Errors associated with the theme. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | The status of the theme version. |

### TooltipOptions

- Kind: structure
- The display options for the visual tooltip.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TooltipVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Determines whether or not the tooltip is visible. |
| `SelectedTooltipType` | [SelectedTooltipType](shapes-7.md#selectedtooltiptype) | no |  | The selected type for the tooltip. Choose one of the following options:<br>- `BASIC`: A basic tooltip.<br>- `DETAILED`: A detailed tooltip. |
| `FieldBasedTooltip` | [FieldBasedTooltip](shapes-11.md#fieldbasedtooltip) | no |  | The setup for the detailed tooltip. The tooltip setup is always saved. The display type is decided based on the tooltip type. |
| `SheetTooltip` | [SheetTooltip](shapes-7.md#sheettooltip) | no |  |  |

### TopBottomFilter

- Kind: structure
- A `TopBottomFilter` filters values that are at the top or the bottom.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterId` | string | yes | length 1..512; pattern `^[\w\-]+$` | An identifier that uniquely identifies a filter within a dashboard, analysis, or template. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `Limit` | integer | no |  | The number of items to include in the top bottom filter results. |
| `AggregationSortConfigurations` | list<[AggregationSortConfiguration](shapes-7.md#aggregationsortconfiguration)> | yes | length 0..100 | The aggregation and sort configuration of the top bottom filter. |
| `TimeGranularity` | [TimeGranularity](shapes-8.md#timegranularity) | no |  | The level of time precision that is used to aggregate `DateTime` values. |
| `ParameterName` | string | no | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The parameter whose value should be used for the filter value. |
| `DefaultFilterControlConfiguration` | [DefaultFilterControlConfiguration](shapes-11.md#defaultfiltercontrolconfiguration) | no |  | The default configurations for the associated controls. This applies only for filters that are scoped to multiple sheets. |

### TopBottomMoversComputation

- Kind: structure
- The top movers and bottom movers computation setup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID for a computation. |
| `Name` | string | no |  | The name of a computation. |
| `Time` | [DimensionField](shapes-11.md#dimensionfield) | no |  | The time field that is used in a computation. |
| `Category` | [DimensionField](shapes-11.md#dimensionfield) | no |  | The category field that is used in a computation. |
| `Value` | [MeasureField](shapes-11.md#measurefield) | no |  | The value field that is used in a computation. |
| `MoverSize` | integer | no | range 1..20 | The mover size setup of the top and bottom movers computation. |
| `SortOrder` | [TopBottomSortOrder](shapes-9.md#topbottomsortorder) | no |  | The sort order setup of the top and bottom movers computation. |
| `Type` | [TopBottomComputationType](shapes-9.md#topbottomcomputationtype) | yes |  | The computation type. Choose from the following options:<br>- TOP: Top movers computation.<br>- BOTTOM: Bottom movers computation. |

### TopBottomRankedComputation

- Kind: structure
- The top ranked and bottom ranked computation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID for a computation. |
| `Name` | string | no |  | The name of a computation. |
| `Category` | [DimensionField](shapes-11.md#dimensionfield) | no |  | The category field that is used in a computation. |
| `Value` | [MeasureField](shapes-11.md#measurefield) | no |  | The value field that is used in a computation. |
| `ResultSize` | integer | no | range 1..20 | The result size of a top and bottom ranked computation. |
| `Type` | [TopBottomComputationType](shapes-9.md#topbottomcomputationtype) | yes |  | The computation type. Choose one of the following options:<br>- TOP: A top ranked computation.<br>- BOTTOM: A bottom ranked computation. |

### TopicIR

- Kind: structure
- The definition for a `TopicIR`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metrics` | list<[TopicIRMetric](shapes-9.md#topicirmetric)> | no | length 0..2000 | The metrics for the `TopicIR`. |
| `GroupByList` | list<[TopicIRGroupBy](shapes-9.md#topicirgroupby)> | no | length 0..2000 | The GroupBy list for the `TopicIR`. |
| `Filters` | list<list<[TopicIRFilterOption](shapes-9.md#topicirfilteroption)>> | no | length 0..2000 | The filters for the `TopicIR`. |
| `Sort` | [TopicSortClause](shapes-9.md#topicsortclause) | no |  | The sort for the `TopicIR`. |
| `ContributionAnalysis` | [TopicIRContributionAnalysis](shapes-9.md#topicircontributionanalysis) | no |  | The contribution analysis for the `TopicIR`. |
| `Visual` | [VisualOptions](shapes-12.md#visualoptions) | no |  | The visual for the `TopicIR`. |

### TopicReviewedAnswer

- Kind: structure
- The deinition for a `TopicReviewedAnswer`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the reviewed answer. |
| `AnswerId` | string | yes | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The answer ID of the reviewed answer. |
| `DatasetArn` | string | yes |  | The Dataset ARN for the `TopicReviewedAnswer`. |
| `Question` | string | yes | length 0..256; sensitive | The question for the `TopicReviewedAnswer`. |
| `Mir` | [TopicIR](shapes-12.md#topicir) | no |  | The mir for the `TopicReviewedAnswer`. |
| `PrimaryVisual` | [TopicVisual](shapes-12.md#topicvisual) | no |  | The primary visual for the `TopicReviewedAnswer`. |
| `Template` | [TopicTemplate](shapes-9.md#topictemplate) | no |  | The template for the `TopicReviewedAnswer`. |

### TopicVisual

- Kind: structure
- The definition for a `TopicVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualId` | string | no | length 0..256 | The visual ID for the `TopicVisual`. |
| `Role` | [VisualRole](shapes-12.md#visualrole) | no |  | The role for the `TopicVisual`. |
| `Ir` | [TopicIR](shapes-12.md#topicir) | no |  | The ir for the `TopicVisual`. |
| `SupportingVisuals` | list<[TopicVisual](shapes-12.md#topicvisual)> | no |  | The supporting visuals for the `TopicVisual`. |

### TotalAggregationComputation

- Kind: structure
- The total aggregation computation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID for a computation. |
| `Name` | string | no |  | The name of a computation. |
| `Value` | [MeasureField](shapes-11.md#measurefield) | no |  | The value field that is used in a computation. |

### TotalOptions

- Kind: structure
- The total options for a table visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalsVisibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility configuration for the total cells. |
| `Placement` | [TableTotalsPlacement](shapes-8.md#tabletotalsplacement) | no |  | The placement (start, end) for the total cells. |
| `ScrollStatus` | [TableTotalsScrollStatus](shapes-8.md#tabletotalsscrollstatus) | no |  | The scroll status (pinned, scrolled) for the total cells. |
| `CustomLabel` | string | no |  | The custom label string for the total cells. |
| `TotalCellStyle` | [TableCellStyle](shapes-11.md#tablecellstyle) | no |  | Cell styling options for the total cells. |
| `TotalAggregationOptions` | list<[TotalAggregationOption](shapes-9.md#totalaggregationoption)> | no | length 0..200 | The total aggregation settings for each value field. |

### TreeMapAggregatedFieldWells

- Kind: structure
- Aggregated field wells of a tree map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Groups` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..1 | The group by field well of a tree map. Values are grouped based on group by fields. |
| `Sizes` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..1 | The size field well of a tree map. Values are aggregated based on group by fields. |
| `Colors` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..1 | The color field well of a tree map. Values are grouped by aggregations based on group by fields. |

### TreeMapConfiguration

- Kind: structure
- The configuration of a tree map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [TreeMapFieldWells](shapes-12.md#treemapfieldwells) | no |  | The field wells of the visual. |
| `SortConfiguration` | [TreeMapSortConfiguration](shapes-9.md#treemapsortconfiguration) | no |  | The sort configuration of a tree map. |
| `GroupLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility) of the groups that are displayed in a tree map. |
| `SizeLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility) of the sizes that are displayed in a tree map. |
| `ColorLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The label options (label text, label visibility) for the colors displayed in a tree map. |
| `ColorScale` | [ColorScale](shapes-3.md#colorscale) | no |  | The color options (gradient color, point of divergence) of a tree map. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend display setup of the visual. |
| `DataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The options that determine if visual data labels are displayed. |
| `Tooltip` | [TooltipOptions](shapes-12.md#tooltipoptions) | no |  | The tooltip display setup of the visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### TreeMapFieldWells

- Kind: structure
- The field wells of a tree map.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TreeMapAggregatedFieldWells` | [TreeMapAggregatedFieldWells](shapes-12.md#treemapaggregatedfieldwells) | no |  | The aggregated field wells of a tree map. |

### TrendArrowOptions

- Kind: structure
- The options that determine the presentation of trend arrows in a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the trend arrows. |

### Typography

- Kind: structure
- Determines the typography options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FontFamilies` | list<[Font](shapes-4.md#font)> | no | length 0..5 | Determines the list of font families. |
| `AxisTitleFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  |  |
| `AxisLabelFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  |  |
| `LegendTitleFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  |  |
| `LegendValueFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  |  |
| `DataLabelFontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  |  |
| `VisualTitleFontConfiguration` | [VisualTitleFontConfiguration](shapes-12.md#visualtitlefontconfiguration) | no |  | Configures the display properties of the visual title. |
| `VisualSubtitleFontConfiguration` | [VisualSubtitleFontConfiguration](shapes-12.md#visualsubtitlefontconfiguration) | no |  | Configures the display properties of the visual sub-title. |
| `ControlTitleFontConfiguration` | [ControlTitleFontConfiguration](shapes-6.md#controltitlefontconfiguration) | no |  | Configures the display properties of the control title. |

### UnaggregatedField

- Kind: structure
- The unaggregated field for a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | yes | length 1..512 | The custom field ID. |
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that is used in the `UnaggregatedField`. |
| `FormatConfiguration` | [FormatConfiguration](shapes-11.md#formatconfiguration) | no |  | The format configuration of the field. |

### UniqueValuesComputation

- Kind: structure
- The unique values computation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID for a computation. |
| `Name` | string | no |  | The name of a computation. |
| `Category` | [DimensionField](shapes-11.md#dimensionfield) | no |  | The category field that is used in a computation. |

### VisibleRangeOptions

- Kind: structure
- The range options for the data zoom scroll bar.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PercentRange` | [PercentVisibleRange](shapes-5.md#percentvisiblerange) | no |  | The percent range in the visible range. |

### VisualAxisSortOption

- Kind: structure
- The axis sort options for a visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The availaiblity status of a visual's axis sort options. |

### VisualCustomActionDefaults

- Kind: structure
- A list of custom actions applied to visuals in an analysis or sheet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `highlightOperation` | [VisualHighlightOperation](shapes-12.md#visualhighlightoperation) | no |  | A list of highlight operations available for visuals in an analysis or sheet. |

### VisualCustomActionOperation

- Kind: structure
- The operation that is defined by the custom action.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterOperation` | [CustomActionFilterOperation](shapes-8.md#customactionfilteroperation) | no |  | The filter operation that filters data included in a visual or in an entire sheet. |
| `NavigationOperation` | [CustomActionNavigationOperation](shapes-5.md#customactionnavigationoperation) | no |  | The navigation operation that navigates between different sheets in the same analysis. |
| `URLOperation` | [CustomActionURLOperation](shapes-9.md#customactionurloperation) | no |  | The URL operation that opens a link to another webpage. |
| `SetParametersOperation` | [CustomActionSetParametersOperation](shapes-7.md#customactionsetparametersoperation) | no |  | The set parameter operation that sets parameters in custom action. |

### VisualCustomActionTrigger

- Kind: enum

| Value | Description |
|---|---|
| `DATA_POINT_CLICK` |  |
| `DATA_POINT_MENU` |  |

### VisualCustomizationFieldsConfiguration

- Kind: structure
- The configuration that controls field customization options available to dashboard readers for a visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DashboardCustomizationStatus](shapes-13.md#dashboardcustomizationstatus) | no |  | Specifies whether dashboard readers can customize fields for this visual. This option is `ENABLED` by default. |
| `AdditionalFields` | list<[ColumnIdentifier](shapes-2.md#columnidentifier)> | no | length 0..2500 | The additional dataset fields available for dashboard readers to customize the visual with, beyond the fields already configured on the visual. |

### VisualHighlightOperation

- Kind: structure
- Defines what initiates a highlight operation on a visual, such as a click or hover.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Trigger` | [VisualHighlightTrigger](shapes-12.md#visualhighlighttrigger) | yes |  | Specifies whether a highlight operation is initiated by a click or hover, or whether it's disabled. |

### VisualHighlightTrigger

- Kind: enum

| Value | Description |
|---|---|
| `DATA_POINT_CLICK` |  |
| `DATA_POINT_HOVER` |  |
| `NONE` |  |

### VisualInteractionOptions

- Kind: structure
- The general visual interactions setup for visual publish options

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualMenuOption` | [VisualMenuOption](shapes-12.md#visualmenuoption) | no |  | The on-visual menu options for a visual. |
| `ContextMenuOption` | [ContextMenuOption](shapes-13.md#contextmenuoption) | no |  | The context menu options for a visual. |

### VisualMenuOption

- Kind: structure
- The menu options for a visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The availaiblity status of a visual's menu options. |

### VisualMessageConfiguration

- Kind: structure
- The configuration for a customizable message displayed on a visual. Supports parameter substitution in text fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no | model default `false` | Specifies whether the custom message is displayed on the visual. When set to `true`, the custom message appears in place of the default message. When set to `false` or omitted, the default message is displayed. |
| `Title` | string | no | length 0..120; pattern `^\A[\p{L}\p{M}\p{N}\s.,/\\:_()\[\]<>$!?'"#@%+&\|^\-]*\z$` | The title text of the message that is displayed on the visual. |
| `TitleVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Specifies whether the title of the message is displayed. |
| `Description` | string | no | length 0..120; pattern `^\A[\p{L}\p{M}\p{N}\s.,/\\:_()\[\]<>$!?'"#@%+&\|^\-]*\z$` | The description text of the message that is displayed on the visual. |
| `DescriptionVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Specifies whether the description of the message is displayed. |
| `LinkText` | string | no | length 0..120; pattern `^\A[\p{L}\p{M}\p{N}\s.,/\\:_()\[\]<>$!?'"#@%+&\|^\-]*\z$` | The display text of the hyperlink that is shown in the message. |
| `LinkUrl` | string | no | length 0..120; pattern `^(?i)\A(?:(?:https?://\|mailto:)\S*<<\$.+?>>\S*\|https?://[a-z\d.-]+\.[a-z]{2,63}(?::\d+)?(?:[/?#][^\s]*)?\|mailto:[^\s@]+@[a-z\d.-]+\.[a-z]{2,63})\z$` | The destination URL of the hyperlink that is shown in the message. Only valid `http`, `https`, and `mailto` URLs are supported. |
| `LinkVisibility` | [Visibility](shapes-10.md#visibility) | no |  | Specifies whether the hyperlink in the message is displayed. |

### VisualMessages

- Kind: structure
- The messages that are displayed on a visual under specific conditions, such as when the visual returns no data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NoDataMessage` | [VisualMessageConfiguration](shapes-12.md#visualmessageconfiguration) | no |  | The message that is displayed on a visual when there is no data to display. |

### VisualOptions

- Kind: structure
- The definition for a `VisualOptions`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no | length 0..256 | The type for a `VisualOptions`. |

### VisualPalette

- Kind: structure
- The visual display options for the visual palette.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChartColor` | string | no | pattern `^#[A-F0-9]{6}$` | The chart color options for the visual palette. |
| `ColorMap` | list<[DataPathColor](shapes-8.md#datapathcolor)> | no | length 0..5000 | The color map options for the visual palette. |

### VisualRole

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `COMPLIMENTARY` |  |
| `MULTI_INTENT` |  |
| `FALLBACK` |  |
| `FRAGMENT` |  |

### VisualSubtitleFontConfiguration

- Kind: structure
- Configures the display properties of the visual sub-title.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  |  |
| `TextAlignment` | [HorizontalTextAlignment](shapes-4.md#horizontaltextalignment) | no |  | Determines the alignment of visual sub-title. |
| `TextTransform` | [TextTransform](shapes-8.md#texttransform) | no |  | Determines the text transformation of visual sub-title. |

### VisualSubtitleLabelOptions

- Kind: structure
- The subtitle label options for a visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the subtitle label. |
| `FormatText` | [LongFormatText](shapes-5.md#longformattext) | no |  | The long text format of the subtitle label, such as plain text or rich text. |

### VisualTitleFontConfiguration

- Kind: structure
- Configures the display properties of the visual title.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  |  |
| `TextAlignment` | [HorizontalTextAlignment](shapes-4.md#horizontaltextalignment) | no |  | Determines the alignment of visual title. |
| `TextTransform` | [TextTransform](shapes-8.md#texttransform) | no |  | Determines the text transformation of visual title. |

### VisualTitleLabelOptions

- Kind: structure
- The title label options for a visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Visibility` | [Visibility](shapes-10.md#visibility) | no |  | The visibility of the title label. |
| `FormatText` | [ShortFormatText](shapes-7.md#shortformattext) | no |  | The short text format of the title label, such as plain text or rich text. |

### VpcConnectionProperties

- Kind: structure
- VPC connection properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConnectionArn` | string | yes |  | The Amazon Resource Name (ARN) for the VPC connection. |

### WaterfallChartAggregatedFieldWells

- Kind: structure
- The field well configuration of a waterfall visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Categories` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The category field wells of a waterfall visual. |
| `Values` | list<[MeasureField](shapes-11.md#measurefield)> | no | length 0..200 | The value field wells of a waterfall visual. |
| `Breakdowns` | list<[DimensionField](shapes-11.md#dimensionfield)> | no | length 0..200 | The breakdown field wells of a waterfall visual. |

### WaterfallChartColorConfiguration

- Kind: structure
- The color configuration of a waterfall visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupColorConfiguration` | [WaterfallChartGroupColorConfiguration](shapes-12.md#waterfallchartgroupcolorconfiguration) | no |  | The color configuration for individual groups within a waterfall visual. |

### WaterfallChartConfiguration

- Kind: structure
- The configuration for a waterfall visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldWells` | [WaterfallChartFieldWells](shapes-12.md#waterfallchartfieldwells) | no |  | The field well configuration of a waterfall visual. |
| `SortConfiguration` | [WaterfallChartSortConfiguration](shapes-12.md#waterfallchartsortconfiguration) | no |  | The sort configuration of a waterfall visual. |
| `WaterfallChartOptions` | [WaterfallChartOptions](shapes-12.md#waterfallchartoptions) | no |  | The options that determine the presentation of a waterfall visual. |
| `CategoryAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The options that determine the presentation of the category axis label. |
| `CategoryAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The options that determine the presentation of the category axis. |
| `PrimaryYAxisLabelOptions` | [ChartAxisLabelOptions](shapes-10.md#chartaxislabeloptions) | no |  | The options that determine the presentation of the y-axis label. |
| `PrimaryYAxisDisplayOptions` | [AxisDisplayOptions](shapes-12.md#axisdisplayoptions) | no |  | The options that determine the presentation of the y-axis. |
| `Legend` | [LegendOptions](shapes-10.md#legendoptions) | no |  | The legend configuration of a waterfall visual. |
| `DataLabels` | [DataLabelOptions](shapes-10.md#datalabeloptions) | no |  | The data label configuration of a waterfall visual. |
| `VisualPalette` | [VisualPalette](shapes-12.md#visualpalette) | no |  | The visual palette configuration of a waterfall visual. |
| `ColorConfiguration` | [WaterfallChartColorConfiguration](shapes-12.md#waterfallchartcolorconfiguration) | no |  | The color configuration of a waterfall visual. |
| `Interactions` | [VisualInteractionOptions](shapes-12.md#visualinteractionoptions) | no |  | The general visual interactions setup for a visual. |

### WaterfallChartFieldWells

- Kind: structure
- The field well configuration of a waterfall visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WaterfallChartAggregatedFieldWells` | [WaterfallChartAggregatedFieldWells](shapes-12.md#waterfallchartaggregatedfieldwells) | no |  | The field well configuration of a waterfall visual. |

### WaterfallChartGroupColorConfiguration

- Kind: structure
- The color configuration for individual groups within a waterfall visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PositiveBarColor` | string | no | pattern `^#[A-F0-9]{6}$` | Defines the color for the positive bars of a waterfall chart. |
| `NegativeBarColor` | string | no | pattern `^#[A-F0-9]{6}$` | Defines the color for the negative bars of a waterfall chart. |
| `TotalBarColor` | string | no | pattern `^#[A-F0-9]{6}$` | Defines the color for the total bars of a waterfall chart. |

### WaterfallChartOptions

- Kind: structure
- The options that determine the presentation of a waterfall visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalBarLabel` | string | no |  | This option determines the total bar label of a waterfall visual. |

### WaterfallChartSortConfiguration

- Kind: structure
- The sort configuration of a waterfall visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategorySort` | list<[FieldSortOptions](shapes-7.md#fieldsortoptions)> | no | length 0..100 | The sort configuration of the category fields. |
| `BreakdownItemsLimit` | [ItemsLimitConfiguration](shapes-5.md#itemslimitconfiguration) | no |  | The limit on the number of bar groups that are displayed. |

### WebCrawlerAuthType

- Kind: enum

| Value | Description |
|---|---|
| `NO_AUTH` |  |
| `BASIC_AUTH` |  |
| `FORM` |  |
| `SAML` |  |

### WebCrawlerParameters

- Kind: structure
- The parameters for a web crawler data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebCrawlerAuthType` | [WebCrawlerAuthType](shapes-12.md#webcrawlerauthtype) | yes |  | The authentication type for the web crawler. The type can be one of the following:<br>- `NO_AUTH`: No authentication required.<br>- `BASIC_AUTH`: Basic authentication using username and password.<br>- `SAML`: SAML-based authentication.<br>- `FORM`: Form-based authentication. |
| `UsernameFieldXpath` | string | no | length 1..1024 | The XPath expression for locating the username field on the login page. |
| `PasswordFieldXpath` | string | no | length 1..1024 | The XPath expression for locating the password field on the login page. |
| `UsernameButtonXpath` | string | no | length 1..1024 | The XPath expression for locating the username submit button on the login page. |
| `PasswordButtonXpath` | string | no | length 1..1024 | The XPath expression for locating the password submit button on the login page. |
| `LoginPageUrl` | string | no | length 1..1024 | The URL of the login page for the web crawler to authenticate. |
| `WebProxyHostName` | string | no | length 1..256 | The hostname of the web proxy server for the web crawler. |
| `WebProxyPortNumber` | integer | no | range 0..65535; model default `0` | The port number of the web proxy server for the web crawler. |

### WebProxyCredentials

- Kind: structure
- The credentials for authenticating with a web proxy server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebProxyUsername` | string | yes | length 1..64 | The username for authenticating with the web proxy server. |
| `WebProxyPassword` | string | yes | length 1..1024 | The password for authenticating with the web proxy server. |

### WhatIfPointScenario

- Kind: structure
- Provides the forecast to meet the target for a particular date.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | timestamp | yes |  | The date that you need the forecast results for. |
| `Value` | double | yes | model default `0` | The target value that you want to meet for the provided date. |

### WhatIfRangeScenario

- Kind: structure
- Provides the forecast to meet the target for a particular date range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartDate` | timestamp | yes |  | The start date in the date range that you need the forecast results for. |
| `EndDate` | timestamp | yes |  | The end date in the date range that you need the forecast results for. |
| `Value` | double | yes | model default `0` | The target value that you want to meet for the provided date range. |

### WidgetStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `DashboardPublishOptions`: `VisualPublishOptions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "VisualPublishOptions property will reach its end of standard support in a future release. To perform this action, use ExportWithHiddenFields.").

## Related

- [README](README.md)
