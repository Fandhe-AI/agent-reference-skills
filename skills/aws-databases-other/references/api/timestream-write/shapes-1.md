---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-write/service/2018-11-01/timestream-write-2018-11-01.json
---

# Amazon Timestream Write data types (timestream-write)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `timestream-write`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-write/service/2018-11-01/timestream-write-2018-11-01.json#L57-L67 (shape `BatchLoadDataFormat`, lines 57-67 of the model file, verbatim):

```json
    "com.amazonaws.timestreamwrite#BatchLoadDataFormat": {
      "type": "enum",
      "members": {
        "CSV": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "CSV"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You are not authorized to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### BatchLoadDataFormat

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |

### BatchLoadProgressReport

- Kind: structure
- Details about the progress of a batch load task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordsProcessed` | long | no | model default `0` |  |
| `RecordsIngested` | long | no | model default `0` |  |
| `ParseFailures` | long | no | model default `0` |  |
| `RecordIngestionFailures` | long | no | model default `0` |  |
| `FileFailures` | long | no | model default `0` |  |
| `BytesMetered` | long | no | model default `0` |  |

### BatchLoadStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `SUCCEEDED` |  |
| `PROGRESS_STOPPED` |  |
| `PENDING_RESUME` |  |

### BatchLoadTask

