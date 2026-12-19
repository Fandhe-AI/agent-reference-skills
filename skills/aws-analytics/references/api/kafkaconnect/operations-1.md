---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafkaconnect/service/2021-09-14/kafkaconnect-2021-09-14.json
---

# Managed Streaming for Kafka Connect operations (kafkaconnect)

## Signature / Usage

Operations of `kafkaconnect` (sdkId `KafkaConnect`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateConnector`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v1/connectors HTTP/1.1
```

## Options / Props

### `CreateConnector`

- Creates a connector using the specified properties.
- HTTP: `POST /v1/connectors` (success 200)
- CLI: `aws kafkaconnect create-connector`
- boto3: `create_connector` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:CreateConnector`, `kafkaconnect:TagResource`, `iam:PassRole`

Request (`CreateConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `capacity` | [Capacity](shapes-1.md#capacity) | body | yes |  | Information about the capacity allocated to the connector. Exactly one of the two properties must be specified. |
| `connectorConfiguration` | map<string, string> | body | yes | sensitive | A map of keys to values that represent the configuration for the connector. |
| `connectorDescription` | string | body | no | length 0..1024 | A summary description of the connector. |
| `connectorName` | string | body | yes | length 1..128 | The name of the connector. |
| `kafkaCluster` | [KafkaCluster](shapes-1.md#kafkacluster) | body | yes |  | Specifies which Apache Kafka cluster to connect to. |
| `kafkaClusterClientAuthentication` | [KafkaClusterClientAuthentication](shapes-1.md#kafkaclusterclientauthentication) | body | yes |  | Details of the client authentication used by the Apache Kafka cluster. |
| `kafkaClusterEncryptionInTransit` | [KafkaClusterEncryptionInTransit](shapes-1.md#kafkaclusterencryptionintransit) | body | yes |  | Details of encryption in transit to the Apache Kafka cluster. |
| `kafkaConnectVersion` | string | body | yes |  | The version of Kafka Connect. It has to be compatible with both the Apache Kafka cluster's version and the plugins. |
| `logDelivery` | [LogDelivery](shapes-1.md#logdelivery) | body | no |  | Details about log delivery. |
| `networkType` | string | body | no |  | The network type of the connector. It gives connectors connectivity to either IPv4 (IPV4) or IPv4 and IPv6 (DUAL) destinations. Defaults to IPV4. |
| `plugins` | list<[Plugin](shapes-1.md#plugin)> | body | yes |  | Important:<br>Amazon MSK Connect does not currently support specifying multiple plugins as a list. To use more than one plugin for your connector, you can create a single custom plugin using a ZIP file that bundles multiple plugins together.<br>Specifies which plugin to use for the connector. You must specify a single-element list containing one `customPlugin` object. |
| `serviceExecutionRoleArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the IAM role used by the connector to access the Amazon Web Services resources that it needs. The types of resources depends on the logic of the connector. For example, a connector that has Amazon S3 as a destination must have permissions that allow it to write to the S3 destination bucket. |
| `workerConfiguration` | [WorkerConfiguration](shapes-1.md#workerconfiguration) | body | no |  | Specifies which worker configuration to use with the connector. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags you want to attach to the connector. |

Response (`CreateConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body |  | The Amazon Resource Name (ARN) that Amazon assigned to the connector. |
| `connectorName` | string | body |  | The name of the connector. |
| `connectorState` | string | body |  | The state of the connector. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateCustomPlugin`

- Creates a custom plugin using the specified properties.
- HTTP: `POST /v1/custom-plugins` (success 200)
- CLI: `aws kafkaconnect create-custom-plugin`
- boto3: `create_custom_plugin` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:CreateCustomPlugin`, `kafkaconnect:TagResource`

Request (`CreateCustomPluginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `contentType` | string | body | yes |  | The type of the plugin file. |
| `description` | string | body | no | length 0..1024 | A summary description of the custom plugin. |
| `location` | [CustomPluginLocation](shapes-1.md#custompluginlocation) | body | yes |  | Information about the location of a custom plugin. |
| `name` | string | body | yes | length 1..128 | The name of the custom plugin. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags you want to attach to the custom plugin. |

Response (`CreateCustomPluginResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `customPluginArn` | string | body |  | The Amazon Resource Name (ARN) that Amazon assigned to the custom plugin. |
| `customPluginState` | string | body |  | The state of the custom plugin. |
| `name` | string | body |  | The name of the custom plugin. |
| `revision` | long | body | model default `0` | The revision of the custom plugin. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateWorkerConfiguration`

- Creates a worker configuration using the specified properties.
- HTTP: `POST /v1/worker-configurations` (success 200)
- CLI: `aws kafkaconnect create-worker-configuration`
- boto3: `create_worker_configuration` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:CreateWorkerConfiguration`, `kafkaconnect:TagResource`

Request (`CreateWorkerConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `description` | string | body | no | length 0..1024 | A summary description of the worker configuration. |
| `name` | string | body | yes | length 1..128 | The name of the worker configuration. |
| `propertiesFileContent` | string | body | yes | sensitive | Base64 encoded contents of connect-distributed.properties file. |
| `tags` | map<string, string> | body | no | length 0..200 | The tags you want to attach to the worker configuration. |

Response (`CreateWorkerConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | timestamp | body |  | The time that the worker configuration was created. |
| `latestRevision` | [WorkerConfigurationRevisionSummary](shapes-1.md#workerconfigurationrevisionsummary) | body |  | The latest revision of the worker configuration. |
| `name` | string | body |  | The name of the worker configuration. |
| `workerConfigurationArn` | string | body |  | The Amazon Resource Name (ARN) that Amazon assigned to the worker configuration. |
| `workerConfigurationState` | string | body |  | The state of the worker configuration. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteConnector`

- Deletes the specified connector.
- HTTP: `DELETE /v1/connectors/{connectorArn}` (success 200)
- CLI: `aws kafkaconnect delete-connector`
- boto3: `delete_connector` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:DeleteConnector`
- Idempotent

Request (`DeleteConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the connector that you want to delete. |
| `currentVersion` | string | query `currentVersion` | no |  | The current version of the connector that you want to delete. |

Response (`DeleteConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body |  | The Amazon Resource Name (ARN) of the connector that you requested to delete. |
| `connectorState` | string | body |  | The state of the connector that you requested to delete. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteCustomPlugin`

- Deletes a custom plugin.
- HTTP: `DELETE /v1/custom-plugins/{customPluginArn}` (success 200)
- CLI: `aws kafkaconnect delete-custom-plugin`
- boto3: `delete_custom_plugin` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:DeleteCustomPlugin`
- Idempotent

Request (`DeleteCustomPluginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `customPluginArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the custom plugin that you want to delete. |

Response (`DeleteCustomPluginResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `customPluginArn` | string | body |  | The Amazon Resource Name (ARN) of the custom plugin that you requested to delete. |
| `customPluginState` | string | body |  | The state of the custom plugin. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteWorkerConfiguration`

- Deletes the specified worker configuration.
- HTTP: `DELETE /v1/worker-configurations/{workerConfigurationArn}` (success 200)
- CLI: `aws kafkaconnect delete-worker-configuration`
- boto3: `delete_worker_configuration` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:DeleteWorkerConfiguration`
- Idempotent

Request (`DeleteWorkerConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workerConfigurationArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the worker configuration that you want to delete. |

Response (`DeleteWorkerConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workerConfigurationArn` | string | body |  | The Amazon Resource Name (ARN) of the worker configuration that you requested to delete. |
| `workerConfigurationState` | string | body |  | The state of the worker configuration. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DescribeConnector`

- Returns summary information about the connector.
- HTTP: `GET /v1/connectors/{connectorArn}` (success 200)
- CLI: `aws kafkaconnect describe-connector`
- boto3: `describe_connector` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:DescribeConnector`
- Read-only

Request (`DescribeConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the connector that you want to describe. |

Response (`DescribeConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capacity` | [CapacityDescription](shapes-1.md#capacitydescription) | body |  | Information about the capacity of the connector, whether it is auto scaled or provisioned. |
| `connectorArn` | string | body |  | The Amazon Resource Name (ARN) of the connector. |
| `connectorConfiguration` | map<string, string> | body | sensitive | A map of keys to values that represent the configuration for the connector. |
| `connectorDescription` | string | body |  | A summary description of the connector. |
| `connectorName` | string | body |  | The name of the connector. |
| `connectorState` | string | body |  | The state of the connector. |
| `creationTime` | timestamp | body |  | The time the connector was created. |
| `currentVersion` | string | body |  | The current version of the connector. |
| `kafkaCluster` | [KafkaClusterDescription](shapes-1.md#kafkaclusterdescription) | body |  | The Apache Kafka cluster that the connector is connected to. |
| `kafkaClusterClientAuthentication` | [KafkaClusterClientAuthenticationDescription](shapes-1.md#kafkaclusterclientauthenticationdescription) | body |  | The type of client authentication used to connect to the Apache Kafka cluster. The value is NONE when no client authentication is used. |
| `kafkaClusterEncryptionInTransit` | [KafkaClusterEncryptionInTransitDescription](shapes-1.md#kafkaclusterencryptionintransitdescription) | body |  | Details of encryption in transit to the Apache Kafka cluster. |
| `kafkaConnectVersion` | string | body |  | The version of Kafka Connect. It has to be compatible with both the Apache Kafka cluster's version and the plugins. |
| `logDelivery` | [LogDeliveryDescription](shapes-1.md#logdeliverydescription) | body |  | Details about delivering logs to Amazon CloudWatch Logs. |
| `networkType` | string | body |  | The network type of the connector. It gives connectors connectivity to either IPv4 (IPV4) or IPv4 and IPv6 (DUAL) destinations. Defaults to IPV4. |
| `plugins` | list<[PluginDescription](shapes-1.md#plugindescription)> | body |  | Specifies which plugins were used for this connector. |
| `serviceExecutionRoleArn` | string | body |  | The Amazon Resource Name (ARN) of the IAM role used by the connector to access Amazon Web Services resources. |
| `workerConfiguration` | [WorkerConfigurationDescription](shapes-1.md#workerconfigurationdescription) | body |  | Specifies which worker configuration was used for the connector. |
| `stateDescription` | [StateDescription](shapes-1.md#statedescription) | body |  | Details about the state of a connector. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DescribeConnectorOperation`

- Returns information about the specified connector's operations.
- HTTP: `GET /v1/connectorOperations/{connectorOperationArn}` (success 200)
- CLI: `aws kafkaconnect describe-connector-operation`
- boto3: `describe_connector_operation` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:DescribeConnector`, `kafkaconnect:DescribeConnectorOperation`
- Read-only

Request (`DescribeConnectorOperationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorOperationArn` | string | uri | yes |  | ARN of the connector operation to be described. |

Response (`DescribeConnectorOperationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body |  | The Amazon Resource Name (ARN) of the connector. |
| `connectorOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the connector operation. |
| `connectorOperationState` | string | body |  | The state of the connector operation. |
| `connectorOperationType` | string | body |  | The type of connector operation performed. |
| `operationSteps` | list<[ConnectorOperationStep](shapes-1.md#connectoroperationstep)> | body |  | The array of operation steps taken. |
| `originWorkerSetting` | [WorkerSetting](shapes-1.md#workersetting) | body |  | The origin worker setting. |
| `originConnectorConfiguration` | map<string, string> | body | sensitive | The origin connector configuration. |
| `targetWorkerSetting` | [WorkerSetting](shapes-1.md#workersetting) | body |  | The target worker setting. |
| `targetConnectorConfiguration` | map<string, string> | body | sensitive | The target connector configuration. |
| `errorInfo` | [StateDescription](shapes-1.md#statedescription) | body |  |  |
| `creationTime` | timestamp | body |  | The time when the operation was created. |
| `endTime` | timestamp | body |  | The time when the operation ended. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DescribeCustomPlugin`

- A summary description of the custom plugin.
- HTTP: `GET /v1/custom-plugins/{customPluginArn}` (success 200)
- CLI: `aws kafkaconnect describe-custom-plugin`
- boto3: `describe_custom_plugin` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:DescribeCustomPlugin`
- Read-only

Request (`DescribeCustomPluginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `customPluginArn` | string | uri | yes |  | Returns information about a custom plugin. |

Response (`DescribeCustomPluginResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | timestamp | body |  | The time that the custom plugin was created. |
| `customPluginArn` | string | body |  | The Amazon Resource Name (ARN) of the custom plugin. |
| `customPluginState` | string | body |  | The state of the custom plugin. |
| `description` | string | body |  | The description of the custom plugin. |
| `latestRevision` | [CustomPluginRevisionSummary](shapes-1.md#custompluginrevisionsummary) | body |  | The latest successfully created revision of the custom plugin. If there are no successfully created revisions, this field will be absent. |
| `name` | string | body |  | The name of the custom plugin. |
| `stateDescription` | [StateDescription](shapes-1.md#statedescription) | body |  | Details about the state of a custom plugin. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DescribeWorkerConfiguration`

- Returns information about a worker configuration.
- HTTP: `GET /v1/worker-configurations/{workerConfigurationArn}` (success 200)
- CLI: `aws kafkaconnect describe-worker-configuration`
- boto3: `describe_worker_configuration` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:DescribeWorkerConfiguration`
- Read-only

Request (`DescribeWorkerConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workerConfigurationArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the worker configuration that you want to get information about. |

Response (`DescribeWorkerConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | timestamp | body |  | The time that the worker configuration was created. |
| `description` | string | body |  | The description of the worker configuration. |
| `latestRevision` | [WorkerConfigurationRevisionDescription](shapes-1.md#workerconfigurationrevisiondescription) | body |  | The latest revision of the custom configuration. |
| `name` | string | body |  | The name of the worker configuration. |
| `workerConfigurationArn` | string | body |  | The Amazon Resource Name (ARN) of the custom configuration. |
| `workerConfigurationState` | string | body |  | The state of the worker configuration. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListConnectorOperations`

- Lists information about a connector's operation(s).
- HTTP: `GET /v1/connectors/{connectorArn}/operations` (success 200)
- CLI: `aws kafkaconnect list-connector-operations`
- boto3: `list_connector_operations` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:ListConnectorOperations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `connectorOperations`
- Read-only

Request (`ListConnectorOperationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the connector for which to list operations. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of connector operations to fetch in one get request. |
| `nextToken` | string | query `nextToken` | no |  | If the response is truncated, it includes a NextToken. Send this NextToken in a subsequent request to continue listing from where it left off. |

Response (`ListConnectorOperationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorOperations` | list<[ConnectorOperationSummary](shapes-1.md#connectoroperationsummary)> | body |  | An array of connector operation descriptions. |
| `nextToken` | string | body |  | If the response is truncated, it includes a NextToken. Send this NextToken in a subsequent request to continue listing from where it left off. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListConnectors`

- Returns a list of all the connectors in this account and Region. The list is limited to connectors whose name starts with the specified prefix. The response also includes a description of each of the listed connectors.
- HTTP: `GET /v1/connectors` (success 200)
- CLI: `aws kafkaconnect list-connectors`
- boto3: `list_connectors` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:ListConnectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `connectors`
- Read-only

Request (`ListConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorNamePrefix` | string | query `connectorNamePrefix` | no |  | The name prefix that you want to use to search for and list connectors. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of connectors to list in one response. |
| `nextToken` | string | query `nextToken` | no |  | If the response of a ListConnectors operation is truncated, it will include a NextToken. Send this NextToken in a subsequent request to continue listing from where the previous operation left off. |

Response (`ListConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectors` | list<[ConnectorSummary](shapes-1.md#connectorsummary)> | body |  | An array of connector descriptions. |
| `nextToken` | string | body |  | If the response of a ListConnectors operation is truncated, it will include a NextToken. Send this NextToken in a subsequent request to continue listing from where it left off. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListCustomPlugins`

- Returns a list of all of the custom plugins in this account and Region.
- HTTP: `GET /v1/custom-plugins` (success 200)
- CLI: `aws kafkaconnect list-custom-plugins`
- boto3: `list_custom_plugins` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:ListCustomPlugins`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `customPlugins`
- Read-only

Request (`ListCustomPluginsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of custom plugins to list in one response. |
| `nextToken` | string | query `nextToken` | no |  | If the response of a ListCustomPlugins operation is truncated, it will include a NextToken. Send this NextToken in a subsequent request to continue listing from where the previous operation left off. |
| `namePrefix` | string | query `namePrefix` | no |  | Lists custom plugin names that start with the specified text string. |

Response (`ListCustomPluginsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `customPlugins` | list<[CustomPluginSummary](shapes-1.md#custompluginsummary)> | body |  | An array of custom plugin descriptions. |
| `nextToken` | string | body |  | If the response of a ListCustomPlugins operation is truncated, it will include a NextToken. Send this NextToken in a subsequent request to continue listing from where the previous operation left off. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListTagsForResource`

- Lists all the tags attached to the specified resource.
- HTTP: `GET /v1/tags/{resourceArn}`
- CLI: `aws kafkaconnect list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource for which you want to list all attached tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | Lists the tags attached to the specified resource in the corresponding request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListWorkerConfigurations`

- Returns a list of all of the worker configurations in this account and Region.
- HTTP: `GET /v1/worker-configurations` (success 200)
- CLI: `aws kafkaconnect list-worker-configurations`
- boto3: `list_worker_configurations` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:ListWorkerConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `workerConfigurations`
- Read-only

Request (`ListWorkerConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of worker configurations to list in one response. |
| `nextToken` | string | query `nextToken` | no |  | If the response of a ListWorkerConfigurations operation is truncated, it will include a NextToken. Send this NextToken in a subsequent request to continue listing from where the previous operation left off. |
| `namePrefix` | string | query `namePrefix` | no |  | Lists worker configuration names that start with the specified text string. |

Response (`ListWorkerConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | If the response of a ListWorkerConfigurations operation is truncated, it will include a NextToken. Send this NextToken in a subsequent request to continue listing from where the previous operation left off. |
| `workerConfigurations` | list<[WorkerConfigurationSummary](shapes-1.md#workerconfigurationsummary)> | body |  | An array of worker configuration descriptions. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `PauseConnector`

- Pauses the specified connector. The operation runs asynchronously. To track the pause, pass the connector operation ARN from the response to `DescribeConnectorOperation`.
- HTTP: `PUT /v1/connectors/{connectorArn}/pause` (success 200)
- CLI: `aws kafkaconnect pause-connector`
- boto3: `pause_connector` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:PauseConnector`
- Idempotent

Request (`PauseConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the connector that you want to pause. |

Response (`PauseConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body |  | The Amazon Resource Name (ARN) of the connector. |
| `connectorOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the connector operation created to perform the pause. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `RestartConnector`

- Restarts the specified connector. By default, this operation restarts the connector and all of its tasks. This operation is asynchronous and returns a connector operation ARN that you can pass to `DescribeConnectorOperation` to track the state of the restart.
- HTTP: `POST /v1/connectors/{connectorArn}/restart` (success 200)
- CLI: `aws kafkaconnect restart-connector`
- boto3: `restart_connector` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:RestartConnector`

Request (`RestartConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the connector that you want to restart. |
| `onlyFailedTasks` | boolean | query `onlyFailedTasks` | no | model default `false` | Specifies whether to restart only the connector's failed tasks. If `true`, the operation restarts only the tasks that are currently in a failed state, and healthy tasks continue running. If `false` or not specified, the operation restarts the connector and all of its tasks. |

Response (`RestartConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body |  | The Amazon Resource Name (ARN) of the connector. |
| `connectorOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the connector operation created to perform the restart. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ResumeConnector`

- Resumes the specified paused connector. The operation runs asynchronously. To track the resume, pass the connector operation ARN from the response to `DescribeConnectorOperation`.
- HTTP: `PUT /v1/connectors/{connectorArn}/resume` (success 200)
- CLI: `aws kafkaconnect resume-connector`
- boto3: `resume_connector` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:ResumeConnector`
- Idempotent

Request (`ResumeConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the connector that you want to resume. |

Response (`ResumeConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body |  | The Amazon Resource Name (ARN) of the connector. |
| `connectorOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the connector operation created to perform the resume. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `TagResource`

- Attaches tags to the specified resource.
- HTTP: `POST /v1/tags/{resourceArn}`
- CLI: `aws kafkaconnect tag-resource`
- boto3: `tag_resource` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource to which you want to attach tags. |
| `tags` | map<string, string> | body | yes | length 0..200 | The tags that you want to attach to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UntagResource`

- Removes tags from the specified resource.
- HTTP: `DELETE /v1/tags/{resourceArn}`
- CLI: `aws kafkaconnect untag-resource`
- boto3: `untag_resource` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource from which you want to remove tags. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The keys of the tags that you want to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateConnector`

- Updates the specified connector. In the request body, you can update either the connector's worker setting or its connector configuration, but not both in the same request. To update the worker setting, specify one or more of `capacity`, `plugins`, `workerConfiguration`, or `useDefaultWorkerConfiguration`. To update the connector configuration, specify only `connectorConfiguration`.
- HTTP: `PUT /v1/connectors/{connectorArn}` (success 200)
- CLI: `aws kafkaconnect update-connector`
- boto3: `update_connector` (client `kafkaconnect`)
- IAM actions: `kafkaconnect:UpdateConnector`
- Idempotent

Request (`UpdateConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `capacity` | [CapacityUpdate](shapes-1.md#capacityupdate) | body | no |  | The target capacity. |
| `connectorConfiguration` | map<string, string> | body | no | sensitive | A map of keys to values that represent the configuration for the connector. |
| `skipHealthValidation` | boolean | body | no | model default `false` | Specifies whether the update bypasses connector-level and task-level health checks. If `true`, the update skips the health checks. The update stays in effect even if the connector or its tasks are unhealthy, and Amazon MSK Connect doesn't roll it back. If `false` or not specified, the health checks run. If they fail, MSK Connect automatically rolls the connector back to its previous configuration, and the update doesn't take effect. To update a connector that is in the `PAUSED` state, you must set this parameter to `true`. |
| `connectorArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the connector that you want to update. |
| `currentVersion` | string | query `currentVersion` | yes |  | The current version of the connector that you want to update. |
| `plugins` | list<[PluginUpdate](shapes-1.md#pluginupdate)> | body | no |  | Important:<br>Amazon MSK Connect does not currently support specifying multiple plugins as a list. To use more than one plugin for your connector, you can create a single custom plugin using a ZIP file that bundles multiple plugins together.<br>Specifies which plugin to use for the connector. You must specify a single-element list containing one `customPlugin` object. If you don't specify this parameter, the connector keeps its current plugin. |
| `workerConfiguration` | [WorkerConfigurationUpdate](shapes-1.md#workerconfigurationupdate) | body | no |  | The worker configuration to use with the connector. Specify the Amazon Resource Name (ARN) and the revision of the worker configuration. You can't specify both `workerConfiguration` and `useDefaultWorkerConfiguration` in the same request. If you specify neither parameter, the connector keeps its current worker configuration. |
| `useDefaultWorkerConfiguration` | boolean | body | no | model default `false` | Specifies whether to switch the connector to the default worker configuration that Amazon MSK Connect provides. If `true`, the connector stops using its custom worker configuration and uses the default worker configuration instead. If `false` or not specified, the connector keeps its current worker configuration. You can't specify both `useDefaultWorkerConfiguration` and `workerConfiguration` in the same request. |

Response (`UpdateConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body |  | The Amazon Resource Name (ARN) of the connector. |
| `connectorState` | string | body |  | The state of the connector. |
| `connectorOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the connector operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafkaconnect/service/2021-09-14/kafkaconnect-2021-09-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafkaconnect.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/kafkaconnect/2021-09-14/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kafkaconnect/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
