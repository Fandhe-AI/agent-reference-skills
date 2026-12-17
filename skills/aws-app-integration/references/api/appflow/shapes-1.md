---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appflow/service/2020-08-23/appflow-2020-08-23.json
---

# Amazon Appflow data types (appflow) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `appflow`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appflow/service/2020-08-23/appflow-2020-08-23.json#L157-L163 (shape `AmplitudeConnectorProfileProperties`, lines 157-163 of the model file, verbatim):

```json
    "com.amazonaws.appflow#AmplitudeConnectorProfileProperties": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p> The connector-specific profile properties required when using Amplitude. </p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- AppFlow/Requester has invalid or missing permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` |  |

### AggregationConfig

- Kind: structure
- The aggregation settings that you can use to customize the output format of your flow data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aggregationType` | [AggregationType](shapes-1.md#aggregationtype) | no |  | Specifies whether Amazon AppFlow aggregates the flow records into a single file, or leave them unaggregated. |
| `targetFileSize` | long | no |  | The desired file size, in MB, for each output file that Amazon AppFlow writes to the flow destination. For each file, Amazon AppFlow attempts to achieve the size that you specify. The actual file sizes might differ from this target based on the number and size of the records that each file contains. |

### AggregationType

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `SingleFile` |  |

### AmplitudeConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `BETWEEN` |  |

### AmplitudeConnectorProfileCredentials

- Kind: structure
- The connector-specific credentials required when using Amplitude.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | string | yes | length 0..256; pattern `^\S+$`; sensitive | A unique alphanumeric identifier used to authenticate a user, developer, or calling program to your API. |
| `secretKey` | string | yes | length 0..256; pattern `^\S+$`; sensitive | The Secret Access Key portion of the credentials. |

### AmplitudeConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using Amplitude.

(no members)

### AmplitudeMetadata

- Kind: structure
- The connector metadata specific to Amplitude.

(no members)

### AmplitudeSourceProperties

- Kind: structure
- The properties that are applied when Amplitude is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Amplitude flow source. |

### ApiKeyCredentials

- Kind: structure
- The API key credentials required for API key authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | string | yes | length 0..256; pattern `^\S+$`; sensitive | The API key required for API key authentication. |
| `apiSecretKey` | string | no | length 0..256; pattern `^\S+$`; sensitive | The API secret key required for API key authentication. |

### AuthParameter

- Kind: structure
- Information about required authentication parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 0..512; pattern `^\S+$` | The authentication key required to authenticate with the connector. |
| `isRequired` | boolean | no | model default `false` | Indicates whether this authentication parameter is required. |
| `label` | string | no | length 0..128; pattern `.*` | Label used for authentication parameter. |
| `description` | string | no | length 0..1024; pattern `^[\s\w/!@#+=.-]*$` | A description about the authentication parameter. |
| `isSensitiveField` | boolean | no | model default `false` | Indicates whether this authentication parameter is a sensitive field. |
| `connectorSuppliedValues` | list<string> | no |  | Contains default values for this authentication parameter that are supplied by the connector. |

### AuthenticationConfig

- Kind: structure
- Contains information about the authentication config that the connector supports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isBasicAuthSupported` | boolean | no | model default `false` | Indicates whether basic authentication is supported by the connector. |
| `isApiKeyAuthSupported` | boolean | no | model default `false` | Indicates whether API key authentication is supported by the connector |
| `isOAuth2Supported` | boolean | no | model default `false` | Indicates whether OAuth 2.0 authentication is supported by the connector. |
| `isCustomAuthSupported` | boolean | no | model default `false` | Indicates whether custom authentication is supported by the connector |
| `oAuth2Defaults` | [OAuth2Defaults](shapes-1.md#oauth2defaults) | no |  | Contains the default values required for OAuth 2.0 authentication. |
| `customAuthConfigs` | list<[CustomAuthConfig](shapes-1.md#customauthconfig)> | no |  | Contains information required for custom authentication. |

### AuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `OAUTH2` |  |
| `APIKEY` |  |
| `BASIC` |  |
| `CUSTOM` |  |

### BasicAuthCredentials

- Kind: structure
- The basic auth credentials required for basic authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `username` | string | yes | length 0..512; pattern `^\S+$` | The username to use to connect to a resource. |
| `password` | string | yes | length 0..512; pattern `.*`; sensitive | The password to use to connect to a resource. |

### CatalogType

- Kind: enum

| Value | Description |
|---|---|
| `GLUE` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was a conflict when processing the request (for example, a flow with the given name already exists within the account. Check for conflicting resource names and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` |  |

### ConnectionMode

- Kind: enum

| Value | Description |
|---|---|
| `Public` |  |
| `Private` |  |

### ConnectorAuthenticationException

- Kind: structure (error, client, HTTP 401)
- An error occurred when authenticating with the connector endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` |  |

### ConnectorEntity

- Kind: structure
- The high-level entity that can be queried in Amazon AppFlow. For example, a Salesforce entity might be an Account or Opportunity, whereas a ServiceNow entity might be an Incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 0..128; pattern `^\S+$` | The name of the connector entity. |
| `label` | string | no | length 0..128; pattern `.*` | The label applied to the connector entity. |
| `hasNestedEntities` | boolean | no | model default `false` | Specifies whether the connector entity is a parent or a category and has more entities nested underneath it. If another call is made with `entitiesPath = "the_current_entity_name_with_hasNestedEntities_true"`, then it returns the nested entities underneath it. This provides a way to retrieve all supported entities in a recursive fashion. |

### ConnectorOAuthRequest

- Kind: structure
- Used by select connectors for which the OAuth workflow is supported, such as Salesforce, Google Analytics, Marketo, Zendesk, and Slack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authCode` | string | no | length 0..4096; pattern `^\S+$` | The code provided by the connector when it has been authenticated via the connected app. |
| `redirectUri` | string | no | length 0..512; pattern `^\S+$` | The URL to which the authentication server redirects the browser after authorization has been granted. |
| `codeVerifier` | string | no | length 43..128; pattern `^[A-Za-z0-9\-._~]+$`; sensitive | The code verifier used in the PKCE (Proof Key for Code Exchange) OAuth flow. |

### ConnectorProvisioningConfig

- Kind: structure
- Contains information about the configuration of the connector being registered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambda` | [LambdaConnectorProvisioningConfig](shapes-1.md#lambdaconnectorprovisioningconfig) | no |  | Contains information about the configuration of the lambda which is being registered as the connector. |

### ConnectorProvisioningType

- Kind: enum
- The type of provisioning that the connector supports, such as Lambda.

| Value | Description |
|---|---|
| `LAMBDA` |  |

### ConnectorRuntimeSetting

- Kind: structure
- Contains information about the connector runtime settings that are required for flow execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 0..512; pattern `^\S+$` | Contains value information about the connector runtime setting. |
| `dataType` | string | no | length 0..256; pattern `^\S+$` | Data type of the connector runtime setting. |
| `isRequired` | boolean | no | model default `false` | Indicates whether this connector runtime setting is required. |
| `label` | string | no | length 0..128; pattern `.*` | A label used for connector runtime setting. |
| `description` | string | no | length 0..1024; pattern `^[\s\w/!@#+=.-]*$` | A description about the connector runtime setting. |
| `scope` | string | no | length 0..256; pattern `^\S+$` | Indicates the scope of the connector runtime setting. |
| `connectorSuppliedValueOptions` | list<string> | no |  | Contains default values for the connector runtime setting that are supplied by the connector. |

### ConnectorServerException

- Kind: structure (error, client, HTTP 400)
- An error occurred when retrieving data from the connector endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` |  |

### ConnectorType

- Kind: enum

| Value | Description |
|---|---|
| `Salesforce` |  |
| `Singular` |  |
| `Slack` |  |
| `Redshift` |  |
| `S3` |  |
| `Marketo` |  |
| `Googleanalytics` |  |
| `Zendesk` |  |
| `Servicenow` |  |
| `Datadog` |  |
| `Trendmicro` |  |
| `Snowflake` |  |
| `Dynatrace` |  |
| `Infornexus` |  |
| `Amplitude` |  |
| `Veeva` |  |
| `EventBridge` |  |
| `LookoutMetrics` |  |
| `Upsolver` |  |
| `Honeycode` |  |
| `CustomerProfiles` |  |
| `SAPOData` |  |
| `CustomConnector` |  |
| `Pardot` |  |

### CustomAuthConfig

- Kind: structure
- Configuration information required for custom authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customAuthenticationType` | string | no | length 0..256; pattern `^\S+$` | The authentication type that the custom connector uses. |
| `authParameters` | list<[AuthParameter](shapes-1.md#authparameter)> | no |  | Information about authentication parameters required for authentication. |

### CustomAuthCredentials

- Kind: structure
- The custom credentials required for custom authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customAuthenticationType` | string | yes | length 0..256; pattern `^\S+$` | The custom authentication type that the connector uses. |
| `credentialsMap` | map<string, string> | no | length 0..50 | A map that holds custom authentication credentials. |

### CustomConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials that are required when using the custom connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | yes |  | The authentication type that the custom connector uses for authenticating while creating a connector profile. |
| `basic` | [BasicAuthCredentials](shapes-1.md#basicauthcredentials) | no |  | The basic credentials that are required for the authentication of the user. |
| `oauth2` | [OAuth2Credentials](shapes-1.md#oauth2credentials) | no |  | The OAuth 2.0 credentials required for the authentication of the user. |
| `apiKey` | [ApiKeyCredentials](shapes-1.md#apikeycredentials) | no |  | The API keys required for the authentication of the user. |
| `custom` | [CustomAuthCredentials](shapes-1.md#customauthcredentials) | no |  | If the connector uses the custom authentication mechanism, this holds the required credentials. |

### CustomConnectorProfileProperties

- Kind: structure
- The profile properties required by the custom connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileProperties` | map<string, string> | no | length 0..50 | A map of properties that are required to create a profile for the custom connector. |
| `oAuth2Properties` | [OAuth2Properties](shapes-1.md#oauth2properties) | no |  |  |

### CustomConnectorSourceProperties

- Kind: structure
- The properties that are applied when the custom connector is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityName` | string | yes | length 0..1024; pattern `^\S+$` | The entity specified in the custom connector as a source in the flow. |
| `customProperties` | map<string, string> | no | length 0..50 | Custom properties that are required to use the custom connector as a source. |
| `dataTransferApi` | [DataTransferApi](shapes-1.md#datatransferapi) | no |  | The API of the connector application that Amazon AppFlow uses to transfer your data. |

### CustomerProfilesDestinationProperties

- Kind: structure
- The properties that are applied when Connect Customer Customer Profiles is used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | yes | length 0..64; pattern `^\S+$` | The unique name of the Connect Customer Customer Profiles domain. |
| `objectTypeName` | string | no | length 0..255; pattern `^\S+$` | The object specified in the Connect Customer Customer Profiles flow destination. |

### CustomerProfilesMetadata

- Kind: structure
- The connector metadata specific to Connect Customer Customer Profiles.

(no members)

### DataPullMode

- Kind: enum

| Value | Description |
|---|---|
| `Incremental` |  |
| `Complete` |  |

### DataTransferApi

- Kind: structure
- The API of the connector application that Amazon AppFlow uses to transfer your data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..64; pattern `^[\w/-]+$` | The name of the connector application API. |
| `Type` | [DataTransferApiType](shapes-1.md#datatransferapitype) | no |  | You can specify one of the following types:<br>AUTOMATIC<br>The default. Optimizes a flow for datasets that fluctuate in size from small to large. For each flow run, Amazon AppFlow chooses to use the SYNC or ASYNC API type based on the amount of data that the run transfers.<br>SYNC<br>A synchronous API. This type of API optimizes a flow for small to medium-sized datasets.<br>ASYNC<br>An asynchronous API. This type of API optimizes a flow for large datasets. |

### DataTransferApiType

- Kind: enum

| Value | Description |
|---|---|
| `SYNC` |  |
| `ASYNC` |  |
| `AUTOMATIC` |  |

### DatadogConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `BETWEEN` |  |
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

### DatadogConnectorProfileCredentials

- Kind: structure
- The connector-specific credentials required by Datadog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | string | yes | length 0..256; pattern `^\S+$`; sensitive | A unique alphanumeric identifier used to authenticate a user, developer, or calling program to your API. |
| `applicationKey` | string | yes | length 0..512; pattern `^\S+$` | Application keys, in conjunction with your API key, give you full access to Datadog’s programmatic API. Application keys are associated with the user account that created them. The application key is used to log all requests made to the API. |

### DatadogConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required by Datadog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 0..256; pattern `^\S+$` | The location of the Datadog resource. |

### DatadogMetadata

- Kind: structure
- The connector metadata specific to Datadog.

(no members)

### DatadogSourceProperties

- Kind: structure
- The properties that are applied when Datadog is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Datadog flow source. |

### DynatraceConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `BETWEEN` |  |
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

### DynatraceConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required by Dynatrace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiToken` | string | yes | length 0..256; pattern `^\S+$` | The API tokens used by Dynatrace API to authenticate various API calls. |

### DynatraceConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required by Dynatrace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 0..256; pattern `^\S+$` | The location of the Dynatrace resource. |

### DynatraceMetadata

- Kind: structure
- The connector metadata specific to Dynatrace.

(no members)

### DynatraceSourceProperties

- Kind: structure
- The properties that are applied when Dynatrace is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Dynatrace flow source. |

### ErrorHandlingConfig

- Kind: structure
- The settings that determine how Amazon AppFlow handles an error when placing data in the destination. For example, this setting would determine if the flow should fail after one insertion error, or continue and attempt to insert every record regardless of the initial failure. `ErrorHandlingConfig` is a part of the destination connector details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `failOnFirstDestinationError` | boolean | no | model default `false` | Specifies if the flow should fail after the first instance of a failure when attempting to place data in the destination. |
| `bucketPrefix` | string | no | length 0..512; pattern `.*` | Specifies the Amazon S3 bucket prefix. |
| `bucketName` | string | no | length 3..63; pattern `^\S+$` | Specifies the name of the Amazon S3 bucket. |

### ErrorInfo

- Kind: structure
- Provides details in the event of a failed flow, including the failure count and the related error messages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `putFailuresCount` | long | no |  | Specifies the failure count for the attempted flow. |
| `executionMessage` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` | Specifies the error message that appears if a flow fails. |

### EventBridgeDestinationProperties

- Kind: structure
- The properties that are applied when Amazon EventBridge is being used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Amazon EventBridge flow destination. |
| `errorHandlingConfig` | [ErrorHandlingConfig](shapes-1.md#errorhandlingconfig) | no |  |  |

### EventBridgeMetadata

- Kind: structure
- The connector metadata specific to Amazon EventBridge.

(no members)

### ExecutionDetails

- Kind: structure
- Describes the details of the flow run, including the timestamp, status, and message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mostRecentExecutionMessage` | string | no | length 0..2048; pattern `^[\w!@#\-.?,\s]*$` | Describes the details of the most recent flow run. |
| `mostRecentExecutionTime` | timestamp | no |  | Specifies the time of the most recent flow run. |
| `mostRecentExecutionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) | no |  | Specifies the status of the most recent flow run. |

### ExecutionRecord

- Kind: structure
- Specifies information about the past flow run instances for a given flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionId` | string | no | length 0..256; pattern `^\S+$` | Specifies the identifier of the given flow run. |
| `executionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) | no |  | Specifies the flow run status and whether it is in progress, has completed successfully, or has failed. |
| `executionResult` | [ExecutionResult](shapes-1.md#executionresult) | no |  | Describes the result of the given flow run. |
| `startedAt` | timestamp | no |  | Specifies the start time of the flow run. |
| `lastUpdatedAt` | timestamp | no |  | Specifies the time of the most recent update. |
| `dataPullStartTime` | timestamp | no |  | The timestamp that determines the first new or updated record to be transferred in the flow run. |
| `dataPullEndTime` | timestamp | no |  | The timestamp that indicates the last new or updated record to be transferred in the flow run. |
| `metadataCatalogDetails` | list<[MetadataCatalogDetail](shapes-1.md#metadatacatalogdetail)> | no |  | Describes the metadata catalog, metadata table, and data partitions that Amazon AppFlow used for the associated flow run. |

### ExecutionResult

- Kind: structure
- Specifies the end result of the flow run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorInfo` | [ErrorInfo](shapes-1.md#errorinfo) | no |  | Provides any error message information related to the flow run. |
| `bytesProcessed` | long | no |  | The total number of bytes processed by the flow run. |
| `bytesWritten` | long | no |  | The total number of bytes written as a result of the flow run. |
| `recordsProcessed` | long | no |  | The number of records processed in the flow run. |
| `numParallelProcesses` | long | no |  | The number of processes that Amazon AppFlow ran at the same time when it retrieved your data. |
| `maxPageSize` | long | no |  | The maximum number of records that Amazon AppFlow receives in each page of the response from your SAP application. |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Successful` |  |
| `Error` |  |
| `CancelStarted` |  |
| `Canceled` |  |

### FieldTypeDetails

- Kind: structure
- Contains details regarding the supported field type and the operators that can be applied for filtering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldType` | string | yes |  | The type of field, such as string, integer, date, and so on. |
| `filterOperators` | list<[Operator](shapes-1.md#operator)> | yes |  | The list of operators supported by a field. |
| `supportedValues` | list<string> | no |  | The list of values that a field can contain. For example, a Boolean `fieldType` can have two values: "true" and "false". |
| `valueRegexPattern` | string | no | length 0..2048; pattern `.*` | The regular expression pattern for the field name. |
| `supportedDateFormat` | string | no | length 0..2048; pattern `.*` | The date format that the field supports. |
| `fieldValueRange` | [Range](shapes-1.md#range) | no |  | The range of values this field can hold. |
| `fieldLengthRange` | [Range](shapes-1.md#range) | no |  | This is the allowable length range for this field's value. |

### FileType

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `JSON` |  |
| `PARQUET` |  |

### FlowStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Deprecated` |  |
| `Deleted` |  |
| `Draft` |  |
| `Errored` |  |
| `Suspended` |  |

### GlueDataCatalogConfig

- Kind: structure
- Specifies the configuration that Amazon AppFlow uses when it catalogs your data with the Glue Data Catalog. When Amazon AppFlow catalogs your data, it stores metadata in Data Catalog tables. This metadata represents the data that's transferred by the flow that you configure with these settings.<br>Note:<br>You can configure a flow with these settings only when the flow destination is Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | length 0..512; pattern `^arn:aws:iam:.*:[0-9]+:` | The Amazon Resource Name (ARN) of an IAM role that grants Amazon AppFlow the permissions it needs to create Data Catalog tables, databases, and partitions.<br>For an example IAM policy that has the required permissions, see [Identity-based policy examples for Amazon AppFlow](https://docs.aws.amazon.com/appflow/latest/userguide/security_iam_id-based-policy-examples.html). |
| `databaseName` | string | yes | length 0..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the Data Catalog database that stores the metadata tables that Amazon AppFlow creates in your Amazon Web Services account. These tables contain metadata for the data that's transferred by the flow that you configure with this parameter.<br>Note:<br>When you configure a new flow with this parameter, you must specify an existing database. |
| `tablePrefix` | string | yes | length 0..128; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A naming prefix for each Data Catalog table that Amazon AppFlow creates for the flow that you configure with this setting. Amazon AppFlow adds the prefix to the beginning of the each table name. |

### GoogleAnalyticsConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `BETWEEN` |  |

### GoogleAnalyticsConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required by Google Analytics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 0..512; pattern `^\S+$` | The identifier for the desired client. |
| `clientSecret` | string | yes | length 0..512; pattern `^\S+$`; sensitive | The client secret used by the OAuth client to authenticate to the authorization server. |
| `accessToken` | string | no | length 0..4096; pattern `^\S+$`; sensitive | The credentials used to access protected Google Analytics resources. |
| `refreshToken` | string | no | length 0..4096; pattern `^\S+$` | The credentials used to acquire new access tokens. This is required only for OAuth2 access tokens, and is not required for OAuth1 access tokens. |
| `oAuthRequest` | [ConnectorOAuthRequest](shapes-1.md#connectoroauthrequest) | no |  | The OAuth requirement needed to request security tokens from the connector endpoint. |

### GoogleAnalyticsConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required by Google Analytics.

(no members)

### GoogleAnalyticsMetadata

- Kind: structure
- The connector metadata specific to Google Analytics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuthScopes` | list<string> | no |  | The desired authorization scope for the Google Analytics account. |

### GoogleAnalyticsSourceProperties

- Kind: structure
- The properties that are applied when Google Analytics is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Google Analytics flow source. |

### HoneycodeConnectorProfileCredentials

- Kind: structure
- The connector-specific credentials required when using Amazon Honeycode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | string | no | length 0..4096; pattern `^\S+$`; sensitive | The credentials used to access protected Amazon Honeycode resources. |
| `refreshToken` | string | no | length 0..4096; pattern `^\S+$` | The credentials used to acquire new access tokens. |
| `oAuthRequest` | [ConnectorOAuthRequest](shapes-1.md#connectoroauthrequest) | no |  |  |

### HoneycodeConnectorProfileProperties

- Kind: structure
- The connector-specific properties required when using Amazon Honeycode.

(no members)

### HoneycodeDestinationProperties

- Kind: structure
- The properties that are applied when Amazon Honeycode is used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Amazon Honeycode flow destination. |
| `errorHandlingConfig` | [ErrorHandlingConfig](shapes-1.md#errorhandlingconfig) | no |  |  |

### HoneycodeMetadata

- Kind: structure
- The connector metadata specific to Amazon Honeycode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuthScopes` | list<string> | no |  | The desired authorization scope for the Amazon Honeycode account. |

### IncrementalPullConfig

- Kind: structure
- Specifies the configuration used when importing incremental records from the source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datetimeTypeFieldName` | string | no | length 0..256; pattern `.*` | A field that specifies the date time or timestamp field as the criteria to use when importing incremental records from the source. |

### InforNexusConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `BETWEEN` |  |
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

### InforNexusConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required by Infor Nexus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | yes | length 0..256; pattern `^\S+$`; sensitive | The Access Key portion of the credentials. |
| `userId` | string | yes | length 0..512; pattern `^\S+$` | The identifier for the user. |
| `secretAccessKey` | string | yes | length 0..512; pattern `^\S+$` | The secret key used to sign requests. |
| `datakey` | string | yes | length 0..512; pattern `^\S+$` | The encryption keys used to encrypt data. |

### InforNexusConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required by Infor Nexus.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 0..256; pattern `^\S+$` | The location of the Infor Nexus resource. |

### InforNexusMetadata

- Kind: structure
- The connector metadata specific to Infor Nexus.

(no members)

### InforNexusSourceProperties

- Kind: structure
- The properties that are applied when Infor Nexus is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Infor Nexus flow source. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred during the processing of your request. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` |  |

### LambdaConnectorProvisioningConfig

- Kind: structure
- Contains information about the configuration of the lambda which is being registered as the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaArn` | string | yes | length 0..512; pattern `^arn:aws:.*:.*:[0-9]+:` | Lambda ARN of the connector being registered. |

### LookoutMetricsDestinationProperties

- Kind: structure
- The properties that are applied when Amazon Lookout for Metrics is used as a destination.

(no members)

### MarketoConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `LESS_THAN` |  |
| `GREATER_THAN` |  |
| `BETWEEN` |  |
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

### MarketoConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required by Marketo.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 0..512; pattern `^\S+$` | The identifier for the desired client. |
| `clientSecret` | string | yes | length 0..512; pattern `^\S+$`; sensitive | The client secret used by the OAuth client to authenticate to the authorization server. |
| `accessToken` | string | no | length 0..4096; pattern `^\S+$`; sensitive | The credentials used to access protected Marketo resources. |
| `oAuthRequest` | [ConnectorOAuthRequest](shapes-1.md#connectoroauthrequest) | no |  | The OAuth requirement needed to request security tokens from the connector endpoint. |

### MarketoConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using Marketo.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | length 0..256; pattern `^\S+$` | The location of the Marketo resource. |

### MarketoDestinationProperties

- Kind: structure
- The properties that Amazon AppFlow applies when you use Marketo as a flow destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Marketo flow destination. |
| `errorHandlingConfig` | [ErrorHandlingConfig](shapes-1.md#errorhandlingconfig) | no |  |  |

### MarketoMetadata

- Kind: structure
- The connector metadata specific to Marketo.

(no members)

### MarketoSourceProperties

- Kind: structure
- The properties that are applied when Marketo is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Marketo flow source. |

### MetadataCatalogConfig

- Kind: structure
- Specifies the configuration that Amazon AppFlow uses when it catalogs your data. When Amazon AppFlow catalogs your data, it stores metadata in a data catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueDataCatalog` | [GlueDataCatalogConfig](shapes-1.md#gluedatacatalogconfig) | no |  | Specifies the configuration that Amazon AppFlow uses when it catalogs your data with the Glue Data Catalog. |

### MetadataCatalogDetail

- Kind: structure
- Describes the metadata catalog, metadata table, and data partitions that Amazon AppFlow used for the associated flow run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `catalogType` | [CatalogType](shapes-1.md#catalogtype) | no |  | The type of metadata catalog that Amazon AppFlow used for the associated flow run. This parameter returns the following value:<br>GLUE<br>The metadata catalog is provided by the Glue Data Catalog. Glue includes the Glue Data Catalog as a component. |
| `tableName` | string | no | length 0..2048; pattern `.*` | The name of the table that stores the metadata for the associated flow run. The table stores metadata that represents the data that the flow transferred. Amazon AppFlow stores the table in the metadata catalog. |
| `tableRegistrationOutput` | [RegistrationOutput](shapes-1.md#registrationoutput) | no |  | Describes the status of the attempt from Amazon AppFlow to register the metadata table with the metadata catalog. Amazon AppFlow creates or updates this table for the associated flow run. |
| `partitionRegistrationOutput` | [RegistrationOutput](shapes-1.md#registrationoutput) | no |  | Describes the status of the attempt from Amazon AppFlow to register the data partitions with the metadata catalog. The data partitions organize the flow output into a hierarchical path, such as a folder path in an S3 bucket. Amazon AppFlow creates the partitions (if they don't already exist) based on your flow configuration. |

### OAuth2Credentials

- Kind: structure
- The OAuth 2.0 credentials required for OAuth 2.0 authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | no | length 0..512; pattern `^\S+$` | The identifier for the desired client. |
| `clientSecret` | string | no | length 0..512; pattern `^\S+$`; sensitive | The client secret used by the OAuth client to authenticate to the authorization server. |
| `accessToken` | string | no | length 0..4096; pattern `^\S+$`; sensitive | The access token used to access the connector on your behalf. |
| `refreshToken` | string | no | length 0..4096; pattern `^\S+$` | The refresh token used to refresh an expired access token. |
| `oAuthRequest` | [ConnectorOAuthRequest](shapes-1.md#connectoroauthrequest) | no |  |  |

### OAuth2CustomParameter

- Kind: structure
- Custom parameter required for OAuth 2.0 authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 0..512; pattern `^\S+$` | The key of the custom parameter required for OAuth 2.0 authentication. |
| `isRequired` | boolean | no | model default `false` | Indicates whether the custom parameter for OAuth 2.0 authentication is required. |
| `label` | string | no | length 0..128; pattern `.*` | The label of the custom parameter used for OAuth 2.0 authentication. |
| `description` | string | no | length 0..1024; pattern `^[\s\w/!@#+=.-]*$` | A description about the custom parameter used for OAuth 2.0 authentication. |
| `isSensitiveField` | boolean | no | model default `false` | Indicates whether this authentication custom parameter is a sensitive field. |
| `connectorSuppliedValues` | list<string> | no |  | Contains default values for this authentication parameter that are supplied by the connector. |
| `type` | [OAuth2CustomPropType](shapes-1.md#oauth2customproptype) | no |  | Indicates whether custom parameter is used with TokenUrl or AuthUrl. |

### OAuth2CustomPropType

- Kind: enum

| Value | Description |
|---|---|
| `TOKEN_URL` |  |
| `AUTH_URL` |  |

### OAuth2Defaults

- Kind: structure
- Contains the default values required for OAuth 2.0 authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oauthScopes` | list<string> | no |  | OAuth 2.0 scopes that the connector supports. |
| `tokenUrls` | list<string> | no |  | Token URLs that can be used for OAuth 2.0 authentication. |
| `authCodeUrls` | list<string> | no |  | Auth code URLs that can be used for OAuth 2.0 authentication. |
| `oauth2GrantTypesSupported` | list<[OAuth2GrantType](shapes-1.md#oauth2granttype)> | no |  | OAuth 2.0 grant types supported by the connector. |
| `oauth2CustomProperties` | list<[OAuth2CustomParameter](shapes-1.md#oauth2customparameter)> | no |  | List of custom parameters required for OAuth 2.0 authentication. |

### OAuth2GrantType

- Kind: enum

| Value | Description |
|---|---|
| `CLIENT_CREDENTIALS` |  |
| `AUTHORIZATION_CODE` |  |
| `JWT_BEARER` |  |

### OAuth2Properties

- Kind: structure
- The OAuth 2.0 properties required for OAuth 2.0 authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tokenUrl` | string | yes | length 0..256; pattern `^(https?)://[-a-zA-Z0-9+&@#/%?=~_\|!:,.;]*[-a-zA-Z0-9+&@#/%=~_\|]$` | The token URL required for OAuth 2.0 authentication. |
| `oAuth2GrantType` | [OAuth2GrantType](shapes-1.md#oauth2granttype) | yes |  | The OAuth 2.0 grant type used by connector for OAuth 2.0 authentication. |
| `tokenUrlCustomProperties` | map<string, string> | no | length 0..50 | Associates your token URL with a map of properties that you define. Use this parameter to provide any additional details that the connector requires to authenticate your request. |

### OAuthCredentials

- Kind: structure
- The OAuth credentials required for OAuth type authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientId` | string | yes | length 0..512; pattern `^\S+$` | The identifier for the desired client. |
| `clientSecret` | string | yes | length 0..512; pattern `^\S+$`; sensitive | The client secret used by the OAuth client to authenticate to the authorization server. |
| `accessToken` | string | no | length 0..4096; pattern `^\S+$`; sensitive | The access token used to access protected SAPOData resources. |
| `refreshToken` | string | no | length 0..4096; pattern `^\S+$` | The refresh token used to refresh expired access token. |
| `oAuthRequest` | [ConnectorOAuthRequest](shapes-1.md#connectoroauthrequest) | no |  | The OAuth requirement needed to request security tokens from the connector endpoint. |

### OAuthProperties

- Kind: structure
- The OAuth properties required for OAuth type authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tokenUrl` | string | yes | length 0..256; pattern `^(https?)://[-a-zA-Z0-9+&@#/%?=~_\|!:,.;]*[-a-zA-Z0-9+&@#/%=~_\|]$` | The token url required to fetch access/refresh tokens using authorization code and also to refresh expired access token using refresh token. |
| `authCodeUrl` | string | yes | length 0..256; pattern `^(https?)://[-a-zA-Z0-9+&@#/%?=~_\|!:,.;]*[-a-zA-Z0-9+&@#/%=~_\|]$` | The authorization code url required to redirect to SAP Login Page to fetch authorization code for OAuth type authentication. |
| `oAuthScopes` | list<string> | yes |  | The OAuth scopes required for OAuth type authentication. |

### Operator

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

### OperatorPropertiesKeys

- Kind: enum

| Value | Description |
|---|---|
| `VALUE` |  |
| `VALUES` |  |
| `DATA_TYPE` |  |
| `UPPER_BOUND` |  |
| `LOWER_BOUND` |  |
| `SOURCE_DATA_TYPE` |  |
| `DESTINATION_DATA_TYPE` |  |
| `VALIDATION_ACTION` |  |
| `MASK_VALUE` |  |
| `MASK_LENGTH` |  |
| `TRUNCATE_LENGTH` |  |
| `MATH_OPERATION_FIELDS_ORDER` |  |
| `CONCAT_FORMAT` |  |
| `SUBFIELD_CATEGORY_MAP` |  |
| `EXCLUDE_SOURCE_FIELDS_LIST` |  |
| `INCLUDE_NEW_FIELDS` |  |
| `ORDERED_PARTITION_KEYS_LIST` |  |

### Operators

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

### PardotConnectorOperator

- Kind: enum

| Value | Description |
|---|---|
| `PROJECTION` |  |
| `EQUAL_TO` |  |
| `NO_OP` |  |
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

### PardotConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using Salesforce Pardot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | string | no | length 0..4096; pattern `^\S+$`; sensitive | The credentials used to access protected Salesforce Pardot resources. |
| `refreshToken` | string | no | length 0..4096; pattern `^\S+$` | The credentials used to acquire new access tokens. |
| `oAuthRequest` | [ConnectorOAuthRequest](shapes-1.md#connectoroauthrequest) | no |  |  |
| `clientCredentialsArn` | string | no | length 20..2048; pattern `^arn:aws:secretsmanager:.*:[0-9]+:`; sensitive | The secret manager ARN, which contains the client ID and client secret of the connected app. |

### PardotConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using Salesforce Pardot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | no | length 0..256; pattern `^\S+$` | The location of the Salesforce Pardot resource. |
| `isSandboxEnvironment` | boolean | no | model default `false` | Indicates whether the connector profile applies to a sandbox or production environment. |
| `businessUnitId` | string | no | length 0..18; pattern `^\S+$` | The business unit id of Salesforce Pardot instance. |

### PardotMetadata

- Kind: structure
- The connector metadata specific to Salesforce Pardot.

(no members)

### PardotSourceProperties

- Kind: structure
- The properties that are applied when Salesforce Pardot is being used as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Salesforce Pardot flow source. |

### PathPrefix

- Kind: enum

| Value | Description |
|---|---|
| `EXECUTION_ID` |  |
| `SCHEMA_VERSION` |  |

### PrefixConfig

- Kind: structure
- Specifies elements that Amazon AppFlow includes in the file and folder names in the flow destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefixType` | [PrefixType](shapes-1.md#prefixtype) | no |  | Determines the format of the prefix, and whether it applies to the file name, file path, or both. |
| `prefixFormat` | [PrefixFormat](shapes-1.md#prefixformat) | no |  | Determines the level of granularity for the date and time that's included in the prefix. |
| `pathPrefixHierarchy` | list<[PathPrefix](shapes-1.md#pathprefix)> | no |  | Specifies whether the destination file path includes either or both of the following elements:<br>EXECUTION_ID<br>The ID that Amazon AppFlow assigns to the flow run.<br>SCHEMA_VERSION<br>The version number of your data schema. Amazon AppFlow assigns this version number. The version number increases by one when you change any of the following settings in your flow configuration:<br>- Source-to-destination field mappings<br>- Field data types<br>- Partition keys |

### PrefixFormat

- Kind: enum

| Value | Description |
|---|---|
| `YEAR` |  |
| `MONTH` |  |
| `DAY` |  |
| `HOUR` |  |
| `MINUTE` |  |

### PrefixType

- Kind: enum

| Value | Description |
|---|---|
| `FILENAME` |  |
| `PATH` |  |
| `PATH_AND_FILENAME` |  |

### PrivateConnectionProvisioningFailureCause

- Kind: enum

| Value | Description |
|---|---|
| `CONNECTOR_AUTHENTICATION` |  |
| `CONNECTOR_SERVER` |  |
| `INTERNAL_SERVER` |  |
| `ACCESS_DENIED` |  |
| `VALIDATION` |  |

### PrivateConnectionProvisioningState

- Kind: structure
- Specifies the private connection provisioning state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [PrivateConnectionProvisioningStatus](shapes-1.md#privateconnectionprovisioningstatus) | no |  | Specifies the private connection provisioning status. |
| `failureMessage` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` | Specifies the private connection provisioning failure reason. |
| `failureCause` | [PrivateConnectionProvisioningFailureCause](shapes-1.md#privateconnectionprovisioningfailurecause) | no |  | Specifies the private connection provisioning failure cause. |

### PrivateConnectionProvisioningStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `PENDING` |  |
| `CREATED` |  |

### Range

- Kind: structure
- The range of values that the property supports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maximum` | double | no | model default `0` | Maximum value supported by the field. |
| `minimum` | double | no | model default `0` | Minimum value supported by the field. |

### RedshiftConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `username` | string | no | length 0..2048; pattern `.*` | The name of the user. |
| `password` | string | no | length 0..512; pattern `.*`; sensitive | The password that corresponds to the user name. |

### RedshiftConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties when using Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `databaseUrl` | string | no | length 0..512; pattern `^\S+$` | The JDBC URL of the Amazon Redshift cluster. |
| `bucketName` | string | yes | length 3..63; pattern `^\S+$` | A name for the associated Amazon S3 bucket. |
| `bucketPrefix` | string | no | length 0..512; pattern `.*` | The object key for the destination bucket in which Amazon AppFlow places the files. |
| `roleArn` | string | yes | length 0..512; pattern `^arn:aws:iam:.*:[0-9]+:` | The Amazon Resource Name (ARN) of IAM role that grants Amazon Redshift read-only access to Amazon S3. For more information, and for the polices that you attach to this role, see [Allow Amazon Redshift to access your Amazon AppFlow data in Amazon S3](https://docs.aws.amazon.com/appflow/latest/userguide/security_iam_service-role-policies.html#redshift-access-s3). |
| `dataApiRoleArn` | string | no | length 0..512; pattern `^arn:aws:iam:.*:[0-9]+:` | The Amazon Resource Name (ARN) of an IAM role that permits Amazon AppFlow to access your Amazon Redshift database through the Data API. For more information, and for the polices that you attach to this role, see [Allow Amazon AppFlow to access Amazon Redshift databases with the Data API](https://docs.aws.amazon.com/appflow/latest/userguide/security_iam_service-role-policies.html#access-redshift). |
| `isRedshiftServerless` | boolean | no | model default `false` | Indicates whether the connector profile defines a connection to an Amazon Redshift Serverless data warehouse. |
| `clusterIdentifier` | string | no | length 0..512; pattern `^\S+$` | The unique ID that's assigned to an Amazon Redshift cluster. |
| `workgroupName` | string | no | length 0..512; pattern `^\S+$` | The name of an Amazon Redshift workgroup. |
| `databaseName` | string | no | length 0..512; pattern `^\S+$` | The name of an Amazon Redshift database. |

### RedshiftDestinationProperties

- Kind: structure
- The properties that are applied when Amazon Redshift is being used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `object` | string | yes | length 0..512; pattern `^\S+$` | The object specified in the Amazon Redshift flow destination. |
| `intermediateBucketName` | string | yes | length 3..63; pattern `^\S+$` | The intermediate bucket that Amazon AppFlow uses when moving data into Amazon Redshift. |
| `bucketPrefix` | string | no | length 0..512; pattern `.*` | The object key for the bucket in which Amazon AppFlow places the destination files. |
| `errorHandlingConfig` | [ErrorHandlingConfig](shapes-1.md#errorhandlingconfig) | no |  | The settings that determine how Amazon AppFlow handles an error when placing data in the Amazon Redshift destination. For example, this setting would determine if the flow should fail after one insertion error, or continue and attempt to insert every record regardless of the initial failure. `ErrorHandlingConfig` is a part of the destination connector details. |

### RedshiftMetadata

- Kind: structure
- The connector metadata specific to Amazon Redshift.

(no members)

### RegistrationOutput

- Kind: structure
- Describes the status of an attempt from Amazon AppFlow to register a resource.<br>When you run a flow that you've configured to use a metadata catalog, Amazon AppFlow registers a metadata table and data partitions with that catalog. This operation provides the status of that registration attempt. The operation also indicates how many related resources Amazon AppFlow created or updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `.*` | Explains the status of the registration attempt from Amazon AppFlow. If the attempt fails, the message explains why. |
| `result` | string | no | length 0..2048; pattern `.*` | Indicates the number of resources that Amazon AppFlow created or updated. Possible resources include metadata tables and data partitions. |
| `status` | [ExecutionStatus](shapes-1.md#executionstatus) | no |  | Indicates the status of the registration attempt from Amazon AppFlow. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource specified in the request (such as the source or destination connector profile) is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..2048; pattern `^[\s\w/!@#+=.-]*$` |  |

### S3ConnectorOperator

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

### S3DestinationProperties

- Kind: structure
- The properties that are applied when Amazon S3 is used as a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..63; pattern `^\S+$` | The Amazon S3 bucket name in which Amazon AppFlow places the transferred data. |
| `bucketPrefix` | string | no | length 0..512; pattern `.*` | The object key for the destination bucket in which Amazon AppFlow places the files. |
| `s3OutputFormatConfig` | [S3OutputFormatConfig](shapes-1.md#s3outputformatconfig) | no |  |  |

### S3InputFileType

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `JSON` |  |

### S3InputFormatConfig

- Kind: structure
- When you use Amazon S3 as the source, the configuration format that you provide the flow input data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3InputFileType` | [S3InputFileType](shapes-1.md#s3inputfiletype) | no |  | The file type that Amazon AppFlow gets from your Amazon S3 bucket. |

### S3Metadata

- Kind: structure
- The connector metadata specific to Amazon S3.

(no members)

### S3OutputFormatConfig

- Kind: structure
- The configuration that determines how Amazon AppFlow should format the flow output data when Amazon S3 is used as the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileType` | [FileType](shapes-1.md#filetype) | no |  | Indicates the file type that Amazon AppFlow places in the Amazon S3 bucket. |
| `prefixConfig` | [PrefixConfig](shapes-1.md#prefixconfig) | no |  | Determines the prefix that Amazon AppFlow applies to the folder name in the Amazon S3 bucket. You can name folders according to the flow frequency and date. |
| `aggregationConfig` | [AggregationConfig](shapes-1.md#aggregationconfig) | no |  |  |
| `preserveSourceDataTyping` | boolean | no |  | If your file output format is Parquet, use this parameter to set whether Amazon AppFlow preserves the data types in your source data when it writes the output to Amazon S3.<br>- `true`: Amazon AppFlow preserves the data types when it writes to Amazon S3. For example, an integer or `1` in your source data is still an integer in your output.<br>- `false`: Amazon AppFlow converts all of the source data into strings when it writes to Amazon S3. For example, an integer of `1` in your source data becomes the string `"1"` in the output. |

### S3SourceProperties

- Kind: structure
- The properties that are applied when Amazon S3 is being used as the flow source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..63; pattern `^\S+$` | The Amazon S3 bucket name where the source files are stored. |
| `bucketPrefix` | string | no | length 0..512; pattern `.*` | The object key for the Amazon S3 bucket in which the source files are stored. |
| `s3InputFormatConfig` | [S3InputFormatConfig](shapes-1.md#s3inputformatconfig) | no |  |  |

### SAPODataConnectorOperator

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

### SAPODataConnectorProfileCredentials

- Kind: structure
- The connector-specific profile credentials required when using SAPOData.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `basicAuthCredentials` | [BasicAuthCredentials](shapes-1.md#basicauthcredentials) | no |  | The SAPOData basic authentication credentials. |
| `oAuthCredentials` | [OAuthCredentials](shapes-1.md#oauthcredentials) | no |  | The SAPOData OAuth type authentication credentials. |

### SAPODataConnectorProfileProperties

- Kind: structure
- The connector-specific profile properties required when using SAPOData.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationHostUrl` | string | yes | length 0..256; pattern `^(https?)://[-a-zA-Z0-9+&@#/%?=~_\|!:,.;]*[-a-zA-Z0-9+&@#/%=~_\|]$` | The location of the SAPOData resource. |
| `applicationServicePath` | string | yes | length 0..512; pattern `^\S+$` | The application path to catalog service. |
| `portNumber` | integer | yes | range 1..65535 | The port number of the SAPOData instance. |
| `clientNumber` | string | yes | length 3..3; pattern `^\d{3}$` | The client number for the client creating the connection. |
| `logonLanguage` | string | no | length 0..2; pattern `^[a-zA-Z0-9_]*$` | The logon language of SAPOData instance. |
| `privateLinkServiceName` | string | no | length 0..512; pattern `^$\|com.amazonaws.vpce.[\w/!:@#.\-]+$` | The SAPOData Private Link service name to be used for private data transfers. |
| `oAuthProperties` | [OAuthProperties](shapes-1.md#oauthproperties) | no |  | The SAPOData OAuth properties required for OAuth type authentication. |
| `disableSSO` | boolean | no | model default `false` | If you set this parameter to `true`, Amazon AppFlow bypasses the single sign-on (SSO) settings in your SAP account when it accesses your SAP OData instance.<br>Whether you need this option depends on the types of credentials that you applied to your SAP OData connection profile. If your profile uses basic authentication credentials, SAP SSO can prevent Amazon AppFlow from connecting to your account with your username and password. In this case, bypassing SSO makes it possible for Amazon AppFlow to connect successfully. However, if your profile uses OAuth credentials, this parameter has no affect. |

### SAPODataMetadata

- Kind: structure
- The connector metadata specific to SAPOData.

(no members)

### SAPODataPaginationConfig

- Kind: structure
- Sets the page size for each concurrent process that transfers OData records from your SAP instance. A concurrent process is query that retrieves a batch of records as part of a flow run. Amazon AppFlow can run multiple concurrent processes in parallel to transfer data faster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxPageSize` | integer | yes | range 1..10000 | The maximum number of records that Amazon AppFlow receives in each page of the response from your SAP application. For transfers of OData records, the maximum page size is 3,000. For transfers of data that comes from an ODP provider, the maximum page size is 10,000. |

### SAPODataParallelismConfig

- Kind: structure
- Sets the number of concurrent processes that transfer OData records from your SAP instance. A concurrent process is query that retrieves a batch of records as part of a flow run. Amazon AppFlow can run multiple concurrent processes in parallel to transfer data faster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxParallelism` | integer | yes | range 1..10 | The maximum number of processes that Amazon AppFlow runs at the same time when it retrieves your data from your SAP application. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appflow/service/2020-08-23/appflow-2020-08-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
