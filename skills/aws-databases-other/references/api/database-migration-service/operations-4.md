---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json
---

# AWS Database Migration Service operations (database-migration-service) (part 4/4)

## Signature / Usage

Operations of `database-migration-service` (sdkId `Database Migration Service`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `RebootReplicationInstance`

- Reboots a replication instance. Rebooting results in a momentary outage, until the replication instance becomes available again.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.RebootReplicationInstance`
- CLI: `aws dms reboot-replication-instance`
- boto3: `reboot_replication_instance` (client `dms`)
- IAM actions: `dms:RebootReplicationInstance`

Request (`RebootReplicationInstanceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication instance. |
| `ForceFailover` | boolean | no |  | If this parameter is `true`, the reboot is conducted through a Multi-AZ failover. If the instance isn't configured for Multi-AZ, then you can't specify `true`. ( `--force-planned-failover` and `--force-failover` can't both be set to `true`.) |
| `ForcePlannedFailover` | boolean | no |  | If this parameter is `true`, the reboot is conducted through a planned Multi-AZ failover where resources are released and cleaned up prior to conducting the failover. If the instance isn''t configured for Multi-AZ, then you can't specify `true`. ( `--force-planned-failover` and `--force-failover` can't both be set to `true`.) |

Response (`RebootReplicationInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationInstance` | [ReplicationInstance](shapes-2.md#replicationinstance) |  | The replication instance that is being rebooted. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `RefreshSchemas`

- Populates the schema for the specified endpoint. This is an asynchronous operation and can take several minutes. You can check the status of this operation by calling the DescribeRefreshSchemasStatus operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.RefreshSchemas`
- CLI: `aws dms refresh-schemas`
- boto3: `refresh_schemas` (client `dms`)
- IAM actions: `dms:RefreshSchemas`

Request (`RefreshSchemasMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes |  | The Amazon Resource Name (ARN) string that uniquely identifies the endpoint. |
| `ReplicationInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication instance. |

Response (`RefreshSchemasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RefreshSchemasStatus` | [RefreshSchemasStatus](shapes-1.md#refreshschemasstatus) |  | The status of the refreshed schema. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

Example from the model (`smithy.api#examples` of `RefreshSchemas`, lines 17335-17345 of the model file, verbatim): Refresh schema

```json
          {
            "title": "Refresh schema",
            "documentation": "Populates the schema for the specified endpoint. This is an asynchronous operation and can take several minutes. You can check the status of this operation by calling the describe-refresh-schemas-status operation.",
            "input": {
              "EndpointArn": "",
              "ReplicationInstanceArn": ""
            },
            "output": {
              "RefreshSchemasStatus": {}
            }
          }
```

### `ReloadReplicationTables`

- Reloads the target database table with the source data for a given DMS Serverless replication configuration.<br>You can only use this operation with a task in the RUNNING state, otherwise the service will throw an `InvalidResourceStateFault` exception.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ReloadReplicationTables`
- CLI: `aws dms reload-replication-tables`
- boto3: `reload_replication_tables` (client `dms`)
- IAM actions: `dms:ReloadReplicationTables`

Request (`ReloadReplicationTablesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfigArn` | string | yes |  | The Amazon Resource Name of the replication config for which to reload tables. |
| `TablesToReload` | list<[TableToReload](shapes-2.md#tabletoreload)> | yes |  | The list of tables to reload. |
| `ReloadOption` | [ReloadOptionValue](shapes-1.md#reloadoptionvalue) | no |  | Options for reload. Specify `data-reload` to reload the data and re-validate it if validation is enabled. Specify `validate-only` to re-validate the table. This option applies only when validation is enabled for the replication. |

Response (`ReloadReplicationTablesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationConfigArn` | string |  | The Amazon Resource Name of the replication config for which to reload tables. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `ReloadTables`

- Reloads the target database table with the source data.<br>You can only use this operation with a task in the `RUNNING` state, otherwise the service will throw an `InvalidResourceStateFault` exception.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.ReloadTables`
- CLI: `aws dms reload-tables`
- boto3: `reload_tables` (client `dms`)
- IAM actions: `dms:ReloadTables`

Request (`ReloadTablesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication task. |
| `TablesToReload` | list<[TableToReload](shapes-2.md#tabletoreload)> | yes |  | The name and schema of the table to be reloaded. |
| `ReloadOption` | [ReloadOptionValue](shapes-1.md#reloadoptionvalue) | no |  | Options for reload. Specify `data-reload` to reload the data and re-validate it if validation is enabled. Specify `validate-only` to re-validate the table. This option applies only when validation is enabled for the task.<br>Valid values: data-reload, validate-only<br>Default value is data-reload. |

Response (`ReloadTablesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTaskArn` | string |  | The Amazon Resource Name (ARN) of the replication task. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `RemoveTagsFromResource`

- Removes metadata tags from an DMS resource, including replication instance, endpoint, subnet group, and migration task. For more information, see [`Tag`](https://docs.aws.amazon.com/dms/latest/APIReference/API_Tag.html) data type description.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.RemoveTagsFromResource`
- CLI: `aws dms remove-tags-from-resource`
- boto3: `remove_tags_from_resource` (client `dms`)
- IAM actions: `dms:RemoveTagsFromResource`

Request (`RemoveTagsFromResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | An DMS resource from which you want to remove tag(s). The value for this parameter is an Amazon Resource Name (ARN). |
| `TagKeys` | list<string> | yes |  | The tag key (name) of the tag to be removed. |

Response (`RemoveTagsFromResourceResponse`):

(no members)

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `RemoveTagsFromResource`, lines 17627-17635 of the model file, verbatim): Remove tags from resource

```json
          {
            "title": "Remove tags from resource",
            "documentation": "Removes metadata tags from an AWS DMS resource.",
            "input": {
              "ResourceArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ASXWXJZLNWNT5HTWCGV2BUJQ7E",
              "TagKeys": []
            },
            "output": {}
          }
```

### `RunFleetAdvisorLsaAnalysis`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Runs large-scale assessment (LSA) analysis on every Fleet Advisor collector in your account.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.RunFleetAdvisorLsaAnalysis`
- CLI: `aws dms run-fleet-advisor-lsa-analysis`
- boto3: `run_fleet_advisor_lsa_analysis` (client `dms`)
- IAM actions: `dms:RunFleetAdvisorLsaAnalysis`

Request: none

Response (`RunFleetAdvisorLsaAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LsaAnalysisId` | string |  | The ID of the LSA analysis run. |
| `Status` | string |  | The status of the LSA analysis, for example `COMPLETED`. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `StartDataMigration`

- Starts the specified data migration.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartDataMigration`
- CLI: `aws dms start-data-migration`
- boto3: `start_data_migration` (client `dms`)
- IAM actions: `dms:StartDataMigration`

Request (`StartDataMigrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataMigrationIdentifier` | string | yes |  | The identifier (name or ARN) of the data migration to start. |
| `StartType` | [StartReplicationMigrationTypeValue](shapes-2.md#startreplicationmigrationtypevalue) | yes |  | Specifies the start type for the data migration. Valid values include `start-replication`, `reload-target`, and `resume-processing`. |

Response (`StartDataMigrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataMigration` | [DataMigration](shapes-2.md#datamigration) |  | The data migration that DMS started. |

Errors: [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidOperationFault`](shapes-1.md#invalidoperationfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

### `StartExtensionPackAssociation`

- Queues the installation of the extension pack on your target database. If other requests created by `Start*` operations are already in the migration project's queue, the installation begins after they complete.<br>This operation requires a non-virtual target data provider.<br>If the extension pack already exists, the operation reinstalls it. To ensure compatibility, reconvert your database objects if the version has changed since your last conversion. For more information, see [Using extension packs in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/extension-pack.html).<br>To check the status of the request, call [DescribeExtensionPackAssociations](https://docs.aws.amazon.com/dms/latest/APIReference/API_DescribeExtensionPackAssociations.html) using the returned `RequestIdentifier` as a filter.<br>Required permissions: `dms:AssociateExtensionPack`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartExtensionPackAssociation`
- CLI: `aws dms start-extension-pack-association`
- boto3: `start_extension_pack_association` (client `dms`)
- IAM actions: `dms:AssociateExtensionPack`

Request (`StartExtensionPackAssociationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |

Response (`StartExtensionPackAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestIdentifier` | string |  | The identifier for the installation request. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `StartExtensionPackAssociation`, lines 19679-19688 of the model file, verbatim): Install the extension pack on the target database

```json
          {
            "title": "Install the extension pack on the target database",
            "documentation": "The following example queues the installation of the extension pack on the target database.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS"
            },
            "output": {
              "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `StartMetadataModelAssessment`

- Queues an assessment of the selected source metadata models (database objects such as tables, views, and procedures) to evaluate conversion complexity to the target database format. If other requests created by `Start*` operations are already in the migration project's queue, the assessment begins after they complete.<br>The assessment request loads metadata models that are not yet in the metadata tree, but does not reload metadata models that are already present. If your source database has changed since the metadata was loaded, refresh the affected metadata models with [StartMetadataModelImport](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelImport.html) before calling this operation.<br>To check the status of the assessment request, call [DescribeMetadataModelAssessments](https://docs.aws.amazon.com/dms/latest/APIReference/API_DescribeMetadataModelAssessments.html) using the returned `RequestIdentifier` as a filter.<br>To export the conversion assessment report after the request completes successfully, call [ExportMetadataModelAssessment](https://docs.aws.amazon.com/dms/latest/APIReference/API_ExportMetadataModelAssessment.html).<br>Required permissions: `dms:StartMetadataModelAssessment`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartMetadataModelAssessment`
- CLI: `aws dms start-metadata-model-assessment`
- boto3: `start_metadata_model_assessment` (client `dms`)
- IAM actions: `dms:StartMetadataModelAssessment`

Request (`StartMetadataModelAssessmentMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `SelectionRules` | string | yes |  | A JSON string that identifies the metadata models to assess. For the selection rule format and examples, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- Accepts only source selection rules, where `server-name` in the object locator matches the source data provider.<br>- Supports `explicit`, `include`, and `exclude` rule actions. |

Response (`StartMetadataModelAssessmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestIdentifier` | string |  | The identifier for the assessment request. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `StartMetadataModelAssessment`, lines 19758-19768 of the model file, verbatim): Assess all objects in a schema

```json
          {
            "title": "Assess all objects in a schema",
            "documentation": "The following example queues an assessment of the conversion complexity for all objects in the ExampleSchema schema.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\",\"rule-id\": \"1\",\"rule-name\": \"1\",\"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\"},\"rule-action\": \"explicit\"}]}"
            },
            "output": {
              "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `StartMetadataModelConversion`

- Queues a conversion of the selected source metadata models (database objects such as tables, views, and procedures) to the target database format. If other requests created by `Start*` operations are already in the migration project's queue, the conversion begins after they complete.<br>The conversion request loads metadata models that are not yet in the metadata tree, but does not reload metadata models that are already present. If your source database has changed since the metadata was loaded, refresh the affected metadata models with [StartMetadataModelImport](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelImport.html) before calling this operation.<br>Note:<br>If converted objects already exist in the target metadata tree, the conversion overwrites them, including any manual edits.<br>To check the status of the conversion request, call [DescribeMetadataModelConversions](https://docs.aws.amazon.com/dms/latest/APIReference/API_DescribeMetadataModelConversions.html) using the returned `RequestIdentifier` as a filter.<br>To cancel a queued or in-progress request, call [CancelMetadataModelConversion](https://docs.aws.amazon.com/dms/latest/APIReference/API_CancelMetadataModelConversion.html) with the returned `RequestIdentifier`.<br>After the conversion completes successfully:<br>- To export a post-conversion assessment report, call [ExportMetadataModelAssessment](https://docs.aws.amazon.com/dms/latest/APIReference/API_ExportMetadataModelAssessment.html).<br>- To retrieve converted code, use any of the following options:<br>- [DescribeMetadataModel](https://docs.aws.amazon.com/dms/latest/APIReference/API_DescribeMetadataModel.html) and [DescribeMetadataModelChildren](https://docs.aws.amazon.com/dms/latest/APIReference/API_DescribeMetadataModelChildren.html) – navigate the target metadata tree and retrieve converted definitions.<br>- [StartMetadataModelExportAsScript](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelExportAsScript.html) – export as data definition language (DDL) scripts to your Amazon S3 bucket.<br>- [StartMetadataModelExportToTarget](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelExportToTarget.html) – apply directly to your target database.<br>Required permissions: `dms:StartMetadataModelConversion`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartMetadataModelConversion`
- CLI: `aws dms start-metadata-model-conversion`
- boto3: `start_metadata_model_conversion` (client `dms`)
- IAM actions: `dms:StartMetadataModelConversion`

Request (`StartMetadataModelConversionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `SelectionRules` | string | yes |  | A JSON string that identifies the metadata models to convert. For the selection rule format and examples, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- Accepts only source selection rules, where `server-name` in the object locator matches the source data provider.<br>- Supports `explicit`, `include`, and `exclude` rule actions. |

Response (`StartMetadataModelConversionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestIdentifier` | string |  | The identifier for the conversion request. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `StartMetadataModelConversion`, lines 19845-19855 of the model file, verbatim): Convert all objects in a schema

```json
          {
            "title": "Convert all objects in a schema",
            "documentation": "The following example queues a conversion of all objects in the ExampleSchema schema to the target database format.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\",\"rule-id\": \"1\",\"rule-name\": \"1\",\"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\"},\"rule-action\": \"explicit\"}]}"
            },
            "output": {
              "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `StartMetadataModelCreation`

- Queues the creation of a metadata model in the source metadata tree. If other requests created by `Start*` operations are already in the migration project's queue, the creation begins after they complete.<br>Note:<br>This operation supports only Microsoft SQL Server to Aurora PostgreSQL and Microsoft SQL Server to Amazon RDS for PostgreSQL conversion paths.<br>To check the status of the creation request, call [DescribeMetadataModelCreations](https://docs.aws.amazon.com/dms/latest/APIReference/API_DescribeMetadataModelCreations.html) using the returned `RequestIdentifier` as a filter.<br>To cancel a queued or in-progress request, call [CancelMetadataModelCreation](https://docs.aws.amazon.com/dms/latest/APIReference/API_CancelMetadataModelCreation.html) with the returned `RequestIdentifier`.<br>Important:<br>Calling [StartMetadataModelImport](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelImport.html) with `Refresh` deletes metadata models created by this operation.<br>After the creation completes successfully:<br>- To evaluate conversion complexity, call [StartMetadataModelAssessment](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelAssessment.html).<br>- To convert to the target database format, call [StartMetadataModelConversion](https://docs.aws.amazon.com/dms/latest/APIReference/API_StartMetadataModelConversion.html).<br>Required permissions: `dms:StartMetadataModelCreation`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartMetadataModelCreation`
- CLI: `aws dms start-metadata-model-creation`
- boto3: `start_metadata_model_creation` (client `dms`)
- IAM actions: `dms:StartMetadataModelCreation`

Request (`StartMetadataModelCreationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `SelectionRules` | string | yes |  | A JSON string that identifies the source schema for the metadata model. For the selection rule format and examples, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- Accepts only source selection rules, where `server-name` in the object locator matches the source data provider.<br>- Supports only `explicit` rule actions.<br>- Exactly one rule is allowed. |
| `MetadataModelName` | string | yes |  | The name for the metadata model to use in subsequent operations. |
| `Properties` | [MetadataModelProperties](shapes-2.md#metadatamodelproperties) | yes |  | The properties of the metadata model. |

Response (`StartMetadataModelCreationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestIdentifier` | string |  | The identifier for the creation request. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

Example from the model (`smithy.api#examples` of `StartMetadataModelCreation`, lines 19920-19936 of the model file, verbatim): Create a metadata model for a SQL statement

```json
          {
            "title": "Create a metadata model for a SQL statement",
            "documentation": "The following example queues the creation of a metadata model for a SQL statement. The selection rule specifies the schema where the metadata model is placed, and MetadataModelName provides a unique identifier for use in subsequent operations.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\", \"rule-id\": \"1\", \"rule-name\": \"1\", \"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"database-name\": \"ExampleDatabase\", \"schema-name\": \"ExampleSchema\"}, \"rule-action\": \"explicit\"}]}",
              "MetadataModelName": "ExampleStatement",
              "Properties": {
                "StatementProperties": {
                  "Definition": "SELECT * FROM ExampleTable;"
                }
              }
            },
            "output": {
              "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `StartMetadataModelExportAsScript`

- Queues an export of metadata models (database objects such as tables, views, and procedures) as a data definition language (DDL) script. The script is stored as a ZIP archive in the Amazon S3 bucket associated with the migration project. If other requests created by `Start*` operations are already in the migration project's queue, the export begins after they complete.<br>When exporting from the target metadata tree, the export applies only to metadata models created by conversion. Metadata models imported from the database are skipped.<br>To check the status of the export request, call [DescribeMetadataModelExportsAsScript](https://docs.aws.amazon.com/dms/latest/APIReference/API_DescribeMetadataModelExportsAsScript.html) using the returned `RequestIdentifier` as a filter.<br>Required permissions: `dms:StartMetadataModelExportAsScripts`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartMetadataModelExportAsScript`
- CLI: `aws dms start-metadata-model-export-as-script`
- boto3: `start_metadata_model_export_as_script` (client `dms`)
- IAM actions: `dms:StartMetadataModelExportAsScripts`

Request (`StartMetadataModelExportAsScriptMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `SelectionRules` | string | yes |  | A JSON string that identifies the metadata models to export as a SQL script. For the selection rule format and examples, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- Accepts source or target selection rules depending on the `Origin` parameter. The `server-name` in the object locator must match the corresponding data provider.<br>- Supports `explicit`, `include`, and `exclude` rule actions. |
| `Origin` | [OriginTypeValue](shapes-1.md#origintypevalue) | yes |  | Specifies the metadata tree to export from. |
| `FileName` | string | no |  | The name for the exported file. When you omit this parameter, the service generates a name from the data provider engine name and an export timestamp. |

Response (`StartMetadataModelExportAsScriptResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestIdentifier` | string |  | The identifier for the export request. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `StartMetadataModelExportAsScript`, lines 20027-20039 of the model file, verbatim): Export converted metadata models as DDL scripts

```json
          {
            "title": "Export converted metadata models as DDL scripts",
            "documentation": "The following example queues an export of converted metadata models for all objects in the ExampleSchema schema as data definition language (DDL) scripts to the S3 bucket associated with the migration project.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\",\"rule-id\": \"1\",\"rule-name\": \"1\",\"object-locator\": {\"server-name\": \"example-target-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\"},\"rule-action\": \"explicit\"}]}",
              "Origin": "TARGET",
              "FileName": "ExampleScript"
            },
            "output": {
              "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `StartMetadataModelExportToTarget`

- Queues an export of the selected converted metadata models (database objects such as tables, views, and procedures) to your target database. If other requests created by `Start*` operations are already in the migration project's queue, the export begins after they complete.<br>This operation requires a non-virtual target data provider.<br>The export applies only metadata models created by conversion. Metadata models imported from the database are skipped.<br>Note:<br>If objects with the same name already exist on the target database, the export overwrites them.<br>The operation installs the extension pack on the target database. For more information, see [Using extension packs in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/extension-pack.html).<br>To check the status of the export request, call [DescribeMetadataModelExportsToTarget](https://docs.aws.amazon.com/dms/latest/APIReference/API_DescribeMetadataModelExportsToTarget.html) using the returned `RequestIdentifier` as a filter.<br>Required permissions: `dms:StartMetadataModelExportToTarget`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartMetadataModelExportToTarget`
- CLI: `aws dms start-metadata-model-export-to-target`
- boto3: `start_metadata_model_export_to_target` (client `dms`)
- IAM actions: `dms:StartMetadataModelExportToTarget`

Request (`StartMetadataModelExportToTargetMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `SelectionRules` | string | yes |  | A JSON string that identifies the metadata models to export to the target database. For the selection rule format and examples, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- Accepts only target selection rules, where `server-name` in the object locator matches the target data provider.<br>- Supports `explicit`, `include`, and `exclude` rule actions. |
| `OverwriteExtensionPack` | boolean | no |  | Specifies whether to overwrite the extension pack if one already exists on the target database. The default value is `true`. |

Response (`StartMetadataModelExportToTargetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestIdentifier` | string |  | The identifier for the export request. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `StartMetadataModelExportToTarget`, lines 20129-20140 of the model file, verbatim): Export converted metadata models to the target database

```json
          {
            "title": "Export converted metadata models to the target database",
            "documentation": "The following example queues an export of converted metadata models for all objects in the ExampleSchema schema to the target database.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\",\"rule-id\": \"1\",\"rule-name\": \"1\",\"object-locator\": {\"server-name\": \"example-target-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\"},\"rule-action\": \"explicit\"}]}",
              "OverwriteExtensionPack": true
            },
            "output": {
              "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `StartMetadataModelImport`

- Queues an import of metadata models (database objects such as tables, views, and procedures) from your data provider into the metadata tree. If other requests created by `Start*` operations are already in the migration project's queue, the import begins after they complete.<br>To check the status of the import request, call [DescribeMetadataModelImports](https://docs.aws.amazon.com/dms/latest/APIReference/API_DescribeMetadataModelImports.html) using the returned `RequestIdentifier` as a filter.<br>Required permissions: `dms:StartMetadataModelImport`. For more information, see [Actions, resources, and condition keys for Database Migration Service](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsdatabasemigrationservice.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartMetadataModelImport`
- CLI: `aws dms start-metadata-model-import`
- boto3: `start_metadata_model_import` (client `dms`)
- IAM actions: `dms:StartMetadataModelImport`

Request (`StartMetadataModelImportMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationProjectIdentifier` | string | yes | length 0..255 | The migration project name or Amazon Resource Name (ARN). |
| `SelectionRules` | string | yes |  | A JSON string that identifies the metadata models to import from the data provider. For the selection rule format and examples, see [Selection rules in DMS Schema Conversion](https://docs.aws.amazon.com/dms/latest/userguide/sc-selection-rules.html).<br>Usage:<br>- Accepts source or target selection rules depending on the `Origin` parameter. The `server-name` in the object locator must match the corresponding data provider.<br>- Supports `explicit`, `include`, and `exclude` rule actions. |
| `Origin` | [OriginTypeValue](shapes-1.md#origintypevalue) | yes |  | Specifies the metadata tree to import into.<br>Note:<br>You cannot import from a virtual target data provider. |
| `Refresh` | boolean | no | model default `false` | Specifies whether to refresh the selected metadata models from the data provider.<br>When `true`, the import reloads the selected metadata models with current definitions and removes their existing subtree.<br>When `false` (default), the import loads the full subtree that has not yet been loaded into the metadata tree. |

Response (`StartMetadataModelImportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestIdentifier` | string |  | The identifier for the import request. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `StartMetadataModelImport`, lines 20223-20235 of the model file, verbatim): Import metadata from the source database

```json
          {
            "title": "Import metadata from the source database",
            "documentation": "The following example queues a metadata import for all objects in the ExampleSchema schema from the source database.",
            "input": {
              "MigrationProjectIdentifier": "arn:aws:dms:us-east-1:111122223333:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS",
              "SelectionRules": "{\"rules\": [{\"rule-type\": \"selection\",\"rule-id\": \"1\",\"rule-name\": \"1\",\"object-locator\": {\"server-name\": \"example-source-server.us-east-1.rds.amazonaws.com\", \"schema-name\": \"ExampleSchema\"},\"rule-action\": \"explicit\"}]}",
              "Origin": "SOURCE",
              "Refresh": false
            },
            "output": {
              "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `StartRecommendations`

- Important:<br>End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see [Amazon Web Services DMS Fleet Advisor end of support](https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html).<br>Starts the analysis of your source database to provide recommendations of target engines.<br>You can create recommendations for multiple source databases using [BatchStartRecommendations](https://docs.aws.amazon.com/dms/latest/APIReference/API_BatchStartRecommendations.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartRecommendations`
- CLI: `aws dms start-recommendations`
- boto3: `start_recommendations` (client `dms`)
- IAM actions: `dms:StartRecommendations`

Request (`StartRecommendationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseId` | string | yes |  | The identifier of the source database to analyze and provide recommendations for. |
| `Settings` | [RecommendationSettings](shapes-1.md#recommendationsettings) | yes |  | The settings in JSON format that Fleet Advisor uses to determine target engine recommendations. These parameters include target instance sizing and availability and durability settings. For target instance sizing, Fleet Advisor supports the following two options: total capacity and resource utilization. For availability and durability, Fleet Advisor supports the following two options: production (Multi-AZ deployments) and Dev/Test (Single-AZ deployments). |

Response: none

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `StartReplication`

- For a given DMS Serverless replication configuration, DMS connects to the source endpoint and collects the metadata to analyze the replication workload. Using this metadata, DMS then computes and provisions the required capacity and starts replicating to the target endpoint using the server resources that DMS has provisioned for the DMS Serverless replication.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartReplication`
- CLI: `aws dms start-replication`
- boto3: `start_replication` (client `dms`)
- IAM actions: `dms:StartReplication`

Request (`StartReplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfigArn` | string | yes |  | The Amazon Resource Name of the replication for which to start replication. |
| `StartReplicationType` | string | yes |  | The replication type.<br>When the replication type is `full-load` or `full-load-and-cdc`, the only valid value for the first run of the replication is `start-replication`. This option will start the replication.<br>You can also use ReloadTables to reload specific tables that failed during replication instead of restarting the replication.<br>The `resume-processing` option isn't applicable for a full-load replication, because you can't resume partially loaded tables during the full load phase.<br>For a `full-load-and-cdc` replication, DMS migrates table data, and then applies data changes that occur on the source. To load all the tables again, and start capturing source changes, use `reload-target`. Otherwise use `resume-processing`, to replicate the changes from the last stop position. |
| `PremigrationAssessmentSettings` | string | no |  | User-defined settings for the premigration assessment. The possible values are:<br>- `ResultLocationFolder`: The folder within an Amazon S3 bucket where you want DMS to store the results of this assessment run.<br>- `ResultEncryptionMode`: The supported values are `SSE_KMS` and `SSE_S3`. If these values are not provided, then the files are not encrypted at rest. For more information, see [Creating Amazon Web Services KMS keys to encrypt Amazon S3 target objects](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html#CHAP_Target.S3.KMSKeys).<br>- `ResultKmsKeyArn`: The ARN of a customer KMS encryption key that you specify when you set `ResultEncryptionMode` to `SSE_KMS`.<br>- `IncludeOnly`: A space-separated list of names for specific individual assessments that you want to include. These names come from the default list of individual assessments that Database Migration Service supports for the associated migration.<br>- `Exclude`: A space-separated list of names for specific individual assessments that you want to exclude. These names come from the default list of individual assessments that Database Migration Service supports for the associated migration.<br>- `FailOnAssessmentFailure`: A configurable setting you can set to `true` (the default setting) or `false`. Use this setting to to stop the replication from starting automatically if the assessment fails. This can help you evaluate the issue that is preventing the replication from running successfully. |
| `CdcStartTime` | timestamp | no |  | Indicates the start time for a change data capture (CDC) operation. Use either `CdcStartTime` or `CdcStartPosition` to specify when you want a CDC operation to start. Specifying both values results in an error. |
| `CdcStartPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to start. Use either `CdcStartPosition` or `CdcStartTime` to specify when you want a CDC operation to start. Specifying both values results in an error.<br>The value can be in date, checkpoint, or LSN/SCN format. |
| `CdcStopPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to stop. The value can be either server time or commit time. |

Response (`StartReplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Replication` | [Replication](shapes-2.md#replication) |  | The replication that DMS started. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `StartReplicationTask`

- Starts the replication task.<br>For more information about DMS tasks, see [Working with Migration Tasks](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.html) in the Database Migration Service User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartReplicationTask`
- CLI: `aws dms start-replication-task`
- boto3: `start_replication_task` (client `dms`)
- IAM actions: `dms:StartReplicationTask`

Request (`StartReplicationTaskMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication task to be started. |
| `StartReplicationTaskType` | [StartReplicationTaskTypeValue](shapes-2.md#startreplicationtasktypevalue) | yes |  | The type of replication task to start.<br>`start-replication` is the only valid action that can be used for the first time a task with the migration type of `full-load`full-load, `full-load-and-cdc` or `cdc` is run. Any other action used for the first time on a given task, such as `resume-processing` and reload-target will result in data errors.<br>You can also use ReloadTables to reload specific tables that failed during migration instead of restarting the task.<br>For a `full-load` task, the resume-processing option will reload any tables that were partially loaded or not yet loaded during the full load phase.<br>For a `full-load-and-cdc` task, DMS migrates table data, and then applies data changes that occur on the source. To load all the tables again, and start capturing source changes, use `reload-target`. Otherwise use `resume-processing`, to replicate the changes from the last stop position.<br>For a `cdc` only task, to start from a specific position, you must use start-replication and also specify the start position. Check the source endpoint DMS documentation for any limitations. For example, not all sources support starting from a time.<br>Note:<br>`resume-processing` is only available for previously executed tasks. |
| `CdcStartTime` | timestamp | no |  | Indicates the start time for a change data capture (CDC) operation. Use either CdcStartTime or CdcStartPosition to specify when you want a CDC operation to start. Specifying both values results in an error.<br>Timestamp Example: --cdc-start-time “2018-03-08T12:12:12” |
| `CdcStartPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to start. Use either CdcStartPosition or CdcStartTime to specify when you want a CDC operation to start. Specifying both values results in an error.<br>The value can be in date, checkpoint, or LSN/SCN format.<br>Date Example: --cdc-start-position “2018-03-08T12:12:12”<br>Checkpoint Example: --cdc-start-position "checkpoint:V1#27#mysql-bin-changelog.157832:1975:-1:2002:677883278264080:mysql-bin-changelog.157832:1876#0#0#\*#0#93"<br>LSN Example: --cdc-start-position “mysql-bin-changelog.000024:373”<br>Note:<br>When you use this task setting with a source PostgreSQL database, a logical replication slot should already be created and associated with the source endpoint. You can verify this by setting the `slotName` extra connection attribute to the name of this logical replication slot. For more information, see [Extra Connection Attributes When Using PostgreSQL as a Source for DMS](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.PostgreSQL.html#CHAP_Source.PostgreSQL.ConnectionAttrib). |
| `CdcStopPosition` | string | no |  | Indicates when you want a change data capture (CDC) operation to stop. The value can be either server time or commit time.<br>Server time example: --cdc-stop-position “server_time:2018-02-09T12:12:12”<br>Commit time example: --cdc-stop-position “commit_time:2018-02-09T12:12:12“ |

Response (`StartReplicationTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTask` | [ReplicationTask](shapes-2.md#replicationtask) |  | The replication task started. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `StartReplicationTask`, lines 20492-20514 of the model file, verbatim): Start replication task

```json
          {
            "title": "Start replication task",
            "documentation": "Starts the replication task.",
            "input": {
              "ReplicationTaskArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
              "StartReplicationTaskType": "start-replication",
              "CdcStartTime": "2016-12-14T13:33:20Z"
            },
            "output": {
              "ReplicationTask": {
                "SourceEndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ZW5UAN6P4E77EC7YWHK4RZZ3BE",
                "ReplicationTaskIdentifier": "task1",
                "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
                "TableMappings": "file://mappingfile.json",
                "Status": "creating",
                "ReplicationTaskArn": "arn:aws:dms:us-east-1:123456789012:task:OEAMB3NXSTZ6LFYZFEPPBBXPYM",
                "ReplicationTaskCreationDate": "2016-12-14T18:25:43Z",
                "MigrationType": "full-load",
                "TargetEndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ASXWXJZLNWNT5HTWCGV2BUJQ7E",
                "ReplicationTaskSettings": "{\"TargetMetadata\":{\"TargetSchema\":\"\",\"SupportLobs\":true,\"FullLobMode\":true,\"LobChunkSize\":64,\"LimitedSizeLobMode\":false,\"LobMaxSize\":0},\"FullLoadSettings\":{\"FullLoadEnabled\":true,\"ApplyChangesEnabled\":false,\"TargetTablePrepMode\":\"DROP_AND_CREATE\",\"CreatePkAfterFullLoad\":false,\"StopTaskCachedChangesApplied\":false,\"StopTaskCachedChangesNotApplied\":false,\"ResumeEnabled\":false,\"ResumeMinTableSize\":100000,\"ResumeOnlyClusteredPKTables\":true,\"MaxFullLoadSubTasks\":8,\"TransactionConsistencyTimeout\":600,\"CommitRate\":10000},\"Logging\":{\"EnableLogging\":false}}"
              }
            }
          }
```

### `StartReplicationTaskAssessment`

- Starts the replication task assessment for unsupported data types in the source database.<br>You can only use this operation for a task if the following conditions are true:<br>- The task must be in the `stopped` state.<br>- The task must have successful connections to the source and target.<br>If either of these conditions are not met, an `InvalidResourceStateFault` error will result.<br>For information about DMS task assessments, see [Creating a task assessment report](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.AssessmentReport.html) in the Database Migration Service User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartReplicationTaskAssessment`
- CLI: `aws dms start-replication-task-assessment`
- boto3: `start_replication_task_assessment` (client `dms`)
- IAM actions: `dms:StartReplicationTaskAssessment`

Request (`StartReplicationTaskAssessmentMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication task. |

Response (`StartReplicationTaskAssessmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTask` | [ReplicationTask](shapes-2.md#replicationtask) |  | The assessed replication task. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `StartReplicationTaskAssessmentRun`

- Starts a new premigration assessment run for one or more individual assessments of a migration task.<br>The assessments that you can specify depend on the source and target database engine and the migration type defined for the given task. To run this operation, your migration task must already be created. After you run this operation, you can review the status of each individual assessment. You can also run the migration task manually after the assessment run and its individual assessments complete.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StartReplicationTaskAssessmentRun`
- CLI: `aws dms start-replication-task-assessment-run`
- boto3: `start_replication_task_assessment_run` (client `dms`)
- IAM actions: `dms:AddTagsToResource`, `dms:StartReplicationTaskAssessmentRun`, `iam:PassRole`

Request (`StartReplicationTaskAssessmentRunMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | yes |  | Amazon Resource Name (ARN) of the migration task associated with the premigration assessment run that you want to start. |
| `ServiceAccessRoleArn` | string | yes |  | ARN of the service role needed to start the assessment run. The role must allow the `iam:PassRole` action. |
| `ResultLocationBucket` | string | yes |  | Amazon S3 bucket where you want DMS to store the results of this assessment run. |
| `ResultLocationFolder` | string | no |  | Folder within an Amazon S3 bucket where you want DMS to store the results of this assessment run. |
| `ResultEncryptionMode` | string | no |  | Encryption mode that you can specify to encrypt the results of this assessment run. If you don't specify this request parameter, DMS stores the assessment run results without encryption. You can specify one of the options following:<br>- `"SSE_S3"` – The server-side encryption provided as a default by Amazon S3.<br>- `"SSE_KMS"` – Key Management Service (KMS) encryption. This encryption can use either a custom KMS encryption key that you specify or the default KMS encryption key that DMS provides. |
| `ResultKmsKeyArn` | string | no |  | ARN of a custom KMS encryption key that you specify when you set `ResultEncryptionMode` to `"SSE_KMS`". |
| `AssessmentRunName` | string | yes |  | Unique name to identify the assessment run. |
| `IncludeOnly` | list<string> | no |  | Space-separated list of names for specific individual assessments that you want to include. These names come from the default list of individual assessments that DMS supports for the associated migration task. This task is specified by `ReplicationTaskArn`.<br>Note:<br>You can't set a value for `IncludeOnly` if you also set a value for `Exclude` in the API operation.<br>To identify the names of the default individual assessments that DMS supports for the associated migration task, run the `DescribeApplicableIndividualAssessments` operation using its own `ReplicationTaskArn` request parameter. |
| `Exclude` | list<string> | no |  | Space-separated list of names for specific individual assessments that you want to exclude. These names come from the default list of individual assessments that DMS supports for the associated migration task. This task is specified by `ReplicationTaskArn`.<br>Note:<br>You can't set a value for `Exclude` if you also set a value for `IncludeOnly` in the API operation.<br>To identify the names of the default individual assessments that DMS supports for the associated migration task, run the `DescribeApplicableIndividualAssessments` operation using its own `ReplicationTaskArn` request parameter. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | One or more tags to be assigned to the premigration assessment run that you want to start. |

Response (`StartReplicationTaskAssessmentRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTaskAssessmentRun` | [ReplicationTaskAssessmentRun](shapes-2.md#replicationtaskassessmentrun) |  | The premigration assessment run that was started. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSAccessDeniedFault`](shapes-1.md#kmsaccessdeniedfault), [`KMSDisabledFault`](shapes-1.md#kmsdisabledfault), [`KMSFault`](shapes-1.md#kmsfault), [`KMSInvalidStateFault`](shapes-1.md#kmsinvalidstatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`KMSNotFoundFault`](shapes-1.md#kmsnotfoundfault), [`ResourceAlreadyExistsFault`](shapes-2.md#resourcealreadyexistsfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`S3AccessDeniedFault`](shapes-2.md#s3accessdeniedfault), [`S3ResourceNotFoundFault`](shapes-2.md#s3resourcenotfoundfault)

### `StopDataMigration`

- Stops the specified data migration.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StopDataMigration`
- CLI: `aws dms stop-data-migration`
- boto3: `stop_data_migration` (client `dms`)
- IAM actions: `dms:StopDataMigration`

Request (`StopDataMigrationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataMigrationIdentifier` | string | yes |  | The identifier (name or ARN) of the data migration to stop. |

Response (`StopDataMigrationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataMigration` | [DataMigration](shapes-2.md#datamigration) |  | The data migration that DMS stopped. |

Errors: [`FailedDependencyFault`](shapes-1.md#faileddependencyfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `StopReplication`

- For a given DMS Serverless replication configuration, DMS stops any and all ongoing DMS Serverless replications. This command doesn't deprovision the stopped replications.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StopReplication`
- CLI: `aws dms stop-replication`
- boto3: `stop_replication` (client `dms`)
- IAM actions: `dms:StopReplication`

Request (`StopReplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfigArn` | string | yes |  | The Amazon Resource Name of the replication to stop. |

Response (`StopReplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Replication` | [Replication](shapes-2.md#replication) |  | The replication that DMS stopped. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `StopReplicationTask`

- Stops the replication task.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.StopReplicationTask`
- CLI: `aws dms stop-replication-task`
- boto3: `stop_replication_task` (client `dms`)
- IAM actions: `dms:StopReplicationTask`

Request (`StopReplicationTaskMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationTaskArn` | string | yes |  | The Amazon Resource Name(ARN) of the replication task to be stopped. |

Response (`StopReplicationTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicationTask` | [ReplicationTask](shapes-2.md#replicationtask) |  | The replication task stopped. |

Errors: [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

Example from the model (`smithy.api#examples` of `StopReplicationTask`, lines 20925-20945 of the model file, verbatim): Stop replication task

```json
          {
            "title": "Stop replication task",
            "documentation": "Stops the replication task.",
            "input": {
              "ReplicationTaskArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ASXWXJZLNWNT5HTWCGV2BUJQ7E"
            },
            "output": {
              "ReplicationTask": {
                "SourceEndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ZW5UAN6P4E77EC7YWHK4RZZ3BE",
                "ReplicationTaskIdentifier": "task1",
                "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
                "TableMappings": "file://mappingfile.json",
                "Status": "creating",
                "ReplicationTaskArn": "arn:aws:dms:us-east-1:123456789012:task:OEAMB3NXSTZ6LFYZFEPPBBXPYM",
                "ReplicationTaskCreationDate": "2016-12-14T18:25:43Z",
                "MigrationType": "full-load",
                "TargetEndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:ASXWXJZLNWNT5HTWCGV2BUJQ7E",
                "ReplicationTaskSettings": "{\"TargetMetadata\":{\"TargetSchema\":\"\",\"SupportLobs\":true,\"FullLobMode\":true,\"LobChunkSize\":64,\"LimitedSizeLobMode\":false,\"LobMaxSize\":0},\"FullLoadSettings\":{\"FullLoadEnabled\":true,\"ApplyChangesEnabled\":false,\"TargetTablePrepMode\":\"DROP_AND_CREATE\",\"CreatePkAfterFullLoad\":false,\"StopTaskCachedChangesApplied\":false,\"StopTaskCachedChangesNotApplied\":false,\"ResumeEnabled\":false,\"ResumeMinTableSize\":100000,\"ResumeOnlyClusteredPKTables\":true,\"MaxFullLoadSubTasks\":8,\"TransactionConsistencyTimeout\":600,\"CommitRate\":10000},\"Logging\":{\"EnableLogging\":false}}"
              }
            }
          }
```

### `TestConnection`

- Tests the connection between the replication instance and the endpoint.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.TestConnection`
- CLI: `aws dms test-connection`
- boto3: `test_connection` (client `dms`)
- IAM actions: `dms:TestConnection`

Request (`TestConnectionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the replication instance. |
| `EndpointArn` | string | yes |  | The Amazon Resource Name (ARN) string that uniquely identifies the endpoint. |

Response (`TestConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connection` | [Connection](shapes-1.md#connection) |  | The connection tested. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault), [`KMSKeyNotAccessibleFault`](shapes-1.md#kmskeynotaccessiblefault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`ResourceQuotaExceededFault`](shapes-2.md#resourcequotaexceededfault)

Example from the model (`smithy.api#examples` of `TestConnection`, lines 21551-21561 of the model file, verbatim): Test conection

```json
          {
            "title": "Test conection",
            "documentation": "Tests the connection between the replication instance and the endpoint.",
            "input": {
              "ReplicationInstanceArn": "arn:aws:dms:us-east-1:123456789012:rep:6UTDJGBOUS3VI3SUWA66XFJCJQ",
              "EndpointArn": "arn:aws:dms:us-east-1:123456789012:endpoint:RAAR3R22XSH46S3PWLC3NJAWKM"
            },
            "output": {
              "Connection": {}
            }
          }
```

### `UpdateSubscriptionsToEventBridge`

- Migrates 10 active and enabled Amazon SNS subscriptions at a time and converts them to corresponding Amazon EventBridge rules. By default, this operation migrates subscriptions only when all your replication instance versions are 3.4.5 or higher. If any replication instances are from versions earlier than 3.4.5, the operation raises an error and tells you to upgrade these instances to version 3.4.5 or higher. To enable migration regardless of version, set the `Force` option to true. However, if you don't upgrade instances earlier than version 3.4.5, some types of events might not be available when you use Amazon EventBridge.<br>To call this operation, make sure that you have certain permissions added to your user account. For more information, see [Migrating event subscriptions to Amazon EventBridge](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Events.html#CHAP_Events-migrate-to-eventbridge) in the Amazon Web Services Database Migration Service User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonDMSv20160101.UpdateSubscriptionsToEventBridge`
- CLI: `aws dms update-subscriptions-to-event-bridge`
- boto3: `update_subscriptions_to_event_bridge` (client `dms`)
- IAM actions: `dms:UpdateSubscriptionsToEventBridge`

Request (`UpdateSubscriptionsToEventBridgeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForceMove` | boolean | no |  | When set to true, this operation migrates DMS subscriptions for Amazon SNS notifications no matter what your replication instance version is. If not set or set to false, this operation runs only when all your replication instances are from DMS version 3.4.5 or higher. |

Response (`UpdateSubscriptionsToEventBridgeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Result` | string |  | A string that indicates how many event subscriptions were migrated and how many remain to be migrated. |

Errors: [`AccessDeniedFault`](shapes-1.md#accessdeniedfault), [`InvalidResourceStateFault`](shapes-1.md#invalidresourcestatefault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/database-migration-service/service/2016-01-01/database-migration-service-2016-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- End of support: the model description of the operation `RunFleetAdvisorLsaAnalysis` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- End of support: the model description of the operation `StartRecommendations` says "End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor; console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet Advisor end of support.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dms.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dms/2016-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
