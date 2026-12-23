---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-msk.html
---

# MSK

## Signature / Usage

The object describing an `MSK` event source type. For more information, see [Using AWS Lambda with Amazon MSK](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html) in the *AWS Lambda Developer Guide*.

AWS Serverless Application Model (AWS SAM) generates an [AWS::Lambda::EventSourceMapping](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html) resource when this event type is set.

To use Schema Registry, you need to define specific IAM role permissions for your function. See [Complete setup with IAM roles](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-msk.html#sam-property-function-msk-example-complete) for an example of the required configuration.

### Syntax

To declare this entity in your AWS SAM template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 20 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  BatchSize: Integer
  BisectBatchOnFunctionError: Boolean
  ConsumerGroupId: String
  DestinationConfig: DestinationConfig
  Enabled: Boolean
  FilterCriteria: FilterCriteria
  FunctionResponseTypes: List
  KmsKeyArn: String
  MaximumBatchingWindowInSeconds: Integer
  MaximumRecordAgeInSeconds: Integer
  MaximumRetryAttempts: Integer
  LoggingConfig: LoggingConfig
  MetricsConfig: MetricsConfig
  ProvisionedPollerConfig: ProvisionedPollerConfig
  SchemaRegistryConfig: SchemaRegistryConfig
  SourceAccessConfigurations: SourceAccessConfigurations
  StartingPosition: String
  StartingPositionTimestamp: Double
  Stream: String
  Topics: List
```

### Examples

#### Complete setup with IAM roles

The following example shows a complete setup including the required IAM role configuration for using Schema Registry:

Adapted (not in the official docs): removed the `AccessConfigs` entry (`BASIC_AUTH`) from `SchemaRegistryConfig`, because `SchemaRegistryURI` in this example is an AWS Glue registry.

```yaml
Parameters:
  PreCreatedSubnetOne:
    Type: String
  PreCreatedSubnetTwo:
    Type: String
  MskClusterName4:
    Type: String

Resources:
  MyLambdaExecutionRole:
    Type: AWS::IAM::Role
    Properties:
      AssumeRolePolicyDocument:
        Version: '2012-10-17'
        Statement:
        - Action: [sts:AssumeRole]
          Effect: Allow
          Principal:
            Service: [lambda.amazonaws.com]
      Policies:
      - PolicyName: KafkaClusterPermissions
        PolicyDocument:
          Statement:
          - Action: [kafka:DescribeClusterV2, kafka:GetBootstrapBrokers]
            Effect: Allow
            Resource: 'arn:aws:kafka:us-east-1:123456789012:cluster/*'
      - PolicyName: KafkaAuthPolicy
        PolicyDocument:
          Statement:
          - Action: [secretsmanager:GetSecretValue, kms:Decrypt]
            Effect: "Allow"
            Resource: ['arn:aws:secretsmanager:us-west-2:123456789012:secret:kafkaSecret-******',
                        'arn:aws:kms:us-west-2:123456789012:key/keyId']
      - PolicyName: ENIPolicy
        PolicyDocument:
          Statement:
          - Action: [ec2:CreateNetworkInterface,
              ec2:DescribeNetworkInterfaces, ec2:DescribeVpcs, ec2:DeleteNetworkInterface,
              ec2:DescribeSubnets, ec2:DescribeSecurityGroups]
            Effect: Allow
            Resource: '*'
      - PolicyName: SchemaRegistryPolicy
        PolicyDocument:
          Statement:
          - Action: [glue:GetRegistry]
            Effect: Allow
            Resource: 'arn:aws:glue:{region}:{account-id}:registry/{registry-name}'
      - PolicyName: SchemaVersionsPolicy
        PolicyDocument:
          Statement:
          - Action: [glue:GetSchemaVersion]
            Effect: Allow
            Resource: '*'
      ManagedPolicyArns:
      - !Sub arn:${AWS::Partition}:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
      Tags:
      - {Value: SAM, Key: lambda:createdBy}

  MyMskCluster:
    Type: AWS::MSK::Cluster
    Properties:
      BrokerNodeGroupInfo:
        ClientSubnets:
        - Ref: PreCreatedSubnetOne
        - Ref: PreCreatedSubnetTwo
        InstanceType: kafka.t3.small
        StorageInfo:
          EBSStorageInfo:
            VolumeSize: 1
      ClusterName:
        Ref: MskClusterName4
      KafkaVersion: 3.8.x
      NumberOfBrokerNodes: 2

  MyMskStreamProcessor:
    Type: AWS::Serverless::Function
    Properties:
      Runtime: nodejs18.x
      Handler: index.handler
      CodeUri: ${codeuri}
      Role:
        Fn::GetAtt: [MyLambdaExecutionRole, Arn]
      Events:
        MyMskEvent:
          Type: MSK
          Properties:
            StartingPosition: LATEST
            Stream:
              Ref: MyMskCluster
            SourceAccessConfigurations:
            - Type: SASL_SCRAM_512_AUTH
              URI: !Sub arn:${AWS::Partition}:secretsmanager:us-west-2:123456789012:secret:my-path/my-secret-name-1a2b3c
            Topics:
            - SchemaRegistryTestTopic
            ProvisionedPollerConfig:
              MinimumPollers: 1
            SchemaRegistryConfig:
              SchemaValidationConfigs:
              - Attribute: KEY
              EventRecordFormat: JSON
              SchemaRegistryURI: !Sub arn:${AWS::Partition}:glue:us-west-2:123456789012:registry/myregistry
```

#### ProvisionedPollerConfig example

```yaml
ProvisionedPollerConfig:
  MinimumPollers: 1
  MaximumPollers: 200
```

#### Amazon MSK Example for Existing Cluster

The following is an example of an `MSK` event source type for an Amazon MSK cluster that already exists in an AWS account.

##### YAML

```yaml
Events:
  MSKEvent:
    Type: MSK
    Properties:
      StartingPosition: LATEST
      Stream: arn:aws:kafka:us-east-1:012345678012:cluster/exampleClusterName/abcdefab-1234-abcd-5678-cdef0123ab01-2
      Topics:
        - MyTopic
```

#### Amazon MSK Example for Cluster Declared in Same Template

The following is an example of an `MSK` event source type for an Amazon MSK cluster that is declared in the same template file.

##### YAML

```yaml
Events:
  MSKEvent:
    Type: MSK
    Properties:
      StartingPosition: LATEST
      Stream:
        Ref: MyMskCluster   # This must be the name of an MSK cluster declared in the same template file
      Topics:
        - MyTopic
```

##### MSK Event Source with Schema Registry

The following is an example of an `MSK` event source type configured with a schema registry.

```yaml
Events:
  MSKEvent:
    Type: MSK
    Properties:
      StartingPosition: LATEST
      Stream:
        Ref: MyMskCluster
      Topics:
        - SchemaRegistryTestTopic
      ProvisionedPollerConfig:
        MinimumPollers: 1
      SchemaRegistryConfig:
        SchemaRegistryURI: !Sub arn:${AWS::Partition}:glue:us-west-2:123456789012:registry/myregistry
        EventRecordFormat: JSON
        SchemaValidationConfigs:
          - Attribute: KEY
          - Attribute: VALUE
```

##### MSK Event Source with Confluent Schema Registry

The following is an example of an `MSK` event source type configured with a Confluent Schema Registry.

```yaml
Events:
  MSKEvent:
    Type: MSK
    Properties:
      StartingPosition: LATEST
      Stream:
        Ref: MyMskCluster
      Topics:
        - SchemaRegistryTestTopic
      ProvisionedPollerConfig:
        MinimumPollers: 1
      SchemaRegistryConfig:
        SchemaRegistryURI: https://my-schema-registry.confluent.cloud
        AccessConfigs:
          - Type: BASIC_AUTH
            URI: !Sub arn:${AWS::Partition}:secretsmanager:us-west-2:123456789012:secret:my-secret
        EventRecordFormat: JSON
        SchemaValidationConfigs:
          - Attribute: KEY
          - Attribute: VALUE
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `BatchSize` | Integer | No | 100 | The maximum number of records in each batch that Lambda pulls from your stream or queue and sends to your function. Lambda passes all of the records in the batch to the function in a single call, up to the payload limit for synchronous invocation (6 MB).<br>*Valid Range*: Minimum value of 1. Maximum value of 10,000.<br>*CloudFormation compatibility*: This property is passed directly to the [`BatchSize`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-batchsize) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `BisectBatchOnFunctionError` | Boolean | No | — | If the function returns an error, split the batch in two and retry.<br>*CloudFormation compatibility*: This property is passed directly to the [`BisectBatchOnFunctionError`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-bisectbatchonfunctionerror) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `ConsumerGroupId` | String | No | — | A string that configures how events will be read from Kafka topics.<br>*CloudFormation compatibility*: This property is passed directly to the [`AmazonManagedKafkaConfiguration`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `DestinationConfig` | [DestinationConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-destinationconfig) | No | — | A configuration object that specifies the destination of an event after Lambda processes it.<br>Use this property to specify the destination of failed invocations from the Amazon MSK event source.<br>*CloudFormation compatibility*: This property is passed directly to the [`DestinationConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-destinationconfig.html) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `Enabled` | Boolean | No | — | Disables the event source mapping to pause polling and invocation.<br>*CloudFormation compatibility*: This property is passed directly to the [`Enabled`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-enabled) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `FilterCriteria` | [FilterCriteria](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-filtercriteria.html) | No | — | A object that defines the criteria that determines whether Lambda should process an event. For more information, see [AWS Lambda event filtering](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html) in the *AWS Lambda Developer Guide*.<br>*CloudFormation compatibility*: This property is passed directly to the [`FilterCriteria`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-filtercriteria.html) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `FunctionResponseTypes` | List | No | — | A list of the response types currently applied to the event source mapping. For more information, see [Reporting batch item failures](https://docs.aws.amazon.com/lambda/latest/dg/kafka-retry-configurations.html) in the *AWS Lambda Developer Guide*.<br>*Valid values*: `ReportBatchItemFailures`<br>*CloudFormation compatibility*: This property is passed directly to the [`FunctionResponseTypes`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-functionresponsetypes) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `KmsKeyArn` | String | No | — | The Amazon Resource Name (ARN) of the key to encrypt information related to this event.<br>*CloudFormation compatibility*: This property is passed directly to the [`KmsKeyArn`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-kmskeyarn) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `MaximumBatchingWindowInSeconds` | Integer | No | — | The maximum amount of time to gather records before invoking the function, in seconds.<br>*CloudFormation compatibility*: This property is passed directly to the [`MaximumBatchingWindowInSeconds`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-maximumbatchingwindowinseconds) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `MaximumRecordAgeInSeconds` | Integer | No | — | The maximum age of a record that Lambda sends to a function for processing.<br>*CloudFormation compatibility*: This property is passed directly to the [`MaximumRecordAgeInSeconds`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-maximumrecordageinseconds) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `MaximumRetryAttempts` | Integer | No | — | The maximum number of times to retry when the function returns an error.<br>*CloudFormation compatibility*: This property is passed directly to the [`MaximumRetryAttempts`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-maximumretryattempts) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `LoggingConfig` | [LoggingConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-loggingconfig.html) | No | — | A configuration object that specifies the logging configuration for the event source mapping.<br>*CloudFormation compatibility*: This property is passed directly to the [`LoggingConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-loggingconfig.html) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `MetricsConfig` | [MetricsConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-metricsconfig.html) | No | — | A configuration object that specifies the metrics configuration for the event source mapping.<br>*CloudFormation compatibility*: This property is passed directly to the [`MetricsConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-metricsconfig.html) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `ProvisionedPollerConfig` | [ProvisionedPollerConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-provisionedpollerconfig) | No | — | Configuration to increase the amount of pollers used to compute event source mappings. This configuration allows for a minimum of 1 poller and a maximum of 2000 pollers. For an example, refer to [ProvisionedPollerConfig example](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-msk.html#sam-property-function-msk-example-provisionedpollerconfig).<br>*CloudFormation compatibility*: This property is passed directly to the [`ProvisionedPollerConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-provisionedpollerconfig) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `SchemaRegistryConfig` | SchemaRegistryConfig | No | — | Configuration for using a schema registry with the Kafka event source.<br>**Note**<br>This feature requires `ProvisionedPollerConfig` to be configured.<br>*CloudFormation compatibility:* This property is passed directly to the [`AmazonManagedKafkaEventSourceConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-amazonmanagedkafkaeventsourceconfig) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `SourceAccessConfigurations` | List of [SourceAccessConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-eventsourcemapping-sourceaccessconfiguration.html) | No | — | An array of the authentication protocol, VPC components, or virtual host to secure and define your event source.<br>*Valid values*: `CLIENT_CERTIFICATE_TLS_AUTH` \| `SASL_SCRAM_512_AUTH`<br>*CloudFormation compatibility:* This property is part of the [AmazonManagedKafkaEventSourceConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-eventsourcemapping-amazonmanagedkafkaeventsourceconfig) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `StartingPosition` | String | No | — | The position in a stream from which to start reading.<br>- `AT_TIMESTAMP` – Specify a time from which to start reading records.<br>- `LATEST` – Read only new records.<br>- `TRIM_HORIZON` – Process all available records.<br>*Valid values*: `AT_TIMESTAMP` \| `LATEST` \| `TRIM_HORIZON`<br>*CloudFormation compatibility*: This property is passed directly to the [`StartingPosition`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-startingposition) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `StartingPositionTimestamp` | Double | No | — | The time from which to start reading, in Unix time seconds. Define `StartingPositionTimestamp` when `StartingPosition` is specified as `AT_TIMESTAMP`.<br>*CloudFormation compatibility*: This property is passed directly to the [`StartingPositionTimestamp`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-startingpositiontimestamp) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `Stream` | String | Yes | — | The Amazon Resource Name (ARN) of the data stream or a stream consumer.<br>*CloudFormation compatibility*: This property is passed directly to the [`EventSourceArn`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-eventsourcearn) property of an `AWS::Lambda::EventSourceMapping` resource. |
| `Topics` | List | Yes | — | The name of the Kafka topic.<br>*CloudFormation compatibility*: This property is passed directly to the [`Topics`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-eventsourcemapping.html#cfn-lambda-eventsourcemapping-topics) property of an `AWS::Lambda::EventSourceMapping` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-msk.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-msk.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Callout labels in "Properties" were restored from the rendered page (the Markdown twin dropped them).
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 20 placeholder values in the code on this page in double curly braces (for example `{{Integer}}`); only the braces were removed, leaving the values unchanged.
- The source Markdown twin has stray tab and space characters inside the `Version` value of the first example; the value shown on the rendered page is used.
- Corrected from the official docs: the source says "*Valid values*: `CLIENT_CERTIFICATE_TLS_AUTH`" for `SourceAccessConfigurations`; https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-eventsourcemapping-sourceaccessconfiguration.html (retrieved 2026-12-24) lists both `SASL_SCRAM_512_AUTH` and `CLIENT_CERTIFICATE_TLS_AUTH` for Amazon MSK, and an example on this page uses `SASL_SCRAM_512_AUTH`.
- Corrected from the official docs: the source says "This propertyrty is part of" (typo) in the `SourceAccessConfigurations` description.
- Adapted (not in the official docs): the first example sets `AccessConfigs` with `BASIC_AUTH` for an AWS Glue schema registry; https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-eventsourcemapping-schemaregistryaccessconfig.html (retrieved 2026-12-24) states "If you're working with an AWS Glue schema registry, don't provide authentication details in this object." and https://docs.aws.amazon.com/lambda/latest/dg/services-consume-kafka-events.html (retrieved 2026-12-24) states that Lambda relies on IAM authentication for it.
- Source inconsistency: in the first example, the `KafkaAuthPolicy` statement allows `secretsmanager:GetSecretValue` on `secret:kafkaSecret-******`, while the event source reads `secret:my-path/my-secret-name-1a2b3c`; the values are kept as published.
- Source inconsistency: the `Stream` property is described as "The Amazon Resource Name (ARN) of the data stream or a stream consumer.", while the examples on this page pass an Amazon MSK cluster.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Node.js 18 |  nodejs18.x  | Amazon Linux 2 |  Sep 1, 2025  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; `nodejs18.x` is used in an example on this page.

## Related

- [resources-function](./README.md)
