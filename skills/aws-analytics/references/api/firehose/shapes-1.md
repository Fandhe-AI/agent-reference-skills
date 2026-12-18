---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json
---

# Amazon Kinesis Firehose data types (firehose) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `firehose`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json#L5439-L5449 (shape `NoEncryptionConfig`, lines 5439-5449 of the model file, verbatim):

```json
    "com.amazonaws.firehose#NoEncryptionConfig": {
      "type": "enum",
      "members": {
        "NoEncryption": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "NoEncryption"
          }
        }
      }
    },
```

## Options / Props

### AmazonOpenSearchServerlessBufferingHints

- Kind: structure
- Describes the buffering to perform before delivering data to the Serverless offering for Amazon OpenSearch Service destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntervalInSeconds` | integer | no | range 0..900 | Buffer incoming data for the specified period of time, in seconds, before delivering it to the destination. The default value is 300 (5 minutes). |
| `SizeInMBs` | integer | no | range 1..100 | Buffer incoming data to the specified size, in MBs, before delivering it to the destination. The default value is 5.<br>We recommend setting this parameter to a value greater than the amount of data you typically ingest into the Firehose stream in 10 seconds. For example, if you typically ingest data at 1 MB/sec, the value should be 10 MB or higher. |

### AmazonOpenSearchServerlessDestinationUpdate

- Kind: structure
- Describes an update for a destination in the Serverless offering for Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Serverless offering for Amazon OpenSearch Service Configuration API and for indexing documents. |
| `CollectionEndpoint` | string | no | length 1..512; pattern `^https:` | The endpoint to use when communicating with the collection in the Serverless offering for Amazon OpenSearch Service. |
| `IndexName` | string | no | length 1..80; pattern `.*` | The Serverless offering for Amazon OpenSearch Service index name. |
| `BufferingHints` | [AmazonOpenSearchServerlessBufferingHints](shapes-1.md#amazonopensearchserverlessbufferinghints) | no |  | The buffering options. If no value is specified, AmazonopensearchBufferingHints object default values are used. |
| `RetryOptions` | [AmazonOpenSearchServerlessRetryOptions](shapes-1.md#amazonopensearchserverlessretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver documents to the Serverless offering for Amazon OpenSearch Service. The default value is 300 (5 minutes). |
| `S3Update` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | no |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |

### AmazonOpenSearchServerlessRetryOptions

- Kind: structure
- Configures retry behavior in case Firehose is unable to deliver documents to the Serverless offering for Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationInSeconds` | integer | no | range 0..7200 | After an initial failure to deliver to the Serverless offering for Amazon OpenSearch Service, the total amount of time during which Firehose retries delivery (including the first attempt). After this time has elapsed, the failed documents are written to Amazon S3. Default value is 300 seconds (5 minutes). A value of 0 (zero) results in no retries. |

### AmazonOpenSearchServerlessS3BackupMode

- Kind: enum

| Value | Description |
|---|---|
| `FailedDocumentsOnly` |  |
| `AllDocuments` |  |

### AmazonopensearchserviceBufferingHints

- Kind: structure
- Describes the buffering to perform before delivering data to the Amazon OpenSearch Service destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntervalInSeconds` | integer | no | range 0..900 | Buffer incoming data for the specified period of time, in seconds, before delivering it to the destination. The default value is 300 (5 minutes). |
| `SizeInMBs` | integer | no | range 1..100 | Buffer incoming data to the specified size, in MBs, before delivering it to the destination. The default value is 5.<br>We recommend setting this parameter to a value greater than the amount of data you typically ingest into the Firehose stream in 10 seconds. For example, if you typically ingest data at 1 MB/sec, the value should be 10 MB or higher. |

### AmazonopensearchserviceDestinationUpdate

- Kind: structure
- Describes an update for a destination in Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Amazon OpenSearch Service Configuration API and for indexing documents. |
| `DomainARN` | string | no | length 1..512; pattern `^arn:.*:es:[a-zA-Z0-9\-]+:\d{12}:domain/[a-z][-0-9a-z]{2,27}$` | The ARN of the Amazon OpenSearch Service domain. The IAM role must have permissions for DescribeDomain, DescribeDomains, and DescribeDomainConfig after assuming the IAM role specified in RoleARN. |
| `ClusterEndpoint` | string | no | length 1..512; pattern `^https:` | The endpoint to use when communicating with the cluster. Specify either this ClusterEndpoint or the DomainARN field. |
| `IndexName` | string | no | length 1..80; pattern `.*` | The Amazon OpenSearch Service index name. |
| `TypeName` | string | no | length 0..100; pattern `.*` | The Amazon OpenSearch Service type name. For Elasticsearch 6.x, there can be only one type per index. If you try to specify a new type for an existing index that already has another type, Firehose returns an error during runtime.<br>If you upgrade Elasticsearch from 6.x to 7.x and don’t update your Firehose stream, Firehose still delivers data to Elasticsearch with the old index name and type name. If you want to update your Firehose stream with a new index name, provide an empty string for TypeName. |
| `IndexRotationPeriod` | [AmazonopensearchserviceIndexRotationPeriod](shapes-1.md#amazonopensearchserviceindexrotationperiod) | no |  | The Amazon OpenSearch Service index rotation period. Index rotation appends a timestamp to IndexName to facilitate the expiration of old data. |
| `BufferingHints` | [AmazonopensearchserviceBufferingHints](shapes-1.md#amazonopensearchservicebufferinghints) | no |  | The buffering options. If no value is specified, AmazonopensearchBufferingHints object default values are used. |
| `RetryOptions` | [AmazonopensearchserviceRetryOptions](shapes-1.md#amazonopensearchserviceretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver documents to Amazon OpenSearch Service. The default value is 300 (5 minutes). |
| `S3Update` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | no |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `DocumentIdOptions` | [DocumentIdOptions](shapes-1.md#documentidoptions) | no |  | Indicates the method for setting up document ID. The supported methods are Firehose generated document ID and OpenSearch Service generated document ID. |

### AmazonopensearchserviceIndexRotationPeriod

- Kind: enum

| Value | Description |
|---|---|
| `NoRotation` |  |
| `OneHour` |  |
| `OneDay` |  |
| `OneWeek` |  |
| `OneMonth` |  |

### AmazonopensearchserviceRetryOptions

- Kind: structure
- Configures retry behavior in case Firehose is unable to deliver documents to Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationInSeconds` | integer | no | range 0..7200 | After an initial failure to deliver to Amazon OpenSearch Service, the total amount of time during which Firehose retries delivery (including the first attempt). After this time has elapsed, the failed documents are written to Amazon S3. Default value is 300 seconds (5 minutes). A value of 0 (zero) results in no retries. |

### AmazonopensearchserviceS3BackupMode

- Kind: enum

| Value | Description |
|---|---|
| `FailedDocumentsOnly` |  |
| `AllDocuments` |  |

### AuthenticationConfiguration

