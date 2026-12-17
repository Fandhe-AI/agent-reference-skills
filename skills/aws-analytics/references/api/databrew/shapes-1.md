---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/databrew/service/2017-07-25/databrew-2017-07-25.json
---

# AWS Glue DataBrew data types (databrew)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `databrew`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/databrew/service/2017-07-25/databrew-2017-07-25.json#L2620-L2630 (shape `DatabaseOutputMode`, lines 2620-2630 of the model file, verbatim):

```json
    "com.amazonaws.databrew#DatabaseOutputMode": {
      "type": "enum",
      "members": {
        "NEW_TABLE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "NEW_TABLE"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Access to the specified resource was denied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AllowedStatistics

- Kind: structure
- Configuration of statistics that are allowed to be run on columns that contain detected entities. When undefined, no statistics will be computed on columns that contain detected entities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Statistics` | list<string> | yes | length 1.. | One or more column statistics to allow for columns that contain detected entities. |

### AnalyticsMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE` |  |
| `DISABLE` |  |

### ColumnSelector

- Kind: structure
- Selector of a column from a dataset for profile job configuration. One selector includes either a column name or a regular expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Regex` | string | no | length 1..255 | A regular expression for selecting a column from a dataset. |
| `Name` | string | no | length 1..255 | The name of a column from a dataset. |

### ColumnStatisticsConfiguration

- Kind: structure
- Configuration for column evaluations for a profile job. ColumnStatisticsConfiguration can be used to select evaluations and override parameters of evaluations for particular columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Selectors` | list<[ColumnSelector](shapes-1.md#columnselector)> | no | length 1.. | List of column selectors. Selectors can be used to select columns from the dataset. When selectors are undefined, configuration will be applied to all supported columns. |
| `Statistics` | [StatisticsConfiguration](shapes-1.md#statisticsconfiguration) | yes |  | Configuration for evaluations. Statistics can be used to select evaluations and override parameters of evaluations. |

### CompressionFormat

- Kind: enum

| Value | Description |
|---|---|
| `GZIP` |  |
| `LZ4` |  |
| `SNAPPY` |  |
| `BZIP2` |  |
| `DEFLATE` |  |
| `LZO` |  |
| `BROTLI` |  |
| `ZSTD` |  |
| `ZLIB` |  |

### ConditionExpression

- Kind: structure
- Represents an individual condition that evaluates to true or false.<br>Conditions are used with recipe actions. The action is only performed for column values where the condition evaluates to true.<br>If a recipe requires more than one condition, then the recipe must specify multiple `ConditionExpression` elements. Each condition is applied to the rows in a dataset first, before the recipe action is performed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Condition` | string | yes | length 1..128; pattern `^[A-Z\_]+$` | A specific condition to apply to a recipe action. For more information, see [Recipe structure](https://docs.aws.amazon.com/databrew/latest/dg/recipes.html#recipes.structure) in the Glue DataBrew Developer Guide. |
| `Value` | string | no | length 0..1024 | A value that the condition must evaluate to for the condition to succeed. |
| `TargetColumn` | string | yes | length 1..1024 | A column to apply this condition to. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting a resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CsvOptions

- Kind: structure
- Represents a set of options that define how DataBrew will read a comma-separated value (CSV) file when creating a dataset from that file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Delimiter` | string | no | length 1..1 | A single character that specifies the delimiter being used in the CSV file. |
| `HeaderRow` | boolean | no |  | A variable that specifies whether the first row in the file is parsed as the header. If this value is false, column names are auto-generated. |

### CsvOutputOptions

- Kind: structure
- Represents a set of options that define how DataBrew will write a comma-separated value (CSV) file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Delimiter` | string | no | length 1..1 | A single character that specifies the delimiter used to create CSV job output. |

### DataCatalogInputDefinition

- Kind: structure
- Represents how metadata stored in the Glue Data Catalog is defined in a DataBrew dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255 | The unique identifier of the Amazon Web Services account that holds the Data Catalog that stores the data. |
| `DatabaseName` | string | yes | length 1..255 | The name of a database in the Data Catalog. |
| `TableName` | string | yes | length 1..255 | The name of a database table in the Data Catalog. This table corresponds to a DataBrew dataset. |
| `TempDirectory` | [S3Location](shapes-1.md#s3location) | no |  | Represents an Amazon location where DataBrew can store intermediate results. |

### DataCatalogOutput

- Kind: structure
- Represents options that specify how and where in the Glue Data Catalog DataBrew writes the output generated by recipe jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255 | The unique identifier of the Amazon Web Services account that holds the Data Catalog that stores the data. |
| `DatabaseName` | string | yes | length 1..255 | The name of a database in the Data Catalog. |
| `TableName` | string | yes | length 1..255 | The name of a table in the Data Catalog. |
| `S3Options` | [S3TableOutputOptions](shapes-1.md#s3tableoutputoptions) | no |  | Represents options that specify how and where DataBrew writes the Amazon S3 output generated by recipe jobs. |
| `DatabaseOptions` | [DatabaseTableOutputOptions](shapes-1.md#databasetableoutputoptions) | no |  | Represents options that specify how and where DataBrew writes the database output generated by recipe jobs. |
| `Overwrite` | boolean | no | model default `false` | A value that, if true, means that any data in the location specified for output is overwritten with new output. Not supported with DatabaseOptions. |

### DatabaseInputDefinition

- Kind: structure
- Connection information for dataset input files stored in a database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlueConnectionName` | string | yes | length 1..255 | The Glue Connection that stores the connection information for the target database. |
| `DatabaseTableName` | string | no | length 1..255 | The table within the target database. |
| `TempDirectory` | [S3Location](shapes-1.md#s3location) | no |  |  |
| `QueryString` | string | no | length 1..10000 | Custom SQL to run against the provided Glue connection. This SQL will be used as the input for DataBrew projects and jobs. |

### DatabaseOutput

- Kind: structure
- Represents a JDBC database output object which defines the output destination for a DataBrew recipe job to write into.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlueConnectionName` | string | yes | length 1..255 | The Glue connection that stores the connection information for the target database. |
| `DatabaseOptions` | [DatabaseTableOutputOptions](shapes-1.md#databasetableoutputoptions) | yes |  | Represents options that specify how and where DataBrew writes the database output generated by recipe jobs. |
| `DatabaseOutputMode` | [DatabaseOutputMode](shapes-1.md#databaseoutputmode) | no |  | The output mode to write into the database. Currently supported option: NEW_TABLE. |

### DatabaseOutputMode

- Kind: enum

| Value | Description |
|---|---|
| `NEW_TABLE` |  |

### DatabaseTableOutputOptions

- Kind: structure
- Represents options that specify how and where DataBrew writes the database output generated by recipe jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TempDirectory` | [S3Location](shapes-1.md#s3location) | no |  | Represents an Amazon S3 location (bucket name and object key) where DataBrew can store intermediate results. |
| `TableName` | string | yes | length 1..255 | A prefix for the name of a table DataBrew will create in the database. |

### Dataset

- Kind: structure
- Represents a dataset that can be processed by DataBrew.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 0..255 | The ID of the Amazon Web Services account that owns the dataset. |
| `CreatedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who created the dataset. |
| `CreateDate` | timestamp | no |  | The date and time that the dataset was created. |
| `Name` | string | yes | length 1..255 | The unique name of the dataset. |
| `Format` | [InputFormat](shapes-1.md#inputformat) | no |  | The file format of a dataset that is created from an Amazon S3 file or folder. |
| `FormatOptions` | [FormatOptions](shapes-1.md#formatoptions) | no |  | A set of options that define how DataBrew interprets the data in the dataset. |
| `Input` | [Input](shapes-1.md#input) | yes |  | Information on how DataBrew can find the dataset, in either the Glue Data Catalog or Amazon S3. |
| `LastModifiedDate` | timestamp | no |  | The last modification date and time of the dataset. |
| `LastModifiedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who last modified the dataset. |
| `Source` | [Source](shapes-1.md#source) | no |  | The location of the data for the dataset, either Amazon S3 or the Glue Data Catalog. |
| `PathOptions` | [PathOptions](shapes-1.md#pathoptions) | no |  | A set of options that defines how DataBrew interprets an Amazon S3 path of the dataset. |
| `Tags` | map<string, string> | no | length 1..200 | Metadata tags that have been applied to the dataset. |
| `ResourceArn` | string | no | length 20..2048 | The unique Amazon Resource Name (ARN) for the dataset. |

### DatasetParameter

- Kind: structure
- Represents a dataset parameter that defines type and conditions for a parameter in the Amazon S3 path of the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The name of the parameter that is used in the dataset's Amazon S3 path. |
| `Type` | [ParameterType](shapes-1.md#parametertype) | yes |  | The type of the dataset parameter, can be one of a 'String', 'Number' or 'Datetime'. |
| `DatetimeOptions` | [DatetimeOptions](shapes-1.md#datetimeoptions) | no |  | Additional parameter options such as a format and a timezone. Required for datetime parameters. |
| `CreateColumn` | boolean | no | model default `false` | Optional boolean value that defines whether the captured value of this parameter should be used to create a new column in a dataset. |
| `Filter` | [FilterExpression](shapes-1.md#filterexpression) | no |  | The optional filter expression structure to apply additional matching criteria to the parameter. |

### DatetimeOptions

- Kind: structure
- Represents additional options for correct interpretation of datetime parameters used in the Amazon S3 path of a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | string | yes | length 2..100 | Required option, that defines the datetime format used for a date parameter in the Amazon S3 path. Should use only supported datetime specifiers and separation characters, all literal a-z or A-Z characters should be escaped with single quotes. E.g. "MM.dd.yyyy-'at'-HH:mm". |
| `TimezoneOffset` | string | no | length 1..6; pattern `^(Z\|[-+](\d\|\d{2}\|\d{2}:?\d{2}))$` | Optional value for a timezone offset of the datetime parameter value in the Amazon S3 path. Shouldn't be used if Format for this parameter includes timezone fields. If no offset specified, UTC is assumed. |
| `LocaleCode` | string | no | length 2..100; pattern `^[A-Za-z0-9_\.#@\-]+$` | Optional value for a non-US locale code, needed for correct interpretation of some date formats. |

### EncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `SSE-KMS` |  |
| `SSE-S3` |  |

### EntityDetectorConfiguration

- Kind: structure
- Configuration of entity detection for a profile job. When undefined, entity detection is disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityTypes` | list<string> | yes | length 1.. | Entity types to detect. Can be any of the following:<br>- USA_SSN<br>- EMAIL<br>- USA_ITIN<br>- USA_PASSPORT_NUMBER<br>- PHONE_NUMBER<br>- USA_DRIVING_LICENSE<br>- BANK_ACCOUNT<br>- CREDIT_CARD<br>- IP_ADDRESS<br>- MAC_ADDRESS<br>- USA_DEA_NUMBER<br>- USA_HCPCS_CODE<br>- USA_NATIONAL_PROVIDER_IDENTIFIER<br>- USA_NATIONAL_DRUG_CODE<br>- USA_HEALTH_INSURANCE_CLAIM_NUMBER<br>- USA_MEDICARE_BENEFICIARY_IDENTIFIER<br>- USA_CPT_CODE<br>- PERSON_NAME<br>- DATE<br>The Entity type group USA_ALL is also supported, and includes all of the above entity types except PERSON_NAME and DATE. |
| `AllowedStatistics` | list<[AllowedStatistics](shapes-1.md#allowedstatistics)> | no | length 1.. | Configuration of statistics that are allowed to be run on columns that contain detected entities. When undefined, no statistics will be computed on columns that contain detected entities. |

### ExcelOptions

- Kind: structure
- Represents a set of options that define how DataBrew will interpret a Microsoft Excel file when creating a dataset from that file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SheetNames` | list<string> | no | length 1..1 | One or more named sheets in the Excel file that will be included in the dataset. |
| `SheetIndexes` | list<integer> | no | length 1..1 | One or more sheet numbers in the Excel file that will be included in the dataset. |
| `HeaderRow` | boolean | no |  | A variable that specifies whether the first row in the file is parsed as the header. If this value is false, column names are auto-generated. |

### FilesLimit

- Kind: structure
- Represents a limit imposed on number of Amazon S3 files that should be selected for a dataset from a connected Amazon S3 path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxFiles` | integer | yes | range 1.. | The number of Amazon S3 files to select. |
| `OrderedBy` | [OrderedBy](shapes-1.md#orderedby) | no |  | A criteria to use for Amazon S3 files sorting before their selection. By default uses LAST_MODIFIED_DATE as a sorting criteria. Currently it's the only allowed value. |
| `Order` | [Order](shapes-1.md#order) | no |  | A criteria to use for Amazon S3 files sorting before their selection. By default uses DESCENDING order, i.e. most recent files are selected first. Another possible value is ASCENDING. |

### FilterExpression

- Kind: structure
- Represents a structure for defining parameter conditions. Supported conditions are described here: [Supported conditions for dynamic datasets](https://docs.aws.amazon.com/databrew/latest/dg/datasets.multiple-files.html#conditions.for.dynamic.datasets) in the Glue DataBrew Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 4..1024; pattern `^[<>0-9A-Za-z_.,:)(!= ]+$` | The expression which includes condition names followed by substitution variables, possibly grouped and combined with other conditions. For example, "(starts_with :prefix1 or starts_with :prefix2) and (ends_with :suffix1 or ends_with :suffix2)". Substitution variables should start with ':' symbol. |
| `ValuesMap` | map<string, string> | yes |  | The map of substitution variable names to their values used in this filter expression. |

### FormatOptions

- Kind: structure
- Represents a set of options that define the structure of either comma-separated value (CSV), Excel, or JSON input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Json` | [JsonOptions](shapes-1.md#jsonoptions) | no |  | Options that define how JSON input is to be interpreted by DataBrew. |
| `Excel` | [ExcelOptions](shapes-1.md#exceloptions) | no |  | Options that define how Excel input is to be interpreted by DataBrew. |
| `Csv` | [CsvOptions](shapes-1.md#csvoptions) | no |  | Options that define how CSV input is to be interpreted by DataBrew. |

### Input

- Kind: structure
- Represents information on how DataBrew can find data, in either the Glue Data Catalog or Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3InputDefinition` | [S3Location](shapes-1.md#s3location) | no |  | The Amazon S3 location where the data is stored. |
| `DataCatalogInputDefinition` | [DataCatalogInputDefinition](shapes-1.md#datacataloginputdefinition) | no |  | The Glue Data Catalog parameters for the data. |
| `DatabaseInputDefinition` | [DatabaseInputDefinition](shapes-1.md#databaseinputdefinition) | no |  | Connection information for dataset input files stored in a database. |
| `Metadata` | [Metadata](shapes-1.md#metadata) | no |  | Contains additional resource information needed for specific datasets. |

### InputFormat

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `JSON` |  |
| `PARQUET` |  |
| `EXCEL` |  |
| `ORC` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal service failure occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Job

- Kind: structure
- Represents all of the attributes of a DataBrew job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 0..255 | The ID of the Amazon Web Services account that owns the job. |
| `CreatedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who created the job. |
| `CreateDate` | timestamp | no |  | The date and time that the job was created. |
| `DatasetName` | string | no | length 1..255 | A dataset that the job is to process. |
| `EncryptionKeyArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of an encryption key that is used to protect the job output. For more information, see [Encrypting data written by DataBrew jobs](https://docs.aws.amazon.com/databrew/latest/dg/encryption-security-configuration.html) |
| `EncryptionMode` | [EncryptionMode](shapes-1.md#encryptionmode) | no |  | The encryption mode for the job, which can be one of the following:<br>- `SSE-KMS` - Server-side encryption with keys managed by KMS.<br>- `SSE-S3` - Server-side encryption with keys managed by Amazon S3. |
| `Name` | string | yes | length 1..240 | The unique name of the job. |
| `Type` | [JobType](shapes-1.md#jobtype) | no |  | The job type of the job, which must be one of the following:<br>- `PROFILE` - A job to analyze a dataset, to determine its size, data types, data distribution, and more.<br>- `RECIPE` - A job to apply one or more transformations to a dataset. |
| `LastModifiedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who last modified the job. |
| `LastModifiedDate` | timestamp | no |  | The modification date and time of the job. |
| `LogSubscription` | [LogSubscription](shapes-1.md#logsubscription) | no |  | The current status of Amazon CloudWatch logging for the job. |
| `MaxCapacity` | integer | no | model default `0` | The maximum number of nodes that can be consumed when the job processes data. |
| `MaxRetries` | integer | no | range 0..; model default `0` | The maximum number of times to retry the job after a job run fails. |
| `Outputs` | list<[Output](shapes-1.md#output)> | no | length 1.. | One or more artifacts that represent output from running the job. |
| `DataCatalogOutputs` | list<[DataCatalogOutput](shapes-1.md#datacatalogoutput)> | no | length 1.. | One or more artifacts that represent the Glue Data Catalog output from running the job. |
| `DatabaseOutputs` | list<[DatabaseOutput](shapes-1.md#databaseoutput)> | no | length 1.. | Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job to write into. |
| `ProjectName` | string | no | length 1..255 | The name of the project that the job is associated with. |
| `RecipeReference` | [RecipeReference](shapes-1.md#recipereference) | no |  | A set of steps that the job runs. |
| `ResourceArn` | string | no | length 20..2048 | The unique Amazon Resource Name (ARN) for the job. |
| `RoleArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the role to be assumed for this job. |
| `Timeout` | integer | no | range 0..; model default `0` | The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of `TIMEOUT`. |
| `Tags` | map<string, string> | no | length 1..200 | Metadata tags that have been applied to the job. |
| `JobSample` | [JobSample](shapes-1.md#jobsample) | no |  | A sample configuration for profile jobs only, which determines the number of rows on which the profile job is run. If a `JobSample` value isn't provided, the default value is used. The default value is CUSTOM_ROWS for the mode parameter and 20,000 for the size parameter. |
| `ValidationConfigurations` | list<[ValidationConfiguration](shapes-1.md#validationconfiguration)> | no | length 1.. | List of validation configurations that are applied to the profile job. |

### JobRun

- Kind: structure
- Represents one run of a DataBrew job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attempt` | integer | no | model default `0` | The number of times that DataBrew has attempted to run the job. |
| `CompletedOn` | timestamp | no |  | The date and time when the job completed processing. |
| `DatasetName` | string | no | length 1..255 | The name of the dataset for the job to process. |
| `ErrorMessage` | string | no |  | A message indicating an error (if any) that was encountered when the job ran. |
| `ExecutionTime` | integer | no | model default `0` | The amount of time, in seconds, during which a job run consumed resources. |
| `JobName` | string | no | length 1..240 | The name of the job being processed during this run. |
| `RunId` | string | no | length 1..255 | The unique identifier of the job run. |
| `State` | [JobRunState](shapes-1.md#jobrunstate) | no |  | The current state of the job run entity itself. |
| `LogSubscription` | [LogSubscription](shapes-1.md#logsubscription) | no |  | The current status of Amazon CloudWatch logging for the job run. |
| `LogGroupName` | string | no | length 1..512 | The name of an Amazon CloudWatch log group, where the job writes diagnostic messages when it runs. |
| `Outputs` | list<[Output](shapes-1.md#output)> | no | length 1.. | One or more output artifacts from a job run. |
| `DataCatalogOutputs` | list<[DataCatalogOutput](shapes-1.md#datacatalogoutput)> | no | length 1.. | One or more artifacts that represent the Glue Data Catalog output from running the job. |
| `DatabaseOutputs` | list<[DatabaseOutput](shapes-1.md#databaseoutput)> | no | length 1.. | Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job to write into. |
| `RecipeReference` | [RecipeReference](shapes-1.md#recipereference) | no |  | The set of steps processed by the job. |
| `StartedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who initiated the job run. |
| `StartedOn` | timestamp | no |  | The date and time when the job run began. |
| `JobSample` | [JobSample](shapes-1.md#jobsample) | no |  | A sample configuration for profile jobs only, which determines the number of rows on which the profile job is run. If a `JobSample` value isn't provided, the default is used. The default value is CUSTOM_ROWS for the mode parameter and 20,000 for the size parameter. |
| `ValidationConfigurations` | list<[ValidationConfiguration](shapes-1.md#validationconfiguration)> | no | length 1.. | List of validation configurations that are applied to the profile job run. |

### JobRunState

- Kind: enum

| Value | Description |
|---|---|
| `STARTING` |  |
| `RUNNING` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `TIMEOUT` |  |

### JobSample

- Kind: structure
- A sample configuration for profile jobs only, which determines the number of rows on which the profile job is run. If a `JobSample` value isn't provided, the default is used. The default value is CUSTOM_ROWS for the mode parameter and 20,000 for the size parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [SampleMode](shapes-1.md#samplemode) | no |  | A value that determines whether the profile job is run on the entire dataset or a specified number of rows. This value must be one of the following:<br>- FULL_DATASET - The profile job is run on the entire dataset.<br>- CUSTOM_ROWS - The profile job is run on the number of rows specified in the `Size` parameter. |
| `Size` | long | no |  | The `Size` parameter is only required when the mode is CUSTOM_ROWS. The profile job is run on the specified number of rows. The maximum value for size is Long.MAX_VALUE.<br>Long.MAX_VALUE = 9223372036854775807 |

### JobType

- Kind: enum

| Value | Description |
|---|---|
| `PROFILE` |  |
| `RECIPE` |  |

### JsonOptions

- Kind: structure
- Represents the JSON-specific options that define how input is to be interpreted by Glue DataBrew.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiLine` | boolean | no | model default `false` | A value that specifies whether JSON input contains embedded new line characters. |

### LogSubscription

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE` |  |
| `DISABLE` |  |

### Metadata

- Kind: structure
- Contains additional resource information needed for specific datasets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) associated with the dataset. Currently, DataBrew only supports ARNs from Amazon AppFlow. |

### Order

- Kind: enum

| Value | Description |
|---|---|
| `DESCENDING` |  |
| `ASCENDING` |  |

### OrderedBy

- Kind: enum

| Value | Description |
|---|---|
| `LAST_MODIFIED_DATE` |  |

### Output

- Kind: structure
- Represents options that specify how and where in Amazon S3 DataBrew writes the output generated by recipe jobs or profile jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompressionFormat` | [CompressionFormat](shapes-1.md#compressionformat) | no |  | The compression algorithm used to compress the output text of the job. |
| `Format` | [OutputFormat](shapes-1.md#outputformat) | no |  | The data format of the output of the job. |
| `PartitionColumns` | list<string> | no | length 0..200 | The names of one or more partition columns for the output of the job. |
| `Location` | [S3Location](shapes-1.md#s3location) | yes |  | The location in Amazon S3 where the job writes its output. |
| `Overwrite` | boolean | no | model default `false` | A value that, if true, means that any data in the location specified for output is overwritten with new output. |
| `FormatOptions` | [OutputFormatOptions](shapes-1.md#outputformatoptions) | no |  | Represents options that define how DataBrew formats job output files. |
| `MaxOutputFiles` | integer | no | range 1..999 | Maximum number of files to be generated by the job and written to the output folder. For output partitioned by column(s), the MaxOutputFiles value is the maximum number of files per partition. |

### OutputFormat

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `JSON` |  |
| `PARQUET` |  |
| `GLUEPARQUET` |  |
| `AVRO` |  |
| `ORC` |  |
| `XML` |  |
| `TABLEAUHYPER` |  |

### OutputFormatOptions

- Kind: structure
- Represents a set of options that define the structure of comma-separated (CSV) job output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Csv` | [CsvOutputOptions](shapes-1.md#csvoutputoptions) | no |  | Represents a set of options that define the structure of comma-separated value (CSV) job output. |

### ParameterType

- Kind: enum

| Value | Description |
|---|---|
| `Datetime` |  |
| `Number` |  |
| `String` |  |

### PathOptions

- Kind: structure
- Represents a set of options that define how DataBrew selects files for a given Amazon S3 path in a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastModifiedDateCondition` | [FilterExpression](shapes-1.md#filterexpression) | no |  | If provided, this structure defines a date range for matching Amazon S3 objects based on their LastModifiedDate attribute in Amazon S3. |
| `FilesLimit` | [FilesLimit](shapes-1.md#fileslimit) | no |  | If provided, this structure imposes a limit on a number of files that should be selected. |
| `Parameters` | map<string, [DatasetParameter](shapes-1.md#datasetparameter)> | no | length 1..10 | A structure that maps names of parameters used in the Amazon S3 path of a dataset to their definitions. |

### ProfileConfiguration

- Kind: structure
- Configuration for profile jobs. Configuration can be used to select columns, do evaluations, and override default parameters of evaluations. When configuration is undefined, the profile job will apply default settings to all supported columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetStatisticsConfiguration` | [StatisticsConfiguration](shapes-1.md#statisticsconfiguration) | no |  | Configuration for inter-column evaluations. Configuration can be used to select evaluations and override parameters of evaluations. When configuration is undefined, the profile job will run all supported inter-column evaluations. |
| `ProfileColumns` | list<[ColumnSelector](shapes-1.md#columnselector)> | no | length 1.. | List of column selectors. ProfileColumns can be used to select columns from the dataset. When ProfileColumns is undefined, the profile job will profile all supported columns. |
| `ColumnStatisticsConfigurations` | list<[ColumnStatisticsConfiguration](shapes-1.md#columnstatisticsconfiguration)> | no | length 1.. | List of configurations for column evaluations. ColumnStatisticsConfigurations are used to select evaluations and override parameters of evaluations for particular columns. When ColumnStatisticsConfigurations is undefined, the profile job will profile all supported columns and run all supported evaluations. |
| `EntityDetectorConfiguration` | [EntityDetectorConfiguration](shapes-1.md#entitydetectorconfiguration) | no |  | Configuration of entity detection for a profile job. When undefined, entity detection is disabled. |

### Project

- Kind: structure
- Represents all of the attributes of a DataBrew project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 0..255 | The ID of the Amazon Web Services account that owns the project. |
| `CreateDate` | timestamp | no |  | The date and time that the project was created. |
| `CreatedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who crated the project. |
| `DatasetName` | string | no | length 1..255 | The dataset that the project is to act upon. |
| `LastModifiedDate` | timestamp | no |  | The last modification date and time for the project. |
| `LastModifiedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who last modified the project. |
| `Name` | string | yes | length 1..255 | The unique name of a project. |
| `RecipeName` | string | yes | length 1..255 | The name of a recipe that will be developed during a project session. |
| `ResourceArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) for the project. |
| `Sample` | [Sample](shapes-1.md#sample) | no |  | The sample size and sampling type to apply to the data. If this parameter isn't specified, then the sample consists of the first 500 rows from the dataset. |
| `Tags` | map<string, string> | no | length 1..200 | Metadata tags that have been applied to the project. |
| `RoleArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the role that will be assumed for this project. |
| `OpenedBy` | string | no |  | The Amazon Resource Name (ARN) of the user that opened the project for use. |
| `OpenDate` | timestamp | no |  | The date and time when the project was opened. |

### Recipe

- Kind: structure
- Represents one or more actions to be performed on a DataBrew dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who created the recipe. |
| `CreateDate` | timestamp | no |  | The date and time that the recipe was created. |
| `LastModifiedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who last modified the recipe. |
| `LastModifiedDate` | timestamp | no |  | The last modification date and time of the recipe. |
| `ProjectName` | string | no | length 1..255 | The name of the project that the recipe is associated with. |
| `PublishedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who published the recipe. |
| `PublishedDate` | timestamp | no |  | The date and time when the recipe was published. |
| `Description` | string | no | length 0..1024 | The description of the recipe. |
| `Name` | string | yes | length 1..255 | The unique name for the recipe. |
| `ResourceArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) for the recipe. |
| `Steps` | list<[RecipeStep](shapes-1.md#recipestep)> | no |  | A list of steps that are defined by the recipe. |
| `Tags` | map<string, string> | no | length 1..200 | Metadata tags that have been applied to the recipe. |
| `RecipeVersion` | string | no | length 1..16 | The identifier for the version for the recipe. Must be one of the following:<br>- Numeric version (`X.Y`) - `X` and `Y` stand for major and minor version numbers. The maximum length of each is 6 digits, and neither can be negative values. Both `X` and `Y` are required, and "0.0" isn't a valid version.<br>- `LATEST_WORKING` - the most recent valid version being developed in a DataBrew project.<br>- `LATEST_PUBLISHED` - the most recent published version. |

### RecipeAction

- Kind: structure
- Represents a transformation and associated parameters that are used to apply a change to a DataBrew dataset. For more information, see [Recipe actions reference](https://docs.aws.amazon.com/databrew/latest/dg/recipe-actions-reference.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operation` | string | yes | length 1..128; pattern `^[A-Z\_]+$` | The name of a valid DataBrew transformation to be performed on the data. |
| `Parameters` | map<string, string> | no |  | Contextual parameters for the transformation. |

### RecipeReference

- Kind: structure
- Represents the name and version of a DataBrew recipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The name of the recipe. |
| `RecipeVersion` | string | no | length 1..16 | The identifier for the version for the recipe. |

### RecipeStep

- Kind: structure
- Represents a single step from a DataBrew recipe to be performed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [RecipeAction](shapes-1.md#recipeaction) | yes |  | The particular action to be performed in the recipe step. |
| `ConditionExpressions` | list<[ConditionExpression](shapes-1.md#conditionexpression)> | no |  | One or more conditions that must be met for the recipe step to succeed.<br>Note:<br>All of the conditions in the array must be met. In other words, all of the conditions must be combined using a logical AND operation. |

### RecipeVersionErrorDetail

- Kind: structure
- Represents any errors encountered when attempting to delete multiple recipe versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | pattern `^[1-5][0-9][0-9]$` | The HTTP status code for the error. |
| `ErrorMessage` | string | no |  | The text of the error message. |
| `RecipeVersion` | string | no | length 1..16 | The identifier for the recipe version associated with this error. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- One or more resources can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Rule

- Kind: structure
- Represents a single data quality requirement that should be validated in the scope of this dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The name of the rule. |
| `Disabled` | boolean | no | model default `false` | A value that specifies whether the rule is disabled. Once a rule is disabled, a profile job will not validate it during a job run. Default value is false. |
| `CheckExpression` | string | yes | length 4..1024; pattern `^[<>0-9A-Za-z_.,:)(!= ]+$` | The expression which includes column references, condition names followed by variable references, possibly grouped and combined with other conditions. For example, `(:col1 starts_with :prefix1 or :col1 starts_with :prefix2) and (:col1 ends_with :suffix1 or :col1 ends_with :suffix2)`. Column and value references are substitution variables that should start with the ':' symbol. Depending on the context, substitution variables' values can be either an actual value or a column name. These values are defined in the SubstitutionMap. If a CheckExpression starts with a column reference, then ColumnSelectors in the rule should be null. If ColumnSelectors has been defined, then there should be no column reference in the left side of a condition, for example, `is_between :val1 and :val2`.<br>For more information, see [Available checks](https://docs.aws.amazon.com/databrew/latest/dg/profile.data-quality-available-checks.html) |
| `SubstitutionMap` | map<string, string> | no |  | The map of substitution variable names to their values used in a check expression. Variable names should start with a ':' (colon). Variable values can either be actual values or column names. To differentiate between the two, column names should be enclosed in backticks, for example, `` ":col1": "`Column A`". `` |
| `Threshold` | [Threshold](shapes-1.md#threshold) | no |  | The threshold used with a non-aggregate check expression. Non-aggregate check expressions will be applied to each row in a specific column, and the threshold will be used to determine whether the validation succeeds. |
| `ColumnSelectors` | list<[ColumnSelector](shapes-1.md#columnselector)> | no | length 1.. | List of column selectors. Selectors can be used to select columns using a name or regular expression from the dataset. Rule will be applied to selected columns. |

### RulesetItem

- Kind: structure
- Contains metadata about the ruleset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 0..255 | The ID of the Amazon Web Services account that owns the ruleset. |
| `CreatedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who created the ruleset. |
| `CreateDate` | timestamp | no |  | The date and time that the ruleset was created. |
| `Description` | string | no | length 0..1024 | The description of the ruleset. |
| `LastModifiedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who last modified the ruleset. |
| `LastModifiedDate` | timestamp | no |  | The modification date and time of the ruleset. |
| `Name` | string | yes | length 1..255 | The name of the ruleset. |
| `ResourceArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) for the ruleset. |
| `RuleCount` | integer | no | range 0..; model default `0` | The number of rules that are defined in the ruleset. |
| `Tags` | map<string, string> | no | length 1..200 | Metadata tags that have been applied to the ruleset. |
| `TargetArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of a resource (dataset) that the ruleset is associated with. |

### S3Location

- Kind: structure
- Represents an Amazon S3 location (bucket name, bucket owner, and object key) where DataBrew can read input data, or write output from a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..63 | The Amazon S3 bucket name. |
| `Key` | string | no | length 1..1280 | The unique name of the object in the bucket. |
| `BucketOwner` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the bucket owner. |

### S3TableOutputOptions

- Kind: structure
- Represents options that specify how and where DataBrew writes the Amazon S3 output generated by recipe jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Location` | [S3Location](shapes-1.md#s3location) | yes |  | Represents an Amazon S3 location (bucket name and object key) where DataBrew can write output from a job. |

### Sample

- Kind: structure
- Represents the sample size and sampling type for DataBrew to use for interactive data analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Size` | integer | no | range 1..5000 | The number of rows in the sample. |
| `Type` | [SampleType](shapes-1.md#sampletype) | yes |  | The way in which DataBrew obtains rows from a dataset. |

### SampleMode

- Kind: enum

| Value | Description |
|---|---|
| `FULL_DATASET` |  |
| `CUSTOM_ROWS` |  |

### SampleType

- Kind: enum

| Value | Description |
|---|---|
| `FIRST_N` |  |
| `LAST_N` |  |
| `RANDOM` |  |

### Schedule

- Kind: structure
- Represents one or more dates and times when a job is to run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 0..255 | The ID of the Amazon Web Services account that owns the schedule. |
| `CreatedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who created the schedule. |
| `CreateDate` | timestamp | no |  | The date and time that the schedule was created. |
| `JobNames` | list<string> | no | length 0..50 | A list of jobs to be run, according to the schedule. |
| `LastModifiedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who last modified the schedule. |
| `LastModifiedDate` | timestamp | no |  | The date and time when the schedule was last modified. |
| `ResourceArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the schedule. |
| `CronExpression` | string | no | length 1..512 | The dates and times when the job is to run. For more information, see [Cron expressions](https://docs.aws.amazon.com/databrew/latest/dg/jobs.cron.html) in the Glue DataBrew Developer Guide. |
| `Tags` | map<string, string> | no | length 1..200 | Metadata tags that have been applied to the schedule. |
| `Name` | string | yes | length 1..255 | The name of the schedule. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- A service quota is exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ASSIGNED` |  |
| `FAILED` |  |
| `INITIALIZING` |  |
| `PROVISIONING` |  |
| `READY` |  |
| `RECYCLING` |  |
| `ROTATING` |  |
| `TERMINATED` |  |
| `TERMINATING` |  |
| `UPDATING` |  |

### Source

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `DATA-CATALOG` |  |
| `DATABASE` |  |

### StatisticOverride

- Kind: structure
- Override of a particular evaluation for a profile job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Statistic` | string | yes | length 1..128; pattern `^[A-Z\_]+$` | The name of an evaluation |
| `Parameters` | map<string, string> | yes |  | A map that includes overrides of an evaluation’s parameters. |

### StatisticsConfiguration

- Kind: structure
- Configuration of evaluations for a profile job. This configuration can be used to select evaluations and override the parameters of selected evaluations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludedStatistics` | list<string> | no | length 1.. | List of included evaluations. When the list is undefined, all supported evaluations will be included. |
| `Overrides` | list<[StatisticOverride](shapes-1.md#statisticoverride)> | no | length 1.. | List of overrides for evaluations. |

### Threshold

- Kind: structure
- The threshold used with a non-aggregate check expression. The non-aggregate check expression will be applied to each row in a specific column. Then the threshold will be used to determine whether the validation succeeds.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | double | yes | range 0..; model default `0` | The value of a threshold. |
| `Type` | [ThresholdType](shapes-1.md#thresholdtype) | no |  | The type of a threshold. Used for comparison of an actual count of rows that satisfy the rule to the threshold value. |
| `Unit` | [ThresholdUnit](shapes-1.md#thresholdunit) | no |  | Unit of threshold value. Can be either a COUNT or PERCENTAGE of the full sample size used for validation. |

### ThresholdType

- Kind: enum

| Value | Description |
|---|---|
| `GREATER_THAN_OR_EQUAL` |  |
| `LESS_THAN_OR_EQUAL` |  |
| `GREATER_THAN` |  |
| `LESS_THAN` |  |

### ThresholdUnit

- Kind: enum

| Value | Description |
|---|---|
| `COUNT` |  |
| `PERCENTAGE` |  |

### ValidationConfiguration

- Kind: structure
- Configuration for data quality validation. Used to select the Rulesets and Validation Mode to be used in the profile job. When ValidationConfiguration is null, the profile job will run without data quality validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RulesetArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) for the ruleset to be validated in the profile job. The TargetArn of the selected ruleset should be the same as the Amazon Resource Name (ARN) of the dataset that is associated with the profile job. |
| `ValidationMode` | [ValidationMode](shapes-1.md#validationmode) | no |  | Mode of data quality validation. Default mode is “CHECK_ALL” which verifies all rules defined in the selected ruleset. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input parameters for this request failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ValidationMode

- Kind: enum

| Value | Description |
|---|---|
| `CHECK_ALL` |  |

### ViewFrame

- Kind: structure
- Represents the data being transformed during an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartColumnIndex` | integer | yes | range 0.. | The starting index for the range of columns to return in the view frame. |
| `ColumnRange` | integer | no | range 0..20 | The number of columns to include in the view frame, beginning with the `StartColumnIndex` value and ignoring any columns in the `HiddenColumns` list. |
| `HiddenColumns` | list<string> | no |  | A list of columns to hide in the view frame. |
| `StartRowIndex` | integer | no | range 0.. | The starting index for the range of rows to return in the view frame. |
| `RowRange` | integer | no |  | The number of rows to include in the view frame, beginning with the `StartRowIndex` value. |
| `Analytics` | [AnalyticsMode](shapes-1.md#analyticsmode) | no |  | Controls if analytics computation is enabled or disabled. Enabled by default. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/databrew/service/2017-07-25/databrew-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