- Kind: structure
- Details about a batch load task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskId` | string | no | length 3..32; pattern `^[A-Z0-9]+$` | The ID of the batch load task. |
| `TaskStatus` | [BatchLoadStatus](shapes-1.md#batchloadstatus) | no |  | Status of the batch load task. |
| `DatabaseName` | string | no |  | Database name for the database into which a batch load task loads data. |
| `TableName` | string | no |  | Table name for the table into which a batch load task loads data. |
| `CreationTime` | timestamp | no |  | The time when the Timestream batch load task was created. |
| `LastUpdatedTime` | timestamp | no |  | The time when the Timestream batch load task was last updated. |
| `ResumableUntil` | timestamp | no |  |  |

### BatchLoadTaskDescription

- Kind: structure
- Details about a batch load task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskId` | string | no | length 3..32; pattern `^[A-Z0-9]+$` | The ID of the batch load task. |
| `ErrorMessage` | string | no | length 1..2048 |  |
| `DataSourceConfiguration` | [DataSourceConfiguration](shapes-1.md#datasourceconfiguration) | no |  | Configuration details about the data source for a batch load task. |
| `ProgressReport` | [BatchLoadProgressReport](shapes-1.md#batchloadprogressreport) | no |  |  |
| `ReportConfiguration` | [ReportConfiguration](shapes-1.md#reportconfiguration) | no |  | Report configuration for a batch load task. This contains details about where error reports are stored. |
| `DataModelConfiguration` | [DataModelConfiguration](shapes-1.md#datamodelconfiguration) | no |  | Data model configuration for a batch load task. This contains details about where a data model for a batch load task is stored. |
| `TargetDatabaseName` | string | no |  |  |
| `TargetTableName` | string | no |  |  |
| `TaskStatus` | [BatchLoadStatus](shapes-1.md#batchloadstatus) | no |  | Status of the batch load task. |
| `RecordVersion` | long | no | model default `0` |  |
| `CreationTime` | timestamp | no |  | The time when the Timestream batch load task was created. |
| `LastUpdatedTime` | timestamp | no |  | The time when the Timestream batch load task was last updated. |
| `ResumableUntil` | timestamp | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Timestream was unable to process this request because it contains resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### CsvConfiguration

- Kind: structure
- A delimited data format where the column separator can be a comma and the record separator is a newline character.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnSeparator` | string | no | length 1..1 | Column separator can be one of comma (','), pipe ('\|), semicolon (';'), tab('/t'), or blank space (' '). |
| `EscapeChar` | string | no | length 1..1 | Escape character can be one of |
| `QuoteChar` | string | no | length 1..1 | Can be single quote (') or double quote ("). |
| `NullValue` | string | no | length 1..256 | Can be blank space (' '). |
| `TrimWhiteSpace` | boolean | no |  | Specifies to trim leading and trailing white space. |

### DataModel

- Kind: structure
- Data model for a batch load task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeColumn` | string | no | length 1..256 | Source column to be mapped to time. |
| `TimeUnit` | [TimeUnit](shapes-1.md#timeunit) | no |  | The granularity of the timestamp unit. It indicates if the time value is in seconds, milliseconds, nanoseconds, or other supported values. Default is `MILLISECONDS`. |
| `DimensionMappings` | list<[DimensionMapping](shapes-1.md#dimensionmapping)> | yes | length 1.. | Source to target mappings for dimensions. |
| `MultiMeasureMappings` | [MultiMeasureMappings](shapes-1.md#multimeasuremappings) | no |  | Source to target mappings for multi-measure records. |
| `MixedMeasureMappings` | list<[MixedMeasureMapping](shapes-1.md#mixedmeasuremapping)> | no | length 1.. | Source to target mappings for measures. |
| `MeasureNameColumn` | string | no | length 1..256 |  |

### DataModelConfiguration

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataModel` | [DataModel](shapes-1.md#datamodel) | no |  |  |
| `DataModelS3Configuration` | [DataModelS3Configuration](shapes-1.md#datamodels3configuration) | no |  |  |

### DataModelS3Configuration

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` |  |
| `ObjectKey` | string | no | length 1..1024; pattern `^[a-zA-Z0-9\|!\-_*'\(\)]([a-zA-Z0-9]\|[!\-_*'\(\)\/.])+$` |  |

### DataSourceConfiguration

- Kind: structure
- Defines configuration details about the data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceS3Configuration` | [DataSourceS3Configuration](shapes-1.md#datasources3configuration) | yes |  | Configuration of an S3 location for a file which contains data to load. |
| `CsvConfiguration` | [CsvConfiguration](shapes-1.md#csvconfiguration) | no |  |  |
| `DataFormat` | [BatchLoadDataFormat](shapes-1.md#batchloaddataformat) | yes |  | This is currently CSV. |

### DataSourceS3Configuration

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The bucket name of the customer S3 bucket. |
| `ObjectKeyPrefix` | string | no | length 1..1024; pattern `^[a-zA-Z0-9\|!\-_*'\(\)]([a-zA-Z0-9]\|[!\-_*'\(\)\/.])+$` |  |

### Database

- Kind: structure
- A top-level container for a table. Databases and tables are the fundamental management concepts in Amazon Timestream. All tables in a database are encrypted with the same KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name that uniquely identifies this database. |
| `DatabaseName` | string | no |  | The name of the Timestream database. |
| `TableCount` | long | no | model default `0` | The total number of tables found within a Timestream database. |
| `KmsKeyId` | string | no | length 1..2048 | The identifier of the KMS key used to encrypt the data stored in the database. |
| `CreationTime` | timestamp | no |  | The time when the database was created, calculated from the Unix epoch time. |
| `LastUpdatedTime` | timestamp | no |  | The last time that this database was updated. |

### Dimension

- Kind: structure
- Represents the metadata attributes of the time series. For example, the name and Availability Zone of an EC2 instance or the name of the manufacturer of a wind turbine are dimensions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1.. | Dimension represents the metadata attributes of the time series. For example, the name and Availability Zone of an EC2 instance or the name of the manufacturer of a wind turbine are dimensions.<br>For constraints on dimension names, see [Naming Constraints](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html#limits.naming). |
| `Value` | string | yes |  | The value of the dimension. |
| `DimensionValueType` | [DimensionValueType](shapes-1.md#dimensionvaluetype) | no |  | The data type of the dimension for the time-series data point. |

### DimensionMapping

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceColumn` | string | no | length 1.. |  |
| `DestinationColumn` | string | no | length 1.. |  |

### DimensionValueType

- Kind: enum

| Value | Description |
|---|---|
| `VARCHAR` |  |

### Endpoint

- Kind: structure
- Represents an available endpoint against which to make API calls against, as well as the TTL for that endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | yes |  | An endpoint address. |
| `CachePeriodInMinutes` | long | yes | model default `0` | The TTL for the endpoint, in minutes. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Timestream was unable to fully process this request because of an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### InvalidEndpointException

- Kind: structure (error, client, HTTP 421)
- The requested endpoint was not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MagneticStoreRejectedDataLocation

- Kind: structure
- The location to write error reports for records rejected, asynchronously, during magnetic store writes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Configuration` | [S3Configuration](shapes-1.md#s3configuration) | no |  | Configuration of an S3 location to write error reports for records rejected, asynchronously, during magnetic store writes. |

### MagneticStoreWriteProperties

- Kind: structure
- The set of properties on a table for configuring magnetic store writes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableMagneticStoreWrites` | boolean | yes |  | A flag to enable magnetic store writes. |
| `MagneticStoreRejectedDataLocation` | [MagneticStoreRejectedDataLocation](shapes-1.md#magneticstorerejecteddatalocation) | no |  | The location to write error reports for records rejected asynchronously during magnetic store writes. |

### MeasureValue

- Kind: structure
- Represents the data attribute of the time series. For example, the CPU utilization of an EC2 instance or the RPM of a wind turbine are measures. MeasureValue has both name and value.<br>MeasureValue is only allowed for type `MULTI`. Using `MULTI` type, you can pass multiple data attributes associated with the same time series in a single record

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1.. | The name of the MeasureValue.<br>For constraints on MeasureValue names, see [Naming Constraints](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html#limits.naming) in the Amazon Timestream Developer Guide. |
| `Value` | string | yes | length 1..2048 | The value for the MeasureValue. For information, see [Data types](https://docs.aws.amazon.com/timestream/latest/developerguide/writes.html#writes.data-types). |
| `Type` | [MeasureValueType](shapes-1.md#measurevaluetype) | yes |  | Contains the data type of the MeasureValue for the time-series data point. |

### MeasureValueType

- Kind: enum

| Value | Description |
|---|---|
| `DOUBLE` |  |
| `BIGINT` |  |
| `VARCHAR` |  |
| `BOOLEAN` |  |
| `TIMESTAMP` |  |
| `MULTI` |  |

### MixedMeasureMapping

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MeasureName` | string | no | length 1.. |  |
| `SourceColumn` | string | no | length 1.. |  |
| `TargetMeasureName` | string | no | length 1.. |  |
| `MeasureValueType` | [MeasureValueType](shapes-1.md#measurevaluetype) | yes |  |  |
| `MultiMeasureAttributeMappings` | list<[MultiMeasureAttributeMapping](shapes-1.md#multimeasureattributemapping)> | no | length 1.. |  |

### MultiMeasureAttributeMapping

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceColumn` | string | yes | length 1.. |  |
| `TargetMultiMeasureAttributeName` | string | no | length 1.. |  |
| `MeasureValueType` | [ScalarMeasureValueType](shapes-1.md#scalarmeasurevaluetype) | no |  |  |

### MultiMeasureMappings

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetMultiMeasureName` | string | no | length 1.. |  |
| `MultiMeasureAttributeMappings` | list<[MultiMeasureAttributeMapping](shapes-1.md#multimeasureattributemapping)> | yes | length 1.. |  |

### PartitionKey

- Kind: structure
- An attribute used in partitioning data in a table. A dimension key partitions data using the values of the dimension specified by the dimension-name as partition key, while a measure key partitions data using measure names (values of the 'measure_name' column).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [PartitionKeyType](shapes-1.md#partitionkeytype) | yes |  | The type of the partition key. Options are DIMENSION (dimension key) and MEASURE (measure key). |
| `Name` | string | no | length 1.. | The name of the attribute used for a dimension key. |
| `EnforcementInRecord` | [PartitionKeyEnforcementLevel](shapes-1.md#partitionkeyenforcementlevel) | no |  | The level of enforcement for the specification of a dimension key in ingested records. Options are REQUIRED (dimension key must be specified) and OPTIONAL (dimension key does not have to be specified). |

### PartitionKeyEnforcementLevel

- Kind: enum

| Value | Description |
|---|---|
| `REQUIRED` |  |
| `OPTIONAL` |  |

### PartitionKeyType

- Kind: enum

| Value | Description |
|---|---|
| `DIMENSION` |  |
| `MEASURE` |  |

### Record

- Kind: structure
- Represents a time-series data point being written into Timestream. Each record contains an array of dimensions. Dimensions represent the metadata attributes of a time-series data point, such as the instance name or Availability Zone of an EC2 instance. A record also contains the measure name, which is the name of the measure being collected (for example, the CPU utilization of an EC2 instance). Additionally, a record contains the measure value and the value type, which is the data type of the measure value. Also, the record contains the timestamp of when the measure was collected and the timestamp unit, which represents the granularity of the timestamp.<br>Records have a `Version` field, which is a 64-bit `long` that you can use for updating data points. Writes of a duplicate record with the same dimension, timestamp, and measure name but different measure value will only succeed if the `Version` attribute of the record in the write request is higher than that of the existing record. Timestream defaults to a `Version` of `1` for records without the `Version` field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..128 | Contains the list of dimensions for time-series data points. |
| `MeasureName` | string | no | length 1.. | Measure represents the data attribute of the time series. For example, the CPU utilization of an EC2 instance or the RPM of a wind turbine are measures. |
| `MeasureValue` | string | no | length 1..2048 | Contains the measure value for the time-series data point. |
| `MeasureValueType` | [MeasureValueType](shapes-1.md#measurevaluetype) | no |  | Contains the data type of the measure value for the time-series data point. Default type is `DOUBLE`. For more information, see [Data types](https://docs.aws.amazon.com/timestream/latest/developerguide/writes.html#writes.data-types). |
| `Time` | string | no | length 1..256 | Contains the time at which the measure value for the data point was collected. The time value plus the unit provides the time elapsed since the epoch. For example, if the time value is `12345` and the unit is `ms`, then `12345 ms` have elapsed since the epoch. |
| `TimeUnit` | [TimeUnit](shapes-1.md#timeunit) | no |  | The granularity of the timestamp unit. It indicates if the time value is in seconds, milliseconds, nanoseconds, or other supported values. Default is `MILLISECONDS`. |
| `Version` | long | no |  | 64-bit attribute used for record updates. Write requests for duplicate data with a higher version number will update the existing measure value and version. In cases where the measure value is the same, `Version` will still be updated. Default value is `1`.<br>Note:<br>`Version` must be `1` or greater, or you will receive a `ValidationException` error. |
| `MeasureValues` | list<[MeasureValue](shapes-1.md#measurevalue)> | no |  | Contains the list of MeasureValue for time-series data points.<br>This is only allowed for type `MULTI`. For scalar values, use `MeasureValue` attribute of the record directly. |

### RecordsIngested

- Kind: structure
- Information on the records ingested by this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Total` | integer | no | model default `0` | Total count of successfully ingested records. |
| `MemoryStore` | integer | no | model default `0` | Count of records ingested into the memory store. |
| `MagneticStore` | integer | no | model default `0` | Count of records ingested into the magnetic store. |

### RejectedRecord

- Kind: structure
- Represents records that were not successfully inserted into Timestream due to data validation issues that must be resolved before reinserting time-series data into the system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordIndex` | integer | no | model default `0` | The index of the record in the input request for WriteRecords. Indexes begin with 0. |
| `Reason` | string | no |  | The reason why a record was not successfully inserted into Timestream. Possible causes of failure include:<br>- Records with duplicate data where there are multiple records with the same dimensions, timestamps, and measure names but:<br>- Measure values are different<br>- Version is not present in the request, or the value of version in the new record is equal to or lower than the existing value<br>If Timestream rejects data for this case, the `ExistingVersion` field in the `RejectedRecords` response will indicate the current record’s version. To force an update, you can resend the request with a version for the record set to a value greater than the `ExistingVersion`.<br>- Records with timestamps that lie outside the retention duration of the memory store.<br>Note:<br>When the retention window is updated, you will receive a `RejectedRecords` exception if you immediately try to ingest data within the new window. To avoid a `RejectedRecords` exception, wait until the duration of the new window to ingest new data. For further information, see [Best Practices for Configuring Timestream](https://docs.aws.amazon.com/timestream/latest/developerguide/best-practices.html#configuration) and [the explanation of how storage works in Timestream](https://docs.aws.amazon.com/timestream/latest/developerguide/storage.html).<br>- Records with dimensions or measures that exceed the Timestream defined limits.<br>For more information, see [Access Management](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html) in the Timestream Developer Guide. |
| `ExistingVersion` | long | no |  | The existing version of the record. This value is populated in scenarios where an identical record exists with a higher version than the version in the write request. |

### RejectedRecordsException

- Kind: structure (error, client, HTTP 419)
- WriteRecords would throw this exception in the following cases:<br>- Records with duplicate data where there are multiple records with the same dimensions, timestamps, and measure names but:<br>- Measure values are different<br>- Version is not present in the request or the value of version in the new record is equal to or lower than the existing value<br>In this case, if Timestream rejects data, the `ExistingVersion` field in the `RejectedRecords` response will indicate the current record’s version. To force an update, you can resend the request with a version for the record set to a value greater than the `ExistingVersion`.<br>- Records with timestamps that lie outside the retention duration of the memory store.<br>- Records with dimensions or measures that exceed the Timestream defined limits.<br>For more information, see [Quotas](https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html) in the Amazon Timestream Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RejectedRecords` | list<[RejectedRecord](shapes-1.md#rejectedrecord)> | no |  |  |

### ReportConfiguration

- Kind: structure
- Report configuration for a batch load task. This contains details about where error reports are stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportS3Configuration` | [ReportS3Configuration](shapes-1.md#reports3configuration) | no |  | Configuration of an S3 location to write error reports and events for a batch load. |

### ReportS3Configuration

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` |  |
| `ObjectKeyPrefix` | string | no | length 1..928; pattern `^[a-zA-Z0-9\|!\-_*'\(\)]([a-zA-Z0-9]\|[!\-_*'\(\)\/.])+$` |  |
| `EncryptionOption` | [S3EncryptionOption](shapes-1.md#s3encryptionoption) | no |  |  |
| `KmsKeyId` | string | no | length 1..2048 |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RetentionProperties

- Kind: structure
- Retention properties contain the duration for which your time-series data must be stored in the magnetic store and the memory store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MemoryStoreRetentionPeriodInHours` | long | yes | range 1..8766 | The duration for which data must be stored in the memory store. |
| `MagneticStoreRetentionPeriodInDays` | long | yes | range 1..73000 | The duration for which data must be stored in the magnetic store. |

### S3Configuration

- Kind: structure
- The configuration that specifies an S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The bucket name of the customer S3 bucket. |
| `ObjectKeyPrefix` | string | no | length 1..928; pattern `^[a-zA-Z0-9\|!\-_*'\(\)]([a-zA-Z0-9]\|[!\-_*'\(\)\/.])+$` | The object key preview for the customer S3 location. |
| `EncryptionOption` | [S3EncryptionOption](shapes-1.md#s3encryptionoption) | no |  | The encryption option for the customer S3 location. Options are S3 server-side encryption with an S3 managed key or Amazon Web Services managed key. |
| `KmsKeyId` | string | no | length 1..2048 | The KMS key ID for the customer S3 location when encrypting with an Amazon Web Services managed key. |

### S3EncryptionOption

- Kind: enum

| Value | Description |
|---|---|
| `SSE_S3` |  |
| `SSE_KMS` |  |

### ScalarMeasureValueType

- Kind: enum

| Value | Description |
|---|---|
| `DOUBLE` |  |
| `BIGINT` |  |
| `BOOLEAN` |  |
| `VARCHAR` |  |
| `TIMESTAMP` |  |

### Schema

- Kind: structure
- A Schema specifies the expected data model of the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompositePartitionKey` | list<[PartitionKey](shapes-1.md#partitionkey)> | no | length 1.. | A non-empty list of partition keys defining the attributes used to partition the table data. The order of the list determines the partition hierarchy. The name and type of each partition key as well as the partition key order cannot be changed after the table is created. However, the enforcement level of each partition key can be changed. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The instance quota of resource exceeded for this account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Table

- Kind: structure
- Represents a database table in Timestream. Tables contain one or more related time series. You can modify the retention duration of the memory store and the magnetic store for a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name that uniquely identifies this table. |
| `TableName` | string | no |  | The name of the Timestream table. |
| `DatabaseName` | string | no |  | The name of the Timestream database that contains this table. |
| `TableStatus` | [TableStatus](shapes-1.md#tablestatus) | no |  | The current state of the table:<br>- `DELETING` - The table is being deleted.<br>- `ACTIVE` - The table is ready for use. |
| `RetentionProperties` | [RetentionProperties](shapes-1.md#retentionproperties) | no |  | The retention duration for the memory store and magnetic store. |
| `CreationTime` | timestamp | no |  | The time when the Timestream table was created. |
| `LastUpdatedTime` | timestamp | no |  | The time when the Timestream table was last updated. |
| `MagneticStoreWriteProperties` | [MagneticStoreWriteProperties](shapes-1.md#magneticstorewriteproperties) | no |  | Contains properties to set on the table when enabling magnetic store writes. |
| `Schema` | [Schema](shapes-1.md#schema) | no |  | The schema of the table. |

### TableStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |
| `RESTORING` |  |

### Tag

- Kind: structure
- A tag is a label that you assign to a Timestream database and/or table. Each tag consists of a key and an optional value, both of which you define. With tags, you can categorize databases and/or tables, for example, by purpose, owner, or environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key of the tag. Tag keys are case sensitive. |
| `Value` | string | yes | length 0..256 | The value of the tag. Tag values are case-sensitive and can be null. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Too many requests were made by a user and they exceeded the service quotas. The request was throttled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### TimeUnit

- Kind: enum

| Value | Description |
|---|---|
| `MILLISECONDS` |  |
| `SECONDS` |  |
| `MICROSECONDS` |  |
| `NANOSECONDS` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- An invalid or malformed request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-write/service/2018-11-01/timestream-write-2018-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
