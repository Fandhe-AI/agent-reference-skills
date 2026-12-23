---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/appsync/service/2017-07-25/appsync-2017-07-25.json
---

# AWS AppSync data types (appsync)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `appsync`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/appsync/service/2017-07-25/appsync-2017-07-25.json#L2155-L2165 (shape `AuthorizationType`, lines 2155-2165 of the model file, verbatim):

```json
    "com.amazonaws.appsync#AuthorizationType": {
      "type": "enum",
      "members": {
        "AWS_IAM": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "AWS_IAM"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have access to perform this operation on this resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AdditionalAuthenticationProvider

- Kind: structure
- Describes an additional authentication provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | The authentication type: API key, Identity and Access Management (IAM), OpenID Connect (OIDC), Amazon Cognito user pools, or Lambda. |
| `openIDConnectConfig` | [OpenIDConnectConfig](shapes-1.md#openidconnectconfig) | no |  | The OIDC configuration. |
| `userPoolConfig` | [CognitoUserPoolConfig](shapes-1.md#cognitouserpoolconfig) | no |  | The Amazon Cognito user pool configuration. |
| `lambdaAuthorizerConfig` | [LambdaAuthorizerConfig](shapes-1.md#lambdaauthorizerconfig) | no |  | Configuration for Lambda function authorization. |

### Api

- Kind: structure
- Describes an AppSync API. You can use `Api` for an AppSync API with your preferred configuration, such as an Event API that provides real-time message publishing and message subscriptions over WebSockets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiId` | string | no |  | The `Api` ID. |
| `name` | string | no | length 1..50; pattern `^[A-Za-z0-9_\-\ ]+$` | The name of the `Api`. |
| `ownerContact` | string | no | length 0..250; pattern `^[A-Za-z0-9_\-\ \.]+$` | The owner contact information for the `Api` |
| `tags` | map<string, string> | no | length 1..50 |  |
| `dns` | map<string, string> | no |  | The DNS records for the API. This will include an HTTP and a real-time endpoint. |
| `apiArn` | string | no |  | The Amazon Resource Name (ARN) for the `Api`. |
| `created` | timestamp | no |  | The date and time that the `Api` was created. |
| `xrayEnabled` | boolean | no | model default `false` | A flag indicating whether to use X-Ray tracing for this `Api`. |
| `wafWebAclArn` | string | no |  | The Amazon Resource Name (ARN) of the WAF web access control list (web ACL) associated with this `Api`, if one exists. |
| `eventConfig` | [EventConfig](shapes-1.md#eventconfig) | no |  | The Event API configuration. This includes the default authorization configuration for connecting, publishing, and subscribing to an Event API. |

### ApiAssociation

- Kind: structure
- Describes an `ApiAssociation` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no | length 1..253; pattern `^(\*[\w\d-]*\.)?([\w\d-]+\.)+[\w\d-]+$` | The domain name. |
| `apiId` | string | no |  | The API ID. |
| `associationStatus` | [AssociationStatus](shapes-1.md#associationstatus) | no |  | Identifies the status of an association.<br>- PROCESSING: The API association is being created. You cannot modify association requests during processing.<br>- SUCCESS: The API association was successful. You can modify associations after success.<br>- FAILED: The API association has failed. You can modify associations after failure. |
| `deploymentDetail` | string | no |  | Details about the last deployment status. |

### ApiCache

- Kind: structure
- The `ApiCache` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ttl` | long | no | model default `0` | TTL in seconds for cache entries.<br>Valid values are 1–3,600 seconds. |
| `apiCachingBehavior` | [ApiCachingBehavior](shapes-1.md#apicachingbehavior) | no |  | Caching behavior.<br>- FULL_REQUEST_CACHING: All requests from the same user are cached. Individual resolvers are automatically cached. All API calls will try to return responses from the cache.<br>- PER_RESOLVER_CACHING: Individual resolvers that you specify are cached.<br>- OPERATION_LEVEL_CACHING: Full requests are cached together and returned without executing resolvers. |
| `transitEncryptionEnabled` | boolean | no | model default `false` | Transit encryption flag when connecting to cache. You cannot update this setting after creation. |
| `atRestEncryptionEnabled` | boolean | no | model default `false` | At-rest encryption flag for cache. You cannot update this setting after creation. |
| `type` | [ApiCacheType](shapes-1.md#apicachetype) | no |  | The cache instance type. Valid values are<br>- `SMALL`<br>- `MEDIUM`<br>- `LARGE`<br>- `XLARGE`<br>- `LARGE_2X`<br>- `LARGE_4X`<br>- `LARGE_8X` (not available in all regions)<br>- `LARGE_12X`<br>Historically, instance types were identified by an EC2-style value. As of July 2020, this is deprecated, and the generic identifiers above should be used.<br>The following legacy instance types are available, but their use is discouraged:<br>- T2_SMALL: A t2.small instance type.<br>- T2_MEDIUM: A t2.medium instance type.<br>- R4_LARGE: A r4.large instance type.<br>- R4_XLARGE: A r4.xlarge instance type.<br>- R4_2XLARGE: A r4.2xlarge instance type.<br>- R4_4XLARGE: A r4.4xlarge instance type.<br>- R4_8XLARGE: A r4.8xlarge instance type. |
| `status` | [ApiCacheStatus](shapes-1.md#apicachestatus) | no |  | The cache instance status.<br>- AVAILABLE: The instance is available for use.<br>- CREATING: The instance is currently creating.<br>- DELETING: The instance is currently deleting.<br>- MODIFYING: The instance is currently modifying.<br>- FAILED: The instance has failed creation. |
| `healthMetricsConfig` | [CacheHealthMetricsConfig](shapes-1.md#cachehealthmetricsconfig) | no |  | Controls how cache health metrics will be emitted to CloudWatch. Cache health metrics include:<br>- NetworkBandwidthOutAllowanceExceeded: The network packets dropped because the throughput exceeded the aggregated bandwidth limit. This is useful for diagnosing bottlenecks in a cache configuration.<br>- EngineCPUUtilization: The CPU utilization (percentage) allocated to the Redis process. This is useful for diagnosing bottlenecks in a cache configuration.<br>Metrics will be recorded by API ID. You can set the value to `ENABLED` or `DISABLED`. |

### ApiCacheStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `CREATING` |  |
| `DELETING` |  |
| `MODIFYING` |  |
| `FAILED` |  |

### ApiCacheType

- Kind: enum

| Value | Description |
|---|---|
| `T2_SMALL` |  |
| `T2_MEDIUM` |  |
| `R4_LARGE` |  |
| `R4_XLARGE` |  |
| `R4_2XLARGE` |  |
| `R4_4XLARGE` |  |
| `R4_8XLARGE` |  |
| `SMALL` |  |
| `MEDIUM` |  |
| `LARGE` |  |
| `XLARGE` |  |
| `LARGE_2X` |  |
| `LARGE_4X` |  |
| `LARGE_8X` |  |
| `LARGE_12X` |  |

### ApiCachingBehavior

- Kind: enum

| Value | Description |
|---|---|
| `FULL_REQUEST_CACHING` |  |
| `PER_RESOLVER_CACHING` |  |
| `OPERATION_LEVEL_CACHING` |  |

### ApiKey

- Kind: structure
- Describes an API key.<br>Customers invoke AppSync GraphQL API operations with API keys as an identity mechanism. There are two key versions:<br>da1: We introduced this version at launch in November 2017. These keys always expire after 7 days. Amazon DynamoDB TTL manages key expiration. These keys ceased to be valid after February 21, 2018, and they should no longer be used.<br>- `ListApiKeys` returns the expiration time in milliseconds.<br>- `CreateApiKey` returns the expiration time in milliseconds.<br>- `UpdateApiKey` is not available for this key version.<br>- `DeleteApiKey` deletes the item from the table.<br>- Expiration is stored in DynamoDB as milliseconds. This results in a bug where keys are not automatically deleted because DynamoDB expects the TTL to be stored in seconds. As a one-time action, we deleted these keys from the table on February 21, 2018.<br>da2: We introduced this version in February 2018 when AppSync added support to extend key expiration.<br>- `ListApiKeys` returns the expiration time and deletion time in seconds.<br>- `CreateApiKey` returns the expiration time and deletion time in seconds and accepts a user-provided expiration time in seconds.<br>- `UpdateApiKey` returns the expiration time and and deletion time in seconds and accepts a user-provided expiration time in seconds. Expired API keys are kept for 60 days after the expiration time. You can update the key expiration time as long as the key isn't deleted.<br>- `DeleteApiKey` deletes the item from the table.<br>- Expiration is stored in DynamoDB as seconds. After the expiration time, using the key to authenticate will fail. However, you can reinstate the key before deletion.<br>- Deletion is stored in DynamoDB as seconds. The key is deleted after deletion time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The API key ID. |
| `description` | string | no |  | A description of the purpose of the API key. |
| `expires` | long | no | model default `0` | The time after which the API key expires. The date is represented as seconds since the epoch, rounded down to the nearest hour. |
| `deletes` | long | no | model default `0` | The time after which the API key is deleted. The date is represented as seconds since the epoch, rounded down to the nearest hour. |

### ApiKeyLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The API key exceeded a limit. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ApiKeyValidityOutOfBoundsException

- Kind: structure (error, client, HTTP 400)
- The API key expiration must be set to a value between 1 and 365 days from creation (for `CreateApiKey`) or from update (for `UpdateApiKey`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ApiLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The GraphQL API exceeded a limit. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AppSyncRuntime

- Kind: structure
- Describes a runtime used by an Amazon Web Services AppSync pipeline resolver or Amazon Web Services AppSync function. Specifies the name and version of the runtime to use. Note that if a runtime is specified, code must also be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [RuntimeName](shapes-1.md#runtimename) | yes |  | The `name` of the runtime to use. Currently, the only allowed value is `APPSYNC_JS`. |
| `runtimeVersion` | string | yes |  | The `version` of the runtime to use. Currently, the only allowed version is `1.0.0`. |

### AssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROCESSING` |  |
| `FAILED` |  |
| `SUCCESS` |  |

### AuthMode

- Kind: structure
- Describes an authorization configuration. Use `AuthMode` to specify the publishing and subscription authorization configuration for an Event API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authType` | [AuthenticationType](shapes-1.md#authenticationtype) | yes |  | The authorization type. |

### AuthProvider

- Kind: structure
- Describes an authorization provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authType` | [AuthenticationType](shapes-1.md#authenticationtype) | yes |  | The authorization type. |
| `cognitoConfig` | [CognitoConfig](shapes-1.md#cognitoconfig) | no |  | Describes an Amazon Cognito user pool configuration. |
| `openIDConnectConfig` | [OpenIDConnectConfig](shapes-1.md#openidconnectconfig) | no |  |  |
| `lambdaAuthorizerConfig` | [LambdaAuthorizerConfig](shapes-1.md#lambdaauthorizerconfig) | no |  |  |

### AuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `API_KEY` |  |
| `AWS_IAM` |  |
| `AMAZON_COGNITO_USER_POOLS` |  |
| `OPENID_CONNECT` |  |
| `AWS_LAMBDA` |  |

### AuthorizationConfig

- Kind: structure
- The authorization configuration in case the HTTP endpoint requires authorization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationType` | [AuthorizationType](shapes-1.md#authorizationtype) | yes |  | The authorization type that the HTTP endpoint requires.<br>- AWS_IAM: The authorization type is Signature Version 4 (SigV4). |
| `awsIamConfig` | [AwsIamConfig](shapes-1.md#awsiamconfig) | no |  | The Identity and Access Management (IAM) settings. |

### AuthorizationType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_IAM` |  |

### AwsIamConfig

- Kind: structure
- The Identity and Access Management (IAM) configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signingRegion` | string | no |  | The signing Amazon Web Services Region for IAM authorization. |
| `signingServiceName` | string | no |  | The signing service name for IAM authorization. |

### BadRequestDetail

- Kind: structure
- Provides further details for the reason behind the bad request. For reason type `CODE_ERROR`, the detail will contain a list of code errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeErrors` | list<[CodeError](shapes-1.md#codeerror)> | no |  | Contains the list of errors in the request. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request is not well formed. For example, a value is invalid or a required field is missing. Check the field values, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `reason` | [BadRequestReason](shapes-1.md#badrequestreason) | no |  |  |
| `detail` | [BadRequestDetail](shapes-1.md#badrequestdetail) | no |  |  |

### BadRequestReason

- Kind: enum
- Provides context for the cause of the bad request. The only supported value is `CODE_ERROR`.

| Value | Description |
|---|---|
| `CODE_ERROR` |  |

### CacheHealthMetricsConfig

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### CachingConfig

- Kind: structure
- The caching configuration for a resolver that has caching activated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ttl` | long | yes | model default `0` | The TTL in seconds for a resolver that has caching activated.<br>Valid values are 1–3,600 seconds. |
| `cachingKeys` | list<string> | no |  | The caching keys for a resolver that has caching activated.<br>Valid values are entries from the `$context.arguments`, `$context.source`, and `$context.identity` maps. |

### ChannelNamespace

- Kind: structure
- Describes a channel namespace associated with an `Api`. The `ChannelNamespace` contains the definitions for code handlers for the `Api`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiId` | string | no |  | The `Api` ID. |
| `name` | string | no | length 1..50; pattern `^([A-Za-z0-9](?:[A-Za-z0-9\-]{0,48}[A-Za-z0-9])?)$` | The name of the channel namespace. This name must be unique within the `Api`. |
| `subscribeAuthModes` | list<[AuthMode](shapes-1.md#authmode)> | no |  | The authorization mode to use for subscribing to messages on the channel namespace. This configuration overrides the default `Api`authorization configuration. |
| `publishAuthModes` | list<[AuthMode](shapes-1.md#authmode)> | no |  | The authorization mode to use for publishing messages on the channel namespace. This configuration overrides the default `Api`authorization configuration. |
| `codeHandlers` | string | no | length 1..32768 | The event handler functions that run custom business logic to process published events and subscribe requests. |
| `tags` | map<string, string> | no | length 1..50 |  |
| `channelNamespaceArn` | string | no |  | The Amazon Resource Name (ARN) for the `ChannelNamespace`. |
| `created` | timestamp | no |  | The date and time that the `ChannelNamespace` was created. |
| `lastModified` | timestamp | no |  | The date and time that the `ChannelNamespace` was last changed. |
| `handlerConfigs` | [HandlerConfigs](shapes-1.md#handlerconfigs) | no |  | The configuration for the `OnPublish` and `OnSubscribe` handlers. |

### CodeError

- Kind: structure
- Describes an AppSync error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorType` | string | no |  | The type of code error.<br>Examples include, but aren't limited to: `LINT_ERROR`, `PARSER_ERROR`. |
| `value` | string | no |  | A user presentable error.<br>Examples include, but aren't limited to: `Parsing error: Unterminated string literal`. |
| `location` | [CodeErrorLocation](shapes-1.md#codeerrorlocation) | no |  | The line, column, and span location of the error in the code. |

### CodeErrorLocation

- Kind: structure
- Describes the location of the error in a code sample.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `line` | integer | no | model default `0` | The line number in the code. Defaults to `0` if unknown. |
| `column` | integer | no | model default `0` | The column number in the code. Defaults to `0` if unknown. |
| `span` | integer | no | model default `0` | The span/length of the error. Defaults to `-1` if unknown. |

### CognitoConfig

- Kind: structure
- Describes an Amazon Cognito configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userPoolId` | string | yes |  | The user pool ID. |
| `awsRegion` | string | yes |  | The Amazon Web Services Region in which the user pool was created. |
| `appIdClientRegex` | string | no |  | A regular expression for validating the incoming Amazon Cognito user pool app client ID. If this value isn't set, no filtering is applied. |

### CognitoUserPoolConfig

- Kind: structure
- Describes an Amazon Cognito user pool configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userPoolId` | string | yes |  | The user pool ID. |
| `awsRegion` | string | yes |  | The Amazon Web Services Region in which the user pool was created. |
| `appIdClientRegex` | string | no |  | A regular expression for validating the incoming Amazon Cognito user pool app client ID. If this value isn't set, no filtering is applied. |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 409)
- Another modification is in progress at this time and it must complete before you can make your change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConflictDetectionType

- Kind: enum

| Value | Description |
|---|---|
| `VERSION` |  |
| `NONE` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A conflict with a previous successful update is detected. This typically occurs when the previous update did not have time to propagate before the next update was made. A retry (with appropriate backoff logic) is the recommended response to this exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConflictHandlerType

- Kind: enum

| Value | Description |
|---|---|
| `OPTIMISTIC_CONCURRENCY` |  |
| `LAMBDA` |  |
| `AUTOMERGE` |  |
| `NONE` |  |

### DataSource

- Kind: structure
- Describes a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSourceArn` | string | no |  | The data source Amazon Resource Name (ARN). |
| `name` | string | no | length 1..65536; pattern `^[_A-Za-z][_0-9A-Za-z]*$` | The name of the data source. |
| `description` | string | no |  | The description of the data source. |
| `type` | [DataSourceType](shapes-1.md#datasourcetype) | no |  | The type of the data source.<br>- AWS_LAMBDA: The data source is an Lambda function.<br>- AMAZON_DYNAMODB: The data source is an Amazon DynamoDB table.<br>- AMAZON_ELASTICSEARCH: The data source is an Amazon OpenSearch Service domain.<br>- AMAZON_OPENSEARCH_SERVICE: The data source is an Amazon OpenSearch Service domain.<br>- AMAZON_EVENTBRIDGE: The data source is an Amazon EventBridge configuration.<br>- AMAZON_BEDROCK_RUNTIME: The data source is the Amazon Bedrock runtime.<br>- NONE: There is no data source. Use this type when you want to invoke a GraphQL operation without connecting to a data source, such as when you're performing data transformation with resolvers or invoking a subscription from a mutation.<br>- HTTP: The data source is an HTTP endpoint.<br>- RELATIONAL_DATABASE: The data source is a relational database. |
| `serviceRoleArn` | string | no |  | The Identity and Access Management (IAM) service role Amazon Resource Name (ARN) for the data source. The system assumes this role when accessing the data source. |
| `dynamodbConfig` | [DynamodbDataSourceConfig](shapes-1.md#dynamodbdatasourceconfig) | no |  | DynamoDB settings. |
| `lambdaConfig` | [LambdaDataSourceConfig](shapes-1.md#lambdadatasourceconfig) | no |  | Lambda settings. |
| `elasticsearchConfig` | [ElasticsearchDataSourceConfig](shapes-1.md#elasticsearchdatasourceconfig) | no |  | Amazon OpenSearch Service settings. |
| `openSearchServiceConfig` | [OpenSearchServiceDataSourceConfig](shapes-1.md#opensearchservicedatasourceconfig) | no |  | Amazon OpenSearch Service settings. |
| `httpConfig` | [HttpDataSourceConfig](shapes-1.md#httpdatasourceconfig) | no |  | HTTP endpoint settings. |
| `relationalDatabaseConfig` | [RelationalDatabaseDataSourceConfig](shapes-1.md#relationaldatabasedatasourceconfig) | no |  | Relational database settings. |
| `eventBridgeConfig` | [EventBridgeDataSourceConfig](shapes-1.md#eventbridgedatasourceconfig) | no |  | Amazon EventBridge settings. |
| `metricsConfig` | [DataSourceLevelMetricsConfig](shapes-1.md#datasourcelevelmetricsconfig) | no |  | Enables or disables enhanced data source metrics for specified data sources. Note that `metricsConfig` won't be used unless the `dataSourceLevelMetricsBehavior` value is set to `PER_DATA_SOURCE_METRICS`. If the `dataSourceLevelMetricsBehavior` is set to `FULL_REQUEST_DATA_SOURCE_METRICS` instead, `metricsConfig` will be ignored. However, you can still set its value.<br>`metricsConfig` can be `ENABLED` or `DISABLED`. |

### DataSourceIntrospectionModel

- Kind: structure
- Contains the introspected data that was retrieved from the data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the model. For example, this could be the name of a single table in a database. |
| `fields` | list<[DataSourceIntrospectionModelField](shapes-1.md#datasourceintrospectionmodelfield)> | no |  | The `DataSourceIntrospectionModelField` object data. |
| `primaryKey` | [DataSourceIntrospectionModelIndex](shapes-1.md#datasourceintrospectionmodelindex) | no |  | The primary key stored as a `DataSourceIntrospectionModelIndex` object. |
| `indexes` | list<[DataSourceIntrospectionModelIndex](shapes-1.md#datasourceintrospectionmodelindex)> | no |  | The array of `DataSourceIntrospectionModelIndex` objects. |
| `sdl` | string | no |  | Contains the output of the SDL that was generated from the introspected types. This is controlled by the `includeModelsSDL` parameter of the `GetDataSourceIntrospection` operation. |

### DataSourceIntrospectionModelField

- Kind: structure
- Represents the fields that were retrieved from the introspected data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the field that was retrieved from the introspected data. |
| `type` | [DataSourceIntrospectionModelFieldType](shapes-1.md#datasourceintrospectionmodelfieldtype) | no |  | The `DataSourceIntrospectionModelFieldType` object data. |
| `length` | long | no | model default `0` | The length value of the introspected field. |

### DataSourceIntrospectionModelFieldType

- Kind: structure
- Represents the type data for each field retrieved from the introspection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kind` | string | no |  | Specifies the classification of data. For example, this could be set to values like `Scalar` or `NonNull` to indicate a fundamental property of the field.<br>Valid values include:<br>- `Scalar`: Indicates the value is a primitive type (scalar).<br>- `NonNull`: Indicates the field cannot be `null`.<br>- `List`: Indicates the field contains a list. |
| `name` | string | no |  | The name of the data type that represents the field. For example, `String` is a valid `name` value. |
| `type` | [DataSourceIntrospectionModelFieldType](shapes-1.md#datasourceintrospectionmodelfieldtype) | no |  | The `DataSourceIntrospectionModelFieldType` object data. The `type` is only present if `DataSourceIntrospectionModelFieldType.kind` is set to `NonNull` or `List`.<br>The `type` typically contains its own `kind` and `name` fields to represent the actual type data. For instance, `type` could contain a `kind` value of `Scalar` with a `name` value of `String`. The values `Scalar` and `String` will be collectively stored in the `values` field. |
| `values` | list<string> | no |  | The values of the `type` field. This field represents the AppSync data type equivalent of the introspected field. |

### DataSourceIntrospectionModelIndex

- Kind: structure
- The index that was retrieved from the introspected data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the index. |
| `fields` | list<string> | no |  | The fields of the index. |

### DataSourceIntrospectionResult

- Kind: structure
- Represents the output of a `DataSourceIntrospectionResult`. This is the populated result of a `GetDataSourceIntrospection` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `models` | list<[DataSourceIntrospectionModel](shapes-1.md#datasourceintrospectionmodel)> | no |  | The array of `DataSourceIntrospectionModel` objects. |
| `nextToken` | string | no | length 1..65536; pattern `^[\S]+$` | Determines the number of types to be returned in a single response before paginating. This value is typically taken from `nextToken` value from the previous response. |

### DataSourceIntrospectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROCESSING` |  |
| `FAILED` |  |
| `SUCCESS` |  |

### DataSourceLevelMetricsBehavior

- Kind: enum

| Value | Description |
|---|---|
| `FULL_REQUEST_DATA_SOURCE_METRICS` |  |
| `PER_DATA_SOURCE_METRICS` |  |

### DataSourceLevelMetricsConfig

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DataSourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_LAMBDA` |  |
| `AMAZON_DYNAMODB` |  |
| `AMAZON_ELASTICSEARCH` |  |
| `NONE` |  |
| `HTTP` |  |
| `RELATIONAL_DATABASE` |  |
| `AMAZON_OPENSEARCH_SERVICE` |  |
| `AMAZON_EVENTBRIDGE` |  |
| `AMAZON_BEDROCK_RUNTIME` |  |

### DefaultAction

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### DeltaSyncConfig

- Kind: structure
- Describes a Delta Sync configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseTableTTL` | long | no | model default `0` | The number of minutes that an Item is stored in the data source. |
| `deltaSyncTableName` | string | no |  | The Delta Sync table name. |
| `deltaSyncTableTTL` | long | no | model default `0` | The number of minutes that a Delta Sync log entry is stored in the Delta Sync table. |

### DomainNameConfig

- Kind: structure
- Describes a configuration for a custom domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no | length 1..253; pattern `^(\*[\w\d-]*\.)?([\w\d-]+\.)+[\w\d-]+$` | The domain name. |
| `description` | string | no | length 0..255; pattern `^.*$` | A description of the `DomainName` configuration. |
| `certificateArn` | string | no | length 20..2048; pattern `^arn:[a-z-]*:(acm\|iam):[a-z0-9-]*:\d{12}:(certificate\|server-certificate)/[0-9A-Za-z_/-]*$` | The Amazon Resource Name (ARN) of the certificate. This can be an Certificate Manager (ACM) certificate or an Identity and Access Management (IAM) server certificate. |
| `appsyncDomainName` | string | no |  | The domain name that AppSync provides. |
| `hostedZoneId` | string | no |  | The ID of your Amazon Route 53 hosted zone. |
| `tags` | map<string, string> | no | length 1..50 |  |
| `domainNameArn` | string | no |  | The Amazon Resource Name (ARN) of the domain name. |

### DynamodbDataSourceConfig

- Kind: structure
- Describes an Amazon DynamoDB data source configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tableName` | string | yes |  | The table name. |
| `awsRegion` | string | yes |  | The Amazon Web Services Region. |
| `useCallerCredentials` | boolean | no | model default `false` | Set to TRUE to use Amazon Cognito credentials with this data source. |
| `deltaSyncConfig` | [DeltaSyncConfig](shapes-1.md#deltasyncconfig) | no |  | The `DeltaSyncConfig` for a versioned data source. |
| `versioned` | boolean | no | model default `false` | Set to TRUE to use Conflict Detection and Resolution with this data source. |

### ElasticsearchDataSourceConfig

- Kind: structure
- Describes an OpenSearch data source configuration.<br>As of September 2021, Amazon Elasticsearch service is Amazon OpenSearch Service. This configuration is deprecated. For new data sources, use OpenSearchServiceDataSourceConfig to specify an OpenSearch data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | yes |  | The endpoint. |
| `awsRegion` | string | yes |  | The Amazon Web Services Region. |

### EnhancedMetricsConfig

- Kind: structure
- Enables and controls the enhanced metrics feature. Enhanced metrics emit granular data on API usage and performance such as AppSync request and error counts, latency, and cache hits/misses. All enhanced metric data is sent to your CloudWatch account, and you can configure the types of data that will be sent.<br>Enhanced metrics can be configured at the resolver, data source, and operation levels. `EnhancedMetricsConfig` contains three required parameters, each controlling one of these categories:<br>- `resolverLevelMetricsBehavior`: Controls how resolver metrics will be emitted to CloudWatch. Resolver metrics include:<br>- GraphQL errors: The number of GraphQL errors that occurred.<br>- Requests: The number of invocations that occurred during a request.<br>- Latency: The time to complete a resolver invocation.<br>- Cache hits: The number of cache hits during a request.<br>- Cache misses: The number of cache misses during a request.<br>These metrics can be emitted to CloudWatch per resolver or for all resolvers in the request. Metrics will be recorded by API ID and resolver name. `resolverLevelMetricsBehavior` accepts one of these values at a time:<br>- `FULL_REQUEST_RESOLVER_METRICS`: Records and emits metric data for all resolvers in the request.<br>- `PER_RESOLVER_METRICS`: Records and emits metric data for resolvers that have the `metricsConfig` value set to `ENABLED`.<br>- `dataSourceLevelMetricsBehavior`: Controls how data source metrics will be emitted to CloudWatch. Data source metrics include:<br>- Requests: The number of invocations that occured during a request.<br>- Latency: The time to complete a data source invocation.<br>- Errors: The number of errors that occurred during a data source invocation.<br>These metrics can be emitted to CloudWatch per data source or for all data sources in the request. Metrics will be recorded by API ID and data source name. `dataSourceLevelMetricsBehavior` accepts one of these values at a time:<br>- `FULL_REQUEST_DATA_SOURCE_METRICS`: Records and emits metric data for all data sources in the request.<br>- `PER_DATA_SOURCE_METRICS`: Records and emits metric data for data sources that have the `metricsConfig` value set to `ENABLED`.<br>- `operationLevelMetricsConfig`: Controls how operation metrics will be emitted to CloudWatch. Operation metrics include:<br>- Requests: The number of times a specified GraphQL operation was called.<br>- GraphQL errors: The number of GraphQL errors that occurred during a specified GraphQL operation.<br>Metrics will be recorded by API ID and operation name. You can set the value to `ENABLED` or `DISABLED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resolverLevelMetricsBehavior` | [ResolverLevelMetricsBehavior](shapes-1.md#resolverlevelmetricsbehavior) | yes |  | Controls how resolver metrics will be emitted to CloudWatch. Resolver metrics include:<br>- GraphQL errors: The number of GraphQL errors that occurred.<br>- Requests: The number of invocations that occurred during a request.<br>- Latency: The time to complete a resolver invocation.<br>- Cache hits: The number of cache hits during a request.<br>- Cache misses: The number of cache misses during a request.<br>These metrics can be emitted to CloudWatch per resolver or for all resolvers in the request. Metrics will be recorded by API ID and resolver name. `resolverLevelMetricsBehavior` accepts one of these values at a time:<br>- `FULL_REQUEST_RESOLVER_METRICS`: Records and emits metric data for all resolvers in the request.<br>- `PER_RESOLVER_METRICS`: Records and emits metric data for resolvers that have the `metricsConfig` value set to `ENABLED`. |
| `dataSourceLevelMetricsBehavior` | [DataSourceLevelMetricsBehavior](shapes-1.md#datasourcelevelmetricsbehavior) | yes |  | Controls how data source metrics will be emitted to CloudWatch. Data source metrics include:<br>- Requests: The number of invocations that occured during a request.<br>- Latency: The time to complete a data source invocation.<br>- Errors: The number of errors that occurred during a data source invocation.<br>These metrics can be emitted to CloudWatch per data source or for all data sources in the request. Metrics will be recorded by API ID and data source name. `dataSourceLevelMetricsBehavior` accepts one of these values at a time:<br>- `FULL_REQUEST_DATA_SOURCE_METRICS`: Records and emits metric data for all data sources in the request.<br>- `PER_DATA_SOURCE_METRICS`: Records and emits metric data for data sources that have the `metricsConfig` value set to `ENABLED`. |
| `operationLevelMetricsConfig` | [OperationLevelMetricsConfig](shapes-1.md#operationlevelmetricsconfig) | yes |  | Controls how operation metrics will be emitted to CloudWatch. Operation metrics include:<br>- Requests: The number of times a specified GraphQL operation was called.<br>- GraphQL errors: The number of GraphQL errors that occurred during a specified GraphQL operation.<br>Metrics will be recorded by API ID and operation name. You can set the value to `ENABLED` or `DISABLED`. |

### ErrorDetail

- Kind: structure
- Contains the list of errors generated. When using JavaScript, this will apply to the request or response function evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error payload. |

### EvaluateCodeErrorDetail

- Kind: structure
- Contains the list of errors from a code evaluation response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error payload. |
| `codeErrors` | list<[CodeError](shapes-1.md#codeerror)> | no |  | Contains the list of `CodeError` objects. |

### EventBridgeDataSourceConfig

- Kind: structure
- Describes an Amazon EventBridge bus data source configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventBusArn` | string | yes |  | The ARN of the event bus. For more information about event buses, see [Amazon EventBridge event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus.html). |

### EventConfig

- Kind: structure
- Describes the authorization configuration for connections, message publishing, message subscriptions, and logging for an Event API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authProviders` | list<[AuthProvider](shapes-1.md#authprovider)> | yes |  | A list of authorization providers. |
| `connectionAuthModes` | list<[AuthMode](shapes-1.md#authmode)> | yes |  | A list of valid authorization modes for the Event API connections. |
| `defaultPublishAuthModes` | list<[AuthMode](shapes-1.md#authmode)> | yes |  | A list of valid authorization modes for the Event API publishing. |
| `defaultSubscribeAuthModes` | list<[AuthMode](shapes-1.md#authmode)> | yes |  | A list of valid authorization modes for the Event API subscriptions. |
| `logConfig` | [EventLogConfig](shapes-1.md#eventlogconfig) | no |  | The CloudWatch Logs configuration for the Event API. |

### EventLogConfig

- Kind: structure
- Describes the CloudWatch Logs configuration for the Event API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logLevel` | [EventLogLevel](shapes-1.md#eventloglevel) | yes |  | The type of information to log for the Event API. |
| `cloudWatchLogsRoleArn` | string | yes |  | The IAM service role that AppSync assumes to publish CloudWatch Logs in your account. |

### EventLogLevel

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `ERROR` |  |
| `ALL` |  |
| `INFO` |  |
| `DEBUG` |  |

### FieldLogLevel

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `ERROR` |  |
| `ALL` |  |
| `INFO` |  |
| `DEBUG` |  |

### FunctionConfiguration

- Kind: structure
- A function is a reusable entity. You can use multiple functions to compose the resolver logic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionId` | string | no |  | A unique ID representing the `Function` object. |
| `functionArn` | string | no |  | The Amazon Resource Name (ARN) of the `Function` object. |
| `name` | string | no | length 1..65536; pattern `^[_A-Za-z][_0-9A-Za-z]*$` | The name of the `Function` object. |
| `description` | string | no |  | The `Function` description. |
| `dataSourceName` | string | no | length 1..65536; pattern `^[_A-Za-z][_0-9A-Za-z]*$` | The name of the `DataSource`. |
| `requestMappingTemplate` | string | no | length 1..65536; pattern `^.*$` | The `Function` request mapping template. Functions support only the 2018-05-29 version of the request mapping template. |
| `responseMappingTemplate` | string | no | length 1..65536; pattern `^.*$` | The `Function` response mapping template. |
| `functionVersion` | string | no |  | The version of the request mapping template. Currently, only the 2018-05-29 version of the template is supported. |
| `syncConfig` | [SyncConfig](shapes-1.md#syncconfig) | no |  |  |
| `maxBatchSize` | integer | no | range 0..2000; model default `0` | The maximum batching size for a resolver. |
| `runtime` | [AppSyncRuntime](shapes-1.md#appsyncruntime) | no |  |  |
| `code` | string | no | length 1..32768 | The `function` code that contains the request and response functions. When code is used, the `runtime` is required. The `runtime` value must be `APPSYNC_JS`. |

### GraphQLApiIntrospectionConfig

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### GraphQLApiType

- Kind: enum

| Value | Description |
|---|---|
| `GRAPHQL` |  |
| `MERGED` |  |

### GraphQLApiVisibility

- Kind: enum

| Value | Description |
|---|---|
| `GLOBAL` |  |
| `PRIVATE` |  |

### GraphQLSchemaException

- Kind: structure (error, client, HTTP 400)
- The GraphQL schema is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GraphqlApi

- Kind: structure
- Describes a GraphQL API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..65536; pattern `^[_A-Za-z][_0-9A-Za-z]*$` | The API name. |
| `apiId` | string | no |  | The API ID. |
| `authenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | The authentication type. |
| `logConfig` | [LogConfig](shapes-1.md#logconfig) | no |  | The Amazon CloudWatch Logs configuration. |
| `userPoolConfig` | [UserPoolConfig](shapes-1.md#userpoolconfig) | no |  | The Amazon Cognito user pool configuration. |
| `openIDConnectConfig` | [OpenIDConnectConfig](shapes-1.md#openidconnectconfig) | no |  | The OpenID Connect configuration. |
| `arn` | string | no |  | The Amazon Resource Name (ARN). |
| `uris` | map<string, string> | no |  | The URIs. |
| `tags` | map<string, string> | no | length 1..50 | The tags. |
| `additionalAuthenticationProviders` | list<[AdditionalAuthenticationProvider](shapes-1.md#additionalauthenticationprovider)> | no |  | A list of additional authentication providers for the `GraphqlApi` API. |
| `xrayEnabled` | boolean | no | model default `false` | A flag indicating whether to use X-Ray tracing for this `GraphqlApi`. |
| `wafWebAclArn` | string | no |  | The ARN of the WAF access control list (ACL) associated with this `GraphqlApi`, if one exists. |
| `lambdaAuthorizerConfig` | [LambdaAuthorizerConfig](shapes-1.md#lambdaauthorizerconfig) | no |  | Configuration for Lambda function authorization. |
| `dns` | map<string, string> | no |  | The DNS records for the API. |
| `visibility` | [GraphQLApiVisibility](shapes-1.md#graphqlapivisibility) | no |  | Sets the value of the GraphQL API to public (`GLOBAL`) or private (`PRIVATE`). If no value is provided, the visibility will be set to `GLOBAL` by default. This value cannot be changed once the API has been created. |
| `apiType` | [GraphQLApiType](shapes-1.md#graphqlapitype) | no |  | The value that indicates whether the GraphQL API is a standard API (`GRAPHQL`) or merged API (`MERGED`). |
| `mergedApiExecutionRoleArn` | string | no |  | The Identity and Access Management service role ARN for a merged API. The AppSync service assumes this role on behalf of the Merged API to validate access to source APIs at runtime and to prompt the `AUTO_MERGE` to update the merged API endpoint with the source API changes automatically. |
| `owner` | string | no |  | The account owner of the GraphQL API. |
| `ownerContact` | string | no |  | The owner contact information for an API resource.<br>This field accepts any string input with a length of 0 - 256 characters. |
| `introspectionConfig` | [GraphQLApiIntrospectionConfig](shapes-1.md#graphqlapiintrospectionconfig) | no |  | Sets the value of the GraphQL API to enable (`ENABLED`) or disable (`DISABLED`) introspection. If no value is provided, the introspection configuration will be set to `ENABLED` by default. This field will produce an error if the operation attempts to use the introspection feature while this field is disabled.<br>For more information about introspection, see [GraphQL introspection](https://graphql.org/learn/introspection/). |
| `queryDepthLimit` | integer | no | range 0..75; model default `0` | The maximum depth a query can have in a single request. Depth refers to the amount of nested levels allowed in the body of query. The default value is `0` (or unspecified), which indicates there's no depth limit. If you set a limit, it can be between `1` and `75` nested levels. This field will produce a limit error if the operation falls out of bounds.<br>Note that fields can still be set to nullable or non-nullable. If a non-nullable field produces an error, the error will be thrown upwards to the first nullable field available. |
| `resolverCountLimit` | integer | no | range 0..10000; model default `0` | The maximum number of resolvers that can be invoked in a single request. The default value is `0` (or unspecified), which will set the limit to `10000`. When specified, the limit value can be between `1` and `10000`. This field will produce a limit error if the operation falls out of bounds. |
| `enhancedMetricsConfig` | [EnhancedMetricsConfig](shapes-1.md#enhancedmetricsconfig) | no |  | The `enhancedMetricsConfig` object. |

### HandlerBehavior

- Kind: enum

| Value | Description |
|---|---|
| `CODE` |  |
| `DIRECT` |  |

### HandlerConfig

- Kind: structure
- The configuration for a handler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `behavior` | [HandlerBehavior](shapes-1.md#handlerbehavior) | yes |  | The behavior for the handler. |
| `integration` | [Integration](shapes-1.md#integration) | yes |  | The integration data source configuration for the handler. |

### HandlerConfigs

- Kind: structure
- The configuration for the `OnPublish` and `OnSubscribe` handlers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `onPublish` | [HandlerConfig](shapes-1.md#handlerconfig) | no |  | The configuration for the `OnPublish` handler. |
| `onSubscribe` | [HandlerConfig](shapes-1.md#handlerconfig) | no |  | The configuration for the `OnSubscribe` handler. |

### HttpDataSourceConfig

- Kind: structure
- Describes an HTTP data source configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | no |  | The HTTP URL endpoint. You can specify either the domain name or IP, and port combination, and the URL scheme must be HTTP or HTTPS. If you don't specify the port, AppSync uses the default port 80 for the HTTP endpoint and port 443 for HTTPS endpoints. |
| `authorizationConfig` | [AuthorizationConfig](shapes-1.md#authorizationconfig) | no |  | The authorization configuration in case the HTTP endpoint requires authorization. |

### Integration

- Kind: structure
- The integration data source configuration for the handler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSourceName` | string | yes |  | The unique name of the data source that has been configured on the API. |
| `lambdaConfig` | [LambdaConfig](shapes-1.md#lambdaconfig) | no |  | The configuration for a Lambda data source. |

### InternalFailureException

- Kind: structure (error, server, HTTP 500)
- An internal AppSync error occurred. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvokeType

- Kind: enum

| Value | Description |
|---|---|
| `REQUEST_RESPONSE` |  |
| `EVENT` |  |

### LambdaAuthorizerConfig

- Kind: structure
- A `LambdaAuthorizerConfig` specifies how to authorize AppSync API access when using the `AWS_LAMBDA` authorizer mode. Be aware that an AppSync API can have only one Lambda authorizer configured at a time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizerResultTtlInSeconds` | integer | no | range 0..3600; model default `0` | The number of seconds a response should be cached for. The default is 0 seconds, which disables caching. If you don't specify a value for `authorizerResultTtlInSeconds`, the default value is used. The maximum value is one hour (3600 seconds). The Lambda function can override this by returning a `ttlOverride` key in its response. |
| `authorizerUri` | string | yes |  | The Amazon Resource Name (ARN) of the Lambda function to be called for authorization. This can be a standard Lambda ARN, a version ARN (`.../v3`), or an alias ARN.<br>Note: This Lambda function must have the following resource-based policy assigned to it. When configuring Lambda authorizers in the console, this is done for you. To use the Command Line Interface (CLI), run the following:<br>`aws lambda add-permission --function-name "arn:aws:lambda:us-east-2:111122223333:function:my-function" --statement-id "appsync" --principal appsync.amazonaws.com --action lambda:InvokeFunction` |
| `identityValidationExpression` | string | no |  | A regular expression for validation of tokens before the Lambda function is called. |

### LambdaConfig

- Kind: structure
- The configuration for a Lambda data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invokeType` | [InvokeType](shapes-1.md#invoketype) | no |  | The invocation type for a Lambda data source. |

### LambdaConflictHandlerConfig

- Kind: structure
- The `LambdaConflictHandlerConfig` object when configuring `LAMBDA` as the Conflict Handler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaConflictHandlerArn` | string | no |  | The Amazon Resource Name (ARN) for the Lambda function to use as the Conflict Handler. |

### LambdaDataSourceConfig

- Kind: structure
- Describes an Lambda data source configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaFunctionArn` | string | yes |  | The Amazon Resource Name (ARN) for the Lambda function. |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- The request exceeded a limit. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LogConfig

- Kind: structure
- The Amazon CloudWatch Logs configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldLogLevel` | [FieldLogLevel](shapes-1.md#fieldloglevel) | yes |  | The field logging level. Values can be NONE, ERROR, or ALL.<br>- NONE: No field-level logs are captured.<br>- ERROR: Logs the following information only for the fields that are in error:<br>- The error section in the server response.<br>- Field-level errors.<br>- The generated request/response functions that got resolved for error fields.<br>- ALL: The following information is logged for all fields in the query:<br>- Field-level tracing information.<br>- The generated request/response functions that got resolved for each field. |
| `cloudWatchLogsRoleArn` | string | yes |  | The service role that AppSync assumes to publish to CloudWatch logs in your account. |
| `excludeVerboseContent` | boolean | no | model default `false` | Set to TRUE to exclude sections that contain information such as headers, context, and evaluated mapping templates, regardless of logging level. |

### MergeType

- Kind: enum

| Value | Description |
|---|---|
| `MANUAL_MERGE` |  |
| `AUTO_MERGE` |  |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource specified in the request was not found. Check the resource, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OpenIDConnectConfig

- Kind: structure
- Describes an OpenID Connect (OIDC) configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuer` | string | yes |  | The issuer for the OIDC configuration. The issuer returned by discovery must exactly match the value of `iss` in the ID token. |
| `clientId` | string | no |  | The client identifier of the relying party at the OpenID identity provider. This identifier is typically obtained when the relying party is registered with the OpenID identity provider. You can specify a regular expression so that AppSync can validate against multiple client identifiers at a time. |
| `iatTTL` | long | no | model default `0` | The number of milliseconds that a token is valid after it's issued to a user. |
| `authTTL` | long | no | model default `0` | The number of milliseconds that a token is valid after being authenticated. |

### OpenSearchServiceDataSourceConfig

- Kind: structure
- Describes an OpenSearch data source configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | yes |  | The endpoint. |
| `awsRegion` | string | yes |  | The Amazon Web Services Region. |

### OperationLevelMetricsConfig

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### OutputType

- Kind: enum

| Value | Description |
|---|---|
| `SDL` |  |
| `JSON` |  |

### Ownership

- Kind: enum

| Value | Description |
|---|---|
| `CURRENT_ACCOUNT` |  |
| `OTHER_ACCOUNTS` |  |

### PipelineConfig

- Kind: structure
- The pipeline configuration for a resolver of kind `PIPELINE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functions` | list<string> | no |  | A list of `Function` objects. |

### RdsDataApiConfig

- Kind: structure
- Contains the metadata required to introspect the RDS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:[a-z-]*:rds:[a-z0-9-]*:\d{12}:cluster:[0-9A-Za-z_/-]*$` | The resource ARN of the RDS cluster. |
| `secretArn` | string | yes | length 20..2048; pattern `^arn:[a-z-]*:secretsmanager:[a-z0-9-]*:\d{12}:secret:[0-9A-Za-z_/+=.@!-]*$` | The secret's ARN that was obtained from Secrets Manager. A secret consists of secret information, the secret value, plus metadata about the secret. A secret value can be a string or binary. It typically includes the ARN, secret name and description, policies, tags, encryption key from the Key Management Service, and key rotation data. |
| `databaseName` | string | yes | length 1..128 | The name of the database in the cluster. |

### RdsHttpEndpointConfig

- Kind: structure
- The Amazon Relational Database Service (Amazon RDS) HTTP endpoint configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsRegion` | string | no |  | Amazon Web Services Region for Amazon RDS HTTP endpoint. |
| `dbClusterIdentifier` | string | no |  | Amazon RDS cluster Amazon Resource Name (ARN). |
| `databaseName` | string | no |  | Logical database name. |
| `schema` | string | no |  | Logical schema name. |
| `awsSecretStoreArn` | string | no |  | Amazon Web Services secret store Amazon Resource Name (ARN) for database credentials. |

### RelationalDatabaseDataSourceConfig

- Kind: structure
- Describes a relational database data source configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationalDatabaseSourceType` | [RelationalDatabaseSourceType](shapes-1.md#relationaldatabasesourcetype) | no |  | Source type for the relational database.<br>- RDS_HTTP_ENDPOINT: The relational database source type is an Amazon Relational Database Service (Amazon RDS) HTTP endpoint. |
| `rdsHttpEndpointConfig` | [RdsHttpEndpointConfig](shapes-1.md#rdshttpendpointconfig) | no |  | Amazon RDS HTTP endpoint settings. |

### RelationalDatabaseSourceType

- Kind: enum

| Value | Description |
|---|---|
| `RDS_HTTP_ENDPOINT` |  |

### Resolver

- Kind: structure
- Describes a resolver.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `typeName` | string | no | length 1..65536; pattern `^[_A-Za-z][_0-9A-Za-z]*$` | The resolver type name. |
| `fieldName` | string | no | length 1..65536; pattern `^[_A-Za-z][_0-9A-Za-z]*$` | The resolver field name. |
| `dataSourceName` | string | no | length 1..65536; pattern `^[_A-Za-z][_0-9A-Za-z]*$` | The resolver data source name. |
| `resolverArn` | string | no |  | The resolver Amazon Resource Name (ARN). |
| `requestMappingTemplate` | string | no | length 1..65536; pattern `^.*$` | The request mapping template. |
| `responseMappingTemplate` | string | no | length 1..65536; pattern `^.*$` | The response mapping template. |
| `kind` | [ResolverKind](shapes-1.md#resolverkind) | no |  | The resolver type.<br>- UNIT: A UNIT resolver type. A UNIT resolver is the default resolver type. You can use a UNIT resolver to run a GraphQL query against a single data source.<br>- PIPELINE: A PIPELINE resolver type. You can use a PIPELINE resolver to invoke a series of `Function` objects in a serial manner. You can use a pipeline resolver to run a GraphQL query against multiple data sources. |
| `pipelineConfig` | [PipelineConfig](shapes-1.md#pipelineconfig) | no |  | The `PipelineConfig`. |
| `syncConfig` | [SyncConfig](shapes-1.md#syncconfig) | no |  | The `SyncConfig` for a resolver attached to a versioned data source. |
| `cachingConfig` | [CachingConfig](shapes-1.md#cachingconfig) | no |  | The caching configuration for the resolver. |
| `maxBatchSize` | integer | no | range 0..2000; model default `0` | The maximum batching size for a resolver. |
| `runtime` | [AppSyncRuntime](shapes-1.md#appsyncruntime) | no |  |  |
| `code` | string | no | length 1..32768 | The `resolver` code that contains the request and response functions. When code is used, the `runtime` is required. The `runtime` value must be `APPSYNC_JS`. |
| `metricsConfig` | [ResolverLevelMetricsConfig](shapes-1.md#resolverlevelmetricsconfig) | no |  | Enables or disables enhanced resolver metrics for specified resolvers. Note that `metricsConfig` won't be used unless the `resolverLevelMetricsBehavior` value is set to `PER_RESOLVER_METRICS`. If the `resolverLevelMetricsBehavior` is set to `FULL_REQUEST_RESOLVER_METRICS` instead, `metricsConfig` will be ignored. However, you can still set its value.<br>`metricsConfig` can be `ENABLED` or `DISABLED`. |

### ResolverKind

- Kind: enum

| Value | Description |
|---|---|
| `UNIT` |  |
| `PIPELINE` |  |

### ResolverLevelMetricsBehavior

- Kind: enum

| Value | Description |
|---|---|
| `FULL_REQUEST_RESOLVER_METRICS` |  |
| `PER_RESOLVER_METRICS` |  |

### ResolverLevelMetricsConfig

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### RuntimeName

- Kind: enum

| Value | Description |
|---|---|
| `APPSYNC_JS` |  |

### SchemaStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROCESSING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |
| `SUCCESS` |  |
| `NOT_APPLICABLE` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The operation exceeded the service quota for this resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SourceApiAssociation

- Kind: structure
- Describes the configuration of a source API. A source API is a GraphQL API that is linked to a merged API. There can be multiple source APIs attached to each merged API. When linked to a merged API, the source API's schema, data sources, and resolvers will be combined with other linked source API data to form a new, singular API.<br>Source APIs can originate from your account or from other accounts via Amazon Web Services Resource Access Manager. For more information about sharing resources from other accounts, see [What is Amazon Web Services Resource Access Manager?](https://docs.aws.amazon.com/ram/latest/userguide/what-is.html) in the Amazon Web Services Resource Access Manager guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `associationId` | string | no |  | The ID generated by the AppSync service for the source API association. |
| `associationArn` | string | no |  | The Amazon Resource Name (ARN) of the source API association. |
| `sourceApiId` | string | no |  | The ID of the AppSync source API. |
| `sourceApiArn` | string | no |  | The Amazon Resource Name (ARN) of the AppSync source API. |
| `mergedApiArn` | string | no |  | The Amazon Resource Name (ARN) of the AppSync Merged API. |
| `mergedApiId` | string | no |  | The ID of the AppSync Merged API. |
| `description` | string | no |  | The description field. |
| `sourceApiAssociationConfig` | [SourceApiAssociationConfig](shapes-1.md#sourceapiassociationconfig) | no |  | The `SourceApiAssociationConfig` object data. |
| `sourceApiAssociationStatus` | [SourceApiAssociationStatus](shapes-1.md#sourceapiassociationstatus) | no |  | The state of the source API association. |
| `sourceApiAssociationStatusDetail` | string | no |  | The detailed message related to the current state of the source API association. |
| `lastSuccessfulMergeDate` | timestamp | no |  | The datetime value of the last successful merge of the source API association. The result will be in UTC format and your local time zone. |

### SourceApiAssociationConfig

- Kind: structure
- Describes properties used to specify configurations related to a source API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mergeType` | [MergeType](shapes-1.md#mergetype) | no |  | The property that indicates which merging option is enabled in the source API association.<br>Valid merge types are `MANUAL_MERGE` (default) and `AUTO_MERGE`. Manual merges are the default behavior and require the user to trigger any changes from the source APIs to the merged API manually. Auto merges subscribe the merged API to the changes performed on the source APIs so that any change in the source APIs are also made to the merged API. Auto merges use `MergedApiExecutionRoleArn` to perform merge operations. |

### SourceApiAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `MERGE_SCHEDULED` |  |
| `MERGE_FAILED` |  |
| `MERGE_SUCCESS` |  |
| `MERGE_IN_PROGRESS` |  |
| `AUTO_MERGE_SCHEDULE_FAILED` |  |
| `DELETION_SCHEDULED` |  |
| `DELETION_IN_PROGRESS` |  |
| `DELETION_FAILED` |  |

### SourceApiAssociationSummary

- Kind: structure
- Describes the ARNs and IDs of associations, Merged APIs, and source APIs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `associationId` | string | no |  | The ID generated by the AppSync service for the source API association. |
| `associationArn` | string | no |  | The Amazon Resource Name (ARN) of the source API association. |
| `sourceApiId` | string | no |  | The ID of the AppSync source API. |
| `sourceApiArn` | string | no |  | The Amazon Resource Name (ARN) of the AppSync Source API. |
| `mergedApiId` | string | no |  | The ID of the AppSync Merged API. |
| `mergedApiArn` | string | no |  | The Amazon Resource Name (ARN) of the AppSync Merged API. |
| `description` | string | no |  | The description field. |

### SyncConfig

- Kind: structure
- Describes a Sync configuration for a resolver.<br>Specifies which Conflict Detection strategy and Resolution strategy to use when the resolver is invoked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conflictHandler` | [ConflictHandlerType](shapes-1.md#conflicthandlertype) | no |  | The Conflict Resolution strategy to perform in the event of a conflict.<br>- OPTIMISTIC_CONCURRENCY: Resolve conflicts by rejecting mutations when versions don't match the latest version at the server.<br>- AUTOMERGE: Resolve conflicts with the Automerge conflict resolution strategy.<br>- LAMBDA: Resolve conflicts with an Lambda function supplied in the `LambdaConflictHandlerConfig`. |
| `conflictDetection` | [ConflictDetectionType](shapes-1.md#conflictdetectiontype) | no |  | The Conflict Detection strategy to use.<br>- VERSION: Detect conflicts based on object versions for this resolver.<br>- NONE: Do not detect conflicts when invoking this resolver. |
| `lambdaConflictHandlerConfig` | [LambdaConflictHandlerConfig](shapes-1.md#lambdaconflicthandlerconfig) | no |  | The `LambdaConflictHandlerConfig` when configuring `LAMBDA` as the Conflict Handler. |

### Type

- Kind: structure
- Describes a type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..65536; pattern `^[_A-Za-z][_0-9A-Za-z]*$` | The type name. |
| `description` | string | no |  | The type description. |
| `arn` | string | no |  | The type Amazon Resource Name (ARN). |
| `definition` | string | no |  | The type definition. |
| `format` | [TypeDefinitionFormat](shapes-1.md#typedefinitionformat) | no |  | The type format: SDL or JSON. |

### TypeDefinitionFormat

- Kind: enum

| Value | Description |
|---|---|
| `SDL` |  |
| `JSON` |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- You aren't authorized to perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserPoolConfig

- Kind: structure
- Describes an Amazon Cognito user pool configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userPoolId` | string | yes |  | The user pool ID. |
| `awsRegion` | string | yes |  | The Amazon Web Services Region in which the user pool was created. |
| `defaultAction` | [DefaultAction](shapes-1.md#defaultaction) | yes |  | The action that you want your GraphQL API to take when a request that uses Amazon Cognito user pool authentication doesn't match the Amazon Cognito user pool configuration. |
| `appIdClientRegex` | string | no |  | A regular expression for validating the incoming Amazon Cognito user pool app client ID. If this value isn't set, no filtering is applied. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/appsync/service/2017-07-25/appsync-2017-07-25.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `ApiCache`: the model description of `type` says "Historically, instance types were identified by an EC2-style value. As of July 2020, this is deprecated, and the generic identifiers above should be used." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: the model description of the data type `ElasticsearchDataSourceConfig` says "As of September 2021, Amazon Elasticsearch service is Amazon OpenSearch Service. This configuration is deprecated. For new data sources, use OpenSearchServiceDataSourceConfig to specify an OpenSearch data source.".

## Related

- [README](README.md)
