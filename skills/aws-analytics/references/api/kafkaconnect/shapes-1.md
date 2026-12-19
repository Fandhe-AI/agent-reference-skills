---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafkaconnect/service/2021-09-14/kafkaconnect-2021-09-14.json
---

# Managed Streaming for Kafka Connect data types (kafkaconnect)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kafkaconnect`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafkaconnect/service/2021-09-14/kafkaconnect-2021-09-14.json#L198-L210 (shape `BadRequestException`, lines 198-210 of the model file, verbatim):

```json
    "com.amazonaws.kafkaconnect#BadRequestException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.kafkaconnect#__string"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>HTTP Status Code 400: Bad request due to incorrect input. Correct your request and then retry it.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### ApacheKafkaCluster

- Kind: structure
- The details of the Apache Kafka cluster to which the connector is connected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bootstrapServers` | string | yes |  | The bootstrap servers of the cluster. |
| `vpc` | [Vpc](shapes-1.md#vpc) | yes |  | Details of an Amazon VPC which has network connectivity to the Apache Kafka cluster. |

### ApacheKafkaClusterDescription

- Kind: structure
- The description of the Apache Kafka cluster to which the connector is connected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bootstrapServers` | string | no |  | The bootstrap servers of the cluster. |
| `vpc` | [VpcDescription](shapes-1.md#vpcdescription) | no |  | Details of an Amazon VPC which has network connectivity to the Apache Kafka cluster. |

### AutoScaling

- Kind: structure
- Specifies how the connector scales.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxWorkerCount` | integer | yes | model default `0` | The maximum number of workers allocated to the connector. |
| `mcuCount` | integer | yes | range 1..8; model default `0` | The number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8. |
| `minWorkerCount` | integer | yes | model default `0` | The minimum number of workers allocated to the connector. |
| `scaleInPolicy` | [ScaleInPolicy](shapes-1.md#scaleinpolicy) | no |  | The scale-in policy for the connector. |
| `scaleOutPolicy` | [ScaleOutPolicy](shapes-1.md#scaleoutpolicy) | no |  | The scale-out policy for the connector. |
| `maxAutoscalingTaskCount` | integer | no | model default `0` | The maximum number of tasks allocated to the connector during autoscaling operations. Must be at least equal to maxWorkerCount. |

### AutoScalingDescription

- Kind: structure
- Information about the auto scaling parameters for the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxWorkerCount` | integer | no | model default `0` | The maximum number of workers allocated to the connector. |
| `mcuCount` | integer | no | model default `0` | The number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8. |
| `minWorkerCount` | integer | no | model default `0` | The minimum number of workers allocated to the connector. |
| `scaleInPolicy` | [ScaleInPolicyDescription](shapes-1.md#scaleinpolicydescription) | no |  | The scale-in policy for the connector. |
| `scaleOutPolicy` | [ScaleOutPolicyDescription](shapes-1.md#scaleoutpolicydescription) | no |  | The scale-out policy for the connector. |
| `maxAutoscalingTaskCount` | integer | no | model default `0` | The maximum number of tasks allocated to the connector during autoscaling operations. Must be at least equal to maxWorkerCount. |

### AutoScalingUpdate

- Kind: structure
- The updates to the auto scaling parameters for the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxWorkerCount` | integer | yes | model default `0` | The target maximum number of workers allocated to the connector. |
| `mcuCount` | integer | yes | range 1..8; model default `0` | The target number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8. |
| `minWorkerCount` | integer | yes | model default `0` | The target minimum number of workers allocated to the connector. |
| `scaleInPolicy` | [ScaleInPolicyUpdate](shapes-1.md#scaleinpolicyupdate) | yes |  | The target scale-in policy for the connector. |
| `scaleOutPolicy` | [ScaleOutPolicyUpdate](shapes-1.md#scaleoutpolicyupdate) | yes |  | The target scale-out policy for the connector. |
| `maxAutoscalingTaskCount` | integer | no | model default `0` | The maximum number of tasks allocated to the connector during autoscaling operations. Must be at least equal to maxWorkerCount. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- HTTP Status Code 400: Bad request due to incorrect input. Correct your request and then retry it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Capacity

- Kind: structure
- Information about the capacity of the connector, whether it is auto scaled or provisioned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoScaling` | [AutoScaling](shapes-1.md#autoscaling) | no |  | Information about the auto scaling parameters for the connector. |
| `provisionedCapacity` | [ProvisionedCapacity](shapes-1.md#provisionedcapacity) | no |  | Details about a fixed capacity allocated to a connector. |

### CapacityDescription

- Kind: structure
- A description of the connector's capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoScaling` | [AutoScalingDescription](shapes-1.md#autoscalingdescription) | no |  | Describes the connector's auto scaling capacity. |
| `provisionedCapacity` | [ProvisionedCapacityDescription](shapes-1.md#provisionedcapacitydescription) | no |  | Describes a connector's provisioned capacity. |

### CapacityUpdate

- Kind: structure
- The target capacity for the connector. The capacity can be auto scaled or provisioned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoScaling` | [AutoScalingUpdate](shapes-1.md#autoscalingupdate) | no |  | The target auto scaling setting. |
| `provisionedCapacity` | [ProvisionedCapacityUpdate](shapes-1.md#provisionedcapacityupdate) | no |  | The target settings for provisioned capacity. |

### CloudWatchLogsLogDelivery

- Kind: structure
- The settings for delivering connector logs to Amazon CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Whether log delivery to Amazon CloudWatch Logs is enabled. |
| `logGroup` | string | no |  | The name of the CloudWatch log group that is the destination for log delivery. |

### CloudWatchLogsLogDeliveryDescription

- Kind: structure
- A description of the log delivery settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no | model default `false` | Whether log delivery to Amazon CloudWatch Logs is enabled. |
| `logGroup` | string | no |  | The name of the CloudWatch log group that is the destination for log delivery. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- HTTP Status Code 409: Conflict. A resource with this name already exists. Retry your request with another name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConnectorOperationStep

- Kind: structure
- Details of a step that is involved in a connector's operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stepType` | string | no |  | The step type of the operation. |
| `stepState` | string | no |  | The step state of the operation. |

### ConnectorOperationSummary

- Kind: structure
- Summary of a connector operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorOperationArn` | string | no |  | The Amazon Resource Name (ARN) of the connector operation. |
| `connectorOperationType` | string | no |  | The type of connector operation performed. |
| `connectorOperationState` | string | no |  | The state of the connector operation. |
| `creationTime` | timestamp | no |  | The time when operation was created. |
| `endTime` | timestamp | no |  | The time when operation ended. |

### ConnectorSummary

- Kind: structure
- Summary of a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacity` | [CapacityDescription](shapes-1.md#capacitydescription) | no |  | The connector's compute capacity settings. |
| `connectorArn` | string | no |  | The Amazon Resource Name (ARN) of the connector. |
| `connectorDescription` | string | no |  | The description of the connector. |
| `connectorName` | string | no |  | The name of the connector. |
| `connectorState` | string | no |  | The state of the connector. |
| `creationTime` | timestamp | no |  | The time that the connector was created. |
| `currentVersion` | string | no |  | The current version of the connector. |
| `kafkaCluster` | [KafkaClusterDescription](shapes-1.md#kafkaclusterdescription) | no |  | The details of the Apache Kafka cluster to which the connector is connected. |
| `kafkaClusterClientAuthentication` | [KafkaClusterClientAuthenticationDescription](shapes-1.md#kafkaclusterclientauthenticationdescription) | no |  | The type of client authentication used to connect to the Apache Kafka cluster. The value is NONE when no client authentication is used. |
| `kafkaClusterEncryptionInTransit` | [KafkaClusterEncryptionInTransitDescription](shapes-1.md#kafkaclusterencryptionintransitdescription) | no |  | Details of encryption in transit to the Apache Kafka cluster. |
| `kafkaConnectVersion` | string | no |  | The version of Kafka Connect. It has to be compatible with both the Apache Kafka cluster's version and the plugins. |
| `logDelivery` | [LogDeliveryDescription](shapes-1.md#logdeliverydescription) | no |  | The settings for delivering connector logs to Amazon CloudWatch Logs. |
| `networkType` | string | no |  | The network type of the connector. It gives connectors connectivity to either IPv4 (IPV4) or IPv4 and IPv6 (DUAL) destinations. Defaults to IPV4. |
| `plugins` | list<[PluginDescription](shapes-1.md#plugindescription)> | no |  | Specifies which plugins were used for this connector. |
| `serviceExecutionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role used by the connector to access Amazon Web Services resources. |
| `workerConfiguration` | [WorkerConfigurationDescription](shapes-1.md#workerconfigurationdescription) | no |  | The worker configurations that are in use with the connector. |

### CustomPlugin

- Kind: structure
- A plugin is an Amazon Web Services resource that contains the code that defines a connector's logic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customPluginArn` | string | yes |  | The Amazon Resource Name (ARN) of the custom plugin. |
| `revision` | long | yes | range 1..9223372036854775807; model default `0` | The revision of the custom plugin. |

### CustomPluginDescription

- Kind: structure
- Details about a custom plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customPluginArn` | string | no |  | The Amazon Resource Name (ARN) of the custom plugin. |
| `revision` | long | no | model default `0` | The revision of the custom plugin. |

### CustomPluginFileDescription

- Kind: structure
- Details about a custom plugin file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileMd5` | string | no |  | The hex-encoded MD5 checksum of the custom plugin file. You can use it to validate the file. |
| `fileSize` | long | no | model default `0` | The size in bytes of the custom plugin file. You can use it to validate the file. |

### CustomPluginLocation

- Kind: structure
- Information about the location of a custom plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Location` | [S3Location](shapes-1.md#s3location) | yes |  | The S3 bucket Amazon Resource Name (ARN), file key, and object version of the plugin file stored in Amazon S3. |

### CustomPluginLocationDescription

- Kind: structure
- Information about the location of a custom plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Location` | [S3LocationDescription](shapes-1.md#s3locationdescription) | no |  | The S3 bucket Amazon Resource Name (ARN), file key, and object version of the plugin file stored in Amazon S3. |

### CustomPluginRevisionSummary

- Kind: structure
- Details about the revision of a custom plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentType` | string | no |  | The format of the plugin file. |
| `creationTime` | timestamp | no |  | The time that the custom plugin was created. |
| `description` | string | no |  | The description of the custom plugin. |
| `fileDescription` | [CustomPluginFileDescription](shapes-1.md#custompluginfiledescription) | no |  | Details about the custom plugin file. |
| `location` | [CustomPluginLocationDescription](shapes-1.md#custompluginlocationdescription) | no |  | Information about the location of the custom plugin. |
| `revision` | long | no | model default `0` | The revision of the custom plugin. |

### CustomPluginSummary

- Kind: structure
- A summary of the custom plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | timestamp | no |  | The time that the custom plugin was created. |
| `customPluginArn` | string | no |  | The Amazon Resource Name (ARN) of the custom plugin. |
| `customPluginState` | string | no |  | The state of the custom plugin. |
| `description` | string | no |  | A description of the custom plugin. |
| `latestRevision` | [CustomPluginRevisionSummary](shapes-1.md#custompluginrevisionsummary) | no |  | The latest revision of the custom plugin. |
| `name` | string | no |  | The name of the custom plugin. |

### CustomPluginUpdate

- Kind: structure
- Details about a custom plugin to use when you update a connector via `UpdateConnector`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customPluginArn` | string | yes |  | The Amazon Resource Name (ARN) of the custom plugin. |
| `revision` | long | yes | range 1..9223372036854775807 | The revision of the custom plugin. |

### FirehoseLogDelivery

- Kind: structure
- The settings for delivering logs to Amazon Kinesis Data Firehose.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deliveryStream` | string | no |  | The name of the Kinesis Data Firehose delivery stream that is the destination for log delivery. |
| `enabled` | boolean | yes | model default `false` | Specifies whether connector logs get delivered to Amazon Kinesis Data Firehose. |

### FirehoseLogDeliveryDescription

- Kind: structure
- A description of the settings for delivering logs to Amazon Kinesis Data Firehose.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deliveryStream` | string | no |  | The name of the Kinesis Data Firehose delivery stream that is the destination for log delivery. |
| `enabled` | boolean | no | model default `false` | Specifies whether connector logs get delivered to Amazon Kinesis Data Firehose. |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- HTTP Status Code 403: Access forbidden. Correct your credentials and then retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)
- HTTP Status Code 500: Unexpected internal server error. Retrying your request might resolve the issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KafkaCluster

- Kind: structure
- The details of the Apache Kafka cluster to which the connector is connected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apacheKafkaCluster` | [ApacheKafkaCluster](shapes-1.md#apachekafkacluster) | yes |  | The Apache Kafka cluster to which the connector is connected. |

### KafkaClusterClientAuthentication

- Kind: structure
- The client authentication information used in order to authenticate with the Apache Kafka cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authenticationType` | string | yes |  | The type of client authentication used to connect to the Apache Kafka cluster. Value NONE means that no client authentication is used. |

### KafkaClusterClientAuthenticationDescription

- Kind: structure
- The client authentication information used in order to authenticate with the Apache Kafka cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authenticationType` | string | no |  | The type of client authentication used to connect to the Apache Kafka cluster. Value NONE means that no client authentication is used. |

### KafkaClusterDescription

- Kind: structure
- Details of how to connect to the Apache Kafka cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apacheKafkaCluster` | [ApacheKafkaClusterDescription](shapes-1.md#apachekafkaclusterdescription) | no |  | The Apache Kafka cluster to which the connector is connected. |

### KafkaClusterEncryptionInTransit

- Kind: structure
- Details of encryption in transit to the Apache Kafka cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionType` | string | yes |  | The type of encryption in transit to the Apache Kafka cluster. |

### KafkaClusterEncryptionInTransitDescription

- Kind: structure
- The description of the encryption in transit to the Apache Kafka cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionType` | string | no |  | The type of encryption in transit to the Apache Kafka cluster. |

### LogDelivery

- Kind: structure
- Details about log delivery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workerLogDelivery` | [WorkerLogDelivery](shapes-1.md#workerlogdelivery) | yes |  | The workers can send worker logs to different destination types. This configuration specifies the details of these destinations. |

### LogDeliveryDescription

- Kind: structure
- The description of the log delivery settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workerLogDelivery` | [WorkerLogDeliveryDescription](shapes-1.md#workerlogdeliverydescription) | no |  | The workers can send worker logs to different destination types. This configuration specifies the details of these destinations. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- HTTP Status Code 404: Resource not found due to incorrect input. Correct your request and then retry it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Plugin

- Kind: structure
- A plugin is an Amazon Web Services resource that contains the code that defines your connector logic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customPlugin` | [CustomPlugin](shapes-1.md#customplugin) | yes |  | Details about a custom plugin. |

### PluginDescription

- Kind: structure
- The description of the plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customPlugin` | [CustomPluginDescription](shapes-1.md#customplugindescription) | no |  | Details about a custom plugin. |

### PluginUpdate

- Kind: structure
- A custom plugin to use when you update a connector via `UpdateConnector`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customPlugin` | [CustomPluginUpdate](shapes-1.md#custompluginupdate) | yes |  | The custom plugin to use for the connector. |

### ProvisionedCapacity

- Kind: structure
- Details about a connector's provisioned capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcuCount` | integer | yes | range 1..8; model default `0` | The number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8. |
| `workerCount` | integer | yes | model default `0` | The number of workers that are allocated to the connector. |

### ProvisionedCapacityDescription

- Kind: structure
- The description of a connector's provisioned capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcuCount` | integer | no | model default `0` | The number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8. |
| `workerCount` | integer | no | model default `0` | The number of workers that are allocated to the connector. |

### ProvisionedCapacityUpdate

- Kind: structure
- An update to a connector's fixed capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mcuCount` | integer | yes | range 1..8; model default `0` | The number of microcontroller units (MCUs) allocated to each connector worker. The valid values are 1,2,4,8. |
| `workerCount` | integer | yes | model default `0` | The number of workers that are allocated to the connector. |

### S3Location

- Kind: structure
- The location of an object in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketArn` | string | yes |  | The Amazon Resource Name (ARN) of an S3 bucket. |
| `fileKey` | string | yes |  | The file key for an object in an S3 bucket. |
| `objectVersion` | string | no |  | The version of an object in an S3 bucket. |

### S3LocationDescription

- Kind: structure
- The description of the location of an object in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketArn` | string | no |  | The Amazon Resource Name (ARN) of an S3 bucket. |
| `fileKey` | string | no |  | The file key for an object in an S3 bucket. |
| `objectVersion` | string | no |  | The version of an object in an S3 bucket. |

### S3LogDelivery

- Kind: structure
- Details about delivering logs to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | no |  | The name of the S3 bucket that is the destination for log delivery. |
| `enabled` | boolean | yes | model default `false` | Specifies whether connector logs get sent to the specified Amazon S3 destination. |
| `prefix` | string | no |  | The S3 prefix that is the destination for log delivery. |

### S3LogDeliveryDescription

- Kind: structure
- The description of the details about delivering logs to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | no |  | The name of the S3 bucket that is the destination for log delivery. |
| `enabled` | boolean | no | model default `false` | Specifies whether connector logs get sent to the specified Amazon S3 destination. |
| `prefix` | string | no |  | The S3 prefix that is the destination for log delivery. |

### ScaleInPolicy

- Kind: structure
- The scale-in policy for the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuUtilizationPercentage` | integer | yes | range 1..100; model default `0` | Specifies the CPU utilization percentage threshold at which you want connector scale in to be triggered. |

### ScaleInPolicyDescription

- Kind: structure
- The description of the scale-in policy for the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuUtilizationPercentage` | integer | no | model default `0` | Specifies the CPU utilization percentage threshold at which you want connector scale in to be triggered. |

### ScaleInPolicyUpdate

- Kind: structure
- An update to the connector's scale-in policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuUtilizationPercentage` | integer | yes | range 1..100; model default `0` | The target CPU utilization percentage threshold at which you want connector scale in to be triggered. |

### ScaleOutPolicy

- Kind: structure
- The scale-out policy for the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuUtilizationPercentage` | integer | yes | range 1..100; model default `0` | The CPU utilization percentage threshold at which you want connector scale out to be triggered. |

### ScaleOutPolicyDescription

- Kind: structure
- The description of the scale-out policy for the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuUtilizationPercentage` | integer | no | model default `0` | The CPU utilization percentage threshold at which you want connector scale out to be triggered. |

### ScaleOutPolicyUpdate

- Kind: structure
- An update to the connector's scale-out policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuUtilizationPercentage` | integer | yes | range 1..100; model default `0` | The target CPU utilization percentage threshold at which you want connector scale out to be triggered. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- HTTP Status Code 503: Service Unavailable. Retrying your request in some time might resolve the issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StateDescription

- Kind: structure
- Details about the state of a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | A code that describes the state of a resource. |
| `message` | string | no |  | A message that describes the state of a resource. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- HTTP Status Code 429: Limit exceeded. Resource limit reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- HTTP Status Code 401: Unauthorized request. The provided credentials couldn't be validated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Vpc

- Kind: structure
- Information about the VPC in which the connector resides.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `securityGroups` | list<string> | no |  | The security groups for the connector. |
| `subnets` | list<string> | yes |  | The subnets for the connector. |

### VpcDescription

- Kind: structure
- The description of the VPC in which the connector resides.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `securityGroups` | list<string> | no |  | The security groups for the connector. |
| `subnets` | list<string> | no |  | The subnets for the connector. |

### WorkerConfiguration

- Kind: structure
- The configuration of the workers, which are the processes that run the connector logic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revision` | long | yes | range 1..9223372036854775807; model default `0` | The revision of the worker configuration. |
| `workerConfigurationArn` | string | yes |  | The Amazon Resource Name (ARN) of the worker configuration. |

### WorkerConfigurationDescription

- Kind: structure
- The description of the worker configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revision` | long | no | model default `0` | The revision of the worker configuration. |
| `workerConfigurationArn` | string | no |  | The Amazon Resource Name (ARN) of the worker configuration. |

### WorkerConfigurationRevisionDescription

- Kind: structure
- The description of the worker configuration revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | timestamp | no |  | The time that the worker configuration was created. |
| `description` | string | no |  | The description of the worker configuration revision. |
| `propertiesFileContent` | string | no | sensitive | Base64 encoded contents of the connect-distributed.properties file. |
| `revision` | long | no | model default `0` | The description of a revision of the worker configuration. |

### WorkerConfigurationRevisionSummary

- Kind: structure
- The summary of a worker configuration revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | timestamp | no |  | The time that a worker configuration revision was created. |
| `description` | string | no |  | The description of a worker configuration revision. |
| `revision` | long | no | model default `0` | The revision of a worker configuration. |

### WorkerConfigurationSummary

- Kind: structure
- The summary of a worker configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | timestamp | no |  | The time that a worker configuration was created. |
| `description` | string | no |  | The description of a worker configuration. |
| `latestRevision` | [WorkerConfigurationRevisionSummary](shapes-1.md#workerconfigurationrevisionsummary) | no |  | The latest revision of a worker configuration. |
| `name` | string | no |  | The name of the worker configuration. |
| `workerConfigurationArn` | string | no |  | The Amazon Resource Name (ARN) of the worker configuration. |
| `workerConfigurationState` | string | no |  | The state of the worker configuration. |

### WorkerConfigurationUpdate

- Kind: structure
- The worker configuration to use when you update a connector via `UpdateConnector`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revision` | long | yes | range 1..9223372036854775807 | The revision of the worker configuration. |
| `workerConfigurationArn` | string | yes |  | The Amazon Resource Name (ARN) of the worker configuration. |

### WorkerLogDelivery

- Kind: structure
- Workers can send worker logs to different destination types. This configuration specifies the details of these destinations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogs` | [CloudWatchLogsLogDelivery](shapes-1.md#cloudwatchlogslogdelivery) | no |  | Details about delivering logs to Amazon CloudWatch Logs. |
| `firehose` | [FirehoseLogDelivery](shapes-1.md#firehoselogdelivery) | no |  | Details about delivering logs to Amazon Kinesis Data Firehose. |
| `s3` | [S3LogDelivery](shapes-1.md#s3logdelivery) | no |  | Details about delivering logs to Amazon S3. |

### WorkerLogDeliveryDescription

- Kind: structure
- Workers can send worker logs to different destination types. This configuration specifies the details of these destinations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogs` | [CloudWatchLogsLogDeliveryDescription](shapes-1.md#cloudwatchlogslogdeliverydescription) | no |  | Details about delivering logs to Amazon CloudWatch Logs. |
| `firehose` | [FirehoseLogDeliveryDescription](shapes-1.md#firehoselogdeliverydescription) | no |  | Details about delivering logs to Amazon Kinesis Data Firehose. |
| `s3` | [S3LogDeliveryDescription](shapes-1.md#s3logdeliverydescription) | no |  | Details about delivering logs to Amazon S3. |

### WorkerSetting

- Kind: structure
- Details about worker setting of a connector

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacity` | [CapacityDescription](shapes-1.md#capacitydescription) | no |  | Specifies the compute capacity settings of the connector. |
| `plugins` | list<[PluginDescription](shapes-1.md#plugindescription)> | no |  | Specifies which plugins the connector uses. |
| `workerConfiguration` | [WorkerConfigurationDescription](shapes-1.md#workerconfigurationdescription) | no |  | Specifies which worker configuration the connector uses. |
| `useDefaultWorkerConfiguration` | boolean | no | model default `false` | Specifies whether the connector uses the default worker configuration instead of a custom worker configuration. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafkaconnect/service/2021-09-14/kafkaconnect-2021-09-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
