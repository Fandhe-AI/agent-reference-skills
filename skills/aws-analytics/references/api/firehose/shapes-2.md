---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json
---

# Amazon Kinesis Firehose data types (firehose) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `firehose`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json#L7870-L7883 (shape `SplunkRetryOptions`, lines 7870-7883 of the model file, verbatim):

```json
    "com.amazonaws.firehose#SplunkRetryOptions": {
      "type": "structure",
      "members": {
        "DurationInSeconds": {
          "target": "com.amazonaws.firehose#SplunkRetryDurationInSeconds",
          "traits": {
            "smithy.api#documentation": "<p>The total amount of time that Firehose spends on retries. This duration\n         starts after the initial attempt to send data to Splunk fails. It doesn't include the\n         periods during which Firehose waits for acknowledgment from Splunk after each\n         attempt.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Configures retry behavior in case Firehose is unable to deliver\n         documents to Splunk, or if it doesn't receive an acknowledgment from Splunk.</p>"
      }
    },
```

## Options / Props

### AmazonOpenSearchServerlessDestinationConfiguration

- Kind: structure
- Describes the configuration of a destination in the Serverless offering for Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Serverless offering for Amazon OpenSearch Service Configuration API and for indexing documents. |
| `CollectionEndpoint` | string | no | length 1..512; pattern `^https:` | The endpoint to use when communicating with the collection in the Serverless offering for Amazon OpenSearch Service. |
| `IndexName` | string | yes | length 1..80; pattern `.*` | The Serverless offering for Amazon OpenSearch Service index name. |
| `BufferingHints` | [AmazonOpenSearchServerlessBufferingHints](shapes-1.md#amazonopensearchserverlessbufferinghints) | no |  | The buffering options. If no value is specified, the default values for AmazonopensearchserviceBufferingHints are used. |
| `RetryOptions` | [AmazonOpenSearchServerlessRetryOptions](shapes-1.md#amazonopensearchserverlessretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver documents to the Serverless offering for Amazon OpenSearch Service. The default value is 300 (5 minutes). |
| `S3BackupMode` | [AmazonOpenSearchServerlessS3BackupMode](shapes-1.md#amazonopensearchserverlesss3backupmode) | no |  | Defines how documents should be delivered to Amazon S3. When it is set to FailedDocumentsOnly, Firehose writes any documents that could not be indexed to the configured Amazon S3 destination, with AmazonOpenSearchService-failed/ appended to the key prefix. When set to AllDocuments, Firehose delivers all incoming records to Amazon S3, and also writes failed documents with AmazonOpenSearchService-failed/ appended to the prefix. |
| `S3Configuration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | yes |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `VpcConfiguration` | [VpcConfiguration](shapes-2.md#vpcconfiguration) | no |  |  |

### AmazonOpenSearchServerlessDestinationDescription

- Kind: structure
- The destination description in the Serverless offering for Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. |
| `CollectionEndpoint` | string | no | length 1..512; pattern `^https:` | The endpoint to use when communicating with the collection in the Serverless offering for Amazon OpenSearch Service. |
| `IndexName` | string | no | length 1..80; pattern `.*` | The Serverless offering for Amazon OpenSearch Service index name. |
| `BufferingHints` | [AmazonOpenSearchServerlessBufferingHints](shapes-1.md#amazonopensearchserverlessbufferinghints) | no |  | The buffering options. |
| `RetryOptions` | [AmazonOpenSearchServerlessRetryOptions](shapes-1.md#amazonopensearchserverlessretryoptions) | no |  | The Serverless offering for Amazon OpenSearch Service retry options. |
| `S3BackupMode` | [AmazonOpenSearchServerlessS3BackupMode](shapes-1.md#amazonopensearchserverlesss3backupmode) | no |  | The Amazon S3 backup mode. |
| `S3DestinationDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `VpcConfigurationDescription` | [VpcConfigurationDescription](shapes-2.md#vpcconfigurationdescription) | no |  |  |

### AmazonopensearchserviceDestinationConfiguration

- Kind: structure
- Describes the configuration of a destination in Amazon OpenSearch Service

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Amazon OpenSearch Service Configuration API and for indexing documents. |
| `DomainARN` | string | no | length 1..512; pattern `^arn:.*:es:[a-zA-Z0-9\-]+:\d{12}:domain/[a-z][-0-9a-z]{2,27}$` | The ARN of the Amazon OpenSearch Service domain. The IAM role must have permissions for DescribeElasticsearchDomain, DescribeElasticsearchDomains, and DescribeElasticsearchDomainConfig after assuming the role specified in RoleARN. |
| `ClusterEndpoint` | string | no | length 1..512; pattern `^https:` | The endpoint to use when communicating with the cluster. Specify either this ClusterEndpoint or the DomainARN field. |
| `IndexName` | string | yes | length 1..80; pattern `.*` | The ElasticsearAmazon OpenSearch Service index name. |
| `TypeName` | string | no | length 0..100; pattern `.*` | The Amazon OpenSearch Service type name. For Elasticsearch 6.x, there can be only one type per index. If you try to specify a new type for an existing index that already has another type, Firehose returns an error during run time. |
| `IndexRotationPeriod` | [AmazonopensearchserviceIndexRotationPeriod](shapes-1.md#amazonopensearchserviceindexrotationperiod) | no |  | The Amazon OpenSearch Service index rotation period. Index rotation appends a timestamp to the IndexName to facilitate the expiration of old data. |
| `BufferingHints` | [AmazonopensearchserviceBufferingHints](shapes-1.md#amazonopensearchservicebufferinghints) | no |  | The buffering options. If no value is specified, the default values for AmazonopensearchserviceBufferingHints are used. |
| `RetryOptions` | [AmazonopensearchserviceRetryOptions](shapes-1.md#amazonopensearchserviceretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver documents to Amazon OpenSearch Service. The default value is 300 (5 minutes). |
| `S3BackupMode` | [AmazonopensearchserviceS3BackupMode](shapes-1.md#amazonopensearchservices3backupmode) | no |  | Defines how documents should be delivered to Amazon S3. When it is set to FailedDocumentsOnly, Firehose writes any documents that could not be indexed to the configured Amazon S3 destination, with AmazonOpenSearchService-failed/ appended to the key prefix. When set to AllDocuments, Firehose delivers all incoming records to Amazon S3, and also writes failed documents with AmazonOpenSearchService-failed/ appended to the prefix. |
| `S3Configuration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | yes |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `VpcConfiguration` | [VpcConfiguration](shapes-2.md#vpcconfiguration) | no |  |  |
| `DocumentIdOptions` | [DocumentIdOptions](shapes-1.md#documentidoptions) | no |  | Indicates the method for setting up document ID. The supported methods are Firehose generated document ID and OpenSearch Service generated document ID. |

### AmazonopensearchserviceDestinationDescription

- Kind: structure
- The destination description in Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. |
| `DomainARN` | string | no | length 1..512; pattern `^arn:.*:es:[a-zA-Z0-9\-]+:\d{12}:domain/[a-z][-0-9a-z]{2,27}$` | The ARN of the Amazon OpenSearch Service domain. |
| `ClusterEndpoint` | string | no | length 1..512; pattern `^https:` | The endpoint to use when communicating with the cluster. Firehose uses either this ClusterEndpoint or the DomainARN field to send data to Amazon OpenSearch Service. |
| `IndexName` | string | no | length 1..80; pattern `.*` | The Amazon OpenSearch Service index name. |
| `TypeName` | string | no | length 0..100; pattern `.*` | The Amazon OpenSearch Service type name. This applies to Elasticsearch 6.x and lower versions. For Elasticsearch 7.x and OpenSearch Service 1.x, there's no value for TypeName. |
| `IndexRotationPeriod` | [AmazonopensearchserviceIndexRotationPeriod](shapes-1.md#amazonopensearchserviceindexrotationperiod) | no |  | The Amazon OpenSearch Service index rotation period |
| `BufferingHints` | [AmazonopensearchserviceBufferingHints](shapes-1.md#amazonopensearchservicebufferinghints) | no |  | The buffering options. |
| `RetryOptions` | [AmazonopensearchserviceRetryOptions](shapes-1.md#amazonopensearchserviceretryoptions) | no |  | The Amazon OpenSearch Service retry options. |
| `S3BackupMode` | [AmazonopensearchserviceS3BackupMode](shapes-1.md#amazonopensearchservices3backupmode) | no |  | The Amazon S3 backup mode. |
| `S3DestinationDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `VpcConfigurationDescription` | [VpcConfigurationDescription](shapes-2.md#vpcconfigurationdescription) | no |  |  |
| `DocumentIdOptions` | [DocumentIdOptions](shapes-1.md#documentidoptions) | no |  | Indicates the method for setting up document ID. The supported methods are Firehose generated document ID and OpenSearch Service generated document ID. |

### DeliveryStreamDescription

- Kind: structure
- Contains information about a Firehose stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.-]+$` | The name of the Firehose stream. |
| `DeliveryStreamARN` | string | yes | length 1..512; pattern `^arn:.*:firehose:[a-zA-Z0-9\-]+:\d{12}:deliverystream/[a-zA-Z0-9._-]+$` | The Amazon Resource Name (ARN) of the Firehose stream. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `DeliveryStreamStatus` | [DeliveryStreamStatus](shapes-1.md#deliverystreamstatus) | yes |  | The status of the Firehose stream. If the status of a Firehose stream is `CREATING_FAILED`, this status doesn't change, and you can't invoke `CreateDeliveryStream` again on it. However, you can invoke the DeleteDeliveryStream operation to delete it. |
| `FailureDescription` | [FailureDescription](shapes-1.md#failuredescription) | no |  | Provides details in case one of the following operations fails due to an error related to KMS: CreateDeliveryStream, DeleteDeliveryStream, StartDeliveryStreamEncryption, StopDeliveryStreamEncryption. |
| `DeliveryStreamEncryptionConfiguration` | [DeliveryStreamEncryptionConfiguration](shapes-1.md#deliverystreamencryptionconfiguration) | no |  | Indicates the server-side encryption (SSE) status for the Firehose stream. |
| `DeliveryStreamType` | [DeliveryStreamType](shapes-1.md#deliverystreamtype) | yes |  | The Firehose stream type. This can be one of the following values:<br>- `DirectPut`: Provider applications access the Firehose stream directly.<br>- `KinesisStreamAsSource`: The Firehose stream uses a Kinesis data stream as a source. |
| `VersionId` | string | yes | length 1..50; pattern `^[0-9]+$` | Each time the destination is updated for a Firehose stream, the version ID is changed, and the current version ID is required when updating the destination. This is so that the service knows it is applying the changes to the correct version of the delivery stream. |
| `CreateTimestamp` | timestamp | no |  | The date and time that the Firehose stream was created. |
| `LastUpdateTimestamp` | timestamp | no |  | The date and time that the Firehose stream was last updated. |
| `Source` | [SourceDescription](shapes-2.md#sourcedescription) | no |  | If the `DeliveryStreamType` parameter is `KinesisStreamAsSource`, a SourceDescription object describing the source Kinesis data stream. |
| `Destinations` | list<[DestinationDescription](shapes-2.md#destinationdescription)> | yes |  | The destinations. |
| `HasMoreDestinations` | boolean | yes |  | Indicates whether there are more destinations available to list. |

### DestinationDescription

- Kind: structure
- Describes the destination for a Firehose stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9-]+$` | The ID of the destination. |
| `S3DestinationDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  | [Deprecated] The destination in Amazon S3. |
| `ExtendedS3DestinationDescription` | [ExtendedS3DestinationDescription](shapes-1.md#extendeds3destinationdescription) | no |  | The destination in Amazon S3. |
| `RedshiftDestinationDescription` | [RedshiftDestinationDescription](shapes-1.md#redshiftdestinationdescription) | no |  | The destination in Amazon Redshift. |
| `ElasticsearchDestinationDescription` | [ElasticsearchDestinationDescription](shapes-2.md#elasticsearchdestinationdescription) | no |  | The destination in Amazon OpenSearch Service. |
| `AmazonopensearchserviceDestinationDescription` | [AmazonopensearchserviceDestinationDescription](shapes-2.md#amazonopensearchservicedestinationdescription) | no |  | The destination in Amazon OpenSearch Service. |
| `SplunkDestinationDescription` | [SplunkDestinationDescription](shapes-2.md#splunkdestinationdescription) | no |  | The destination in Splunk. |
| `HttpEndpointDestinationDescription` | [HttpEndpointDestinationDescription](shapes-1.md#httpendpointdestinationdescription) | no |  | Describes the specified HTTP endpoint destination. |
| `SnowflakeDestinationDescription` | [SnowflakeDestinationDescription](shapes-2.md#snowflakedestinationdescription) | no |  | Optional description for the destination |
| `AmazonOpenSearchServerlessDestinationDescription` | [AmazonOpenSearchServerlessDestinationDescription](shapes-2.md#amazonopensearchserverlessdestinationdescription) | no |  | The destination in the Serverless offering for Amazon OpenSearch Service. |
| `IcebergDestinationDescription` | [IcebergDestinationDescription](shapes-2.md#icebergdestinationdescription) | no |  | Describes a destination in Apache Iceberg Tables. |

### ElasticsearchDestinationConfiguration

- Kind: structure
- Describes the configuration of a destination in Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Amazon OpenSearch Service Configuration API and for indexing documents. For more information, see [Grant Firehose Access to an Amazon S3 Destination](https://docs.aws.amazon.com/firehose/latest/dev/controlling-access.html#using-iam-s3) and [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `DomainARN` | string | no | length 1..512; pattern `^arn:.*:es:[a-zA-Z0-9\-]+:\d{12}:domain/[a-z][-0-9a-z]{2,27}$` | The ARN of the Amazon OpenSearch Service domain. The IAM role must have permissions for `DescribeDomain`, `DescribeDomains`, and `DescribeDomainConfig` after assuming the role specified in RoleARN. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html).<br>Specify either `ClusterEndpoint` or `DomainARN`. |
| `ClusterEndpoint` | string | no | length 1..512; pattern `^https:` | The endpoint to use when communicating with the cluster. Specify either this `ClusterEndpoint` or the `DomainARN` field. |
| `IndexName` | string | yes | length 1..80; pattern `.*` | The Elasticsearch index name. |
| `TypeName` | string | no | length 0..100; pattern `.*` | The Elasticsearch type name. For Elasticsearch 6.x, there can be only one type per index. If you try to specify a new type for an existing index that already has another type, Firehose returns an error during run time.<br>For Elasticsearch 7.x, don't specify a `TypeName`. |
| `IndexRotationPeriod` | [ElasticsearchIndexRotationPeriod](shapes-1.md#elasticsearchindexrotationperiod) | no |  | The Elasticsearch index rotation period. Index rotation appends a timestamp to the `IndexName` to facilitate the expiration of old data. For more information, see [Index Rotation for the Amazon OpenSearch Service Destination](https://docs.aws.amazon.com/firehose/latest/dev/basic-deliver.html#es-index-rotation). The default value is `OneDay`. |
| `BufferingHints` | [ElasticsearchBufferingHints](shapes-1.md#elasticsearchbufferinghints) | no |  | The buffering options. If no value is specified, the default values for `ElasticsearchBufferingHints` are used. |
| `RetryOptions` | [ElasticsearchRetryOptions](shapes-1.md#elasticsearchretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver documents to Amazon OpenSearch Service. The default value is 300 (5 minutes). |
| `S3BackupMode` | [ElasticsearchS3BackupMode](shapes-1.md#elasticsearchs3backupmode) | no |  | Defines how documents should be delivered to Amazon S3. When it is set to `FailedDocumentsOnly`, Firehose writes any documents that could not be indexed to the configured Amazon S3 destination, with `AmazonOpenSearchService-failed/` appended to the key prefix. When set to `AllDocuments`, Firehose delivers all incoming records to Amazon S3, and also writes failed documents with `AmazonOpenSearchService-failed/` appended to the prefix. For more information, see [Amazon S3 Backup for the Amazon OpenSearch Service Destination](https://docs.aws.amazon.com/firehose/latest/dev/basic-deliver.html#es-s3-backup). Default value is `FailedDocumentsOnly`.<br>You can't change this backup mode after you create the Firehose stream. |
| `S3Configuration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | yes |  | The configuration for the backup Amazon S3 location. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options for your Firehose stream. |
| `VpcConfiguration` | [VpcConfiguration](shapes-2.md#vpcconfiguration) | no |  | The details of the VPC of the Amazon destination. |
| `DocumentIdOptions` | [DocumentIdOptions](shapes-1.md#documentidoptions) | no |  | Indicates the method for setting up document ID. The supported methods are Firehose generated document ID and OpenSearch Service generated document ID. |

### ElasticsearchDestinationDescription

- Kind: structure
- The destination description in Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `DomainARN` | string | no | length 1..512; pattern `^arn:.*:es:[a-zA-Z0-9\-]+:\d{12}:domain/[a-z][-0-9a-z]{2,27}$` | The ARN of the Amazon OpenSearch Service domain. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html).<br>Firehose uses either `ClusterEndpoint` or `DomainARN` to send data to Amazon OpenSearch Service. |
| `ClusterEndpoint` | string | no | length 1..512; pattern `^https:` | The endpoint to use when communicating with the cluster. Firehose uses either this `ClusterEndpoint` or the `DomainARN` field to send data to Amazon OpenSearch Service. |
| `IndexName` | string | no | length 1..80; pattern `.*` | The Elasticsearch index name. |
| `TypeName` | string | no | length 0..100; pattern `.*` | The Elasticsearch type name. This applies to Elasticsearch 6.x and lower versions. For Elasticsearch 7.x and OpenSearch Service 1.x, there's no value for `TypeName`. |
| `IndexRotationPeriod` | [ElasticsearchIndexRotationPeriod](shapes-1.md#elasticsearchindexrotationperiod) | no |  | The Elasticsearch index rotation period |
| `BufferingHints` | [ElasticsearchBufferingHints](shapes-1.md#elasticsearchbufferinghints) | no |  | The buffering options. |
| `RetryOptions` | [ElasticsearchRetryOptions](shapes-1.md#elasticsearchretryoptions) | no |  | The Amazon OpenSearch Service retry options. |
| `S3BackupMode` | [ElasticsearchS3BackupMode](shapes-1.md#elasticsearchs3backupmode) | no |  | The Amazon S3 backup mode. |
| `S3DestinationDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  | The Amazon S3 destination. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options. |
| `VpcConfigurationDescription` | [VpcConfigurationDescription](shapes-2.md#vpcconfigurationdescription) | no |  | The details of the VPC of the Amazon OpenSearch or the Amazon OpenSearch Serverless destination. |
| `DocumentIdOptions` | [DocumentIdOptions](shapes-1.md#documentidoptions) | no |  | Indicates the method for setting up document ID. The supported methods are Firehose generated document ID and OpenSearch Service generated document ID. |

### IcebergDestinationConfiguration

- Kind: structure
- Specifies the destination configure settings for Apache Iceberg Table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationTableConfigurationList` | list<[DestinationTableConfiguration](shapes-1.md#destinationtableconfiguration)> | no |  | Provides a list of `DestinationTableConfigurations` which Firehose uses to deliver data to Apache Iceberg Tables. Firehose will write data with insert if table specific configuration is not provided here. |
| `SchemaEvolutionConfiguration` | [SchemaEvolutionConfiguration](shapes-1.md#schemaevolutionconfiguration) | no |  | The configuration to enable automatic schema evolution.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `TableCreationConfiguration` | [TableCreationConfiguration](shapes-2.md#tablecreationconfiguration) | no |  | The configuration to enable automatic table creation.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `BufferingHints` | [BufferingHints](shapes-1.md#bufferinghints) | no |  |  |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `S3BackupMode` | [IcebergS3BackupMode](shapes-1.md#icebergs3backupmode) | no |  | Describes how Firehose will backup records. Currently,S3 backup only supports `FailedDataOnly`. |
| `RetryOptions` | [RetryOptions](shapes-1.md#retryoptions) | no |  |  |
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling Apache Iceberg Tables. |
| `AppendOnly` | boolean | no |  | Describes whether all incoming data for this delivery stream will be append only (inserts only and not for updates and deletes) for Iceberg delivery. This feature is only applicable for Apache Iceberg Tables.<br>The default value is false. If you set this value to true, Firehose automatically increases the throughput limit of a stream based on the throttling levels of the stream. If you set this parameter to true for a stream with updates and deletes, you will see out of order delivery. |
| `CatalogConfiguration` | [CatalogConfiguration](shapes-1.md#catalogconfiguration) | yes |  | Configuration describing where the destination Apache Iceberg Tables are persisted. |
| `S3Configuration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | yes |  |  |

### IcebergDestinationDescription

- Kind: structure
- Describes a destination in Apache Iceberg Tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationTableConfigurationList` | list<[DestinationTableConfiguration](shapes-1.md#destinationtableconfiguration)> | no |  | Provides a list of `DestinationTableConfigurations` which Firehose uses to deliver data to Apache Iceberg Tables. Firehose will write data with insert if table specific configuration is not provided here. |
| `SchemaEvolutionConfiguration` | [SchemaEvolutionConfiguration](shapes-1.md#schemaevolutionconfiguration) | no |  | The description of automatic schema evolution configuration.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `TableCreationConfiguration` | [TableCreationConfiguration](shapes-2.md#tablecreationconfiguration) | no |  | The description of table creation configuration.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `BufferingHints` | [BufferingHints](shapes-1.md#bufferinghints) | no |  |  |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `S3BackupMode` | [IcebergS3BackupMode](shapes-1.md#icebergs3backupmode) | no |  | Describes how Firehose will backup records. Currently,Firehose only supports `FailedDataOnly`. |
| `RetryOptions` | [RetryOptions](shapes-1.md#retryoptions) | no |  |  |
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling Apache Iceberg Tables. |
| `AppendOnly` | boolean | no |  | Describes whether all incoming data for this delivery stream will be append only (inserts only and not for updates and deletes) for Iceberg delivery. This feature is only applicable for Apache Iceberg Tables.<br>The default value is false. If you set this value to true, Firehose automatically increases the throughput limit of a stream based on the throttling levels of the stream. If you set this parameter to true for a stream with updates and deletes, you will see out of order delivery. |
| `CatalogConfiguration` | [CatalogConfiguration](shapes-1.md#catalogconfiguration) | no |  | Configuration describing where the destination Iceberg tables are persisted. |
| `S3DestinationDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  |  |

### IcebergDestinationUpdate

- Kind: structure
- Describes an update for a destination in Apache Iceberg Tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationTableConfigurationList` | list<[DestinationTableConfiguration](shapes-1.md#destinationtableconfiguration)> | no |  | Provides a list of `DestinationTableConfigurations` which Firehose uses to deliver data to Apache Iceberg Tables. Firehose will write data with insert if table specific configuration is not provided here. |
| `SchemaEvolutionConfiguration` | [SchemaEvolutionConfiguration](shapes-1.md#schemaevolutionconfiguration) | no |  | The configuration to enable automatic schema evolution.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `TableCreationConfiguration` | [TableCreationConfiguration](shapes-2.md#tablecreationconfiguration) | no |  | The configuration to enable automatic table creation.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `BufferingHints` | [BufferingHints](shapes-1.md#bufferinghints) | no |  |  |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `S3BackupMode` | [IcebergS3BackupMode](shapes-1.md#icebergs3backupmode) | no |  | Describes how Firehose will backup records. Currently,Firehose only supports `FailedDataOnly`. |
| `RetryOptions` | [RetryOptions](shapes-1.md#retryoptions) | no |  |  |
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling Apache Iceberg Tables. |
| `AppendOnly` | boolean | no |  | Describes whether all incoming data for this delivery stream will be append only (inserts only and not for updates and deletes) for Iceberg delivery. This feature is only applicable for Apache Iceberg Tables.<br>The default value is false. If you set this value to true, Firehose automatically increases the throughput limit of a stream based on the throttling levels of the stream. If you set this parameter to true for a stream with updates and deletes, you will see out of order delivery. |
| `CatalogConfiguration` | [CatalogConfiguration](shapes-1.md#catalogconfiguration) | no |  | Configuration describing where the destination Iceberg tables are persisted. |
| `S3Configuration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | no |  |  |

### SnowflakeDestinationDescription

- Kind: structure
- Optional Snowflake destination description

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountUrl` | string | no | length 24..2048; pattern `^.+?\.snowflakecomputing\.com$`; sensitive | URL for accessing your Snowflake account. This URL must include your [account identifier](https://docs.snowflake.com/en/user-guide/admin-account-identifier). Note that the protocol (https://) and port number are optional. |
| `User` | string | no | length 1..255; sensitive | User login name for the Snowflake account. |
| `Database` | string | no | length 1..255; sensitive | All data in Snowflake is maintained in databases. |
| `Schema` | string | no | length 1..255; sensitive | Each database consists of one or more schemas, which are logical groupings of database objects, such as tables and views |
| `Table` | string | no | length 1..255; sensitive | All data in Snowflake is stored in database tables, logically structured as collections of columns and rows. |
| `SnowflakeRoleConfiguration` | [SnowflakeRoleConfiguration](shapes-1.md#snowflakeroleconfiguration) | no |  | Optionally configure a Snowflake role. Otherwise the default user role will be used. |
| `DataLoadingOption` | [SnowflakeDataLoadingOption](shapes-1.md#snowflakedataloadingoption) | no |  | Choose to load JSON keys mapped to table column names or choose to split the JSON payload where content is mapped to a record content column and source metadata is mapped to a record metadata column. |
| `MetaDataColumnName` | string | no | length 1..255; sensitive | The name of the record metadata column |
| `ContentColumnName` | string | no | length 1..255; sensitive | The name of the record content column |
| `SnowflakeVpcConfiguration` | [SnowflakeVpcConfiguration](shapes-1.md#snowflakevpcconfiguration) | no |  | The VPCE ID for Firehose to privately connect with Snowflake. The ID format is com.amazonaws.vpce.[region].vpce-svc-\<[id]>. For more information, see [Amazon PrivateLink & Snowflake](https://docs.snowflake.com/en/user-guide/admin-security-privatelink) |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Snowflake role |
| `RetryOptions` | [SnowflakeRetryOptions](shapes-1.md#snowflakeretryoptions) | no |  | The time period where Firehose will retry sending data to the chosen HTTP endpoint. |
| `S3BackupMode` | [SnowflakeS3BackupMode](shapes-1.md#snowflakes3backupmode) | no |  | Choose an S3 backup mode |
| `S3DestinationDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  |  |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for Snowflake. |
| `BufferingHints` | [SnowflakeBufferingHints](shapes-1.md#snowflakebufferinghints) | no |  | Describes the buffering to perform before delivering data to the Snowflake destination. If you do not specify any value, Firehose uses the default values. |

### SourceDescription

- Kind: structure
- Details about a Kinesis data stream used as the source for a Firehose stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectPutSourceDescription` | [DirectPutSourceDescription](shapes-1.md#directputsourcedescription) | no |  | Details about Direct PUT used as the source for a Firehose stream. |
| `KinesisStreamSourceDescription` | [KinesisStreamSourceDescription](shapes-1.md#kinesisstreamsourcedescription) | no |  | The KinesisStreamSourceDescription value for the source Kinesis data stream. |
| `MSKSourceDescription` | [MSKSourceDescription](shapes-1.md#msksourcedescription) | no |  | The configuration description for the Amazon MSK cluster to be used as the source for a delivery stream. |
| `DatabaseSourceDescription` | [DatabaseSourceDescription](shapes-1.md#databasesourcedescription) | no |  | Details about a database used as the source for a Firehose stream.<br>Amazon Data Firehose is in preview release and is subject to change. |

### SplunkBufferingHints

- Kind: structure
- The buffering options. If no value is specified, the default values for Splunk are used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntervalInSeconds` | integer | no | range 0..60 | Buffer incoming data for the specified period of time, in seconds, before delivering it to the destination. The default value is 60 (1 minute). |
| `SizeInMBs` | integer | no | range 1..5 | Buffer incoming data to the specified size, in MBs, before delivering it to the destination. The default value is 5. |

### SplunkDestinationConfiguration

- Kind: structure
- Describes the configuration of a destination in Splunk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HECEndpoint` | string | yes | length 0..2048; pattern `.*` | The HTTP Event Collector (HEC) endpoint to which Firehose sends your data. |
| `HECEndpointType` | [HECEndpointType](shapes-1.md#hecendpointtype) | yes |  | This type can be either "Raw" or "Event." |
| `HECToken` | string | no | length 0..2048; pattern `.*` | This is a GUID that you obtain from your Splunk cluster when you create a new HEC endpoint. |
| `HECAcknowledgmentTimeoutInSeconds` | integer | no | range 180..600 | The amount of time that Firehose waits to receive an acknowledgment from Splunk after it sends it data. At the end of the timeout period, Firehose either tries to send the data again or considers it an error, based on your retry settings. |
| `RetryOptions` | [SplunkRetryOptions](shapes-2.md#splunkretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver data to Splunk, or if it doesn't receive an acknowledgment of receipt from Splunk. |
| `S3BackupMode` | [SplunkS3BackupMode](shapes-2.md#splunks3backupmode) | no |  | Defines how documents should be delivered to Amazon S3. When set to `FailedEventsOnly`, Firehose writes any data that could not be indexed to the configured Amazon S3 destination. When set to `AllEvents`, Firehose delivers all incoming records to Amazon S3, and also writes failed documents to Amazon S3. The default value is `FailedEventsOnly`.<br>You can update this backup mode from `FailedEventsOnly` to `AllEvents`. You can't update it from `AllEvents` to `FailedEventsOnly`. |
| `S3Configuration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | yes |  | The configuration for the backup Amazon S3 location. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options for your Firehose stream. |
| `BufferingHints` | [SplunkBufferingHints](shapes-2.md#splunkbufferinghints) | no |  | The buffering options. If no value is specified, the default values for Splunk are used. |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for Splunk. |

### SplunkDestinationDescription

- Kind: structure
- Describes a destination in Splunk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HECEndpoint` | string | no | length 0..2048; pattern `.*` | The HTTP Event Collector (HEC) endpoint to which Firehose sends your data. |
| `HECEndpointType` | [HECEndpointType](shapes-1.md#hecendpointtype) | no |  | This type can be either "Raw" or "Event." |
| `HECToken` | string | no | length 0..2048; pattern `.*` | A GUID you obtain from your Splunk cluster when you create a new HEC endpoint. |
| `HECAcknowledgmentTimeoutInSeconds` | integer | no | range 180..600 | The amount of time that Firehose waits to receive an acknowledgment from Splunk after it sends it data. At the end of the timeout period, Firehose either tries to send the data again or considers it an error, based on your retry settings. |
| `RetryOptions` | [SplunkRetryOptions](shapes-2.md#splunkretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver data to Splunk or if it doesn't receive an acknowledgment of receipt from Splunk. |
| `S3BackupMode` | [SplunkS3BackupMode](shapes-2.md#splunks3backupmode) | no |  | Defines how documents should be delivered to Amazon S3. When set to `FailedDocumentsOnly`, Firehose writes any data that could not be indexed to the configured Amazon S3 destination. When set to `AllDocuments`, Firehose delivers all incoming records to Amazon S3, and also writes failed documents to Amazon S3. Default value is `FailedDocumentsOnly`. |
| `S3DestinationDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  | The Amazon S3 destination.> |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options for your Firehose stream. |
| `BufferingHints` | [SplunkBufferingHints](shapes-2.md#splunkbufferinghints) | no |  | The buffering options. If no value is specified, the default values for Splunk are used. |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for Splunk. |

### SplunkDestinationUpdate

- Kind: structure
- Describes an update for a destination in Splunk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HECEndpoint` | string | no | length 0..2048; pattern `.*` | The HTTP Event Collector (HEC) endpoint to which Firehose sends your data. |
| `HECEndpointType` | [HECEndpointType](shapes-1.md#hecendpointtype) | no |  | This type can be either "Raw" or "Event." |
| `HECToken` | string | no | length 0..2048; pattern `.*` | A GUID that you obtain from your Splunk cluster when you create a new HEC endpoint. |
| `HECAcknowledgmentTimeoutInSeconds` | integer | no | range 180..600 | The amount of time that Firehose waits to receive an acknowledgment from Splunk after it sends data. At the end of the timeout period, Firehose either tries to send the data again or considers it an error, based on your retry settings. |
| `RetryOptions` | [SplunkRetryOptions](shapes-2.md#splunkretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver data to Splunk or if it doesn't receive an acknowledgment of receipt from Splunk. |
| `S3BackupMode` | [SplunkS3BackupMode](shapes-2.md#splunks3backupmode) | no |  | Specifies how you want Firehose to back up documents to Amazon S3. When set to `FailedDocumentsOnly`, Firehose writes any data that could not be indexed to the configured Amazon S3 destination. When set to `AllEvents`, Firehose delivers all incoming records to Amazon S3, and also writes failed documents to Amazon S3. The default value is `FailedEventsOnly`.<br>You can update this backup mode from `FailedEventsOnly` to `AllEvents`. You can't update it from `AllEvents` to `FailedEventsOnly`. |
| `S3Update` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | no |  | Your update to the configuration of the backup Amazon S3 location. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options for your Firehose stream. |
| `BufferingHints` | [SplunkBufferingHints](shapes-2.md#splunkbufferinghints) | no |  | The buffering options. If no value is specified, the default values for Splunk are used. |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for Splunk. |

### SplunkRetryOptions

- Kind: structure
- Configures retry behavior in case Firehose is unable to deliver documents to Splunk, or if it doesn't receive an acknowledgment from Splunk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationInSeconds` | integer | no | range 0..7200 | The total amount of time that Firehose spends on retries. This duration starts after the initial attempt to send data to Splunk fails. It doesn't include the periods during which Firehose waits for acknowledgment from Splunk after each attempt. |

### SplunkS3BackupMode

- Kind: enum

| Value | Description |
|---|---|
| `FailedEventsOnly` |  |
| `AllEvents` |  |

### TableCreationConfiguration

- Kind: structure
- The configuration to enable automatic table creation.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Specify whether you want to enable automatic table creation.<br>Amazon Data Firehose is in preview release and is subject to change. |

### Tag

- Kind: structure
- Metadata that you can assign to a Firehose stream, consisting of a key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^(?!aws:)[\p{L}\p{Z}\p{N}_.:\/=+\-@%]*$` | A unique identifier for the tag. Maximum length: 128 characters. Valid characters: Unicode letters, digits, white space, \_ . / = + - % @ |
| `Value` | string | no | length 0..256; pattern `^[\p{L}\p{Z}\p{N}_.:\/=+\-@%]*$` | An optional string, which you can use to describe or define the tag. Maximum length: 256 characters. Valid characters: Unicode letters, digits, white space, \_ . / = + - % @ |

### VpcConfiguration

- Kind: structure
- The details of the VPC of the Amazon OpenSearch or Amazon OpenSearch Serverless destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | yes | length 1..16 | The IDs of the subnets that you want Firehose to use to create ENIs in the VPC of the Amazon OpenSearch Service destination. Make sure that the routing tables and inbound and outbound rules allow traffic to flow from the subnets whose IDs are specified here to the subnets that have the destination Amazon OpenSearch Service endpoints. Firehose creates at least one ENI in each of the subnets that are specified here. Do not delete or modify these ENIs.<br>The number of ENIs that Firehose creates in the subnets specified here scales up and down automatically based on throughput. To enable Firehose to scale up the number of ENIs to match throughput, ensure that you have sufficient quota. To help you calculate the quota you need, assume that Firehose can create up to three ENIs for this Firehose stream for each of the subnets specified here. For more information about ENI quota, see [Network Interfaces](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html#vpc-limits-enis) in the Amazon VPC Quotas topic. |
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that you want the Firehose stream to use to create endpoints in the destination VPC. You can use your existing Firehose delivery role or you can specify a new role. In either case, make sure that the role trusts the Firehose service principal and that it grants the following permissions:<br>- `ec2:DescribeVpcs`<br>- `ec2:DescribeVpcAttribute`<br>- `ec2:DescribeSubnets`<br>- `ec2:DescribeSecurityGroups`<br>- `ec2:DescribeNetworkInterfaces`<br>- `ec2:CreateNetworkInterface`<br>- `ec2:CreateNetworkInterfacePermission`<br>- `ec2:DeleteNetworkInterface`<br>Important:<br>When you specify subnets for delivering data to the destination in a private VPC, make sure you have enough number of free IP addresses in chosen subnets. If there is no available free IP address in a specified subnet, Firehose cannot create or add ENIs for the data delivery in the private VPC, and the delivery will be degraded or fail. |
| `SecurityGroupIds` | list<string> | yes | length 1..5 | The IDs of the security groups that you want Firehose to use when it creates ENIs in the VPC of the Amazon OpenSearch Service destination. You can use the same security group that the Amazon OpenSearch Service domain uses or different ones. If you specify different security groups here, ensure that they allow outbound HTTPS traffic to the Amazon OpenSearch Service domain's security group. Also ensure that the Amazon OpenSearch Service domain's security group allows HTTPS traffic from the security groups specified here. If you use the same security group for both your delivery stream and the Amazon OpenSearch Service domain, make sure the security group inbound rule allows HTTPS traffic. For more information about security group rules, see [Security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_SecurityGroups.html#SecurityGroupRules) in the Amazon VPC documentation. |

### VpcConfigurationDescription

- Kind: structure
- The details of the VPC of the Amazon OpenSearch Service destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | yes | length 1..16 | The IDs of the subnets that Firehose uses to create ENIs in the VPC of the Amazon OpenSearch Service destination. Make sure that the routing tables and inbound and outbound rules allow traffic to flow from the subnets whose IDs are specified here to the subnets that have the destination Amazon OpenSearch Service endpoints. Firehose creates at least one ENI in each of the subnets that are specified here. Do not delete or modify these ENIs.<br>The number of ENIs that Firehose creates in the subnets specified here scales up and down automatically based on throughput. To enable Firehose to scale up the number of ENIs to match throughput, ensure that you have sufficient quota. To help you calculate the quota you need, assume that Firehose can create up to three ENIs for this Firehose stream for each of the subnets specified here. For more information about ENI quota, see [Network Interfaces](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html#vpc-limits-enis) in the Amazon VPC Quotas topic. |
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that the Firehose stream uses to create endpoints in the destination VPC. You can use your existing Firehose delivery role or you can specify a new role. In either case, make sure that the role trusts the Firehose service principal and that it grants the following permissions:<br>- `ec2:DescribeVpcs`<br>- `ec2:DescribeVpcAttribute`<br>- `ec2:DescribeSubnets`<br>- `ec2:DescribeSecurityGroups`<br>- `ec2:DescribeNetworkInterfaces`<br>- `ec2:CreateNetworkInterface`<br>- `ec2:CreateNetworkInterfacePermission`<br>- `ec2:DeleteNetworkInterface`<br>If you revoke these permissions after you create the Firehose stream, Firehose can't scale out by creating more ENIs when necessary. You might therefore see a degradation in performance. |
| `SecurityGroupIds` | list<string> | yes | length 1..5 | The IDs of the security groups that Firehose uses when it creates ENIs in the VPC of the Amazon OpenSearch Service destination. You can use the same security group that the Amazon ES domain uses or different ones. If you specify different security groups, ensure that they allow outbound HTTPS traffic to the Amazon OpenSearch Service domain's security group. Also ensure that the Amazon OpenSearch Service domain's security group allows HTTPS traffic from the security groups specified here. If you use the same security group for both your Firehose stream and the Amazon OpenSearch Service domain, make sure the security group inbound rule allows HTTPS traffic. For more information about security group rules, see [Security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_SecurityGroups.html#SecurityGroupRules) in the Amazon VPC documentation. |
| `VpcId` | string | yes | length 1..1024; pattern `^\S+$` | The ID of the Amazon OpenSearch Service destination's VPC. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `DestinationDescription`: the model description of `S3DestinationDescription` says "[Deprecated] The destination in Amazon S3.".

## Related

- [README](README.md)
