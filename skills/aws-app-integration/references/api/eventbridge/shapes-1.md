---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eventbridge/service/2015-10-07/eventbridge-2015-10-07.json
---

# Amazon EventBridge data types (eventbridge)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `eventbridge`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eventbridge/service/2015-10-07/eventbridge-2015-10-07.json#L7776-L7786 (shape `PropagateTags`, lines 7776-7786 of the model file, verbatim):

```json
    "com.amazonaws.eventbridge#PropagateTags": {
      "type": "enum",
      "members": {
        "TASK_DEFINITION": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TASK_DEFINITION"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- You do not have the necessary permissions for this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ApiDestination

- Kind: structure
- Contains details about an API destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiDestinationArn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:api-destination\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the API destination. |
| `Name` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the API destination. |
| `ApiDestinationState` | [ApiDestinationState](shapes-1.md#apidestinationstate) | no |  | The state of the API destination. |
| `ConnectionArn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection specified for the API destination. |
| `InvocationEndpoint` | string | no | length 1..2048; pattern `^((%[0-9A-Fa-f]{2}\|[-()_.!~*';/?:@\x26=+$,A-Za-z0-9])+)([).!';/?:,])?$` | The URL to the endpoint for the API destination. |
| `HttpMethod` | [ApiDestinationHttpMethod](shapes-1.md#apidestinationhttpmethod) | no |  | The method to use to connect to the HTTP endpoint. |
| `InvocationRateLimitPerSecond` | integer | no | range 1.. | The maximum number of invocations per second to send to the HTTP endpoint. |
| `CreationTime` | timestamp | no |  | A time stamp for the time that the API destination was created. |
| `LastModifiedTime` | timestamp | no |  | A time stamp for the time that the API destination was last modified. |

### ApiDestinationHttpMethod

- Kind: enum

| Value | Description |
|---|---|
| `POST` |  |
| `GET` |  |
| `HEAD` |  |
| `OPTIONS` |  |
| `PUT` |  |
| `PATCH` |  |
| `DELETE` |  |

### ApiDestinationState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### AppSyncParameters

- Kind: structure
- Contains the GraphQL operation to be parsed and executed, if the event target is an AppSync API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GraphQLOperation` | string | no | length 1..1048576; sensitive | The GraphQL operation; that is, the query, mutation, or subscription to be parsed and executed by the GraphQL service.<br>For more information, see [Operations](https://docs.aws.amazon.com/appsync/latest/devguide/graphql-architecture.html#graphql-operations) in the AppSync User Guide. |

### Archive

- Kind: structure
- An `Archive` object that contains details about an archive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveName` | string | no | length 1..48; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the archive. |
| `EventSourceArn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the event bus associated with the archive. Only events from this event bus are sent to the archive. |
| `State` | [ArchiveState](shapes-1.md#archivestate) | no |  | The current state of the archive. |
| `StateReason` | string | no | length 0..512; pattern `.*` | A description for the reason that the archive is in the current state. |
| `RetentionDays` | integer | no | range 0.. | The number of days to retain events in the archive before they are deleted. |
| `SizeBytes` | long | no | model default `0` | The size of the archive, in bytes. |
| `EventCount` | long | no | model default `0` | The number of events in the archive. |
| `CreationTime` | timestamp | no |  | The time stamp for the time that the archive was created. |

### ArchiveState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `CREATING` |  |
| `UPDATING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |

### AssignPublicIp

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AwsVpcConfiguration

- Kind: structure
- This structure specifies the VPC subnets and security groups for the task, and whether a public IP address is to be used. This structure is relevant only for ECS tasks that use the `awsvpc` network mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subnets` | list<string> | yes |  | Specifies the subnets associated with the task. These subnets must all be in the same VPC. You can specify as many as 16 subnets. |
| `SecurityGroups` | list<string> | no |  | Specifies the security groups associated with the task. These security groups must all be in the same VPC. You can specify as many as five security groups. If you do not specify a security group, the default security group for the VPC is used. |
| `AssignPublicIp` | [AssignPublicIp](shapes-1.md#assignpublicip) | no |  | Specifies whether the task's elastic network interface receives a public IP address. You can specify `ENABLED` only when `LaunchType` in `EcsParameters` is set to `FARGATE`. |

### BatchArrayProperties

- Kind: structure
- The array properties for the submitted job, such as the size of the array. The array size can be between 2 and 10,000. If you specify array properties for a job, it becomes an array job. This parameter is used only if the target is an Batch job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Size` | integer | no | model default `0` | The size of the array, if this is an array batch job. Valid values are integers between 2 and 10,000. |

### BatchParameters

- Kind: structure
- The custom parameters to be used when the target is an Batch job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinition` | string | yes |  | The ARN or name of the job definition to use if the event target is an Batch job. This job definition must already exist. |
| `JobName` | string | yes |  | The name to use for this execution of the job, if the target is an Batch job. |
| `ArrayProperties` | [BatchArrayProperties](shapes-1.md#batcharrayproperties) | no |  | The array properties for the submitted job, such as the size of the array. The array size can be between 2 and 10,000. If you specify array properties for a job, it becomes an array job. This parameter is used only if the target is an Batch job. |
| `RetryStrategy` | [BatchRetryStrategy](shapes-1.md#batchretrystrategy) | no |  | The retry strategy to use for failed jobs, if the target is an Batch job. The retry strategy is the number of times to retry the failed job execution. Valid values are 1–10. When you specify a retry strategy here, it overrides the retry strategy defined in the job definition. |

### BatchRetryStrategy

- Kind: structure
- The retry strategy to use for failed jobs, if the target is an Batch job. If you specify a retry strategy here, it overrides the retry strategy defined in the job definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attempts` | integer | no | model default `0` | The number of times to attempt to retry, if the job fails. Valid values are 1–10. |

### CapacityProviderStrategyItem

- Kind: structure
- The details of a capacity provider strategy. To learn more, see [CapacityProviderStrategyItem](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CapacityProviderStrategyItem.html) in the Amazon ECS API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProvider` | string | yes | length 1..255 | The short name of the capacity provider. |
| `weight` | integer | no | range 0..1000; model default `0` | The weight value designates the relative percentage of the total number of tasks launched that should use the specified capacity provider. The weight value is taken into consideration after the base value, if defined, is satisfied. |
| `base` | integer | no | range 0..100000; model default `0` | The base value designates how many tasks, at a minimum, to run on the specified capacity provider. Only one capacity provider in a capacity provider strategy can have a base defined. If no value is specified, the default value of 0 is used. |

### ConcurrentModificationException

- Kind: structure (error, client)
- There is concurrent modification on a rule, target, archive, or replay.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Condition

- Kind: structure
- A JSON string which you can use to limit the event bus permissions you are granting to only accounts that fulfill the condition. Currently, the only supported condition is membership in a certain Amazon Web Services organization. The string must contain `Type`, `Key`, and `Value` fields. The `Value` field specifies the ID of the Amazon Web Services organization. Following is an example value for `Condition`:<br>`'{"Type" : "StringEquals", "Key": "aws:PrincipalOrgID", "Value": "o-1234567890"}'`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes |  | Specifies the type of condition. Currently the only supported value is `StringEquals`. |
| `Key` | string | yes |  | Specifies the key for the condition. Currently the only supported key is `aws:PrincipalOrgID`. |
| `Value` | string | yes |  | Specifies the value for the key. Currently, this must be the ID of the organization. |

### Connection

- Kind: structure
- Contains information about a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionArn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:connection\/[\.\-_A-Za-z0-9]+\/[\-A-Za-z0-9]+$` | The ARN of the connection. |
| `Name` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the connection. |
| `ConnectionState` | [ConnectionState](shapes-1.md#connectionstate) | no |  | The state of the connection. |
| `StateReason` | string | no | length 0..512; pattern `.*` | The reason that the connection is in the connection state. |
| `AuthorizationType` | [ConnectionAuthorizationType](shapes-1.md#connectionauthorizationtype) | no |  | The authorization type specified for the connection.<br>Note:<br>OAUTH tokens are refreshed when a 401 or 407 response is returned. |
| `CreationTime` | timestamp | no |  | A time stamp for the time that the connection was created. |
| `LastModifiedTime` | timestamp | no |  | A time stamp for the time that the connection was last modified. |
| `LastAuthorizedTime` | timestamp | no |  | A time stamp for the time that the connection was last authorized. |

### ConnectionApiKeyAuthResponseParameters

- Kind: structure
- Contains the authorization parameters for the connection if API Key is specified as the authorization type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiKeyName` | string | no | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$` | The name of the header to use for the `APIKeyValue` used for authorization. |

### ConnectionAuthResponseParameters

- Kind: structure
- Tthe authorization parameters to use for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BasicAuthParameters` | [ConnectionBasicAuthResponseParameters](shapes-1.md#connectionbasicauthresponseparameters) | no |  | The authorization parameters for Basic authorization. |
| `OAuthParameters` | [ConnectionOAuthResponseParameters](shapes-1.md#connectionoauthresponseparameters) | no |  | The OAuth parameters to use for authorization. |
| `ApiKeyAuthParameters` | [ConnectionApiKeyAuthResponseParameters](shapes-1.md#connectionapikeyauthresponseparameters) | no |  | The API Key parameters to use for authorization. |
| `InvocationHttpParameters` | [ConnectionHttpParameters](shapes-1.md#connectionhttpparameters) | no |  | Additional parameters for the connection that are passed through with every invocation to the HTTP endpoint. |
| `ConnectivityParameters` | [DescribeConnectionConnectivityParameters](shapes-1.md#describeconnectionconnectivityparameters) | no |  | For private OAuth authentication endpoints. The parameters EventBridge uses to authenticate against the endpoint.<br>For more information, see [Authorization methods for connections](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-target-connection-auth.html) in the Amazon EventBridge User Guide . |

### ConnectionAuthorizationType

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `OAUTH_CLIENT_CREDENTIALS` |  |
| `API_KEY` |  |

### ConnectionBasicAuthResponseParameters

- Kind: structure
- The authorization parameters for the connection if Basic is specified as the authorization type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | no | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$` | The user name to use for Basic authorization. |

### ConnectionBodyParameter

- Kind: structure
- Additional parameter included in the body. You can include up to 100 additional body parameters per request. An event payload cannot exceed 64 KB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key for the parameter. |
| `Value` | string | no | sensitive | The value associated with the key. |
| `IsValueSecret` | boolean | no | model default `false` | Specifies whether the value is secret. |

### ConnectionHeaderParameter

- Kind: structure
- Additional parameter included in the header. You can include up to 100 additional header parameters per request. An event payload cannot exceed 64 KB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..512; pattern `` ^[!#$%&'*+-.^_`\|~0-9a-zA-Z]+$ `` | The key for the parameter. |
| `Value` | string | no | length 0..512; pattern `^[ \t]*[\x20-\x7E]+([ \t]+[\x20-\x7E]+)*[ \t]*$`; sensitive | The value associated with the key. |
| `IsValueSecret` | boolean | no | model default `false` | Specifies whether the value is a secret. |

### ConnectionHttpParameters

- Kind: structure
- Any additional parameters for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeaderParameters` | list<[ConnectionHeaderParameter](shapes-1.md#connectionheaderparameter)> | no | length 0..100 | Any additional header parameters for the connection. |
| `QueryStringParameters` | list<[ConnectionQueryStringParameter](shapes-1.md#connectionquerystringparameter)> | no | length 0..100 | Any additional query string parameters for the connection. |
| `BodyParameters` | list<[ConnectionBodyParameter](shapes-1.md#connectionbodyparameter)> | no | length 0..100 | Any additional body string parameters for the connection. |

### ConnectionOAuthClientResponseParameters

- Kind: structure
- The client response parameters for the connection when OAuth is specified as the authorization type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientID` | string | no | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$` | The client ID associated with the response to the connection request. |

### ConnectionOAuthHttpMethod

- Kind: enum

| Value | Description |
|---|---|
| `GET` |  |
| `POST` |  |
| `PUT` |  |

### ConnectionOAuthResponseParameters

- Kind: structure
- The response parameters when OAuth is specified as the authorization type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientParameters` | [ConnectionOAuthClientResponseParameters](shapes-1.md#connectionoauthclientresponseparameters) | no |  | Details about the client parameters returned when OAuth is specified as the authorization type. |
| `AuthorizationEndpoint` | string | no | length 1..2048; pattern `^((%[0-9A-Fa-f]{2}\|[-()_.!~*';/?:@\x26=+$,A-Za-z0-9])+)([).!';/?:,])?$` | The URL to the HTTP endpoint that authorized the request. |
| `HttpMethod` | [ConnectionOAuthHttpMethod](shapes-1.md#connectionoauthhttpmethod) | no |  | The method used to connect to the HTTP endpoint. |
| `OAuthHttpParameters` | [ConnectionHttpParameters](shapes-1.md#connectionhttpparameters) | no |  | The additional HTTP parameters used for the OAuth authorization request. |

### ConnectionQueryStringParameter

- Kind: structure
- Any additional query string parameter for the connection. You can include up to 100 additional query string parameters per request. Each additional parameter counts towards the event payload size, which cannot exceed 64 KB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..512; pattern `^[^\x00-\x1F\x7F]+$` | The key for a query string parameter. |
| `Value` | string | no | length 0..512; pattern `^[^\x00-\x09\x0B\x0C\x0E-\x1F\x7F]+$`; sensitive | The value associated with the key for the query string parameter. |
| `IsValueSecret` | boolean | no | model default `false` | Specifies whether the value is secret. |

### ConnectionState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `AUTHORIZED` |  |
| `DEAUTHORIZED` |  |
| `AUTHORIZING` |  |
| `DEAUTHORIZING` |  |
| `ACTIVE` |  |
| `FAILED_CONNECTIVITY` |  |

### ConnectivityResourceConfigurationArn

- Kind: structure
- The Amazon Resource Name (ARN) of the Amazon VPC Lattice resource configuration for the resource endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceConfigurationArn` | string | yes | length 0..2048; pattern `^(?:^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$\|^$)$` | The Amazon Resource Name (ARN) of the Amazon VPC Lattice resource configuration for the resource endpoint. |

### ConnectivityResourceParameters

- Kind: structure
- The parameters for EventBridge to use when invoking the resource endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceParameters` | [ConnectivityResourceConfigurationArn](shapes-1.md#connectivityresourceconfigurationarn) | yes |  | The parameters for EventBridge to use when invoking the resource endpoint. |

### CreateConnectionApiKeyAuthRequestParameters

- Kind: structure
- The API key authorization parameters for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiKeyName` | string | yes | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$` | The name of the API key to use for authorization. |
| `ApiKeyValue` | string | yes | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$`; sensitive | The value for the API key to use for authorization. |

### CreateConnectionAuthRequestParameters

- Kind: structure
- The authorization parameters for the connection.<br>You must include only authorization parameters for the `AuthorizationType` you specify.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BasicAuthParameters` | [CreateConnectionBasicAuthRequestParameters](shapes-1.md#createconnectionbasicauthrequestparameters) | no |  | The Basic authorization parameters to use for the connection. |
| `OAuthParameters` | [CreateConnectionOAuthRequestParameters](shapes-1.md#createconnectionoauthrequestparameters) | no |  | The OAuth authorization parameters to use for the connection. |
| `ApiKeyAuthParameters` | [CreateConnectionApiKeyAuthRequestParameters](shapes-1.md#createconnectionapikeyauthrequestparameters) | no |  | The API key authorization parameters to use for the connection. |
| `InvocationHttpParameters` | [ConnectionHttpParameters](shapes-1.md#connectionhttpparameters) | no |  | The API key authorization parameters to use for the connection. Note that if you include additional parameters for the target of a rule via `HttpParameters`, including query strings, the parameters added for the connection take precedence. |
| `ConnectivityParameters` | [ConnectivityResourceParameters](shapes-1.md#connectivityresourceparameters) | no |  | If you specify a private OAuth endpoint, the parameters for EventBridge to use when authenticating against the endpoint.<br>For more information, see [Authorization methods for connections](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-target-connection-auth.html) in the Amazon EventBridge User Guide . |

### CreateConnectionBasicAuthRequestParameters

- Kind: structure
- Contains the Basic authorization parameters to use for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | yes | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$` | The user name to use for Basic authorization. |
| `Password` | string | yes | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$`; sensitive | The password associated with the user name to use for Basic authorization. |

### CreateConnectionOAuthClientRequestParameters

- Kind: structure
- The Basic authorization parameters to use for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientID` | string | yes | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$` | The client ID to use for OAuth authorization for the connection. |
| `ClientSecret` | string | yes | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$`; sensitive | The client secret associated with the client ID to use for OAuth authorization for the connection. |

### CreateConnectionOAuthRequestParameters

- Kind: structure
- Contains the OAuth authorization parameters to use for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientParameters` | [CreateConnectionOAuthClientRequestParameters](shapes-1.md#createconnectionoauthclientrequestparameters) | yes |  | The client parameters for OAuth authorization. |
| `AuthorizationEndpoint` | string | yes | length 1..2048; pattern `^((%[0-9A-Fa-f]{2}\|[-()_.!~*';/?:@\x26=+$,A-Za-z0-9])+)([).!';/?:,])?$` | The URL to the authorization endpoint when OAuth is specified as the authorization type. |
| `HttpMethod` | [ConnectionOAuthHttpMethod](shapes-1.md#connectionoauthhttpmethod) | yes |  | The method to use for the authorization request. |
| `OAuthHttpParameters` | [ConnectionHttpParameters](shapes-1.md#connectionhttpparameters) | no |  | Details about the additional parameters to use for the connection. |

### DeadLetterConfig

- Kind: structure
- Configuration details of the Amazon SQS queue for EventBridge to use as a dead-letter queue (DLQ).<br>For more information, see [Using dead-letter queues to process undelivered events](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-event-delivery.html#eb-rule-dlq) in the EventBridge User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..1600 | The ARN of the SQS queue specified as the target for the dead-letter queue. |

### DescribeConnectionConnectivityParameters

- Kind: structure
- If the connection uses a private OAuth endpoint, the parameters for EventBridge to use when authenticating against the endpoint.<br>For more information, see [Authorization methods for connections](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-target-connection-auth.html) in the Amazon EventBridge User Guide .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceParameters` | [DescribeConnectionResourceParameters](shapes-1.md#describeconnectionresourceparameters) | yes |  | The parameters for EventBridge to use when invoking the resource endpoint. |

### DescribeConnectionResourceParameters

- Kind: structure
- The parameters for EventBridge to use when invoking the resource endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceConfigurationArn` | string | yes | length 0..2048; pattern `^(?:^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$\|^$)$` | The Amazon Resource Name (ARN) of the resource configuration for the private API. |
| `ResourceAssociationArn` | string | yes | length 17..2048; pattern `^arn:[a-z0-9\\-]+:vpc-lattice:[a-zA-Z0-9\\-]+:\\d{12}:servicenetworkresourceassociation/snra-[0-9a-z]{17}$` | For connections to private APIs, the Amazon Resource Name (ARN) of the resource association EventBridge created between the connection and the private API's resource configuration.<br>For more information, see [Managing service network resource associations for connections](https://docs.aws.amazon.com/eventbridge/latest/userguide/connection-private.html#connection-private-snra) in the Amazon EventBridge User Guide . |

### EcsParameters

- Kind: structure
- The custom parameters to be used when the target is an Amazon ECS task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskDefinitionArn` | string | yes | length 1..1600 | The ARN of the task definition to use if the event target is an Amazon ECS task. |
| `TaskCount` | integer | no | range 1.. | The number of tasks to create based on `TaskDefinition`. The default is 1. |
| `LaunchType` | [LaunchType](shapes-1.md#launchtype) | no |  | Specifies the launch type on which your task is running. The launch type that you specify here must match one of the launch type (compatibilities) of the target task. The `FARGATE` value is supported only in the Regions where Fargate with Amazon ECS is supported. For more information, see [Fargate on Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS-Fargate.html) in the Amazon Elastic Container Service Developer Guide. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | Use this structure if the Amazon ECS task uses the `awsvpc` network mode. This structure specifies the VPC subnets and security groups associated with the task, and whether a public IP address is to be used. This structure is required if `LaunchType` is `FARGATE` because the `awsvpc` mode is required for Fargate tasks.<br>If you specify `NetworkConfiguration` when the target ECS task does not use the `awsvpc` network mode, the task fails. |
| `PlatformVersion` | string | no |  | Specifies the platform version for the task. Specify only the numeric portion of the platform version, such as `1.1.0`.<br>This structure is used only if `LaunchType` is `FARGATE`. For more information about valid platform versions, see [Fargate Platform Versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform_versions.html) in the Amazon Elastic Container Service Developer Guide. |
| `Group` | string | no |  | Specifies an ECS task group for the task. The maximum length is 255 characters. |
| `CapacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | no | length 0..6 | The capacity provider strategy to use for the task.<br>If a `capacityProviderStrategy` is specified, the `launchType` parameter must be omitted. If no `capacityProviderStrategy` or launchType is specified, the `defaultCapacityProviderStrategy` for the cluster is used. |
| `EnableECSManagedTags` | boolean | no | model default `false` | Specifies whether to enable Amazon ECS managed tags for the task. For more information, see [Tagging Your Amazon ECS Resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the Amazon Elastic Container Service Developer Guide. |
| `EnableExecuteCommand` | boolean | no | model default `false` | Whether or not to enable the execute command functionality for the containers in this task. If true, this enables execute command functionality on all containers in the task. |
| `PlacementConstraints` | list<[PlacementConstraint](shapes-1.md#placementconstraint)> | no | length 0..10 | An array of placement constraint objects to use for the task. You can specify up to 10 constraints per task (including constraints in the task definition and those specified at runtime). |
| `PlacementStrategy` | list<[PlacementStrategy](shapes-1.md#placementstrategy)> | no | length 0..5 | The placement strategy objects to use for the task. You can specify a maximum of five strategy rules per task. |
| `PropagateTags` | [PropagateTags](shapes-1.md#propagatetags) | no |  | Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags are not propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task creation, use the TagResource API action. |
| `ReferenceId` | string | no | length 0..1024 | The reference ID to use for the task. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The metadata that you apply to the task to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define. To learn more, see [RunTask](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.html#ECS-RunTask-request-tags) in the Amazon ECS API Reference. |

### Endpoint

- Kind: structure
- A global endpoint used to improve your application's availability by making it regional-fault tolerant. For more information about global endpoints, see [Making applications Regional-fault tolerant with global endpoints and event replication](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-global-endpoints.html) in the Amazon EventBridge User Guide .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the endpoint. |
| `Description` | string | no | length 0..512; pattern `.*` | A description for the endpoint. |
| `Arn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:endpoint\/[/\.\-_A-Za-z0-9]+$` | The ARN of the endpoint. |
| `RoutingConfig` | [RoutingConfig](shapes-1.md#routingconfig) | no |  | The routing configuration of the endpoint. |
| `ReplicationConfig` | [ReplicationConfig](shapes-1.md#replicationconfig) | no |  | Whether event replication was enabled or disabled for this endpoint. The default state is `ENABLED` which means you must supply a `RoleArn`. If you don't have a `RoleArn` or you don't want event replication enabled, set the state to `DISABLED`. |
| `EventBuses` | list<[EndpointEventBus](shapes-1.md#endpointeventbus)> | no | length 2..2 | The event buses being used by the endpoint. |
| `RoleArn` | string | no | length 1..256; pattern `^arn:aws[a-z-]*:iam::\d{12}:role\/[\w+=,.@/-]+$` | The ARN of the role used by event replication for the endpoint. |
| `EndpointId` | string | no | length 1..50; pattern `^[A-Za-z0-9\-]+[\.][A-Za-z0-9\-]+$` | The URL subdomain of the endpoint. For example, if the URL for Endpoint is https://abcde.veo.endpoints.event.amazonaws.com, then the EndpointId is `abcde.veo`. |
| `EndpointUrl` | string | no | length 1..256; pattern `^(https://)?[\.\-a-z0-9]+$` | The URL of the endpoint. |
| `State` | [EndpointState](shapes-1.md#endpointstate) | no |  | The current state of the endpoint. |
| `StateReason` | string | no | length 1..512; pattern `.*` | The reason the endpoint is in its current state. |
| `CreationTime` | timestamp | no |  | The time the endpoint was created. |
| `LastModifiedTime` | timestamp | no |  | The last time the endpoint was modified. |

### EndpointEventBus

- Kind: structure
- The event buses the endpoint is associated with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusArn` | string | yes | length 1..512; pattern `^arn:aws[a-z-]*:events:[a-z]+-[a-z-]+-\d+:\d{12}:event-bus/[\w.-]+$` | The ARN of the event bus the endpoint is associated with. |

### EndpointState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETE_FAILED` |  |

### EventBus

- Kind: structure
- An event bus receives events from a source, uses rules to evaluate them, applies any configured input transformation, and routes them to the appropriate target(s). Your account's default event bus receives events from Amazon Web Services services. A custom event bus can receive events from your custom applications and services. A partner event bus receives events from an event source created by an SaaS partner. These events come from the partners services or applications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the event bus. |
| `Arn` | string | no |  | The ARN of the event bus. |
| `Description` | string | no | length 0..512 | The event bus description. |
| `Policy` | string | no |  | The permissions policy of the event bus, describing which other Amazon Web Services accounts can write events to this event bus. |
| `CreationTime` | timestamp | no |  | The time the event bus was created. |
| `LastModifiedTime` | timestamp | no |  | The time the event bus was last modified. |
| `ManagedBy` | string | no | length 1..128 | If the event bus was created on behalf of your account by an Amazon Web Services service, this field displays the principal name of the service that created the event bus. |

### EventSource

- Kind: structure
- A partner event source is created by an SaaS partner. If a customer creates a partner event bus that matches this event source, that Amazon Web Services account can receive events from the partner's applications or services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The ARN of the event source. |
| `CreatedBy` | string | no |  | The name of the partner that created the event source. |
| `CreationTime` | timestamp | no |  | The date and time the event source was created. |
| `ExpirationTime` | timestamp | no |  | The date and time that the event source will expire, if the Amazon Web Services account doesn't create a matching event bus for it. |
| `Name` | string | no |  | The name of the event source. |
| `State` | [EventSourceState](shapes-1.md#eventsourcestate) | no |  | The state of the event source. If it is ACTIVE, you have already created a matching event bus for this event source, and that event bus is active. If it is PENDING, either you haven't yet created a matching event bus, or that event bus is deactivated. If it is DELETED, you have created a matching event bus, but the event source has since been deleted. |

### EventSourceState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |
| `DELETED` |  |

### FailoverConfig

- Kind: structure
- The failover configuration for an endpoint. This includes what triggers failover and what happens when it's triggered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Primary` | [Primary](shapes-1.md#primary) | yes |  | The main Region of the endpoint. |
| `Secondary` | [Secondary](shapes-1.md#secondary) | yes |  | The Region that events are routed to when failover is triggered or event replication is enabled. |

### HttpParameters

- Kind: structure
- These are custom parameter to be used when the target is an API Gateway APIs or EventBridge ApiDestinations. In the latter case, these are merged with any InvocationParameters specified on the Connection, with any values from the Connection taking precedence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathParameterValues` | list<string> | no |  | The path parameter values to be used to populate API Gateway API or EventBridge ApiDestination path wildcards ("\*"). |
| `HeaderParameters` | map<string, string> | no |  | The headers that need to be sent as part of request invoking the API Gateway API or EventBridge ApiDestination. |
| `QueryStringParameters` | map<string, string> | no |  | The query string keys/values that need to be sent as part of request invoking the API Gateway API or EventBridge ApiDestination. |

### IllegalStatusException

- Kind: structure (error, client)
- An error occurred because a replay can be canceled only when the state is Running or Starting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IncludeDetail

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `FULL` |  |

### InputTransformer

- Kind: structure
- Contains the parameters needed for you to provide custom input to a target based on one or more pieces of data extracted from the event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputPathsMap` | map<string, string> | no | length 0..100 | Map of JSON paths to be extracted from the event. You can then insert these in the template in `InputTemplate` to produce the output you want to be sent to the target.<br>`InputPathsMap` is an array key-value pairs, where each value is a valid JSON path. You can have as many as 100 key-value pairs. You must use JSON dot notation, not bracket notation.<br>The keys cannot start with "Amazon Web Services." |
| `InputTemplate` | string | yes | length 1..8192 | Input template where you specify placeholders that will be filled with the values of the keys from `InputPathsMap` to customize the data sent to the target. Enclose each `InputPathsMaps` value in brackets: \<value><br>If `InputTemplate` is a JSON object (surrounded by curly braces), the following restrictions apply:<br>- The placeholder cannot be used as an object key.<br>The following example shows the syntax for using `InputPathsMap` and `InputTemplate`.<br>`"InputTransformer":`<br>`{`<br>`"InputPathsMap": {"instance": "$.detail.instance","status": "$.detail.status"},`<br>`"InputTemplate": "<instance> is in state <status>"`<br>`}`<br>To have the `InputTemplate` include quote marks within a JSON string, escape each quote marks with a slash, as in the following example:<br>`"InputTransformer":`<br>`{`<br>`"InputPathsMap": {"instance": "$.detail.instance","status": "$.detail.status"},`<br>`"InputTemplate": "<instance> is in state \"<status>\""`<br>`}`<br>The `InputTemplate` can also be valid JSON with varibles in quotes or out, as in the following example:<br>`"InputTransformer":`<br>`{`<br>`"InputPathsMap": {"instance": "$.detail.instance","status": "$.detail.status"},`<br>`"InputTemplate": '{"myInstance": <instance>,"myStatus": "<instance> is in state \"<status>\""}'`<br>`}` |

### InternalException

- Kind: structure (error, server)
- This exception occurs due to unexpected causes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidEventPatternException

- Kind: structure (error, client)
- The event pattern is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidStateException

- Kind: structure (error, client)
- The specified state is not a valid state for an event source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KinesisParameters

- Kind: structure
- This object enables you to specify a JSON path to extract from the event and use as the partition key for the Amazon Kinesis data stream, so that you can control the shard to which the event goes. If you do not include this parameter, the default is to use the `eventId` as the partition key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionKeyPath` | string | yes | length 0..256 | The JSON path to be extracted from the event and used as the partition key. For more information, see [Amazon Kinesis Streams Key Concepts](https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html#partition-key) in the Amazon Kinesis Streams Developer Guide. |

### LaunchType

- Kind: enum

| Value | Description |
|---|---|
| `EC2` |  |
| `FARGATE` |  |
| `EXTERNAL` |  |

### Level

- Kind: enum

| Value | Description |
|---|---|
| `OFF` |  |
| `ERROR` |  |
| `INFO` |  |
| `TRACE` |  |

### LimitExceededException

- Kind: structure (error, client)
- The request failed because it attempted to create resource beyond the allowed service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LogConfig

- Kind: structure
- The logging configuration settings for the event bus.<br>For more information, see [Configuring logs for event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html) in the EventBridge User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeDetail` | [IncludeDetail](shapes-1.md#includedetail) | no |  | Whether EventBridge include detailed event information in the records it generates. Detailed data can be useful for troubleshooting and debugging. This information includes details of the event itself, as well as target details.<br>For more information, see [Including detail data in event bus logs](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html#eb-event-logs-data) in the EventBridge User Guide. |
| `Level` | [Level](shapes-1.md#level) | no |  | The level of logging detail to include. This applies to all log destinations for the event bus.<br>For more information, see [Specifying event bus log level](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html#eb-event-bus-logs-level) in the EventBridge User Guide. |

### ManagedRuleException

- Kind: structure (error, client)
- This rule was created by an Amazon Web Services service on behalf of your account. It is managed by that service. If you see this error in response to `DeleteRule` or `RemoveTargets`, you can use the `Force` parameter in those calls to delete the rule or remove targets from the rule. You cannot modify these managed rules by using `DisableRule`, `EnableRule`, `PutTargets`, `PutRule`, `TagResource`, or `UntagResource`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NetworkConfiguration

- Kind: structure
- This structure specifies the network configuration for an ECS task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsvpcConfiguration` | [AwsVpcConfiguration](shapes-1.md#awsvpcconfiguration) | no |  | Use this structure to specify the VPC subnets and security groups for the task, and whether a public IP address is to be used. This structure is relevant only for ECS tasks that use the `awsvpc` network mode. |

### OperationDisabledException

- Kind: structure (error, client)
- The operation you are attempting is not available in this region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PartnerEventSource

- Kind: structure
- A partner event source is created by an SaaS partner. If a customer creates a partner event bus that matches this event source, that Amazon Web Services account can receive events from the partner's applications or services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The ARN of the partner event source. |
| `Name` | string | no |  | The name of the partner event source. |

### PartnerEventSourceAccount

- Kind: structure
- The Amazon Web Services account that a partner event source has been offered to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Account` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID that the partner event source was offered to. |
| `CreationTime` | timestamp | no |  | The date and time the event source was created. |
| `ExpirationTime` | timestamp | no |  | The date and time that the event source will expire, if the Amazon Web Services account doesn't create a matching event bus for it. |
| `State` | [EventSourceState](shapes-1.md#eventsourcestate) | no |  | The state of the event source. If it is ACTIVE, you have already created a matching event bus for this event source, and that event bus is active. If it is PENDING, either you haven't yet created a matching event bus, or that event bus is deactivated. If it is DELETED, you have created a matching event bus, but the event source has since been deleted. |

### PlacementConstraint

- Kind: structure
- An object representing a constraint on task placement. To learn more, see [Task Placement Constraints](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement-constraints.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [PlacementConstraintType](shapes-1.md#placementconstrainttype) | no |  | The type of constraint. Use distinctInstance to ensure that each task in a particular group is running on a different container instance. Use memberOf to restrict the selection to a group of valid candidates. |
| `expression` | string | no | length 0..2000 | A cluster query language expression to apply to the constraint. You cannot specify an expression if the constraint type is `distinctInstance`. To learn more, see [Cluster Query Language](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-query-language.html) in the Amazon Elastic Container Service Developer Guide. |

### PlacementConstraintType

- Kind: enum

| Value | Description |
|---|---|
| `distinctInstance` |  |
| `memberOf` |  |

### PlacementStrategy

- Kind: structure
- The task placement strategy for a task or service. To learn more, see [Task Placement Strategies](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement-strategies.html) in the Amazon Elastic Container Service Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [PlacementStrategyType](shapes-1.md#placementstrategytype) | no |  | The type of placement strategy. The random placement strategy randomly places tasks on available candidates. The spread placement strategy spreads placement across available candidates evenly based on the field parameter. The binpack strategy places tasks on available candidates that have the least available amount of the resource that is specified with the field parameter. For example, if you binpack on memory, a task is placed on the instance with the least amount of remaining memory (but still enough to run the task). |
| `field` | string | no | length 0..255 | The field to apply the placement strategy against. For the spread placement strategy, valid values are instanceId (or host, which has the same effect), or any platform or custom attribute that is applied to a container instance, such as attribute:ecs.availability-zone. For the binpack placement strategy, valid values are cpu and memory. For the random placement strategy, this field is not used. |

### PlacementStrategyType

- Kind: enum

| Value | Description |
|---|---|
| `random` |  |
| `spread` |  |
| `binpack` |  |

### PolicyLengthExceededException

- Kind: structure (error, client)
- The event bus policy is too long. For more information, see the limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Primary

- Kind: structure
- The primary Region of the endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HealthCheck` | string | yes | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:route53:::healthcheck/[\-a-z0-9]+$` | The ARN of the health check used by the endpoint to determine whether failover is triggered. |

### PropagateTags

- Kind: enum

| Value | Description |
|---|---|
| `TASK_DEFINITION` |  |

### PutEventsRequestEntry

- Kind: structure
- Represents an event to be submitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Time` | timestamp | no |  | The time stamp of the event, per [RFC3339](https://www.rfc-editor.org/rfc/rfc3339.txt). If no time stamp is provided, the time stamp of the [PutEvents](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutEvents.html) call is used. |
| `Source` | string | no |  | The source of the event.<br>Note:<br>`Detail`, `DetailType`, and `Source` are required for EventBridge to successfully send an event to an event bus. If you include event entries in a request that do not include each of those properties, EventBridge fails that entry. If you submit a request in which none of the entries have each of these properties, EventBridge fails the entire request. |
| `Resources` | list<string> | no |  | Amazon Web Services resources, identified by Amazon Resource Name (ARN), which the event primarily concerns. Any number, including zero, may be present. |
| `DetailType` | string | no |  | Free-form string, with a maximum of 128 characters, used to decide what fields to expect in the event detail.<br>Note:<br>`Detail`, `DetailType`, and `Source` are required for EventBridge to successfully send an event to an event bus. If you include event entries in a request that do not include each of those properties, EventBridge fails that entry. If you submit a request in which none of the entries have each of these properties, EventBridge fails the entire request. |
| `Detail` | string | no |  | A valid JSON object. There is no other schema imposed. The JSON object may contain fields and nested sub-objects.<br>Note:<br>`Detail`, `DetailType`, and `Source` are required for EventBridge to successfully send an event to an event bus. If you include event entries in a request that do not include each of those properties, EventBridge fails that entry. If you submit a request in which none of the entries have each of these properties, EventBridge fails the entire request. |
| `EventBusName` | string | no | length 1..1600; pattern `^(arn:aws[\w-]*:events:[a-z]+-[a-z]+-[\w-]+:[0-9]{12}:event-bus\/)?[\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus to receive the event. Only the rules that are associated with this event bus are used to match the event. If you omit this, the default event bus is used.<br>Note:<br>If you're using a global endpoint with a custom bus, you can enter either the name or Amazon Resource Name (ARN) of the event bus in either the primary or secondary Region here. EventBridge then determines the corresponding event bus in the other Region based on the endpoint referenced by the `EndpointId`. Specifying the event bus ARN is preferred. |
| `TraceHeader` | string | no | length 1..500 | An X-Ray trace header, which is an http header (X-Amzn-Trace-Id) that contains the trace-id associated with the event.<br>To learn more about X-Ray trace headers, see [Tracing header](https://docs.aws.amazon.com/xray/latest/devguide/xray-concepts.html#xray-concepts-tracingheader) in the X-Ray Developer Guide. |

### PutEventsResultEntry

- Kind: structure
- Represents the results of an event submitted to an event bus.<br>If the submission was successful, the entry has the event ID in it. Otherwise, you can use the error code and error message to identify the problem with the entry.<br>For information about the errors that are common to all actions, see [Common Errors](https://docs.aws.amazon.com/eventbridge/latest/APIReference/CommonErrors.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | no | length 0..64 | The ID of the event. |
| `ErrorCode` | string | no |  | The error code that indicates why the event submission failed.<br>Retryable errors include:<br>- `[InternalFailure](https://docs.aws.amazon.com/eventbridge/latest/APIReference/CommonErrors.html)`<br>The request processing has failed because of an unknown error, exception or failure.<br>- `[ThrottlingException](https://docs.aws.amazon.com/eventbridge/latest/APIReference/CommonErrors.html)`<br>The request was denied due to request throttling.<br>Non-retryable errors include:<br>- `[AccessDeniedException](https://docs.aws.amazon.com/eventbridge/latest/APIReference/CommonErrors.html)`<br>You do not have sufficient access to perform this action.<br>- `InvalidAccountIdException`<br>The account ID provided is not valid.<br>- `InvalidArgument`<br>A specified parameter is not valid.<br>- `MalformedDetail`<br>The JSON provided is not valid.<br>- `RedactionFailure`<br>Redacting the CloudTrail event failed.<br>- `NotAuthorizedForSourceException`<br>You do not have permissions to publish events with this source onto this event bus.<br>- `NotAuthorizedForDetailTypeException`<br>You do not have permissions to publish events with this detail type onto this event bus. |
| `ErrorMessage` | string | no |  | The error message that explains why the event submission failed. |

### PutPartnerEventsRequestEntry

- Kind: structure
- The details about an event generated by an SaaS partner.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Time` | timestamp | no |  | The date and time of the event. |
| `Source` | string | no | length 1..256; pattern `^aws\.partner(/[\.\-_A-Za-z0-9]+){2,}$` | The event source that is generating the entry.<br>Note:<br>`Detail`, `DetailType`, and `Source` are required for EventBridge to successfully send an event to an event bus. If you include event entries in a request that do not include each of those properties, EventBridge fails that entry. If you submit a request in which none of the entries have each of these properties, EventBridge fails the entire request. |
| `Resources` | list<string> | no |  | Amazon Web Services resources, identified by Amazon Resource Name (ARN), which the event primarily concerns. Any number, including zero, may be present. |
| `DetailType` | string | no |  | A free-form string, with a maximum of 128 characters, used to decide what fields to expect in the event detail.<br>Note:<br>`Detail`, `DetailType`, and `Source` are required for EventBridge to successfully send an event to an event bus. If you include event entries in a request that do not include each of those properties, EventBridge fails that entry. If you submit a request in which none of the entries have each of these properties, EventBridge fails the entire request. |
| `Detail` | string | no |  | A valid JSON string. There is no other schema imposed. The JSON string may contain fields and nested sub-objects.<br>Note:<br>`Detail`, `DetailType`, and `Source` are required for EventBridge to successfully send an event to an event bus. If you include event entries in a request that do not include each of those properties, EventBridge fails that entry. If you submit a request in which none of the entries have each of these properties, EventBridge fails the entire request. |

### PutPartnerEventsResultEntry

- Kind: structure
- The result of an event entry the partner submitted in this request. If the event was successfully submitted, the entry has the event ID in it. Otherwise, you can use the error code and error message to identify the problem with the entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | no | length 0..64 | The ID of the event. |
| `ErrorCode` | string | no |  | The error code that indicates why the event submission failed. |
| `ErrorMessage` | string | no |  | The error message that explains why the event submission failed. |

### PutTargetsResultEntry

- Kind: structure
- Represents a target that failed to be added to a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetId` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The ID of the target. |
| `ErrorCode` | string | no |  | The error code that indicates why the target addition failed. If the value is `ConcurrentModificationException`, too many requests were made at the same time. |
| `ErrorMessage` | string | no |  | The error message that explains why the target addition failed. |

### RedshiftDataParameters

- Kind: structure
- These are custom parameters to be used when the target is a Amazon Redshift cluster to invoke the Amazon Redshift Data API ExecuteStatement based on EventBridge events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretManagerArn` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:[a-z0-9-.]+:.*)\|(\$(\.[\w_-]+(\[(\d+\|\*)\])*)*)$` | The name or ARN of the secret that enables access to the database. Required when authenticating using Amazon Web Services Secrets Manager. |
| `Database` | string | yes | length 1..64 | The name of the database. Required when authenticating using temporary credentials. |
| `DbUser` | string | no | length 1..128 | The database user name. Required when authenticating using temporary credentials. |
| `Sql` | string | no | length 1..100000; sensitive | The SQL statement text to run. |
| `StatementName` | string | no | length 1..500 | The name of the SQL statement. You can name the SQL statement when you create it to identify the query. |
| `WithEvent` | boolean | no | model default `false` | Indicates whether to send an event back to EventBridge after the SQL statement runs. |
| `Sqls` | list<string> | no | length 0..40; sensitive | One or more SQL statements to run. The SQL statements are run as a single transaction. They run serially in the order of the array. Subsequent SQL statements don't start until the previous statement in the array completes. If any SQL statement fails, then because they are run as one transaction, all work is rolled back. |

### RemoveTargetsResultEntry

- Kind: structure
- Represents a target that failed to be removed from a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetId` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The ID of the target. |
| `ErrorCode` | string | no |  | The error code that indicates why the target removal failed. If the value is `ConcurrentModificationException`, too many requests were made at the same time. |
| `ErrorMessage` | string | no |  | The error message that explains why the target removal failed. |

### Replay

- Kind: structure
- A `Replay` object that contains details about a replay.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplayName` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the replay. |
| `EventSourceArn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:events:([a-z]\|\d\|\-)*:([0-9]{12})?:.+\/.+$` | The ARN of the archive to replay event from. |
| `State` | [ReplayState](shapes-1.md#replaystate) | no |  | The current state of the replay. |
| `StateReason` | string | no | length 0..512; pattern `.*` | A description of why the replay is in the current state. |
| `EventStartTime` | timestamp | no |  | A time stamp for the time to start replaying events. This is determined by the time in the event as described in [Time](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutEventsRequestEntry.html#eventbridge-Type-PutEventsRequestEntry-Time). |
| `EventEndTime` | timestamp | no |  | A time stamp for the time to start replaying events. Any event with a creation time prior to the `EventEndTime` specified is replayed. |
| `EventLastReplayedTime` | timestamp | no |  | A time stamp for the time that the last event was replayed. |
| `ReplayStartTime` | timestamp | no |  | A time stamp for the time that the replay started. |
| `ReplayEndTime` | timestamp | no |  | A time stamp for the time that the replay completed. |

### ReplayDestination

- Kind: structure
- A `ReplayDestination` object that contains details about a replay.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1600 | The ARN of the event bus to replay event to. You can replay events only to the event bus specified to create the archive. |
| `FilterArns` | list<string> | no |  | A list of ARNs for rules to replay events to. |

### ReplayState

- Kind: enum

| Value | Description |
|---|---|
| `STARTING` |  |
| `RUNNING` |  |
| `CANCELLING` |  |
| `COMPLETED` |  |
| `CANCELLED` |  |
| `FAILED` |  |

### ReplicationConfig

- Kind: structure
- Endpoints can replicate all events to the secondary Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [ReplicationState](shapes-1.md#replicationstate) | no |  | The state of event replication. |

### ReplicationState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ResourceAlreadyExistsException

- Kind: structure (error, client)
- The resource you are trying to create already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- An entity that you specified does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RetryPolicy

- Kind: structure
- A `RetryPolicy` object that includes information about the retry policy settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumRetryAttempts` | integer | no | range 0..185 | The maximum number of retry attempts to make before the request fails. Retry attempts continue until either the maximum number of attempts is made or until the duration of the `MaximumEventAgeInSeconds` is met. |
| `MaximumEventAgeInSeconds` | integer | no | range 60..86400 | The maximum amount of time, in seconds, to continue to make retry attempts. |

### RoutingConfig

- Kind: structure
- The routing configuration of the endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailoverConfig` | [FailoverConfig](shapes-1.md#failoverconfig) | yes |  | The failover configuration for an endpoint. This includes what triggers failover and what happens when it's triggered. |

### Rule

- Kind: structure
- Contains information about a rule in Amazon EventBridge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the rule. |
| `Arn` | string | no | length 1..1600 | The Amazon Resource Name (ARN) of the rule. |
| `EventPattern` | string | no | length 0..4096 | The event pattern of the rule. For more information, see [Events and Event Patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-and-event-patterns.html) in the Amazon EventBridge User Guide . |
| `State` | [RuleState](shapes-1.md#rulestate) | no |  | The state of the rule.<br>Valid values include:<br>- `DISABLED`: The rule is disabled. EventBridge does not match any events against the rule.<br>- `ENABLED`: The rule is enabled. EventBridge matches events against the rule, except for Amazon Web Services management events delivered through CloudTrail.<br>- `ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS`: The rule is enabled for all events, including Amazon Web Services management events delivered through CloudTrail.<br>Management events provide visibility into management operations that are performed on resources in your Amazon Web Services account. These are also known as control plane operations. For more information, see [Logging management events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html#logging-management-events) in the CloudTrail User Guide, and [Filtering management events from Amazon Web Services services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-cloudtrail) in the Amazon EventBridge User Guide .<br>This value is only valid for rules on the [default](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is-how-it-works-concepts.html#eb-bus-concepts-buses) event bus or [custom event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-create-event-bus.html). It does not apply to [partner event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-saas.html). |
| `Description` | string | no | length 0..512 | The description of the rule. |
| `ScheduleExpression` | string | no | length 0..256 | The scheduling expression. For example, "cron(0 20 \* \* ? \*)", "rate(5 minutes)". For more information, see [Creating an Amazon EventBridge rule that runs on a schedule](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-create-rule-schedule.html). |
| `RoleArn` | string | no | length 1..1600 | The Amazon Resource Name (ARN) of the role that is used for target invocation.<br>If you're setting an event bus in another account as the target and that account granted permission to your account through an organization instead of directly by the account ID, you must specify a `RoleArn` with proper permissions in the `Target` structure, instead of here in this parameter. |
| `ManagedBy` | string | no | length 1..128 | If the rule was created on behalf of your account by an Amazon Web Services service, this field displays the principal name of the service that created the rule. |
| `EventBusName` | string | no | length 1..256; pattern `^[/\.\-_A-Za-z0-9]+$` | The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used. |

### RuleState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS` |  |

### RunCommandParameters

- Kind: structure
- This parameter contains the criteria (either InstanceIds or a tag) used to specify which EC2 instances are to be sent the command.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunCommandTargets` | list<[RunCommandTarget](shapes-1.md#runcommandtarget)> | yes | length 1..5 | Currently, we support including only one RunCommandTarget block, which specifies either an array of InstanceIds or a tag. |

### RunCommandTarget

- Kind: structure
- Information about the EC2 instances that are to be sent the command, specified as key-value pairs. Each `RunCommandTarget` block can include only one key, but this key may specify multiple values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | Can be either `tag:` tag-key or `InstanceIds`. |
| `Values` | list<string> | yes | length 1..50 | If `Key` is `tag:` tag-key, `Values` is a list of tag values. If `Key` is `InstanceIds`, `Values` is a list of Amazon EC2 instance IDs. |

### SageMakerPipelineParameter

- Kind: structure
- Name/Value pair of a parameter to start execution of a SageMaker AI Model Building Pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | Name of parameter to start execution of a SageMaker AI Model Building Pipeline. |
| `Value` | string | yes | length 0..1024 | Value of parameter to start execution of a SageMaker AI Model Building Pipeline. |

### SageMakerPipelineParameters

- Kind: structure
- These are custom parameters to use when the target is a SageMaker AI Model Building Pipeline that starts based on EventBridge events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineParameterList` | list<[SageMakerPipelineParameter](shapes-1.md#sagemakerpipelineparameter)> | no | length 0..200 | List of Parameter names and values for SageMaker AI Model Building Pipeline execution. |

### Secondary

- Kind: structure
- The secondary Region that processes events when failover is triggered or replication is enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Route` | string | yes | length 9..20; pattern `^[\-a-z0-9]+$` | Defines the secondary Region. |

### SqsParameters

- Kind: structure
- The custom parameters for EventBridge to use for a target that is an Amazon SQS fair or FIFO queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MessageGroupId` | string | no | length 0..100 | The ID of the message group to use as the target. |

### Tag

- Kind: structure
- A key-value pair associated with an Amazon Web Services resource. In EventBridge, rules and event buses support tagging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | A string you can use to assign a value. The combination of tag keys and values can help you organize and categorize your resources. |
| `Value` | string | yes | length 0..256 | The value for the specified tag key. |

### Target

- Kind: structure
- Targets are the resources to be invoked when a rule is triggered. For a complete list of services and resources that can be set as a target, see [PutTargets](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutTargets.html).<br>If you are setting the event bus of another account as the target, and that account granted permission to your account through an organization instead of directly by the account ID, then you must specify a `RoleArn` with proper permissions in the `Target` structure. For more information, see [Sending and Receiving Events Between Amazon Web Services Accounts](https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-cross-account-event-delivery.html) in the Amazon EventBridge User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The ID of the target within the specified rule. Use this ID to reference the target when updating the rule. We recommend using a memorable and unique string. |
| `Arn` | string | yes | length 1..1600 | The Amazon Resource Name (ARN) of the target. |
| `RoleArn` | string | no | length 1..1600 | The Amazon Resource Name (ARN) of the IAM role to be used for this target when the rule is triggered. If one rule triggers multiple targets, you can use a different IAM role for each target. |
| `Input` | string | no | length 0..8192 | Valid JSON text passed to the target. In this case, nothing from the event itself is passed to the target. For more information, see [The JavaScript Object Notation (JSON) Data Interchange Format](http://www.rfc-editor.org/rfc/rfc7159.txt). |
| `InputPath` | string | no | length 0..256 | The value of the JSONPath that is used for extracting part of the matched event when passing it to the target. You may use JSON dot notation or bracket notation. For more information about JSON paths, see [JSONPath](http://goessner.net/articles/JsonPath/). |
| `InputTransformer` | [InputTransformer](shapes-1.md#inputtransformer) | no |  | Settings to enable you to provide custom input to a target based on certain event data. You can extract one or more key-value pairs from the event and then use that data to send customized input to the target. |
| `KinesisParameters` | [KinesisParameters](shapes-1.md#kinesisparameters) | no |  | The custom parameter you can use to control the shard assignment, when the target is a Kinesis data stream. If you do not include this parameter, the default is to use the `eventId` as the partition key. |
| `RunCommandParameters` | [RunCommandParameters](shapes-1.md#runcommandparameters) | no |  | Parameters used when you are using the rule to invoke Amazon EC2 Run Command. |
| `EcsParameters` | [EcsParameters](shapes-1.md#ecsparameters) | no |  | Contains the Amazon ECS task definition and task count to be used, if the event target is an Amazon ECS task. For more information about Amazon ECS tasks, see [Task Definitions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_defintions.html) in the Amazon EC2 Container Service Developer Guide. |
| `BatchParameters` | [BatchParameters](shapes-1.md#batchparameters) | no |  | If the event target is an Batch job, this contains the job definition, job name, and other parameters. For more information, see [Jobs](https://docs.aws.amazon.com/batch/latest/userguide/jobs.html) in the Batch User Guide. |
| `SqsParameters` | [SqsParameters](shapes-1.md#sqsparameters) | no |  | Contains the message group ID to use when the target is an Amazon SQS fair or FIFO queue.<br>If you specify a fair or FIFO queue as a target, the queue must have content-based deduplication enabled. |
| `HttpParameters` | [HttpParameters](shapes-1.md#httpparameters) | no |  | Contains the HTTP parameters to use when the target is a API Gateway endpoint or EventBridge ApiDestination.<br>If you specify an API Gateway API or EventBridge ApiDestination as a target, you can use this parameter to specify headers, path parameters, and query string keys/values as part of your target invoking request. If you're using ApiDestinations, the corresponding Connection can also have these values configured. In case of any conflicting keys, values from the Connection take precedence. |
| `RedshiftDataParameters` | [RedshiftDataParameters](shapes-1.md#redshiftdataparameters) | no |  | Contains the Amazon Redshift Data API parameters to use when the target is a Amazon Redshift cluster.<br>If you specify a Amazon Redshift Cluster as a Target, you can use this to specify parameters to invoke the Amazon Redshift Data API ExecuteStatement based on EventBridge events. |
| `SageMakerPipelineParameters` | [SageMakerPipelineParameters](shapes-1.md#sagemakerpipelineparameters) | no |  | Contains the SageMaker AI Model Building Pipeline parameters to start execution of a SageMaker AI Model Building Pipeline.<br>If you specify a SageMaker AI Model Building Pipeline as a target, you can use this to specify parameters to start a pipeline execution based on EventBridge events. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | no |  | The `DeadLetterConfig` that defines the target queue to send dead-letter queue events to. |
| `RetryPolicy` | [RetryPolicy](shapes-1.md#retrypolicy) | no |  | The retry policy configuration to use for the dead-letter queue. |
| `AppSyncParameters` | [AppSyncParameters](shapes-1.md#appsyncparameters) | no |  | Contains the GraphQL operation to be parsed and executed, if the event target is an AppSync API. |

### ThrottlingException

- Kind: structure (error, client)
- This request cannot be completed due to throttling issues.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UpdateConnectionApiKeyAuthRequestParameters

- Kind: structure
- Contains the API key authorization parameters to use to update the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiKeyName` | string | no | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$` | The name of the API key to use for authorization. |
| `ApiKeyValue` | string | no | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$`; sensitive | The value associated with the API key to use for authorization. |

### UpdateConnectionAuthRequestParameters

- Kind: structure
- Contains the additional parameters to use for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BasicAuthParameters` | [UpdateConnectionBasicAuthRequestParameters](shapes-1.md#updateconnectionbasicauthrequestparameters) | no |  | The authorization parameters for Basic authorization. |
| `OAuthParameters` | [UpdateConnectionOAuthRequestParameters](shapes-1.md#updateconnectionoauthrequestparameters) | no |  | The authorization parameters for OAuth authorization. |
| `ApiKeyAuthParameters` | [UpdateConnectionApiKeyAuthRequestParameters](shapes-1.md#updateconnectionapikeyauthrequestparameters) | no |  | The authorization parameters for API key authorization. |
| `InvocationHttpParameters` | [ConnectionHttpParameters](shapes-1.md#connectionhttpparameters) | no |  | The additional parameters to use for the connection. |
| `ConnectivityParameters` | [ConnectivityResourceParameters](shapes-1.md#connectivityresourceparameters) | no |  | If you specify a private OAuth endpoint, the parameters for EventBridge to use when authenticating against the endpoint.<br>For more information, see [Authorization methods for connections](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-target-connection-auth.html) in the Amazon EventBridge User Guide . |

### UpdateConnectionBasicAuthRequestParameters

- Kind: structure
- The Basic authorization parameters for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | no | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$` | The user name to use for Basic authorization. |
| `Password` | string | no | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$`; sensitive | The password associated with the user name to use for Basic authorization. |

### UpdateConnectionOAuthClientRequestParameters

- Kind: structure
- The OAuth authorization parameters to use for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientID` | string | no | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$` | The client ID to use for OAuth authorization. |
| `ClientSecret` | string | no | length 1..512; pattern `^[ \t]*[^\x00-\x1F:\x7F]+([ \t]+[^\x00-\x1F:\x7F]+)*[ \t]*$`; sensitive | The client secret assciated with the client ID to use for OAuth authorization. |

### UpdateConnectionOAuthRequestParameters

- Kind: structure
- The OAuth request parameters to use for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientParameters` | [UpdateConnectionOAuthClientRequestParameters](shapes-1.md#updateconnectionoauthclientrequestparameters) | no |  | The client parameters to use for the connection when OAuth is specified as the authorization type. |
| `AuthorizationEndpoint` | string | no | length 1..2048; pattern `^((%[0-9A-Fa-f]{2}\|[-()_.!~*';/?:@\x26=+$,A-Za-z0-9])+)([).!';/?:,])?$` | The URL to the authorization endpoint when OAuth is specified as the authorization type. |
| `HttpMethod` | [ConnectionOAuthHttpMethod](shapes-1.md#connectionoauthhttpmethod) | no |  | The method used to connect to the HTTP endpoint. |
| `OAuthHttpParameters` | [ConnectionHttpParameters](shapes-1.md#connectionhttpparameters) | no |  | The additional HTTP parameters used for the OAuth authorization request. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eventbridge/service/2015-10-07/eventbridge-2015-10-07.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
