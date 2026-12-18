---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/entityresolution/service/2018-05-10/entityresolution-2018-05-10.json
---

# AWS EntityResolution data types (entityresolution)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `entityresolution`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/entityresolution/service/2018-05-10/entityresolution-2018-05-10.json#L3586-L3596 (shape `IdMappingIncrementalRunType`, lines 3586-3596 of the model file, verbatim):

```json
    "com.amazonaws.entityresolution#IdMappingIncrementalRunType": {
      "type": "enum",
      "members": {
        "ON_DEMAND": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ON_DEMAND"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048 |  |

### AttributeMatchingModel

- Kind: enum

| Value | Description |
|---|---|
| `ONE_TO_ONE` |  |
| `MANY_TO_MANY` |  |

### ConflictException

- Kind: structure (error, client, HTTP 400)
- The request couldn't be processed because of conflict in the current state of the resource. Example: Workflow already exists, Schema already exists, Workflow is currently running, etc.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048 |  |

### CustomerProfilesIntegrationConfig

- Kind: structure
- Specifies the configuration for integrating with Customer Profiles. This configuration enables Entity Resolution to send matched output directly to Customer Profiles instead of Amazon S3, creating a unified customer view by automatically updating customer profiles based on match clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):profile:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(domains/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the Customer Profiles domain where the matched output will be sent. |
| `objectTypeArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):profile:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(domains/[a-zA-Z_0-9-]{1,255}/object-types/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the Customer Profiles object type that defines the structure for the matched customer data. |

### DeleteUniqueIdError

- Kind: structure
- The error information provided when the delete unique ID operation doesn't complete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uniqueId` | string | yes | length 1..780; pattern `^[a-zA-Z_0-9-+=/,]*$` | The unique ID that couldn't be deleted. |
| `errorType` | [DeleteUniqueIdErrorType](shapes-1.md#deleteuniqueiderrortype) | yes |  | The error type for the delete unique ID operation.<br>The `SERVICE_ERROR` value indicates that an internal service-side problem occurred during the deletion operation.<br>The `VALIDATION_ERROR` value indicates that the deletion operation couldn't complete because of invalid input parameters or data. |

### DeleteUniqueIdErrorType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_ERROR` |  |
| `VALIDATION_ERROR` |  |

### DeleteUniqueIdStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `ACCEPTED` |  |

### DeletedUniqueId

- Kind: structure
- The deleted unique ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uniqueId` | string | yes | length 1..780; pattern `^[a-zA-Z_0-9-+=/,]*$` | The unique ID of the deleted item. |

### ErrorDetails

- Kind: structure
- An object containing an error message, if there was an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorMessage` | string | no | length 1..2048 | The error message from the job, if there is one. |

### ExceedsLimitException

- Kind: structure (error, client, HTTP 402)
- The request was rejected because it attempted to create resources beyond the current Entity Resolution account limits. The error message describes the limit exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048 |  |
| `quotaName` | string | no |  | The name of the quota that has been breached. |
| `quotaValue` | integer | no |  | The current quota value for the customers. |

### FailedRecord

- Kind: structure
- The record that didn't generate a Match ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputSourceARN` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(matchingworkflow/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):glue:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(table/[a-zA-Z_0-9-]{1,255}/[a-zA-Z_0-9-]{1,255})$` | The input source ARN of the record that didn't generate a Match ID. |
| `uniqueId` | string | yes |  | The unique ID of the record that didn't generate a Match ID. |
| `errorMessage` | string | yes | length 1..2048 | The error message for the record that didn't generate a Match ID. |

### IdMappingIncrementalRunConfig

- Kind: structure
- Incremental run configuration for an ID mapping workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `incrementalRunType` | [IdMappingIncrementalRunType](shapes-1.md#idmappingincrementalruntype) | no |  | The incremental run type for an ID mapping workflow.<br>It takes only one value: `ON_DEMAND`. This setting runs the ID mapping workflow when it's manually triggered through the `StartIdMappingJob` API. |

### IdMappingIncrementalRunType

- Kind: enum

| Value | Description |
|---|---|
| `ON_DEMAND` |  |

### IdMappingJobMetrics

- Kind: structure
- An object that contains metrics about an ID mapping job, including counts of input records, processed records, and mapped records between source and target identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputRecords` | integer | no |  | The total number of records that were input for processing. |
| `totalRecordsProcessed` | integer | no |  | The total number of records that were processed. |
| `recordsNotProcessed` | integer | no |  | The total number of records that did not get processed. |
| `deleteRecordsProcessed` | integer | no |  | The number of records processed that were marked for deletion in the input file using the DELETE schema mapping field. These are the records to be removed from the ID mapping table. |
| `totalMappedRecords` | integer | no |  | The total number of records that were mapped. |
| `totalMappedSourceRecords` | integer | no |  | The total number of mapped source records. |
| `totalMappedTargetRecords` | integer | no |  | The total number of distinct mapped target records. |
| `uniqueRecordsLoaded` | integer | no |  | The number of de-duplicated processed records across all runs, excluding deletion-related records. Duplicates are determined by the field marked as UNIQUE_ID in your schema mapping. Records sharing the same value in this field are considered duplicates. For example, if you specified "customer_id" as a UNIQUE_ID field and had three records with the same customer_id value, they would count as one unique record in this metric. |
| `newMappedRecords` | integer | no |  | The number of new mapped records. |
| `newMappedSourceRecords` | integer | no |  | The number of new source records mapped. |
| `newMappedTargetRecords` | integer | no |  | The number of new mapped target records. |
| `newUniqueRecordsLoaded` | integer | no |  | The number of new unique records processed in the current job run, after removing duplicates. This metric excludes deletion-related records. Duplicates are determined by the field marked as UNIQUE_ID in your schema mapping. Records sharing the same value in this field are considered duplicates. For example, if your current run processes five new records with the same UNIQUE_ID value, they would count as one new unique record in this metric. |
| `mappedRecordsRemoved` | integer | no |  | The number of mapped records removed. |
| `mappedSourceRecordsRemoved` | integer | no |  | The number of source records removed due to ID mapping. |
| `mappedTargetRecordsRemoved` | integer | no |  | The number of mapped target records removed. |

### IdMappingJobOutputSource

- Kind: structure
- An object containing `KMSArn`, `outputS3Path`, and `roleARN`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | length 32..512; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access Amazon Web Services resources on your behalf as part of workflow execution. |
| `outputS3Path` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The S3 path to which Entity Resolution will write the output table. |
| `KMSArn` | string | no | pattern `^arn:aws:kms:.*:[0-9]+:.*$` | Customer KMS ARN for encryption at rest. If not provided, system will use an Entity Resolution managed KMS key. |

### IdMappingRuleBasedProperties

- Kind: structure
- An object that defines the list of matching rules to run in an ID mapping workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rules` | list<[Rule](shapes-1.md#rule)> | no | length 1..25 | The rules that can be used for ID mapping. |
| `ruleDefinitionType` | [IdMappingWorkflowRuleDefinitionType](shapes-1.md#idmappingworkflowruledefinitiontype) | yes |  | The set of rules you can use in an ID mapping workflow. The limitations specified for the source or target to define the match rules must be compatible. |
| `attributeMatchingModel` | [AttributeMatchingModel](shapes-1.md#attributematchingmodel) | yes |  | The comparison type. You can either choose `ONE_TO_ONE` or `MANY_TO_MANY` as the `attributeMatchingModel`.<br>If you choose `ONE_TO_ONE`, the system can only match attributes if the sub-types are an exact match. For example, for the `Email` attribute type, the system will only consider it a match if the value of the `Email` field of Profile A matches the value of the `Email` field of Profile B.<br>If you choose `MANY_TO_MANY`, the system can match attributes across the sub-types of an attribute type. For example, if the value of the `Email` field of Profile A matches the value of the `BusinessEmail` field of Profile B, the two profiles are matched on the `Email` attribute type. |
| `recordMatchingModel` | [RecordMatchingModel](shapes-1.md#recordmatchingmodel) | yes |  | The type of matching record that is allowed to be used in an ID mapping workflow.<br>If the value is set to `ONE_SOURCE_TO_ONE_TARGET`, only one record in the source can be matched to the same record in the target.<br>If the value is set to `MANY_SOURCE_TO_ONE_TARGET`, multiple records in the source can be matched to one record in the target. |

### IdMappingTechniques

- Kind: structure
- An object which defines the ID mapping technique and any additional configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idMappingType` | [IdMappingType](shapes-1.md#idmappingtype) | yes |  | The type of ID mapping. |
| `ruleBasedProperties` | [IdMappingRuleBasedProperties](shapes-1.md#idmappingrulebasedproperties) | no |  | An object which defines any additional configurations required by rule-based matching. |
| `providerProperties` | [ProviderProperties](shapes-1.md#providerproperties) | no |  | An object which defines any additional configurations required by the provider service. |

### IdMappingType

- Kind: enum

| Value | Description |
|---|---|
| `PROVIDER` |  |
| `RULE_BASED` |  |

### IdMappingWorkflowInputSource

- Kind: structure
- An object containing `inputSourceARN`, `schemaName`, and `type`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputSourceARN` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(matchingworkflow/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):glue:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(table/[a-zA-Z_0-9-]{1,255}/[a-zA-Z_0-9-]{1,255})$` | An Glue table Amazon Resource Name (ARN) or a matching workflow ARN for the input source table. |
| `schemaName` | string | no | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema to be retrieved. |
| `type` | [IdNamespaceType](shapes-1.md#idnamespacetype) | no |  | The type of ID namespace. There are two types: `SOURCE` and `TARGET`.<br>The `SOURCE` contains configurations for `sourceId` data that will be processed in an ID mapping workflow.<br>The `TARGET` contains a configuration of `targetId` which all `sourceIds` will resolve to. |

### IdMappingWorkflowOutputSource

- Kind: structure
- The output source for the ID mapping workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KMSArn` | string | no | pattern `^arn:aws:kms:.*:[0-9]+:.*$` | Customer KMS ARN for encryption at rest. If not provided, system will use an Entity Resolution managed KMS key. |
| `outputS3Path` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The S3 path to which Entity Resolution will write the output table. |

### IdMappingWorkflowRuleDefinitionType

- Kind: enum

| Value | Description |
|---|---|
| `SOURCE` |  |
| `TARGET` |  |

### IdMappingWorkflowSummary

- Kind: structure
- A list of `IdMappingWorkflowSummary` objects, each of which contain the fields `WorkflowName`, `WorkflowArn`, `CreatedAt`, and `UpdatedAt`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowName` | string | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `workflowArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idmappingworkflow/[a-zA-Z_0-9-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the `IdMappingWorkflow`. |
| `createdAt` | timestamp | yes |  | The timestamp of when the workflow was created. |
| `updatedAt` | timestamp | yes |  | The timestamp of when the workflow was last updated. |

### IdNamespaceIdMappingWorkflowMetadata

- Kind: structure
- The settings for the ID namespace for the ID mapping workflow job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idMappingType` | [IdMappingType](shapes-1.md#idmappingtype) | yes |  | The type of ID mapping. |

### IdNamespaceIdMappingWorkflowProperties

- Kind: structure
- An object containing `idMappingType`, `providerProperties`, and `ruleBasedProperties`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idMappingType` | [IdMappingType](shapes-1.md#idmappingtype) | yes |  | The type of ID mapping. |
| `ruleBasedProperties` | [NamespaceRuleBasedProperties](shapes-1.md#namespacerulebasedproperties) | no |  | An object which defines any additional configurations required by rule-based matching. |
| `providerProperties` | [NamespaceProviderProperties](shapes-1.md#namespaceproviderproperties) | no |  | An object which defines any additional configurations required by the provider service. |

### IdNamespaceInputSource

- Kind: structure
- An object containing `inputSourceARN` and `schemaName`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputSourceARN` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(matchingworkflow/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):glue:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(table/[a-zA-Z_0-9-]{1,255}/[a-zA-Z_0-9-]{1,255})$` | An Glue table Amazon Resource Name (ARN) or a matching workflow ARN for the input source table. |
| `schemaName` | string | no | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema. |

### IdNamespaceSummary

- Kind: structure
- A summary of ID namespaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceName` | string | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the ID namespace. |
| `idNamespaceArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$` | The Amazon Resource Name (ARN) of the ID namespace. |
| `description` | string | no | length ..255 | The description of the ID namespace. |
| `idMappingWorkflowProperties` | list<[IdNamespaceIdMappingWorkflowMetadata](shapes-1.md#idnamespaceidmappingworkflowmetadata)> | no | length 1..1 | An object which defines any additional configurations required by the ID mapping workflow. |
| `type` | [IdNamespaceType](shapes-1.md#idnamespacetype) | yes |  | The type of ID namespace. There are two types: `SOURCE` and `TARGET`.<br>The `SOURCE` contains configurations for `sourceId` data that will be processed in an ID mapping workflow.<br>The `TARGET` contains a configuration of `targetId` which all `sourceIds` will resolve to. |
| `createdAt` | timestamp | yes |  | The timestamp of when the ID namespace was created. |
| `updatedAt` | timestamp | yes |  | The timestamp of when the ID namespace was last updated. |

### IdNamespaceType

- Kind: enum

| Value | Description |
|---|---|
| `SOURCE` |  |
| `TARGET` |  |

### IncrementalRunConfig

- Kind: structure
- Optional. An object that defines the incremental run type. This object contains only the `incrementalRunType` field, which appears as "Automatic" in the console.<br>Important:<br>For workflows where `resolutionType` is `PROVIDER`, incremental processing is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `incrementalRunType` | [IncrementalRunType](shapes-1.md#incrementalruntype) | no |  | The type of incremental run. The only valid value is `IMMEDIATE`. This appears as "Automatic" in the console.<br>Important:<br>For workflows where `resolutionType` is `PROVIDER`, incremental processing is not supported. |

### IncrementalRunType

- Kind: enum

| Value | Description |
|---|---|
| `IMMEDIATE` |  |

### InputSource

- Kind: structure
- An object containing `inputSourceARN`, `schemaName`, and `applyNormalization`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputSourceARN` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(matchingworkflow/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):glue:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(table/[a-zA-Z_0-9-]{1,255}/[a-zA-Z_0-9-]{1,255})$` | An Glue table Amazon Resource Name (ARN) for the input source table. |
| `schemaName` | string | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema to be retrieved. |
| `applyNormalization` | boolean | no |  | Normalizes the attributes defined in the schema in the input data. For example, if an attribute has an `AttributeType` of `PHONE_NUMBER`, and the data in the input table is in a format of 1234567890, Entity Resolution will normalize this field in the output to (123)-456-7890. |

### IntermediateSourceConfiguration

- Kind: structure
- The Amazon S3 location that temporarily stores your data while it processes. Your information won't be saved permanently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intermediateS3Path` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The Amazon S3 location (bucket and prefix). For example: `s3://provider_bucket/DOC-EXAMPLE-BUCKET` |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- This exception occurs when there is an internal failure in the Entity Resolution service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048 |  |

### JobMetrics

- Kind: structure
- An object containing `inputRecords`, `totalRecordsProcessed`, `matchIDs`, and `recordsNotProcessed`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputRecords` | integer | no |  | The total number of input records. |
| `totalRecordsProcessed` | integer | no |  | The total number of records processed. |
| `recordsNotProcessed` | integer | no |  | The total number of records that did not get processed. |
| `deleteRecordsProcessed` | integer | no |  | The number of records processed that were marked for deletion (`DELETE` = True) in the input file. This metric tracks records flagged for removal during the job execution. |
| `matchIDs` | integer | no |  | The total number of `matchID`s generated. |

### JobOutputSource

- Kind: structure
- An object containing `KMSArn`, `outputS3Path`, and `roleArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | length 32..512; pattern `^arn:aws:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access Amazon Web Services resources on your behalf as part of workflow execution. |
| `outputS3Path` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The S3 path to which Entity Resolution will write the output table. |
| `KMSArn` | string | no | pattern `^arn:aws:kms:.*:[0-9]+:.*$` | Customer KMS ARN for encryption at rest. If not provided, system will use an Entity Resolution managed KMS key. |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `QUEUED` |  |

### JobSummary

- Kind: structure
- An object containing the `jobId`, `status`, `startTime`, and `endTime` of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | pattern `^[a-f0-9]{32}$` | The ID of the job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | yes |  | The current status of the job. |
| `startTime` | timestamp | yes |  | The time at which the job was started. |
| `endTime` | timestamp | no |  | The time at which the job has finished. |

### JobType

- Kind: enum

| Value | Description |
|---|---|
| `BATCH` |  |
| `INCREMENTAL` |  |
| `DELETE_ONLY` |  |

### MatchGroup

- Kind: structure
- The match group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `records` | list<[MatchedRecord](shapes-1.md#matchedrecord)> | yes |  | The matched records. |
| `matchId` | string | yes |  | The match ID. |
| `matchRule` | string | yes |  | The match rule of the match group. |

### MatchPurpose

- Kind: enum

| Value | Description |
|---|---|
| `IDENTIFIER_GENERATION` |  |
| `INDEXING` |  |

### MatchedRecord

- Kind: structure
- The matched record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputSourceARN` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(matchingworkflow/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):glue:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(table/[a-zA-Z_0-9-]{1,255}/[a-zA-Z_0-9-]{1,255})$` | The input source ARN of the matched record. |
| `recordId` | string | yes |  | The record ID of the matched record. |

### MatchingConfig

- Kind: structure
- An object that contains configuration settings for the matching process in a rule-based matching workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enableTransitiveMatching` | boolean | no |  | Enables transitive matching for the rule-based matching workflow. When enabled, records that match through different rules are grouped together into the same match group. |

### MatchingWorkflowSummary

- Kind: structure
- A list of `MatchingWorkflowSummary` objects, each of which contain the fields `workflowName`, `workflowArn`, `resolutionType`, `createdAt`, `updatedAt`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowName` | string | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the workflow. |
| `workflowArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(matchingworkflow/[a-zA-Z_0-9-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the `MatchingWorkflow`. |
| `createdAt` | timestamp | yes |  | The timestamp of when the workflow was created. |
| `updatedAt` | timestamp | yes |  | The timestamp of when the workflow was last updated. |
| `resolutionType` | [ResolutionType](shapes-1.md#resolutiontype) | yes |  | The method that has been specified for data matching, either using matching provided by Entity Resolution or through a provider service. |

### NamespaceProviderProperties

- Kind: structure
- An object containing `providerConfiguration` and `providerServiceArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerServiceArn` | string | yes | length 20..255; pattern `^arn:(aws\|aws-us-gov\|aws-cn):(entityresolution):([a-z]{2}-[a-z]{1,10}-[0-9])::providerservice/([a-zA-Z0-9_-]{1,255})/([a-zA-Z0-9_-]{1,255})$` | The Amazon Resource Name (ARN) of the provider service. |
| `providerConfiguration` | document | no |  | An object which defines any additional configurations required by the provider service. |

### NamespaceRuleBasedProperties

- Kind: structure
- The rule-based properties of an ID namespace. These properties define how the ID namespace can be used in an ID mapping workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rules` | list<[Rule](shapes-1.md#rule)> | no | length 1..25 | The rules for the ID namespace. |
| `ruleDefinitionTypes` | list<[IdMappingWorkflowRuleDefinitionType](shapes-1.md#idmappingworkflowruledefinitiontype)> | no |  | The sets of rules you can use in an ID mapping workflow. The limitations specified for the source and target must be compatible. |
| `attributeMatchingModel` | [AttributeMatchingModel](shapes-1.md#attributematchingmodel) | no |  | The comparison type. You can either choose `ONE_TO_ONE` or `MANY_TO_MANY` as the `attributeMatchingModel`.<br>If you choose `ONE_TO_ONE`, the system can only match attributes if the sub-types are an exact match. For example, for the `Email` attribute type, the system will only consider it a match if the value of the `Email` field of Profile A matches the value of the `Email` field of Profile B.<br>If you choose `MANY_TO_MANY`, the system can match attributes across the sub-types of an attribute type. For example, if the value of the `Email` field of Profile A matches the value of `BusinessEmail` field of Profile B, the two profiles are matched on the `Email` attribute type. |
| `recordMatchingModels` | list<[RecordMatchingModel](shapes-1.md#recordmatchingmodel)> | no |  | The type of matching record that is allowed to be used in an ID mapping workflow.<br>If the value is set to `ONE_SOURCE_TO_ONE_TARGET`, only one record in the source is matched to one record in the target.<br>If the value is set to `MANY_SOURCE_TO_ONE_TARGET`, all matching records in the source are matched to one record in the target. |

### OutputAttribute

- Kind: structure
- A list of `OutputAttribute` objects, each of which have the fields `Name` and `Hashed`. Each of these objects selects a column to be included in the output table, and whether the values of the column should be hashed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length ..255; pattern `^[a-zA-Z_0-9- ]*$` | A name of a column to be written to the output. This must be an `InputField` name in the schema mapping. |
| `hashed` | boolean | no |  | Enables the ability to hash the column values in the output. |

### OutputSource

- Kind: structure
- A list of `OutputAttribute` objects, each of which have the fields `Name` and `Hashed`. Each of these objects selects a column to be included in the output table, and whether the values of the column should be hashed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KMSArn` | string | no | pattern `^arn:aws:kms:.*:[0-9]+:.*$` | Customer KMS ARN for encryption at rest. If not provided, system will use an Entity Resolution managed KMS key. |
| `outputS3Path` | string | no | length 0..1024; pattern `^$\|^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$`; model default `""` | The S3 path to which Entity Resolution will write the output table. |
| `output` | list<[OutputAttribute](shapes-1.md#outputattribute)> | yes | length ..750 | A list of `OutputAttribute` objects, each of which have the fields `Name` and `Hashed`. Each of these objects selects a column to be included in the output table, and whether the values of the column should be hashed. |
| `applyNormalization` | boolean | no |  | Normalizes the attributes defined in the schema in the input data. For example, if an attribute has an `AttributeType` of `PHONE_NUMBER`, and the data in the input table is in a format of 1234567890, Entity Resolution will normalize this field in the output to (123)-456-7890. |
| `customerProfilesIntegrationConfig` | [CustomerProfilesIntegrationConfig](shapes-1.md#customerprofilesintegrationconfig) | no |  | Specifies the Customer Profiles integration configuration for sending matched output directly to Customer Profiles. When configured, Entity Resolution automatically creates and updates customer profiles based on match clusters, eliminating the need for manual Amazon S3 integration setup. |

### ProcessingType

- Kind: enum

| Value | Description |
|---|---|
| `CONSISTENT` |  |
| `EVENTUAL` |  |
| `EVENTUAL_NO_LOOKUP` |  |

### ProviderComponentSchema

- Kind: structure
- The input schema supported by provider service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemas` | list<list<string>> | no |  | Input schema for the provider service. |
| `providerSchemaAttributes` | list<[ProviderSchemaAttribute](shapes-1.md#providerschemaattribute)> | no |  | The provider schema attributes. |

### ProviderEndpointConfiguration

- Kind: union
- The required configuration fields to use with the provider service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `marketplaceConfiguration` | [ProviderMarketplaceConfiguration](shapes-1.md#providermarketplaceconfiguration) | no |  | The identifiers of the provider service, from Data Exchange. |

### ProviderIdNameSpaceConfiguration

- Kind: structure
- The provider configuration required for different ID namespace types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no |  | The description of the ID namespace. |
| `providerTargetConfigurationDefinition` | document | no |  | Configurations required for the target ID namespace. |
| `providerSourceConfigurationDefinition` | document | no |  | Configurations required for the source ID namespace. |

### ProviderIntermediateDataAccessConfiguration

- Kind: structure
- The required configuration fields to give intermediate access to a provider service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccountIds` | list<string> | no |  | The Amazon Web Services account that provider can use to read or write data into the customer's intermediate S3 bucket. |
| `requiredBucketActions` | list<string> | no |  | The S3 bucket actions that the provider requires permission for. |

### ProviderMarketplaceConfiguration

- Kind: structure
- The identifiers of the provider service, from Data Exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSetId` | string | yes |  | The dataset ID on Data Exchange. |
| `revisionId` | string | yes |  | The revision ID on Data Exchange. |
| `assetId` | string | yes |  | The asset ID on Data Exchange. |
| `listingId` | string | yes |  | The listing ID on Data Exchange. |

### ProviderProperties

- Kind: structure
- An object containing the `providerServiceARN`, `intermediateSourceConfiguration`, and `providerConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerServiceArn` | string | yes | length 20..255; pattern `^arn:(aws\|aws-us-gov\|aws-cn):(entityresolution):([a-z]{2}-[a-z]{1,10}-[0-9])::providerservice/([a-zA-Z0-9_-]{1,255})/([a-zA-Z0-9_-]{1,255})$` | The ARN of the provider service. |
| `providerConfiguration` | document | no |  | The required configuration fields to use with the provider service. |
| `intermediateSourceConfiguration` | [IntermediateSourceConfiguration](shapes-1.md#intermediatesourceconfiguration) | no |  | The Amazon S3 location that temporarily stores your data while it processes. Your information won't be saved permanently. |

### ProviderSchemaAttribute

- Kind: structure
- The provider schema attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldName` | string | yes | length ..255; pattern `^[a-zA-Z_0-9- ]*$` | The field name. |
| `type` | [SchemaAttributeType](shapes-1.md#schemaattributetype) | yes |  | The type of the provider schema attribute.<br>LiveRamp supports: `NAME` \| `NAME_FIRST` \| `NAME_MIDDLE` \| `NAME_LAST` \| `ADDRESS` \| `ADDRESS_STREET1` \| `ADDRESS_STREET2` \| `ADDRESS_STREET3` \| `ADDRESS_CITY` \| `ADDRESS_STATE` \| `ADDRESS_COUNTRY` \| `ADDRESS_POSTALCODE` \| `PHONE` \| `PHONE_NUMBER` \| `EMAIL_ADDRESS` \| `UNIQUE_ID` \| `PROVIDER_ID`<br>TransUnion supports: `NAME` \| `NAME_FIRST` \| `NAME_LAST` \| `ADDRESS` \| `ADDRESS_CITY` \| `ADDRESS_STATE` \| `ADDRESS_COUNTRY` \| `ADDRESS_POSTALCODE` \| `PHONE_NUMBER` \| `EMAIL_ADDRESS` \| `UNIQUE_ID` \| `DATE` \| `IPV4` \| `IPV6` \| `MAID`<br>Unified ID 2.0 supports: `PHONE_NUMBER` \| `EMAIL_ADDRESS` \| `UNIQUE_ID` |
| `subType` | string | no | length ..255; pattern `^[a-zA-Z_0-9- ]*$` | The sub type of the provider schema attribute. |
| `hashing` | boolean | no |  | The hashing attribute of the provider schema. |

### ProviderServiceSummary

- Kind: structure
- A list of `ProviderService` objects, each of which contain the fields `providerName`, `providerServiceArn`, `providerServiceName`, and `providerServiceType`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerServiceArn` | string | yes | length 20..255; pattern `^arn:(aws\|aws-us-gov\|aws-cn):(entityresolution):([a-z]{2}-[a-z]{1,10}-[0-9])::providerservice/([a-zA-Z0-9_-]{1,255})/([a-zA-Z0-9_-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the `providerService`. |
| `providerName` | string | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the provider. This name is typically the company name. |
| `providerServiceDisplayName` | string | yes | length ..255 | The display name of the provider service. |
| `providerServiceName` | string | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the product that the provider service provides. |
| `providerServiceType` | [ServiceType](shapes-1.md#servicetype) | yes |  | The type of provider service. |

### Record

- Kind: structure
- The record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputSourceARN` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(idnamespace/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(matchingworkflow/[a-zA-Z_0-9-]{1,255})$\|^arn:(aws\|aws-us-gov\|aws-cn):glue:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(table/[a-zA-Z_0-9-]{1,255}/[a-zA-Z_0-9-]{1,255})$` | The input source ARN of the record. |
| `uniqueId` | string | yes | length 1..38; pattern `^[a-zA-Z0-9_-]*$` | The unique ID of the record. |
| `recordAttributeMap` | map<string, string> | yes | sensitive | The record's attribute map. |

### RecordMatchingModel

- Kind: enum

| Value | Description |
|---|---|
| `ONE_SOURCE_TO_ONE_TARGET` |  |
| `MANY_SOURCE_TO_ONE_TARGET` |  |

### ResolutionTechniques

- Kind: structure
- An object which defines the `resolutionType` and the `ruleBasedProperties`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resolutionType` | [ResolutionType](shapes-1.md#resolutiontype) | yes |  | The type of matching workflow to create. Specify one of the following types:<br>- `RULE_MATCHING`: Match records using configurable rule-based criteria<br>- `ML_MATCHING`: Match records using machine learning models<br>- `PROVIDER`: Match records using a third-party matching provider |
| `ruleBasedProperties` | [RuleBasedProperties](shapes-1.md#rulebasedproperties) | no |  | An object which defines the list of matching rules to run and has a field `rules`, which is a list of rule objects. |
| `ruleConditionProperties` | [RuleConditionProperties](shapes-1.md#ruleconditionproperties) | no |  | An object containing the `rules` for a matching workflow. |
| `enableRealTimeMatching` | boolean | no |  | Specifies whether real-time matching is enabled for the rule-based matching workflow. When you enable real-time matching, you can use the `GenerateMatchId` operation with the workflow. |
| `providerProperties` | [ProviderProperties](shapes-1.md#providerproperties) | no |  | The properties of the provider service. |

### ResolutionType

- Kind: enum

| Value | Description |
|---|---|
| `RULE_MATCHING` |  |
| `ML_MATCHING` |  |
| `PROVIDER` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource couldn't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048 |  |

### Rule

- Kind: structure
- An object containing the `ruleName` and `matchingKeys`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleName` | string | yes | length ..255; pattern `^[a-zA-Z_0-9- ]*$` | A name for the matching rule. |
| `matchingKeys` | list<string> | yes | length ..15 | A list of `MatchingKeys`. The `MatchingKeys` must have been defined in the `SchemaMapping`. Two records are considered to match according to this rule if all of the `MatchingKeys` match. |

### RuleBasedProperties

- Kind: structure
- An object which defines the list of matching rules to run in a matching workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rules` | list<[Rule](shapes-1.md#rule)> | yes | length 1..25 | A list of `Rule` objects, each of which have fields `RuleName` and `MatchingKeys`. |
| `attributeMatchingModel` | [AttributeMatchingModel](shapes-1.md#attributematchingmodel) | yes |  | The comparison type. You can choose `ONE_TO_ONE` or `MANY_TO_MANY` as the `attributeMatchingModel`.<br>If you choose `ONE_TO_ONE`, the system can only match attributes if the sub-types are an exact match. For example, for the `Email` attribute type, the system will only consider it a match if the value of the `Email` field of Profile A matches the value of the `Email` field of Profile B.<br>If you choose `MANY_TO_MANY`, the system can match attributes across the sub-types of an attribute type. For example, if the value of the `Email` field of Profile A and the value of `BusinessEmail` field of Profile B matches, the two profiles are matched on the `Email` attribute type. |
| `matchPurpose` | [MatchPurpose](shapes-1.md#matchpurpose) | no |  | An indicator of whether to generate IDs and index the data or not.<br>If you choose `IDENTIFIER_GENERATION`, the process generates IDs and indexes the data.<br>If you choose `INDEXING`, the process indexes the data without generating IDs. |

### RuleCondition

- Kind: structure
- An object that defines the `ruleCondition` and the `ruleName` to use in a matching workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleName` | string | yes | length ..255; pattern `^[a-zA-Z_0-9- ]*$` | A name for the matching rule.<br>For example: `Rule1` |
| `condition` | string | yes | length ..2048 | A statement that specifies the conditions for a matching rule.<br>If your data is accurate, use an Exact matching function: `Exact` or `ExactManyToMany`.<br>If your data has variations in spelling or pronunciation, use a Fuzzy matching function: `Cosine`, `Levenshtein`, or `Soundex`.<br>Use operators if you want to combine (`AND`), separate (`OR`), or group matching functions `(...)`.<br>For example: `(Cosine(a, 10) AND Exact(b, true)) OR ExactManyToMany(c, d)` |

### RuleConditionProperties

- Kind: structure
- The properties of a rule condition that provides the ability to use more complex syntax.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rules` | list<[RuleCondition](shapes-1.md#rulecondition)> | yes | length 1..25 | A list of rule objects, each of which have fields `ruleName` and `condition`. |
| `matchingConfig` | [MatchingConfig](shapes-1.md#matchingconfig) | no |  | An object that contains configuration settings for the matching process. |

### SchemaAttributeType

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `NAME_FIRST` |  |
| `NAME_MIDDLE` |  |
| `NAME_LAST` |  |
| `ADDRESS` |  |
| `ADDRESS_STREET1` |  |
| `ADDRESS_STREET2` |  |
| `ADDRESS_STREET3` |  |
| `ADDRESS_CITY` |  |
| `ADDRESS_STATE` |  |
| `ADDRESS_COUNTRY` |  |
| `ADDRESS_POSTALCODE` |  |
| `PHONE` |  |
| `PHONE_NUMBER` |  |
| `PHONE_COUNTRYCODE` |  |
| `EMAIL_ADDRESS` |  |
| `UNIQUE_ID` |  |
| `DATE` |  |
| `STRING` |  |
| `PROVIDER_ID` |  |
| `IPV4` |  |
| `IPV6` |  |
| `MAID` |  |

### SchemaInputAttribute

- Kind: structure
- A configuration object for defining input data fields in Entity Resolution. The `SchemaInputAttribute` specifies how individual fields in your input data should be processed and matched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldName` | string | yes | length ..255; pattern `^[a-zA-Z_0-9- ]*$` | A string containing the field name. |
| `type` | [SchemaAttributeType](shapes-1.md#schemaattributetype) | yes |  | The type of the attribute, selected from a list of values.<br>LiveRamp supports: `NAME` \| `NAME_FIRST` \| `NAME_MIDDLE` \| `NAME_LAST` \| `ADDRESS` \| `ADDRESS_STREET1` \| `ADDRESS_STREET2` \| `ADDRESS_STREET3` \| `ADDRESS_CITY` \| `ADDRESS_STATE` \| `ADDRESS_COUNTRY` \| `ADDRESS_POSTALCODE` \| `PHONE` \| `PHONE_NUMBER` \| `EMAIL_ADDRESS` \| `UNIQUE_ID` \| `PROVIDER_ID`<br>TransUnion supports: `NAME` \| `NAME_FIRST` \| `NAME_LAST` \| `ADDRESS` \| `ADDRESS_CITY` \| `ADDRESS_STATE` \| `ADDRESS_COUNTRY` \| `ADDRESS_POSTALCODE` \| `PHONE_NUMBER` \| `EMAIL_ADDRESS` \| `UNIQUE_ID` \| `IPV4` \| `IPV6` \| `MAID`<br>Unified ID 2.0 supports: `PHONE_NUMBER` \| `EMAIL_ADDRESS` \| `UNIQUE_ID`<br>Note:<br>Normalization is only supported for `NAME`, `ADDRESS`, `PHONE`, and `EMAIL_ADDRESS`.<br>If you want to normalize `NAME_FIRST`, `NAME_MIDDLE`, and `NAME_LAST`, you must group them by assigning them to the `NAME` `groupName`.<br>If you want to normalize `ADDRESS_STREET1`, `ADDRESS_STREET2`, `ADDRESS_STREET3`, `ADDRESS_CITY`, `ADDRESS_STATE`, `ADDRESS_COUNTRY`, and `ADDRESS_POSTALCODE`, you must group them by assigning them to the `ADDRESS` `groupName`.<br>If you want to normalize `PHONE_NUMBER` and `PHONE_COUNTRYCODE`, you must group them by assigning them to the `PHONE` `groupName`. |
| `groupName` | string | no | length ..255; pattern `^[a-zA-Z_0-9- ]*$` | A string that instructs Entity Resolution to combine several columns into a unified column with the identical attribute type.<br>For example, when working with columns such as `NAME_FIRST`, `NAME_MIDDLE`, and `NAME_LAST`, assigning them a common `groupName` will prompt Entity Resolution to concatenate them into a single value. |
| `matchKey` | string | no | length ..255; pattern `^[a-zA-Z_0-9- ]*$` | A key that allows grouping of multiple input attributes into a unified matching group.<br>For example, consider a scenario where the source table contains various addresses, such as `business_address` and `shipping_address`. By assigning a `matchKey` called `address` to both attributes, Entity Resolution will match records across these fields to create a consolidated matching group.<br>If no `matchKey` is specified for a column, it won't be utilized for matching purposes but will still be included in the output table. |
| `subType` | string | no | length ..255; pattern `^[a-zA-Z_0-9- ]*$` | The subtype of the attribute, selected from a list of values. |
| `hashed` | boolean | no |  | Indicates if the column values are hashed in the schema input.<br>If the value is set to `TRUE`, the column values are hashed.<br>If the value is set to `FALSE`, the column values are cleartext. |

### SchemaMappingSummary

- Kind: structure
- An object containing `schemaName`, `schemaArn`, `createdAt`, `updatedAt`, and `hasWorkflows`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaName` | string | yes | length 1..255; pattern `^[a-zA-Z_0-9-]*$` | The name of the schema. |
| `schemaArn` | string | yes | pattern `^arn:(aws\|aws-us-gov\|aws-cn):entityresolution:[a-z]{2}-[a-z]{1,10}-[0-9]:[0-9]{12}:(schemamapping/[a-zA-Z_0-9-]{1,255})$` | The ARN (Amazon Resource Name) that Entity Resolution generated for the `SchemaMapping`. |
| `createdAt` | timestamp | yes |  | The timestamp of when the `SchemaMapping` was created. |
| `updatedAt` | timestamp | yes |  | The timestamp of when the `SchemaMapping` was last updated. |
| `hasWorkflows` | boolean | yes |  | Specifies whether the schema mapping has been applied to a workflow. |

### ServiceType

- Kind: enum

| Value | Description |
|---|---|
| `ASSIGNMENT` |  |
| `ID_MAPPING` |  |

### StatementEffect

- Kind: enum

| Value | Description |
|---|---|
| `Allow` |  |
| `Deny` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048 |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by Entity Resolution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..2048 |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/entityresolution/service/2018-05-10/entityresolution-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
