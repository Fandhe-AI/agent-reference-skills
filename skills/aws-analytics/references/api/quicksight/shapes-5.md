---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 5/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L60786-L60796 (shape `NumericFilterSelectAllOptions`, lines 60786-60796 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#NumericFilterSelectAllOptions": {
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

### ApplicationTheme

- Kind: structure
- The application theme.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrandColorPalette` | [BrandColorPalette](shapes-5.md#brandcolorpalette) | no |  | The color palette. |
| `ContextualAccentPalette` | [ContextualAccentPalette](shapes-5.md#contextualaccentpalette) | no |  | The contextual accent palette. |
| `BrandElementStyle` | [BrandElementStyle](shapes-5.md#brandelementstyle) | no |  | The element style. |

### AuthConfig

- Kind: structure
- Authentication configuration for connecting to external services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationType` | [ConnectionAuthType](shapes-2.md#connectionauthtype) | yes |  | The type of authentication method. |
| `AuthenticationMetadata` | [AuthenticationMetadata](shapes-5.md#authenticationmetadata) | yes |  | The authentication metadata containing the specific configuration for the chosen authentication type. |

### AuthenticationMetadata

- Kind: union
- Union type containing authentication metadata for different authentication methods.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizationCodeGrantMetadata` | [AuthorizationCodeGrantMetadata](shapes-1.md#authorizationcodegrantmetadata) | no |  | OAuth 2.0 authorization code grant authentication metadata. |
| `ClientCredentialsGrantMetadata` | [ClientCredentialsGrantMetadata](shapes-2.md#clientcredentialsgrantmetadata) | no |  | OAuth 2.0 client credentials grant authentication metadata. |
| `BasicAuthConnectionMetadata` | [BasicAuthConnectionMetadata](shapes-1.md#basicauthconnectionmetadata) | no |  | Basic authentication metadata using username and password. |
| `ApiKeyConnectionMetadata` | [APIKeyConnectionMetadata](shapes-1.md#apikeyconnectionmetadata) | no |  | API key authentication metadata. |
| `NoneConnectionMetadata` | [NoneConnectionMetadata](shapes-5.md#noneconnectionmetadata) | no |  | No authentication metadata for services that don't require authentication. |
| `IamConnectionMetadata` | [IAMConnectionMetadata](shapes-4.md#iamconnectionmetadata) | no |  | IAM role-based authentication metadata for Amazon Web Services services. |

### BrandColorPalette

- Kind: structure
- The color palette.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Primary` | [Palette](shapes-5.md#palette) | no |  | The primary color. |
| `Secondary` | [Palette](shapes-5.md#palette) | no |  | The secondary color. |
| `Accent` | [Palette](shapes-5.md#palette) | no |  | The color that is used for accent elements. |
| `Measure` | [Palette](shapes-5.md#palette) | no |  | The color that is used for measure elements. |
| `Dimension` | [Palette](shapes-5.md#palette) | no |  | The color that is used for dimension elements. |
| `Success` | [Palette](shapes-5.md#palette) | no |  | The color that is used for success elements. |
| `Info` | [Palette](shapes-5.md#palette) | no |  | The color that is used for info elements. |
| `Warning` | [Palette](shapes-5.md#palette) | no |  | The color that is used for warning elements. |
| `Danger` | [Palette](shapes-5.md#palette) | no |  | The color that is used for danger elements. |

### BrandDefinition

- Kind: structure
- The definition of the brand.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrandName` | string | yes | length 1..512; pattern `^[ -ÿ]+$` | The name of the brand. |
| `Description` | string | no | length 1..2048; pattern `^[ -ÿ]+$` | The description of the brand. |
| `ApplicationTheme` | [ApplicationTheme](shapes-5.md#applicationtheme) | no |  | The application theme of the brand. |
| `LogoConfiguration` | [LogoConfiguration](shapes-5.md#logoconfiguration) | no |  | The logo configuration of the brand. |

### BrandDetail

- Kind: structure
- The details of the brand.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrandId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the Quick brand. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the brand. |
| `BrandStatus` | [BrandStatus](shapes-2.md#brandstatus) | no |  | The status of the brand. |
| `CreatedTime` | timestamp | no |  | The time that the brand was created. |
| `LastUpdatedTime` | timestamp | no |  | The last time the brand was updated. |
| `VersionId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the version. |
| `VersionStatus` | [BrandVersionStatus](shapes-2.md#brandversionstatus) | no |  | The status of the version. |
| `Errors` | list<string> | no |  | A list of errors that occurred during the most recent brand operation. |
| `Logo` | [Logo](shapes-5.md#logo) | no |  | The logo details. |

### BrandElementStyle

- Kind: structure
- The element style.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NavbarStyle` | [NavbarStyle](shapes-5.md#navbarstyle) | no |  | The navigation bar style. |

### ContextualAccentPalette

- Kind: structure
- The contextual accent palette.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Connection` | [Palette](shapes-5.md#palette) | no |  |  |
| `Visualization` | [Palette](shapes-5.md#palette) | no |  |  |
| `Insight` | [Palette](shapes-5.md#palette) | no |  |  |
| `Automation` | [Palette](shapes-5.md#palette) | no |  |  |

### CustomActionNavigationOperation

- Kind: structure
- The navigation operation that navigates between different sheets in the same analysis.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalNavigationConfiguration` | [LocalNavigationConfiguration](shapes-5.md#localnavigationconfiguration) | no |  | The configuration that chooses the navigation target. |

### FolderMember

- Kind: structure
- An asset in a Quick Sight folder, such as a dashboard, analysis, or dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MemberId` | string | no | length 1..2048; pattern `^[\w\-]+$` | The ID of an asset in the folder. |
| `MemberType` | [MemberType](shapes-5.md#membertype) | no |  | The type of asset that it is. |

### GeospatialWindowOptions

- Kind: structure
- The window options of the geospatial map visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bounds` | [GeospatialCoordinateBounds](shapes-4.md#geospatialcoordinatebounds) | no |  | The bounds options (north, south, west, east) of the geospatial window options. |
| `MapZoomMode` | [MapZoomMode](shapes-5.md#mapzoommode) | no |  | The map zoom modes (manual, auto) of the geospatial window options. |

### IncrementalRefresh

- Kind: structure
- The incremental refresh configuration for a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LookbackWindow` | [LookbackWindow](shapes-5.md#lookbackwindow) | yes |  | The lookback window setup for an incremental refresh configuration. |

### IntegerDatasetParameter

- Kind: structure
- An integer parameter for a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | An identifier for the integer parameter created in the dataset. |
| `Name` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the integer parameter that is created in the dataset. |
| `ValueType` | [DatasetParameterValueType](shapes-3.md#datasetparametervaluetype) | yes |  | The value type of the dataset parameter. Valid values are `single value` or `multi value`. |
| `DefaultValues` | [IntegerDatasetParameterDefaultValues](shapes-4.md#integerdatasetparameterdefaultvalues) | no |  | A list of default values for a given integer parameter. This structure only accepts static values. |

### IntegerDefaultValues

- Kind: structure
- The default values of the `IntegerParameterDeclaration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamicValue` | [DynamicDefaultValue](shapes-3.md#dynamicdefaultvalue) | no |  | The dynamic value of the `IntegerDefaultValues`. Different defaults are displayed according to users, groups, and values mapping. |
| `StaticValues` | list<long> | no | length 0..50000 | The static values of the `IntegerDefaultValues`. |

### IntegerParameter

- Kind: structure
- An integer parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `\S` | The name of the integer parameter. |
| `Values` | list<long> | yes |  | The values for the integer parameter. |

### InternalFailureException

- Kind: structure (error, server, HTTP 500)
- An internal failure occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal service exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### InvalidDataSetParameterValueException

- Kind: structure (error, client, HTTP 400)
- An exception thrown when an invalid parameter value is provided for dataset operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The `NextToken` value isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- One or more parameter has a value that isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- One or more parameters has a value that isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- You don't have this feature activated for your account. To fix this issue, contact Amazon Web Services support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### ItemsLimitConfiguration

- Kind: structure
- The limit configuration of the visual display for an axis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ItemsLimit` | long | no |  | The limit on how many items of a field are showed in the chart. For example, the number of slices that are displayed in a pie chart. |
| `OtherCategories` | [OtherCategories](shapes-5.md#othercategories) | no |  | The `Show other` of an axis in the chart. Choose one of the following options:<br>- `INCLUDE`<br>- `EXCLUDE` |

### JiraParameters

- Kind: structure
- The parameters for Jira.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SiteBaseUrl` | string | yes | length 1..1024 | The base URL of the Jira site. |

### JoinInstruction

- Kind: structure
- The instructions associated with a join.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LeftOperand` | string | yes | length 1..64; pattern `^[0-9a-zA-Z-]*$` | The operand on the left side of a join. |
| `RightOperand` | string | yes | length 1..64; pattern `^[0-9a-zA-Z-]*$` | The operand on the right side of a join. |
| `LeftJoinKeyProperties` | [JoinKeyProperties](shapes-5.md#joinkeyproperties) | no |  | Join key properties of the left operand. |
| `RightJoinKeyProperties` | [JoinKeyProperties](shapes-5.md#joinkeyproperties) | no |  | Join key properties of the right operand. |
| `Type` | [JoinType](shapes-5.md#jointype) | yes |  | The type of join that it is. |
| `OnClause` | string | yes | length 1..512 | The join instructions provided in the `ON` clause of a join. |

### JoinKeyProperties

- Kind: structure
- Properties associated with the columns participating in a join.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UniqueKey` | boolean | no |  | A value that indicates that a row in a table is uniquely identified by the columns in a join key. This is used by Quick Sight to optimize query performance. |

### JoinOperandProperties

- Kind: structure
- Properties that control how columns are handled for a join operand, including column name overrides.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputColumnNameOverrides` | list<[OutputColumnNameOverride](shapes-5.md#outputcolumnnameoverride)> | yes | length 1..2048 | A list of column name overrides to apply to the join operand's output columns. |

### JoinOperationType

- Kind: enum

| Value | Description |
|---|---|
| `INNER` |  |
| `OUTER` |  |
| `LEFT` |  |
| `RIGHT` |  |

### JoinType

- Kind: enum

| Value | Description |
|---|---|
| `INNER` |  |
| `OUTER` |  |
| `LEFT` |  |
| `RIGHT` |  |

### KPIActualValueConditionalFormatting

- Kind: structure
- The conditional formatting for the actual value of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | no |  | The conditional formatting of the actual value's text color. |
| `Icon` | [ConditionalFormattingIcon](shapes-4.md#conditionalformattingicon) | no |  | The conditional formatting of the actual value's icon. |

### KPIComparisonValueConditionalFormatting

- Kind: structure
- The conditional formatting for the comparison value of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | no |  | The conditional formatting of the comparison value's text color. |
| `Icon` | [ConditionalFormattingIcon](shapes-4.md#conditionalformattingicon) | no |  | The conditional formatting of the comparison value's icon. |

### KPIConditionalFormatting

- Kind: structure
- The conditional formatting of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionalFormattingOptions` | list<[KPIConditionalFormattingOption](shapes-5.md#kpiconditionalformattingoption)> | no | length 0..100 | The conditional formatting options of a KPI visual. |

### KPIConditionalFormattingOption

- Kind: structure
- The conditional formatting options of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryValue` | [KPIPrimaryValueConditionalFormatting](shapes-5.md#kpiprimaryvalueconditionalformatting) | no |  | The conditional formatting for the primary value of a KPI visual. |
| `ProgressBar` | [KPIProgressBarConditionalFormatting](shapes-5.md#kpiprogressbarconditionalformatting) | no |  | The conditional formatting for the progress bar of a KPI visual. |
| `ActualValue` | [KPIActualValueConditionalFormatting](shapes-5.md#kpiactualvalueconditionalformatting) | no |  | The conditional formatting for the actual value of a KPI visual. |
| `ComparisonValue` | [KPIComparisonValueConditionalFormatting](shapes-5.md#kpicomparisonvalueconditionalformatting) | no |  | The conditional formatting for the comparison value of a KPI visual. |

### KPIPrimaryValueConditionalFormatting

- Kind: structure
- The conditional formatting for the primary value of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | no |  | The conditional formatting of the primary value's text color. |
| `Icon` | [ConditionalFormattingIcon](shapes-4.md#conditionalformattingicon) | no |  | The conditional formatting of the primary value's icon. |

### KPIProgressBarConditionalFormatting

- Kind: structure
- The conditional formatting for the progress bar of a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForegroundColor` | [ConditionalFormattingColor](shapes-4.md#conditionalformattingcolor) | no |  | The conditional formatting of the progress bar's foreground color. |

### KPISparklineType

- Kind: enum

| Value | Description |
|---|---|
| `LINE` |  |
| `AREA` |  |

### KPIVisualLayoutOptions

- Kind: structure
- The options that determine the layout a KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardLayout` | [KPIVisualStandardLayout](shapes-5.md#kpivisualstandardlayout) | no |  | The standard layout of the KPI visual. |

### KPIVisualStandardLayout

- Kind: structure
- The standard layout of the KPI visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [KPIVisualStandardLayoutType](shapes-5.md#kpivisualstandardlayouttype) | yes |  | The standard layout type. |

### KPIVisualStandardLayoutType

- Kind: enum

| Value | Description |
|---|---|
| `CLASSIC` |  |
| `VERTICAL` |  |

### KbDayOfWeek

- Kind: enum
- The day of the week on which a weekly refresh runs. Valid values include:<br>- `SUNDAY`<br>- `MONDAY`<br>- `TUESDAY`<br>- `WEDNESDAY`<br>- `THURSDAY`<br>- `FRIDAY`<br>- `SATURDAY`

| Value | Description |
|---|---|
| `SUNDAY` |  |
| `MONDAY` |  |
| `TUESDAY` |  |
| `WEDNESDAY` |  |
| `THURSDAY` |  |
| `FRIDAY` |  |
| `SATURDAY` |  |

### KbIngestionStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `RUNNING` |  |
| `FAILED` |  |
| `COMPLETED` |  |
| `INCOMPLETE` |  |
| `CANCELLED` |  |
| `CANCELLING` |  |
| `TIMEOUT` |  |

### KbRefreshInterval

- Kind: enum
- The interval at which a knowledge base refresh schedule runs. Valid values include:<br>- `DAILY` – The refresh runs once each day.<br>- `WEEKLY` – The refresh runs once each week.<br>- `MONTHLY` – The refresh runs once each month.<br>- `HOURLY` – The refresh runs once each hour. Available only if your account is enabled for hourly refresh. Otherwise, the request fails with an `InvalidParameterValueException`.

| Value | Description |
|---|---|
| `DAILY` |  |
| `WEEKLY` |  |
| `MONTHLY` |  |
| `HOURLY` |  |

### KbTemplateConfiguration

- Kind: structure
- The template configuration for a knowledge base. This object contains connector-specific configuration that defines how data is crawled and indexed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `template` | document | no |  | The connector configuration for the knowledge base data source. The structure depends on the connector type of the data source referenced by `DataSourceArn`.<br>The template must be a JSON object. All connector types share the following top-level keys. The value of `type` and the contents of `connectionConfiguration` vary by connector type.<br>- `type` – (Required) The connector type of the data source. This value identifies the connector. Valid values: `S3V2`, `WEBCRAWLERV3`, `GOOGLEDRIVEV3`, `ONEDRIVEV3`, `SHAREPOINTV3`. For the fields required by each connector, see the connector-specific list that follows.<br>- `connectionConfiguration` – (Required) The connection details for the data source. The keys in this object vary by connector type; see the connector-specific list that follows.<br>- `filterConfiguration` – (Optional) Rules that determine which content is crawled, such as inclusion and exclusion prefixes, patterns, or file-size limits.<br>- `accessControlConfiguration` – (Optional) Document-level access control (ACL) settings. Supported by all connector types except Web Crawler (`WEBCRAWLERV3`). The available fields depend on the connector type.<br>- `deletionProtectionConfiguration` – (Optional) Deletion-protection settings, supported by all connector types. Contains `enableDeletionProtection` (Boolean) and `deletionProtectionThreshold` (String; a value from 1 to 100).<br>The following list describes the valid `type` value, the `connectionConfiguration` contents, and any connector-specific fields for each connector type:<br>- Amazon S3 (`type`: `S3V2`) – The `type` value must be `S3V2`. `connectionConfiguration` is required and contains:<br>- `bucketName` – (Required) The name of the Amazon S3 bucket to crawl. Type: String. Length: 3–63 characters. Pattern: `^[a-z0-9][.\-a-z0-9]{1,61}[a-z0-9]$`.<br>- `bucketOwnerAccountId` – (Required) The ID of the AWS account that owns the bucket. Type: String. Pattern: `^\d{12}$`.<br>Amazon S3 supports the following optional `filterConfiguration` fields:<br>- `inclusionPrefixes` or `exclusionPrefixes` – Amazon S3 key prefixes to include or exclude. Type: Array of String. Up to 350 items, each 1–1,024 characters.<br>- `inclusionPatterns` or `exclusionPatterns` – Patterns to include or exclude objects. Type: Array of String. Up to 350 items, each 1–1,024 characters.<br>- `maxFileSizeInMegaBytes` – The maximum size, in MB, of a file to ingest. Type: String. Pattern: `^\d+$`.<br>For Amazon S3, `accessControlConfiguration` supports the following fields:<br>- `crawlAcl` – Specifies whether the connector crawls and enforces document access control lists (ACLs). Type: Boolean. When set to `true`, provide ACLs either in a global ACL configuration file (`aclConfigurationFilePath`) or in per-document metadata files.<br>- `aclConfigurationFilePath` – The Amazon S3 URI of the global ACL configuration file. Type: String. Length: 1–1,024 characters. Optional. If you don't provide a global ACL configuration file, define ACLs in per-document metadata files.<br>- `defaultAccessType` – The access behavior applied to Amazon S3 prefixes that are not listed in the ACL configuration. Type: String. The only supported value is `ALLOW`.<br>`metadataFilesPrefix` – (Optional) The Amazon S3 prefix under which per-document metadata files are stored. Each metadata file describes a single source document and its indexable attributes. This is not the global ACL configuration file. For a single global ACL file, use `accessControlConfiguration.aclConfigurationFilePath`. Type: String. Length: 1–1,024 characters.<br>- Google Drive (`type`: `GOOGLEDRIVEV3`) – Requires `connectionConfiguration` with `authType` set to `SERVICE_ACCOUNT`. Supports `dataEntityConfiguration` with `crawlMyDrive`, `crawlSharedWithMe`, and `crawlSharedDrives`.<br>- OneDrive (`type`: `ONEDRIVEV3`) – Requires `authType` at the template root level set to `TWO_LEGGED_OAUTH`. Requires `connectionConfiguration` with `tenantId` in UUID format. Supports `dataEntityConfiguration` with `crawlPersonalDrives` and `crawlSharedWithMe`.<br>- SharePoint (`type`: `SHAREPOINTV3`) – Requires `connectionConfiguration` with `tenantId` in UUID format. Supports `dataEntityConfiguration` with `siteUrls`, `crawlFiles`, and `crawlPages`.<br>- Web Crawler (`type`: `WEBCRAWLERV3`) – Requires `connectionConfiguration` with `seedUrls` or `siteMapUrls` (mutually exclusive) and `authType`. Supports `crawlConfiguration` for crawl depth, rate limits, and scope. Supports `filterConfiguration` for file size limits and URL patterns. Valid values for `authType`: `NO_AUTH`, `BASIC_AUTH`, `FORM`, `SAML`.<br>Enabling document-level access control for Amazon S3<br>For an Amazon S3 (`S3V2`) knowledge base, document-level access control is governed by two settings that must both be enabled:<br>- In this template, set `accessControlConfiguration.crawlAcl` to `true`. Define ACLs either in a global ACL configuration file, referenced by `accessControlConfiguration.aclConfigurationFilePath`, or in per-document metadata files. To control access for prefixes that are not listed in the ACL file, you can also set `accessControlConfiguration.defaultAccessType`.<br>- In the `CreateKnowledgeBase` or `UpdateKnowledgeBase` request, set the top-level `AccessControlConfiguration.isACLEnabled` to `true`. |

### KeyPairCredentials

- Kind: structure
- The combination of username, private key and passphrase that are used as credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyPairUsername` | string | yes | length 1..64 | Username |
| `PrivateKey` | string | yes | length 1600..8000; pattern `^-{5}BEGIN (ENCRYPTED )?PRIVATE KEY-{5}\u000D?\u000A([A-Za-z0-9/+]{64}\u000D?\u000A)*[A-Za-z0-9/+]{1,64}={0,2}\u000D?\u000A-{5}END (ENCRYPTED )?PRIVATE KEY-{5}(\u000D?\u000A)?$`; sensitive | PrivateKey |
| `PrivateKeyPassphrase` | string | no | length 0..256; sensitive | PrivateKeyPassphrase |

### KnowledgeBaseConfiguration

- Kind: structure
- The configuration settings for a knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateConfiguration` | [KbTemplateConfiguration](shapes-5.md#kbtemplateconfiguration) | no |  | The template configuration that defines how the data source connector crawls and indexes data for the knowledge base. The template structure varies by connector type. See `KbTemplateConfiguration` for connector-specific details. |

### KnowledgeBaseIngestionSummary

- Kind: structure
- A summary of an ingestion job for a knowledge base.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IngestionId` | string | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the ingestion job. |
| `IngestionStatus` | [KbIngestionStatus](shapes-5.md#kbingestionstatus) | yes |  | The status of the ingestion job. |
| `StartTime` | timestamp | no |  | The start time of the ingestion job. |
| `EndTime` | timestamp | no |  | The end time of the ingestion job. |

### KnowledgeBaseRefreshFrequency

- Kind: structure
- Specifies how often a knowledge base refresh schedule runs and, for weekly or monthly schedules, which day the refresh runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Interval` | [KbRefreshInterval](shapes-5.md#kbrefreshinterval) | yes |  | The interval at which the schedule refreshes the knowledge base. Valid values include:<br>- `DAILY` – The schedule refreshes the knowledge base once each day.<br>- `WEEKLY` – The schedule refreshes the knowledge base once each week, on the day that you specify in `RefreshOnDay.DayOfWeek`.<br>- `MONTHLY` – The schedule refreshes the knowledge base once each month, on the day that you specify in `RefreshOnDay.DayOfMonth`.<br>- `HOURLY` – The schedule refreshes the knowledge base once each hour. Available only if your account is enabled for hourly refresh. Otherwise, the request fails with an `InvalidParameterValueException`.<br>For `DAILY`, `WEEKLY`, and `MONTHLY` intervals, the service chooses the time of day at which the refresh runs. You can't specify the time of day. |
| `RefreshOnDay` | [KnowledgeBaseScheduleRefreshOnEntity](shapes-5.md#knowledgebaseschedulerefreshonentity) | no |  | The day on which the refresh runs. This parameter is required for a `WEEKLY` or `MONTHLY` interval: specify the day of the week for `WEEKLY` or the day of the month for `MONTHLY`. If you don't specify it for one of these intervals, the request fails. This parameter isn't used for a `DAILY` or `HOURLY` interval. |

### KnowledgeBaseScheduleRefreshOnEntity

- Kind: structure
- The day on which the refresh runs. Specify one of the following:<br>- `DayOfWeek` – For a weekly schedule.<br>- `DayOfMonth` – For a monthly schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DayOfWeek` | [KbDayOfWeek](shapes-5.md#kbdayofweek) | no |  | The day of the week on which a weekly refresh runs. |
| `DayOfMonth` | string | no | pattern `^(?:LAST_DAY_OF_MONTH\|1[0-9]\|2[0-8]\|[12]\|[3-9])$` | The day of the month on which a monthly refresh runs. Valid values include:<br>- `1` through `28` – The refresh runs on that day of each month.<br>- `LAST_DAY_OF_MONTH` – The refresh runs on the last day of each month. |

### KnowledgeBaseSearchFilter

- Kind: structure
- A filter to apply when searching knowledge bases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [KnowledgeBaseSearchFilterName](shapes-5.md#knowledgebasesearchfiltername) | yes |  | The name of the field to filter on. |
| `operator` | [KnowledgeBaseSearchOperator](shapes-5.md#knowledgebasesearchoperator) | yes |  | The comparison operator to use for the filter. |
| `value` | string | yes |  | The value to filter on. |

### KnowledgeBaseSearchFilterName

- Kind: enum
- The name of a field that you can use to filter knowledge base search results. Valid values include:<br>- `DATASOURCE_ARN` – The Amazon Resource Name (ARN) of the associated data source.<br>- `DIRECT_QUICKSIGHT_OWNER` – An Amazon QuickSight user or group with direct owner permissions.<br>- `DIRECT_QUICKSIGHT_SOLE_OWNER` – An Amazon QuickSight user or group that is the sole direct owner.<br>- `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` – An Amazon QuickSight user or group with direct viewer or owner permissions.<br>- `KNOWLEDGE_BASE_ID` – The unique identifier of the knowledge base.<br>- `KNOWLEDGE_BASE_NAME` – The display name of the knowledge base.<br>- `KNOWLEDGE_BASE_SIZE_BYTES` – The size of the knowledge base in bytes.<br>- `PRIMARY_OWNER` – The Amazon Resource Name (ARN) of the primary owner of the knowledge base.

| Value | Description |
|---|---|
| `KNOWLEDGE_BASE_ID` |  |
| `KNOWLEDGE_BASE_NAME` |  |
| `DIRECT_QUICKSIGHT_OWNER` |  |
| `DIRECT_QUICKSIGHT_VIEWER_OR_OWNER` |  |
| `DIRECT_QUICKSIGHT_SOLE_OWNER` |  |
| `KNOWLEDGE_BASE_SIZE_BYTES` |  |
| `PRIMARY_OWNER` |  |
| `DATASOURCE_ARN` |  |

### KnowledgeBaseSearchOperator

- Kind: enum

| Value | Description |
|---|---|
| `STRING_EQUALS` |  |
| `STRING_LIKE` |  |
| `GREATER_THAN_OR_EQUALS` |  |
| `LESS_THAN_OR_EQUALS` |  |

### KnowledgeBaseSortByField

- Kind: enum

| Value | Description |
|---|---|
| `KNOWLEDGE_BASE_SIZE_BYTES` |  |
| `CREATED_AT` |  |

### KnowledgeBaseSummary

- Kind: structure
- A summary of a knowledge base, including its identifier, name, status, and metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KnowledgeBaseArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the knowledge base. |
| `KnowledgeBaseId` | string | yes | length 1..1024; pattern `^[0-9a-zA-Z-_=.+]+$` | The unique identifier for the knowledge base. |
| `Name` | string | yes | length 0..128; pattern `^[\p{L}\p{N}][\p{L}\p{N} _\-\.]*$` | The name of the knowledge base. |
| `Status` | [DataSetStatus](shapes-3.md#datasetstatus) | yes |  | The status of the knowledge base. |
| `DataSourceArn` | string | yes | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the data source associated with the knowledge base. |
| `Type` | string | no |  | The type of the knowledge base. |
| `CreatedAt` | timestamp | no |  | The date and time that the knowledge base was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the knowledge base was last updated. |
| `KnowledgeBaseSizeBytes` | long | no |  | The size of the knowledge base in bytes. |
| `DocumentCount` | long | no |  | The number of documents in the knowledge base. |
| `PrimaryOwnerArn` | string | no |  | The ARN of the primary owner of the knowledge base. |
| `PrimaryOwnerUsername` | string | no | sensitive | The username of the primary owner of the knowledge base. |

### LabelActionMapping

- Kind: structure
- Maps a sensitivity label from Microsoft Purview to an enforcement action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelId` | string | yes | length 1..512 | The identifier of the sensitivity label from the DLP provider. |
| `LabelName` | string | yes | length 1..512 | The display name of the sensitivity label from the DLP provider. |
| `Action` | [DlpAction](shapes-3.md#dlpaction) | yes |  | The enforcement action to apply when content with this sensitivity label is detected. Valid values are `ALLOW`, `BLOCK`, and `WARN`. |

### LayerCustomActionTrigger

- Kind: enum

| Value | Description |
|---|---|
| `DATA_POINT_CLICK` |  |
| `DATA_POINT_MENU` |  |

### LayoutElementType

- Kind: enum

| Value | Description |
|---|---|
| `VISUAL` |  |
| `FILTER_CONTROL` |  |
| `PARAMETER_CONTROL` |  |
| `TEXT_BOX` |  |
| `IMAGE` |  |

### LegendPosition

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `RIGHT` |  |
| `BOTTOM` |  |
| `TOP` |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 409)
- A limit is exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | [ExceptionResourceType](shapes-3.md#exceptionresourcetype) | no |  | Limit exceeded. |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### LimitSource

- Kind: enum
- The source from which an effective limit was inherited.

| Value | Description |
|---|---|
| `DIRECT_USER` |  |
| `GROUP` |  |
| `ROLE` |  |
| `ACCOUNT` |  |
| `SYSTEM_DEFAULT` |  |

### LimitUnit

- Kind: enum
- The unit of measurement for a resource limit value.

| Value | Description |
|---|---|
| `MB` |  |
| `GB` |  |
| `HOURS` |  |
| `DAYS` |  |

### LineChartLineStyle

- Kind: enum

| Value | Description |
|---|---|
| `SOLID` |  |
| `DOTTED` |  |
| `DASHED` |  |

### LineChartMarkerShape

- Kind: enum

| Value | Description |
|---|---|
| `CIRCLE` |  |
| `TRIANGLE` |  |
| `SQUARE` |  |
| `DIAMOND` |  |
| `ROUNDED_SQUARE` |  |

### LineChartType

- Kind: enum

| Value | Description |
|---|---|
| `LINE` |  |
| `AREA` |  |
| `STACKED_AREA` |  |

### LineInterpolation

- Kind: enum

| Value | Description |
|---|---|
| `LINEAR` |  |
| `SMOOTH` |  |
| `STEPPED` |  |

### LocalNavigationConfiguration

- Kind: structure
- The navigation configuration for `CustomActionNavigationOperation`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetSheetId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The sheet that is targeted for navigation in the same analysis. |

### LogicalTableSource

- Kind: structure
- Information about the source of a logical table. This is a variant type structure. For this structure to be valid, only one of the attributes can be non-null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JoinInstruction` | [JoinInstruction](shapes-5.md#joininstruction) | no |  | Specifies the result of a join of two logical tables. |
| `PhysicalTableId` | string | no | length 1..64; pattern `^[0-9a-zA-Z-]*$` | Physical table ID. |
| `DataSetArn` | string | no |  | The Amazon Resource Number (ARN) of the parent dataset. |

### Logo

- Kind: structure
- The logo configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AltText` | string | yes | length 1..512; pattern `^[ -ÿ]+$` | The alt text for the logo. |
| `LogoSet` | [LogoSet](shapes-5.md#logoset) | yes |  | A set of configured logos. |

### LogoConfiguration

- Kind: structure
- The logo configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AltText` | string | yes |  | The alt text for the logo. |
| `LogoSet` | [LogoSetConfiguration](shapes-5.md#logosetconfiguration) | yes |  | A set of configured logos. |

### LogoSet

- Kind: structure
- A set of logos.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Primary` | [ImageSet](shapes-4.md#imageset) | yes |  | The primary logo. |
| `Favicon` | [ImageSet](shapes-4.md#imageset) | no |  | The favicon logo. |

### LogoSetConfiguration

- Kind: structure
- The logo set configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Primary` | [ImageSetConfiguration](shapes-4.md#imagesetconfiguration) | yes |  | The primary logo. |
| `Favicon` | [ImageSetConfiguration](shapes-4.md#imagesetconfiguration) | no |  | The favicon logo. |

### LongFormatText

- Kind: structure
- The text format for a subtitle.<br>This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlainText` | string | no | length 1..1024 | Plain text format. |
| `RichText` | string | no | length 1..2048 | Rich text. Examples of rich text include bold, underline, and italics. |

### LookbackWindow

- Kind: structure
- The lookback window setup of an incremental refresh configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | yes |  | The name of the lookback window column. |
| `Size` | long | yes | range 1.. | The lookback window column size. |
| `SizeUnit` | [LookbackWindowSizeUnit](shapes-5.md#lookbackwindowsizeunit) | yes |  | The size unit that is used for the lookback window column. Valid values for this structure are `HOUR`, `DAY`, and `WEEK`. |

### LookbackWindowSizeUnit

- Kind: enum

| Value | Description |
|---|---|
| `HOUR` |  |
| `DAY` |  |
| `WEEK` |  |

### ManifestFileLocation

- Kind: structure
- Amazon S3 manifest file location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 1..1024 | Amazon S3 bucket. |
| `Key` | string | yes | length 1..1024 | Amazon S3 key that identifies an object. |

### MapZoomMode

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `MANUAL` |  |

### MappedDataSetParameter

- Kind: structure
- A dataset parameter that is mapped to an analysis parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetIdentifier` | string | yes | length 0..2048 | A unique name that identifies a dataset within the analysis or dashboard. |
| `DataSetParameterName` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the dataset parameter. |

### MarginStyle

- Kind: structure
- The display options for margins around the outside edge of sheets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Show` | boolean | no |  | This Boolean value controls whether to display sheet margins. |

### MariaDbParameters

- Kind: structure
- The parameters for MariaDB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | Host. |
| `Port` | integer | yes | range 1..65535 | Port. |
| `Database` | string | yes | length 1..128 | Database. |

### MaximumMinimumComputationType

- Kind: enum

| Value | Description |
|---|---|
| `MAXIMUM` |  |
| `MINIMUM` |  |

### MemberIdArnPair

- Kind: structure
- An object that consists of a member Amazon Resource Name (ARN) and a member ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MemberId` | string | no | length 1..2048; pattern `^[\w\-]+$` | The ID of the member. |
| `MemberArn` | string | no |  | The Amazon Resource Name (ARN) of the member. |

### MemberType

- Kind: enum

| Value | Description |
|---|---|
| `DASHBOARD` |  |
| `ANALYSIS` |  |
| `DATASET` |  |
| `DATASOURCE` |  |
| `TOPIC` |  |

### MicrosoftPurviewCredentials

- Kind: structure
- The credentials for Microsoft Purview DLP integration. The credentials are stored in Amazon Web Services Secrets Manager and referenced by ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | yes | length 1..2048; pattern `^arn:aws(-[\w]+)*:secretsmanager:[a-z0-9\-]+:\d{12}:secret:.+$` | The ARN of the Amazon Web Services Secrets Manager secret that contains the Microsoft Purview OAuth credentials. The secret includes the Azure tenant ID, client ID, and client secret or certificate. |

### MicrosoftPurviewProviderConfig

- Kind: structure
- The full configuration for Microsoft Purview DLP integration, including the provider credentials and the label-action mappings that define the enforcement policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Credentials` | [MicrosoftPurviewCredentials](shapes-5.md#microsoftpurviewcredentials) | yes |  | The credentials used to authenticate with Microsoft Purview. |
| `LabelActionMappings` | list<[LabelActionMapping](shapes-5.md#labelactionmapping)> | yes | length 0..100 | The mappings from Microsoft Purview sensitivity labels to enforcement actions. |
| `UnmappedAction` | [DlpAction](shapes-3.md#dlpaction) | yes |  | The default action to apply to content that has no sensitivity label or whose label is not mapped. Valid values are `ALLOW`, `BLOCK`, and `WARN`. |

### MissingDataConfiguration

- Kind: structure
- The configuration options that determine how missing data is treated during the rendering of a line chart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TreatmentOption` | [MissingDataTreatmentOption](shapes-5.md#missingdatatreatmentoption) | no |  | The treatment option that determines how missing data should be rendered. Choose from the following options:<br>- `INTERPOLATE`: Interpolate missing values between the prior and the next known value.<br>- `SHOW_AS_ZERO`: Show missing values as the value `0`.<br>- `SHOW_AS_BLANK`: Display a blank space when rendering missing data. |

### MissingDataTreatmentOption

- Kind: enum

| Value | Description |
|---|---|
| `INTERPOLATE` |  |
| `SHOW_AS_ZERO` |  |
| `SHOW_AS_BLANK` |  |

### MySqlParameters

- Kind: structure
- The parameters for MySQL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | Host. |
| `Port` | integer | yes | range 1..65535 | Port. |
| `Database` | string | yes | length 1..128 | Database. |

### NamedEntityAggType

- Kind: enum

| Value | Description |
|---|---|
| `SUM` |  |
| `MIN` |  |
| `MAX` |  |
| `COUNT` |  |
| `AVERAGE` |  |
| `DISTINCT_COUNT` |  |
| `STDEV` |  |
| `STDEVP` |  |
| `VAR` |  |
| `VARP` |  |
| `PERCENTILE` |  |
| `MEDIAN` |  |
| `CUSTOM` |  |

### NamedEntityDefinitionMetric

- Kind: structure
- A structure that represents a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Aggregation` | [NamedEntityAggType](shapes-5.md#namedentityaggtype) | no |  | The aggregation of a named entity. Valid values for this structure are `SUM`, `MIN`, `MAX`, `COUNT`, `AVERAGE`, `DISTINCT_COUNT`, `STDEV`, `STDEVP`, `VAR`, `VARP`, `PERCENTILE`, `MEDIAN`, and `CUSTOM`. |
| `AggregationFunctionParameters` | map<string, string> | no |  | The additional parameters for an aggregation function. |

### NamedEntityRef

- Kind: structure
- The definition for a `NamedEntityRef`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamedEntityName` | string | no | length 0..256 | The `NamedEntityName` for the `NamedEntityRef`. |

### NamedFilterAggType

- Kind: enum

| Value | Description |
|---|---|
| `NO_AGGREGATION` |  |
| `SUM` |  |
| `AVERAGE` |  |
| `COUNT` |  |
| `DISTINCT_COUNT` |  |
| `MAX` |  |
| `MEDIAN` |  |
| `MIN` |  |
| `STDEV` |  |
| `STDEVP` |  |
| `VAR` |  |
| `VARP` |  |

### NamedFilterType

- Kind: enum

| Value | Description |
|---|---|
| `CATEGORY_FILTER` |  |
| `NUMERIC_EQUALITY_FILTER` |  |
| `NUMERIC_RANGE_FILTER` |  |
| `DATE_RANGE_FILTER` |  |
| `RELATIVE_DATE_FILTER` |  |
| `NULL_FILTER` |  |

### NamespaceError

- Kind: structure
- Errors that occur during namespace creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [NamespaceErrorType](shapes-5.md#namespaceerrortype) | no |  | The error type. |
| `Message` | string | no |  | The message for the error. |

### NamespaceErrorType

- Kind: enum

| Value | Description |
|---|---|
| `PERMISSION_DENIED` |  |
| `INTERNAL_SERVICE_ERROR` |  |

### NamespaceInfoV2

- Kind: structure
- The error type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..64; pattern `^[a-zA-Z0-9._-]*$` | The name of the error. |
| `Arn` | string | no |  | The namespace ARN. |
| `CapacityRegion` | string | no |  | The namespace Amazon Web Services Region. |
| `CreationStatus` | [NamespaceStatus](shapes-5.md#namespacestatus) | no |  | The creation status of a namespace that is not yet completely created. |
| `IdentityStore` | [IdentityStore](shapes-4.md#identitystore) | no |  | The identity store used for the namespace. |
| `NamespaceError` | [NamespaceError](shapes-5.md#namespaceerror) | no |  | An error that occurred when the namespace was created. |
| `IamIdentityCenterApplicationArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM Identity Center application. |
| `IamIdentityCenterInstanceArn` | string | no |  | The Amazon Resource Name (ARN) for the IAM Identity Center instance. |

### NamespaceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `CREATING` |  |
| `DELETING` |  |
| `RETRYABLE_FAILURE` |  |
| `NON_RETRYABLE_FAILURE` |  |

### NavbarStyle

- Kind: structure
- The navigation bar style.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalNavbar` | [Palette](shapes-5.md#palette) | no |  | The global navigation bar style. |
| `ContextualNavbar` | [Palette](shapes-5.md#palette) | no |  | The contextual navigation bar style. |

### NegativeFormat

- Kind: structure
- A structure that represents a negative format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no | length 0..256 | The prefix for a negative format. |
| `Suffix` | string | no | length 0..256 | The suffix for a negative format. |

### NegativeValueConfiguration

- Kind: structure
- The options that determine the negative value configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayMode` | [NegativeValueDisplayMode](shapes-5.md#negativevaluedisplaymode) | yes |  | Determines the display mode of the negative value configuration. |

### NegativeValueDisplayMode

- Kind: enum

| Value | Description |
|---|---|
| `POSITIVE` |  |
| `NEGATIVE` |  |

### NetworkInterface

- Kind: structure
- The structure that contains information about a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no | length 1..255; pattern `^subnet-[0-9a-z]*$` | The subnet ID associated with the network interface. |
| `AvailabilityZone` | string | no |  | The availability zone that the network interface resides in. |
| `ErrorMessage` | string | no |  | An error message. |
| `Status` | [NetworkInterfaceStatus](shapes-5.md#networkinterfacestatus) | no |  | The status of the network interface. |
| `NetworkInterfaceId` | string | no | length 0..255; pattern `^eni-[0-9a-z]*$` | The network interface ID. |

### NetworkInterfaceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `AVAILABLE` |  |
| `CREATION_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETED` |  |
| `DELETION_FAILED` |  |
| `DELETION_SCHEDULED` |  |
| `ATTACHMENT_FAILED_ROLLBACK_FAILED` |  |

### NewDefaultValues

- Kind: structure
- The configuration that overrides the existing default values for a dataset parameter that is inherited from another dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringStaticValues` | list<string> | no | length 1..32 | A list of static default values for a given string parameter. |
| `DecimalStaticValues` | list<double> | no | length 1..32 | A list of static default values for a given decimal parameter. |
| `DateTimeStaticValues` | list<timestamp> | no | length 1..32 | A list of static default values for a given date time parameter. |
| `IntegerStaticValues` | list<long> | no | length 1..32 | A list of static default values for a given integer parameter. |

### NoneConnectionMetadata

- Kind: structure
- Authentication metadata for connections that do not require authentication credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseEndpoint` | string | yes | length 1..8192; pattern `^https://` | The base endpoint URL for connections that do not require authentication. |

### NullFilterOption

- Kind: enum

| Value | Description |
|---|---|
| `ALL_VALUES` |  |
| `NON_NULLS_ONLY` |  |
| `NULLS_ONLY` |  |

### NullFilterType

- Kind: enum

| Value | Description |
|---|---|
| `ALL_VALUES` |  |
| `NON_NULLS_ONLY` |  |
| `NULLS_ONLY` |  |

### NullValueFormatConfiguration

- Kind: structure
- The options that determine the null value format configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NullString` | string | yes | length 1..128; sensitive | Determines the null string of null values. |

### NumberScale

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `AUTO` |  |
| `THOUSANDS` |  |
| `MILLIONS` |  |
| `BILLIONS` |  |
| `TRILLIONS` |  |
| `LAKHS` |  |
| `CRORES` |  |

### NumericAxisOptions

- Kind: structure
- The options for an axis with a numeric field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scale` | [AxisScale](shapes-1.md#axisscale) | no |  | The scale setup of a numeric axis. |
| `Range` | [AxisDisplayRange](shapes-1.md#axisdisplayrange) | no |  | The range setup of a numeric axis. |

### NumericEqualityDrillDownFilter

- Kind: structure
- The numeric equality type drill down filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | [ColumnIdentifier](shapes-2.md#columnidentifier) | yes |  | The column that the filter is applied to. |
| `Value` | double | yes | model default `0` | The value of the double input numeric drill down filter. |

### NumericEqualityMatchOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `DOES_NOT_EQUAL` |  |

### NumericFilterSelectAllOptions

- Kind: enum

| Value | Description |
|---|---|
| `FILTER_ALL_VALUES` |  |

### NumericRangeFilterValue

- Kind: structure
- The value input pf the numeric range filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticValue` | double | no |  | The static value of the numeric range filter. |
| `Parameter` | string | no | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The parameter that is used in the numeric range. |

### NumericSeparatorSymbol

- Kind: enum

| Value | Description |
|---|---|
| `COMMA` |  |
| `DOT` |  |
| `SPACE` |  |

### OAuthClientAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `TOKEN` |  |

### OAuthClientCredentials

- Kind: structure
- The OAuth 2.0 client credentials used for authenticating a data source connection. Use this structure to provide a client ID, client secret, and username directly instead of referencing a secret stored in Amazon Secrets Manager. This structure supports data sources that use two-legged OAuth (2LO) authentication, such as Snowflake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | no | length 1..256; pattern `^[^\p{Cc}]+$`; sensitive | The client ID of the OAuth 2.0 application that is registered with the data source provider. |
| `ClientSecret` | string | no | length 1..2048; pattern `^[^\p{Cc}]+$`; sensitive | The client secret of the OAuth 2.0 application that is registered with the data source provider. |
| `Username` | string | no | length 1..64; sensitive | The username of the account that is used for OAuth 2.0 client credentials authentication with the data source provider. |

### OneDriveClientCredentials

- Kind: structure
- The client credentials for connecting to a Microsoft OneDrive data source using two-legged OAuth (2LO) certificate-based authentication. OneDrive connections access files stored in your OneDrive storage. The tenant ID and client ID are supplied through `OneDriveParameters`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyArn` | string | yes | length 1..2048; pattern `^arn:[-a-z0-9]*:kms:[-a-z0-9]*:[0-9]{12}:key/.+$`; sensitive | The Amazon Resource Name (ARN) of the Key Management Service (KMS) key used to encrypt the OneDrive certificate credentials. This field is required. |
| `CertThumbprint` | string | yes | length 1..128; sensitive | The thumbprint of the certificate used for two-legged OAuth (2LO) authentication to OneDrive. This field is required. |

### OneDriveParameters

- Kind: structure
- The connection parameters for an OneDrive data source. Provide these parameters in the `DataSourceParameters` object when you create or update a data source that uses OneDrive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | no | length 1..100 | The tenant ID for the OneDrive data source. |
| `ClientId` | string | no | length 1..100 | The client ID for the OneDrive data source. |
| `AuthType` | [AuthType](shapes-1.md#authtype) | no |  | The authentication type for the OneDrive data source. Valid values include:<br>- `TWO_LEGGED_OAUTH` – Server-to-server authentication using client credentials that do not require user interaction.<br>- `THREE_LEGGED_OAUTH` – Interactive OAuth that requires user consent. |

### OracleParameters

- Kind: structure
- The parameters for Oracle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | An Oracle host. |
| `Port` | integer | yes | range 1..65535 | The port. |
| `Database` | string | yes | length 1..128 | The database. |
| `UseServiceName` | boolean | no | model default `false` | A Boolean value that indicates whether the `Database` uses a service name or an SID. If this value is left blank, the default value is `SID`. If this value is set to `false`, the value is `SID`. |

### OtherCategories

- Kind: enum

| Value | Description |
|---|---|
| `INCLUDE` |  |
| `EXCLUDE` |  |

### OutputColumn

- Kind: structure
- Output column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128 | The display name of the column.. |
| `Id` | string | no | length 1..256 | A unique identifier for the output column. |
| `Description` | string | no | length 0..500; sensitive | A description for a column. |
| `Type` | [ColumnDataType](shapes-2.md#columndatatype) | no |  | The data type of the column. |
| `SubType` | [ColumnDataSubType](shapes-2.md#columndatasubtype) | no |  | The sub data type of the column. |

### OutputColumnNameOverride

- Kind: structure
- Specifies a mapping to override the name of an output column from a transform operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceColumnName` | string | no | length 1..128 | The original name of the column from the source transform operation. |
| `OutputColumnName` | string | yes | length 1..128 | The new name to assign to the column in the output. |

### OverrideDatasetParameterOperation

- Kind: structure
- A transform operation that overrides the dataset parameter values that are defined in another dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The name of the parameter to be overridden with different values. |
| `NewParameterName` | string | no | length 1..2048; pattern `^[a-zA-Z0-9]+$` | The new name for the parameter. |
| `NewDefaultValues` | [NewDefaultValues](shapes-5.md#newdefaultvalues) | no |  | The new default values for the parameter. |

### PaginationConfiguration

- Kind: structure
- The pagination configuration for a table visual or boxplot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageSize` | long | yes |  | Indicates how many items render in one page. |
| `PageNumber` | long | yes | range 0.. | Indicates the page number. |

### Palette

- Kind: structure
- The color palette.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Foreground` | string | no | pattern `^#[A-F0-9]{6}$` | The foreground color. |
| `Background` | string | no | pattern `^#[A-F0-9]{6}$` | The background color. |

### PanelBorderStyle

- Kind: enum

| Value | Description |
|---|---|
| `SOLID` |  |
| `DASHED` |  |
| `DOTTED` |  |

### PaperOrientation

- Kind: enum

| Value | Description |
|---|---|
| `PORTRAIT` |  |
| `LANDSCAPE` |  |

### PaperSize

- Kind: enum

| Value | Description |
|---|---|
| `US_LETTER` |  |
| `US_LEGAL` |  |
| `US_TABLOID_LEDGER` |  |
| `A0` |  |
| `A1` |  |
| `A2` |  |
| `A3` |  |
| `A4` |  |
| `A5` |  |
| `JIS_B4` |  |
| `JIS_B5` |  |

### ParameterSelectableValues

- Kind: structure
- A list of selectable values that are used in a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | no | length 0..50000 | The values that are used in `ParameterSelectableValues`. |
| `LinkToDataSetColumn` | [ColumnIdentifier](shapes-2.md#columnidentifier) | no |  | The column identifier that fetches values from the data set. |

### ParameterValueType

- Kind: enum

| Value | Description |
|---|---|
| `MULTI_VALUED` |  |
| `SINGLE_VALUED` |  |

### ParentDataSet

- Kind: structure
- References a parent dataset that serves as a data source, including its columns and metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetArn` | string | yes |  | The Amazon Resource Name (ARN) of the parent dataset. |
| `InputColumns` | list<[InputColumn](shapes-4.md#inputcolumn)> | yes | length 0..2048 | The list of input columns available from the parent dataset. |

### PercentVisibleRange

- Kind: structure
- The percent range in the visible range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | double | no | range 0..100 | The lower bound of the range. |
| `To` | double | no | range 0..100 | The top bound of the range. |

### PercentileAggregation

- Kind: structure
- An aggregation based on the percentile of values in a dimension or measure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PercentileValue` | double | no | range 0..100 | The percentile value. This value can be any numeric constant 0–100. A percentile value of 50 computes the median value of the measure. |

### Permission

- Kind: structure
- A structure that contains the permission information for one principal against one flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Actions` | list<string> | yes |  | A list of actions that the principal can perform against the flow.<br>The following are the list of values to set a principal as a flow owner:<br>- quicksight:PublishFlow<br>- quicksight:GetFlow<br>- quicksight:UpdateFlowPermissions<br>- quicksight:GetFlowSession<br>- quicksight:StartFlowSession<br>- quicksight:StopFlowSession<br>- quicksight:UpdateFlowSession<br>- quicksight:UnpublishFlow<br>- quicksight:GetFlowStages<br>- quicksight:DeleteFlow<br>- quicksight:DescribeFlowPermissions<br>- quicksight:UpdateFlow<br>- quicksight:CreatePresignedUrl<br>The following are the list of values to set a principal as a flow viewer:<br>- quicksight:GetFlow<br>- quicksight:UpdateFlowSession<br>- quicksight:StartFlowSession<br>- quicksight:StopFlowSession<br>- quicksight:GetFlowSession<br>- quicksight:CreatePresignedUrl<br>- quicksight:GetFlowStages |
| `Principal` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the principal. This can be an Quick user, group or namespace associated with the flow. Namespace principal can only be set as a viewer and will grant everyone in the same namespace viewer permissions. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
