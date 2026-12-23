---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 4/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L44387-L44397 (shape `GeoSpatialCountryCode`, lines 44387-44397 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#GeoSpatialCountryCode": {
      "type": "enum",
      "members": {
        "US": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "US"
          }
        }
      }
    },
```

## Options / Props

### AmazonQInQuickSightConsoleConfigurations

- Kind: structure
- A collection of Amazon Q feature configurations in an embedded Quick Sight console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataQnA` | [DataQnAConfigurations](shapes-3.md#dataqnaconfigurations) | no |  | Adds generative Q&A capabilitiees to an embedded Quick Sight console. |
| `GenerativeAuthoring` | [GenerativeAuthoringConfigurations](shapes-4.md#generativeauthoringconfigurations) | no |  | Adds the generative BI authoring experience to an embedded Quick Sight console. |
| `ExecutiveSummary` | [ExecutiveSummaryConfigurations](shapes-3.md#executivesummaryconfigurations) | no |  | Adds the executive summaries feature to an embedded Quick Sight console. |
| `DataStories` | [DataStoriesConfigurations](shapes-3.md#datastoriesconfigurations) | no |  | Adds the data stories feature to an embedded Quick Sight console. |

### ApprovalPolicy

- Kind: structure
- A governance approval policy that specifies which principals and governed actions require approval, and which assets the policy applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9\-_]+$` | The unique identifier of the approval policy. |
| `PolicyArn` | string | yes |  | The Amazon Resource Name (ARN) of the approval policy. |
| `Name` | string | yes | length 1..256 | The name of the approval policy. |
| `Description` | string | no | length 0..1024 | A description of the approval policy. |
| `Actions` | list<[GovernedAction](shapes-4.md#governedaction)> | yes | length 1..10 | The list of governed actions that trigger the approval workflow. |
| `AssetTypes` | list<[AssetType](shapes-1.md#assettype)> | yes | length 1.. | The list of asset types that the approval policy applies to. |
| `ApplicableTo` | [ApplicableTo](shapes-1.md#applicableto) | yes |  | The scoping configuration that determines who the approval policy applies to. |
| `ApprovalGroups` | list<string> | yes | length 1.. | The list of group ARNs whose members can approve requests. |
| `CreatedAt` | timestamp | yes |  | The date and time that the approval policy was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the approval policy was last updated. |

### AthenaParameters

- Kind: structure
- Parameters for Amazon Athena.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkGroup` | string | no | length 1..128 | The workgroup that Amazon Athena uses. |
| `RoleArn` | string | no | length 20..2048 | Use the `RoleArn` structure to override an account-wide role for a specific Athena data source. For example, say an account administrator has turned off all Athena access with an account-wide role. The administrator can then use `RoleArn` to bypass the account-wide role and allow Athena access for the single Athena data source that is specified in the structure, even if the account-wide role forbidding Athena access is still active. |
| `ConsumerAccountRoleArn` | string | no | length 20..2048 | Use `ConsumerAccountRoleArn` to perform cross-account Athena access. This is an IAM role ARN in the same AWS account as the Athena resources you want to access. Provide this along with `RoleArn` to enable role-chaining, where Amazon Quick Sight first assumes the `RoleArn` and then assumes the `ConsumerAccountRoleArn` to access Athena resources. |
| `IdentityCenterConfiguration` | [IdentityCenterConfiguration](shapes-4.md#identitycenterconfiguration) | no |  | An optional parameter that configures IAM Identity Center authentication to grant Quick Sight access to your workgroup.<br>This parameter can only be specified if your Quick Sight account is configured with IAM Identity Center. |

### ClientSecretConfiguration

- Kind: structure
- The configuration of a new client secret that your IdP provides.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientSecretSourceType` | [ClientSecretSourceType](shapes-2.md#clientsecretsourcetype) | yes |  | The source of the client secret. The only valid value is `IDP_PROVIDED`: your IdP issued the secret value. |
| `ClientSecretConfigurationDetail` | [ClientSecretConfigurationDetail](shapes-4.md#clientsecretconfigurationdetail) | no |  | The details of the client secret. This is required when the `ClientSecretSourceType` is `IDP_PROVIDED`. |

### ClientSecretConfigurationDetail

- Kind: union
- The details of an IdP-provided client secret. Required when `ClientSecretSourceType` is `IDP_PROVIDED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Idp` | [IdpClientSecretInput](shapes-4.md#idpclientsecretinput) | no |  | An IdP-provided client secret, with the Amazon Web Services Secrets Manager secret ARN for each Region. |

### ColumnGroup

- Kind: structure
- Groupings of columns that work together in certain Quick Sight features. This is a variant type structure. For this structure to be valid, only one of the attributes can be non-null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeoSpatialColumnGroup` | [GeoSpatialColumnGroup](shapes-4.md#geospatialcolumngroup) | no |  | Geospatial column group that denotes a hierarchy. |

### ColumnSemanticProperty

- Kind: structure
- A semantic property for a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | [ColumnDescription](shapes-2.md#columndescription) | no |  | A description of the column. |
| `AdditionalNotes` | [AdditionalNotes](shapes-1.md#additionalnotes) | no |  | Additional notes for the column. |
| `SemanticType` | [ColumnSemanticType](shapes-4.md#columnsemantictype) | no |  | The semantic type of the column. |

### ColumnSemanticType

- Kind: structure
- The semantic type information for a column in the new data preparation experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeographicalRole` | [GeoSpatialDataRole](shapes-4.md#geospatialdatarole) | no |  | The geographical role of the column in the new data preparation experience. |

### ColumnTag

- Kind: structure
- A tag for a column in a `[TagColumnOperation](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_TagColumnOperation.html)` structure. This is a variant type structure. For this structure to be valid, only one of the attributes can be non-null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnGeographicRole` | [GeoSpatialDataRole](shapes-4.md#geospatialdatarole) | no |  | A geospatial role for a column. |
| `ColumnDescription` | [ColumnDescription](shapes-2.md#columndescription) | no |  | A description for a column. |

### ConditionalFormattingColor

- Kind: structure
- The formatting configuration for the color.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Solid` | [ConditionalFormattingSolidColor](shapes-2.md#conditionalformattingsolidcolor) | no |  | Formatting configuration for solid color. |
| `Gradient` | [ConditionalFormattingGradientColor](shapes-4.md#conditionalformattinggradientcolor) | no |  | Formatting configuration for gradient color. |

### ConditionalFormattingCustomIconCondition

- Kind: structure
- Determines the custom condition for an icon set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..4096; sensitive | The expression that determines the condition of the icon set. |
| `IconOptions` | [ConditionalFormattingCustomIconOptions](shapes-4.md#conditionalformattingcustomiconoptions) | yes |  | Custom icon options for an icon set. |
| `Color` | string | no | pattern `^#[A-F0-9]{6}$` | Determines the color of the icon. |
| `DisplayConfiguration` | [ConditionalFormattingIconDisplayConfiguration](shapes-2.md#conditionalformattingicondisplayconfiguration) | no |  | Determines the icon display configuration. |

### ConditionalFormattingCustomIconOptions

- Kind: structure
- Custom icon options for an icon set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Icon` | [Icon](shapes-4.md#icon) | no |  | Determines the type of icon. |
| `UnicodeIcon` | string | no | length 1..16; pattern `^[^\u0000-\u00FF]+$` | Determines the Unicode icon type. |

### ConditionalFormattingGradientColor

- Kind: structure
- Formatting configuration for gradient color.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..4096; sensitive | The expression that determines the formatting configuration for gradient color. |
| `Color` | [GradientColor](shapes-4.md#gradientcolor) | yes |  | Determines the color. |

### ConditionalFormattingIcon

- Kind: structure
- The formatting configuration for the icon.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IconSet` | [ConditionalFormattingIconSet](shapes-2.md#conditionalformattingiconset) | no |  | Formatting configuration for icon set. |
| `CustomCondition` | [ConditionalFormattingCustomIconCondition](shapes-4.md#conditionalformattingcustomiconcondition) | no |  | Determines the custom condition for an icon set. |

### CustomPermissions

- Kind: structure
- The custom permissions profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the custom permissions profile. |
| `CustomPermissionsName` | string | no | length 1..64; pattern `^[a-zA-Z0-9+=,.@_-]+$` | The name of the custom permissions profile. |
| `Capabilities` | [Capabilities](shapes-2.md#capabilities) | no |  | A set of actions in the custom permissions profile. |
| `Governance` | [Governance](shapes-4.md#governance) | no |  | The governance configuration for the custom permissions profile. When you enable governance for a category, Amazon Quick denies access to any current or new capability in that category unless you explicitly set that capability to `ALLOW` in `Capabilities`. |

### CustomSql

- Kind: structure
- A physical table type built from the results of the custom SQL query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the data source. |
| `Name` | string | yes | length 1..128 | A display name for the SQL query result. |
| `SqlQuery` | string | yes | length 1..168000; sensitive | The SQL query. |
| `Columns` | list<[InputColumn](shapes-4.md#inputcolumn)> | no | length 0..2048 | The column schema from the SQL query result set. |

### DefaultFreeFormLayoutConfiguration

- Kind: structure
- The options that determine the default settings of a free-form layout configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CanvasSizeOptions` | [FreeFormLayoutCanvasSizeOptions](shapes-4.md#freeformlayoutcanvassizeoptions) | yes |  | Determines the screen canvas size options for a free-form layout. |

### ErrorInfo

- Kind: structure
- Error information for the SPICE ingestion of a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [IngestionErrorType](shapes-4.md#ingestionerrortype) | no |  | Error type. |
| `Message` | string | no |  | Error message. |

### ExternalIdpConfidentialAuthCodeAuthorizingConfigInput

- Kind: structure
- The configuration for an external OpenID Connect IdP that uses a confidential client. Provide the first client secret here. To add or remove client secrets later, use `CreateAccessControlApplicationSecret` and `DeleteAccessControlApplicationSecret`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..256 | The OAuth 2.0 client ID. |
| `IssuerUrl` | string | yes | length 1..2048; pattern `^https?://[-a-zA-Z0-9+&@/%=~_\|!:,.;]*[-a-zA-Z0-9+&@/%=~_\|]$` | The issuer URL of the external OpenID Connect IdP. |
| `ClientSecret` | [IdpClientSecretInput](shapes-4.md#idpclientsecretinput) | yes |  | The first client secret of the confidential client. |

### FlowPublishState

- Kind: enum

| Value | Description |
|---|---|
| `PUBLISHED` |  |
| `DRAFT` |  |
| `PENDING_APPROVAL` |  |

### FlowSummary

- Kind: structure
- The basic information of the flow exluding its definition specifying the steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the flow. |
| `FlowId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the flow. |
| `Name` | string | yes | length 1..128 | The display name of the flow. |
| `Description` | string | no | length 0..1024 | The description of the flow. |
| `CreatedTime` | timestamp | yes |  | The time this flow was created. |
| `CreatedBy` | string | no |  | The identifier of the principal who created the flow. |
| `LastUpdatedTime` | timestamp | no |  | The last time this flow was modified. |
| `LastUpdatedBy` | string | no |  | The identifier of the last principal who updated the flow. |
| `PublishState` | [FlowPublishState](shapes-4.md#flowpublishstate) | no |  | The publish state for the flow. The valid values are `DRAFT`, `PUBLISHED`, or `PENDING_APPROVAL`. |
| `RunCount` | integer | no | model default `0` | The number of runs done for the flow. |
| `UserCount` | integer | no | model default `0` | The number of users who have used the flow. |
| `LastPublishedBy` | string | no |  | The identifier of the last principal who published the flow. |
| `LastPublishedAt` | timestamp | no |  | The last time this flow was published. |

### FolderFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `PARENT_FOLDER_ARN` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `QUICKSIGHT_OWNER` |  |
| `QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `FOLDER_NAME` |  |

### FolderSearchFilter

- Kind: structure
- A filter to use to search an Quick Sight folder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [FilterOperator](shapes-3.md#filteroperator) | no |  | The comparison operator that you want to use as a filter, for example `"Operator": "StringEquals"`. Valid values are `"StringEquals"` and `"StringLike"`.<br>If you set the operator value to `"StringEquals"`, you need to provide an ownership related filter in the `"NAME"` field and the arn of the user or group whose folders you want to search in the `"Value"` field. For example, `"Name":"DIRECT_QUICKSIGHT_OWNER", "Operator": "StringEquals", "Value": "arn:aws:quicksight:us-east-1:1:user/default/UserName1"`.<br>If you set the value to `"StringLike"`, you need to provide the name of the folders you are searching for. For example, `"Name":"FOLDER_NAME", "Operator": "StringLike", "Value": "Test"`. The `"StringLike"` operator only supports the `NAME` value `FOLDER_NAME`. |
| `Name` | [FolderFilterAttribute](shapes-4.md#folderfilterattribute) | no |  | The name of a value that you want to use in the filter. For example, `"Name": "QUICKSIGHT_OWNER"`.<br>Valid values are defined as follows:<br>- `QUICKSIGHT_VIEWER_OR_OWNER`: Provide an ARN of a user or group, and any folders with that ARN listed as one of the folder's owners or viewers are returned. Implicit permissions from folders or groups are considered.<br>- `QUICKSIGHT_OWNER`: Provide an ARN of a user or group, and any folders with that ARN listed as one of the owners of the folders are returned. Implicit permissions from folders or groups are considered.<br>- `DIRECT_QUICKSIGHT_SOLE_OWNER`: Provide an ARN of a user or group, and any folders with that ARN listed as the only owner of the folder are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_OWNER`: Provide an ARN of a user or group, and any folders with that ARN listed as one of the owners of the folders are returned. Implicit permissions from folders or groups are not considered.<br>- `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER`: Provide an ARN of a user or group, and any folders with that ARN listed as one of the owners or viewers of the folders are returned. Implicit permissions from folders or groups are not considered.<br>- `FOLDER_NAME`: Any folders whose names have a substring match to this value will be returned.<br>- `PARENT_FOLDER_ARN`: Provide an ARN of a folder, and any folders that are directly under that parent folder are returned. If you choose to use this option and leave the value blank, all root-level folders in the account are returned. |
| `Value` | string | no |  | The value of the named item (in this example, `PARENT_FOLDER_ARN`), that you want to use as a filter. For example, `"Value": "arn:aws:quicksight:us-east-1:1:folder/folderId"`. |

### FolderType

- Kind: enum

| Value | Description |
|---|---|
| `SHARED` |  |
| `RESTRICTED` |  |

### Font

- Kind: structure
- Determines the font settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FontFamily` | string | no | length 0..256 | Determines the font family settings. |

### FontDecoration

- Kind: enum

| Value | Description |
|---|---|
| `UNDERLINE` |  |
| `NONE` |  |

### FontStyle

- Kind: enum

| Value | Description |
|---|---|
| `NORMAL` |  |
| `ITALIC` |  |

### FontWeight

- Kind: structure
- The option that determines the text display weight, or boldness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [FontWeightName](shapes-4.md#fontweightname) | no |  | The lexical name for the level of boldness of the text display. |

### FontWeightName

- Kind: enum

| Value | Description |
|---|---|
| `NORMAL` |  |
| `BOLD` |  |

### ForecastComputationSeasonality

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `CUSTOM` |  |

### FreeFormLayoutCanvasSizeOptions

- Kind: structure
- Configuration options for the canvas of a free-form layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScreenCanvasSizeOptions` | [FreeFormLayoutScreenCanvasSizeOptions](shapes-4.md#freeformlayoutscreencanvassizeoptions) | no |  | The options that determine the sizing of the canvas used in a free-form layout. |

### FreeFormLayoutScreenCanvasSizeOptions

- Kind: structure
- The options that determine the sizing of the canvas used in a free-form layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptimizedViewPortWidth` | string | yes |  | The width that the view port will be optimized for when the layout renders. |

### FunnelChartMeasureDataLabelStyle

- Kind: enum

| Value | Description |
|---|---|
| `VALUE_ONLY` |  |
| `PERCENTAGE_BY_FIRST_STAGE` |  |
| `PERCENTAGE_BY_PREVIOUS_STAGE` |  |
| `VALUE_AND_PERCENTAGE_BY_FIRST_STAGE` |  |
| `VALUE_AND_PERCENTAGE_BY_PREVIOUS_STAGE` |  |

### GaugeChartArcConditionalFormatting

- Kind: structure
- The options that determine the presentation of the arc of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForegroundColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | no |  | The conditional formatting of the arc foreground color. |

### GaugeChartColorConfiguration

- Kind: structure
- The color configuration of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForegroundColor` | string | no | pattern `^#[A-F0-9]{6}$` | The foreground color configuration of a `GaugeChartVisual`. |
| `BackgroundColor` | string | no | pattern `^#[A-F0-9]{6}$` | The background color configuration of a `GaugeChartVisual`. |

### GaugeChartConditionalFormatting

- Kind: structure
- The conditional formatting of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionalFormattingOptions` | list<[GaugeChartConditionalFormattingOption](shapes-4.md#gaugechartconditionalformattingoption)> | no | length 0..100 | Conditional formatting options of a `GaugeChartVisual`. |

### GaugeChartConditionalFormattingOption

- Kind: structure
- Conditional formatting options of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryValue` | [GaugeChartPrimaryValueConditionalFormatting](shapes-4.md#gaugechartprimaryvalueconditionalformatting) | no |  | The conditional formatting for the primary value of a `GaugeChartVisual`. |
| `Arc` | [GaugeChartArcConditionalFormatting](shapes-4.md#gaugechartarcconditionalformatting) | no |  | The options that determine the presentation of the arc of a `GaugeChartVisual`. |

### GaugeChartPrimaryValueConditionalFormatting

- Kind: structure
- The conditional formatting for the primary value of a `GaugeChartVisual`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | no |  | The conditional formatting of the primary value text color. |
| `Icon` | [ConditionalFormattingIcon](shapes-4.md#conditionalformattingicon) | no |  | The conditional formatting of the primary value icon. |

### GeneratedAnswerResult

- Kind: structure
- The QA result that is made from generated answer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuestionText` | string | no | length 1..1024; sensitive | The question text. |
| `AnswerStatus` | [GeneratedAnswerStatus](shapes-4.md#generatedanswerstatus) | no |  | The answer status of the generated answer. |
| `TopicId` | string | no | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the topic. |
| `TopicName` | string | no | length 1..128 | The name of the topic. |
| `Restatement` | string | no | length 1..1024; sensitive | The restatement for the answer. |
| `QuestionId` | string | no | length 0..64; pattern `^[a-zA-Z0-9-]+$` | The ID of the question. |
| `AnswerId` | string | no | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The ID of the answer. |
| `QuestionUrl` | string | no |  | The URL of the question. |

### GeneratedAnswerStatus

- Kind: enum

| Value | Description |
|---|---|
| `ANSWER_GENERATED` |  |
| `ANSWER_RETRIEVED` |  |
| `ANSWER_DOWNGRADE` |  |

### GenerativeAuthoringConfigurations

- Kind: structure
- The generative BI authoring settings of an embedded Quick Sight console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | The generative BI authoring settings of an embedded Quick Sight console. |

### GeoSpatialColumnGroup

- Kind: structure
- Geospatial column group that denotes a hierarchy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64 | A display name for the hierarchy. |
| `CountryCode` | [GeoSpatialCountryCode](shapes-4.md#geospatialcountrycode) | no |  | Country code. |
| `Columns` | list<string> | yes | length 1..16 | Columns in this hierarchy. |

### GeoSpatialCountryCode

- Kind: enum

| Value | Description |
|---|---|
| `US` |  |

### GeoSpatialDataRole

- Kind: enum

| Value | Description |
|---|---|
| `COUNTRY` |  |
| `STATE` |  |
| `COUNTY` |  |
| `CITY` |  |
| `POSTCODE` |  |
| `LONGITUDE` |  |
| `LATITUDE` |  |

### GeocodePreference

- Kind: structure
- The geocode preference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestKey` | [GeocoderHierarchy](shapes-4.md#geocoderhierarchy) | yes |  | The unique request key for the geocode preference. |
| `Preference` | [GeocodePreferenceValue](shapes-4.md#geocodepreferencevalue) | yes |  | The preference definition for the geocode preference. |

### GeocodePreferenceValue

- Kind: union
- The preference value for the geocode preference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeocoderHierarchy` | [GeocoderHierarchy](shapes-4.md#geocoderhierarchy) | no |  | The preference hierarchy for the geocode preference. |
| `Coordinate` | [Coordinate](shapes-2.md#coordinate) | no |  | The preference coordinate for the geocode preference. |

### GeocoderHierarchy

- Kind: structure
- The preference hierarchy for the geocode preference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Country` | string | no | length 0..3000 | The country value for the preference hierarchy. |
| `State` | string | no | length 0..3000 | The state/region value for the preference hierarchy. |
| `County` | string | no | length 0..3000 | The county/district value for the preference hierarchy. |
| `City` | string | no | length 0..3000 | The city value for the preference hierarchy. |
| `PostCode` | string | no | length 0..3000 | The postcode value for the preference hierarchy. |

### GeospatialCategoricalDataColor

- Kind: structure
- The categorical data color for a single category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Color` | string | yes | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | The color and opacity values for the category data color. |
| `DataValue` | string | yes |  | The data value for the category data color. |

### GeospatialCircleRadius

- Kind: structure
- The geospatial radius for a circle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Radius` | double | no | range 0.. | The positive value for the radius of a circle. |

### GeospatialColorState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### GeospatialCoordinateBounds

- Kind: structure
- The bound options (north, south, west, east) of the geospatial window options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `North` | double | yes | range -90..90 | The latitude of the north bound of the geospatial coordinate bounds. |
| `South` | double | yes | range -90..90 | The latitude of the south bound of the geospatial coordinate bounds. |
| `West` | double | yes | range -1800..1800 | The longitude of the west bound of the geospatial coordinate bounds. |
| `East` | double | yes | range -1800..1800 | The longitude of the east bound of the geospatial coordinate bounds. |

### GeospatialDataSourceItem

- Kind: structure
- The data source properties for the geospatial data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticFileDataSource` | [GeospatialStaticFileSource](shapes-4.md#geospatialstaticfilesource) | no |  | The static file data source properties for the geospatial data. |

### GeospatialGradientStepColor

- Kind: structure
- The gradient step color for a single step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Color` | string | yes | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | The color and opacity values for the gradient step color. |
| `DataValue` | double | yes | model default `0` | The data value for the gradient step color. |

### GeospatialHeatmapColorScale

- Kind: structure
- The color scale specification for the heatmap point style.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Colors` | list<[GeospatialHeatmapDataColor](shapes-4.md#geospatialheatmapdatacolor)> | no | length 2..2 | The list of colors to be used in heatmap point style. |

### GeospatialHeatmapConfiguration

- Kind: structure
- The heatmap configuration of the geospatial point style.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeatmapColor` | [GeospatialHeatmapColorScale](shapes-4.md#geospatialheatmapcolorscale) | no |  | The color scale specification for the heatmap point style. |

### GeospatialHeatmapDataColor

- Kind: structure
- The color to be used in the heatmap point style.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Color` | string | yes | pattern `^#[A-F0-9]{6}$` | The hex color to be used in the heatmap point style. |

### GeospatialLayerType

- Kind: enum

| Value | Description |
|---|---|
| `POINT` |  |
| `LINE` |  |
| `POLYGON` |  |

### GeospatialLineWidth

- Kind: structure
- The width properties for a line.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineWidth` | double | no | range 0.. | The positive value for the width of a line. |

### GeospatialMapNavigation

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### GeospatialMapState

- Kind: structure
- The map state properties for a map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bounds` | [GeospatialCoordinateBounds](shapes-4.md#geospatialcoordinatebounds) | no |  |  |
| `MapNavigation` | [GeospatialMapNavigation](shapes-4.md#geospatialmapnavigation) | no |  | Enables or disables map navigation for a map. |

### GeospatialMapStyleOptions

- Kind: structure
- The map style options of the geospatial map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseMapStyle` | [BaseMapStyleType](shapes-1.md#basemapstyletype) | no |  | The base map style of the geospatial map. |

### GeospatialNullDataSettings

- Kind: structure
- The properties for the visualization of null data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SymbolStyle` | [GeospatialNullSymbolStyle](shapes-4.md#geospatialnullsymbolstyle) | yes |  | The symbol style for null data. |

### GeospatialNullSymbolStyle

- Kind: structure
- The symbol style for null data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FillColor` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | The color and opacity values for the fill color. |
| `StrokeColor` | string | no | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | The color and opacity values for the stroke color. |
| `StrokeWidth` | double | no | range 0.. | The width of the border stroke. |

### GeospatialSelectedPointStyle

- Kind: enum

| Value | Description |
|---|---|
| `POINT` |  |
| `CLUSTER` |  |
| `HEATMAP` |  |

### GeospatialSolidColor

- Kind: structure
- The definition for a solid color.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Color` | string | yes | pattern `^#[A-F0-9]{6}(?:[A-F0-9]{2})?$` | The color and opacity values for the color. |
| `State` | [GeospatialColorState](shapes-4.md#geospatialcolorstate) | no |  | Enables and disables the view state of the color. |

### GeospatialStaticFileSource

- Kind: structure
- The source properties for a geospatial static file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticFileId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the static file. |

### GoogleDriveParameters

- Kind: structure
- The connection parameters for a Google Drive data source. Provide these parameters in the `DataSourceParameters` object when you create or update a data source that uses Google Drive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthType` | [AuthType](shapes-1.md#authtype) | no |  | The authentication type for the Google Drive data source. Valid values include:<br>- `SERVICE_ACCOUNT` – Server-to-server authentication using a Google service account key.<br>- `THREE_LEGGED_OAUTH` – Interactive OAuth that requires user consent. |

### Governance

- Kind: structure
- Contains the governance configuration for a custom permissions profile. When governance controls are defined for a category, any capabilities in that category not explicitly set to `ALLOW` in `Capabilities` are denied. Even newly added capabilities in the category are implicitly disabled when Amazon Quick releases them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultCategoryEffects` | map<string, [DefaultCategoryEffect](shapes-3.md#defaultcategoryeffect)> | no | length 0..50 | A map of `DefaultCategoryEffects`. |

### GovernedAction

- Kind: enum

| Value | Description |
|---|---|
| `SHARE` |  |
| `PUBLISH` |  |

### GradientColor

- Kind: structure
- Determines the gradient color settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Stops` | list<[GradientStop](shapes-4.md#gradientstop)> | no | length 0..100 | The list of gradient color stops. |

### GradientStop

- Kind: structure
- Determines the gradient stop configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GradientOffset` | double | yes | model default `0` | Determines gradient offset value. |
| `DataValue` | double | no |  | Determines the data value. |
| `Color` | string | no | pattern `^#[A-F0-9]{6}$` | Determines the color. |

### Group

- Kind: structure
- A group in Quick Sight consists of a set of users. You can use groups to make it easier to manage access and security.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) for the group. |
| `GroupName` | string | no | length 1..; pattern `^[\u0020-\u00FF]+$` | The name of the group. |
| `Description` | string | no | length 1..512 | The group description. |
| `PrincipalId` | string | no |  | The principal ID of the group. |

### GroupFilterAttribute

- Kind: enum

| Value | Description |
|---|---|
| `GROUP_NAME` |  |

### GroupFilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `StartsWith` |  |

### GroupMember

- Kind: structure
- A member of an Quick Sight group. Currently, group members must be users. Groups can't be members of another group. .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) for the group member (user). |
| `MemberName` | string | no | length 1..256; pattern `^[\u0020-\u00FF]+$` | The name of the group member (user). |

### GroupSearchFilter

- Kind: structure
- A `GroupSearchFilter` object that you want to apply to your search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [GroupFilterOperator](shapes-4.md#groupfilteroperator) | yes |  | The comparison operator that you want to use as a filter, for example `"Operator": "StartsWith"`. Currently, the only supported operator is `StartsWith`. |
| `Name` | [GroupFilterAttribute](shapes-4.md#groupfilterattribute) | yes |  | The name of the value that you want to use as a filter, for example `"Name": "GROUP_NAME"`. Currently, the only supported name is `GROUP_NAME`. |
| `Value` | string | yes |  | The value of the named item, in this case `GROUP_NAME`, that you want to use as a filter. |

### GutterStyle

- Kind: structure
- The display options for gutter spacing between tiles on a sheet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Show` | boolean | no |  | This Boolean value controls whether to display a gutter space between sheet tiles. |

### HierarchyFilterLevel

- Kind: structure
- One level of the drill-down path of a `HierarchyFilter`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that this level of the hierarchy drills down by. This column must belong to the same dataset as `HierarchyFilter$Column`. |

### HierarchyFilterMatchOperator

- Kind: enum

| Value | Description |
|---|---|
| `INCLUDE` |  |
| `EXCLUDE` |  |

### HierarchyFilterNode

- Kind: structure
- A node in the selection tree of a `HierarchyFilter`. Each node records the values that are selected at one level of the hierarchy. Nodes nest through `Children` to record selections at deeper levels.<br>The tree cannot be deeper than the number of levels declared in `HierarchyLevels`. A tree can be a maximum of 5 levels deep, and a node can have a maximum of 1,000 children.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that this node selects values from. This column must match the column of the corresponding level in `HierarchyFilter$HierarchyLevels`. The node at depth 1 must match the first level, the node at depth 2 must match the second level, and so on. |
| `ParentValue` | string | no | length 0..512; sensitive | The value in the parent node's `HierarchyValues` that this node belongs to. When a parent selects several values, each of its children repeats one of them here to identify which branch of the hierarchy that child describes.<br>Omit this attribute on the root node of `HierarchyTree`, which has no parent. |
| `HierarchyValues` | list<string> | no | length 0..2000 | The values that are selected at this level of the hierarchy. You can specify a maximum of 2,000 values per node. |
| `Children` | list<[HierarchyFilterNode](shapes-4.md#hierarchyfilternode)> | no | length 0..1000 | The nodes that record the selections at the next level of the hierarchy. You can specify a maximum of 1,000 children per node. |

### HistogramBinOptions

- Kind: structure
- The options that determine the presentation of histogram bins.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectedBinType` | [HistogramBinType](shapes-4.md#histogrambintype) | no |  | The options that determine the selected bin type. |
| `BinCount` | [BinCountOptions](shapes-1.md#bincountoptions) | no |  | The options that determine the bin count of a histogram. |
| `BinWidth` | [BinWidthOptions](shapes-1.md#binwidthoptions) | no |  | The options that determine the bin width of a histogram. |
| `StartValue` | double | no |  | The options that determine the bin start value. |

### HistogramBinType

- Kind: enum

| Value | Description |
|---|---|
| `BIN_COUNT` |  |
| `BIN_WIDTH` |  |

### HorizontalTextAlignment

- Kind: enum

| Value | Description |
|---|---|
| `LEFT` |  |
| `CENTER` |  |
| `RIGHT` |  |
| `AUTO` |  |

### IAMConnectionMetadata

- Kind: structure
- Authentication metadata for IAM-based connections, used for first-party Amazon Web Services service integrations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role to assume for authentication with Amazon Web Services services. This IAM role should be in the same account as Quick Sight. |

### IAMPolicyAssignment

- Kind: structure
- An Identity and Access Management (IAM) policy assignment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `AssignmentId` | string | no |  | Assignment ID. |
| `AssignmentName` | string | no | length 1..; pattern `^(?=^.{2,256}$)(?!.*\s)[0-9a-zA-Z-_.:=+@]*$` | Assignment name. |
| `PolicyArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM policy. |
| `Identities` | map<string, list<string>> | no |  | Identities. |
| `AssignmentStatus` | [AssignmentStatus](shapes-1.md#assignmentstatus) | no |  | Assignment status. |

### IAMPolicyAssignmentSummary

- Kind: structure
- IAM policy assignment summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssignmentName` | string | no | length 1..; pattern `^(?=^.{2,256}$)(?!.*\s)[0-9a-zA-Z-_.:=+@]*$` | Assignment name. |
| `AssignmentStatus` | [AssignmentStatus](shapes-1.md#assignmentstatus) | no |  | Assignment status. |

### Icon

- Kind: enum

| Value | Description |
|---|---|
| `CARET_UP` |  |
| `CARET_DOWN` |  |
| `PLUS` |  |
| `MINUS` |  |
| `ARROW_UP` |  |
| `ARROW_DOWN` |  |
| `ARROW_LEFT` |  |
| `ARROW_UP_LEFT` |  |
| `ARROW_DOWN_LEFT` |  |
| `ARROW_RIGHT` |  |
| `ARROW_UP_RIGHT` |  |
| `ARROW_DOWN_RIGHT` |  |
| `FACE_UP` |  |
| `FACE_DOWN` |  |
| `FACE_FLAT` |  |
| `ONE_BAR` |  |
| `TWO_BAR` |  |
| `THREE_BAR` |  |
| `CIRCLE` |  |
| `TRIANGLE` |  |
| `SQUARE` |  |
| `FLAG` |  |
| `THUMBS_UP` |  |
| `THUMBS_DOWN` |  |
| `CHECKMARK` |  |
| `X` |  |

### IdcTrustedTokenIssuerConfig

- Kind: structure
- A trusted token issuer configuration. When you provide it, Quick Sight authenticates the user with the external IdP and then exchanges the token with IAM Identity Center through the specified trusted token issuer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdcTrustedTokenIssuerArn` | string | yes | length 20..1284; pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):sso::\d{12}:trustedTokenIssuer/(sso)?ins-[a-zA-Z0-9-.]{16}/tti-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the trusted token issuer in IAM Identity Center. |

### Identifier

- Kind: structure
- The definition for the identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes | length 0..256 | The identity of the identifier. |

### IdentityCenterConfiguration

- Kind: structure
- The parameters for an IAM Identity Center configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableIdentityPropagation` | boolean | no |  | A Boolean option that controls whether Trusted Identity Propagation should be used. |

### IdentityStore

- Kind: enum

| Value | Description |
|---|---|
| `QUICKSIGHT` |  |

### IdentityType

- Kind: enum

| Value | Description |
|---|---|
| `IAM` |  |
| `QUICKSIGHT` |  |
| `IAM_IDENTITY_CENTER` |  |

### IdentityTypeNotSupportedException

- Kind: structure (error, client, HTTP 403)
- The identity type specified isn't supported. Supported identity types include `IAM` and `QUICKSIGHT`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### IdpAuthorizingConfig

- Kind: structure
- The identity provider configuration of an access control application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdpAuthorizingType` | [IdpAuthorizingType](shapes-4.md#idpauthorizingtype) | yes |  | How users of the access control application are authenticated. |
| `IdpAuthorizingConfigurationDetail` | [IdpAuthorizingConfigurationDetail](shapes-4.md#idpauthorizingconfigurationdetail) | no |  | The details of the external IdP configuration. This is present when the `IdpAuthorizingType` is `EXTERNAL_IDP_PUBLIC_AUTH_CODE` or `EXTERNAL_IDP_CONFIDENTIAL_AUTH_CODE`. |
| `IdcTrustedTokenIssuerConfiguration` | [IdcTrustedTokenIssuerConfig](shapes-4.md#idctrustedtokenissuerconfig) | no |  | A trusted token issuer configuration. When you provide it, Quick Sight authenticates the user with the external IdP and then exchanges the token with IAM Identity Center through the specified trusted token issuer. You can't change it after the application is created. |

### IdpAuthorizingConfigInput

- Kind: structure
- The identity provider configuration for a new access control application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdpAuthorizingType` | [IdpAuthorizingType](shapes-4.md#idpauthorizingtype) | yes |  | How users of the access control application are authenticated. |
| `IdpAuthorizingConfigurationDetailInput` | [IdpAuthorizingConfigurationDetailInput](shapes-4.md#idpauthorizingconfigurationdetailinput) | no |  | The details of the external IdP configuration. This is present when the `IdpAuthorizingType` is `EXTERNAL_IDP_PUBLIC_AUTH_CODE` or `EXTERNAL_IDP_CONFIDENTIAL_AUTH_CODE`. |
| `IdcTrustedTokenIssuerConfiguration` | [IdcTrustedTokenIssuerConfig](shapes-4.md#idctrustedtokenissuerconfig) | no |  | A trusted token issuer configuration. When you provide it, Quick Sight authenticates the user with the external IdP and then exchanges the token with IAM Identity Center through the specified trusted token issuer. You can't change it after the application is created.<br>This is required when the application uses an external IdP and its namespace uses IAM Identity Center. |

### IdpAuthorizingConfigSummary

- Kind: structure
- A summary of the identity provider configuration of an access control application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdpAuthorizingType` | [IdpAuthorizingType](shapes-4.md#idpauthorizingtype) | yes |  | How users of the access control application are authenticated. |
| `IdpAuthorizingConfigurationSummaryDetail` | [IdpAuthorizingConfigurationSummaryDetail](shapes-4.md#idpauthorizingconfigurationsummarydetail) | no |  | The details of the external IdP configuration. This is present when the `IdpAuthorizingType` is `EXTERNAL_IDP_PUBLIC_AUTH_CODE` or `EXTERNAL_IDP_CONFIDENTIAL_AUTH_CODE`. |
| `IdcTrustedTokenIssuerConfiguration` | [IdcTrustedTokenIssuerConfig](shapes-4.md#idctrustedtokenissuerconfig) | no |  | A trusted token issuer configuration. When you provide it, Quick Sight authenticates the user with the external IdP and then exchanges the token with IAM Identity Center through the specified trusted token issuer. You can't change it after the application is created. |

### IdpAuthorizingConfigUpdateInput

- Kind: structure
- The identity provider settings to update. To manage client secrets, use the client secret operations instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdpAuthorizingType` | [IdpAuthorizingType](shapes-4.md#idpauthorizingtype) | yes |  | How users of the access control application are authenticated. |
| `IdpAuthorizingConfigurationDetailInput` | [IdpAuthorizingConfigurationDetailUpdateInput](shapes-4.md#idpauthorizingconfigurationdetailupdateinput) | no |  | The details of the external IdP configuration. This is present when the `IdpAuthorizingType` is `EXTERNAL_IDP_PUBLIC_AUTH_CODE` or `EXTERNAL_IDP_CONFIDENTIAL_AUTH_CODE`. |
| `IdcTrustedTokenIssuerConfiguration` | [IdcTrustedTokenIssuerConfig](shapes-4.md#idctrustedtokenissuerconfig) | no |  | A trusted token issuer configuration. When you provide it, Quick Sight authenticates the user with the external IdP and then exchanges the token with IAM Identity Center through the specified trusted token issuer. You can't change it after the application is created. |

### IdpAuthorizingConfigurationDetail

- Kind: union
- The details of the identity provider configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExternalIdpPublicAuthCode` | [ExternalIdpPublicAuthCodeAuthorizingConfig](shapes-3.md#externalidppublicauthcodeauthorizingconfig) | no |  | The configuration for an external IdP with a public client. |
| `ExternalIdpConfidentialAuthCode` | [ExternalIdpConfidentialAuthCodeAuthorizingConfig](shapes-3.md#externalidpconfidentialauthcodeauthorizingconfig) | no |  | The configuration for an external IdP with a confidential client. |

### IdpAuthorizingConfigurationDetailInput

- Kind: union
- The details of the identity provider configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExternalIdpPublicAuthCode` | [ExternalIdpPublicAuthCodeAuthorizingConfig](shapes-3.md#externalidppublicauthcodeauthorizingconfig) | no |  | The configuration for an external IdP with a public client. |
| `ExternalIdpConfidentialAuthCode` | [ExternalIdpConfidentialAuthCodeAuthorizingConfigInput](shapes-4.md#externalidpconfidentialauthcodeauthorizingconfiginput) | no |  | The configuration for an external IdP with a confidential client. |

### IdpAuthorizingConfigurationDetailUpdateInput

- Kind: union
- The identity provider details to update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExternalIdpPublicAuthCode` | [ExternalIdpPublicAuthCodeAuthorizingConfig](shapes-3.md#externalidppublicauthcodeauthorizingconfig) | no |  | The configuration for an external IdP with a public client. |
| `ExternalIdpConfidentialAuthCode` | [ExternalIdpConfidentialAuthCodeAuthorizingConfigUpdateInput](shapes-3.md#externalidpconfidentialauthcodeauthorizingconfigupdateinput) | no |  | The configuration for an external IdP with a confidential client. |

### IdpAuthorizingConfigurationSummaryDetail

- Kind: union
- A summary of the identity provider configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExternalIdpPublicAuthCode` | [ExternalIdpPublicAuthCodeAuthorizingConfig](shapes-3.md#externalidppublicauthcodeauthorizingconfig) | no |  | The configuration for an external IdP with a public client. |
| `ExternalIdpConfidentialAuthCode` | [ExternalIdpConfidentialAuthCodeAuthorizingConfigSummary](shapes-3.md#externalidpconfidentialauthcodeauthorizingconfigsummary) | no |  | The configuration for an external IdP with a confidential client. |

### IdpAuthorizingType

- Kind: enum
- How users of the access control application are authenticated. Valid values are the following:<br>- `EXTERNAL_IDP_PUBLIC_AUTH_CODE`: An external OpenID Connect IdP, using the authorization code flow with PKCE and a public client.<br>- `EXTERNAL_IDP_CONFIDENTIAL_AUTH_CODE`: An external OpenID Connect IdP, using the authorization code flow with a confidential client that has a client secret.<br>- `QUICK_MANAGED_AUTH_CODE`: Quick Sight authenticates users.<br>- `IDC_AUTH_CODE`: IAM Identity Center authenticates users.

| Value | Description |
|---|---|
| `EXTERNAL_IDP_PUBLIC_AUTH_CODE` |  |
| `EXTERNAL_IDP_CONFIDENTIAL_AUTH_CODE` |  |
| `QUICK_MANAGED_AUTH_CODE` |  |
| `IDC_AUTH_CODE` |  |

### IdpClientSecretInput

- Kind: structure
- An IdP-provided client secret that you store in Amazon Web Services Secrets Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionalSecretManagerArns` | map<string, string> | yes | length 1..10 | The ARN of the Amazon Web Services Secrets Manager secret that holds the client secret, for each Region. |

### Image

- Kind: structure
- The logo image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [ImageSource](shapes-4.md#imagesource) | no |  | The source of the logo image. |
| `GeneratedImageUrl` | string | no |  | The URL that points to the generated logo image. |

### ImageConfiguration

- Kind: structure
- The logo image configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [ImageSource](shapes-4.md#imagesource) | no |  | The source of the image. |

### ImageCustomActionTrigger

- Kind: enum

| Value | Description |
|---|---|
| `CLICK` |  |
| `MENU` |  |

### ImageExtractionConfiguration

- Kind: structure
- The configuration for image extraction from knowledge base documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageExtractionStatus` | [ImageExtractionStatus](shapes-4.md#imageextractionstatus) | yes |  | The status of image extraction. Valid values are ENABLED and DISABLED. |

### ImageExtractionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ImageInteractionOptions

- Kind: structure
- The general image interactions setup for image publish options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageMenuOption` | [ImageMenuOption](shapes-4.md#imagemenuoption) | no |  | The menu options for the image. |

### ImageMenuOption

- Kind: structure
- The menu options for the interactions of an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | The availability status of the image menu. If the value of this property is set to `ENABLED`, dashboard readers can interact with the image menu. |

### ImageSet

- Kind: structure
- The image set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Original` | [Image](shapes-4.md#image) | yes |  | The original image. |
| `Height64` | [Image](shapes-4.md#image) | no |  | The image with the height set to 64 pixels. |
| `Height32` | [Image](shapes-4.md#image) | no |  | The image with the height set to 32 pixels. |

### ImageSetConfiguration

- Kind: structure
- The image set configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Original` | [ImageConfiguration](shapes-4.md#imageconfiguration) | yes |  | The original image. |

### ImageSource

- Kind: union
- The source of the image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicUrl` | string | no |  | The public URL that points to the source image. |
| `S3Uri` | string | no |  | The Amazon S3 URI that points to the source image. |

### ImpalaParameters

- Kind: structure
- The parameters that are required to connect to a Impala data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | The host name of the Impala data source. |
| `Port` | integer | yes | range 1..65535 | The port of the Impala data source. |
| `Database` | string | no | length 1..128 | The database of the Impala data source. |
| `SqlEndpointPath` | string | yes | length 1..4096 | The HTTP path of the Impala data source. |

### ImportTableOperation

- Kind: structure
- A transform operation that imports data from a source table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..64 | Alias for this operation. |
| `Source` | [ImportTableOperationSource](shapes-4.md#importtableoperationsource) | yes |  | The source configuration that specifies which source table to import and any column mappings. |

### ImportTableOperationSource

- Kind: structure
- Specifies the source table and column mappings for an import table operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceTableId` | string | yes | length 1..64; pattern `^[0-9a-zA-Z-]*$` | The identifier of the source table to import data from. |
| `ColumnIdMappings` | list<[DataSetColumnIdMapping](shapes-3.md#datasetcolumnidmapping)> | no | length 1..2048 | The mappings between source column identifiers and target column identifiers during the import. |

### InboundConnector

- Kind: structure
- An inbound connector. To read or change the access control applications that are associated with the connector, use `ListInboundConnectorApplicationAssociations` and `UpdateInboundConnectorApplicationAssociations`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InboundConnectorId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the inbound connector. |
| `Arn` | string | yes |  | The ARN of the inbound connector. |
| `Name` | string | yes | length 1..128 | The name of the inbound connector. |
| `Status` | [InboundConnectorStatus](shapes-4.md#inboundconnectorstatus) | yes |  | The status of the inbound connector. |
| `TenantUrl` | string | yes |  | The endpoint URL that clients use to reach Quick Sight through the inbound connector. |
| `CreatedTime` | timestamp | yes |  | The time when the inbound connector was created. |
| `LastUpdatedTime` | timestamp | yes |  | The time when the inbound connector was last updated. |
| `InboundConnectorConfiguration` | [InboundConnectorConfig](shapes-4.md#inboundconnectorconfig) | yes |  | The configuration of the inbound connector. |
| `Description` | string | no | length 1..512; pattern `^[A-Za-z0-9 _.,!?\-]*$` | The description of the inbound connector. |

### InboundConnectorApplicationAssociationSummary

- Kind: structure
- An association between an inbound connector and an access control application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessControlApplicationArn` | string | yes |  | The ARN of the associated access control application. |
| `CreatedTime` | timestamp | yes |  | The time when the association was created. |

### InboundConnectorConfig

- Kind: structure
- The configuration of an inbound connector, including its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InboundConnectorType` | [InboundConnectorType](shapes-4.md#inboundconnectortype) | yes |  | The type of the inbound connector. You can't change the type after the connector is created. |

### InboundConnectorStatus

- Kind: enum
- The status of an inbound connector. Valid values are `ENABLED` and `DISABLED`.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### InboundConnectorSummary

- Kind: structure
- A summary of an inbound connector, including its ID, ARN, name, status, tenant URL, configuration, and timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InboundConnectorId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the inbound connector. |
| `Arn` | string | yes |  | The ARN of the inbound connector. |
| `Name` | string | yes | length 1..128 | The name of the inbound connector. |
| `Status` | [InboundConnectorStatus](shapes-4.md#inboundconnectorstatus) | yes |  | The status of the inbound connector. |
| `CreatedTime` | timestamp | yes |  | The time when the inbound connector was created. |
| `LastUpdatedTime` | timestamp | yes |  | The time when the inbound connector was last updated. |
| `TenantUrl` | string | yes |  | The endpoint URL that clients use to reach Quick Sight through the inbound connector. |
| `InboundConnectorConfiguration` | [InboundConnectorConfig](shapes-4.md#inboundconnectorconfig) | yes |  | The configuration of the inbound connector. |
| `Description` | string | no | length 1..512; pattern `^[A-Za-z0-9 _.,!?\-]*$` | The description of the inbound connector. |

### InboundConnectorType

- Kind: enum
- The type of an inbound connector. Valid values are the following:<br>- `QUICK_DESKTOP`: The Quick Sight desktop application.

| Value | Description |
|---|---|
| `QUICK_DESKTOP` |  |

### IncludeFolderMembers

- Kind: enum

| Value | Description |
|---|---|
| `RECURSE` |  |
| `ONE_LEVEL` |  |
| `NONE` |  |

### IncludeGeneratedAnswer

- Kind: enum

| Value | Description |
|---|---|
| `INCLUDE` |  |
| `EXCLUDE` |  |

### IncludeQuickSightQIndex

- Kind: enum

| Value | Description |
|---|---|
| `INCLUDE` |  |
| `EXCLUDE` |  |

### IngestionErrorType

- Kind: enum

| Value | Description |
|---|---|
| `FAILURE_TO_ASSUME_ROLE` |  |
| `INGESTION_SUPERSEDED` |  |
| `INGESTION_CANCELED` |  |
| `DATA_SET_DELETED` |  |
| `DATA_SET_NOT_SPICE` |  |
| `S3_UPLOADED_FILE_DELETED` |  |
| `S3_MANIFEST_ERROR` |  |
| `DATA_TOLERANCE_EXCEPTION` |  |
| `SPICE_TABLE_NOT_FOUND` |  |
| `DATA_SET_SIZE_LIMIT_EXCEEDED` |  |
| `ROW_SIZE_LIMIT_EXCEEDED` |  |
| `ACCOUNT_CAPACITY_LIMIT_EXCEEDED` |  |
| `CUSTOMER_ERROR` |  |
| `DATA_SOURCE_NOT_FOUND` |  |
| `IAM_ROLE_NOT_AVAILABLE` |  |
| `CONNECTION_FAILURE` |  |
| `SQL_TABLE_NOT_FOUND` |  |
| `PERMISSION_DENIED` |  |
| `SSL_CERTIFICATE_VALIDATION_FAILURE` |  |
| `OAUTH_TOKEN_FAILURE` |  |
| `SOURCE_API_LIMIT_EXCEEDED_FAILURE` |  |
| `PASSWORD_AUTHENTICATION_FAILURE` |  |
| `SQL_SCHEMA_MISMATCH_ERROR` |  |
| `INVALID_DATE_FORMAT` |  |
| `INVALID_DATAPREP_SYNTAX` |  |
| `SOURCE_RESOURCE_LIMIT_EXCEEDED` |  |
| `SQL_INVALID_PARAMETER_VALUE` |  |
| `QUERY_TIMEOUT` |  |
| `SQL_NUMERIC_OVERFLOW` |  |
| `UNRESOLVABLE_HOST` |  |
| `UNROUTABLE_HOST` |  |
| `SQL_EXCEPTION` |  |
| `S3_FILE_INACCESSIBLE` |  |
| `IOT_FILE_NOT_FOUND` |  |
| `IOT_DATA_SET_FILE_EMPTY` |  |
| `INVALID_DATA_SOURCE_CONFIG` |  |
| `DATA_SOURCE_AUTH_FAILED` |  |
| `DATA_SOURCE_CONNECTION_FAILED` |  |
| `FAILURE_TO_PROCESS_JSON_FILE` |  |
| `INTERNAL_SERVICE_ERROR` |  |
| `REFRESH_SUPPRESSED_BY_EDIT` |  |
| `PERMISSION_NOT_FOUND` |  |
| `ELASTICSEARCH_CURSOR_NOT_ENABLED` |  |
| `CURSOR_NOT_ENABLED` |  |
| `DUPLICATE_COLUMN_NAMES_FOUND` |  |

### IngestionRequestSource

- Kind: enum

| Value | Description |
|---|---|
| `MANUAL` |  |
| `SCHEDULED` |  |

### IngestionRequestType

- Kind: enum
- This defines the type of ingestion request. This is returned as part of create ingestion response.

| Value | Description |
|---|---|
| `INITIAL_INGESTION` |  |
| `EDIT` |  |
| `INCREMENTAL_REFRESH` |  |
| `FULL_REFRESH` |  |

### IngestionStatus

- Kind: enum

| Value | Description |
|---|---|
| `INITIALIZED` |  |
| `QUEUED` |  |
| `RUNNING` |  |
| `FAILED` |  |
| `COMPLETED` |  |
| `CANCELLED` |  |

### IngestionType

- Kind: enum
- This defines the type of ingestion user wants to trigger. This is part of create ingestion request.

| Value | Description |
|---|---|
| `INCREMENTAL_REFRESH` |  |
| `FULL_REFRESH` |  |

### InputColumn

- Kind: structure
- Metadata for a column that is used as the input of a transform operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The name of this column in the underlying data source. |
| `Id` | string | no | length 1..256 | A unique identifier for the input column. |
| `Type` | [InputColumnDataType](shapes-4.md#inputcolumndatatype) | yes |  | The data type of the column.<br>Note: `SEMISTRUCT` represents Athena's map, row, and struct data types. It is supported when using the new data preparation experience. |
| `SubType` | [ColumnDataSubType](shapes-2.md#columndatasubtype) | no |  | The sub data type of the column. Sub types are only available for decimal columns that are part of a SPICE dataset. |

### InputColumnDataType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `INTEGER` |  |
| `DECIMAL` |  |
| `DATETIME` |  |
| `BIT` |  |
| `BOOLEAN` |  |
| `JSON` |  |
| `SEMISTRUCT` |  |

### IntegerDatasetParameterDefaultValues

- Kind: structure
- The default values of an integer parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticValues` | list<long> | no | length 1..32 | A list of static default values for a given integer parameter. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
