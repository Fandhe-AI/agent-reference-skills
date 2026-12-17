---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appflow/service/2020-08-23/appflow-2020-08-23.json
---

# Amazon Appflow data types (appflow) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `appflow`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appflow/service/2020-08-23/appflow-2020-08-23.json#L9459-L9465 (shape `ServiceNowMetadata`, lines 9459-9465 of the model file, verbatim):

```json
    "com.amazonaws.appflow#ServiceNowMetadata": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p> The connector metadata specific to ServiceNow. </p>"
      }
    },
```

## Options / Props

### ConnectorConfiguration

- Kind: structure
- The configuration settings related to a given connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `canUseAsSource` | boolean | no | model default `false` | Specifies whether the connector can be used as a source. |
| `canUseAsDestination` | boolean | no | model default `false` | Specifies whether the connector can be used as a destination. |
| `supportedDestinationConnectors` | list<[ConnectorType](shapes-1.md#connectortype)> | no | length 0..100 | Lists the connectors that are available for use as destinations. |
| `supportedSchedulingFrequencies` | list<[ScheduleFrequencyType](shapes-2.md#schedulefrequencytype)> | no |  | Specifies the supported flow frequency for that connector. |
| `isPrivateLinkEnabled` | boolean | no | model default `false` | Specifies if PrivateLink is enabled for that connector. |
| `isPrivateLinkEndpointUrlRequired` | boolean | no | model default `false` | Specifies if a PrivateLink endpoint URL is required. |
| `supportedTriggerTypes` | list<[TriggerType](shapes-2.md#triggertype)> | no |  | Specifies the supported trigger types for the flow. |
| `connectorMetadata` | [ConnectorMetadata](shapes-2.md#connectormetadata) | no |  | Specifies connector-specific metadata such as `oAuthScopes`, `supportedRegions`, `privateLinkServiceUrl`, and so on. |
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | no |  | The connector type. |
| `connectorLabel` | string | no | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The label used for registering the connector. |
| `connectorDescription` | string | no | length 0..2048; pattern `^[\w!@#\-.?,\s]*$` | A description about the connector. |
| `connectorOwner` | string | no | length 0..256; pattern `.*` | The owner who developed the connector. |
| `connectorName` | string | no | length 0..256; pattern `.*` | The connector name. |
| `connectorVersion` | string | no | length 0..256; pattern `^\S+$` | The connector version. |
| `connectorArn` | string | no | length 0..512; pattern `^arn:aws:.*:.*:[0-9]+:` | The Amazon Resource Name (ARN) for the registered connector. |
| `connectorModes` | list<string> | no |  | The connection modes that the connector supports. |
| `authenticationConfig` | [AuthenticationConfig](shapes-1.md#authenticationconfig) | no |  | The authentication config required for the connector. |
| `connectorRuntimeSettings` | list<[ConnectorRuntimeSetting](shapes-1.md#connectorruntimesetting)> | no |  | The required connector runtime settings. |
| `supportedApiVersions` | list<string> | no |  | A list of API versions that are supported by the connector. |
| `supportedOperators` | list<[Operators](shapes-1.md#operators)> | no |  | A list of operators supported by the connector. |
| `supportedWriteOperations` | list<[WriteOperationType](shapes-2.md#writeoperationtype)> | no |  | A list of write operations supported by the connector. |
| `connectorProvisioningType` | [ConnectorProvisioningType](shapes-1.md#connectorprovisioningtype) | no |  | The provisioning type used to register the connector. |
| `connectorProvisioningConfig` | [ConnectorProvisioningConfig](shapes-1.md#connectorprovisioningconfig) | no |  | The configuration required for registering the connector. |
| `logoURL` | string | no | length 0..256; pattern `^(https?\|ftp\|file)://[-a-zA-Z0-9+&@#/%?=~_\|!:,.;]*[-a-zA-Z0-9+&@#/%=~_\|]$` | Logo URL of the connector. |
| `registeredAt` | timestamp | no |  | The date on which the connector was registered. |
| `registeredBy` | string | no | length 0..512; pattern `^\S+$` | Information about who registered the connector. |
| `supportedDataTransferTypes` | list<[SupportedDataTransferType](shapes-2.md#supporteddatatransfertype)> | no |  | The data transfer types that the connector supports.<br>RECORD<br>Structured records.<br>FILE<br>Files or binary data. |
| `supportedDataTransferApis` | list<[DataTransferApi](shapes-1.md#datatransferapi)> | no |  | The APIs of the connector application that Amazon AppFlow can use to transfer your data. |

### ConnectorDetail

- Kind: structure
- Information about the registered connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorDescription` | string | no | length 0..2048; pattern `^[\w!@#\-.?,\s]*$` | A description about the registered connector. |
| `connectorName` | string | no | length 0..256; pattern `.*` | The name of the connector. |
| `connectorOwner` | string | no | length 0..256; pattern `.*` | The owner of the connector. |
| `connectorVersion` | string | no | length 0..256; pattern `^\S+$` | The connector version. |
| `applicationType` | string | no | length 0..512; pattern `^\S+$` | The application type of the connector. |
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | no |  | The connector type. |
| `connectorLabel` | string | no | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | A label used for the connector. |
| `registeredAt` | timestamp | no |  | The time at which the connector was registered. |
| `registeredBy` | string | no | length 0..512; pattern `^\S+$` | The user who registered the connector. |
| `connectorProvisioningType` | [ConnectorProvisioningType](shapes-1.md#connectorprovisioningtype) | no |  | The provisioning type that the connector uses. |
| `connectorModes` | list<string> | no |  | The connection mode that the connector supports. |
| `supportedDataTransferTypes` | list<[SupportedDataTransferType](shapes-2.md#supporteddatatransfertype)> | no |  | The data transfer types that the connector supports.<br>RECORD<br>Structured records.<br>FILE<br>Files or binary data. |

### ConnectorEntityField

- Kind: structure
- Describes the data model of a connector field. For example, for an account entity, the fields would be account name, account ID, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 0..128; pattern `^\S+$` | The unique identifier of the connector field. |
| `parentIdentifier` | string | no | length 0..128; pattern `^\S+$` | The parent identifier of the connector field. |
| `label` | string | no | length 0..128; pattern `.*` | The label applied to a connector entity field. |
| `isPrimaryKey` | boolean | no | model default `false` | Booelan value that indicates whether this field can be used as a primary key. |
| `defaultValue` | string | no | length 0..2048; pattern `.*` | Default value that can be assigned to this field. |
| `isDeprecated` | boolean | no | model default `false` | Booelan value that indicates whether this field is deprecated or not. |
| `supportedFieldTypeDetails` | [SupportedFieldTypeDetails](shapes-2.md#supportedfieldtypedetails) | no |  | Contains details regarding the supported `FieldType`, including the corresponding `filterOperators` and `supportedValues`. |
| `description` | string | no | length 0..1024; pattern `^[\s\w/!@#+=.-]*$` | A description of the connector entity field. |
| `sourceProperties` | [SourceFieldProperties](shapes-2.md#sourcefieldproperties) | no |  | The properties that can be applied to a field when the connector is being used as a source. |
| `destinationProperties` | [DestinationFieldProperties](shapes-2.md#destinationfieldproperties) | no |  | The properties applied to a field when the connector is being used as a destination. |
| `customProperties` | map<string, string> | no | length 0..50 | A map that has specific properties related to the ConnectorEntityField. |

### ConnectorMetadata

- Kind: structure
- A structure to specify connector-specific metadata such as `oAuthScopes`, `supportedRegions`, `privateLinkServiceUrl`, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amplitude` | [AmplitudeMetadata](shapes-1.md#amplitudemetadata) | no |  | The connector metadata specific to Amplitude. |
| `Datadog` | [DatadogMetadata](shapes-1.md#datadogmetadata) | no |  | The connector metadata specific to Datadog. |
| `Dynatrace` | [DynatraceMetadata](shapes-1.md#dynatracemetadata) | no |  | The connector metadata specific to Dynatrace. |
| `GoogleAnalytics` | [GoogleAnalyticsMetadata](shapes-1.md#googleanalyticsmetadata) | no |  | The connector metadata specific to Google Analytics. |
| `InforNexus` | [InforNexusMetadata](shapes-1.md#infornexusmetadata) | no |  | The connector metadata specific to Infor Nexus. |
| `Marketo` | [MarketoMetadata](shapes-1.md#marketometadata) | no |  | The connector metadata specific to Marketo. |
| `Redshift` | [RedshiftMetadata](shapes-1.md#redshiftmetadata) | no |  | The connector metadata specific to Amazon Redshift. |
| `S3` | [S3Metadata](shapes-1.md#s3metadata) | no |  | The connector metadata specific to Amazon S3. |
| `Salesforce` | [SalesforceMetadata](shapes-2.md#salesforcemetadata) | no |  | The connector metadata specific to Salesforce. |
| `ServiceNow` | [ServiceNowMetadata](shapes-2.md#servicenowmetadata) | no |  | The connector metadata specific to ServiceNow. |
| `Singular` | [SingularMetadata](shapes-2.md#singularmetadata) | no |  | The connector metadata specific to Singular. |
| `Slack` | [SlackMetadata](shapes-2.md#slackmetadata) | no |  | The connector metadata specific to Slack. |
| `Snowflake` | [SnowflakeMetadata](shapes-2.md#snowflakemetadata) | no |  | The connector metadata specific to Snowflake. |
| `Trendmicro` | [TrendmicroMetadata](shapes-2.md#trendmicrometadata) | no |  | The connector metadata specific to Trend Micro. |
| `Veeva` | [VeevaMetadata](shapes-2.md#veevametadata) | no |  | The connector metadata specific to Veeva. |
| `Zendesk` | [ZendeskMetadata](shapes-2.md#zendeskmetadata) | no |  | The connector metadata specific to Zendesk. |
| `EventBridge` | [EventBridgeMetadata](shapes-1.md#eventbridgemetadata) | no |  | The connector metadata specific to Amazon EventBridge. |
| `Upsolver` | [UpsolverMetadata](shapes-2.md#upsolvermetadata) | no |  | The connector metadata specific to Upsolver. |
| `CustomerProfiles` | [CustomerProfilesMetadata](shapes-1.md#customerprofilesmetadata) | no |  | The connector metadata specific to Connect Customer Customer Profiles. |
| `Honeycode` | [HoneycodeMetadata](shapes-1.md#honeycodemetadata) | no |  | The connector metadata specific to Amazon Honeycode. |
| `SAPOData` | [SAPODataMetadata](shapes-1.md#sapodatametadata) | no |  |  |
| `Pardot` | [PardotMetadata](shapes-1.md#pardotmetadata) | no |  | The connector metadata specific to Salesforce Pardot. |

### ConnectorOperator

- Kind: structure
- The operation to be performed on the provided source fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amplitude` | [AmplitudeConnectorOperator](shapes-1.md#amplitudeconnectoroperator) | no |  | The operation to be performed on the provided Amplitude source fields. |
| `Datadog` | [DatadogConnectorOperator](shapes-1.md#datadogconnectoroperator) | no |  | The operation to be performed on the provided Datadog source fields. |
| `Dynatrace` | [DynatraceConnectorOperator](shapes-1.md#dynatraceconnectoroperator) | no |  | The operation to be performed on the provided Dynatrace source fields. |
| `GoogleAnalytics` | [GoogleAnalyticsConnectorOperator](shapes-1.md#googleanalyticsconnectoroperator) | no |  | The operation to be performed on the provided Google Analytics source fields. |
| `InforNexus` | [InforNexusConnectorOperator](shapes-1.md#infornexusconnectoroperator) | no |  | The operation to be performed on the provided Infor Nexus source fields. |
| `Marketo` | [MarketoConnectorOperator](shapes-1.md#marketoconnectoroperator) | no |  | The operation to be performed on the provided Marketo source fields. |
| `S3` | [S3ConnectorOperator](shapes-1.md#s3connectoroperator) | no |  | The operation to be performed on the provided Amazon S3 source fields. |
| `Salesforce` | [SalesforceConnectorOperator](shapes-2.md#salesforceconnectoroperator) | no |  | The operation to be performed on the provided Salesforce source fields. |
| `ServiceNow` | [ServiceNowConnectorOperator](shapes-2.md#servicenowconnectoroperator) | no |  | The operation to be performed on the provided ServiceNow source fields. |
| `Singular` | [SingularConnectorOperator](shapes-2.md#singularconnectoroperator) | no |  | The operation to be performed on the provided Singular source fields. |
| `Slack` | [SlackConnectorOperator](shapes-2.md#slackconnectoroperator) | no |  | The operation to be performed on the provided Slack source fields. |
| `Trendmicro` | [TrendmicroConnectorOperator](shapes-2.md#trendmicroconnectoroperator) | no |  | The operation to be performed on the provided Trend Micro source fields. |
| `Veeva` | [VeevaConnectorOperator](shapes-2.md#veevaconnectoroperator) | no |  | The operation to be performed on the provided Veeva source fields. |
| `Zendesk` | [ZendeskConnectorOperator](shapes-2.md#zendeskconnectoroperator) | no |  | The operation to be performed on the provided Zendesk source fields. |
| `SAPOData` | [SAPODataConnectorOperator](shapes-1.md#sapodataconnectoroperator) | no |  | The operation to be performed on the provided SAPOData source fields. |
| `CustomConnector` | [Operator](shapes-1.md#operator) | no |  | Operators supported by the custom connector. |
| `Pardot` | [PardotConnectorOperator](shapes-1.md#pardotconnectoroperator) | no |  | The operation to be performed on the provided Salesforce Pardot source fields. |

### ConnectorProfile

- Kind: structure
- Describes an instance of a connector. This includes the provided name, credentials ARN, connection-mode, and so on. To keep the API intuitive and extensible, the fields that are common to all types of connector profiles are explicitly specified at the top level. The rest of the connector-specific properties are available via the `connectorProfileProperties` field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorProfileArn` | string | no | length 0..512; pattern `^arn:aws:appflow:.*:[0-9]+:` | The Amazon Resource Name (ARN) of the connector profile. |
| `connectorProfileName` | string | no | length 0..256; pattern `^[\w/!@#+=.-]+$` | The name of the connector profile. The name is unique for each `ConnectorProfile` in the Amazon Web Services account. |
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | no |  | The type of connector, such as Salesforce, Amplitude, and so on. |
| `connectorLabel` | string | no | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The label for the connector profile being created. |
| `connectionMode` | [ConnectionMode](shapes-1.md#connectionmode) | no |  | Indicates the connection mode and if it is public or private. |
| `credentialsArn` | string | no | length 0..512; pattern `^arn:aws:.*:.*:[0-9]+:` | The Amazon Resource Name (ARN) of the connector profile credentials. |
| `connectorProfileProperties` | [ConnectorProfileProperties](shapes-2.md#connectorprofileproperties) | no |  | The connector-specific properties of the profile configuration. |
| `createdAt` | timestamp | no |  | Specifies when the connector profile was created. |
| `lastUpdatedAt` | timestamp | no |  | Specifies when the connector profile was last updated. |
| `privateConnectionProvisioningState` | [PrivateConnectionProvisioningState](shapes-1.md#privateconnectionprovisioningstate) | no |  | Specifies the private connection provisioning state. |

### ConnectorProfileConfig

- Kind: structure
- Defines the connector-specific configuration and credentials for the connector profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorProfileProperties` | [ConnectorProfileProperties](shapes-2.md#connectorprofileproperties) | yes |  | The connector-specific properties of the profile configuration. |
| `connectorProfileCredentials` | [ConnectorProfileCredentials](shapes-2.md#connectorprofilecredentials) | no |  | The connector-specific credentials required by each connector. |

### ConnectorProfileCredentials

- Kind: structure
- The connector-specific credentials required by a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amplitude` | [AmplitudeConnectorProfileCredentials](shapes-1.md#amplitudeconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Amplitude. |
| `Datadog` | [DatadogConnectorProfileCredentials](shapes-1.md#datadogconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Datadog. |
| `Dynatrace` | [DynatraceConnectorProfileCredentials](shapes-1.md#dynatraceconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Dynatrace. |
| `GoogleAnalytics` | [GoogleAnalyticsConnectorProfileCredentials](shapes-1.md#googleanalyticsconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Google Analytics. |
| `Honeycode` | [HoneycodeConnectorProfileCredentials](shapes-1.md#honeycodeconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Amazon Honeycode. |
| `InforNexus` | [InforNexusConnectorProfileCredentials](shapes-1.md#infornexusconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Infor Nexus. |
| `Marketo` | [MarketoConnectorProfileCredentials](shapes-1.md#marketoconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Marketo. |
| `Redshift` | [RedshiftConnectorProfileCredentials](shapes-1.md#redshiftconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Amazon Redshift. |
| `Salesforce` | [SalesforceConnectorProfileCredentials](shapes-2.md#salesforceconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Salesforce. |
| `ServiceNow` | [ServiceNowConnectorProfileCredentials](shapes-2.md#servicenowconnectorprofilecredentials) | no |  | The connector-specific credentials required when using ServiceNow. |
| `Singular` | [SingularConnectorProfileCredentials](shapes-2.md#singularconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Singular. |
| `Slack` | [SlackConnectorProfileCredentials](shapes-2.md#slackconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Slack. |
| `Snowflake` | [SnowflakeConnectorProfileCredentials](shapes-2.md#snowflakeconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Snowflake. |
| `Trendmicro` | [TrendmicroConnectorProfileCredentials](shapes-2.md#trendmicroconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Trend Micro. |
| `Veeva` | [VeevaConnectorProfileCredentials](shapes-2.md#veevaconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Veeva. |
| `Zendesk` | [ZendeskConnectorProfileCredentials](shapes-2.md#zendeskconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Zendesk. |
| `SAPOData` | [SAPODataConnectorProfileCredentials](shapes-1.md#sapodataconnectorprofilecredentials) | no |  |  |
| `CustomConnector` | [CustomConnectorProfileCredentials](shapes-1.md#customconnectorprofilecredentials) | no |  |  |
| `Pardot` | [PardotConnectorProfileCredentials](shapes-1.md#pardotconnectorprofilecredentials) | no |  | The connector-specific credentials required when using Salesforce Pardot. |

### ConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required by each connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amplitude` | [AmplitudeConnectorProfileProperties](shapes-1.md#amplitudeconnectorprofileproperties) | no |  | The connector-specific properties required by Amplitude. |
| `Datadog` | [DatadogConnectorProfileProperties](shapes-1.md#datadogconnectorprofileproperties) | no |  | The connector-specific properties required by Datadog. |
| `Dynatrace` | [DynatraceConnectorProfileProperties](shapes-1.md#dynatraceconnectorprofileproperties) | no |  | The connector-specific properties required by Dynatrace. |
| `GoogleAnalytics` | [GoogleAnalyticsConnectorProfileProperties](shapes-1.md#googleanalyticsconnectorprofileproperties) | no |  | The connector-specific properties required Google Analytics. |
| `Honeycode` | [HoneycodeConnectorProfileProperties](shapes-1.md#honeycodeconnectorprofileproperties) | no |  | The connector-specific properties required by Amazon Honeycode. |
| `InforNexus` | [InforNexusConnectorProfileProperties](shapes-1.md#infornexusconnectorprofileproperties) | no |  | The connector-specific properties required by Infor Nexus. |
| `Marketo` | [MarketoConnectorProfileProperties](shapes-1.md#marketoconnectorprofileproperties) | no |  | The connector-specific properties required by Marketo. |
| `Redshift` | [RedshiftConnectorProfileProperties](shapes-1.md#redshiftconnectorprofileproperties) | no |  | The connector-specific properties required by Amazon Redshift. |
| `Salesforce` | [SalesforceConnectorProfileProperties](shapes-2.md#salesforceconnectorprofileproperties) | no |  | The connector-specific properties required by Salesforce. |
| `ServiceNow` | [ServiceNowConnectorProfileProperties](shapes-2.md#servicenowconnectorprofileproperties) | no |  | The connector-specific properties required by serviceNow. |
| `Singular` | [SingularConnectorProfileProperties](shapes-2.md#singularconnectorprofileproperties) | no |  | The connector-specific properties required by Singular. |
| `Slack` | [SlackConnectorProfileProperties](shapes-2.md#slackconnectorprofileproperties) | no |  | The connector-specific properties required by Slack. |
| `Snowflake` | [SnowflakeConnectorProfileProperties](shapes-2.md#snowflakeconnectorprofileproperties) | no |  | The connector-specific properties required by Snowflake. |
| `Trendmicro` | [TrendmicroConnectorProfileProperties](shapes-2.md#trendmicroconnectorprofileproperties) | no |  | The connector-specific properties required by Trend Micro. |
| `Veeva` | [VeevaConnectorProfileProperties](shapes-2.md#veevaconnectorprofileproperties) | no |  | The connector-specific properties required by Veeva. |
| `Zendesk` | [ZendeskConnectorProfileProperties](shapes-2.md#zendeskconnectorprofileproperties) | no |  | The connector-specific properties required by Zendesk. |
| `SAPOData` | [SAPODataConnectorProfileProperties](shapes-1.md#sapodataconnectorprofileproperties) | no |  |  |
| `CustomConnector` | [CustomConnectorProfileProperties](shapes-1.md#customconnectorprofileproperties) | no |  | The properties required by the custom connector. |
| `Pardot` | [PardotConnectorProfileProperties](shapes-1.md#pardotconnectorprofileproperties) | no |  | The connector-specific properties required by Salesforce Pardot. |

### CustomConnectorDestinationProperties

- Kind: structure
- The properties that are applied when the custom connector is being used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityName` | string | yes | length 0..1024; pattern `^\S+$` | The entity specified in the custom connector as a destination in the flow. |
| `errorHandlingConfig` | [ErrorHandlingConfig](shapes-1.md#errorhandlingconfig) | no |  | The settings that determine how Amazon AppFlow handles an error when placing data in the custom connector as destination. |
| `writeOperationType` | [WriteOperationType](shapes-2.md#writeoperationtype) | no |  | Specifies the type of write operation to be performed in the custom connector when it's used as destination. |
| `idFieldNames` | list<string> | no | length 0.. | The name of the field that Amazon AppFlow uses as an ID when performing a write operation such as update, delete, or upsert. |
| `customProperties` | map<string, string> | no | length 0..50 | The custom properties that are specific to the connector when it's used as a destination in the flow. |

### DestinationConnectorProperties

- Kind: structure
- This stores the information that is required to query a particular connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Redshift` | [RedshiftDestinationProperties](shapes-1.md#redshiftdestinationproperties) | no |  | The properties required to query Amazon Redshift. |
| `S3` | [S3DestinationProperties](shapes-1.md#s3destinationproperties) | no |  | The properties required to query Amazon S3. |
| `Salesforce` | [SalesforceDestinationProperties](shapes-2.md#salesforcedestinationproperties) | no |  | The properties required to query Salesforce. |
| `Snowflake` | [SnowflakeDestinationProperties](shapes-2.md#snowflakedestinationproperties) | no |  | The properties required to query Snowflake. |
| `EventBridge` | [EventBridgeDestinationProperties](shapes-1.md#eventbridgedestinationproperties) | no |  | The properties required to query Amazon EventBridge. |
| `LookoutMetrics` | [LookoutMetricsDestinationProperties](shapes-1.md#lookoutmetricsdestinationproperties) | no |  | The properties required to query Amazon Lookout for Metrics. |
| `Upsolver` | [UpsolverDestinationProperties](shapes-2.md#upsolverdestinationproperties) | no |  | The properties required to query Upsolver. |
| `Honeycode` | [HoneycodeDestinationProperties](shapes-1.md#honeycodedestinationproperties) | no |  | The properties required to query Amazon Honeycode. |
| `CustomerProfiles` | [CustomerProfilesDestinationProperties](shapes-1.md#customerprofilesdestinationproperties) | no |  | The properties required to query Connect Customer Customer Profiles. |
| `Zendesk` | [ZendeskDestinationProperties](shapes-2.md#zendeskdestinationproperties) | no |  | The properties required to query Zendesk. |
| `Marketo` | [MarketoDestinationProperties](shapes-1.md#marketodestinationproperties) | no |  | The properties required to query Marketo. |
| `CustomConnector` | [CustomConnectorDestinationProperties](shapes-2.md#customconnectordestinationproperties) | no |  | The properties that are required to query the custom Connector. |
| `SAPOData` | [SAPODataDestinationProperties](shapes-2.md#sapodatadestinationproperties) | no |  | The properties required to query SAPOData. |

### DestinationFieldProperties

- Kind: structure
- The properties that can be applied to a field when connector is being used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isCreatable` | boolean | no | model default `false` | Specifies if the destination field can be created by the current user. |
| `isNullable` | boolean | no | model default `false` | Specifies if the destination field can have a null value. |
| `isUpsertable` | boolean | no | model default `false` | Specifies if the flow run can either insert new rows in the destination field if they do not already exist, or update them if they do. |
| `isUpdatable` | boolean | no | model default `false` | Specifies whether the field can be updated during an `UPDATE` or `UPSERT` write operation. |
| `isDefaultedOnCreate` | boolean | no | model default `false` | Specifies whether the field can use the default value during a Create operation. |
| `supportedWriteOperations` | list<[WriteOperationType](shapes-2.md#writeoperationtype)> | no |  | A list of supported write operations. For each write operation listed, this field can be used in `idFieldNames` when that write operation is present as a destination option. |

### DestinationFlowConfig

- Kind: structure
- Contains information about the configuration of destination connectors present in the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | yes |  | The type of connector, such as Salesforce, Amplitude, and so on. |
| `apiVersion` | string | no | length 0..256; pattern `^\S+$` | The API version that the destination connector uses. |
| `connectorProfileName` | string | no | length 0..256; pattern `^[\w/!@#+=.-]+$` | The name of the connector profile. This name must be unique for each connector profile in the Amazon Web Services account. |
| `destinationConnectorProperties` | [DestinationConnectorProperties](shapes-2.md#destinationconnectorproperties) | yes |  | This stores the information that is required to query a particular connector. |

### FlowDefinition

- Kind: structure
- The properties of the flow, such as its source, destination, trigger type, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `flowArn` | string | no | length 0..512; pattern `^arn:aws:appflow:.*:[0-9]+:` | The flow's Amazon Resource Name (ARN). |
| `description` | string | no | length 0..2048; pattern `^[\w!@#\-.?,\s]*$` | A user-entered description of the flow. |
| `flowName` | string | no | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The specified name of the flow. Spaces are not allowed. Use underscores (\_) or hyphens (-) only. |
| `flowStatus` | [FlowStatus](shapes-1.md#flowstatus) | no |  | Indicates the current status of the flow. |
| `sourceConnectorType` | [ConnectorType](shapes-1.md#connectortype) | no |  | Specifies the source connector type, such as Salesforce, Amazon S3, Amplitude, and so on. |
| `sourceConnectorLabel` | string | no | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The label of the source connector in the flow. |
| `destinationConnectorType` | [ConnectorType](shapes-1.md#connectortype) | no |  | Specifies the destination connector type, such as Salesforce, Amazon S3, Amplitude, and so on. |
| `destinationConnectorLabel` | string | no | length 0..256; pattern `^[a-zA-Z0-9][\w!@#.-]+$` | The label of the destination connector in the flow. |
| `triggerType` | [TriggerType](shapes-2.md#triggertype) | no |  | Specifies the type of flow trigger. This can be `OnDemand`, `Scheduled`, or `Event`. |
| `createdAt` | timestamp | no |  | Specifies when the flow was created. |
| `lastUpdatedAt` | timestamp | no |  | Specifies when the flow was last updated. |
| `createdBy` | string | no | length 0..256; pattern `^\S+$` | The ARN of the user who created the flow. |
| `lastUpdatedBy` | string | no | length 0..256; pattern `^\S+$` | Specifies the account user name that most recently updated the flow. |
| `tags` | map<string, string> | no | length 0..50 | The tags used to organize, track, or control access for your flow. |
| `lastRunExecutionDetails` | [ExecutionDetails](shapes-1.md#executiondetails) | no |  | Describes the details of the most recent flow run. |

### SAPODataDestinationProperties

- Kind: structure
- The properties that are applied when using SAPOData as a flow destination

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `objectPath` | string | yes | length 0..512; pattern `^\S+$` | The object path specified in the SAPOData flow destination. |
| `successResponseHandlingConfig` | [SuccessResponseHandlingConfig](shapes-2.md#successresponsehandlingconfig) | no |  | Determines how Amazon AppFlow handles the success response that it gets from the connector after placing data.<br>For example, this setting would determine where to write the response from a destination connector upon a successful insert operation. |
| `idFieldNames` | list<string> | no | length 0.. |  |
| `errorHandlingConfig` | [ErrorHandlingConfig](shapes-1.md#errorhandlingconfig) | no |  |  |
| `writeOperationType` | [WriteOperationType](shapes-2.md#writeoperationtype) | no |  |  |

### SAPODataSourceProperties

- Kind: structure
- The properties that are applied when using SAPOData as a flow source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `objectPath` | string | no | length 0..512; pattern `^\S+$` | The object path specified in the SAPOData flow source. |
| `parallelismConfig` | [SAPODataParallelismConfig](shapes-1.md#sapodataparallelismconfig) | no |  | Sets the number of concurrent processes that transfers OData records from your SAP instance. |
| `paginationConfig` | [SAPODataPaginationConfig](shapes-1.md#sapodatapaginationconfig) | no |  | Sets the page size for each concurrent process that transfers OData records from your SAP instance. |

### SalesforceConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `LESS_THAN` |  |
| `CONTAINS` |  |
| `GREATER_THAN` |  |
| `BETWEEN` |  |
| `LESS_THAN_OR_EQUAL_TO` |  |
| `GREATER_THAN_OR_EQUAL_TO` |  |
| `EQUAL_TO` |  |
| `NOT_EQUAL_TO` |  |
| `ADDITION` |  |
| `MULTIPLICATION` |  |
| `DIVISION` |  |
| `SUBTRACTION` |  |
| `MASK_ALL` |  |
| `MASK_FIRST_N` |  |
| `MASK_LAST_N` |  |
| `VALIDATE_NON_NULL` |  |
| `VALIDATE_NON_ZERO` |  |
| `VALIDATE_NON_NEGATIVE` |  |
| `VALIDATE_NUMERIC` |  |
| `NO_OP` |  |

### SalesforceConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using Salesforce.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | string | no | length 0..4096; pattern `^\S+$`; sensitive | The credentials used to access protected Salesforce resources. |
| `refreshToken` | string | no | length 0..4096; pattern `^\S+$` | The credentials used to acquire new access tokens. |
| `oAuthRequest` | [ConnectorOAuthRequest](shapes-1.md#connectoroauthrequest) | no |  | The OAuth requirement needed to request security tokens from the connector endpoint. |
| `clientCredentialsArn` | string | no | length 20..2048; pattern `^arn:aws:secretsmanager:.*:[0-9]+:`; sensitive | The secret manager ARN, which contains the client ID and client secret of the connected app. |
| `oAuth2GrantType` | [OAuth2GrantType](shapes-1.md#oauth2granttype) | no |  | Specifies the OAuth 2.0 grant type that Amazon AppFlow uses when it requests an access token from Salesforce. Amazon AppFlow requires an access token each time it attempts to access your Salesforce records.<br>You can specify one of the following values:<br>AUTHORIZATION_CODE<br>Amazon AppFlow passes an authorization code when it requests the access token from Salesforce. Amazon AppFlow receives the authorization code from Salesforce after you log in to your Salesforce account and authorize Amazon AppFlow to access your records.<br>JWT_BEARER<br>Amazon AppFlow passes a JSON web token (JWT) when it requests the access token from Salesforce. You provide the JWT to Amazon AppFlow when you define the connection to your Salesforce account. When you use this grant type, you don't need to log in to your Salesforce account to authorize Amazon AppFlow to access your records.<br>Note:<br>The CLIENT_CREDENTIALS value is not supported for Salesforce. |
| `jwtToken` | string | no | length 0..8000; pattern `^([a-zA-Z0-9_=]+)\.([a-zA-Z0-9_=]+)\.([a-zA-Z0-9_\-\+\/=]*)$`; sensitive | A JSON web token (JWT) that authorizes Amazon AppFlow to access your Salesforce records. |

### SalesforceConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using Salesforce.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | no | length 0..256; pattern `^\S+$` | The location of the Salesforce resource. |
| `isSandboxEnvironment` | boolean | no | model default `false` | Indicates whether the connector profile applies to a sandbox or production environment. |
| `usePrivateLinkForMetadataAndAuthorization` | boolean | no | model default `false` | If the connection mode for the connector profile is private, this parameter sets whether Amazon AppFlow uses the private network to send metadata and authorization calls to Salesforce. Amazon AppFlow sends private calls through Amazon Web Services PrivateLink. These calls travel through Amazon Web Services infrastructure without being exposed to the public internet.<br>Set either of the following values:<br>true<br>Amazon AppFlow sends all calls to Salesforce over the private network.<br>These private calls are:<br>- Calls to get metadata about your Salesforce records. This metadata describes your Salesforce objects and their fields.<br>- Calls to get or refresh access tokens that allow Amazon AppFlow to access your Salesforce records.<br>- Calls to transfer your Salesforce records as part of a flow run.<br>false<br>The default value. Amazon AppFlow sends some calls to Salesforce privately and other calls over the public internet.<br>The public calls are:<br>- Calls to get metadata about your Salesforce records.<br>- Calls to get or refresh access tokens.<br>The private calls are:<br>- Calls to transfer your Salesforce records as part of a flow run. |

### SalesforceDataTransferApi

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `BULKV2` |  |
| `REST_SYNC` |  |

### SalesforceDestinationProperties

- Kind: structure
- The properties that are applied when Salesforce is being used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Salesforce flow destination. |
| `idFieldNames` | list<string> | no | length 0.. | The name of the field that Amazon AppFlow uses as an ID when performing a write operation such as update or delete. |
| `errorHandlingConfig` | [ErrorHandlingConfig](shapes-1.md#errorhandlingconfig) | no |  | The settings that determine how Amazon AppFlow handles an error when placing data in the Salesforce destination. For example, this setting would determine if the flow should fail after one insertion error, or continue and attempt to insert every record regardless of the initial failure. `ErrorHandlingConfig` is a part of the destination connector details. |
| `writeOperationType` | [WriteOperationType](shapes-2.md#writeoperationtype) | no |  | This specifies the type of write operation to be performed in Salesforce. When the value is `UPSERT`, then `idFieldNames` is required. |
| `dataTransferApi` | [SalesforceDataTransferApi](shapes-2.md#salesforcedatatransferapi) | no |  | Specifies which Salesforce API is used by Amazon AppFlow when your flow transfers data to Salesforce.<br>AUTOMATIC<br>The default. Amazon AppFlow selects which API to use based on the number of records that your flow transfers to Salesforce. If your flow transfers fewer than 1,000 records, Amazon AppFlow uses Salesforce REST API. If your flow transfers 1,000 records or more, Amazon AppFlow uses Salesforce Bulk API 2.0.<br>Each of these Salesforce APIs structures data differently. If Amazon AppFlow selects the API automatically, be aware that, for recurring flows, the data output might vary from one flow run to the next. For example, if a flow runs daily, it might use REST API on one day to transfer 900 records, and it might use Bulk API 2.0 on the next day to transfer 1,100 records. For each of these flow runs, the respective Salesforce API formats the data differently. Some of the differences include how dates are formatted and null values are represented. Also, Bulk API 2.0 doesn't transfer Salesforce compound fields.<br>By choosing this option, you optimize flow performance for both small and large data transfers, but the tradeoff is inconsistent formatting in the output.<br>BULKV2<br>Amazon AppFlow uses only Salesforce Bulk API 2.0. This API runs asynchronous data transfers, and it's optimal for large sets of data. By choosing this option, you ensure that your flow writes consistent output, but you optimize performance only for large data transfers.<br>Note that Bulk API 2.0 does not transfer Salesforce compound fields.<br>REST_SYNC<br>Amazon AppFlow uses only Salesforce REST API. By choosing this option, you ensure that your flow writes consistent output, but you decrease performance for large data transfers that are better suited for Bulk API 2.0. In some cases, if your flow attempts to transfer a vary large set of data, it might fail with a timed out error. |

### SalesforceMetadata

- Kind: structure
- The connector metadata specific to Salesforce.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuthScopes` | list<string> | no |  | The desired authorization scope for the Salesforce account. |
| `dataTransferApis` | list<[SalesforceDataTransferApi](shapes-2.md#salesforcedatatransferapi)> | no |  | The Salesforce APIs that you can have Amazon AppFlow use when your flows transfers data to or from Salesforce. |
| `oauth2GrantTypesSupported` | list<[OAuth2GrantType](shapes-1.md#oauth2granttype)> | no |  | The OAuth 2.0 grant types that Amazon AppFlow can use when it requests an access token from Salesforce. Amazon AppFlow requires an access token each time it attempts to access your Salesforce records.<br>AUTHORIZATION_CODE<br>Amazon AppFlow passes an authorization code when it requests the access token from Salesforce. Amazon AppFlow receives the authorization code from Salesforce after you log in to your Salesforce account and authorize Amazon AppFlow to access your records.<br>JWT_BEARER<br>Amazon AppFlow passes a JSON web token (JWT) when it requests the access token from Salesforce. You provide the JWT to Amazon AppFlow when you define the connection to your Salesforce account. When you use this grant type, you don't need to log in to your Salesforce account to authorize Amazon AppFlow to access your records.<br>Note:<br>The CLIENT_CREDENTIALS value is not supported for Salesforce. |

### SalesforceSourceProperties

- Kind: structure
- The properties that are applied when Salesforce is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Salesforce flow source. |
| `enableDynamicFieldUpdate` | boolean | no | model default `false` | The flag that enables dynamic fetching of new (recently added) fields in the Salesforce objects while running a flow. |
| `includeDeletedRecords` | boolean | no | model default `false` | Indicates whether Amazon AppFlow includes deleted files in the flow run. |
| `dataTransferApi` | [SalesforceDataTransferApi](shapes-2.md#salesforcedatatransferapi) | no |  | Specifies which Salesforce API is used by Amazon AppFlow when your flow transfers data from Salesforce.<br>AUTOMATIC<br>The default. Amazon AppFlow selects which API to use based on the number of records that your flow transfers from Salesforce. If your flow transfers fewer than 1,000,000 records, Amazon AppFlow uses Salesforce REST API. If your flow transfers 1,000,000 records or more, Amazon AppFlow uses Salesforce Bulk API 2.0.<br>Each of these Salesforce APIs structures data differently. If Amazon AppFlow selects the API automatically, be aware that, for recurring flows, the data output might vary from one flow run to the next. For example, if a flow runs daily, it might use REST API on one day to transfer 900,000 records, and it might use Bulk API 2.0 on the next day to transfer 1,100,000 records. For each of these flow runs, the respective Salesforce API formats the data differently. Some of the differences include how dates are formatted and null values are represented. Also, Bulk API 2.0 doesn't transfer Salesforce compound fields.<br>By choosing this option, you optimize flow performance for both small and large data transfers, but the tradeoff is inconsistent formatting in the output.<br>BULKV2<br>Amazon AppFlow uses only Salesforce Bulk API 2.0. This API runs asynchronous data transfers, and it's optimal for large sets of data. By choosing this option, you ensure that your flow writes consistent output, but you optimize performance only for large data transfers.<br>Note that Bulk API 2.0 does not transfer Salesforce compound fields.<br>REST_SYNC<br>Amazon AppFlow uses only Salesforce REST API. By choosing this option, you ensure that your flow writes consistent output, but you decrease performance for large data transfers that are better suited for Bulk API 2.0. In some cases, if your flow attempts to transfer a vary large set of data, it might fail wituh a timed out error. |

### ScheduleFrequencyType

- Kind: enum

| Value | Description |
|---|---|
| `BYMINUTE` |  |
| `HOURLY` |  |
| `DAILY` |  |
| `WEEKLY` |  |
| `MONTHLY` |  |
| `ONCE` |  |

### ScheduledTriggerProperties

- Kind: structure
- Specifies the configuration details of a schedule-triggered flow as defined by the user. Currently, these settings only apply to the `Scheduled` trigger type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduleExpression` | string | yes | length 0..256; pattern `.*` | The scheduling expression that determines the rate at which the schedule will run, for example `rate(5minutes)`. |
| `dataPullMode` | [DataPullMode](shapes-1.md#datapullmode) | no |  | Specifies whether a scheduled flow has an incremental data transfer or a complete data transfer for each flow run. |
| `scheduleStartTime` | timestamp | no |  | The time at which the scheduled flow starts. The time is formatted as a timestamp that follows the ISO 8601 standard, such as `2022-04-26T13:00:00-07:00`. |
| `scheduleEndTime` | timestamp | no |  | The time at which the scheduled flow ends. The time is formatted as a timestamp that follows the ISO 8601 standard, such as `2022-04-27T13:00:00-07:00`. |
| `timezone` | string | no | length 0..256; pattern `.*` | Specifies the time zone used when referring to the dates and times of a scheduled flow, such as `America/New_York`. This time zone is only a descriptive label. It doesn't affect how Amazon AppFlow interprets the timestamps that you specify to schedule the flow.<br>If you want to schedule a flow by using times in a particular time zone, indicate the time zone as a UTC offset in your timestamps. For example, the UTC offsets for the `America/New_York` timezone are `-04:00` EDT and `-05:00 EST`. |
| `scheduleOffset` | long | no | range 0..36000 | Specifies the optional offset that is added to the time interval for a schedule-triggered flow. |
| `firstExecutionFrom` | timestamp | no |  | Specifies the date range for the records to import from the connector in the first flow run. |
| `flowErrorDeactivationThreshold` | integer | no | range 1..100 | Defines how many times a scheduled flow fails consecutively before Amazon AppFlow deactivates it. |

### ServiceNowConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `CONTAINS` |  |
| `LESS_THAN` |  |
| `GREATER_THAN` |  |
| `BETWEEN` |  |
| `LESS_THAN_OR_EQUAL_TO` |  |
| `GREATER_THAN_OR_EQUAL_TO` |  |
| `EQUAL_TO` |  |
| `NOT_EQUAL_TO` |  |
| `ADDITION` |  |
| `MULTIPLICATION` |  |
| `DIVISION` |  |
| `SUBTRACTION` |  |
| `MASK_ALL` |  |
| `MASK_FIRST_N` |  |
| `MASK_LAST_N` |  |
| `VALIDATE_NON_NULL` |  |
| `VALIDATE_NON_ZERO` |  |
| `VALIDATE_NON_NEGATIVE` |  |
| `VALIDATE_NUMERIC` |  |
| `NO_OP` |  |

### ServiceNowConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using ServiceNow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `username` | string | no | length 0..512; pattern `^\S+$` | The name of the user. |
| `password` | string | no | length 0..512; pattern `.*`; sensitive | The password that corresponds to the user name. |
| `oAuth2Credentials` | [OAuth2Credentials](shapes-1.md#oauth2credentials) | no |  | The OAuth 2.0 credentials required to authenticate the user. |

### ServiceNowConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using ServiceNow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 0..256; pattern `^\S+$` | The location of the ServiceNow resource. |

### ServiceNowMetadata

- Kind: structure
- The connector metadata specific to ServiceNow.

(no members)

### ServiceNowSourceProperties

- Kind: structure
- The properties that are applied when ServiceNow is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the ServiceNow flow source. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service quota (such as the number of flows) to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` |  |

### SingularConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `EQUAL_TO` |  |
| `ADDITION` |  |
| `MULTIPLICATION` |  |
| `DIVISION` |  |
| `SUBTRACTION` |  |
| `MASK_ALL` |  |
| `MASK_FIRST_N` |  |
| `MASK_LAST_N` |  |
| `VALIDATE_NON_NULL` |  |
| `VALIDATE_NON_ZERO` |  |
| `VALIDATE_NON_NEGATIVE` |  |
| `VALIDATE_NUMERIC` |  |
| `NO_OP` |  |

### SingularConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using Singular.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | string | yes | length 0..256; pattern `^\S+$`; sensitive | A unique alphanumeric identifier used to authenticate a user, developer, or calling program to your API. |

### SingularConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using Singular.

(no members)

### SingularMetadata

- Kind: structure
- The connector metadata specific to Singular.

(no members)

### SingularSourceProperties

- Kind: structure
- The properties that are applied when Singular is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Singular flow source. |

### SlackConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `LESS_THAN` |  |
| `GREATER_THAN` |  |
| `BETWEEN` |  |
| `LESS_THAN_OR_EQUAL_TO` |  |
| `GREATER_THAN_OR_EQUAL_TO` |  |
| `EQUAL_TO` |  |
| `ADDITION` |  |
| `MULTIPLICATION` |  |
| `DIVISION` |  |
| `SUBTRACTION` |  |
| `MASK_ALL` |  |
| `MASK_FIRST_N` |  |
| `MASK_LAST_N` |  |
| `VALIDATE_NON_NULL` |  |
| `VALIDATE_NON_ZERO` |  |
| `VALIDATE_NON_NEGATIVE` |  |
| `VALIDATE_NUMERIC` |  |
| `NO_OP` |  |

### SlackConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using Slack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 0..512; pattern `^\S+$` | The identifier for the client. |
| `clientSecret` | string | yes | length 0..512; pattern `^\S+$`; sensitive | The client secret used by the OAuth client to authenticate to the authorization server. |
| `accessToken` | string | no | length 0..4096; pattern `^\S+$`; sensitive | The credentials used to access protected Slack resources. |
| `oAuthRequest` | [ConnectorOAuthRequest](shapes-1.md#connectoroauthrequest) | no |  | The OAuth requirement needed to request security tokens from the connector endpoint. |

### SlackConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using Slack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 0..256; pattern `^\S+$` | The location of the Slack resource. |

### SlackMetadata

- Kind: structure
- The connector metadata specific to Slack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuthScopes` | list<string> | no |  | The desired authorization scope for the Slack account. |

### SlackSourceProperties

- Kind: structure
- The properties that are applied when Slack is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Slack flow source. |

### SnowflakeConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using Snowflake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `username` | string | yes | length 0..512; pattern `^\S+$` | The name of the user. |
| `password` | string | no | length 0..512; pattern `.*`; sensitive | The password that corresponds to the user name. |
| `privateKey` | string | no | length 1..8192; pattern `.*`; sensitive | The RSA private key used for key pair authentication with Snowflake. Provide this instead of a password when your Snowflake account uses key pair authentication. |

### SnowflakeConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using Snowflake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `warehouse` | string | yes | length 0..512; pattern `^[\s\w/!@#+=.-]*$` | The name of the Snowflake warehouse. |
| `stage` | string | yes | length 0..512; pattern `^\S+$` | The name of the Amazon S3 stage that was created while setting up an Amazon S3 stage in the Snowflake account. This is written in the following format: \< Database>\< Schema>\<Stage Name>. |
| `bucketName` | string | yes | length 3..63; pattern `^\S+$` | The name of the Amazon S3 bucket associated with Snowflake. |
| `bucketPrefix` | string | no | length 0..512; pattern `.*` | The bucket path that refers to the Amazon S3 bucket associated with Snowflake. |
| `privateLinkServiceName` | string | no | length 0..512; pattern `^$\|com.amazonaws.vpce.[\w/!:@#.\-]+$` | The Snowflake Private Link service name to be used for private data transfers. |
| `accountName` | string | no | length 0..512; pattern `^\S+$` | The name of the account. |
| `region` | string | no | length 0..64; pattern `^\S+$` | The Amazon Web Services Region of the Snowflake account. |

### SnowflakeDestinationProperties

- Kind: structure
- The properties that are applied when Snowflake is being used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Snowflake flow destination. |
| `intermediateBucketName` | string | yes | length 3..63; pattern `^\S+$` | The intermediate bucket that Amazon AppFlow uses when moving data into Snowflake. |
| `bucketPrefix` | string | no | length 0..512; pattern `.*` | The object key for the destination bucket in which Amazon AppFlow places the files. |
| `errorHandlingConfig` | [ErrorHandlingConfig](shapes-1.md#errorhandlingconfig) | no |  | The settings that determine how Amazon AppFlow handles an error when placing data in the Snowflake destination. For example, this setting would determine if the flow should fail after one insertion error, or continue and attempt to insert every record regardless of the initial failure. `ErrorHandlingConfig` is a part of the destination connector details. |

### SnowflakeMetadata

- Kind: structure
- The connector metadata specific to Snowflake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `supportedRegions` | list<string> | no |  | Specifies the supported Amazon Web Services Regions when using Snowflake. |

### SourceConnectorProperties

- Kind: structure
- Specifies the information that is required to query a particular connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amplitude` | [AmplitudeSourceProperties](shapes-1.md#amplitudesourceproperties) | no |  | Specifies the information that is required for querying Amplitude. |
| `Datadog` | [DatadogSourceProperties](shapes-1.md#datadogsourceproperties) | no |  | Specifies the information that is required for querying Datadog. |
| `Dynatrace` | [DynatraceSourceProperties](shapes-1.md#dynatracesourceproperties) | no |  | Specifies the information that is required for querying Dynatrace. |
| `GoogleAnalytics` | [GoogleAnalyticsSourceProperties](shapes-1.md#googleanalyticssourceproperties) | no |  | Specifies the information that is required for querying Google Analytics. |
| `InforNexus` | [InforNexusSourceProperties](shapes-1.md#infornexussourceproperties) | no |  | Specifies the information that is required for querying Infor Nexus. |
| `Marketo` | [MarketoSourceProperties](shapes-1.md#marketosourceproperties) | no |  | Specifies the information that is required for querying Marketo. |
| `S3` | [S3SourceProperties](shapes-1.md#s3sourceproperties) | no |  | Specifies the information that is required for querying Amazon S3. |
| `Salesforce` | [SalesforceSourceProperties](shapes-2.md#salesforcesourceproperties) | no |  | Specifies the information that is required for querying Salesforce. |
| `ServiceNow` | [ServiceNowSourceProperties](shapes-2.md#servicenowsourceproperties) | no |  | Specifies the information that is required for querying ServiceNow. |
| `Singular` | [SingularSourceProperties](shapes-2.md#singularsourceproperties) | no |  | Specifies the information that is required for querying Singular. |
| `Slack` | [SlackSourceProperties](shapes-2.md#slacksourceproperties) | no |  | Specifies the information that is required for querying Slack. |
| `Trendmicro` | [TrendmicroSourceProperties](shapes-2.md#trendmicrosourceproperties) | no |  | Specifies the information that is required for querying Trend Micro. |
| `Veeva` | [VeevaSourceProperties](shapes-2.md#veevasourceproperties) | no |  | Specifies the information that is required for querying Veeva. |
| `Zendesk` | [ZendeskSourceProperties](shapes-2.md#zendesksourceproperties) | no |  | Specifies the information that is required for querying Zendesk. |
| `SAPOData` | [SAPODataSourceProperties](shapes-2.md#sapodatasourceproperties) | no |  |  |
| `CustomConnector` | [CustomConnectorSourceProperties](shapes-1.md#customconnectorsourceproperties) | no |  |  |
| `Pardot` | [PardotSourceProperties](shapes-1.md#pardotsourceproperties) | no |  | Specifies the information that is required for querying Salesforce Pardot. |

### SourceFieldProperties

- Kind: structure
- The properties that can be applied to a field when the connector is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isRetrievable` | boolean | no | model default `false` | Indicates whether the field can be returned in a search result. |
| `isQueryable` | boolean | no | model default `false` | Indicates if the field can be queried. |
| `isTimestampFieldForIncrementalQueries` | boolean | no | model default `false` | Indicates if this timestamp field can be used for incremental queries. |

### SourceFlowConfig

- Kind: structure
- Contains information about the configuration of the source connector used in the flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorType` | [ConnectorType](shapes-1.md#connectortype) | yes |  | The type of connector, such as Salesforce, Amplitude, and so on. |
| `apiVersion` | string | no | length 0..256; pattern `^\S+$` | The API version of the connector when it's used as a source in the flow. |
| `connectorProfileName` | string | no | length 0..256; pattern `^[\w/!@#+=.-]+$` | The name of the connector profile. This name must be unique for each connector profile in the Amazon Web Services account. |
| `sourceConnectorProperties` | [SourceConnectorProperties](shapes-2.md#sourceconnectorproperties) | yes |  | Specifies the information that is required to query a particular source connector. |
| `incrementalPullConfig` | [IncrementalPullConfig](shapes-1.md#incrementalpullconfig) | no |  | Defines the configuration for a scheduled incremental data pull. If a valid configuration is provided, the fields specified in the configuration are used when querying for the incremental data pull. |

### SuccessResponseHandlingConfig

- Kind: structure
- Determines how Amazon AppFlow handles the success response that it gets from the connector after placing data.<br>For example, this setting would determine where to write the response from the destination connector upon a successful insert operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketPrefix` | string | no | length 0..512; pattern `.*` | The Amazon S3 bucket prefix. |
| `bucketName` | string | no | length 3..63; pattern `^\S+$` | The name of the Amazon S3 bucket. |

### SupportedDataTransferType

- Kind: enum

| Value | Description |
|---|---|
| `RECORD` |  |
| `FILE` |  |

### SupportedFieldTypeDetails

- Kind: structure
- Contains details regarding all the supported `FieldTypes` and their corresponding `filterOperators` and `supportedValues`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `v1` | [FieldTypeDetails](shapes-1.md#fieldtypedetails) | yes |  | The initial supported version for `fieldType`. If this is later changed to a different version, v2 will be introduced. |

### Task

- Kind: structure
- A class for modeling different type of tasks. Task implementation varies based on the `TaskType`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceFields` | list<string> | yes |  | The source fields to which a particular task is applied. |
| `connectorOperator` | [ConnectorOperator](shapes-2.md#connectoroperator) | no |  | The operation to be performed on the provided source fields. |
| `destinationField` | string | no | length 0..256; pattern `.*` | A field in a destination connector, or a field value against which Amazon AppFlow validates a source field. |
| `taskType` | [TaskType](shapes-2.md#tasktype) | yes |  | Specifies the particular task implementation that Amazon AppFlow performs. |
| `taskProperties` | map<[OperatorPropertiesKeys](shapes-1.md#operatorpropertieskeys), string> | no |  | A map used to store task-related information. The execution service looks for particular information based on the `TaskType`. |

### TaskType

- Kind: enum

| Value | Description |
|---|---|
| `Arithmetic` |  |
| `Filter` |  |
| `Map` |  |
| `Map_all` |  |
| `Mask` |  |
| `Merge` |  |
| `Passthrough` |  |
| `Truncate` |  |
| `Validate` |  |
| `Partition` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- API calls have exceeded the maximum allowed API request rate per account and per Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` |  |

### TrendmicroConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `EQUAL_TO` |  |
| `ADDITION` |  |
| `MULTIPLICATION` |  |
| `DIVISION` |  |
| `SUBTRACTION` |  |
| `MASK_ALL` |  |
| `MASK_FIRST_N` |  |
| `MASK_LAST_N` |  |
| `VALIDATE_NON_NULL` |  |
| `VALIDATE_NON_ZERO` |  |
| `VALIDATE_NON_NEGATIVE` |  |
| `VALIDATE_NUMERIC` |  |
| `NO_OP` |  |

### TrendmicroConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using Trend Micro.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiSecretKey` | string | yes | length 0..256; pattern `^\S+$`; sensitive | The Secret Access Key portion of the credentials. |

### TrendmicroConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using Trend Micro.

(no members)

### TrendmicroMetadata

- Kind: structure
- The connector metadata specific to Trend Micro.

(no members)

### TrendmicroSourceProperties

- Kind: structure
- The properties that are applied when using Trend Micro as a flow source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Trend Micro flow source. |

### TriggerConfig

- Kind: structure
- The trigger settings that determine how and when Amazon AppFlow runs the specified flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerType` | [TriggerType](shapes-2.md#triggertype) | yes |  | Specifies the type of flow trigger. This can be `OnDemand`, `Scheduled`, or `Event`. |
| `triggerProperties` | [TriggerProperties](shapes-2.md#triggerproperties) | no |  | Specifies the configuration details of a schedule-triggered flow as defined by the user. Currently, these settings only apply to the `Scheduled` trigger type. |

### TriggerProperties

- Kind: structure
- Specifies the configuration details that control the trigger for a flow. Currently, these settings only apply to the `Scheduled` trigger type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scheduled` | [ScheduledTriggerProperties](shapes-2.md#scheduledtriggerproperties) | no |  | Specifies the configuration details of a schedule-triggered flow as defined by the user. |

### TriggerType

- Kind: enum

| Value | Description |
|---|---|
| `Scheduled` |  |
| `Event` |  |
| `OnDemand` |  |

### UnsupportedOperationException

- Kind: structure (error, client, HTTP 400)
- The requested operation is not supported for the current flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` |  |

### UpsolverDestinationProperties

- Kind: structure
- The properties that are applied when Upsolver is used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 16..63; pattern `^(upsolver-appflow)\S*$` | The Upsolver Amazon S3 bucket name in which Amazon AppFlow places the transferred data. |
| `bucketPrefix` | string | no | length 0..512; pattern `.*` | The object key for the destination Upsolver Amazon S3 bucket in which Amazon AppFlow places the files. |
| `s3OutputFormatConfig` | [UpsolverS3OutputFormatConfig](shapes-2.md#upsolvers3outputformatconfig) | yes |  | The configuration that determines how data is formatted when Upsolver is used as the flow destination. |

### UpsolverMetadata

- Kind: structure
- The connector metadata specific to Upsolver.

(no members)

### UpsolverS3OutputFormatConfig

- Kind: structure
- The configuration that determines how Amazon AppFlow formats the flow output data when Upsolver is used as the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileType` | [FileType](shapes-1.md#filetype) | no |  | Indicates the file type that Amazon AppFlow places in the Upsolver Amazon S3 bucket. |
| `prefixConfig` | [PrefixConfig](shapes-1.md#prefixconfig) | yes |  |  |
| `aggregationConfig` | [AggregationConfig](shapes-1.md#aggregationconfig) | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request has invalid or missing parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` |  |

### VeevaConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `LESS_THAN` |  |
| `GREATER_THAN` |  |
| `CONTAINS` |  |
| `BETWEEN` |  |
| `LESS_THAN_OR_EQUAL_TO` |  |
| `GREATER_THAN_OR_EQUAL_TO` |  |
| `EQUAL_TO` |  |
| `NOT_EQUAL_TO` |  |
| `ADDITION` |  |
| `MULTIPLICATION` |  |
| `DIVISION` |  |
| `SUBTRACTION` |  |
| `MASK_ALL` |  |
| `MASK_FIRST_N` |  |
| `MASK_LAST_N` |  |
| `VALIDATE_NON_NULL` |  |
| `VALIDATE_NON_ZERO` |  |
| `VALIDATE_NON_NEGATIVE` |  |
| `VALIDATE_NUMERIC` |  |
| `NO_OP` |  |

### VeevaConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using Veeva.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `username` | string | yes | length 0..512; pattern `^\S+$` | The name of the user. |
| `password` | string | yes | length 0..512; pattern `.*`; sensitive | The password that corresponds to the user name. |

### VeevaConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using Veeva.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 0..256; pattern `^\S+$` | The location of the Veeva resource. |

### VeevaMetadata

- Kind: structure
- The connector metadata specific to Veeva.

(no members)

### VeevaSourceProperties

- Kind: structure
- The properties that are applied when using Veeva as a flow source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Veeva flow source. |
| `documentType` | string | no | length 0..512; pattern `^[\s\w_-]+$` | The document type specified in the Veeva document extract flow. |
| `includeSourceFiles` | boolean | no | model default `false` | Boolean value to include source files in Veeva document extract flow. |
| `includeRenditions` | boolean | no | model default `false` | Boolean value to include file renditions in Veeva document extract flow. |
| `includeAllVersions` | boolean | no | model default `false` | Boolean value to include All Versions of files in Veeva document extract flow. |

### WriteOperationType

- Kind: enum
- The possible write operations in the destination connector. When this value is not provided, this defaults to the `INSERT` operation.

| Value | Description |
|---|---|
| `INSERT` |  |
| `UPSERT` |  |
| `UPDATE` |  |
| `DELETE` |  |

### ZendeskConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `GREATER_THAN` |  |
| `ADDITION` |  |
| `MULTIPLICATION` |  |
| `DIVISION` |  |
| `SUBTRACTION` |  |
| `MASK_ALL` |  |
| `MASK_FIRST_N` |  |
| `MASK_LAST_N` |  |
| `VALIDATE_NON_NULL` |  |
| `VALIDATE_NON_ZERO` |  |
| `VALIDATE_NON_NEGATIVE` |  |
| `VALIDATE_NUMERIC` |  |
| `NO_OP` |  |

### ZendeskConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using Zendesk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 0..512; pattern `^\S+$` | The identifier for the desired client. |
| `clientSecret` | string | yes | length 0..512; pattern `^\S+$`; sensitive | The client secret used by the OAuth client to authenticate to the authorization server. |
| `accessToken` | string | no | length 0..4096; pattern `^\S+$`; sensitive | The credentials used to access protected Zendesk resources. |
| `oAuthRequest` | [ConnectorOAuthRequest](shapes-1.md#connectoroauthrequest) | no |  | The OAuth requirement needed to request security tokens from the connector endpoint. |

### ZendeskConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using Zendesk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 0..256; pattern `^\S+$` | The location of the Zendesk resource. |

### ZendeskDestinationProperties

- Kind: structure
- The properties that are applied when Zendesk is used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Zendesk flow destination. |
| `idFieldNames` | list<string> | no | length 0.. |  |
| `errorHandlingConfig` | [ErrorHandlingConfig](shapes-1.md#errorhandlingconfig) | no |  |  |
| `writeOperationType` | [WriteOperationType](shapes-2.md#writeoperationtype) | no |  |  |

### ZendeskMetadata

- Kind: structure
- The connector metadata specific to Zendesk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuthScopes` | list<string> | no |  | The desired authorization scope for the Zendesk account. |

### ZendeskSourceProperties

- Kind: structure
- The properties that are applied when using Zendesk as a flow source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Zendesk flow source. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appflow/service/2020-08-23/appflow-2020-08-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
