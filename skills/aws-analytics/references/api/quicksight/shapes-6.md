---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight data types (quicksight) (part 6/13)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `quicksight`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L69214-L69220 (shape `RegisteredUserQuickChatEmbeddingConfiguration`, lines 69214-69220 of the model file, verbatim):

```json
    "com.amazonaws.quicksight#RegisteredUserQuickChatEmbeddingConfiguration": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>An object that provides information about the configuration of a chat agent.</p>"
      }
    },
```

## Options / Props

### AccessControlApplication

- Kind: structure
- An access control application. It defines how an external client signs in to Quick Sight with OAuth 2.0. Client secret values are never included.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the access control application. |
| `Arn` | string | yes |  | The ARN of the access control application. |
| `Name` | string | yes | length 1..128 | The name of the access control application. |
| `Namespace` | string | yes |  | The Quick Sight namespace that the access control application belongs to. |
| `AuthenticationType` | [AccessControlApplicationAuthenticationType](shapes-1.md#accesscontrolapplicationauthenticationtype) | yes |  | The authentication protocol that the access control application uses. |
| `Status` | [AccessControlApplicationStatus](shapes-1.md#accesscontrolapplicationstatus) | yes |  | The status of the access control application. |
| `CreatedTime` | timestamp | yes |  | The time when the access control application was created. |
| `LastUpdatedTime` | timestamp | yes |  | The time when the access control application was last updated. |
| `TenantUrl` | string | yes |  | The tenant URL of the access control application. This URL hosts the OAuth 2.0 and OpenID Connect endpoints for the application, such as `/authorize`, `/token`, `/.well-known/openid-configuration`, and `/jwks`. |
| `Description` | string | no | length 1..256; pattern `^[A-Za-z0-9 _.,!?\-]*$` | The description of the access control application. |
| `IdcApplicationArn` | string | no |  | The ARN of the Amazon Web Services IAM Identity Center application that Quick Sight manages for this access control application. This value is present when the `IdpAuthorizingType` is `IDC_AUTH_CODE`, or when a trusted token issuer is configured. |
| `IdpAuthorizingConfiguration` | [IdpAuthorizingConfig](shapes-4.md#idpauthorizingconfig) | no |  | The identity provider configuration of the access control application. Client secret values are never included. |
| `QuickAuthenticationConfiguration` | [QuickAuthenticationConfig](shapes-6.md#quickauthenticationconfig) | no |  | The Quick Sight authentication configuration of the access control application. Client secret values are never included. |

### AccessControlApplicationSummary

- Kind: structure
- A summary of an access control application, including its ID, ARN, name, namespace, authentication type, status, and timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The ID of the access control application. |
| `Arn` | string | yes |  | The ARN of the access control application. |
| `Name` | string | yes | length 1..128 | The name of the access control application. |
| `Namespace` | string | yes |  | The Quick Sight namespace that the access control application belongs to. |
| `AuthenticationType` | [AccessControlApplicationAuthenticationType](shapes-1.md#accesscontrolapplicationauthenticationtype) | yes |  | The authentication protocol that the access control application uses. |
| `Status` | [AccessControlApplicationStatus](shapes-1.md#accesscontrolapplicationstatus) | yes |  | The status of the access control application. |
| `CreatedTime` | timestamp | yes |  | The time when the access control application was created. |
| `LastUpdatedTime` | timestamp | yes |  | The time when the access control application was last updated. |
| `TenantUrl` | string | yes |  | The tenant URL of the access control application. This URL hosts the OAuth 2.0 and OpenID Connect endpoints for the application, such as `/authorize`, `/token`, `/.well-known/openid-configuration`, and `/jwks`. |
| `IdpAuthorizingConfiguration` | [IdpAuthorizingConfigSummary](shapes-4.md#idpauthorizingconfigsummary) | no |  | A summary of the identity provider configuration of the access control application, without client secret information. |
| `QuickAuthenticationConfiguration` | [QuickAuthenticationConfig](shapes-6.md#quickauthenticationconfig) | no |  | The Quick Sight authentication configuration of the access control application. Client secret values are never included. |
| `Description` | string | no | length 1..256; pattern `^[A-Za-z0-9 _.,!?\-]*$` | The description of the access control application. |

### ActionConnector

- Kind: structure
- Contains detailed information about an action connector, including its configuration, status, and enabled actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the action connector. |
| `ActionConnectorId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the action connector. |
| `Type` | [ActionConnectorType](shapes-1.md#actionconnectortype) | yes |  | The type of action connector. |
| `Name` | string | yes | length 1..255; pattern `^[A-Za-z0-9](?:[\w- ]*[A-Za-z0-9])?$`; sensitive | The name of the action connector. |
| `CreatedTime` | timestamp | no |  | The timestamp when the action connector was created. |
| `LastUpdatedTime` | timestamp | yes |  | The date and time when the action connector was last updated. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | The current status of the action connector. |
| `Error` | [ActionConnectorError](shapes-1.md#actionconnectorerror) | no |  | Error information if the action connector is in an error state. |
| `Description` | string | no | length 1..2048; pattern `^[A-Za-z0-9 _.,!?-]*$`; sensitive | The description of the action connector. |
| `AuthenticationConfig` | [ReadAuthConfig](shapes-6.md#readauthconfig) | no |  | The authentication configuration used to connect to the external service. |
| `EnabledActions` | list<string> | no | length 0..100 | The list of actions that are enabled for this connector. |
| `VpcConnectionArn` | string | no |  | The ARN of the VPC connection used for secure connectivity to the external service. |

### ActionConnectorSummary

- Kind: structure
- Contains summary information about an action connector, used in list and search operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the action connector. |
| `ActionConnectorId` | string | yes | length 1..512; pattern `^[\w\-]+$` | The unique identifier of the action connector. |
| `Type` | [ActionConnectorType](shapes-1.md#actionconnectortype) | yes |  | The type of action connector (e.g., SALESFORCE, JIRA, CUSTOM, BEDROCK). |
| `Name` | string | yes | length 1..255; pattern `^[A-Za-z0-9](?:[\w- ]*[A-Za-z0-9])?$`; sensitive | The name of the action connector. |
| `CreatedTime` | timestamp | no |  | The date and time when the action connector was created. |
| `LastUpdatedTime` | timestamp | yes |  | The date and time when the action connector was last updated. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | The current status of the action connector. |
| `Error` | [ActionConnectorError](shapes-1.md#actionconnectorerror) | no |  | Error information if the action connector is in an error state. |

### AnalysisSummary

- Kind: structure
- The summary metadata that describes an analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) for the analysis. |
| `AnalysisId` | string | no | length 1..512; pattern `^[\w\-]+$` | The ID of the analysis. This ID displays in the URL. |
| `Name` | string | no | length 1..2048 | The name of the analysis. This name is displayed in the Quick Sight console. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | The last known status for the analysis. |
| `CreatedTime` | timestamp | no |  | The time that the analysis was created. |
| `LastUpdatedTime` | timestamp | no |  | The time that the analysis was last updated. |

### AssetBundleImportJobDataSetOverrideParameters

- Kind: structure
- The override parameters for a single dataset that is being imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetId` | string | yes |  | The ID of the dataset to apply overrides to. |
| `Name` | string | no | length 1..128 | A new name for the dataset. |
| `DataSetRefreshProperties` | [DataSetRefreshProperties](shapes-6.md#datasetrefreshproperties) | no |  |  |

### AxisLabelOptions

- Kind: structure
- The label options for a chart axis. You must specify the field that the label is targeted to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  | The font configuration of the axis label. |
| `CustomLabel` | string | no |  | The text for the axis label. |
| `ApplyTo` | [AxisLabelReferenceOptions](shapes-2.md#axislabelreferenceoptions) | no |  | The options that indicate which field the label belongs to. |

### ControlTitleFontConfiguration

- Kind: structure
- Configures the display properties of the control title.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FontConfiguration` | [FontConfiguration](shapes-6.md#fontconfiguration) | no |  | Configures the font settings for the control title. |
| `TextAlignment` | [HorizontalTextAlignment](shapes-4.md#horizontaltextalignment) | no |  | Determines the alignment of the control title. |

### DashboardVersionSummary

- Kind: structure
- Dashboard version summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `CreatedTime` | timestamp | no |  | The time that this dashboard version was created. |
| `VersionNumber` | long | no | range 1.. | Version number. |
| `Status` | [ResourceStatus](shapes-6.md#resourcestatus) | no |  | The HTTP status of the request. |
| `SourceEntityArn` | string | no |  | Source entity ARN. |
| `Description` | string | no | length 1..512 | Description. |

### DataPathType

- Kind: structure
- The type of the data path value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PivotTableDataPathType` | [PivotTableDataPathType](shapes-6.md#pivottabledatapathtype) | no |  | The type of data path value utilized in a pivot table. Choose one of the following options:<br>- `HIERARCHY_ROWS_LAYOUT_COLUMN` - The type of data path for the rows layout column, when `RowsLayout` is set to `HIERARCHY`.<br>- `MULTIPLE_ROW_METRICS_COLUMN` - The type of data path for the metric column when the row is set to Metric Placement.<br>- `EMPTY_COLUMN_HEADER` - The type of data path for the column with empty column header, when there is no field in `ColumnsFieldWell` and the row is set to Metric Placement.<br>- `COUNT_METRIC_COLUMN` - The type of data path for the column with `COUNT` as the metric, when there is no field in the `ValuesFieldWell`. |

### DataPathValue

- Kind: structure
- The data path that needs to be sorted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | no | length 1..512 | The field ID of the field that needs to be sorted. |
| `FieldValue` | string | no | length 0..2048; sensitive | The actual value of the field that needs to be sorted. |
| `DataPathType` | [DataPathType](shapes-6.md#datapathtype) | no |  | The type configuration of the field. |

### DataSetRefreshProperties

- Kind: structure
- The refresh properties of a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RefreshConfiguration` | [RefreshConfiguration](shapes-6.md#refreshconfiguration) | no |  | The refresh configuration for a dataset. |
| `FailureConfiguration` | [RefreshFailureConfiguration](shapes-6.md#refreshfailureconfiguration) | no |  | The failure configuration for a dataset. |

### DateTimeDefaultValues

- Kind: structure
- The default values of the `DateTimeParameterDeclaration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamicValue` | [DynamicDefaultValue](shapes-3.md#dynamicdefaultvalue) | no |  | The dynamic value of the `DataTimeDefaultValues`. Different defaults are displayed according to users, groups, and values mapping. |
| `StaticValues` | list<timestamp> | no | length 0..50000 | The static values of the `DataTimeDefaultValues`. |
| `RollingDate` | [RollingDateConfiguration](shapes-6.md#rollingdateconfiguration) | no |  | The rolling date of the `DataTimeDefaultValues`. The date is determined from the dataset based on input expression. |

### DefaultGridLayoutConfiguration

- Kind: structure
- The options that determine the default settings for a grid layout configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CanvasSizeOptions` | [GridLayoutCanvasSizeOptions](shapes-6.md#gridlayoutcanvassizeoptions) | yes |  | Determines the screen canvas size options for a grid layout. |

### DefaultInteractiveLayoutConfiguration

- Kind: structure
- The options that determine the default settings for interactive layout configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Grid` | [DefaultGridLayoutConfiguration](shapes-6.md#defaultgridlayoutconfiguration) | no |  | The options that determine the default settings for a grid layout configuration. |
| `FreeForm` | [DefaultFreeFormLayoutConfiguration](shapes-4.md#defaultfreeformlayoutconfiguration) | no |  | The options that determine the default settings of a free-form layout configuration. |

### DlpSettingDetails

- Kind: structure
- The full configuration details of a DLP setting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DlpSettingId` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\-_]+$` | The ID of the DLP setting. |
| `Name` | string | yes | length 1..255; pattern `^[A-Za-z0-9](?:[\w- &]*[A-Za-z0-9])?$` | The display name of the DLP setting. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the DLP setting. |
| `Status` | [DlpSettingStatus](shapes-3.md#dlpsettingstatus) | yes |  | The status of the DLP setting. Valid values are `ACTIVE` and `INACTIVE`. |
| `ProviderType` | [DlpProviderType](shapes-3.md#dlpprovidertype) | yes |  | The type of external DLP provider used for sensitivity label classification. |
| `ProviderConfig` | [ProviderConfig](shapes-6.md#providerconfig) | yes |  | The provider-specific configuration for the DLP integration. |
| `ProviderOutageAction` | [DlpAction](shapes-3.md#dlpaction) | yes |  | The behavior applied when the DLP provider is unreachable. Valid values are `ALLOW`, `WARN`, and `BLOCK`. |
| `CreatedAt` | timestamp | yes |  | The date and time that the DLP setting was created, in ISO 8601 format. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the DLP setting was most recently updated, in ISO 8601 format. |

### EffectiveLimit

- Kind: structure
- The effective limit for a resource type that applies to a user, considering all applicable profile assignments and inheritance rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ResourceType](shapes-6.md#resourcetype) | yes |  | The type of resource that the limit applies to. |
| `limitValue` | long | yes | range 0.. | The maximum allowed value for the resource. |
| `limitUnit` | [LimitUnit](shapes-5.md#limitunit) | yes |  | The unit of measurement for the limit. |
| `source` | [LimitSource](shapes-5.md#limitsource) | yes |  | The source from which this limit was inherited. Possible values:<br>- `DIRECT_USER` – The limit comes from a profile directly assigned to the user.<br>- `GROUP` – The limit comes from a profile assigned to a group the user belongs to.<br>- `ROLE` – The limit comes from a profile assigned to a role the user has.<br>- `ACCOUNT` – The limit comes from the account-level default profile.<br>- `SYSTEM_DEFAULT` – The limit comes from the built-in system default. |
| `profileId` | string | yes | length 1..128; pattern `^lp-[a-f0-9-]+$` | The identifier of the limits profile that defines this limit. |

### FontConfiguration

- Kind: structure
- Configures the display properties of the given text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FontSize` | [FontSize](shapes-6.md#fontsize) | no |  | The option that determines the text display size. |
| `FontDecoration` | [FontDecoration](shapes-4.md#fontdecoration) | no |  | Determines the appearance of decorative lines on the text. |
| `FontColor` | string | no | pattern `^#[A-F0-9]{6}$` | Determines the color of the text. |
| `FontWeight` | [FontWeight](shapes-4.md#fontweight) | no |  | The option that determines the text display weight, or boldness. |
| `FontStyle` | [FontStyle](shapes-4.md#fontstyle) | no |  | Determines the text display face that is inherited by the given font family. |
| `FontFamily` | string | no | length 0..256 | The font family that you want to use. |

### FontSize

- Kind: structure
- The option that determines the text display size.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Relative` | [RelativeFontSize](shapes-6.md#relativefontsize) | no |  | The lexical name for the text size, proportional to its surrounding context. |
| `Absolute` | string | no |  | The font size that you want to use in px. |

### GridLayoutCanvasSizeOptions

- Kind: structure
- Configuration options for the canvas of a grid layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScreenCanvasSizeOptions` | [GridLayoutScreenCanvasSizeOptions](shapes-6.md#gridlayoutscreencanvassizeoptions) | no |  | The options that determine the sizing of the canvas used in a grid layout. |

### GridLayoutScreenCanvasSizeOptions

- Kind: structure
- The options that determine the sizing of the canvas used in a grid layout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResizeOption` | [ResizeOption](shapes-6.md#resizeoption) | yes |  | This value determines the layout behavior when the viewport is resized.<br>- `FIXED`: A fixed width will be used when optimizing the layout. In the Quick Sight console, this option is called `Classic`.<br>- `RESPONSIVE`: The width of the canvas will be responsive and optimized to the view port. In the Quick Sight console, this option is called `Tiled`. |
| `OptimizedViewPortWidth` | string | no |  | The width that the view port will be optimized for when the layout renders. |

### Ingestion

- Kind: structure
- Information about the SPICE ingestion for a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the resource. |
| `IngestionId` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | Ingestion ID. |
| `IngestionStatus` | [IngestionStatus](shapes-4.md#ingestionstatus) | yes |  | Ingestion status. |
| `ErrorInfo` | [ErrorInfo](shapes-4.md#errorinfo) | no |  | Error information for this ingestion. |
| `RowInfo` | [RowInfo](shapes-6.md#rowinfo) | no |  |  |
| `QueueInfo` | [QueueInfo](shapes-6.md#queueinfo) | no |  |  |
| `CreatedTime` | timestamp | yes |  | The time that this ingestion started. |
| `IngestionTimeInSeconds` | long | no |  | The time that this ingestion took, measured in seconds. |
| `IngestionSizeInBytes` | long | no |  | The size of the data ingested, in bytes. |
| `RequestSource` | [IngestionRequestSource](shapes-4.md#ingestionrequestsource) | no |  | Event source for this ingestion. |
| `RequestType` | [IngestionRequestType](shapes-4.md#ingestionrequesttype) | no |  | Type of this ingestion. |

### InvalidTopicReviewedAnswer

- Kind: structure
- The definition for a `InvalidTopicReviewedAnswer`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnswerId` | string | no | length 0..256; pattern `^[A-Za-z0-9-_.\\+]*$` | The answer ID for the `InvalidTopicReviewedAnswer`. |
| `Error` | [ReviewedAnswerErrorCode](shapes-6.md#reviewedanswererrorcode) | no |  | The error that is returned for the `InvalidTopicReviewedAnswer`. |

### LimitsProfile

- Kind: structure
- A limits profile that defines resource usage limits for Amazon Quick Sight users. Limits profiles can be assigned to users, groups, or roles to control resource consumption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | yes | length 1..128; pattern `^lp-[a-f0-9-]+$` | The unique identifier for the limits profile. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the limits profile. |
| `accountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that contains the limits profile. |
| `profileName` | string | yes | length 1..256 | The display name of the limits profile. |
| `description` | string | no | length 0..1024 | The description of the limits profile. |
| `resourceLimits` | map<[ResourceType](shapes-6.md#resourcetype), [ProfileLimitValue](shapes-6.md#profilelimitvalue)> | yes |  | A map of resource types to their limit values. |
| `createdAt` | timestamp | yes |  | The date and time that the limits profile was created. |
| `updatedAt` | timestamp | yes |  | The date and time that the limits profile was last updated. |

### LinkSharingConfiguration

- Kind: structure
- A structure that contains the configuration of a shareable link to the dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Permissions` | list<[ResourcePermission](shapes-6.md#resourcepermission)> | no | length 1..64 | A structure that contains the permissions of a shareable link. |

### NamedEntityDefinition

- Kind: structure
- A structure that represents a named entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | string | no | length 0..256 | The name of the entity. |
| `PropertyName` | string | no | length 0..256 | The property name to be used for the named entity. |
| `PropertyRole` | [PropertyRole](shapes-6.md#propertyrole) | no |  | The property role. Valid values for this structure are `PRIMARY` and `ID`. |
| `PropertyUsage` | [PropertyUsage](shapes-6.md#propertyusage) | no |  | The property usage. Valid values for this structure are `INHERIT`, `DIMENSION`, and `MEASURE`. |
| `Metric` | [NamedEntityDefinitionMetric](shapes-5.md#namedentitydefinitionmetric) | no |  | The definition of a metric. |
| `RankOrder` | integer | no |  | The rank order of the named entity definition. |
| `PresentationOrder` | integer | no |  | The presentation order of the named entity definition. |
| `IsHidden` | boolean | no |  | A Boolean value that indicates whether the named entity definition is hidden. |

### PersonalizationMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### PivotConfiguration

- Kind: structure
- Configuration for a pivot operation, specifying which column contains labels and how to pivot them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelColumnName` | string | no | length 1..128 | The name of the column that contains the labels to be pivoted into separate columns. |
| `PivotedLabels` | list<[PivotedLabel](shapes-6.md#pivotedlabel)> | yes | length 0..100 | The list of specific label values to pivot into separate columns. |

### PivotTableConditionalFormattingScope

- Kind: structure
- The scope of the cell for conditional formatting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Role` | [PivotTableConditionalFormattingScopeRole](shapes-6.md#pivottableconditionalformattingscoperole) | no |  | The role (field, field total, grand total) of the cell for conditional formatting. |

### PivotTableConditionalFormattingScopeRole

- Kind: enum

| Value | Description |
|---|---|
| `FIELD` |  |
| `FIELD_TOTAL` |  |
| `GRAND_TOTAL` |  |

### PivotTableDataPathOption

- Kind: structure
- The data path options for the pivot table field options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataPathList` | list<[DataPathValue](shapes-6.md#datapathvalue)> | yes | length 0..20 | The list of data path values for the data path options. |
| `Width` | string | no |  | The width of the data path option. |

### PivotTableDataPathType

- Kind: enum

| Value | Description |
|---|---|
| `HIERARCHY_ROWS_LAYOUT_COLUMN` |  |
| `MULTIPLE_ROW_METRICS_COLUMN` |  |
| `EMPTY_COLUMN_HEADER` |  |
| `COUNT_METRIC_COLUMN` |  |

### PivotTableFieldCollapseState

- Kind: enum

| Value | Description |
|---|---|
| `COLLAPSED` |  |
| `EXPANDED` |  |

### PivotTableFieldCollapseStateOption

- Kind: structure
- The collapse state options for the pivot table field options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | [PivotTableFieldCollapseStateTarget](shapes-6.md#pivottablefieldcollapsestatetarget) | yes |  | A tagged-union object that sets the collapse state. |
| `State` | [PivotTableFieldCollapseState](shapes-6.md#pivottablefieldcollapsestate) | no |  | The state of the field target of a pivot table. Choose one of the following options:<br>- `COLLAPSED`<br>- `EXPANDED` |

### PivotTableFieldCollapseStateTarget

- Kind: structure
- The target of a pivot table field collapse state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | no |  | The field ID of the pivot table that the collapse state needs to be set to. |
| `FieldDataPathValues` | list<[DataPathValue](shapes-6.md#datapathvalue)> | no | length 0..20 | The data path of the pivot table's header. Used to set the collapse state. |

### PivotTableFieldSubtotalOptions

- Kind: structure
- The optional configuration of subtotals cells.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldId` | string | no | length 1..512 | The field ID of the subtotal options. |

### PivotTableMetricPlacement

- Kind: enum

| Value | Description |
|---|---|
| `ROW` |  |
| `COLUMN` |  |

### PivotTableRowsLayout

- Kind: enum

| Value | Description |
|---|---|
| `TABULAR` |  |
| `HIERARCHY` |  |

### PivotTableSubtotalLevel

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `CUSTOM` |  |
| `LAST` |  |

### PivotedLabel

- Kind: structure
- Specifies a label value to be pivoted into a separate column, including the new column name and identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelName` | string | yes | length 0..2047 | The label value from the source data to be pivoted. |
| `NewColumnName` | string | yes | length 1..128 | The name for the new column created from this pivoted label. |
| `NewColumnId` | string | yes | length 1..256 | A unique identifier for the new column created from this pivoted label. |

### PluginVisualAxisName

- Kind: enum

| Value | Description |
|---|---|
| `GROUP_BY` |  |
| `VALUE` |  |

### PluginVisualItemsLimitConfiguration

- Kind: structure
- A query limits configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ItemsLimit` | long | no |  | Determines how many values are be fetched at once. |

### PluginVisualOptions

- Kind: structure
- The options and persisted properties for the plugin visual.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisualProperties` | list<[PluginVisualProperty](shapes-6.md#pluginvisualproperty)> | no |  | The persisted properties and their values. |

### PluginVisualProperty

- Kind: structure
- The key value pair of the persisted property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the plugin visual property. |
| `Value` | string | no |  | The value of the plugin visual property. |

### PolicyPrincipal

- Kind: structure
- A principal that a governance policy is assigned to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the user, group, or account. |
| `PrincipalType` | [PrincipalType](shapes-6.md#principaltype) | no |  | The type of the principal. |
| `UpdatedAt` | timestamp | no |  | The date and time that the assignment was last updated. |
| `Revision` | long | no | range 1.. | The current revision of the assignment. |

### PolicyType

- Kind: enum
- The type of a governance policy.

| Value | Description |
|---|---|
| `LIMITS_PROFILE` |  |
| `CUSTOM_PERMISSIONS` |  |

### PostgreSqlParameters

- Kind: structure
- The parameters for PostgreSQL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | Host. |
| `Port` | integer | yes | range 1..65535 | Port. |
| `Database` | string | yes | length 1..128 | Database. |

### PreconditionNotMetException

- Kind: structure (error, client, HTTP 400)
- One or more preconditions aren't met.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### PrestoParameters

- Kind: structure
- The parameters for Presto.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..256 | Host. |
| `Port` | integer | yes | range 1..65535 | Port. |
| `Catalog` | string | yes | length 0..128 | Catalog. |

### PrimaryValueDisplayType

- Kind: enum

| Value | Description |
|---|---|
| `HIDDEN` |  |
| `COMPARISON` |  |
| `ACTUAL` |  |

### PrincipalType

- Kind: enum
- The type of an Amazon Quick Sight principal.

| Value | Description |
|---|---|
| `USER` |  |
| `GROUP` |  |
| `ACCOUNT` |  |

### ProfileLimitValue

- Kind: structure
- A value that defines a resource usage limit, consisting of a maximum value and a unit of measurement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxValue` | long | yes | range 0.. | The maximum allowed value for the resource. |
| `unit` | [LimitUnit](shapes-5.md#limitunit) | yes |  | The unit of measurement for the limit value. |

### PropertyRole

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `ID` |  |

### PropertyUsage

- Kind: enum

| Value | Description |
|---|---|
| `INHERIT` |  |
| `DIMENSION` |  |
| `MEASURE` |  |

### ProviderConfig

- Kind: union
- The provider-specific configuration for a DLP integration. This is a union type structure. For this structure to be valid, only one of the attributes can be defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MicrosoftPurview` | [MicrosoftPurviewProviderConfig](shapes-5.md#microsoftpurviewproviderconfig) | no |  | The configuration for a Microsoft Purview DLP integration. |

### PurchaseMode

- Kind: enum

| Value | Description |
|---|---|
| `MANUAL` |  |
| `AUTO_PURCHASE` |  |

### PutAssignmentEntry

- Kind: structure
- A principal to assign a policy to in a `BatchPutPolicyAssignmentByPolicy` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the user, group, or account to assign the policy to. |
| `ExistingPolicyArn` | string | no | length 1..2048; pattern `^arn:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]+:[\x21-\x39\x3b-\x7e]*:[0-9]{12}:[\x21-\x7e]+$` | The ARN of the policy that you expect the principal to have before this request. If the principal has a different policy of the same type, or no policy of that type, this entry fails with a `ConflictException` error code and makes no change. |
| `Revision` | long | no | range 1.. | The revision of the assignment from your most recent read. If the assignment has changed since that revision, this entry fails with a `ConflictException` error code. |

### QAResult

- Kind: structure
- The QA result that is made from the `DashboardVisual` or `GeneratedAnswer`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultType` | [QAResultType](shapes-6.md#qaresulttype) | no |  | The type of QA result. |
| `DashboardVisual` | [DashboardVisualResult](shapes-3.md#dashboardvisualresult) | no |  | The representation of a dashboard visual result. |
| `GeneratedAnswer` | [GeneratedAnswerResult](shapes-4.md#generatedanswerresult) | no |  | The representation of a generated answer result. |

### QAResultType

- Kind: enum

| Value | Description |
|---|---|
| `DASHBOARD_VISUAL` |  |
| `GENERATED_ANSWER` |  |
| `NO_ANSWER` |  |

### QBusinessInsightsStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### QBusinessParameters

- Kind: structure
- The parameters that are required to connect to an Amazon Q Business data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | yes | length 1..1284; pattern `^arn:[-a-z0-9]*:qbusiness:[-a-z0-9]*:[0-9]{12}:application/.+$` | The Amazon Resource Name (ARN) of the Amazon Q Business application. |

### QDataKey

- Kind: structure
- A structure that contains information about the `QDataKey`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QDataKeyArn` | string | no |  | The ARN of the KMS key that is registered to a Quick Sight account for encryption and decryption use as a `QDataKey`. |
| `QDataKeyType` | [QDataKeyType](shapes-6.md#qdatakeytype) | no |  | The type of `QDataKey`. |

### QDataKeyType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OWNED` |  |
| `CMK` |  |

### QSearchStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### QueryExecutionMode

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `MANUAL` |  |

### QueryExecutionOptions

- Kind: structure
- A structure that describes the query execution options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryExecutionMode` | [QueryExecutionMode](shapes-6.md#queryexecutionmode) | no |  | A structure that describes the query execution mode. |

### QueueInfo

- Kind: structure
- Information about a queued dataset SPICE ingestion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WaitingOnIngestion` | string | yes |  | The ID of the queued ingestion. |
| `QueuedIngestion` | string | yes |  | The ID of the ongoing ingestion. The queued ingestion is waiting for the ongoing ingestion to complete. |

### QuickAuthenticationConfig

- Kind: structure
- The Quick Sight authentication configuration of an access control application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuickAuthenticationType` | [QuickAuthenticationType](shapes-6.md#quickauthenticationtype) | yes |  | How the external client authenticates to Quick Sight. |
| `QuickAuthenticationConfigurationDetail` | [QuickAuthenticationConfigurationDetail](shapes-6.md#quickauthenticationconfigurationdetail) | no |  | The details of the Quick Sight authentication configuration. |

### QuickAuthenticationConfigCreateOutput

- Kind: structure
- The Quick Sight authentication configuration that is returned when an access control application is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuickAuthenticationType` | [QuickAuthenticationType](shapes-6.md#quickauthenticationtype) | yes |  | How the external client authenticates to Quick Sight. |
| `QuickAuthenticationConfigurationDetailCreateOutput` | [QuickAuthenticationConfigurationDetailCreateOutput](shapes-6.md#quickauthenticationconfigurationdetailcreateoutput) | no |  | The details of the Quick Sight authentication configuration. |

### QuickAuthenticationConfigInput

- Kind: structure
- The Quick Sight authentication configuration for an access control application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuickAuthenticationType` | [QuickAuthenticationType](shapes-6.md#quickauthenticationtype) | yes |  | How the external client authenticates to Quick Sight. |
| `QuickAuthenticationConfigurationDetailInput` | [QuickAuthenticationConfigurationDetailInput](shapes-6.md#quickauthenticationconfigurationdetailinput) | no |  | The details of the Quick Sight authentication configuration. |

### QuickAuthenticationConfigurationDetail

- Kind: union
- The details of the Quick Sight authentication configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuickManagedPublicAuthCode` | [QuickManagedPublicAuthCodeQuickAuthenticationConfig](shapes-6.md#quickmanagedpublicauthcodequickauthenticationconfig) | no |  | The configuration of a Quick Sight-managed public client. |

### QuickAuthenticationConfigurationDetailCreateOutput

- Kind: union
- The details of the Quick Sight authentication configuration that is returned when an access control application is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuickManagedPublicAuthCode` | [QuickManagedPublicAuthCodeQuickAuthenticationConfig](shapes-6.md#quickmanagedpublicauthcodequickauthenticationconfig) | no |  | The configuration of a Quick Sight-managed public client. |

### QuickAuthenticationConfigurationDetailInput

- Kind: union
- The details of the Quick Sight authentication configuration. Provide redirect URIs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuickManagedPublicAuthCode` | [QuickManagedAuthCodeQuickAuthenticationConfigInput](shapes-6.md#quickmanagedauthcodequickauthenticationconfiginput) | no |  | The configuration of a Quick Sight-managed public client. |

### QuickAuthenticationType

- Kind: enum
- How the external client authenticates to Quick Sight. The only valid value is `QUICK_MANAGED_PUBLIC_AUTH_CODE`: A public client that uses PKCE. Quick Sight generates the client ID.

| Value | Description |
|---|---|
| `QUICK_MANAGED_PUBLIC_AUTH_CODE` |  |

### QuickManagedAuthCodeQuickAuthenticationConfigInput

- Kind: structure
- The configuration for a Quick Sight-managed client. You provide the redirect URIs, and Quick Sight generates the client ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedirectUris` | list<string> | yes | length 1..10 | The OAuth 2.0 redirect URIs of the client. |

### QuickManagedPublicAuthCodeQuickAuthenticationConfig

- Kind: structure
- The configuration of a Quick Sight-managed public client that uses PKCE.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedirectUris` | list<string> | yes | length 1..10 | The OAuth 2.0 redirect URIs of the client. |
| `ClientId` | string | yes | length 1..256 | The OAuth 2.0 client ID. |

### QuickSightUserNotFoundException

- Kind: structure (error, client, HTTP 404)
- The user with the provided name isn't found. This error can happen in any operation that requires finding a user based on a provided user name, such as `DeleteUser`, `DescribeUser`, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### QuickSuiteActionsOption

- Kind: structure
- Determines if Actions in Amazon Quick Suite are enabled in a dashboard..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityStatus` | [DashboardBehavior](shapes-13.md#dashboardbehavior) | no |  | Availability status. |

### RadarChartAxesRangeScale

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `INDEPENDENT` |  |
| `SHARED` |  |

### RadarChartShape

- Kind: enum

| Value | Description |
|---|---|
| `CIRCLE` |  |
| `POLYGON` |  |

### RangeConstant

- Kind: structure
- A structure that represents a range constant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Minimum` | string | no | length 0..256; sensitive | The minimum value for a range constant. |
| `Maximum` | string | no | length 0..256; sensitive | The maximum value for a range constant. |

### RdsParameters

- Kind: structure
- The parameters for Amazon RDS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | length 1..64 | Instance ID. |
| `Database` | string | yes | length 1..128 | Database. |

### ReadAPIKeyConnectionMetadata

- Kind: structure
- Read-only authentication metadata for API key-based connections, containing non-sensitive configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseEndpoint` | string | yes | length 1..8192; pattern `^https://` | The base endpoint URL for API key authentication. |
| `Email` | string | no | pattern `^[\w.%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$`; sensitive | The email address associated with the API key authentication. |

### ReadAuthConfig

- Kind: structure
- Read-only authentication configuration containing non-sensitive authentication details for action connectors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationType` | [ConnectionAuthType](shapes-2.md#connectionauthtype) | yes |  | The type of authentication being used (BASIC, API_KEY, OAUTH2_CLIENT_CREDENTIALS, or OAUTH2_AUTHORIZATION_CODE). |
| `AuthenticationMetadata` | [ReadAuthenticationMetadata](shapes-6.md#readauthenticationmetadata) | yes |  | The authentication metadata containing configuration details specific to the authentication type. |

### ReadAuthenticationMetadata

- Kind: union
- Read-only authentication metadata union containing non-sensitive configuration details for different authentication types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizationCodeGrantMetadata` | [ReadAuthorizationCodeGrantMetadata](shapes-6.md#readauthorizationcodegrantmetadata) | no |  | Read-only metadata for OAuth2 authorization code grant flow configuration. |
| `ClientCredentialsGrantMetadata` | [ReadClientCredentialsGrantMetadata](shapes-6.md#readclientcredentialsgrantmetadata) | no |  | Read-only metadata for OAuth2 client credentials grant flow configuration. |
| `BasicAuthConnectionMetadata` | [ReadBasicAuthConnectionMetadata](shapes-6.md#readbasicauthconnectionmetadata) | no |  | Read-only metadata for basic authentication configuration. |
| `ApiKeyConnectionMetadata` | [ReadAPIKeyConnectionMetadata](shapes-6.md#readapikeyconnectionmetadata) | no |  | Read-only metadata for API key authentication configuration. |
| `NoneConnectionMetadata` | [ReadNoneConnectionMetadata](shapes-6.md#readnoneconnectionmetadata) | no |  | Read-only metadata for connections that do not require authentication. |
| `IamConnectionMetadata` | [ReadIamConnectionMetadata](shapes-6.md#readiamconnectionmetadata) | no |  | Read-only metadata for IAM-based authentication configuration. |

### ReadAuthorizationCodeGrantCredentialsDetails

- Kind: union
- Read-only credentials details for OAuth2 authorization code grant flow, containing non-sensitive configuration information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadAuthorizationCodeGrantDetails` | [ReadAuthorizationCodeGrantDetails](shapes-6.md#readauthorizationcodegrantdetails) | no |  | The read-only authorization code grant configuration details. |

### ReadAuthorizationCodeGrantDetails

- Kind: structure
- Read-only configuration details for OAuth2 authorization code grant flow, including endpoints and client information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 0..1024 | The client identifier for the OAuth2 authorization code grant flow. |
| `TokenEndpoint` | string | yes | length 1..8192; pattern `^https://` | The authorization server endpoint used to obtain access tokens via the authorization code grant flow. |
| `AuthorizationEndpoint` | string | yes | length 1..8192; pattern `^https://` | The authorization server endpoint used to obtain authorization codes from the resource owner. |

### ReadAuthorizationCodeGrantMetadata

- Kind: structure
- Read-only metadata for OAuth2 authorization code grant authentication configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseEndpoint` | string | yes | length 1..8192; pattern `^https://` | The base endpoint URL for the OAuth2 authorization code grant flow. |
| `RedirectUrl` | string | yes | length 1..8192; pattern `^https://` | The redirect URL where the authorization server will send the user after authorization. |
| `ReadAuthorizationCodeGrantCredentialsDetails` | [ReadAuthorizationCodeGrantCredentialsDetails](shapes-6.md#readauthorizationcodegrantcredentialsdetails) | no |  | The read-only credentials details for the authorization code grant flow. |
| `AuthorizationCodeGrantCredentialsSource` | [AuthorizationCodeGrantCredentialsSource](shapes-1.md#authorizationcodegrantcredentialssource) | no |  | The source of credentials for the authorization code grant flow. |

### ReadBasicAuthConnectionMetadata

- Kind: structure
- Read-only metadata for basic authentication connections, containing non-sensitive configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseEndpoint` | string | yes | length 1..8192; pattern `^https://` | The base endpoint URL for basic authentication. |
| `Username` | string | yes | sensitive | The username used for basic authentication. |

### ReadClientCredentialsDetails

- Kind: union
- Read-only details for OAuth2 client credentials, containing non-sensitive configuration information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadClientCredentialsGrantDetails` | [ReadClientCredentialsGrantDetails](shapes-6.md#readclientcredentialsgrantdetails) | no |  | The read-only client credentials grant configuration details. |

### ReadClientCredentialsGrantDetails

- Kind: structure
- Read-only configuration details for OAuth2 client credentials grant flow, including client ID and token endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 0..1024 | The client identifier for the OAuth2 client credentials grant flow. |
| `TokenEndpoint` | string | yes | length 1..8192; pattern `^https://` | The authorization server endpoint used to obtain access tokens via the client credentials grant flow. |

### ReadClientCredentialsGrantMetadata

- Kind: structure
- Read-only metadata for OAuth2 client credentials grant authentication configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseEndpoint` | string | yes | length 1..8192; pattern `^https://` | The base endpoint URL for the OAuth2 client credentials grant flow. |
| `ReadClientCredentialsDetails` | [ReadClientCredentialsDetails](shapes-6.md#readclientcredentialsdetails) | no |  | The read-only client credentials configuration details. |
| `ClientCredentialsSource` | [ClientCredentialsSource](shapes-2.md#clientcredentialssource) | no |  | The source of client credentials for the OAuth2 client credentials grant flow. |

### ReadIamConnectionMetadata

- Kind: structure
- Read-only metadata for IAM-based connections, containing role and source ARN information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role to assume for authentication. |
| `SourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the source resource for IAM authentication. |

### ReadNoneConnectionMetadata

- Kind: structure
- Read-only metadata for connections that do not require authentication credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseEndpoint` | string | yes | length 1..8192; pattern `^https://` | The base endpoint URL for connections that do not require authentication. |

### RecentSnapshotsConfigurations

- Kind: structure
- The recent snapshots configuration for an embedded Quick Sight dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | The recent snapshots configuration for an embedded Quick Sight dashboard. |

### RedshiftIAMParameters

- Kind: structure
- A structure that grants Quick Sight access to your cluster and make a call to the `redshift:GetClusterCredentials` API. For more information on the `redshift:GetClusterCredentials` API, see [`GetClusterCredentials`](https://docs.aws.amazon.com/redshift/latest/APIReference/API_GetClusterCredentials.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 20..2048 | Use the `RoleArn` structure to allow Quick Sight to call `redshift:GetClusterCredentials` on your cluster. The calling principal must have `iam:PassRole` access to pass the role to Quick Sight. The role's trust policy must allow the Quick Sight service principal to assume the role. |
| `DatabaseUser` | string | no | length 1..64 | The user whose permissions and group memberships will be used by Quick Sight to access the cluster. If this user already exists in your database, Amazon Quick Sight is granted the same permissions that the user has. If the user doesn't exist, set the value of `AutoCreateDatabaseUser` to `True` to create a new user with PUBLIC permissions. |
| `DatabaseGroups` | list<string> | no | length 1..50 | A list of groups whose permissions will be granted to Quick Sight to access the cluster. These permissions are combined with the permissions granted to Quick Sight by the `DatabaseUser`. If you choose to include this parameter, the `RoleArn` must grant access to `redshift:JoinGroup`. |
| `AutoCreateDatabaseUser` | boolean | no | model default `false` | Automatically creates a database user. If your database doesn't have a `DatabaseUser`, set this parameter to `True`. If there is no `DatabaseUser`, Quick Sight can't connect to your cluster. The `RoleArn` that you use for this operation must grant access to `redshift:CreateClusterUser` to successfully create the user. |

### RedshiftParameters

- Kind: structure
- The parameters for Amazon Redshift. The `ClusterId` field can be blank if `Host` and `Port` are both set. The `Host` and `Port` fields can be blank if the `ClusterId` field is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | no | length 1..256 | Host. This field can be blank if `ClusterId` is provided. |
| `Port` | integer | no | range 0..65535; model default `0` | Port. This field can be blank if the `ClusterId` is provided. |
| `Database` | string | yes | length 1..128 | Database. |
| `FederatedCatalog` | string | no | length 0..127 | The federated database to use for table and schema discovery. Specify the exact database name returned by `SHOW DATABASES`, such as `producer_database@catalog_name`. This value must differ from `Database`, which specifies the database used for the connection.<br>For `UpdateDataSource`, omit this parameter to keep the current catalog, or specify an empty string to clear the configured catalog. |
| `ClusterId` | string | no | length 1..64 | Cluster ID. This field can be blank if the `Host` and `Port` are provided. |
| `IAMParameters` | [RedshiftIAMParameters](shapes-6.md#redshiftiamparameters) | no |  | An optional parameter that uses IAM authentication to grant Quick Sight access to your cluster. This parameter can be used instead of [DataSourceCredentials](https://docs.aws.amazon.com/quicksight/latest/APIReference/API_DataSourceCredentials.html). |
| `IdentityCenterConfiguration` | [IdentityCenterConfiguration](shapes-4.md#identitycenterconfiguration) | no |  | An optional parameter that configures IAM Identity Center authentication to grant Quick Sight access to your cluster.<br>This parameter can only be specified if your Quick Sight account is configured with IAM Identity Center. |

### ReferenceLineCustomLabelConfiguration

- Kind: structure
- The configuration for a custom label on a `ReferenceLine`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomLabel` | string | yes | pattern `\S` | The string text of the custom label. |

### ReferenceLineLabelHorizontalPosition

- Kind: enum

| Value | Description |
|---|---|
| `LEFT` |  |
| `CENTER` |  |
| `RIGHT` |  |

### ReferenceLineLabelVerticalPosition

- Kind: enum

| Value | Description |
|---|---|
| `ABOVE` |  |
| `BELOW` |  |

### ReferenceLinePatternType

- Kind: enum

| Value | Description |
|---|---|
| `SOLID` |  |
| `DASHED` |  |
| `DOTTED` |  |

### ReferenceLineSeriesType

- Kind: enum

| Value | Description |
|---|---|
| `BAR` |  |
| `LINE` |  |

### ReferenceLineStaticDataConfiguration

- Kind: structure
- The static data configuration of the reference line data configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | double | yes | model default `0`; sensitive | The double input of the static data. |

### ReferenceLineStyleConfiguration

- Kind: structure
- The style configuration of the reference line.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Pattern` | [ReferenceLinePatternType](shapes-6.md#referencelinepatterntype) | no |  | The pattern type of the line style. Choose one of the following options:<br>- `SOLID`<br>- `DASHED`<br>- `DOTTED` |
| `Color` | string | no | pattern `^#[A-F0-9]{6}$` | The hex color of the reference line. |

### ReferenceLineValueLabelRelativePosition

- Kind: enum

| Value | Description |
|---|---|
| `BEFORE_CUSTOM_LABEL` |  |
| `AFTER_CUSTOM_LABEL` |  |

### RefreshConfiguration

- Kind: structure
- The refresh configuration of a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncrementalRefresh` | [IncrementalRefresh](shapes-5.md#incrementalrefresh) | yes |  | The incremental refresh for the dataset. |

### RefreshFailureAlertStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### RefreshFailureConfiguration

- Kind: structure
- The failure configuration of a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailAlert` | [RefreshFailureEmailAlert](shapes-6.md#refreshfailureemailalert) | no |  | The email alert configuration for a dataset refresh failure. |

### RefreshFailureEmailAlert

- Kind: structure
- The configuration settings for the email alerts that are sent when a dataset refresh fails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlertStatus` | [RefreshFailureAlertStatus](shapes-6.md#refreshfailurealertstatus) | no |  | The status value that determines if email alerts are sent. |

### RefreshInterval

- Kind: enum

| Value | Description |
|---|---|
| `MINUTE15` |  |
| `MINUTE30` |  |
| `HOURLY` |  |
| `DAILY` |  |
| `WEEKLY` |  |
| `MONTHLY` |  |

### RegisteredCustomerManagedKey

- Kind: structure
- A customer managed key structure that contains the information listed below:<br>- `KeyArn` - The ARN of a KMS key that is registered to a Quick Sight account for encryption and decryption use.<br>- `DefaultKey` - Indicates whether the current key is set as the default key for encryption and decryption use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | no |  | The ARN of the KMS key that is registered to a Quick Sight account for encryption and decryption use. |
| `DefaultKey` | boolean | no | model default `false` | Indicates whether a `RegisteredCustomerManagedKey` is set as the default key for encryption and decryption use. |

### RegisteredUserDashboardVisualEmbeddingConfiguration

- Kind: structure
- The experience that you are embedding. You can use this object to generate a url that embeds a visual into your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialDashboardVisualId` | [DashboardVisualId](shapes-3.md#dashboardvisualid) | yes |  | The visual ID for the visual that you want the user to embed. This ID is included in the output URL. When the URL in response is accessed, Amazon Quick Sight renders this visual.<br>The Amazon Resource Name (ARN) of the dashboard that the visual belongs to must be included in the `AuthorizedResourceArns` parameter. Otherwise, the request will fail with `InvalidParameterValueException`. |

### RegisteredUserGenerativeQnAEmbeddingConfiguration

- Kind: structure
- An object that provides information about the configuration of a Generative Q&A experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialTopicId` | string | no | length 1..2048; pattern `^[\w\-]+$` | The ID of the new Q reader experience topic that you want to make the starting topic in the Generative Q&A experience. You can find a topic ID by navigating to the Topics pane in the Quick application and opening a topic. The ID is in the URL for the topic that you open.<br>If you don't specify an initial topic or you specify a legacy topic, a list of all shared new reader experience topics is shown in the Generative Q&A experience for your readers. When you select an initial new reader experience topic, you can specify whether or not readers are allowed to select other new reader experience topics from the available ones in the list. |

### RegisteredUserQSearchBarEmbeddingConfiguration

- Kind: structure
- Information about the Q search bar embedding experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialTopicId` | string | no | length 1..2048; pattern `^[\w\-]+$` | The ID of the legacy Q topic that you want to use as the starting topic in the Q search bar. To locate the topic ID of the topic that you want to use, open the [Quick Sight console](https://quicksight.aws.amazon.com/), navigate to the Topics pane, and choose thre topic that you want to use. The `TopicID` is located in the URL of the topic that opens. When you select an initial topic, you can specify whether or not readers are allowed to select other topics from the list of available topics.<br>If you don't specify an initial topic or if you specify a new reader experience topic, a list of all shared legacy topics is shown in the Q bar. |

### RegisteredUserQuickChatEmbeddingConfiguration

- Kind: structure
- An object that provides information about the configuration of a chat agent.

(no members)

### RelationalTable

- Kind: structure
- A physical table type for relational data sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceArn` | string | yes |  | The Amazon Resource Name (ARN) for the data source. |
| `Catalog` | string | no | length 0..256 | The catalog associated with a table. |
| `Schema` | string | no | length 0..256 | The schema name. This name applies to certain relational database engines. |
| `Name` | string | yes | length 1..256 | The name of the relational table. |
| `InputColumns` | list<[InputColumn](shapes-4.md#inputcolumn)> | yes | length 0..2048 | The column schema of the table. |

### RelativeDateType

- Kind: enum

| Value | Description |
|---|---|
| `PREVIOUS` |  |
| `THIS` |  |
| `LAST` |  |
| `NOW` |  |
| `NEXT` |  |

### RelativeFontSize

- Kind: enum

| Value | Description |
|---|---|
| `EXTRA_SMALL` |  |
| `SMALL` |  |
| `MEDIUM` |  |
| `LARGE` |  |
| `EXTRA_LARGE` |  |

### RenameColumnOperation

- Kind: structure
- A transform operation that renames a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | yes | length 1..128 | The name of the column to be renamed. |
| `NewColumnName` | string | yes | length 1..128 | The new name for the column. |

### ResizeOption

- Kind: enum

| Value | Description |
|---|---|
| `FIXED` |  |
| `RESPONSIVE` |  |

### ResourceExistsException

- Kind: structure (error, client, HTTP 409)
- The resource specified already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | [ExceptionResourceType](shapes-3.md#exceptionresourcetype) | no |  | The resource type for this request. |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- One or more resources can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | [ExceptionResourceType](shapes-3.md#exceptionresourcetype) | no |  | The resource type for this request. |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### ResourcePermission

- Kind: structure
- Permission for the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principal` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the principal. This can be one of the following:<br>- The ARN of an Quick Sight user or group associated with a data source or dataset. (This is common.)<br>- The ARN of an Quick Sight user, group, or namespace associated with an analysis, dashboard, template, or theme. Namespace sharing is not supported for action connectors. (This is common.)<br>- The ARN of an Amazon Web Services account root: This is an IAM ARN rather than a Quick Sight ARN. Use this option only to share resources (templates) across Amazon Web Services accounts. Account root sharing is not supported for action connectors. (This is less common.) |
| `Actions` | list<string> | yes | length 1..20 | The IAM action to grant or revoke permissions on. |

### ResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATION_IN_PROGRESS` |  |
| `CREATION_SUCCESSFUL` |  |
| `CREATION_FAILED` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_SUCCESSFUL` |  |
| `UPDATE_FAILED` |  |
| `DELETED` |  |

### ResourceType

- Kind: enum
- The type of resource that a limit applies to.

| Value | Description |
|---|---|
| `INDEX_STORAGE` |  |
| `AGENT_HOURS` |  |

### ResourceUnavailableException

- Kind: structure (error, server, HTTP 503)
- This resource is currently unavailable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | [ExceptionResourceType](shapes-3.md#exceptionresourcetype) | no |  | The resource type for this request. |
| `RequestId` | string | no |  | The Amazon Web Services request ID for this request. |

### ReviewedAnswerErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_ERROR` |  |
| `MISSING_ANSWER` |  |
| `DATASET_DOES_NOT_EXIST` |  |
| `INVALID_DATASET_ARN` |  |
| `DUPLICATED_ANSWER` |  |
| `INVALID_DATA` |  |
| `MISSING_REQUIRED_FIELDS` |  |

### Role

- Kind: enum

| Value | Description |
|---|---|
| `ADMIN` |  |
| `AUTHOR` |  |
| `READER` |  |
| `ADMIN_PRO` |  |
| `AUTHOR_PRO` |  |
| `READER_PRO` |  |

### RollingDateConfiguration

- Kind: structure
- The rolling date configuration of a date time filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSetIdentifier` | string | no | length 0..2048 | The data set that is used in the rolling date configuration. |
| `Expression` | string | yes | length 1..4096; sensitive | The expression of the rolling date configuration. |

### RowInfo

- Kind: structure
- Information about rows for a data set SPICE ingestion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RowsIngested` | long | no |  | The number of rows that were ingested. |
| `RowsDropped` | long | no |  | The number of rows that were not ingested. |
| `TotalRowsInDataset` | long | no |  | The total number of rows in the dataset. |

### RowLevelPermissionFormatVersion

- Kind: enum

| Value | Description |
|---|---|
| `VERSION_1` |  |
| `VERSION_2` |  |

### RowLevelPermissionPolicy

- Kind: enum

| Value | Description |
|---|---|
| `GRANT_ACCESS` |  |
| `DENY_ACCESS` |  |

### RowLevelPermissionTagRule

- Kind: structure
- A set of rules associated with a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKey` | string | yes | length 1..128 | The unique key for a tag. |
| `ColumnName` | string | yes |  | The column name that a tag key is assigned to. |
| `TagMultiValueDelimiter` | string | no | length 0..10 | A string that you want to use to delimit the values when you pass the values at run time. For example, you can delimit the values with a comma. |
| `MatchAllValue` | string | no | length 1..256; sensitive | A string that you want to use to filter by all the values in a column in the dataset and don’t want to list the values one by one. For example, you can use an asterisk as your match all value. |

### S3BucketConfiguration

- Kind: structure
- An optional structure that contains the Amazon S3 bucket configuration that the generated snapshots are stored in. If you don't provide this information, generated snapshots are stored in the default Amazon Quick Sight bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | yes | pattern `\S` | The name of an existing Amazon S3 bucket where the generated snapshot artifacts are sent. |
| `BucketPrefix` | string | yes | pattern `\S` | The prefix of the Amazon S3 bucket that the generated snapshots are stored in. |
| `BucketRegion` | string | yes | pattern `\S` | The region that the Amazon S3 bucket is located in. The bucket must be located in the same region that the `StartDashboardSnapshotJob` API call is made. |

### S3KnowledgeBaseParameters

- Kind: structure
- The parameters that are required to connect to an S3 knowledge base data source.<br>Prerequisites: Amazon S3 bucket access<br>Before you call `CreateKnowledgeBase` for an Amazon S3 knowledge base, an administrator must grant Amazon QuickSight access to the source S3 bucket. If access has not been granted for the bucket, knowledge base creation fails.<br>To grant access, an administrator adds the bucket in the Amazon QuickSight admin console, under Permissions, Amazon Web Services resources, Amazon S3, Select S3 buckets. This authorizes the Amazon QuickSight service role to read the bucket. The bucket can be in the same Amazon Web Services account or, when the bucket owner has authorized your account, in a different account.<br>The service role requires at least the following permissions on the bucket:<br>- `s3:GetObject`<br>- `s3:ListBucket`<br>- `s3:GetBucketLocation`<br>- `s3:GetObjectVersion`<br>- `s3:ListBucketVersions`<br>For the full procedure, including cross-account buckets and KMS-encrypted buckets, see the Amazon S3 knowledge base administrator setup guide.<br>Note:<br>To grant access for a specific S3 knowledge base data source without granting account-wide S3 access, provide a custom IAM role on the data source by using `RoleArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no | length 20..2048 | Use the `RoleArn` structure to override an account-wide role for a specific S3 Knowledge Base data source. For example, say an account administrator has turned off all S3 access with an account-wide role. The administrator can then use `RoleArn` to bypass the account-wide role and allow S3 access for the single S3 Knowledge Base data source that is specified in the structure, even if the account-wide role forbidding S3 access is still active. |
| `BucketUrl` | string | yes | length 1..1024 | The URL of the S3 bucket that contains the knowledge base data. |
| `MetadataFilesLocation` | string | no | length 1..1024 | The Amazon S3 location (prefix) of per-document metadata files. Each metadata file describes a single source document and its indexable attributes, such as title, category, and version. This is not the global ACL configuration file. To apply a single global ACL file to the entire knowledge base, use the access control configuration instead. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