- Kind: structure
- The authentication configuration of the Amazon MSK cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the role used to access the Amazon MSK cluster. |
| `Connectivity` | [Connectivity](shapes-1.md#connectivity) | yes |  | The type of connectivity used to access the Amazon MSK cluster. |

### BufferingHints

- Kind: structure
- Describes hints for the buffering to perform before delivering data to the destination. These options are treated as hints, and therefore Firehose might choose to use different values when it is optimal. The `SizeInMBs` and `IntervalInSeconds` parameters are optional. However, if specify a value for one of them, you must also provide a value for the other.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInMBs` | integer | no | range 1..128 | Buffer incoming data to the specified size, in MiBs, before delivering it to the destination. The default value is 5. This parameter is optional but if you specify a value for it, you must also specify a value for `IntervalInSeconds`, and vice versa.<br>We recommend setting this parameter to a value greater than the amount of data you typically ingest into the Firehose stream in 10 seconds. For example, if you typically ingest data at 1 MiB/sec, the value should be 10 MiB or higher. |
| `IntervalInSeconds` | integer | no | range 0..900 | Buffer incoming data for the specified period of time, in seconds, before delivering it to the destination. The default value is 300. This parameter is optional but if you specify a value for it, you must also specify a value for `SizeInMBs`, and vice versa. |

### CatalogConfiguration

- Kind: structure
- Describes the containers where the destination Apache Iceberg Tables are persisted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogARN` | string | no | length 1..512; pattern `^arn:.*:glue:.*:\d{12}:catalog(?:(/[a-z0-9_-]+){1,2})?$` | Specifies the Glue catalog ARN identifier of the destination Apache Iceberg Tables. You must specify the ARN in the format `arn:aws:glue:region:account-id:catalog`. |
| `WarehouseLocation` | string | no | length 1..2048; pattern `^s3:\/\/` | The warehouse location for Apache Iceberg tables. You must configure this when schema evolution and table creation is enabled.<br>Amazon Data Firehose is in preview release and is subject to change. |

### CloudWatchLoggingOptions

- Kind: structure
- Describes the Amazon CloudWatch logging options for your Firehose stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Enables or disables CloudWatch logging. |
| `LogGroupName` | string | no | length 0..512; pattern `^[\.\-_/#A-Za-z0-9]*$` | The CloudWatch group name for logging. This value is required if CloudWatch logging is enabled. |
| `LogStreamName` | string | no | length 0..512; pattern `^[^:*]*$` | The CloudWatch log stream name for logging. This value is required if CloudWatch logging is enabled. |

### CompressionFormat

- Kind: enum

| Value | Description |
|---|---|
| `UNCOMPRESSED` |  |
| `GZIP` |  |
| `ZIP` |  |
| `Snappy` |  |
| `HADOOP_SNAPPY` |  |

### ConcurrentModificationException

- Kind: structure (error, client)
- Another modification has already happened. Fetch `VersionId` again and use it to update the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### Connectivity

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `PRIVATE` |  |

### ContentEncoding

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `GZIP` |  |

### CopyCommand

- Kind: structure
- Describes a `COPY` command for Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataTableName` | string | yes | length 1..512; pattern `.*` | The name of the target table. The table must already exist in the database. |
| `DataTableColumns` | string | no | length 0..10240; pattern `.*` | A comma-separated list of column names. |
| `CopyOptions` | string | no | length 0..10240; pattern `.*` | Optional parameters to use with the Amazon Redshift `COPY` command. For more information, see the "Optional Parameters" section of [Amazon Redshift COPY command](https://docs.aws.amazon.com/redshift/latest/dg/r_COPY.html). Some possible examples that would apply to Firehose are as follows:<br>`delimiter '\t' lzop;` - fields are delimited with "\t" (TAB character) and compressed using lzop.<br>`delimiter '\|'` - fields are delimited with "\|" (this is the default delimiter).<br>`delimiter '\|' escape` - the delimiter should be escaped.<br>`fixedwidth 'venueid:3,venuename:25,venuecity:12,venuestate:2,venueseats:6'` - fields are fixed width in the source, with each width specified after every column in the table.<br>`JSON 's3://mybucket/jsonpaths.txt'` - data is in JSON format, and the path specified is the format of the data.<br>For more examples, see [Amazon Redshift COPY command examples](https://docs.aws.amazon.com/redshift/latest/dg/r_COPY_command_examples.html). |

### DataFormatConversionConfiguration

- Kind: structure
- Specifies that you want Firehose to convert data from the JSON format to the Parquet or ORC format before writing it to Amazon S3. Firehose uses the serializer and deserializer that you specify, in addition to the column information from the Amazon Web Services Glue table, to deserialize your input data from JSON and then serialize it to the Parquet or ORC format. For more information, see [Firehose Record Format Conversion](https://docs.aws.amazon.com/firehose/latest/dev/record-format-conversion.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaConfiguration` | [SchemaConfiguration](shapes-1.md#schemaconfiguration) | no |  | Specifies the Amazon Web Services Glue Data Catalog table that contains the column information. This parameter is required if `Enabled` is set to true. |
| `InputFormatConfiguration` | [InputFormatConfiguration](shapes-1.md#inputformatconfiguration) | no |  | Specifies the deserializer that you want Firehose to use to convert the format of your data from JSON. This parameter is required if `Enabled` is set to true. |
| `OutputFormatConfiguration` | [OutputFormatConfiguration](shapes-1.md#outputformatconfiguration) | no |  | Specifies the serializer that you want Firehose to use to convert the format of your data to the Parquet or ORC format. This parameter is required if `Enabled` is set to true. |
| `Enabled` | boolean | no |  | Defaults to `true`. Set it to `false` if you want to disable format conversion while preserving the configuration details. |

### DatabaseColumnList

- Kind: structure
- The structure used to configure the list of column patterns in source database endpoint for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Include` | list<string> | no |  | The list of column patterns in source database to be included for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Exclude` | list<string> | no |  | The list of column patterns in source database to be excluded for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |

### DatabaseList

- Kind: structure
- The structure used to configure the list of database patterns in source database endpoint for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Include` | list<string> | no |  | The list of database patterns in source database endpoint to be included for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Exclude` | list<string> | no |  | The list of database patterns in source database endpoint to be excluded for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |

### DatabaseSnapshotInfo

- Kind: structure
- The structure that describes the snapshot information of a table in source database endpoint that Firehose reads.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..1024; pattern `^\S+$` | The identifier of the current snapshot of the table in source database endpoint.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Table` | string | yes | length 1..129; pattern `^[\u0001-\uFFFF]*$` | The fully qualified name of the table in source database endpoint that Firehose reads.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `RequestTimestamp` | timestamp | yes |  | The timestamp when the current snapshot is taken on the table.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `RequestedBy` | [SnapshotRequestedBy](shapes-1.md#snapshotrequestedby) | yes |  | The principal that sent the request to take the current snapshot on the table.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Status` | [SnapshotStatus](shapes-1.md#snapshotstatus) | yes |  | The status of the current snapshot of the table.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `FailureDescription` | [FailureDescription](shapes-1.md#failuredescription) | no |  |  |

### DatabaseSourceAuthenticationConfiguration

- Kind: structure
- The structure to configure the authentication methods for Firehose to connect to source database endpoint.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | yes |  |  |

### DatabaseSourceConfiguration

- Kind: structure
- The top level object for configuring streams with database as a source.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [DatabaseType](shapes-1.md#databasetype) | yes |  | The type of database engine. This can be one of the following values.<br>- MySQL<br>- PostgreSQL<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Endpoint` | string | yes | length 1..255; pattern `^(?!\s*$).+$` | The endpoint of the database server.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Port` | integer | yes | range 0..65535 | The port of the database. This can be one of the following values.<br>- 3306 for MySQL database type<br>- 5432 for PostgreSQL database type<br>Amazon Data Firehose is in preview release and is subject to change. |
| `SSLMode` | [SSLMode](shapes-1.md#sslmode) | no |  | The mode to enable or disable SSL when Firehose connects to the database endpoint.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Databases` | [DatabaseList](shapes-1.md#databaselist) | yes |  | The list of database patterns in source database endpoint for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Tables` | [DatabaseTableList](shapes-1.md#databasetablelist) | yes |  | The list of table patterns in source database endpoint for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Columns` | [DatabaseColumnList](shapes-1.md#databasecolumnlist) | no |  | The list of column patterns in source database endpoint for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `SurrogateKeys` | list<string> | no |  | The optional list of table and column names used as unique key columns when taking snapshot if the tables don’t have primary keys configured.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `SnapshotWatermarkTable` | string | yes | length 1..129; pattern `^[\u0001-\uFFFF]*$` | The fully qualified name of the table in source database endpoint that Firehose uses to track snapshot progress.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `DatabaseSourceAuthenticationConfiguration` | [DatabaseSourceAuthenticationConfiguration](shapes-1.md#databasesourceauthenticationconfiguration) | yes |  | The structure to configure the authentication methods for Firehose to connect to source database endpoint.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `DatabaseSourceVPCConfiguration` | [DatabaseSourceVPCConfiguration](shapes-1.md#databasesourcevpcconfiguration) | yes |  | The details of the VPC Endpoint Service which Firehose uses to create a PrivateLink to the database.<br>Amazon Data Firehose is in preview release and is subject to change. |

### DatabaseSourceDescription

- Kind: structure
- The top level object for database source description.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [DatabaseType](shapes-1.md#databasetype) | no |  | The type of database engine. This can be one of the following values.<br>- MySQL<br>- PostgreSQL<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Endpoint` | string | no | length 1..255; pattern `^(?!\s*$).+$` | The endpoint of the database server.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Port` | integer | no | range 0..65535 | The port of the database. This can be one of the following values.<br>- 3306 for MySQL database type<br>- 5432 for PostgreSQL database type<br>Amazon Data Firehose is in preview release and is subject to change. |
| `SSLMode` | [SSLMode](shapes-1.md#sslmode) | no |  | The mode to enable or disable SSL when Firehose connects to the database endpoint.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Databases` | [DatabaseList](shapes-1.md#databaselist) | no |  | The list of database patterns in source database endpoint for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Tables` | [DatabaseTableList](shapes-1.md#databasetablelist) | no |  | The list of table patterns in source database endpoint for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Columns` | [DatabaseColumnList](shapes-1.md#databasecolumnlist) | no |  | The list of column patterns in source database endpoint for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `SurrogateKeys` | list<string> | no |  | The optional list of table and column names used as unique key columns when taking snapshot if the tables don’t have primary keys configured.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `SnapshotWatermarkTable` | string | no | length 1..129; pattern `^[\u0001-\uFFFF]*$` | The fully qualified name of the table in source database endpoint that Firehose uses to track snapshot progress.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `SnapshotInfo` | list<[DatabaseSnapshotInfo](shapes-1.md#databasesnapshotinfo)> | no |  | The structure that describes the snapshot information of a table in source database endpoint that Firehose reads.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `DatabaseSourceAuthenticationConfiguration` | [DatabaseSourceAuthenticationConfiguration](shapes-1.md#databasesourceauthenticationconfiguration) | no |  | The structure to configure the authentication methods for Firehose to connect to source database endpoint.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `DatabaseSourceVPCConfiguration` | [DatabaseSourceVPCConfiguration](shapes-1.md#databasesourcevpcconfiguration) | no |  | The details of the VPC Endpoint Service which Firehose uses to create a PrivateLink to the database.<br>Amazon Data Firehose is in preview release and is subject to change. |

### DatabaseSourceVPCConfiguration

- Kind: structure
- The structure for details of the VPC Endpoint Service which Firehose uses to create a PrivateLink to the database.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointServiceName` | string | yes | length 47..255; pattern `^([a-zA-Z0-9\-\_]+\.){2,3}vpce\.[a-zA-Z0-9\-]*\.vpce-svc\-[a-zA-Z0-9\-]{17}$` | The VPC endpoint service name which Firehose uses to create a PrivateLink to the database. The endpoint service must have the Firehose service principle `firehose.amazonaws.com` as an allowed principal on the VPC endpoint service. The VPC endpoint service name is a string that looks like `com.amazonaws.vpce.<region>.<vpc-endpoint-service-id>`.<br>Amazon Data Firehose is in preview release and is subject to change. |

### DatabaseTableList

- Kind: structure
- The structure used to configure the list of table patterns in source database endpoint for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Include` | list<string> | no |  | The list of table patterns in source database endpoint to be included for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `Exclude` | list<string> | no |  | The list of table patterns in source database endpoint to be excluded for Firehose to read from.<br>Amazon Data Firehose is in preview release and is subject to change. |

### DatabaseType

- Kind: enum

| Value | Description |
|---|---|
| `MySQL` |  |
| `PostgreSQL` |  |

### DefaultDocumentIdFormat

- Kind: enum

| Value | Description |
|---|---|
| `FIREHOSE_DEFAULT` |  |
| `NO_DOCUMENT_ID` |  |

### DeliveryStreamEncryptionConfiguration

- Kind: structure
- Contains information about the server-side encryption (SSE) status for the delivery stream, the type customer master key (CMK) in use, if any, and the ARN of the CMK. You can get `DeliveryStreamEncryptionConfiguration` by invoking the DescribeDeliveryStream operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyARN` | string | no | length 1..512; pattern `^arn:.*:kms:[a-zA-Z0-9\-]+:\d{12}:key/[a-zA-Z_0-9+=,.@\-_/]+$` | If `KeyType` is `CUSTOMER_MANAGED_CMK`, this field contains the ARN of the customer managed CMK. If `KeyType` is `Amazon Web Services_OWNED_CMK`, `DeliveryStreamEncryptionConfiguration` doesn't contain a value for `KeyARN`. |
| `KeyType` | [KeyType](shapes-1.md#keytype) | no |  | Indicates the type of customer master key (CMK) that is used for encryption. The default setting is `Amazon Web Services_OWNED_CMK`. For more information about CMKs, see [Customer Master Keys (CMKs)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#master_keys). |
| `Status` | [DeliveryStreamEncryptionStatus](shapes-1.md#deliverystreamencryptionstatus) | no |  | This is the server-side encryption (SSE) status for the Firehose stream. For a full description of the different values of this status, see StartDeliveryStreamEncryption and StopDeliveryStreamEncryption. If this status is `ENABLING_FAILED` or `DISABLING_FAILED`, it is the status of the most recent attempt to enable or disable SSE, respectively. |
| `FailureDescription` | [FailureDescription](shapes-1.md#failuredescription) | no |  | Provides details in case one of the following operations fails due to an error related to KMS: CreateDeliveryStream, DeleteDeliveryStream, StartDeliveryStreamEncryption, StopDeliveryStreamEncryption. |

### DeliveryStreamEncryptionConfigurationInput

- Kind: structure
- Specifies the type and Amazon Resource Name (ARN) of the CMK to use for Server-Side Encryption (SSE).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyARN` | string | no | length 1..512; pattern `^arn:.*:kms:[a-zA-Z0-9\-]+:\d{12}:key/[a-zA-Z_0-9+=,.@\-_/]+$` | If you set `KeyType` to `CUSTOMER_MANAGED_CMK`, you must specify the Amazon Resource Name (ARN) of the CMK. If you set `KeyType` to `Amazon Web Services_OWNED_CMK`, Firehose uses a service-account CMK. |
| `KeyType` | [KeyType](shapes-1.md#keytype) | yes |  | Indicates the type of customer master key (CMK) to use for encryption. The default setting is `Amazon Web Services_OWNED_CMK`. For more information about CMKs, see [Customer Master Keys (CMKs)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#master_keys). When you invoke CreateDeliveryStream or StartDeliveryStreamEncryption with `KeyType` set to CUSTOMER_MANAGED_CMK, Firehose invokes the Amazon KMS operation [CreateGrant](https://docs.aws.amazon.com/kms/latest/APIReference/API_CreateGrant.html) to create a grant that allows the Firehose service to use the customer managed CMK to perform encryption and decryption. Firehose manages that grant.<br>When you invoke StartDeliveryStreamEncryption to change the CMK for a Firehose stream that is encrypted with a customer managed CMK, Firehose schedules the grant it had on the old CMK for retirement.<br>You can use a CMK of type CUSTOMER_MANAGED_CMK to encrypt up to 500 Firehose streams. If a CreateDeliveryStream or StartDeliveryStreamEncryption operation exceeds this limit, Firehose throws a `LimitExceededException`.<br>Important:<br>To encrypt your Firehose stream, use symmetric CMKs. Firehose doesn't support asymmetric CMKs. For information about symmetric and asymmetric CMKs, see [About Symmetric and Asymmetric CMKs](https://docs.aws.amazon.com/kms/latest/developerguide/symm-asymm-concepts.html) in the Amazon Web Services Key Management Service developer guide. |

### DeliveryStreamEncryptionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `ENABLING` |  |
| `ENABLING_FAILED` |  |
| `DISABLED` |  |
| `DISABLING` |  |
| `DISABLING_FAILED` |  |

### DeliveryStreamFailureType

- Kind: enum

| Value | Description |
|---|---|
| `VPC_ENDPOINT_SERVICE_NAME_NOT_FOUND` |  |
| `VPC_INTERFACE_ENDPOINT_SERVICE_ACCESS_DENIED` |  |
| `RETIRE_KMS_GRANT_FAILED` |  |
| `CREATE_KMS_GRANT_FAILED` |  |
| `KMS_ACCESS_DENIED` |  |
| `DISABLED_KMS_KEY` |  |
| `INVALID_KMS_KEY` |  |
| `KMS_KEY_NOT_FOUND` |  |
| `KMS_OPT_IN_REQUIRED` |  |
| `CREATE_ENI_FAILED` |  |
| `DELETE_ENI_FAILED` |  |
| `SUBNET_NOT_FOUND` |  |
| `SECURITY_GROUP_NOT_FOUND` |  |
| `ENI_ACCESS_DENIED` |  |
| `SUBNET_ACCESS_DENIED` |  |
| `SECURITY_GROUP_ACCESS_DENIED` |  |
| `UNKNOWN_ERROR` |  |

### DeliveryStreamStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATING_FAILED` |  |
| `DELETING` |  |
| `DELETING_FAILED` |  |
| `ACTIVE` |  |

### DeliveryStreamType

- Kind: enum

| Value | Description |
|---|---|
| `DirectPut` |  |
| `KinesisStreamAsSource` |  |
| `MSKAsSource` |  |
| `DatabaseAsSource` |  |

### Deserializer

- Kind: structure
- The deserializer you want Firehose to use for converting the input data from JSON. Firehose then serializes the data to its final format using the Serializer. Firehose supports two types of deserializers: the [Apache Hive JSON SerDe](https://cwiki.apache.org/confluence/display/Hive/LanguageManual+DDL#LanguageManualDDL-JSON) and the [OpenX JSON SerDe](https://github.com/rcongiu/Hive-JSON-Serde).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenXJsonSerDe` | [OpenXJsonSerDe](shapes-1.md#openxjsonserde) | no |  | The OpenX SerDe. Used by Firehose for deserializing data, which means converting it from the JSON format in preparation for serializing it to the Parquet or ORC format. This is one of two deserializers you can choose, depending on which one offers the functionality you need. The other option is the native Hive / HCatalog JsonSerDe. |
| `HiveJsonSerDe` | [HiveJsonSerDe](shapes-1.md#hivejsonserde) | no |  | The native Hive / HCatalog JsonSerDe. Used by Firehose for deserializing data, which means converting it from the JSON format in preparation for serializing it to the Parquet or ORC format. This is one of two deserializers you can choose, depending on which one offers the functionality you need. The other option is the OpenX SerDe. |

### DestinationTableConfiguration

- Kind: structure
- Describes the configuration of a destination in Apache Iceberg Tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationTableName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9\.\_]+$` | Specifies the name of the Apache Iceberg Table. |
| `DestinationDatabaseName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9\.\_]+$` | The name of the Apache Iceberg database. |
| `UniqueKeys` | list<string> | no |  | A list of unique keys for a given Apache Iceberg table. Firehose will use these for running Create, Update, or Delete operations on the given Iceberg table. |
| `PartitionSpec` | [PartitionSpec](shapes-1.md#partitionspec) | no |  | The partition spec configuration for a table that is used by automatic table creation.<br>Amazon Data Firehose is in preview release and is subject to change. |
| `S3ErrorOutputPrefix` | string | no | length 0..1024; pattern `.*` | The table specific S3 error output prefix. All the errors that occurred while delivering to this table will be prefixed with this value in S3 destination. |

### DirectPutSourceConfiguration

- Kind: structure
- The structure that configures parameters such as `ThroughputHintInMBs` for a stream configured with Direct PUT as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThroughputHintInMBs` | integer | yes | range 1..100 | The value that you configure for this parameter is for information purpose only and does not affect Firehose delivery throughput limit. You can use the [Firehose Limits form](https://support.console.aws.amazon.com/support/home#/case/create%3FissueType=service-limit-increase%26limitType=kinesis-firehose-limits) to request a throughput limit increase. |

### DirectPutSourceDescription

- Kind: structure
- The structure that configures parameters such as `ThroughputHintInMBs` for a stream configured with Direct PUT as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThroughputHintInMBs` | integer | no | range 1..100 | The value that you configure for this parameter is for information purpose only and does not affect Firehose delivery throughput limit. You can use the [Firehose Limits form](https://support.console.aws.amazon.com/support/home#/case/create%3FissueType=service-limit-increase%26limitType=kinesis-firehose-limits) to request a throughput limit increase. |

### DocumentIdOptions

- Kind: structure
- Indicates the method for setting up document ID. The supported methods are Firehose generated document ID and OpenSearch Service generated document ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultDocumentIdFormat` | [DefaultDocumentIdFormat](shapes-1.md#defaultdocumentidformat) | yes |  | When the `FIREHOSE_DEFAULT` option is chosen, Firehose generates a unique document ID for each record based on a unique internal identifier. The generated document ID is stable across multiple delivery attempts, which helps prevent the same record from being indexed multiple times with different document IDs.<br>When the `NO_DOCUMENT_ID` option is chosen, Firehose does not include any document IDs in the requests it sends to the Amazon OpenSearch Service. This causes the Amazon OpenSearch Service domain to generate document IDs. In case of multiple delivery attempts, this may cause the same record to be indexed more than once with different document IDs. This option enables write-heavy operations, such as the ingestion of logs and observability data, to consume less resources in the Amazon OpenSearch Service domain, resulting in improved performance. |

### DynamicPartitioningConfiguration

- Kind: structure
- The configuration of the dynamic partitioning mechanism that creates smaller data sets from the streaming data by partitioning it based on partition keys. Currently, dynamic partitioning is only supported for Amazon S3 destinations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetryOptions` | [RetryOptions](shapes-1.md#retryoptions) | no |  | The retry behavior in case Firehose is unable to deliver data to an Amazon S3 prefix. |
| `Enabled` | boolean | no |  | Specifies that the dynamic partitioning is enabled for this Firehose stream. |

### ElasticsearchBufferingHints

- Kind: structure
- Describes the buffering to perform before delivering data to the Amazon OpenSearch Service destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntervalInSeconds` | integer | no | range 0..900 | Buffer incoming data for the specified period of time, in seconds, before delivering it to the destination. The default value is 300 (5 minutes). |
| `SizeInMBs` | integer | no | range 1..100 | Buffer incoming data to the specified size, in MBs, before delivering it to the destination. The default value is 5.<br>We recommend setting this parameter to a value greater than the amount of data you typically ingest into the Firehose stream in 10 seconds. For example, if you typically ingest data at 1 MB/sec, the value should be 10 MB or higher. |

### ElasticsearchDestinationUpdate

- Kind: structure
- Describes an update for a destination in Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Amazon OpenSearch Service Configuration API and for indexing documents. For more information, see [Grant Firehose Access to an Amazon S3 Destination](https://docs.aws.amazon.com/firehose/latest/dev/controlling-access.html#using-iam-s3) and [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `DomainARN` | string | no | length 1..512; pattern `^arn:.*:es:[a-zA-Z0-9\-]+:\d{12}:domain/[a-z][-0-9a-z]{2,27}$` | The ARN of the Amazon OpenSearch Service domain. The IAM role must have permissions for `DescribeDomain`, `DescribeDomains`, and `DescribeDomainConfig` after assuming the IAM role specified in `RoleARN`. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html).<br>Specify either `ClusterEndpoint` or `DomainARN`. |
| `ClusterEndpoint` | string | no | length 1..512; pattern `^https:` | The endpoint to use when communicating with the cluster. Specify either this `ClusterEndpoint` or the `DomainARN` field. |
| `IndexName` | string | no | length 1..80; pattern `.*` | The Elasticsearch index name. |
| `TypeName` | string | no | length 0..100; pattern `.*` | The Elasticsearch type name. For Elasticsearch 6.x, there can be only one type per index. If you try to specify a new type for an existing index that already has another type, Firehose returns an error during runtime.<br>If you upgrade Elasticsearch from 6.x to 7.x and don’t update your Firehose stream, Firehose still delivers data to Elasticsearch with the old index name and type name. If you want to update your Firehose stream with a new index name, provide an empty string for `TypeName`. |
| `IndexRotationPeriod` | [ElasticsearchIndexRotationPeriod](shapes-1.md#elasticsearchindexrotationperiod) | no |  | The Elasticsearch index rotation period. Index rotation appends a timestamp to `IndexName` to facilitate the expiration of old data. For more information, see [Index Rotation for the Amazon OpenSearch Service Destination](https://docs.aws.amazon.com/firehose/latest/dev/basic-deliver.html#es-index-rotation). Default value is `OneDay`. |
| `BufferingHints` | [ElasticsearchBufferingHints](shapes-1.md#elasticsearchbufferinghints) | no |  | The buffering options. If no value is specified, `ElasticsearchBufferingHints` object default values are used. |
| `RetryOptions` | [ElasticsearchRetryOptions](shapes-1.md#elasticsearchretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver documents to Amazon OpenSearch Service. The default value is 300 (5 minutes). |
| `S3Update` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | no |  | The Amazon S3 destination. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The CloudWatch logging options for your Firehose stream. |
| `DocumentIdOptions` | [DocumentIdOptions](shapes-1.md#documentidoptions) | no |  | Indicates the method for setting up document ID. The supported methods are Firehose generated document ID and OpenSearch Service generated document ID. |

### ElasticsearchIndexRotationPeriod

- Kind: enum

| Value | Description |
|---|---|
| `NoRotation` |  |
| `OneHour` |  |
| `OneDay` |  |
| `OneWeek` |  |
| `OneMonth` |  |

### ElasticsearchRetryOptions

- Kind: structure
- Configures retry behavior in case Firehose is unable to deliver documents to Amazon OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationInSeconds` | integer | no | range 0..7200 | After an initial failure to deliver to Amazon OpenSearch Service, the total amount of time during which Firehose retries delivery (including the first attempt). After this time has elapsed, the failed documents are written to Amazon S3. Default value is 300 seconds (5 minutes). A value of 0 (zero) results in no retries. |

### ElasticsearchS3BackupMode

- Kind: enum

| Value | Description |
|---|---|
| `FailedDocumentsOnly` |  |
| `AllDocuments` |  |

### EncryptionConfiguration

- Kind: structure
- Describes the encryption for a destination in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NoEncryptionConfig` | [NoEncryptionConfig](shapes-1.md#noencryptionconfig) | no |  | Specifically override existing encryption information to ensure that no encryption is used. |
| `KMSEncryptionConfig` | [KMSEncryptionConfig](shapes-1.md#kmsencryptionconfig) | no |  | The encryption key. |

### ExtendedS3DestinationConfiguration

- Kind: structure
- Describes the configuration of a destination in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:.*:s3:::[\w\.\-]{1,255}$` | The ARN of the S3 bucket. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `Prefix` | string | no | length 0..1024; pattern `.*` | The "YYYY/MM/DD/HH" time format prefix is automatically used for delivered Amazon S3 files. You can also specify a custom prefix, as described in [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `ErrorOutputPrefix` | string | no | length 0..1024; pattern `.*` | A prefix that Firehose evaluates and adds to failed records before writing them to S3. This prefix appears immediately following the bucket name. For information about how to specify this prefix, see [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `BufferingHints` | [BufferingHints](shapes-1.md#bufferinghints) | no |  | The buffering option. |
| `CompressionFormat` | [CompressionFormat](shapes-1.md#compressionformat) | no |  | The compression format. If no value is specified, the default is UNCOMPRESSED. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration. If no value is specified, the default is no encryption. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options for your Firehose stream. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `S3BackupMode` | [S3BackupMode](shapes-1.md#s3backupmode) | no |  | The Amazon S3 backup mode. After you create a Firehose stream, you can update it to enable Amazon S3 backup if it is disabled. If backup is enabled, you can't update the Firehose stream to disable it. |
| `S3BackupConfiguration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | no |  | The configuration for backup in Amazon S3. |
| `DataFormatConversionConfiguration` | [DataFormatConversionConfiguration](shapes-1.md#dataformatconversionconfiguration) | no |  | The serializer, deserializer, and schema for converting data from the JSON format to the Parquet or ORC format before writing it to Amazon S3. |
| `DynamicPartitioningConfiguration` | [DynamicPartitioningConfiguration](shapes-1.md#dynamicpartitioningconfiguration) | no |  | The configuration of the dynamic partitioning mechanism that creates smaller data sets from the streaming data by partitioning it based on partition keys. Currently, dynamic partitioning is only supported for Amazon S3 destinations. |
| `FileExtension` | string | no | length 0..128; pattern `^$\|\.[0-9a-z!\-_.*'()]+$` | Specify a file extension. It will override the default file extension |
| `CustomTimeZone` | string | no | length 0..50; pattern `^$\|[a-zA-Z/_]+$` | The time zone you prefer. UTC is the default. |

### ExtendedS3DestinationDescription

- Kind: structure
- Describes a destination in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:.*:s3:::[\w\.\-]{1,255}$` | The ARN of the S3 bucket. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `Prefix` | string | no | length 0..1024; pattern `.*` | The "YYYY/MM/DD/HH" time format prefix is automatically used for delivered Amazon S3 files. You can also specify a custom prefix, as described in [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `ErrorOutputPrefix` | string | no | length 0..1024; pattern `.*` | A prefix that Firehose evaluates and adds to failed records before writing them to S3. This prefix appears immediately following the bucket name. For information about how to specify this prefix, see [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `BufferingHints` | [BufferingHints](shapes-1.md#bufferinghints) | yes |  | The buffering option. |
| `CompressionFormat` | [CompressionFormat](shapes-1.md#compressionformat) | yes |  | The compression format. If no value is specified, the default is `UNCOMPRESSED`. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | yes |  | The encryption configuration. If no value is specified, the default is no encryption. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options for your Firehose stream. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `S3BackupMode` | [S3BackupMode](shapes-1.md#s3backupmode) | no |  | The Amazon S3 backup mode. |
| `S3BackupDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  | The configuration for backup in Amazon S3. |
| `DataFormatConversionConfiguration` | [DataFormatConversionConfiguration](shapes-1.md#dataformatconversionconfiguration) | no |  | The serializer, deserializer, and schema for converting data from the JSON format to the Parquet or ORC format before writing it to Amazon S3. |
| `DynamicPartitioningConfiguration` | [DynamicPartitioningConfiguration](shapes-1.md#dynamicpartitioningconfiguration) | no |  | The configuration of the dynamic partitioning mechanism that creates smaller data sets from the streaming data by partitioning it based on partition keys. Currently, dynamic partitioning is only supported for Amazon S3 destinations. |
| `FileExtension` | string | no | length 0..128; pattern `^$\|\.[0-9a-z!\-_.*'()]+$` | Specify a file extension. It will override the default file extension |
| `CustomTimeZone` | string | no | length 0..50; pattern `^$\|[a-zA-Z/_]+$` | The time zone you prefer. UTC is the default. |

### ExtendedS3DestinationUpdate

- Kind: structure
- Describes an update for a destination in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `BucketARN` | string | no | length 1..2048; pattern `^arn:.*:s3:::[\w\.\-]{1,255}$` | The ARN of the S3 bucket. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `Prefix` | string | no | length 0..1024; pattern `.*` | The "YYYY/MM/DD/HH" time format prefix is automatically used for delivered Amazon S3 files. You can also specify a custom prefix, as described in [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `ErrorOutputPrefix` | string | no | length 0..1024; pattern `.*` | A prefix that Firehose evaluates and adds to failed records before writing them to S3. This prefix appears immediately following the bucket name. For information about how to specify this prefix, see [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `BufferingHints` | [BufferingHints](shapes-1.md#bufferinghints) | no |  | The buffering option. |
| `CompressionFormat` | [CompressionFormat](shapes-1.md#compressionformat) | no |  | The compression format. If no value is specified, the default is `UNCOMPRESSED`. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration. If no value is specified, the default is no encryption. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options for your Firehose stream. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `S3BackupMode` | [S3BackupMode](shapes-1.md#s3backupmode) | no |  | You can update a Firehose stream to enable Amazon S3 backup if it is disabled. If backup is enabled, you can't update the Firehose stream to disable it. |
| `S3BackupUpdate` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | no |  | The Amazon S3 destination for backup. |
| `DataFormatConversionConfiguration` | [DataFormatConversionConfiguration](shapes-1.md#dataformatconversionconfiguration) | no |  | The serializer, deserializer, and schema for converting data from the JSON format to the Parquet or ORC format before writing it to Amazon S3. |
| `DynamicPartitioningConfiguration` | [DynamicPartitioningConfiguration](shapes-1.md#dynamicpartitioningconfiguration) | no |  | The configuration of the dynamic partitioning mechanism that creates smaller data sets from the streaming data by partitioning it based on partition keys. Currently, dynamic partitioning is only supported for Amazon S3 destinations. |
| `FileExtension` | string | no | length 0..128; pattern `^$\|\.[0-9a-z!\-_.*'()]+$` | Specify a file extension. It will override the default file extension |
| `CustomTimeZone` | string | no | length 0..50; pattern `^$\|[a-zA-Z/_]+$` | The time zone you prefer. UTC is the default. |

### FailureDescription

- Kind: structure
- Provides details in case one of the following operations fails due to an error related to KMS: CreateDeliveryStream, DeleteDeliveryStream, StartDeliveryStreamEncryption, StopDeliveryStreamEncryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [DeliveryStreamFailureType](shapes-1.md#deliverystreamfailuretype) | yes |  | The type of error that caused the failure. |
| `Details` | string | yes | length 1..1024; pattern `^(?!\s*$).+$` | A message providing details about the error that caused the failure. |

### HECEndpointType

- Kind: enum

| Value | Description |
|---|---|
| `Raw` |  |
| `Event` |  |

### HiveJsonSerDe

- Kind: structure
- The native Hive / HCatalog JsonSerDe. Used by Firehose for deserializing data, which means converting it from the JSON format in preparation for serializing it to the Parquet or ORC format. This is one of two deserializers you can choose, depending on which one offers the functionality you need. The other option is the OpenX SerDe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimestampFormats` | list<string> | no |  | Indicates how you want Firehose to parse the date and timestamps that may be present in your input data JSON. To specify these format strings, follow the pattern syntax of JodaTime's DateTimeFormat format strings. For more information, see [Class DateTimeFormat](https://www.joda.org/joda-time/apidocs/org/joda/time/format/DateTimeFormat.html). You can also use the special value `millis` to parse timestamps in epoch milliseconds. If you don't specify a format, Firehose uses `java.sql.Timestamp::valueOf` by default. |

### HttpEndpointBufferingHints

- Kind: structure
- Describes the buffering options that can be applied before data is delivered to the HTTP endpoint destination. Firehose treats these options as hints, and it might choose to use more optimal values. The `SizeInMBs` and `IntervalInSeconds` parameters are optional. However, if specify a value for one of them, you must also provide a value for the other.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInMBs` | integer | no | range 1..64 | Buffer incoming data to the specified size, in MBs, before delivering it to the destination. The default value is 5.<br>We recommend setting this parameter to a value greater than the amount of data you typically ingest into the Firehose stream in 10 seconds. For example, if you typically ingest data at 1 MB/sec, the value should be 10 MB or higher. |
| `IntervalInSeconds` | integer | no | range 0..900 | Buffer incoming data for the specified period of time, in seconds, before delivering it to the destination. The default value is 300 (5 minutes). |

### HttpEndpointCommonAttribute

- Kind: structure
- Describes the metadata that's delivered to the specified HTTP endpoint destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..256; pattern `^(?!\s*$).+$`; sensitive | The name of the HTTP endpoint common attribute. |
| `AttributeValue` | string | yes | length 0..1024; pattern `.*`; sensitive | The value of the HTTP endpoint common attribute. |

### HttpEndpointConfiguration

- Kind: structure
- Describes the configuration of the HTTP endpoint to which Kinesis Firehose delivers data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | yes | length 1..1000; pattern `^https://`; sensitive | The URL of the HTTP endpoint selected as the destination.<br>Important:<br>If you choose an HTTP endpoint as your destination, review and follow the instructions in the [Appendix - HTTP Endpoint Delivery Request and Response Specifications](https://docs.aws.amazon.com/firehose/latest/dev/httpdeliveryrequestresponse.html). |
| `Name` | string | no | length 1..256; pattern `^(?!\s*$).+$` | The name of the HTTP endpoint selected as the destination. |
| `AccessKey` | string | no | length 0..4096; pattern `.*`; sensitive | The access key required for Kinesis Firehose to authenticate with the HTTP endpoint selected as the destination. |

### HttpEndpointDescription

- Kind: structure
- Describes the HTTP endpoint selected as the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | no | length 1..1000; pattern `^https://`; sensitive | The URL of the HTTP endpoint selected as the destination. |
| `Name` | string | no | length 1..256; pattern `^(?!\s*$).+$` | The name of the HTTP endpoint selected as the destination. |

### HttpEndpointDestinationConfiguration

- Kind: structure
- Describes the configuration of the HTTP endpoint destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointConfiguration` | [HttpEndpointConfiguration](shapes-1.md#httpendpointconfiguration) | yes |  | The configuration of the HTTP endpoint selected as the destination. |
| `BufferingHints` | [HttpEndpointBufferingHints](shapes-1.md#httpendpointbufferinghints) | no |  | The buffering options that can be used before data is delivered to the specified destination. Firehose treats these options as hints, and it might choose to use more optimal values. The `SizeInMBs` and `IntervalInSeconds` parameters are optional. However, if you specify a value for one of them, you must also provide a value for the other. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `RequestConfiguration` | [HttpEndpointRequestConfiguration](shapes-1.md#httpendpointrequestconfiguration) | no |  | The configuration of the request sent to the HTTP endpoint that is specified as the destination. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | Firehose uses this IAM role for all the permissions that the delivery stream needs. |
| `RetryOptions` | [HttpEndpointRetryOptions](shapes-1.md#httpendpointretryoptions) | no |  | Describes the retry behavior in case Firehose is unable to deliver data to the specified HTTP endpoint destination, or if it doesn't receive a valid acknowledgment of receipt from the specified HTTP endpoint destination. |
| `S3BackupMode` | [HttpEndpointS3BackupMode](shapes-1.md#httpendpoints3backupmode) | no |  | Describes the S3 bucket backup options for the data that Firehose delivers to the HTTP endpoint destination. You can back up all documents (`AllData`) or only the documents that Firehose could not deliver to the specified HTTP endpoint destination (`FailedDataOnly`). |
| `S3Configuration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | yes |  |  |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for HTTP Endpoint destination. |

### HttpEndpointDestinationDescription

- Kind: structure
- Describes the HTTP endpoint destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointConfiguration` | [HttpEndpointDescription](shapes-1.md#httpendpointdescription) | no |  | The configuration of the specified HTTP endpoint destination. |
| `BufferingHints` | [HttpEndpointBufferingHints](shapes-1.md#httpendpointbufferinghints) | no |  | Describes buffering options that can be applied to the data before it is delivered to the HTTPS endpoint destination. Firehose teats these options as hints, and it might choose to use more optimal values. The `SizeInMBs` and `IntervalInSeconds` parameters are optional. However, if specify a value for one of them, you must also provide a value for the other. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `RequestConfiguration` | [HttpEndpointRequestConfiguration](shapes-1.md#httpendpointrequestconfiguration) | no |  | The configuration of request sent to the HTTP endpoint specified as the destination. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | Firehose uses this IAM role for all the permissions that the delivery stream needs. |
| `RetryOptions` | [HttpEndpointRetryOptions](shapes-1.md#httpendpointretryoptions) | no |  | Describes the retry behavior in case Firehose is unable to deliver data to the specified HTTP endpoint destination, or if it doesn't receive a valid acknowledgment of receipt from the specified HTTP endpoint destination. |
| `S3BackupMode` | [HttpEndpointS3BackupMode](shapes-1.md#httpendpoints3backupmode) | no |  | Describes the S3 bucket backup options for the data that Kinesis Firehose delivers to the HTTP endpoint destination. You can back up all documents (`AllData`) or only the documents that Firehose could not deliver to the specified HTTP endpoint destination (`FailedDataOnly`). |
| `S3DestinationDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  |  |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for HTTP Endpoint destination. |

### HttpEndpointDestinationUpdate

- Kind: structure
- Updates the specified HTTP endpoint destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointConfiguration` | [HttpEndpointConfiguration](shapes-1.md#httpendpointconfiguration) | no |  | Describes the configuration of the HTTP endpoint destination. |
| `BufferingHints` | [HttpEndpointBufferingHints](shapes-1.md#httpendpointbufferinghints) | no |  | Describes buffering options that can be applied to the data before it is delivered to the HTTPS endpoint destination. Firehose teats these options as hints, and it might choose to use more optimal values. The `SizeInMBs` and `IntervalInSeconds` parameters are optional. However, if specify a value for one of them, you must also provide a value for the other. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `RequestConfiguration` | [HttpEndpointRequestConfiguration](shapes-1.md#httpendpointrequestconfiguration) | no |  | The configuration of the request sent to the HTTP endpoint specified as the destination. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | Firehose uses this IAM role for all the permissions that the delivery stream needs. |
| `RetryOptions` | [HttpEndpointRetryOptions](shapes-1.md#httpendpointretryoptions) | no |  | Describes the retry behavior in case Firehose is unable to deliver data to the specified HTTP endpoint destination, or if it doesn't receive a valid acknowledgment of receipt from the specified HTTP endpoint destination. |
| `S3BackupMode` | [HttpEndpointS3BackupMode](shapes-1.md#httpendpoints3backupmode) | no |  | Describes the S3 bucket backup options for the data that Kinesis Firehose delivers to the HTTP endpoint destination. You can back up all documents (`AllData`) or only the documents that Firehose could not deliver to the specified HTTP endpoint destination (`FailedDataOnly`). |
| `S3Update` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | no |  |  |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for HTTP Endpoint destination. |

### HttpEndpointRequestConfiguration

- Kind: structure
- The configuration of the HTTP endpoint request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentEncoding` | [ContentEncoding](shapes-1.md#contentencoding) | no |  | Firehose uses the content encoding to compress the body of a request before sending the request to the destination. For more information, see [Content-Encoding](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Encoding) in MDN Web Docs, the official Mozilla documentation. |
| `CommonAttributes` | list<[HttpEndpointCommonAttribute](shapes-1.md#httpendpointcommonattribute)> | no | length 0..50 | Describes the metadata sent to the HTTP endpoint destination. |

### HttpEndpointRetryOptions

- Kind: structure
- Describes the retry behavior in case Firehose is unable to deliver data to the specified HTTP endpoint destination, or if it doesn't receive a valid acknowledgment of receipt from the specified HTTP endpoint destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationInSeconds` | integer | no | range 0..7200 | The total amount of time that Firehose spends on retries. This duration starts after the initial attempt to send data to the custom destination via HTTPS endpoint fails. It doesn't include the periods during which Firehose waits for acknowledgment from the specified destination after each attempt. |

### HttpEndpointS3BackupMode

- Kind: enum

| Value | Description |
|---|---|
| `FailedDataOnly` |  |
| `AllData` |  |

### IcebergS3BackupMode

- Kind: enum

| Value | Description |
|---|---|
| `FailedDataOnly` |  |
| `AllData` |  |

### InputFormatConfiguration

- Kind: structure
- Specifies the deserializer you want to use to convert the format of the input data. This parameter is required if `Enabled` is set to true.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Deserializer` | [Deserializer](shapes-1.md#deserializer) | no |  | Specifies which deserializer to use. You can choose either the Apache Hive JSON SerDe or the OpenX JSON SerDe. If both are non-null, the server rejects the request. |

### InvalidArgumentException

- Kind: structure (error, client)
- The specified input parameter has a value that is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### InvalidKMSResourceException

- Kind: structure (error, client)
- Firehose throws this exception when an attempt to put records or to start or stop Firehose stream encryption fails. This happens when the KMS service throws one of the following exception types: `AccessDeniedException`, `InvalidStateException`, `DisabledException`, or `NotFoundException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `message` | string | no |  |  |

### InvalidSourceException

- Kind: structure (error, client)
- Only requests from CloudWatch Logs are supported when CloudWatch Logs decompression is enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `message` | string | no |  |  |

### KMSEncryptionConfig

- Kind: structure
- Describes an encryption key for a destination in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSKMSKeyARN` | string | yes | length 1..512; pattern `^arn:.*:kms:[a-zA-Z0-9\-]+:\d{12}:(key\|alias)/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the encryption key. Must belong to the same Amazon Web Services Region as the destination Amazon S3 bucket. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |

### KeyType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OWNED_CMK` |  |
| `CUSTOMER_MANAGED_CMK` |  |

### KinesisStreamSourceConfiguration

- Kind: structure
- The stream and role Amazon Resource Names (ARNs) for a Kinesis data stream used as the source for a Firehose stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KinesisStreamARN` | string | yes | length 1..512; pattern `^arn:.*:kinesis:[a-zA-Z0-9\-]+:\d{12}:stream/[a-zA-Z0-9_.-]+$` | The ARN of the source Kinesis data stream. For more information, see [Amazon Kinesis Data Streams ARN Format](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kinesis-streams). |
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the role that provides access to the source Kinesis data stream. For more information, see [Amazon Web Services Identity and Access Management (IAM) ARN Format](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-iam). |

### KinesisStreamSourceDescription

- Kind: structure
- Details about a Kinesis data stream used as the source for a Firehose stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KinesisStreamARN` | string | no | length 1..512; pattern `^arn:.*:kinesis:[a-zA-Z0-9\-]+:\d{12}:stream/[a-zA-Z0-9_.-]+$` | The Amazon Resource Name (ARN) of the source Kinesis data stream. For more information, see [Amazon Kinesis Data Streams ARN Format](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kinesis-streams). |
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the role used by the source Kinesis data stream. For more information, see [Amazon Web Services Identity and Access Management (IAM) ARN Format](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-iam). |
| `DeliveryStartTimestamp` | timestamp | no |  | Firehose starts retrieving records from the Kinesis data stream starting with this timestamp. |

### LimitExceededException

- Kind: structure (error, client)
- You have already reached the limit for a requested resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### MSKSourceConfiguration

- Kind: structure
- The configuration for the Amazon MSK cluster to be used as the source for a delivery stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MSKClusterARN` | string | yes | length 1..512; pattern `^arn:` | The ARN of the Amazon MSK cluster. |
| `TopicName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9\\._\\-]+$` | The topic name within the Amazon MSK cluster. |
| `AuthenticationConfiguration` | [AuthenticationConfiguration](shapes-1.md#authenticationconfiguration) | yes |  | The authentication configuration of the Amazon MSK cluster. |
| `ReadFromTimestamp` | timestamp | no |  | The start date and time in UTC for the offset position within your MSK topic from where Firehose begins to read. By default, this is set to timestamp when Firehose becomes Active.<br>If you want to create a Firehose stream with Earliest start position from SDK or CLI, you need to set the `ReadFromTimestamp` parameter to Epoch (1970-01-01T00:00:00Z). |

### MSKSourceDescription

- Kind: structure
- Details about the Amazon MSK cluster used as the source for a Firehose stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MSKClusterARN` | string | no | length 1..512; pattern `^arn:` | The ARN of the Amazon MSK cluster. |
| `TopicName` | string | no | length 1..255; pattern `^[a-zA-Z0-9\\._\\-]+$` | The topic name within the Amazon MSK cluster. |
| `AuthenticationConfiguration` | [AuthenticationConfiguration](shapes-1.md#authenticationconfiguration) | no |  | The authentication configuration of the Amazon MSK cluster. |
| `DeliveryStartTimestamp` | timestamp | no |  | Firehose starts retrieving records from the topic within the Amazon MSK cluster starting with this timestamp. |
| `ReadFromTimestamp` | timestamp | no |  | The start date and time in UTC for the offset position within your MSK topic from where Firehose begins to read. By default, this is set to timestamp when Firehose becomes Active.<br>If you want to create a Firehose stream with Earliest start position from SDK or CLI, you need to set the `ReadFromTimestampUTC` parameter to Epoch (1970-01-01T00:00:00Z). |

### NoEncryptionConfig

- Kind: enum

| Value | Description |
|---|---|
| `NoEncryption` |  |

### OpenXJsonSerDe

- Kind: structure
- The OpenX SerDe. Used by Firehose for deserializing data, which means converting it from the JSON format in preparation for serializing it to the Parquet or ORC format. This is one of two deserializers you can choose, depending on which one offers the functionality you need. The other option is the native Hive / HCatalog JsonSerDe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConvertDotsInJsonKeysToUnderscores` | boolean | no |  | When set to `true`, specifies that the names of the keys include dots and that you want Firehose to replace them with underscores. This is useful because Apache Hive does not allow dots in column names. For example, if the JSON contains a key whose name is "a.b", you can define the column name to be "a_b" when using this option.<br>The default is `false`. |
| `CaseInsensitive` | boolean | no |  | When set to `true`, which is the default, Firehose converts JSON keys to lowercase before deserializing them. |
| `ColumnToJsonKeyMappings` | map<string, string> | no |  | Maps column names to JSON keys that aren't identical to the column names. This is useful when the JSON contains keys that are Hive keywords. For example, `timestamp` is a Hive keyword. If you have a JSON key named `timestamp`, set this parameter to `{"ts": "timestamp"}` to map this key to a column named `ts`. |

### OrcCompression

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `ZLIB` |  |
| `SNAPPY` |  |

### OrcFormatVersion

- Kind: enum

| Value | Description |
|---|---|
| `V0_11` |  |
| `V0_12` |  |

### OrcSerDe

- Kind: structure
- A serializer to use for converting data to the ORC format before storing it in Amazon S3. For more information, see [Apache ORC](https://orc.apache.org/docs/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StripeSizeBytes` | integer | no | range 8388608.. | The number of bytes in each stripe. The default is 64 MiB and the minimum is 8 MiB. |
| `BlockSizeBytes` | integer | no | range 67108864.. | The Hadoop Distributed File System (HDFS) block size. This is useful if you intend to copy the data from Amazon S3 to HDFS before querying. The default is 256 MiB and the minimum is 64 MiB. Firehose uses this value for padding calculations. |
| `RowIndexStride` | integer | no | range 1000.. | The number of rows between index entries. The default is 10,000 and the minimum is 1,000. |
| `EnablePadding` | boolean | no |  | Set this to `true` to indicate that you want stripes to be padded to the HDFS block boundaries. This is useful if you intend to copy the data from Amazon S3 to HDFS before querying. The default is `false`. |
| `PaddingTolerance` | double | no | range 0..1 | A number between 0 and 1 that defines the tolerance for block padding as a decimal fraction of stripe size. The default value is 0.05, which means 5 percent of stripe size.<br>For the default values of 64 MiB ORC stripes and 256 MiB HDFS blocks, the default block padding tolerance of 5 percent reserves a maximum of 3.2 MiB for padding within the 256 MiB block. In such a case, if the available size within the block is more than 3.2 MiB, a new, smaller stripe is inserted to fit within that space. This ensures that no stripe crosses block boundaries and causes remote reads within a node-local task.<br>Firehose ignores this parameter when OrcSerDe$EnablePadding is `false`. |
| `Compression` | [OrcCompression](shapes-1.md#orccompression) | no |  | The compression code to use over data blocks. The default is `SNAPPY`. |
| `BloomFilterColumns` | list<string> | no |  | The column names for which you want Firehose to create bloom filters. The default is `null`. |
| `BloomFilterFalsePositiveProbability` | double | no | range 0..1 | The Bloom filter false positive probability (FPP). The lower the FPP, the bigger the Bloom filter. The default value is 0.05, the minimum is 0, and the maximum is 1. |
| `DictionaryKeyThreshold` | double | no | range 0..1 | Represents the fraction of the total number of non-null rows. To turn off dictionary encoding, set this fraction to a number that is less than the number of distinct keys in a dictionary. To always use dictionary encoding, set this threshold to 1. |
| `FormatVersion` | [OrcFormatVersion](shapes-1.md#orcformatversion) | no |  | The version of the file to write. The possible values are `V0_11` and `V0_12`. The default is `V0_12`. |

### OutputFormatConfiguration

- Kind: structure
- Specifies the serializer that you want Firehose to use to convert the format of your data before it writes it to Amazon S3. This parameter is required if `Enabled` is set to true.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Serializer` | [Serializer](shapes-1.md#serializer) | no |  | Specifies which serializer to use. You can choose either the ORC SerDe or the Parquet SerDe. If both are non-null, the server rejects the request. |

### ParquetCompression

- Kind: enum

| Value | Description |
|---|---|
| `UNCOMPRESSED` |  |
| `GZIP` |  |
| `SNAPPY` |  |

### ParquetSerDe

- Kind: structure
- A serializer to use for converting data to the Parquet format before storing it in Amazon S3. For more information, see [Apache Parquet](https://parquet.apache.org/docs/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockSizeBytes` | integer | no | range 67108864.. | The Hadoop Distributed File System (HDFS) block size. This is useful if you intend to copy the data from Amazon S3 to HDFS before querying. The default is 256 MiB and the minimum is 64 MiB. Firehose uses this value for padding calculations. |
| `PageSizeBytes` | integer | no | range 65536.. | The Parquet page size. Column chunks are divided into pages. A page is conceptually an indivisible unit (in terms of compression and encoding). The minimum value is 64 KiB and the default is 1 MiB. |
| `Compression` | [ParquetCompression](shapes-1.md#parquetcompression) | no |  | The compression code to use over data blocks. The possible values are `UNCOMPRESSED`, `SNAPPY`, and `GZIP`, with the default being `SNAPPY`. Use `SNAPPY` for higher decompression speed. Use `GZIP` if the compression ratio is more important than speed. |
| `EnableDictionaryCompression` | boolean | no |  | Indicates whether to enable dictionary compression. |
| `MaxPaddingBytes` | integer | no | range 0.. | The maximum amount of padding to apply. This is useful if you intend to copy the data from Amazon S3 to HDFS before querying. The default is 0. |
| `WriterVersion` | [ParquetWriterVersion](shapes-1.md#parquetwriterversion) | no |  | Indicates the version of row format to output. The possible values are `V1` and `V2`. The default is `V1`. |

### ParquetWriterVersion

- Kind: enum

| Value | Description |
|---|---|
| `V1` |  |
| `V2` |  |

### PartitionField

- Kind: structure
- Represents a single field in a `PartitionSpec`.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceName` | string | yes | length 1..1024; pattern `^\S+$` | The column name to be configured in partition spec.<br>Amazon Data Firehose is in preview release and is subject to change. |

### PartitionSpec

- Kind: structure
- Represents how to produce partition data for a table. Partition data is produced by transforming columns in a table. Each column transform is represented by a named `PartitionField`.<br>Here is an example of the schema in JSON.<br>`"partitionSpec": { "identity": [ {"sourceName": "column1"}, {"sourceName": "column2"}, {"sourceName": "column3"} ] }`<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | list<[PartitionField](shapes-1.md#partitionfield)> | no |  | List of identity [transforms](https://iceberg.apache.org/spec/#partition-transforms) that performs an identity transformation. The transform takes the source value, and does not modify it. Result type is the source type.<br>Amazon Data Firehose is in preview release and is subject to change. |

### ProcessingConfiguration

- Kind: structure
- Describes a data processing configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Enables or disables data processing. |
| `Processors` | list<[Processor](shapes-1.md#processor)> | no |  | The data processors. |

### Processor

- Kind: structure
- Describes a data processor.<br>Note:<br>If you want to add a new line delimiter between records in objects that are delivered to Amazon S3, choose `AppendDelimiterToRecord` as a processor type. You don’t have to put a processor parameter when you select `AppendDelimiterToRecord`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ProcessorType](shapes-1.md#processortype) | yes |  | The type of processor. |
| `Parameters` | list<[ProcessorParameter](shapes-1.md#processorparameter)> | no |  | The processor parameters. |

### ProcessorParameter

- Kind: structure
- Describes the processor parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | [ProcessorParameterName](shapes-1.md#processorparametername) | yes |  | The name of the parameter. Currently the following default values are supported: 3 for `NumberOfRetries` and 60 for the `BufferIntervalInSeconds`. The `BufferSizeInMBs` ranges between 0.2 MB and up to 3MB. The default buffering hint is 1MB for all destinations, except Splunk. For Splunk, the default buffering hint is 256 KB. |
| `ParameterValue` | string | yes | length 1..5120; pattern `^(?!\s*$).+$` | The parameter value. |

### ProcessorParameterName

- Kind: enum

| Value | Description |
|---|---|
| `LambdaArn` |  |
| `NumberOfRetries` |  |
| `MetadataExtractionQuery` |  |
| `JsonParsingEngine` |  |
| `RoleArn` |  |
| `BufferSizeInMBs` |  |
| `BufferIntervalInSeconds` |  |
| `SubRecordType` |  |
| `Delimiter` |  |
| `CompressionFormat` |  |
| `DataMessageExtraction` |  |

### ProcessorType

- Kind: enum

| Value | Description |
|---|---|
| `RecordDeAggregation` |  |
| `Decompression` |  |
| `CloudWatchLogProcessing` |  |
| `Lambda` |  |
| `MetadataExtraction` |  |
| `AppendDelimiterToRecord` |  |

### PutRecordBatchResponseEntry

- Kind: structure
- Contains the result for an individual record from a PutRecordBatch request. If the record is successfully added to your Firehose stream, it receives a record ID. If the record fails to be added to your Firehose stream, the result includes an error code and an error message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordId` | string | no | length 1.. | The ID of the record. |
| `ErrorCode` | string | no |  | The error code for an individual record result. |
| `ErrorMessage` | string | no |  | The error message for an individual record result. |

### Record

- Kind: structure
- The unit of data in a Firehose stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | blob | yes | length 0..1024000 | The data blob, which is base64-encoded when the blob is serialized. The maximum size of the data blob, before base64-encoding, is 1,000 KiB. |

### RedshiftDestinationConfiguration

- Kind: structure
- Describes the configuration of a destination in Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `ClusterJDBCURL` | string | yes | length 1..512; pattern `^jdbc:(redshift\|postgresql)://((?!-)[A-Za-z0-9-]{1,63}(?<!-)\.)+(redshift(-serverless)?)\.([a-zA-Z0-9\.\-]+):\d{1,5}/[a-zA-Z0-9_$-]+$` | The database connection string. |
| `CopyCommand` | [CopyCommand](shapes-1.md#copycommand) | yes |  | The `COPY` command. |
| `Username` | string | no | length 1..512; pattern `.*`; sensitive | The name of the user. |
| `Password` | string | no | length 6..512; pattern `.*`; sensitive | The user password. |
| `RetryOptions` | [RedshiftRetryOptions](shapes-1.md#redshiftretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver documents to Amazon Redshift. Default value is 3600 (60 minutes). |
| `S3Configuration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | yes |  | The configuration for the intermediate Amazon S3 location from which Amazon Redshift obtains data. Restrictions are described in the topic for CreateDeliveryStream.<br>The compression formats `SNAPPY` or `ZIP` cannot be specified in `RedshiftDestinationConfiguration.S3Configuration` because the Amazon Redshift `COPY` operation that reads from the S3 bucket doesn't support these compression formats. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `S3BackupMode` | [RedshiftS3BackupMode](shapes-1.md#redshifts3backupmode) | no |  | The Amazon S3 backup mode. After you create a Firehose stream, you can update it to enable Amazon S3 backup if it is disabled. If backup is enabled, you can't update the Firehose stream to disable it. |
| `S3BackupConfiguration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | no |  | The configuration for backup in Amazon S3. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The CloudWatch logging options for your Firehose stream. |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for Amazon Redshift. |

### RedshiftDestinationDescription

- Kind: structure
- Describes a destination in Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `ClusterJDBCURL` | string | yes | length 1..512; pattern `^jdbc:(redshift\|postgresql)://((?!-)[A-Za-z0-9-]{1,63}(?<!-)\.)+(redshift(-serverless)?)\.([a-zA-Z0-9\.\-]+):\d{1,5}/[a-zA-Z0-9_$-]+$` | The database connection string. |
| `CopyCommand` | [CopyCommand](shapes-1.md#copycommand) | yes |  | The `COPY` command. |
| `Username` | string | no | length 1..512; pattern `.*`; sensitive | The name of the user. |
| `RetryOptions` | [RedshiftRetryOptions](shapes-1.md#redshiftretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver documents to Amazon Redshift. Default value is 3600 (60 minutes). |
| `S3DestinationDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | yes |  | The Amazon S3 destination. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `S3BackupMode` | [RedshiftS3BackupMode](shapes-1.md#redshifts3backupmode) | no |  | The Amazon S3 backup mode. |
| `S3BackupDescription` | [S3DestinationDescription](shapes-1.md#s3destinationdescription) | no |  | The configuration for backup in Amazon S3. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options for your Firehose stream. |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for Amazon Redshift. |

### RedshiftDestinationUpdate

- Kind: structure
- Describes an update for a destination in Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `ClusterJDBCURL` | string | no | length 1..512; pattern `^jdbc:(redshift\|postgresql)://((?!-)[A-Za-z0-9-]{1,63}(?<!-)\.)+(redshift(-serverless)?)\.([a-zA-Z0-9\.\-]+):\d{1,5}/[a-zA-Z0-9_$-]+$` | The database connection string. |
| `CopyCommand` | [CopyCommand](shapes-1.md#copycommand) | no |  | The `COPY` command. |
| `Username` | string | no | length 1..512; pattern `.*`; sensitive | The name of the user. |
| `Password` | string | no | length 6..512; pattern `.*`; sensitive | The user password. |
| `RetryOptions` | [RedshiftRetryOptions](shapes-1.md#redshiftretryoptions) | no |  | The retry behavior in case Firehose is unable to deliver documents to Amazon Redshift. Default value is 3600 (60 minutes). |
| `S3Update` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | no |  | The Amazon S3 destination.<br>The compression formats `SNAPPY` or `ZIP` cannot be specified in `RedshiftDestinationUpdate.S3Update` because the Amazon Redshift `COPY` operation that reads from the S3 bucket doesn't support these compression formats. |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  | The data processing configuration. |
| `S3BackupMode` | [RedshiftS3BackupMode](shapes-1.md#redshifts3backupmode) | no |  | You can update a Firehose stream to enable Amazon S3 backup if it is disabled. If backup is enabled, you can't update the Firehose stream to disable it. |
| `S3BackupUpdate` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | no |  | The Amazon S3 destination for backup. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options for your Firehose stream. |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for Amazon Redshift. |

### RedshiftRetryOptions

- Kind: structure
- Configures retry behavior in case Firehose is unable to deliver documents to Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationInSeconds` | integer | no | range 0..7200 | The length of time during which Firehose retries delivery after a failure, starting from the initial request and including the first attempt. The default value is 3600 seconds (60 minutes). Firehose does not retry if the value of `DurationInSeconds` is 0 (zero) or if the first delivery attempt takes longer than the current value. |

### RedshiftS3BackupMode

- Kind: enum

| Value | Description |
|---|---|
| `Disabled` |  |
| `Enabled` |  |

### ResourceInUseException

- Kind: structure (error, client)
- The resource is already in use and not available for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### ResourceNotFoundException

- Kind: structure (error, client)
- The specified resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### RetryOptions

- Kind: structure
- The retry behavior in case Firehose is unable to deliver data to a destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationInSeconds` | integer | no | range 0..7200 | The period of time during which Firehose retries to deliver data to the specified destination. |

### S3BackupMode

- Kind: enum

| Value | Description |
|---|---|
| `Disabled` |  |
| `Enabled` |  |

### S3DestinationConfiguration

- Kind: structure
- Describes the configuration of a destination in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:.*:s3:::[\w\.\-]{1,255}$` | The ARN of the S3 bucket. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `Prefix` | string | no | length 0..1024; pattern `.*` | The "YYYY/MM/DD/HH" time format prefix is automatically used for delivered Amazon S3 files. You can also specify a custom prefix, as described in [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `ErrorOutputPrefix` | string | no | length 0..1024; pattern `.*` | A prefix that Firehose evaluates and adds to failed records before writing them to S3. This prefix appears immediately following the bucket name. For information about how to specify this prefix, see [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `BufferingHints` | [BufferingHints](shapes-1.md#bufferinghints) | no |  | The buffering option. If no value is specified, `BufferingHints` object default values are used. |
| `CompressionFormat` | [CompressionFormat](shapes-1.md#compressionformat) | no |  | The compression format. If no value is specified, the default is `UNCOMPRESSED`.<br>The compression formats `SNAPPY` or `ZIP` cannot be specified for Amazon Redshift destinations because they are not supported by the Amazon Redshift `COPY` operation that reads from the S3 bucket. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration. If no value is specified, the default is no encryption. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The CloudWatch logging options for your Firehose stream. |

### S3DestinationDescription

- Kind: structure
- Describes a destination in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `BucketARN` | string | yes | length 1..2048; pattern `^arn:.*:s3:::[\w\.\-]{1,255}$` | The ARN of the S3 bucket. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `Prefix` | string | no | length 0..1024; pattern `.*` | The "YYYY/MM/DD/HH" time format prefix is automatically used for delivered Amazon S3 files. You can also specify a custom prefix, as described in [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `ErrorOutputPrefix` | string | no | length 0..1024; pattern `.*` | A prefix that Firehose evaluates and adds to failed records before writing them to S3. This prefix appears immediately following the bucket name. For information about how to specify this prefix, see [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `BufferingHints` | [BufferingHints](shapes-1.md#bufferinghints) | yes |  | The buffering option. If no value is specified, `BufferingHints` object default values are used. |
| `CompressionFormat` | [CompressionFormat](shapes-1.md#compressionformat) | yes |  | The compression format. If no value is specified, the default is `UNCOMPRESSED`. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | yes |  | The encryption configuration. If no value is specified, the default is no encryption. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The Amazon CloudWatch logging options for your Firehose stream. |

### S3DestinationUpdate

- Kind: structure
- Describes an update for a destination in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `BucketARN` | string | no | length 1..2048; pattern `^arn:.*:s3:::[\w\.\-]{1,255}$` | The ARN of the S3 bucket. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `Prefix` | string | no | length 0..1024; pattern `.*` | The "YYYY/MM/DD/HH" time format prefix is automatically used for delivered Amazon S3 files. You can also specify a custom prefix, as described in [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `ErrorOutputPrefix` | string | no | length 0..1024; pattern `.*` | A prefix that Firehose evaluates and adds to failed records before writing them to S3. This prefix appears immediately following the bucket name. For information about how to specify this prefix, see [Custom Prefixes for Amazon S3 Objects](https://docs.aws.amazon.com/firehose/latest/dev/s3-prefixes.html). |
| `BufferingHints` | [BufferingHints](shapes-1.md#bufferinghints) | no |  | The buffering option. If no value is specified, `BufferingHints` object default values are used. |
| `CompressionFormat` | [CompressionFormat](shapes-1.md#compressionformat) | no |  | The compression format. If no value is specified, the default is `UNCOMPRESSED`.<br>The compression formats `SNAPPY` or `ZIP` cannot be specified for Amazon Redshift destinations because they are not supported by the Amazon Redshift `COPY` operation that reads from the S3 bucket. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration. If no value is specified, the default is no encryption. |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  | The CloudWatch logging options for your Firehose stream. |

### SSLMode

- Kind: enum

| Value | Description |
|---|---|
| `Disabled` |  |
| `Enabled` |  |

### SchemaConfiguration

- Kind: structure
- Specifies the schema to which you want Firehose to configure your data before it writes it to Amazon S3. This parameter is required if `Enabled` is set to true.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | no | length 1..1024; pattern `^\S+$` | The role that Firehose can use to access Amazon Web Services Glue. This role must be in the same account you use for Firehose. Cross-account roles aren't allowed.<br>Important:<br>If the `SchemaConfiguration` request parameter is used as part of invoking the `CreateDeliveryStream` API, then the `RoleARN` property is required and its value must be specified. |
| `CatalogId` | string | no | length 1..1024; pattern `^\S+$` | The ID of the Amazon Web Services Glue Data Catalog. If you don't supply this, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | no | length 1..1024; pattern `^\S+$` | Specifies the name of the Amazon Web Services Glue database that contains the schema for the output data.<br>Important:<br>If the `SchemaConfiguration` request parameter is used as part of invoking the `CreateDeliveryStream` API, then the `DatabaseName` property is required and its value must be specified. |
| `TableName` | string | no | length 1..1024; pattern `^\S+$` | Specifies the Amazon Web Services Glue table that contains the column information that constitutes your data schema.<br>Important:<br>If the `SchemaConfiguration` request parameter is used as part of invoking the `CreateDeliveryStream` API, then the `TableName` property is required and its value must be specified. |
| `Region` | string | no | length 1..1024; pattern `^\S+$` | If you don't specify an Amazon Web Services Region, the default is the current Region. |
| `VersionId` | string | no | length 1..1024; pattern `^\S+$` | Specifies the table version for the output data schema. If you don't specify this version ID, or if you set it to `LATEST`, Firehose uses the most recent version. This means that any updates to the table are automatically picked up. |

### SchemaEvolutionConfiguration

- Kind: structure
- The configuration to enable schema evolution.<br>Amazon Data Firehose is in preview release and is subject to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Specify whether you want to enable schema evolution.<br>Amazon Data Firehose is in preview release and is subject to change. |

### SecretsManagerConfiguration

- Kind: structure
- The structure that defines how Firehose accesses the secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretARN` | string | no | length 1..2048; pattern `^arn:.*:secretsmanager:[a-zA-Z0-9\-]+:\d{12}:secret:[a-zA-Z0-9\-/_+=.@!]+$` | The ARN of the secret that stores your credentials. It must be in the same region as the Firehose stream and the role. The secret ARN can reside in a different account than the Firehose stream and role as Firehose supports cross-account secret access. This parameter is required when Enabled is set to `True`. |
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | Specifies the role that Firehose assumes when calling the Secrets Manager API operation. When you provide the role, it overrides any destination specific role defined in the destination configuration. If you do not provide the then we use the destination specific role. This parameter is required for Splunk. |
| `Enabled` | boolean | yes |  | Specifies whether you want to use the secrets manager feature. When set as `True` the secrets manager configuration overwrites the existing secrets in the destination configuration. When it's set to `False` Firehose falls back to the credentials in the destination configuration. |

### Serializer

- Kind: structure
- The serializer that you want Firehose to use to convert data to the target format before writing it to Amazon S3. Firehose supports two types of serializers: the ORC SerDe and the Parquet SerDe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParquetSerDe` | [ParquetSerDe](shapes-1.md#parquetserde) | no |  | A serializer to use for converting data to the Parquet format before storing it in Amazon S3. For more information, see [Apache Parquet](https://parquet.apache.org/docs/contribution-guidelines/). |
| `OrcSerDe` | [OrcSerDe](shapes-1.md#orcserde) | no |  | A serializer to use for converting data to the ORC format before storing it in Amazon S3. For more information, see [Apache ORC](https://orc.apache.org/docs/). |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service is unavailable. Back off and retry the operation. If you continue to see the exception, throughput limits for the Firehose stream may have been exceeded. For more information about limits and how to request an increase, see [Amazon Firehose Limits](https://docs.aws.amazon.com/firehose/latest/dev/limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that provides information about the error. |

### SnapshotRequestedBy

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `FIREHOSE` |  |

### SnapshotStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `SUSPENDED` |  |

### SnowflakeBufferingHints

- Kind: structure
- Describes the buffering to perform before delivering data to the Snowflake destination. If you do not specify any value, Firehose uses the default values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInMBs` | integer | no | range 1..128 | Buffer incoming data to the specified size, in MBs, before delivering it to the destination. The default value is 128. |
| `IntervalInSeconds` | integer | no | range 0..900 | Buffer incoming data for the specified period of time, in seconds, before delivering it to the destination. The default value is 0. |

### SnowflakeDataLoadingOption

- Kind: enum

| Value | Description |
|---|---|
| `JSON_MAPPING` |  |
| `VARIANT_CONTENT_MAPPING` |  |
| `VARIANT_CONTENT_AND_METADATA_MAPPING` |  |

### SnowflakeDestinationConfiguration

- Kind: structure
- Configure Snowflake destination

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountUrl` | string | yes | length 24..2048; pattern `^.+?\.snowflakecomputing\.com$`; sensitive | URL for accessing your Snowflake account. This URL must include your [account identifier](https://docs.snowflake.com/en/user-guide/admin-account-identifier). Note that the protocol (https://) and port number are optional. |
| `PrivateKey` | string | no | length 256..4096; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$`; sensitive | The private key used to encrypt your Snowflake client. For information, see [Using Key Pair Authentication & Key Rotation](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-streaming-configuration#using-key-pair-authentication-key-rotation). |
| `KeyPassphrase` | string | no | length 7..255; sensitive | Passphrase to decrypt the private key when the key is encrypted. For information, see [Using Key Pair Authentication & Key Rotation](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-streaming-configuration#using-key-pair-authentication-key-rotation). |
| `User` | string | no | length 1..255; sensitive | User login name for the Snowflake account. |
| `Database` | string | yes | length 1..255; sensitive | All data in Snowflake is maintained in databases. |
| `Schema` | string | yes | length 1..255; sensitive | Each database consists of one or more schemas, which are logical groupings of database objects, such as tables and views |
| `Table` | string | yes | length 1..255; sensitive | All data in Snowflake is stored in database tables, logically structured as collections of columns and rows. |
| `SnowflakeRoleConfiguration` | [SnowflakeRoleConfiguration](shapes-1.md#snowflakeroleconfiguration) | no |  | Optionally configure a Snowflake role. Otherwise the default user role will be used. |
| `DataLoadingOption` | [SnowflakeDataLoadingOption](shapes-1.md#snowflakedataloadingoption) | no |  | Choose to load JSON keys mapped to table column names or choose to split the JSON payload where content is mapped to a record content column and source metadata is mapped to a record metadata column. |
| `MetaDataColumnName` | string | no | length 1..255; sensitive | Specify a column name in the table, where the metadata information has to be loaded. When you enable this field, you will see the following column in the snowflake table, which differs based on the source type.<br>For Direct PUT as source<br>`{ "firehoseDeliveryStreamName" : "streamname", "IngestionTime" : "timestamp" }`<br>For Kinesis Data Stream as source<br>`"kinesisStreamName" : "streamname", "kinesisShardId" : "Id", "kinesisPartitionKey" : "key", "kinesisSequenceNumber" : "1234", "subsequenceNumber" : "2334", "IngestionTime" : "timestamp" }` |
| `ContentColumnName` | string | no | length 1..255; sensitive | The name of the record content column. |
| `SnowflakeVpcConfiguration` | [SnowflakeVpcConfiguration](shapes-1.md#snowflakevpcconfiguration) | no |  | The VPCE ID for Firehose to privately connect with Snowflake. The ID format is com.amazonaws.vpce.[region].vpce-svc-\<[id]>. For more information, see [Amazon PrivateLink & Snowflake](https://docs.snowflake.com/en/user-guide/admin-security-privatelink) |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `RoleARN` | string | yes | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Snowflake role |
| `RetryOptions` | [SnowflakeRetryOptions](shapes-1.md#snowflakeretryoptions) | no |  | The time period where Firehose will retry sending data to the chosen HTTP endpoint. |
| `S3BackupMode` | [SnowflakeS3BackupMode](shapes-1.md#snowflakes3backupmode) | no |  | Choose an S3 backup mode |
| `S3Configuration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | yes |  |  |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | The configuration that defines how you access secrets for Snowflake. |
| `BufferingHints` | [SnowflakeBufferingHints](shapes-1.md#snowflakebufferinghints) | no |  | Describes the buffering to perform before delivering data to the Snowflake destination. If you do not specify any value, Firehose uses the default values. |

### SnowflakeDestinationUpdate

- Kind: structure
- Update to configuration settings

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountUrl` | string | no | length 24..2048; pattern `^.+?\.snowflakecomputing\.com$`; sensitive | URL for accessing your Snowflake account. This URL must include your [account identifier](https://docs.snowflake.com/en/user-guide/admin-account-identifier). Note that the protocol (https://) and port number are optional. |
| `PrivateKey` | string | no | length 256..4096; pattern `^(?:[A-Za-z0-9+\/]{4})*(?:[A-Za-z0-9+\/]{2}==\|[A-Za-z0-9+\/]{3}=)?$`; sensitive | The private key used to encrypt your Snowflake client. For information, see [Using Key Pair Authentication & Key Rotation](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-streaming-configuration#using-key-pair-authentication-key-rotation). |
| `KeyPassphrase` | string | no | length 7..255; sensitive | Passphrase to decrypt the private key when the key is encrypted. For information, see [Using Key Pair Authentication & Key Rotation](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-streaming-configuration#using-key-pair-authentication-key-rotation). |
| `User` | string | no | length 1..255; sensitive | User login name for the Snowflake account. |
| `Database` | string | no | length 1..255; sensitive | All data in Snowflake is maintained in databases. |
| `Schema` | string | no | length 1..255; sensitive | Each database consists of one or more schemas, which are logical groupings of database objects, such as tables and views |
| `Table` | string | no | length 1..255; sensitive | All data in Snowflake is stored in database tables, logically structured as collections of columns and rows. |
| `SnowflakeRoleConfiguration` | [SnowflakeRoleConfiguration](shapes-1.md#snowflakeroleconfiguration) | no |  | Optionally configure a Snowflake role. Otherwise the default user role will be used. |
| `DataLoadingOption` | [SnowflakeDataLoadingOption](shapes-1.md#snowflakedataloadingoption) | no |  | JSON keys mapped to table column names or choose to split the JSON payload where content is mapped to a record content column and source metadata is mapped to a record metadata column. |
| `MetaDataColumnName` | string | no | length 1..255; sensitive | The name of the record metadata column |
| `ContentColumnName` | string | no | length 1..255; sensitive | The name of the content metadata column |
| `CloudWatchLoggingOptions` | [CloudWatchLoggingOptions](shapes-1.md#cloudwatchloggingoptions) | no |  |  |
| `ProcessingConfiguration` | [ProcessingConfiguration](shapes-1.md#processingconfiguration) | no |  |  |
| `RoleARN` | string | no | length 1..512; pattern `^arn:.*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Snowflake role |
| `RetryOptions` | [SnowflakeRetryOptions](shapes-1.md#snowflakeretryoptions) | no |  | Specify how long Firehose retries sending data to the New Relic HTTP endpoint. After sending data, Firehose first waits for an acknowledgment from the HTTP endpoint. If an error occurs or the acknowledgment doesn’t arrive within the acknowledgment timeout period, Firehose starts the retry duration counter. It keeps retrying until the retry duration expires. After that, Firehose considers it a data delivery failure and backs up the data to your Amazon S3 bucket. Every time that Firehose sends data to the HTTP endpoint (either the initial attempt or a retry), it restarts the acknowledgement timeout counter and waits for an acknowledgement from the HTTP endpoint. Even if the retry duration expires, Firehose still waits for the acknowledgment until it receives it or the acknowledgement timeout period is reached. If the acknowledgment times out, Firehose determines whether there's time left in the retry counter. If there is time left, it retries again and repeats the logic until it receives an acknowledgment or determines that the retry time has expired. If you don't want Firehose to retry sending data, set this value to 0. |
| `S3BackupMode` | [SnowflakeS3BackupMode](shapes-1.md#snowflakes3backupmode) | no |  | Choose an S3 backup mode. Once you set the mode as `AllData`, you can not change it to `FailedDataOnly`. |
| `S3Update` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | no |  |  |
| `SecretsManagerConfiguration` | [SecretsManagerConfiguration](shapes-1.md#secretsmanagerconfiguration) | no |  | Describes the Secrets Manager configuration in Snowflake. |
| `BufferingHints` | [SnowflakeBufferingHints](shapes-1.md#snowflakebufferinghints) | no |  | Describes the buffering to perform before delivering data to the Snowflake destination. |

### SnowflakeRetryOptions

- Kind: structure
- Specify how long Firehose retries sending data to the New Relic HTTP endpoint. After sending data, Firehose first waits for an acknowledgment from the HTTP endpoint. If an error occurs or the acknowledgment doesn’t arrive within the acknowledgment timeout period, Firehose starts the retry duration counter. It keeps retrying until the retry duration expires. After that, Firehose considers it a data delivery failure and backs up the data to your Amazon S3 bucket. Every time that Firehose sends data to the HTTP endpoint (either the initial attempt or a retry), it restarts the acknowledgement timeout counter and waits for an acknowledgement from the HTTP endpoint. Even if the retry duration expires, Firehose still waits for the acknowledgment until it receives it or the acknowledgement timeout period is reached. If the acknowledgment times out, Firehose determines whether there's time left in the retry counter. If there is time left, it retries again and repeats the logic until it receives an acknowledgment or determines that the retry time has expired. If you don't want Firehose to retry sending data, set this value to 0.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationInSeconds` | integer | no | range 0..7200 | the time period where Firehose will retry sending data to the chosen HTTP endpoint. |

### SnowflakeRoleConfiguration

- Kind: structure
- Optionally configure a Snowflake role. Otherwise the default user role will be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Enable Snowflake role |
| `SnowflakeRole` | string | no | length 1..255; sensitive | The Snowflake role you wish to configure |

### SnowflakeS3BackupMode

- Kind: enum

| Value | Description |
|---|---|
| `FailedDataOnly` |  |
| `AllData` |  |

### SnowflakeVpcConfiguration

- Kind: structure
- Configure a Snowflake VPC

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateLinkVpceId` | string | yes | length 47..255; pattern `^([a-zA-Z0-9\-\_]+\.){2,3}vpce\.[a-zA-Z0-9\-]*\.vpce-svc\-[a-zA-Z0-9\-]{17}$`; sensitive | The VPCE ID for Firehose to privately connect with Snowflake. The ID format is com.amazonaws.vpce.[region].vpce-svc-\<[id]>. For more information, see [Amazon PrivateLink & Snowflake](https://docs.snowflake.com/en/user-guide/admin-security-privatelink) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
