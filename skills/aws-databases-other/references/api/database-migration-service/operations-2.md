---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json
---

# AWS Database Migration Service operations (database-migration-service) (part 2/4)

## Signature / Usage

Operations of `database-migration-service` (sdkId `Database Migration Service`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteReplicationTaskAssessmentRun`

- Deletes the record of a single premigration assessment run.<br>This operation removes all metadata that DMS maintains about this assessment run. However, the operation leaves untouched all information about this assessment run that is stored in your Amazon S3 bucket.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DeleteReplicationTaskAssessmentRun`
- CLI: `aws dms delete-replication-task-assessment-run`
- boto3: `delete_replication_task_assessment_run` (client `dms`)
- IAM actions: `dms:DeleteReplicationTaskAssessmentRun`

Request (`DeleteReplicationTaskAssessmentRunMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskAssessmentRunArn` | string | yes |  | Amazon Resource Name (ARN) of the premigration assessment run to be deleted. |

Response (`DeleteReplicationTaskAssessmentRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTaskAssessmentRun` | [ReplicationTaskAssessmentRun](shapes-2.md#replicationtaskassessmentrun) |  | The `ReplicationTaskAssessmentRun` object for the deleted assessment run. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeAccountAttributes`

- Lists all of the DMS attributes for a customer account. These attributes include DMS quotas for the account and a unique account identifier in a particular DMS region. DMS quotas include a list of resource quotas supported by the account, such as the number of replication instances allowed. The description for each resource quota, includes the quota name, current usage toward that quota, and the quota's maximum value. DMS uses the unique account identifier to name each artifact used by DMS in the given region.<br>This command does not take any parameters.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeAccountAttributes`
- CLI: `aws dms describe-account-attributes`
- boto3: `describe_account_attributes` (client `dms`)
- IAM actions: `dms:DescribeAccountAttributes`

Request (`DescribeAccountAttributesMessage`):

(no members)

Response (`DescribeAccountAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountQuotas` | list<[AccountQuota](shapes-1.md#accountquota)> |  | Account quota information. |
| `UniqueAccountIdentifier` | string |  | A unique DMS identifier for an account in a particular Amazon Web Services Region. The value of this identifier has the following format: `c99999999999`. DMS uses this identifier to name artifacts. For example, DMS uses this identifier to name the default Amazon S3 bucket for storing task assessment reports in a given Amazon Web Services Region. The format of this S3 bucket name is the following: `dms-AccountNumber-UniqueAccountIdentifier.` Here is an example name for this default S3 bucket: `dms-111122223333-c44445555666`.<br>Note:<br>DMS supports the `UniqueAccountIdentifier` parameter in versions 3.1.4 and later. |

Example from the model (`smithy.api#examples` of `DescribeAccountAttributes`, lines 6162-6184 of the model file, verbatim): Describe acount attributes

```json
          {
            "title": "Describe acount attributes",
            "documentation": "Lists all of the AWS DMS attributes for a customer account. The attributes include AWS DMS quotas for the account, such as the number of replication instances allowed. The description for a quota includes the quota name, current usage toward that quota, and the quota's maximum value. This operation does not take any parameters.",
            "output": {
              "AccountQuotas": [
                {
                  "Max": 20,
                  "AccountQuotaName": "ReplicationInstances",
                  "Used": 0
                },
                {
                  "Max": 20,
                  "AccountQuotaName": "AllocatedStorage",
                  "Used": 0
                },
                {
                  "Max": 20,
                  "AccountQuotaName": "Endpoints",
                  "Used": 0
                }
              ]
            }
          }
```

### `DescribeApplicableIndividualAssessments`

- Provides a list of individual assessments that you can specify for a new premigration assessment run, given one or more parameters.<br>If you specify an existing migration task, this operation provides the default individual assessments you can specify for that task. Otherwise, the specified parameters model elements of a possible migration task on which to base a premigration assessment run.<br>To use these migration task modeling parameters, you must specify an existing replication instance, a source database engine, a target database engine, and a migration type. This combination of parameters potentially limits the default individual assessments available for an assessment run created for a corresponding migration task.<br>If you specify no parameters, this operation provides a list of all possible individual assessments that you can specify for an assessment run. If you specify any one of the task modeling parameters, you must specify all of them or the operation cannot provide a list of individual assessments. The only parameter that you can specify alone is for an existing migration task. The specified task definition then determines the default list of individual assessments that you can specify in an assessment run for the task.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeApplicableIndividualAssessments`
- CLI: `aws dms describe-applicable-individual-assessments`
- boto3: `describe_applicable_individual_assessments` (client `dms`)
- IAM actions: `dms:DescribeApplicableIndividualAssessments`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeApplicableIndividualAssessmentsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | no |  | Amazon Resource Name (ARN) of a migration task on which you want to base the default list of individual assessments. |
| `ReplicationInstanceArn` | string | no |  | ARN of a replication instance on which you want to base the default list of individual assessments. |
| `ReplicationConfigArn` | string | no |  | Amazon Resource Name (ARN) of a serverless replication on which you want to base the default list of individual assessments. |
| `SourceEngineName` | string | no |  | Name of a database engine that the specified replication instance supports as a source. |
| `TargetEngineName` | string | no |  | Name of a database engine that the specified replication instance supports as a target. |
| `MigrationType` | [MigrationTypeValue](shapes-1.md#migrationtypevalue) | no |  | Name of the migration type that each provided individual assessment must support. |
| `MaxRecords` | integer | no |  | Maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | Optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeApplicableIndividualAssessmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IndividualAssessmentNames` | list<string> |  | List of names for the individual assessments supported by the premigration assessment run that you start based on the specified request parameters. For more information on the available individual assessments, including compatibility with different migration task configurations, see [Working with premigration assessment runs](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.AssessmentReport.html) in the Database Migration Service User Guide. |
| `Marker` | string |  | Pagination token returned for you to pass to a subsequent request. If you pass this token as the `Marker` value in a subsequent request, the response includes only records beyond the marker, up to the value specified in the request by `MaxRecords`. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeCertificates`

- Provides a description of the certificate.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeCertificates`
- CLI: `aws dms describe-certificates`
- boto3: `describe_certificates` (client `dms`)
- IAM actions: `dms:DescribeCertificates`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeCertificatesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the certificates described in the form of key-value pairs. Valid values are `certificate-arn` and `certificate-id`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 10 |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeCertificatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | The pagination token. |
| `Certificates` | list<[Certificate](shapes-1.md#certificate)> |  | The Secure Sockets Layer (SSL) certificates associated with the replication instance. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeCertificates`, lines 6339-6359 of the model file, verbatim): Describe certificates

```json
          {
            "title": "Describe certificates",
            "documentation": "Provides a description of the certificate.",
            "input": {
              "Filters": [
                {
                  "Name": "string",
                  "Values": [
                    "string",
                    "string"
                  ]
                }
              ],
              "MaxRecords": 123,
              "Marker": ""
            },
            "output": {
              "Marker": "",
              "Certificates": []
            }
          }
```

### `DescribeConnections`

- Describes the status of the connections that have been made between the replication instance and an endpoint. Connections are created when you test an endpoint.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeConnections`
- CLI: `aws dms describe-connections`
- boto3: `describe_connections` (client `dms`)
- IAM actions: `dms:DescribeConnections`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeConnectionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters applied to the connection.<br>Valid filter names: endpoint-arn \| replication-instance-arn |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeConnectionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Connections` | list<[Connection](shapes-1.md#connection)> |  | A description of the connections. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeConnections`, lines 6430-6458 of the model file, verbatim): Describe connections

```json
          {
            "title": "Describe connections",
            "documentation": "Describes the status of the connections that have been made between the replication instance and an endpoint. Connections are created when you test an endpoint.",
            "input": {
              "Filters": [
                {
                  "Name": "string",
                  "Values": [
                    "string",
                    "string"
                  ]
                }
              ],
              "MaxRecords": 123,
              "Marker": ""
            },
            "output": {
              "Marker": "",
              "Connections": [
                {
                  "Status": "successful",
                  "ReplicationInstanceIdentifier": "test",
                  "EndpointArn": "arn:aws:dms:us-east-arn:aws:dms:us-east-1:123456789012:endpoint:ZW5UAN6P4E77EC7YWHK4RZZ3BE",
                  "EndpointIdentifier": "testsrc1",
                  "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ"
                }
              ]
            }
          }
```

### `DescribeConversionConfiguration`

- Returns configuration parameters for a schema conversion project.<br>Required permissions: `dms:DescribeConversionConfiguration`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeConversionConfiguration`
- CLI: `aws dms describe-conversion-configuration`
- boto3: `describe_conversion_configuration` (client `dms`)
- IAM actions: `dms:DescribeConversionConfiguration`

Request (`DescribeConversionConfigurationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The name or Amazon Resource Name (ARN) for the schema conversion project to describe. |

Response (`DescribeConversionConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MigrationProjectIdentifier` | string |  | The name or Amazon Resource Name (ARN) for the schema conversion project. |
| `ConversionConfiguration` | string |  | A JSON string that contains the schema conversion settings for the migration project. For the format and available settings, see [Specifying schema conversion settings for migration projects](https://docs.aws.amazon.com/dms/latest/userguide/schema-conversion-settings.html). |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeConversionConfiguration`, lines 6559-6569 of the model file, verbatim): Retrieving conversion configuration for a migration project

```json
          {
            "title": "Retrieving conversion configuration for a migration project",
            "documentation": "The following example retrieves the conversion configuration for a migration project.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
            },
            "output": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "ConversionConfiguration": "{\"Common project settings\":{\"ShowSeverityLevelInSql\":\"CRITICAL\",\"EnableGenAiConversion\":false},\"MSSQL_TO_AURORA_POSTGRESQL\":{\"ConvertProceduresToFunction\":true,\"UniqueIndexGeneration\":true,\"CaseSensitivityNames\":false},\"Conversion version\":{\"MSSQL_TO_AURORA_POSTGRESQL_target_engine_version\":\"15\"}}"
            }
          }
```

### `DescribeDataMigrations`

- Returns information about data migrations.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeDataMigrations`
- CLI: `aws dms describe-data-migrations`
- boto3: `describe_data_migrations` (client `dms`)
- IAM actions: `dms:DescribeDataMigrations`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DataMigrations`, pageSize `MaxRecords`

Request (`DescribeDataMigrationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the data migrations. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no | length 0..1024 | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `WithoutSettings` | boolean | no |  | An option to set to avoid returning information about settings. Use this to reduce overhead when setting information is too large. To use this option, choose `true`; otherwise, choose `false` (the default). |
| `WithoutStatistics` | boolean | no |  | An option to set to avoid returning information about statistics. Use this to reduce overhead when statistics information is too large. To use this option, choose `true`; otherwise, choose `false` (the default). |

Response (`DescribeDataMigrationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataMigrations` | list<[DataMigration](shapes-2.md#datamigration)> |  | Returns information about the data migrations used in the project. |
| `Marker` | string | length 0..1024 | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Errors: [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeDataProviders`

- Returns a paginated list of data providers for your account in the current region.<br>Required permissions: `dms:ListDataProviders`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeDataProviders`
- CLI: `aws dms describe-data-providers`
- boto3: `describe_data_providers` (client `dms`)
- IAM actions: `dms:ListDataProviders`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeDataProvidersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the data providers.<br>The following filter names are supported:<br>- `data-provider-identifier` – The data provider name or ARN. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |
| `Marker` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |

Response (`DescribeDataProvidersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `DataProviders` | list<[DataProvider](shapes-2.md#dataprovider)> |  | A description of data providers. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeDataProviders`, lines 6717-6750 of the model file, verbatim): Describe data providers with a filter

```json
          {
            "title": "Describe data providers with a filter",
            "documentation": "The following example retrieves the details of a data provider identified by its ARN.",
            "input": {
              "Filters": [
                {
                  "Name": "data-provider-identifier",
                  "Values": [
                    "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  ]
                }
              ]
            },
            "output": {
              "DataProviders": [
                {
                  "DataProviderName": "example-data-provider",
                  "DataProviderArn": "arn:aws:dms:us-east-1:111122223333:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "DataProviderCreationTime": "2026-01-09T12:30:00.000000Z",
                  "Description": "Example data provider for documentation",
                  "Engine": "sqlserver",
                  "Settings": {
                    "MicrosoftSqlServerSettings": {
                      "ServerName": "example-source-server.us-east-1.rds.amazonaws.com",
                      "Port": 1433,
                      "DatabaseName": "ExampleDatabase",
                      "SslMode": "verify-full",
                      "CertificateArn": "arn:aws:dms:us-east-1:111122223333:cert:EXAMPLEABCDEFGHIJKLMNOPQRS"
                    }
                  }
                }
              ]
            }
          }
```

### `DescribeEndpointSettings`

- Returns information about the possible endpoint settings available when you create an endpoint for a specific database engine.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeEndpointSettings`
- CLI: `aws dms describe-endpoint-settings`
- boto3: `describe_endpoint_settings` (client `dms`)
- IAM actions: `dms:DescribeEndpointSettings`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeEndpointSettingsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineName` | string | yes |  | The database engine used for your source or target endpoint. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEndpointSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `EndpointSettings` | list<[EndpointSetting](shapes-1.md#endpointsetting)> |  | Descriptions of the endpoint settings available for your source or target database engine. |

### `DescribeEndpointTypes`

- Returns information about the type of endpoints available.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeEndpointTypes`
- CLI: `aws dms describe-endpoint-types`
- boto3: `describe_endpoint_types` (client `dms`)
- IAM actions: `dms:DescribeEndpointTypes`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeEndpointTypesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the endpoint types.<br>Valid filter names: engine-name \| endpoint-type |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEndpointTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `SupportedEndpointTypes` | list<[SupportedEndpointType](shapes-2.md#supportedendpointtype)> |  | The types of endpoints that are supported. |

Example from the model (`smithy.api#examples` of `DescribeEndpointTypes`, lines 6880-6900 of the model file, verbatim): Describe endpoint types

```json
          {
            "title": "Describe endpoint types",
            "documentation": "Returns information about the type of endpoints available.",
            "input": {
              "Filters": [
                {
                  "Name": "string",
                  "Values": [
                    "string",
                    "string"
                  ]
                }
              ],
              "MaxRecords": 123,
              "Marker": ""
            },
            "output": {
              "Marker": "",
              "SupportedEndpointTypes": []
            }
          }
```

### `DescribeEndpoints`

- Returns information about the endpoints for your account in the current region.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeEndpoints`
- CLI: `aws dms describe-endpoints`
- boto3: `describe_endpoints` (client `dms`)
- IAM actions: `dms:DescribeEndpoints`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeEndpointsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the endpoints.<br>Valid filter names: endpoint-arn \| endpoint-type \| endpoint-id \| engine-name |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Endpoints` | list<[Endpoint](shapes-2.md#endpoint)> |  | Endpoint description. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeEndpoints`, lines 6973-6993 of the model file, verbatim): Describe endpoints

```json
          {
            "title": "Describe endpoints",
            "documentation": "Returns information about the endpoints for your account in the current region.",
            "input": {
              "Filters": [
                {
                  "Name": "string",
                  "Values": [
                    "string",
                    "string"
                  ]
                }
              ],
              "MaxRecords": 123,
              "Marker": ""
            },
            "output": {
              "Marker": "",
              "Endpoints": []
            }
          }
```

### `DescribeEngineVersions`

- Returns information about the replication instance versions used in the project.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeEngineVersions`
- CLI: `aws dms describe-engine-versions`
- boto3: `describe_engine_versions` (client `dms`)
- IAM actions: `dms:DescribeEngineVersions`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeEngineVersionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEngineVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EngineVersions` | list<[EngineVersion](shapes-1.md#engineversion)> |  | Returned `EngineVersion` objects that describe the replication instance engine versions used in the project. |
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

### `DescribeEventCategories`

- Lists categories for all event source types, or, if specified, for a specified source type. You can see a list of the event categories and source types in [Working with Events and Notifications](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Events.html) in the Database Migration Service User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeEventCategories`
- CLI: `aws dms describe-event-categories`
- boto3: `describe_event_categories` (client `dms`)
- IAM actions: `dms:DescribeEventCategories`

Request (`DescribeEventCategoriesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no |  | The type of DMS resource that generates events.<br>Valid values: replication-instance \| replication-task |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to the event categories. |

Response (`DescribeEventCategoriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventCategoryGroupList` | list<[EventCategoryGroup](shapes-1.md#eventcategorygroup)> |  | A list of event categories. |

### `DescribeEventSubscriptions`

- Lists all the event subscriptions for a customer account. The description of a subscription includes `SubscriptionName`, `SNSTopicARN`, `CustomerID`, `SourceType`, `SourceID`, `CreationTime`, and `Status`.<br>If you specify `SubscriptionName`, this action lists the description for that subscription.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeEventSubscriptions`
- CLI: `aws dms describe-event-subscriptions`
- boto3: `describe_event_subscriptions` (client `dms`)
- IAM actions: `dms:DescribeEventSubscriptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeEventSubscriptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | no |  | The name of the DMS event subscription to be described. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to event subscriptions.<br>Valid filter names: `event-subscription-arn` \| `event-subscription-id` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEventSubscriptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `EventSubscriptionsList` | list<[EventSubscription](shapes-1.md#eventsubscription)> |  | A list of event subscriptions. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeEvents`

- Lists events for a given source identifier and source type. You can also specify a start and end time. For more information on DMS events, see [Working with Events and Notifications](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Events.html) in the Database Migration Service User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeEvents`
- CLI: `aws dms describe-events`
- boto3: `describe_events` (client `dms`)
- IAM actions: `dms:DescribeEvents`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeEventsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no |  | The identifier of an event source. |
| `SourceType` | [SourceType](shapes-2.md#sourcetype) | no |  | The type of DMS resource that generates events.<br>Valid values: replication-instance \| replication-task |
| `StartTime` | timestamp | no |  | The start time for the events to be listed. |
| `EndTime` | timestamp | no |  | The end time for the events to be listed. |
| `Duration` | integer | no |  | The duration of the events to be listed. |
| `EventCategories` | list<string> | no |  | A list of event categories for the source type that you've chosen. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters applied to events. The only valid filter is `replication-instance-id`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: Minimum 20, maximum 100. |
| `Marker` | string | no |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Events` | list<[Event](shapes-2.md#event)> |  | The events described. |

### `DescribeExtensionPackAssociations`

- Returns a paginated list of extension pack installation requests for a migration project, initiated by [StartExtensionPackAssociation](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartExtensionPackAssociation.html).<br>Required permissions: `dms:ListExtensionPacks`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeExtensionPackAssociations`
- CLI: `aws dms describe-extension-pack-associations`
- boto3: `describe_extension_pack_associations` (client `dms`)
- IAM actions: `dms:ListExtensionPacks`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeExtensionPackAssociationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the extension pack installation requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED`, `IN_PROGRESS`, `SUCCESS`, `FAILED`. |
| `Marker` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

Response (`DescribeExtensionPackAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `Requests` | list<[SchemaConversionRequest](shapes-2.md#schemaconversionrequest)> |  | A paginated list of extension pack installation requests.<br>Note:<br>DMS never populates the `ExportSqlDetails` field for this operation. |

Example from the model (`smithy.api#examples` of `DescribeExtensionPackAssociations`, lines 7390-7434 of the model file, verbatim): Retrieve the status of extension pack associations

```json
          {
            "title": "Retrieve the status of extension pack associations",
            "documentation": "The following example retrieves the status of operations that apply an extension pack to the target database, identified by their request IDs.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "Filters": [
                {
                  "Name": "request-id",
                  "Values": [
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
                  ]
                }
              ]
            },
            "output": {
              "Requests": [
                {
                  "Status": "SUCCESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
                },
                {
                  "Status": "IN_PROGRESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Progress": {
                    "ProgressPercent": 50.0,
                    "ProgressStep": "IN_PROGRESS"
                  }
                },
                {
                  "Status": "FAILED",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Error": {
                    "defaultErrorDetails": {
                      "Message": "The database user in your target secret does not have sufficient privileges. Grant the required privileges and try again."
                    }
                  }
                }
              ]
            }
          }
```

### `DescribeFleetAdvisorCollectors`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Returns a list of the Fleet Advisor collectors in your account.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeFleetAdvisorCollectors`
- CLI: `aws dms describe-fleet-advisor-collectors`
- boto3: `describe_fleet_advisor_collectors` (client `dms`)
- IAM actions: `dms:DescribeFleetAdvisorCollectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeFleetAdvisorCollectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | If you specify any of the following filters, the output includes information for only those collectors that meet the filter criteria:<br>- `collector-referenced-id` – The ID of the collector agent, for example `d4610ac5-e323-4ad9-bc50-eaf7249dfe9d`.<br>- `collector-name` – The name of the collector agent.<br>An example is: `describe-fleet-advisor-collectors --filter Name="collector-referenced-id",Values="d4610ac5-e323-4ad9-bc50-eaf7249dfe9d"` |
| `MaxRecords` | integer | no |  | Sets the maximum number of records returned in the response. |
| `NextToken` | string | no |  | If `NextToken` is returned by a previous response, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeFleetAdvisorCollectorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Collectors` | list<[CollectorResponse](shapes-2.md#collectorresponse)> |  | Provides descriptions of the Fleet Advisor collectors, including the collectors' name and ID, and the latest inventory data. |
| `NextToken` | string |  | If `NextToken` is returned, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault)

### `DescribeFleetAdvisorDatabases`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Returns a list of Fleet Advisor databases in your account.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeFleetAdvisorDatabases`
- CLI: `aws dms describe-fleet-advisor-databases`
- boto3: `describe_fleet_advisor_databases` (client `dms`)
- IAM actions: `dms:DescribeFleetAdvisorDatabases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeFleetAdvisorDatabasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | If you specify any of the following filters, the output includes information for only those databases that meet the filter criteria:<br>- `database-id` – The ID of the database.<br>- `database-name` – The name of the database.<br>- `database-engine` – The name of the database engine.<br>- `server-ip-address` – The IP address of the database server.<br>- `database-ip-address` – The IP address of the database.<br>- `collector-name` – The name of the associated Fleet Advisor collector.<br>An example is: `describe-fleet-advisor-databases --filter Name="database-id",Values="45"` |
| `MaxRecords` | integer | no |  | Sets the maximum number of records returned in the response. |
| `NextToken` | string | no |  | If `NextToken` is returned by a previous response, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeFleetAdvisorDatabasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Databases` | list<[DatabaseResponse](shapes-2.md#databaseresponse)> |  | Provides descriptions of the Fleet Advisor collector databases, including the database's collector, ID, and name. |
| `NextToken` | string |  | If `NextToken` is returned, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault)

### `DescribeFleetAdvisorLsaAnalysis`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Provides descriptions of large-scale assessment (LSA) analyses produced by your Fleet Advisor collectors.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeFleetAdvisorLsaAnalysis`
- CLI: `aws dms describe-fleet-advisor-lsa-analysis`
- boto3: `describe_fleet_advisor_lsa_analysis` (client `dms`)
- IAM actions: `dms:DescribeFleetAdvisorLsaAnalysis`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeFleetAdvisorLsaAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRecords` | integer | no |  | Sets the maximum number of records returned in the response. |
| `NextToken` | string | no |  | If `NextToken` is returned by a previous response, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeFleetAdvisorLsaAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Analysis` | list<[FleetAdvisorLsaAnalysisResponse](shapes-1.md#fleetadvisorlsaanalysisresponse)> |  | A list of `FleetAdvisorLsaAnalysisResponse` objects. |
| `NextToken` | string |  | If `NextToken` is returned, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault)

### `DescribeFleetAdvisorSchemaObjectSummary`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Provides descriptions of the schemas discovered by your Fleet Advisor collectors.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeFleetAdvisorSchemaObjectSummary`
- CLI: `aws dms describe-fleet-advisor-schema-object-summary`
- boto3: `describe_fleet_advisor_schema_object_summary` (client `dms`)
- IAM actions: `dms:DescribeFleetAdvisorSchemaObjectSummary`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeFleetAdvisorSchemaObjectSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | If you specify any of the following filters, the output includes information for only those schema objects that meet the filter criteria:<br>- `schema-id` – The ID of the schema, for example `d4610ac5-e323-4ad9-bc50-eaf7249dfe9d`.<br>Example: `describe-fleet-advisor-schema-object-summary --filter Name="schema-id",Values="50"` |
| `MaxRecords` | integer | no |  | Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Sets the maximum number of records returned in the response. |
| `NextToken` | string | no |  | If `NextToken` is returned by a previous response, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeFleetAdvisorSchemaObjectSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FleetAdvisorSchemaObjects` | list<[FleetAdvisorSchemaObjectResponse](shapes-1.md#fleetadvisorschemaobjectresponse)> |  | A collection of `FleetAdvisorSchemaObjectResponse` objects. |
| `NextToken` | string |  | If `NextToken` is returned, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault)

### `DescribeFleetAdvisorSchemas`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Returns a list of schemas detected by Fleet Advisor Collectors in your account.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeFleetAdvisorSchemas`
- CLI: `aws dms describe-fleet-advisor-schemas`
- boto3: `describe_fleet_advisor_schemas` (client `dms`)
- IAM actions: `dms:DescribeFleetAdvisorSchemas`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeFleetAdvisorSchemasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | If you specify any of the following filters, the output includes information for only those schemas that meet the filter criteria:<br>- `complexity` – The schema's complexity, for example `Simple`.<br>- `database-id` – The ID of the schema's database.<br>- `database-ip-address` – The IP address of the schema's database.<br>- `database-name` – The name of the schema's database.<br>- `database-engine` – The name of the schema database's engine.<br>- `original-schema-name` – The name of the schema's database's main schema.<br>- `schema-id` – The ID of the schema, for example `15`.<br>- `schema-name` – The name of the schema.<br>- `server-ip-address` – The IP address of the schema database's server.<br>An example is: `describe-fleet-advisor-schemas --filter Name="schema-id",Values="50"` |
| `MaxRecords` | integer | no |  | Sets the maximum number of records returned in the response. |
| `NextToken` | string | no |  | If `NextToken` is returned by a previous response, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`DescribeFleetAdvisorSchemasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FleetAdvisorSchemas` | list<[SchemaResponse](shapes-2.md#schemaresponse)> |  | A collection of `SchemaResponse` objects. |
| `NextToken` | string |  | If `NextToken` is returned, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault)

### `DescribeInstanceProfiles`

- Returns a paginated list of instance profiles for your account in the current region.<br>Required permissions: `dms:ListInstanceProfiles`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeInstanceProfiles`
- CLI: `aws dms describe-instance-profiles`
- boto3: `describe_instance_profiles` (client `dms`)
- IAM actions: `dms:ListInstanceProfiles`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeInstanceProfilesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the instance profiles.<br>The following filter names are supported:<br>- `instance-profile-identifier` – The instance profile name or ARN. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |
| `Marker` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |

Response (`DescribeInstanceProfilesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `InstanceProfiles` | list<[InstanceProfile](shapes-1.md#instanceprofile)> |  | A description of instance profiles. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeInstanceProfiles`, lines 7880-7910 of the model file, verbatim): Describe instance profiles with a filter

```json
          {
            "title": "Describe instance profiles with a filter",
            "documentation": "The following example retrieves the details of an instance profile identified by its ARN.",
            "input": {
              "Filters": [
                {
                  "Name": "instance-profile-identifier",
                  "Values": [
                    "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS"
                  ]
                }
              ]
            },
            "output": {
              "InstanceProfiles": [
                {
                  "InstanceProfileArn": "arn:aws:dms:us-east-1:111122223333:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "KmsKeyArn": "arn:aws:kms:us-east-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "PubliclyAccessible": false,
                  "NetworkType": "IPV4",
                  "InstanceProfileName": "example-instance-profile",
                  "Description": "Example instance profile for documentation",
                  "InstanceProfileCreationTime": "2026-01-09T12:30:00.000000Z",
                  "SubnetGroupIdentifier": "example-replication-subnet-group",
                  "VpcSecurityGroups": [
                    "sg-0123456789abcdef0"
                  ]
                }
              ]
            }
          }
```

### `DescribeMetadataModel`

- Gets detailed information about the specified metadata model, including its definition and corresponding converted objects in the target database if applicable.<br>Required permissions: `dms:DescribeMetadataModel`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeMetadataModel`
- CLI: `aws dms describe-metadata-model`
- boto3: `describe_metadata_model` (client `dms`)
- IAM actions: `dms:DescribeMetadataModel`

Request (`DescribeMetadataModelMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectionRules` | string | yes |  | A JSON string that identifies the metadata model to retrieve. For the selection rule format and examples, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- Accepts source or target selection rules depending on the `Origin` parameter. The `server-name` in the object locator must match the corresponding data provider.<br>- Supports only `explicit` rule actions.<br>- Exactly one rule is allowed. |
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `Origin` | [OriginTypeValue](shapes-1.md#origintypevalue) | yes |  | Specifies whether to retrieve metadata from the source or target tree. Valid values: SOURCE \| TARGET |

Response (`DescribeMetadataModelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetadataModelName` | string |  | The name of the metadata model. |
| `MetadataModelType` | string |  | The type of the metadata model. |
| `TargetMetadataModels` | list<[MetadataModelReference](shapes-1.md#metadatamodelreference)> |  | A list of counterpart metadata models in the target. This field is populated only when Origin is SOURCE and after the object has been converted by DMS Schema Conversion. |
| `Definition` | string |  | The SQL text of the metadata model. This field might not be populated for some metadata models. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeMetadataModel`, lines 7984-8003 of the model file, verbatim): Retrieve a source table metadata model

```json
          {
            "title": "Retrieve a source table metadata model",
            "documentation": "The following example retrieves detailed information about the ExampleTable table in the ExampleSchema schema from the source metadata tree, including its SQL definition and references to the corresponding converted metadata models in the target database.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"1\", \"rule-name\": \"1\", \"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\", \"table-name\": \"ExampleTable\"}, \"rule-action\": \"explicit\"}]}",
              "Origin": "SOURCE"
            },
            "output": {
              "MetadataModelName": "ExampleTable",
              "MetadataModelType": "table",
              "TargetMetadataModels": [
                {
                  "MetadataModelName": "exampletable",
                  "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"1\", \"rule-name\": \"1\", \"object-locator\": {\"server-name\": \"example-target-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"exampleschema\", \"table-name\": \"exampletable\"}, \"rule-action\": \"explicit\"}]}"
                }
              ],
              "Definition": "CREATE TABLE ExampleTable (ExampleColumn INTEGER NOT NULL);"
            }
          }
```

### `DescribeMetadataModelAssessments`

- Returns a paginated list of metadata model assessment requests for a migration project, initiated by [StartMetadataModelAssessment](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelAssessment.html).<br>Required permissions: `dms:ListMetadataModelAssessments`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeMetadataModelAssessments`
- CLI: `aws dms describe-metadata-model-assessments`
- boto3: `describe_metadata_model_assessments` (client `dms`)
- IAM actions: `dms:ListMetadataModelAssessments`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeMetadataModelAssessmentsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the metadata model assessment requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED`, `IN_PROGRESS`, `SUCCESS`, `FAILED`. |
| `Marker` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

Response (`DescribeMetadataModelAssessmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `Requests` | list<[SchemaConversionRequest](shapes-2.md#schemaconversionrequest)> |  | A paginated list of metadata model assessment requests.<br>Note:<br>DMS never populates the `ExportSqlDetails` field for this operation. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeMetadataModelAssessments`, lines 8023-8073 of the model file, verbatim): Retrieve the status of metadata model assessments

```json
          {
            "title": "Retrieve the status of metadata model assessments",
            "documentation": "The following example retrieves the status of metadata model assessment operations identified by their request IDs.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "Filters": [
                {
                  "Name": "request-id",
                  "Values": [
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
                  ]
                }
              ]
            },
            "output": {
              "Requests": [
                {
                  "Status": "SUCCESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
                },
                {
                  "Status": "IN_PROGRESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Progress": {
                    "ProgressPercent": 50.0,
                    "TotalObjects": 100,
                    "ProgressStep": "ANALYZING",
                    "ProcessedObject": {
                      "Name": "ExampleTable",
                      "Type": "table",
                      "EndpointType": "SOURCE"
                    }
                  }
                },
                {
                  "Status": "FAILED",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Error": {
                    "defaultErrorDetails": {
                      "Message": "No objects were found according to the specified selection rules. Please review your selection rules and try again."
                    }
                  }
                }
              ]
            }
          }
```

### `DescribeMetadataModelChildren`

- Gets a list of child metadata models for the specified metadata model in the database hierarchy.<br>Required permissions: `dms:DescribeMetadataModelChildren`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeMetadataModelChildren`
- CLI: `aws dms describe-metadata-model-children`
- boto3: `describe_metadata_model_children` (client `dms`)
- IAM actions: `dms:DescribeMetadataModelChildren`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `MetadataModelChildren`, pageSize `MaxRecords`

Request (`DescribeMetadataModelChildrenMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectionRules` | string | yes |  | A JSON string that identifies the metadata model whose children to retrieve. For the selection rule format and examples, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- Accepts source or target selection rules depending on the `Origin` parameter. The `server-name` in the object locator must match the corresponding data provider.<br>- Supports only `explicit` rule actions.<br>- Exactly one rule is allowed. |
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `Origin` | [OriginTypeValue](shapes-1.md#origintypevalue) | yes |  | Specifies whether to retrieve metadata from the source or target tree. Valid values: SOURCE \| TARGET |
| `Marker` | string | no |  | Specifies the unique pagination token that indicates where the next page should start. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords. |
| `MaxRecords` | integer | no |  | The maximum number of metadata model children to include in the response. If more items exist than the specified MaxRecords value, a marker is included in the response so that the remaining results can be retrieved. |

Response (`DescribeMetadataModelChildrenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of metadata model children. If a marker is returned, there are more metadata model children available. |
| `MetadataModelChildren` | list<[MetadataModelReference](shapes-1.md#metadatamodelreference)> |  | A list of child metadata models. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeMetadataModelChildren`, lines 8182-8210 of the model file, verbatim): Retrieve children of a schema

```json
          {
            "title": "Retrieve children of a schema",
            "documentation": "The following example retrieves the child metadata models of the ExampleSchema schema from the source metadata tree.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"1\", \"rule-name\": \"1\", \"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\"}, \"rule-action\": \"explicit\"}]}",
              "Origin": "SOURCE"
            },
            "output": {
              "MetadataModelChildren": [
                {
                  "MetadataModelName": "Tables",
                  "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"1\", \"rule-name\": \"1\", \"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\", \"category-name\": \"Tables\"}, \"rule-action\": \"explicit\"}]}"
                },
                {
                  "MetadataModelName": "Views",
                  "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"2\", \"rule-name\": \"2\", \"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\", \"category-name\": \"Views\"}, \"rule-action\": \"explicit\"}]}"
                },
                {
                  "MetadataModelName": "Functions",
                  "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"3\", \"rule-name\": \"3\", \"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\", \"category-name\": \"Functions\"}, \"rule-action\": \"explicit\"}]}"
                },
                {
                  "MetadataModelName": "Sequences",
                  "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"4\", \"rule-name\": \"4\", \"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\", \"category-name\": \"Sequences\"}, \"rule-action\": \"explicit\"}]}"
                }
              ]
            }
          }
```

### `DescribeMetadataModelConversions`

- Returns a paginated list of metadata model conversion requests for a migration project, initiated by [StartMetadataModelConversion](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelConversion.html).<br>To cancel a queued or in-progress request, call [CancelMetadataModelConversion](https://docs.aws.amazon.com/dms/latest/APIReference/API_CancelMetadataModelConversion.html).<br>Required permissions: `dms:ListMetadataModelConversions`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeMetadataModelConversions`
- CLI: `aws dms describe-metadata-model-conversions`
- boto3: `describe_metadata_model_conversions` (client `dms`)
- IAM actions: `dms:ListMetadataModelConversions`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeMetadataModelConversionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the metadata model conversion requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED`, `IN_PROGRESS`, `SUCCESS`, `FAILED`, `CANCELING`, `CANCELED`. |
| `Marker` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

Response (`DescribeMetadataModelConversionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `Requests` | list<[SchemaConversionRequest](shapes-2.md#schemaconversionrequest)> |  | A paginated list of metadata model conversion requests.<br>Note:<br>DMS never populates the `ExportSqlDetails` field for this operation. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeMetadataModelConversions`, lines 8297-8347 of the model file, verbatim): Retrieve the status of metadata model conversions

```json
          {
            "title": "Retrieve the status of metadata model conversions",
            "documentation": "The following example retrieves the status of metadata model conversion operations identified by their request IDs.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "Filters": [
                {
                  "Name": "request-id",
                  "Values": [
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
                  ]
                }
              ]
            },
            "output": {
              "Requests": [
                {
                  "Status": "SUCCESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
                },
                {
                  "Status": "IN_PROGRESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Progress": {
                    "ProgressPercent": 50.0,
                    "TotalObjects": 100,
                    "ProgressStep": "CONVERTING",
                    "ProcessedObject": {
                      "Name": "ExampleTable",
                      "Type": "table",
                      "EndpointType": "SOURCE"
                    }
                  }
                },
                {
                  "Status": "FAILED",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Error": {
                    "defaultErrorDetails": {
                      "Message": "No objects were found according to the specified selection rules. Please review your selection rules and try again."
                    }
                  }
                }
              ]
            }
          }
```

### `DescribeMetadataModelCreations`

- Returns a paginated list of metadata model creation requests for a migration project, initiated by [StartMetadataModelCreation](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelCreation.html).<br>To cancel a queued or in-progress request, call [CancelMetadataModelCreation](https://docs.aws.amazon.com/dms/latest/APIReference/API_CancelMetadataModelCreation.html).<br>Required permissions: `dms:DescribeMetadataModelCreations`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeMetadataModelCreations`
- CLI: `aws dms describe-metadata-model-creations`
- boto3: `describe_metadata_model_creations` (client `dms`)
- IAM actions: `dms:DescribeMetadataModelCreations`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Requests`, pageSize `MaxRecords`

Request (`DescribeMetadataModelCreationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the metadata model creation requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED`, `IN_PROGRESS`, `SUCCESS`, `FAILED`, `CANCELING`, `CANCELED`. |
| `Marker` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |

Response (`DescribeMetadataModelCreationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `Requests` | list<[SchemaConversionRequest](shapes-2.md#schemaconversionrequest)> |  | A paginated list of metadata model creation requests.<br>Note:<br>DMS never populates the `ExportSqlDetails` field for this operation. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeMetadataModelCreations`, lines 8482-8522 of the model file, verbatim): Retrieve the status of metadata model creations

```json
          {
            "title": "Retrieve the status of metadata model creations",
            "documentation": "The following example retrieves the status of metadata model creation operations identified by their request IDs.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "Filters": [
                {
                  "Name": "request-id",
                  "Values": [
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
                  ]
                }
              ]
            },
            "output": {
              "Requests": [
                {
                  "Status": "SUCCESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
                },
                {
                  "Status": "IN_PROGRESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
                },
                {
                  "Status": "FAILED",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Error": {
                    "defaultErrorDetails": {
                      "Message": "No objects were found according to the specified selection rules. Please review your selection rules and try again."
                    }
                  }
                }
              ]
            }
          }
```

### `DescribeMetadataModelExportsAsScript`

- Returns a paginated list of metadata model export requests for a migration project, initiated by [StartMetadataModelExportAsScript](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelExportAsScript.html).<br>Required permissions: `dms:ListMetadataModelExports`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeMetadataModelExportsAsScript`
- CLI: `aws dms describe-metadata-model-exports-as-script`
- boto3: `describe_metadata_model_exports_as_script` (client `dms`)
- IAM actions: `dms:ListMetadataModelExports`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeMetadataModelExportsAsScriptMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the metadata model export requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED`, `IN_PROGRESS`, `SUCCESS`, `FAILED`. |
| `Marker` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

Response (`DescribeMetadataModelExportsAsScriptResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `Requests` | list<[SchemaConversionRequest](shapes-2.md#schemaconversionrequest)> |  | A paginated list of metadata model export requests. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeMetadataModelExportsAsScript`, lines 8655-8707 of the model file, verbatim): Retrieve the status of metadata model exports as script

```json
          {
            "title": "Retrieve the status of metadata model exports as script",
            "documentation": "The following example retrieves the status of operations that export metadata models as data definition language (DDL) scripts, identified by their request IDs.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "Filters": [
                {
                  "Name": "request-id",
                  "Values": [
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
                  ]
                }
              ]
            },
            "output": {
              "Requests": [
                {
                  "Status": "SUCCESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "ExportSqlDetails": {
                    "S3ObjectKey": "s3://amzn-s3-demo-bucket/example-migration-project/ExampleScript.zip",
                    "ObjectURL": "https://amzn-s3-demo-bucket.s3.us-east-1.amazonaws.com/example-migration-project/ExampleScript.zip"
                  }
                },
                {
                  "Status": "IN_PROGRESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Progress": {
                    "ProgressPercent": 50.0,
                    "TotalObjects": 100,
                    "ProgressStep": "IN_PROGRESS",
                    "ProcessedObject": {
                      "EndpointType": "TARGET"
                    }
                  }
                },
                {
                  "Status": "FAILED",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Error": {
                    "defaultErrorDetails": {
                      "Message": "No objects were found according to the specified selection rules. Please review your selection rules and try again."
                    }
                  }
                }
              ]
            }
          }
```

### `DescribeMetadataModelExportsToTarget`

- Returns a paginated list of metadata model export requests for a migration project, initiated by [StartMetadataModelExportToTarget](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelExportToTarget.html).<br>Required permissions: `dms:ListMetadataModelExports`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeMetadataModelExportsToTarget`
- CLI: `aws dms describe-metadata-model-exports-to-target`
- boto3: `describe_metadata_model_exports_to_target` (client `dms`)
- IAM actions: `dms:ListMetadataModelExports`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeMetadataModelExportsToTargetMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the metadata model export requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED`, `IN_PROGRESS`, `SUCCESS`, `FAILED`. |
| `Marker` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

Response (`DescribeMetadataModelExportsToTargetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `Requests` | list<[SchemaConversionRequest](shapes-2.md#schemaconversionrequest)> |  | A paginated list of metadata model export requests.<br>Note:<br>DMS never populates the `ExportSqlDetails` field for this operation. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeMetadataModelExportsToTarget`, lines 8813-8861 of the model file, verbatim): Retrieve the status of metadata model exports to target

```json
          {
            "title": "Retrieve the status of metadata model exports to target",
            "documentation": "The following example retrieves the status of operations that export converted metadata models to the target database, identified by their request IDs.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "Filters": [
                {
                  "Name": "request-id",
                  "Values": [
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
                  ]
                }
              ]
            },
            "output": {
              "Requests": [
                {
                  "Status": "SUCCESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
                },
                {
                  "Status": "IN_PROGRESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Progress": {
                    "ProgressPercent": 50.0,
                    "TotalObjects": 100,
                    "ProgressStep": "APPLYING",
                    "ProcessedObject": {
                      "EndpointType": "TARGET"
                    }
                  }
                },
                {
                  "Status": "FAILED",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Error": {
                    "defaultErrorDetails": {
                      "Message": "No objects were found according to the specified selection rules. Please review your selection rules and try again."
                    }
                  }
                }
              ]
            }
          }
```

### `DescribeMetadataModelImports`

- Returns a paginated list of metadata model import requests for a migration project, initiated by [StartMetadataModelImport](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelImport.html).<br>Required permissions: `dms:DescribeMetadataModelImports`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.DescribeMetadataModelImports`
- CLI: `aws dms describe-metadata-model-imports`
- boto3: `describe_metadata_model_imports` (client `dms`)
- IAM actions: `dms:DescribeMetadataModelImports`
- Paginated: inputToken `Marker`, outputToken `Marker`, pageSize `MaxRecords`

Request (`DescribeMetadataModelImportsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the metadata model import requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED`, `IN_PROGRESS`, `SUCCESS`, `FAILED`. |
| `Marker` | string | no |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

Response (`DescribeMetadataModelImportsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `Requests` | list<[SchemaConversionRequest](shapes-2.md#schemaconversionrequest)> |  | A paginated list of metadata model import requests.<br>Note:<br>DMS never populates the `ExportSqlDetails` field for this operation. |

Errors: [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeMetadataModelImports`, lines 8967-9015 of the model file, verbatim): Retrieve the status of metadata model imports

```json
          {
            "title": "Retrieve the status of metadata model imports",
            "documentation": "The following example retrieves the status of metadata import operations identified by their request IDs.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "Filters": [
                {
                  "Name": "request-id",
                  "Values": [
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                    "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
                  ]
                }
              ]
            },
            "output": {
              "Requests": [
                {
                  "Status": "SUCCESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
                },
                {
                  "Status": "IN_PROGRESS",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Progress": {
                    "ProgressPercent": 50.0,
                    "TotalObjects": 100,
                    "ProgressStep": "IN_PROGRESS",
                    "ProcessedObject": {
                      "EndpointType": "SOURCE"
                    }
                  }
                },
                {
                  "Status": "FAILED",
                  "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                  "MigrationProjectArn": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
                  "Error": {
                    "defaultErrorDetails": {
                      "Message": "No objects were found according to the specified selection rules. Please review your selection rules and try again."
                    }
                  }
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- End of support: the model description of the operation `DescribeFleetAdvisorCollectors` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- End of support: the model description of the operation `DescribeFleetAdvisorDatabases` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- End of support: the model description of the operation `DescribeFleetAdvisorLsaAnalysis` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- End of support: the model description of the operation `DescribeFleetAdvisorSchemaObjectSummary` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- End of support: the model description of the operation `DescribeFleetAdvisorSchemas` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dms/2016-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
