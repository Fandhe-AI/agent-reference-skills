---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json
---

# Amazon DataZone operations (datazone) (part 3/5)

## Signature / Usage

Operations of `datazone` (sdkId `DataZone`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetGlossary`, built from the `smithy.api#http` trait; no values or body.

```http
GET /v2/domains/{domainIdentifier}/glossaries/{identifier} HTTP/1.1
```

## Options / Props

### `GetGlossary`

- Gets a business glossary in Amazon DataZone.<br>Prerequisites:<br>- The specified glossary ID must exist and be associated with the given domain.<br>- The caller must have the `datazone:GetGlossary` permission on the domain.
- HTTP: `GET /v2/domains/{domainIdentifier}/glossaries/{identifier}` (success 200)
- CLI: `aws datazone get-glossary`
- boto3: `get_glossary` (client `datazone`)
- IAM actions: `datazone:GetGlossary`
- Read-only

Request (`GetGlossaryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this business glossary exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the business glossary. |

Response (`GetGlossaryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this business glossary exists. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the business glossary. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that owns this business glossary. |
| `name` | string | body | length 1..256; sensitive | The name of the business glossary. |
| `description` | string | body | length ..4096; sensitive | The description of the business glossary. |
| `status` | [GlossaryStatus](shapes-2.md#glossarystatus) | body |  | The status of the business glossary. |
| `createdAt` | timestamp | body |  | The timestamp of when this business glossary was created. |
| `createdBy` | string | body |  | The Amazon DataZone user who created this business glossary. |
| `updatedAt` | timestamp | body |  | The timestamp of when the business glossary was updated. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the business glossary. |
| `usageRestrictions` | list<[GlossaryUsageRestriction](shapes-2.md#glossaryusagerestriction)> | body | length 1..1 | The usage restriction of the restricted glossary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetGlossaryTerm`

- Gets a business glossary term in Amazon DataZone.<br>Prerequisites:<br>- Glossary term with identifier must exist in the domain.<br>- User must have permission on the glossary term.<br>- Domain must be accessible and active.
- HTTP: `GET /v2/domains/{domainIdentifier}/glossary-terms/{identifier}` (success 200)
- CLI: `aws datazone get-glossary-term`
- boto3: `get_glossary_term` (client `datazone`)
- IAM actions: `datazone:GetGlossaryTerm`
- Read-only

Request (`GetGlossaryTermInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this business glossary term exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the business glossary term. |

Response (`GetGlossaryTermOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which this business glossary term exists. |
| `glossaryId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the business glossary to which this term belongs. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the business glossary term. |
| `name` | string | body | length 1..256; sensitive | The name of the business glossary term. |
| `shortDescription` | string | body | length ..1024; sensitive | The short decription of the business glossary term. |
| `longDescription` | string | body | length ..4096; sensitive | The long description of the business glossary term. |
| `termRelations` | [TermRelations](shapes-4.md#termrelations) | body |  | The relations of the business glossary term. |
| `status` | [GlossaryTermStatus](shapes-2.md#glossarytermstatus) | body |  | The status of the business glossary term. |
| `createdAt` | timestamp | body |  | The timestamp of when the business glossary term was created. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the business glossary. |
| `updatedAt` | timestamp | body |  | The timestamp of when the business glossary term was updated. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the business glossary term. |
| `usageRestrictions` | list<[GlossaryUsageRestriction](shapes-2.md#glossaryusagerestriction)> | body | length 1..1 | The usage restriction of a term within a restricted glossary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetGroupProfile`

- Gets a group profile in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/group-profiles/{groupIdentifier}` (success 200)
- CLI: `aws datazone get-group-profile`
- boto3: `get_group_profile` (client `datazone`)
- IAM actions: `datazone:GetGroupProfile`
- Read-only

Request (`GetGroupProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the group profile exists. |
| `groupIdentifier` | string | uri | yes | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  ]+)` | The identifier of the group profile. |

Response (`GetGroupProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the group profile exists. |
| `id` | string | body | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the group profile. |
| `status` | [GroupProfileStatus](shapes-2.md#groupprofilestatus) | body |  | The identifier of the group profile. |
| `groupName` | string | body | length 1..1024; pattern `^[a-zA-Z_0-9+=,.@-]+$`; sensitive | The name of the group for which the specified group profile exists. |
| `rolePrincipalArn` | string | body |  | The ARN of the IAM role principal. This role is associated with the group profile. |
| `rolePrincipalId` | string | body |  | The unique identifier of the IAM role principal. This principal is associated with the group profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetIamPortalLoginUrl`

- Gets the data portal URL for the specified Amazon DataZone domain.
- HTTP: `POST /v2/domains/{domainIdentifier}/get-portal-login-url` (success 200)
- CLI: `aws datazone get-iam-portal-login-url`
- boto3: `get_iam_portal_login_url` (client `datazone`)
- IAM actions: `datazone:GetIamPortalLoginUrl`

Request (`GetIamPortalLoginUrlInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | the ID of the Amazon DataZone domain the data portal of which you want to get. |

Response (`GetIamPortalLoginUrlOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `authCodeUrl` | string | body |  | The data portal URL of the specified Amazon DataZone domain. |
| `userProfileId` | string | body |  | The ID of the user profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetJobRun`

- The details of the job run.
- HTTP: `GET /v2/domains/{domainIdentifier}/jobRuns/{identifier}` (success 200)
- CLI: `aws datazone get-job-run`
- boto3: `get_job_run` (client `datazone`)
- IAM actions: `datazone:GetJobRun`
- Read-only

Request (`GetJobRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the job run. |

Response (`GetJobRunOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain. |
| `id` | string | body |  | The ID of the job run. |
| `jobId` | string | body |  | The ID of the job run. |
| `jobType` | [JobType](shapes-2.md#jobtype) | body |  | The type of the job run. |
| `runMode` | [JobRunMode](shapes-2.md#jobrunmode) | body |  | The mode of the job run. |
| `details` | [JobRunDetails](shapes-2.md#jobrundetails) | body |  | The details of the job run. |
| `status` | [JobRunStatus](shapes-2.md#jobrunstatus) | body |  | The status of the job run. |
| `error` | [JobRunError](shapes-2.md#jobrunerror) | body |  | The error generated if the action is not completed successfully. |
| `createdBy` | string | body |  | The user who created the job run. |
| `createdAt` | timestamp | body |  | The timestamp of when the job run was created. |
| `startTime` | timestamp | body |  | The timestamp of when the job run started. |
| `endTime` | timestamp | body |  | The timestamp of when the job run ended. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetLineageEvent`

- Describes the lineage event.
- HTTP: `GET /v2/domains/{domainIdentifier}/lineage/events/{identifier}` (success 200)
- CLI: `aws datazone get-lineage-event`
- boto3: `get_lineage_event` (client `datazone`)
- IAM actions: `datazone:GetLineageEvent`
- Read-only

Request (`GetLineageEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain. |
| `identifier` | string | uri | yes | pattern `^[a-z0-9]{14}$` | The ID of the lineage event. |

Response (`GetLineageEventOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | header `Domain-Id` | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain. |
| `id` | string | header `Id` | pattern `^[a-z0-9]{14}$` | The ID of the lineage event. |
| `event` | blob | payload | length ..300000; sensitive | The lineage event details. |
| `createdBy` | string | header `Created-By` |  | The user who created the lineage event. |
| `processingStatus` | [LineageEventProcessingStatus](shapes-2.md#lineageeventprocessingstatus) | header `Processing-Status` |  | The progressing status of the lineage event. |
| `eventTime` | timestamp | header `Event-Time` |  | The time of the lineage event. |
| `createdAt` | timestamp | header `Created-At` |  | The timestamp of when the lineage event was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetLineageNode`

- Gets the data lineage node.
- HTTP: `GET /v2/domains/{domainIdentifier}/lineage/nodes/{identifier}` (success 200)
- CLI: `aws datazone get-lineage-node`
- boto3: `get_lineage_node` (client `datazone`)
- IAM actions: `datazone:GetLineageNode`
- Read-only

Request (`GetLineageNodeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which you want to get the data lineage node. |
| `identifier` | string | uri | yes | length 1..2086 | The ID of the data lineage node that you want to get.<br>Both, a lineage node identifier generated by Amazon DataZone and a `sourceIdentifier` of the lineage node are supported. If `sourceIdentifier` is greater than 1800 characters, you can use lineage node identifier generated by Amazon DataZone to get the node details. |
| `eventTimestamp` | timestamp | query `timestamp` | no |  | The event time stamp for which you want to get the data lineage node. |

Response (`GetLineageNodeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you're getting the data lineage node. |
| `name` | string | body |  | The name of the data lineage node. |
| `description` | string | body |  | The description of the data lineage node. |
| `createdAt` | timestamp | body |  | The timestamp at which the data lineage node was created. |
| `createdBy` | string | body |  | The user who created the data lineage node. |
| `updatedAt` | timestamp | body |  | The timestamp at which the data lineage node was updated. |
| `updatedBy` | string | body |  | The user who updated the data lineage node. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data lineage node. |
| `typeName` | string | body |  | The name of the type of the specified data lineage node. |
| `typeRevision` | string | body | length 1..64 | The revision type of the specified data lineage node. |
| `sourceIdentifier` | string | body |  | The source identifier of the data lineage node. |
| `eventTimestamp` | timestamp | body |  | The timestamp of the event described in the data lineage node. |
| `formsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The metadata of the specified data lineage node. |
| `upstreamNodes` | list<[LineageNodeReference](shapes-2.md#lineagenodereference)> | body | length ..100 | The upstream nodes of the specified data lineage node. |
| `downstreamNodes` | list<[LineageNodeReference](shapes-2.md#lineagenodereference)> | body | length ..100 | The downsteam nodes of the specified data lineage node. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetListing`

- Gets a listing (a record of an asset at a given time). If you specify a listing version, only details that are specific to that version are returned.
- HTTP: `GET /v2/domains/{domainIdentifier}/listings/{identifier}` (success 200)
- CLI: `aws datazone get-listing`
- boto3: `get_listing` (client `datazone`)
- IAM actions: `datazone:GetListing`
- Read-only

Request (`GetListingInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the listing. |
| `listingRevision` | string | query `listingRevision` | no | length 1..64; model default `"latest"` | The revision of the listing. |

Response (`GetListingOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the listing. |
| `listingRevision` | string | body | length 1..64 | The revision of a listing. |
| `createdAt` | timestamp | body |  | The timestamp of when the listing was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the listing was updated. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the listing. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the listing. |
| `item` | [ListingItem](shapes-4.md#listingitem) | body |  | The details of a listing. |
| `name` | string | body | length 1..64 | The name of the listing. |
| `description` | string | body | length ..2048; sensitive | The description of the listing. |
| `status` | [ListingStatus](shapes-2.md#listingstatus) | body |  | The status of the listing. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetMetadataGenerationRun`

- Gets a metadata generation run in Amazon DataZone.<br>Prerequisites:<br>- Valid domain and run identifier.<br>- The metadata generation run must exist.<br>- User must have read access to the metadata run.
- HTTP: `GET /v2/domains/{domainIdentifier}/metadata-generation-runs/{identifier}` (success 200)
- CLI: `aws datazone get-metadata-generation-run`
- boto3: `get_metadata_generation_run` (client `datazone`)
- IAM actions: `datazone:GetMetadataGenerationRun`
- Read-only

Request (`GetMetadataGenerationRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain the metadata generation run of which you want to get. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the metadata generation run. |
| `type` | [MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype) | query `type` | no |  | The type of the metadata generation run. |

Response (`GetMetadataGenerationRunOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain the metadata generation run of which you want to get. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the metadata generation run. |
| `target` | [MetadataGenerationRunTarget](shapes-2.md#metadatagenerationruntarget) | body |  | The asset for which you're generating metadata. |
| `status` | [MetadataGenerationRunStatus](shapes-2.md#metadatagenerationrunstatus) | body |  | The status of the metadata generation run. |
| `type` | [MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype) | body | deprecated: This field is going to be deprecated, please use the 'types' field to provide the MetadataGenerationRun types | The type of metadata generation run. |
| `types` | list<[MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype)> | body | length 1..2 | The types of the metadata generation run. |
| `createdAt` | timestamp | body |  | The timestamp of when the metadata generation run was start. |
| `createdBy` | string | body |  | The Amazon DataZone user who started the metadata generation run. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that owns the assets for which you're running metadata generation. |
| `typeStats` | list<[MetadataGenerationRunTypeStat](shapes-2.md#metadatagenerationruntypestat)> | body |  | The type stats included in the metadata generation run output details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetNotebook`

- Gets the details of a [notebook](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/notebooks.html) in Amazon SageMaker Unified Studio.
- HTTP: `GET /v2/domains/{domainIdentifier}/notebooks/{identifier}` (success 200)
- CLI: `aws datazone get-notebook`
- boto3: `get_notebook` (client `datazone`)
- IAM actions: `datazone:GetNotebook`
- Read-only

Request (`GetNotebookInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook. |

Response (`GetNotebookOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook. |
| `name` | string | body | length 1..256; sensitive | The name of the notebook. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `cellOrder` | list<[CellInformation](shapes-1.md#cellinformation)> | body | length 0..200 | The ordered list of cells in the notebook. |
| `status` | [NotebookStatus](shapes-2.md#notebookstatus) | body |  | The status of the notebook. |
| `type` | [NotebookType](shapes-2.md#notebooktype) | body |  | The type of the notebook. |
| `description` | string | body | length ..2048; sensitive | The description of the notebook. |
| `createdAt` | timestamp | body |  | The timestamp of when the notebook was created. |
| `createdBy` | string | body |  | The identifier of the user who created the notebook. |
| `updatedAt` | timestamp | body |  | The timestamp of when the notebook was last updated. |
| `updatedBy` | string | body |  | The identifier of the user who last updated the notebook. |
| `lockedBy` | string | body |  | The identifier of the user who locked the notebook. |
| `lockedAt` | timestamp | body |  | The timestamp of when the notebook was locked. |
| `lockExpiresAt` | timestamp | body |  | The timestamp of when the notebook lock expires. |
| `computeId` | string | body | length ..64 | The identifier of the compute associated with the notebook. |
| `metadata` | map<string, string> | body | length ..50 | The metadata of the notebook. |
| `parameters` | map<string, string> | body | length ..50; sensitive | The sensitive parameters of the notebook. |
| `environmentConfiguration` | [EnvironmentConfig](shapes-3.md#environmentconfig) | body |  | The environment configuration of the notebook. |
| `error` | [NotebookError](shapes-2.md#notebookerror) | body |  | The error details if the notebook is in a failed state. |
| `gitMetadata` | [GitMetadata](shapes-1.md#gitmetadata) | body |  | The Git metadata associated with the notebook. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetNotebookExport`

- Gets the details of a notebook export in Amazon SageMaker Unified Studio.
- HTTP: `GET /v2/domains/{domainIdentifier}/notebook-exports/{identifier}` (success 200)
- CLI: `aws datazone get-notebook-export`
- boto3: `get_notebook_export` (client `datazone`)
- IAM actions: `datazone:GetNotebookExport`
- Read-only

Request (`GetNotebookExportInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook export exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook export. |

Response (`GetNotebookExportOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook export. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook. |
| `notebookId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | body |  | The file format of the notebook export. |
| `status` | [NotebookExportStatus](shapes-2.md#notebookexportstatus) | body |  | The status of the notebook export. |
| `outputLocation` | [OutputLocation](shapes-3.md#outputlocation) | body |  | The output location of the exported notebook in Amazon Simple Storage Service. |
| `error` | [NotebookExportError](shapes-2.md#notebookexporterror) | body |  | The error details if the notebook export failed. |
| `completedAt` | timestamp | body |  | The timestamp of when the notebook export completed. |
| `createdAt` | timestamp | body |  | The timestamp of when the notebook export was started. |
| `createdBy` | string | body |  | The identifier of the user who started the notebook export. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetNotebookRun`

- Gets the details of a [notebook run](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/notebooks.html) in Amazon SageMaker Unified Studio.
- HTTP: `GET /v2/domains/{domainIdentifier}/notebook-runs/{identifier}` (success 200)
- CLI: `aws datazone get-notebook-run`
- boto3: `get_notebook_run` (client `datazone`)
- IAM actions: `datazone:GetNotebookRun`
- Read-only

Request (`GetNotebookRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook run. |

Response (`GetNotebookRunOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook run. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook run. |
| `notebookId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook. |
| `scheduleId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the schedule associated with the notebook run. |
| `status` | [NotebookRunStatus](shapes-2.md#notebookrunstatus) | body |  | The status of the notebook run. |
| `cellOrder` | list<[CellInformation](shapes-1.md#cellinformation)> | body | length 0..200 | The ordered list of cells in the notebook run. |
| `metadata` | map<string, string> | body | length ..50 | The metadata of the notebook run. |
| `parameters` | map<string, string> | body | length ..50; sensitive | The sensitive parameters of the notebook run. |
| `computeConfiguration` | [ComputeConfig](shapes-1.md#computeconfig) | body |  | The compute configuration of the notebook run. |
| `networkConfiguration` | [NetworkConfig](shapes-2.md#networkconfig) | body |  | The network configuration of the notebook run. |
| `timeoutConfiguration` | [TimeoutConfig](shapes-4.md#timeoutconfig) | body |  | The timeout configuration of the notebook run. |
| `environmentConfiguration` | [EnvironmentConfig](shapes-3.md#environmentconfig) | body |  | The environment configuration of the notebook run, including image version and package settings. |
| `storageConfiguration` | [StorageConfig](shapes-3.md#storageconfig) | body |  | The storage configuration of the notebook run, including the Amazon Simple Storage Service path and KMS key ARN. |
| `notificationConfiguration` | [NotificationConfig](shapes-2.md#notificationconfig) | body |  | The notification configuration of the notebook run, including the notebook run states that trigger notifications. |
| `triggerSource` | [TriggerSource](shapes-4.md#triggersource) | body |  | The source that triggered the notebook run. |
| `error` | [NotebookRunError](shapes-2.md#notebookrunerror) | body |  | The error details if the notebook run failed. |
| `createdAt` | timestamp | body |  | The timestamp of when the notebook run was created. |
| `createdBy` | string | body |  | The identifier of the user who created the notebook run. |
| `updatedAt` | timestamp | body |  | The timestamp of when the notebook run was last updated. |
| `updatedBy` | string | body |  | The identifier of the user who last updated the notebook run. |
| `startedAt` | timestamp | body |  | The timestamp of when the notebook run started executing. |
| `completedAt` | timestamp | body |  | The timestamp of when the notebook run completed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetProject`

- Gets a project in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/projects/{identifier}` (success 200)
- CLI: `aws datazone get-project`
- boto3: `get_project` (client `datazone`)
- IAM actions: `datazone:GetProject`
- Read-only

Request (`GetProjectInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the project exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project. |

Response (`GetProjectOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the project exists. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | >The ID of the project. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the project. |
| `description` | string | body | length ..2048; sensitive | The description of the project. |
| `projectStatus` | [ProjectStatus](shapes-3.md#projectstatus) | body |  | The status of the project. |
| `failureReasons` | list<[ProjectDeletionError](shapes-3.md#projectdeletionerror)> | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the project. |
| `createdAt` | timestamp | body |  | The timestamp of when the project was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp of when the project was last updated. |
| `resourceTags` | list<[ResourceTag](shapes-3.md#resourcetag)> | body | length ..25 | The resource tags of the project. |
| `glossaryTerms` | list<string> | body | length 1..20 | The business glossary terms that can be used in the project. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |
| `projectProfileId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project profile of a project. |
| `userParameters` | list<[EnvironmentConfigurationUserParameter](shapes-1.md#environmentconfigurationuserparameter)> | body |  | The user parameters of a project. |
| `environmentDeploymentDetails` | [EnvironmentDeploymentDetails](shapes-2.md#environmentdeploymentdetails) | body |  | The environment deployment status of a project. |
| `projectCategory` | string | body |  | The category of the project. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetProjectProfile`

- The details of the project profile.
- HTTP: `GET /v2/domains/{domainIdentifier}/project-profiles/{identifier}` (success 200)
- CLI: `aws datazone get-project-profile`
- boto3: `get_project_profile` (client `datazone`)
- IAM actions: `datazone:GetProjectProfile`
- Read-only

Request (`GetProjectProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project profile. |

Response (`GetProjectProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain of the project profile. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project profile. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the project profile. |
| `description` | string | body | length ..2048; sensitive | The description of the project profile. |
| `status` | [Status](shapes-3.md#status) | body |  | The status of the project profile. |
| `projectResourceTags` | list<[ResourceTagParameter](shapes-3.md#resourcetagparameter)> | body | length ..25 | The resource tags of the project profile. |
| `allowCustomProjectResourceTags` | boolean | body |  | Specifies whether custom project resource tags are supported. |
| `projectResourceTagsDescription` | string | body | length ..2048; sensitive | Field viewable through the UI that provides a project user with the allowed resource tag specifications. |
| `environmentConfigurations` | list<[EnvironmentConfiguration](shapes-3.md#environmentconfiguration)> | body |  | The environment configurations of the project profile. |
| `createdBy` | string | body |  | The user who created the project profile. |
| `createdAt` | timestamp | body |  | The timestamp of when the project profile was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp of when project profile was last updated. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit of the project profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetRule`

- Gets the details of a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify the required information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment with organizational standards.
- HTTP: `GET /v2/domains/{domainIdentifier}/rules/{identifier}` (success 200)
- CLI: `aws datazone get-rule`
- boto3: `get_rule` (client `datazone`)
- IAM actions: `datazone:GetRule`
- Read-only

Request (`GetRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the `GetRule` action is to be invoked. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the rule. |
| `revision` | string | query `revision` | no | length 1..64 | The revision of the rule. |

Response (`GetRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the rule. |
| `revision` | string | body | length 1..64 | The revision of the rule. |
| `name` | string | body | length 1..256; pattern `^[\w -]+$`; sensitive | The name of the rule. |
| `ruleType` | [RuleType](shapes-3.md#ruletype) | body |  | The type of the rule. |
| `target` | [RuleTarget](shapes-3.md#ruletarget) | body |  | The target of the rule. |
| `action` | [RuleAction](shapes-3.md#ruleaction) | body |  | The action of the rule. |
| `scope` | [RuleScope](shapes-3.md#rulescope) | body |  | The scope of the rule. |
| `detail` | [RuleDetail](shapes-3.md#ruledetail) | body |  | The detail of the rule. |
| `targetType` | [RuleTargetType](shapes-3.md#ruletargettype) | body |  | The target type of the rule. |
| `description` | string | body | length ..2048; sensitive | The description of the rule. |
| `createdAt` | timestamp | body |  | The timestamp at which the rule was created. |
| `updatedAt` | timestamp | body |  | The timestamp at which the rule was last updated. |
| `createdBy` | string | body |  | The user who created the rule. |
| `lastUpdatedBy` | string | body |  | The timestamp at which the rule was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetSubscription`

- Gets a subscription in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/subscriptions/{identifier}` (success 200)
- CLI: `aws datazone get-subscription`
- boto3: `get_subscription` (client `datazone`)
- IAM actions: `datazone:GetSubscription`
- Read-only

Request (`GetSubscriptionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription. |

Response (`GetSubscriptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the subscription. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription exists. |
| `status` | [SubscriptionStatus](shapes-4.md#subscriptionstatus) | body |  | The status of the subscription. |
| `createdAt` | timestamp | body |  | The timestamp of when the subscription was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription was updated. |
| `subscribedPrincipal` | [SubscribedPrincipal](shapes-4.md#subscribedprincipal) | body |  | The principal that owns the subscription. |
| `subscribedListing` | [SubscribedListing](shapes-3.md#subscribedlisting) | body |  | The details of the published asset for which the subscription grant is created. |
| `subscriptionRequestId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription request. |
| `retainPermissions` | boolean | body |  | The retain permissions of the subscription. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The default location in which grants for this subscription are fulfilled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetSubscriptionGrant`

- Gets the subscription grant in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/subscription-grants/{identifier}` (success 200)
- CLI: `aws datazone get-subscription-grant`
- boto3: `get_subscription_grant` (client `datazone`)
- IAM actions: `datazone:GetSubscriptionGrant`
- Read-only

Request (`GetSubscriptionGrantInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription grant exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription grant. |

Response (`GetSubscriptionGrantOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription grant. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the subscription grant. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription grant. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription grant exists. |
| `createdAt` | timestamp | body |  | The timestamp of when the subscription grant is created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription grant was upated. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The environment ID of the subscription grant. |
| `subscriptionTargetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The subscription target ID associated with the subscription grant. |
| `grantedEntity` | [GrantedEntity](shapes-2.md#grantedentity) | body |  | The entity to which the subscription is granted. |
| `status` | [SubscriptionGrantOverallStatus](shapes-3.md#subscriptiongrantoverallstatus) | body |  | The status of the subscription grant. |
| `assets` | list<[SubscribedAsset](shapes-3.md#subscribedasset)> | body |  | The assets for which the subscription grant is created. |
| `subscribedPrincipal` | [SubscribedPrincipal](shapes-4.md#subscribedprincipal) | body |  | The principal that has the subscription grant. |
| `subscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The location in which the subscription grant is fulfilled. |
| `subscriptionId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$`; deprecated: Multiple subscriptions can exist for a single grant | The identifier of the subscription. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetSubscriptionRequestDetails`

- Gets the details of the specified subscription request.
- HTTP: `GET /v2/domains/{domainIdentifier}/subscription-requests/{identifier}` (success 200)
- CLI: `aws datazone get-subscription-request-details`
- boto3: `get_subscription_request_details` (client `datazone`)
- IAM actions: `datazone:GetSubscriptionRequestDetails`
- Read-only

Request (`GetSubscriptionRequestDetailsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which to get the subscription request details. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request the details of which to get. |

Response (`GetSubscriptionRequestDetailsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the subscription request. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription request. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The Amazon DataZone domain of the subscription request. |
| `status` | [SubscriptionRequestStatus](shapes-4.md#subscriptionrequeststatus) | body |  | The status of the subscription request. |
| `createdAt` | timestamp | body |  | The timestamp of when the specified subscription request was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription request was updated. |
| `requestReason` | string | body | length 1..4096; sensitive | The reason for the subscription request. |
| `subscribedPrincipals` | list<[SubscribedPrincipal](shapes-4.md#subscribedprincipal)> | body | length 1..1 | The subscribed principals in the subscription request. |
| `subscribedListings` | list<[SubscribedListing](shapes-3.md#subscribedlisting)> | body | length 1..1 | The subscribed listings in the subscription request. |
| `reviewerId` | string | body |  | The identifier of the Amazon DataZone user who reviewed the subscription request. |
| `decisionComment` | string | body | length 1..4096; sensitive | The decision comment of the subscription request. |
| `existingSubscriptionId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the existing subscription. |
| `metadataForms` | list<[FormOutput](shapes-1.md#formoutput)> | body |  | The metadata forms included in the subscription request. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The default location in which subscription grants for this subscription request are fulfilled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetSubscriptionTarget`

- Gets the subscription target in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}` (success 200)
- CLI: `aws datazone get-subscription-target`
- boto3: `get_subscription_target` (client `datazone`)
- IAM actions: `datazone:GetSubscriptionTarget`
- Read-only

Request (`GetSubscriptionTargetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription target exists. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment associated with the subscription target. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription target. |

Response (`GetSubscriptionTargetOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the subscription target. |
| `authorizedPrincipals` | list<string> | body | length 1..20 | The authorized principals of the subscription target. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the subscription target exists. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project associated with the subscription target. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment associated with the subscription target. |
| `name` | string | body | length 1..256; sensitive | The name of the subscription target. |
| `type` | string | body |  | The type of the subscription target. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the subscription target. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription target. |
| `createdAt` | timestamp | body |  | The timestamp of when the subscription target was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription target was updated. |
| `manageAccessRole` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]*$` | The manage access role with which the subscription target was created. |
| `applicableAssetTypes` | list<string> | body |  | The asset types associated with the subscription target. |
| `subscriptionTargetConfig` | list<[SubscriptionTargetForm](shapes-4.md#subscriptiontargetform)> | body |  | The configuration of teh subscription target. |
| `provider` | string | body |  | The provider of the subscription target. |
| `subscriptionGrantCreationMode` | [SubscriptionGrantCreationMode](shapes-3.md#subscriptiongrantcreationmode) | body |  | Determines the subscription grant creation mode for this target, defining if grants are auto-created upon subscription approval or managed manually. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetTimeSeriesDataPoint`

- Gets the existing data point for the asset.
- HTTP: `GET /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points/{identifier}` (success 200)
- CLI: `aws datazone get-time-series-data-point`
- boto3: `get_time_series_data_point` (client `datazone`)
- IAM actions: `datazone:GetTimeSeriesDataPoint`
- Read-only

Request (`GetTimeSeriesDataPointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain that houses the asset for which you want to get the data point. |
| `entityIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset for which you want to get the data point. |
| `entityType` | [TimeSeriesEntityType](shapes-4.md#timeseriesentitytype) | uri | yes |  | The type of the asset for which you want to get the data point. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data point that you want to get. |
| `formName` | string | query `formName` | yes | length 1..128 | The name of the time series form that houses the data point that you want to get. |

Response (`GetTimeSeriesDataPointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain that houses the asset data point that you want to get. |
| `entityId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset for which you want to get the data point. |
| `entityType` | [TimeSeriesEntityType](shapes-4.md#timeseriesentitytype) | body |  | The type of the asset for which you want to get the data point. |
| `formName` | string | body | length 1..128 | The name of the time series form that houses the data point that you want to get. |
| `form` | [TimeSeriesDataPointFormOutput](shapes-4.md#timeseriesdatapointformoutput) | body |  | The time series form that houses the data point that you want to get. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetUserProfile`

- Gets a user profile in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/user-profiles/{userIdentifier}` (success 200)
- CLI: `aws datazone get-user-profile`
- boto3: `get_user_profile` (client `datazone`)
- IAM actions: `datazone:GetUserProfile`
- Read-only

Request (`GetUserProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | the ID of the Amazon DataZone domain the data portal of which you want to get. |
| `userIdentifier` | string | uri | yes | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|^[a-zA-Z_0-9+=,.@-]+$\|^arn:aws:iam::\d{12}:.+$)` | The identifier of the user for which you want to get the user profile. |
| `type` | [UserProfileType](shapes-4.md#userprofiletype) | query `type` | no |  | The type of the user profile. |
| `sessionName` | string | query `sessionName` | no | length 2..64 | The session name for IAM role sessions. |

Response (`GetUserProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | the identifier of the Amazon DataZone domain of which you want to get the user profile. |
| `id` | string | body | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the user profile. |
| `type` | [UserProfileType](shapes-4.md#userprofiletype) | body |  | The type of the user profile. |
| `status` | [UserProfileStatus](shapes-4.md#userprofilestatus) | body |  | The status of the user profile. |
| `details` | [UserProfileDetails](shapes-4.md#userprofiledetails) | body |  | The user profile details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListAccountPools`

- Lists existing account pools.
- HTTP: `GET /v2/domains/{domainIdentifier}/account-pools` (success 200)
- CLI: `aws datazone list-account-pools`
- boto3: `list_account_pools` (client `datazone`)
- IAM actions: `datazone:ListAccountPools`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAccountPoolsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where exsting account pools are to be listed. |
| `name` | string | query `name` | no | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the account pool to be listed. |
| `sortBy` | [SortFieldAccountPool](shapes-3.md#sortfieldaccountpool) | query `sortBy` | no |  | The sort by mechanism in which the existing account pools are to be listed. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The sort order in which the existing account pools are to be listed. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of account pools is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of account pools, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListAccountPools to list the next set of account pools. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of account pools to return in a single call to ListAccountPools. When the number of account pools to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListAccountPools to list the next set of account pools. |

Response (`ListAccountPoolsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AccountPoolSummary](shapes-3.md#accountpoolsummary)> | body |  | The results of the ListAccountPools operation. |
| `nextToken` | string | body | length 1..8192 | When the number of account pools is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of account pools, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListAccountPools to list the next set of account pools. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListAccountsInAccountPool`

- Lists the accounts in the specified account pool.
- HTTP: `GET /v2/domains/{domainIdentifier}/account-pools/{identifier}/accounts` (success 200)
- CLI: `aws datazone list-accounts-in-account-pool`
- boto3: `list_accounts_in_account_pool` (client `datazone`)
- IAM actions: `datazone:ListAccountsInAccountPool`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAccountsInAccountPoolInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which the accounts in the specified account pool are to be listed. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the account pool whose accounts are to be listed. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of accounts is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of accounts, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListAccountsInAccountPool to list the next set of accounts. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of accounts to return in a single call to ListAccountsInAccountPool. When the number of accounts to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListAccountsInAccountPool to list the next set of accounts. |

Response (`ListAccountsInAccountPoolOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AccountInfo](shapes-1.md#accountinfo)> | body | length 1..25 | The results of the ListAccountsInAccountPool operation. |
| `nextToken` | string | body | length 1..8192 | When the number of accounts is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of accounts, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListAccountsInAccountPool to list the next set of accounts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListAssetFilters`

- Lists asset filters.<br>Prerequisites:<br>- A valid domain and asset must exist.<br>- The asset must have at least one filter created to return results.
- HTTP: `GET /v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters` (success 200)
- CLI: `aws datazone list-asset-filters`
- boto3: `list_asset_filters` (client `datazone`)
- IAM actions: `datazone:ListAssetFilters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAssetFiltersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to list asset filters. |
| `assetIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data asset. |
| `status` | [FilterStatus](shapes-1.md#filterstatus) | query `status` | no |  | The status of the asset filter. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of asset filters is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of asset filters, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListAssetFilters` to list the next set of asset filters. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of asset filters to return in a single call to `ListAssetFilters`. When the number of asset filters to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListAssetFilters` to list the next set of asset filters. |

Response (`ListAssetFiltersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AssetFilterSummary](shapes-1.md#assetfiltersummary)> | body |  | The results of the `ListAssetFilters` action. |
| `nextToken` | string | body | length 1..8192 | When the number of asset filters is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of asset filters, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListAssetFilters` to list the next set of asset filters. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListAssetRevisions`

- Lists the revisions for the asset.<br>Prerequisites:<br>- The asset must exist in the domain.<br>- There must be at least one revision of the asset (which happens automatically after creation).<br>- The domain must be valid and active.<br>- User must have permissions on the asset and domain.
- HTTP: `GET /v2/domains/{domainIdentifier}/assets/{identifier}/revisions` (success 200)
- CLI: `aws datazone list-asset-revisions`
- boto3: `list_asset_revisions` (client `datazone`)
- IAM actions: `datazone:ListAssetRevisions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAssetRevisionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the domain. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the asset. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of revisions is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of revisions, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListAssetRevisions` to list the next set of revisions. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of revisions to return in a single call to `ListAssetRevisions`. When the number of revisions to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListAssetRevisions` to list the next set of revisions. |

Response (`ListAssetRevisionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AssetRevision](shapes-1.md#assetrevision)> | body |  | The results of the `ListAssetRevisions` action. |
| `nextToken` | string | body | length 1..8192 | When the number of revisions is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of revisions, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListAssetRevisions` to list the next set of revisions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListConnections`

- Lists connections. In Amazon DataZone, a connection enables you to connect your resources (domains, projects, and environments) to external resources and services.
- HTTP: `GET /v2/domains/{domainIdentifier}/connections` (success 200)
- CLI: `aws datazone list-connections`
- boto3: `list_connections` (client `datazone`)
- IAM actions: `datazone:ListConnections`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListConnectionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to list connections. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of connections to return in a single call to ListConnections. When the number of connections to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListConnections to list the next set of connections. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of connections is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of connections, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListConnections to list the next set of connections. |
| `sortBy` | [SortFieldConnection](shapes-3.md#sortfieldconnection) | query `sortBy` | no |  | Specifies how you want to sort the listed connections. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies the sort order for the listed connections. |
| `name` | string | query `name` | no | length ..64 | The name of the connection. |
| `environmentIdentifier` | string | query `environmentIdentifier` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment where you want to list connections. |
| `projectIdentifier` | string | query `projectIdentifier` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project where you want to list connections. |
| `type` | [ConnectionType](shapes-1.md#connectiontype) | query `type` | no |  | The type of connection. |
| `scope` | [ConnectionScope](shapes-1.md#connectionscope) | query `scope` | no |  | The scope of the connection. |

Response (`ListConnectionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ConnectionSummary](shapes-4.md#connectionsummary)> | body |  | The results of the ListConnections action. |
| `nextToken` | string | body | length 1..8192 | When the number of connections is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of connections, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListConnections to list the next set of connections. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListDataProductRevisions`

- Lists data product revisions.<br>Prerequisites:<br>- The data product ID must exist within the domain.<br>- User must have view permissions on the data product.<br>- The domain must be in a valid and accessible state.
- HTTP: `GET /v2/domains/{domainIdentifier}/data-products/{identifier}/revisions` (success 200)
- CLI: `aws datazone list-data-product-revisions`
- boto3: `list_data_product_revisions` (client `datazone`)
- IAM actions: `datazone:ListDataProductRevisions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDataProductRevisionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain of the data product revisions that you want to list. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product revision. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of asset filters to return in a single call to `ListDataProductRevisions`. When the number of data product revisions to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListDataProductRevisions` to list the next set of data product revisions. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of data product revisions is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of data product revisions, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListDataProductRevisions` to list the next set of data product revisions. |

Response (`ListDataProductRevisionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DataProductRevision](shapes-1.md#dataproductrevision)> | body |  | The results of the `ListDataProductRevisions` action. |
| `nextToken` | string | body | length 1..8192 | When the number of data product revisions is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of data product revisions, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListDataProductRevisions` to list the next set of data product revisions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListDataSourceRunActivities`

- Lists data source run activities.
- HTTP: `GET /v2/domains/{domainIdentifier}/data-source-runs/{identifier}/activities` (success 200)
- CLI: `aws datazone list-data-source-run-activities`
- boto3: `list_data_source_run_activities` (client `datazone`)
- IAM actions: `datazone:ListDataSourceRunActivities`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDataSourceRunActivitiesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which to list data source run activities. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source run. |
| `status` | [DataAssetActivityStatus](shapes-1.md#dataassetactivitystatus) | query `status` | no |  | The status of the data source run. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of activities is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of activities, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListDataSourceRunActivities` to list the next set of activities. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of activities to return in a single call to `ListDataSourceRunActivities`. When the number of activities to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListDataSourceRunActivities` to list the next set of activities. |

Response (`ListDataSourceRunActivitiesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DataSourceRunActivity](shapes-2.md#datasourcerunactivity)> | body |  | The results of the `ListDataSourceRunActivities` action. |
| `nextToken` | string | body | length 1..8192 | When the number of activities is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of activities, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListDataSourceRunActivities` to list the next set of activities. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListDataSourceRuns`

- Lists data source runs in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/data-sources/{dataSourceIdentifier}/runs` (success 200)
- CLI: `aws datazone list-data-source-runs`
- boto3: `list_data_source_runs` (client `datazone`)
- IAM actions: `datazone:ListDataSourceRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDataSourceRunsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which to invoke the `ListDataSourceRuns` action. |
| `dataSourceIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source. |
| `status` | [DataSourceRunStatus](shapes-1.md#datasourcerunstatus) | query `status` | no |  | The status of the data source. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of runs is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of runs, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListDataSourceRuns` to list the next set of runs. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of runs to return in a single call to `ListDataSourceRuns`. When the number of runs to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListDataSourceRuns` to list the next set of runs. |

Response (`ListDataSourceRunsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DataSourceRunSummary](shapes-3.md#datasourcerunsummary)> | body |  | The results of the `ListDataSourceRuns` action. |
| `nextToken` | string | body | length 1..8192 | When the number of runs is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of runs, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListDataSourceRuns` to list the next set of runs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListDataSources`

- Lists data sources in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/data-sources` (success 200)
- CLI: `aws datazone list-data-sources`
- boto3: `list_data_sources` (client `datazone`)
- IAM actions: `datazone:ListDataSources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDataSourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which to list the data sources. |
| `projectIdentifier` | string | query `projectIdentifier` | yes |  | The identifier of the project in which to list data sources. |
| `environmentIdentifier` | string | query `environmentIdentifier` | no |  | The identifier of the environment in which to list the data sources. |
| `connectionIdentifier` | string | query `connectionIdentifier` | no |  | The ID of the connection. |
| `type` | string | query `type` | no | length 1..256 | The type of the data source. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | query `status` | no |  | The status of the data source. |
| `name` | string | query `name` | no | length 1..256; sensitive | The name of the data source. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of data sources is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of data sources, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListDataSources` to list the next set of data sources. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of data sources to return in a single call to `ListDataSources`. When the number of data sources to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListDataSources` to list the next set of data sources. |

Response (`ListDataSourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DataSourceSummary](shapes-4.md#datasourcesummary)> | body |  | The results of the `ListDataSources` action. |
| `nextToken` | string | body | length 1..8192 | When the number of data sources is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of data sources, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListDataSources` to list the next set of data sources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListDesignations`

- Lists the designations in a domain. The response returns system-managed designations first, followed by user-created designations in alphabetical order by name. Results are paginated. Use `nextToken` to retrieve additional pages of results.
- HTTP: `GET /v2/domains/{domainIdentifier}/designations` (success 200)
- CLI: `aws datazone list-designations`
- boto3: `list_designations` (client `datazone`)
- IAM actions: `datazone:ListDesignations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDesignationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain that contains the designations to list. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | If the results exceed the value of `MaxResults`, the previous call returns a pagination token. Specify this token in a subsequent call to `ListDesignations` to retrieve the next set of results. If not specified, the operation returns the first page of results. |
| `maxResults` | integer | query `maxResults` | no | range 10..50; model default `20` | The maximum number of designations to return in a single call to `ListDesignations`. If the number of designations exceeds `MaxResults`, the response includes a `NextToken` value. Use that token in a subsequent call to `ListDesignations` to retrieve the next set of designations. The default value is 20. |

Response (`ListDesignationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DesignationSummary](shapes-1.md#designationsummary)> | body |  | The designation summaries that `ListDesignations` returned. Each item contains summary information about a designation in the domain. |
| `nextToken` | string | body | length 1..8192 | A pagination token that indicates that more results are available. Pass this token to a subsequent call to `ListDesignations` to retrieve the next page of results. If there are no more results, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListDomainUnitsForParent`

- Lists child domain units for the specified parent domain unit.
- HTTP: `GET /v2/domains/{domainIdentifier}/domain-units` (success 200)
- CLI: `aws datazone list-domain-units-for-parent`
- boto3: `list_domain_units_for_parent` (client `datazone`)
- IAM actions: `datazone:ListDomainUnitsForParent`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDomainUnitsForParentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which you want to list domain units for a parent domain unit. |
| `parentDomainUnitIdentifier` | string | query `parentDomainUnitIdentifier` | yes | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the parent domain unit. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of domain units to return in a single call to ListDomainUnitsForParent. When the number of domain units to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListDomainUnitsForParent to list the next set of domain units. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of domain units is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of domain units, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListDomainUnitsForParent to list the next set of domain units. |

Response (`ListDomainUnitsForParentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DomainUnitSummary](shapes-1.md#domainunitsummary)> | body |  | The results returned by this action. |
| `nextToken` | string | body | length 1..8192 | When the number of domain units is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of domain units, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListDomainUnitsForParent to list the next set of domain units. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListDomains`

- Lists Amazon DataZone domains.
- HTTP: `GET /v2/domains` (success 200)
- CLI: `aws datazone list-domains`
- boto3: `list_domains` (client `datazone`)
- IAM actions: `datazone:ListDomains`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDomainsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `status` | [DomainStatus](shapes-1.md#domainstatus) | query `status` | no |  | The status of the data source. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of domains to return in a single call to `ListDomains`. When the number of domains to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListDomains` to list the next set of domains. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of domains is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of domains, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListDomains` to list the next set of domains. |

Response (`ListDomainsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DomainSummary](shapes-1.md#domainsummary)> | body |  | The results of the `ListDomains` action. |
| `nextToken` | string | body | length 1..8192 | When the number of domains is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of domains, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListDomains` to list the next set of domains. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListEntityOwners`

- Lists the entity (domain units) owners.
- HTTP: `GET /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/owners` (success 200)
- CLI: `aws datazone list-entity-owners`
- boto3: `list_entity_owners` (client `datazone`)
- IAM actions: `datazone:ListEntityOwners`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `owners`
- Read-only

Request (`ListEntityOwnersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to list entity owners. |
| `entityType` | [DataZoneEntityType](shapes-1.md#datazoneentitytype) | uri | yes |  | The type of the entity that you want to list. |
| `entityIdentifier` | string | uri | yes |  | The ID of the entity that you want to list. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of entities to return in a single call to `ListEntityOwners`. When the number of entities to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListEntityOwners` to list the next set of entities. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of entities is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of entities, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEntityOwners` to list the next set of entities. |

Response (`ListEntityOwnersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `owners` | list<[OwnerPropertiesOutput](shapes-2.md#ownerpropertiesoutput)> | body |  | The owners of the entity. |
| `nextToken` | string | body | length 1..8192 | When the number of entities is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of entities, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEntityOwners` to list the next set of entities. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListEnvironmentActions`

- Lists existing environment actions.
- HTTP: `GET /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions` (success 200)
- CLI: `aws datazone list-environment-actions`
- boto3: `list_environment_actions` (client `datazone`)
- IAM actions: `datazone:ListEnvironmentActions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListEnvironmentActionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the environment actions are listed. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the envrironment whose environment actions are listed. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of environment actions is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of environment actions, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEnvironmentActions` to list the next set of environment actions. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of environment actions to return in a single call to `ListEnvironmentActions`. When the number of environment actions to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListEnvironmentActions` to list the next set of environment actions. |

Response (`ListEnvironmentActionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[EnvironmentActionSummary](shapes-1.md#environmentactionsummary)> | body |  | The results of `ListEnvironmentActions`. |
| `nextToken` | string | body | length 1..8192 | When the number of environment actions is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of environment actions, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEnvironmentActions` to list the next set of environment actions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListEnvironmentBlueprintConfigurations`

- Lists blueprint configurations for a Amazon DataZone environment.
- HTTP: `GET /v2/domains/{domainIdentifier}/environment-blueprint-configurations` (success 200)
- CLI: `aws datazone list-environment-blueprint-configurations`
- boto3: `list_environment_blueprint_configurations` (client `datazone`)
- IAM actions: `datazone:ListEnvironmentBlueprintConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListEnvironmentBlueprintConfigurationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of blueprint configurations to return in a single call to `ListEnvironmentBlueprintConfigurations`. When the number of configurations to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListEnvironmentBlueprintConfigurations` to list the next set of configurations. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of blueprint configurations is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of configurations, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEnvironmentBlueprintConfigurations` to list the next set of configurations. |

Response (`ListEnvironmentBlueprintConfigurationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[EnvironmentBlueprintConfigurationItem](shapes-3.md#environmentblueprintconfigurationitem)> | body |  | The results of the `ListEnvironmentBlueprintConfigurations` action. |
| `nextToken` | string | body | length 1..8192 | When the number of blueprint configurations is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of configurations, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEnvironmentBlueprintConfigurations` to list the next set of configurations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListEnvironmentBlueprints`

- Lists blueprints in an Amazon DataZone environment.
- HTTP: `GET /v2/domains/{domainIdentifier}/environment-blueprints` (success 200)
- CLI: `aws datazone list-environment-blueprints`
- boto3: `list_environment_blueprints` (client `datazone`)
- IAM actions: `datazone:ListEnvironmentBlueprints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListEnvironmentBlueprintsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of blueprints to return in a single call to `ListEnvironmentBlueprints`. When the number of blueprints to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListEnvironmentBlueprints` to list the next set of blueprints. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of blueprints in the environment is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of blueprints in the environment, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEnvironmentBlueprints`to list the next set of blueprints. |
| `name` | string | query `name` | no | length 1..64; pattern `^[\w -]+$` | The name of the Amazon DataZone environment. |
| `managed` | boolean | query `managed` | no |  | Specifies whether the environment blueprint is managed by Amazon DataZone. |

Response (`ListEnvironmentBlueprintsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[EnvironmentBlueprintSummary](shapes-3.md#environmentblueprintsummary)> | body |  | The results of the `ListEnvironmentBlueprints` action. |
| `nextToken` | string | body | length 1..8192 | When the number of blueprints in the environment is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of blueprints in the environment, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEnvironmentBlueprints`to list the next set of blueprints. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListEnvironmentProfiles`

- Lists Amazon DataZone environment profiles.
- HTTP: `GET /v2/domains/{domainIdentifier}/environment-profiles` (success 200)
- CLI: `aws datazone list-environment-profiles`
- boto3: `list_environment_profiles` (client `datazone`)
- IAM actions: `datazone:ListEnvironmentProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListEnvironmentProfilesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `awsAccountId` | string | query `awsAccountId` | no | pattern `^\d{12}$` | The identifier of the Amazon Web Services account where you want to list environment profiles. |
| `awsAccountRegion` | string | query `awsAccountRegion` | no | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services region where you want to list environment profiles. |
| `environmentBlueprintIdentifier` | string | query `environmentBlueprintIdentifier` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the blueprint that was used to create the environment profiles that you want to list. |
| `projectIdentifier` | string | query `projectIdentifier` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone project. |
| `name` | string | query `name` | no | length 1..64; pattern `^[\w -]+$`; sensitive |  |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of environment profiles is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of environment profiles, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEnvironmentProfiles` to list the next set of environment profiles. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of environment profiles to return in a single call to `ListEnvironmentProfiles`. When the number of environment profiles to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListEnvironmentProfiles` to list the next set of environment profiles. |

Response (`ListEnvironmentProfilesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[EnvironmentProfileSummary](shapes-1.md#environmentprofilesummary)> | body |  | The results of the `ListEnvironmentProfiles` action. |
| `nextToken` | string | body | length 1..8192 | When the number of environment profiles is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of environment profiles, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEnvironmentProfiles` to list the next set of environment profiles. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListEnvironments`

- Lists Amazon DataZone environments.
- HTTP: `GET /v2/domains/{domainIdentifier}/environments` (success 200)
- CLI: `aws datazone list-environments`
- boto3: `list_environments` (client `datazone`)
- IAM actions: `datazone:ListEnvironments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListEnvironmentsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `awsAccountId` | string | query `awsAccountId` | no | pattern `^\d{12}$` | The identifier of the Amazon Web Services account where you want to list environments. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | query `status` | no |  | The status of the environments that you want to list. |
| `awsAccountRegion` | string | query `awsAccountRegion` | no | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services region where you want to list environments. |
| `projectIdentifier` | string | query `projectIdentifier` | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone project. |
| `environmentProfileIdentifier` | string | query `environmentProfileIdentifier` | no | pattern `^[a-zA-Z0-9_-]{0,36}$` | The identifier of the environment profile. |
| `environmentBlueprintIdentifier` | string | query `environmentBlueprintIdentifier` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone blueprint. |
| `provider` | string | query `provider` | no |  | The provider of the environment. |
| `name` | string | query `name` | no |  | The name of the environment. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of environments to return in a single call to `ListEnvironments`. When the number of environments to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListEnvironments` to list the next set of environments. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of environments is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of environments, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEnvironments` to list the next set of environments. |

Response (`ListEnvironmentsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[EnvironmentSummary](shapes-1.md#environmentsummary)> | body |  | The results of the `ListEnvironments` action. |
| `nextToken` | string | body | length 1..8192 | When the number of environments is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of environments, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListEnvironments` to list the next set of environments. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListJobRuns`

- Lists job runs.
- HTTP: `GET /v2/domains/{domainIdentifier}/jobs/{jobIdentifier}/runs` (success 200)
- CLI: `aws datazone list-job-runs`
- boto3: `list_job_runs` (client `datazone`)
- IAM actions: `datazone:ListJobRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListJobRunsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to list job runs. |
| `jobIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the job run. |
| `status` | [JobRunStatus](shapes-2.md#jobrunstatus) | query `status` | no |  | The status of a job run. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies the order in which job runs are to be sorted. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of job runs is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of job runs, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListJobRuns to list the next set of job runs. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of job runs to return in a single call to ListJobRuns. When the number of job runs to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListJobRuns to list the next set of job runs. |

Response (`ListJobRunsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[JobRunSummary](shapes-2.md#jobrunsummary)> | body |  | The results of the ListJobRuns action. |
| `nextToken` | string | body | length 1..8192 | When the number of job runs is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of job runs, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListJobRuns to list the next set of job runs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListLineageEvents`

- Lists lineage events.
- HTTP: `GET /v2/domains/{domainIdentifier}/lineage/events` (success 200)
- CLI: `aws datazone list-lineage-events`
- boto3: `list_lineage_events` (client `datazone`)
- IAM actions: `datazone:ListLineageEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListLineageEventsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to list lineage events. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of lineage events to return in a single call to ListLineageEvents. When the number of lineage events to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListLineageEvents to list the next set of lineage events. |
| `timestampAfter` | timestamp | query `timestampAfter` | no |  | The after timestamp of a lineage event. |
| `timestampBefore` | timestamp | query `timestampBefore` | no |  | The before timestamp of a lineage event. |
| `processingStatus` | [LineageEventProcessingStatus](shapes-2.md#lineageeventprocessingstatus) | query `processingStatus` | no |  | The processing status of a lineage event. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The sort order of the lineage events. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of lineage events is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of lineage events, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageEvents to list the next set of lineage events. |

Response (`ListLineageEventsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[LineageEventSummary](shapes-2.md#lineageeventsummary)> | body |  | The results of the ListLineageEvents action. |
| `nextToken` | string | body | length 1..8192 | When the number of lineage events is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of lineage events, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageEvents to list the next set of lineage events. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListLineageNodeHistory`

- Lists the history of the specified data lineage node.
- HTTP: `GET /v2/domains/{domainIdentifier}/lineage/nodes/{identifier}/history` (success 200)
- CLI: `aws datazone list-lineage-node-history`
- boto3: `list_lineage_node_history` (client `datazone`)
- IAM actions: `datazone:ListLineageNodeHistory`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `nodes`
- Read-only

Request (`ListLineageNodeHistoryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to list the history of the specified data lineage node. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of history items to return in a single call to ListLineageNodeHistory. When the number of memberships to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListLineageNodeHistory to list the next set of items. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of history items is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of items, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageNodeHistory to list the next set of items. |
| `identifier` | string | uri | yes | length 1..2086 | The ID of the data lineage node whose history you want to list. |
| `direction` | [EdgeDirection](shapes-1.md#edgedirection) | query `direction` | no |  | The direction of the data lineage node refers to the lineage node having neighbors in that direction. For example, if direction is `UPSTREAM`, the `ListLineageNodeHistory` API responds with historical versions with upstream neighbors only. |
| `eventTimestampGTE` | timestamp | query `timestampGTE` | no |  | Specifies whether the action is to return data lineage node history from the time after the event timestamp. |
| `eventTimestampLTE` | timestamp | query `timestampLTE` | no |  | Specifies whether the action is to return data lineage node history from the time prior of the event timestamp. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The order by which you want data lineage node history to be sorted. |

Response (`ListLineageNodeHistoryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nodes` | list<[LineageNodeSummary](shapes-2.md#lineagenodesummary)> | body |  | The nodes returned by the ListLineageNodeHistory action. |
| `nextToken` | string | body | length 1..8192 | When the number of history items is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of items, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageNodeHistory to list the next set of items. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListMetadataGenerationRuns`

- Lists all metadata generation runs.<br>Metadata generation runs represent automated processes that leverage AI/ML capabilities to create or enhance asset metadata at scale. This feature helps organizations maintain comprehensive and consistent metadata across large numbers of assets without manual intervention. It can automatically generate business descriptions, tags, and other metadata elements, significantly reducing the time and effort required for metadata management while improving consistency and completeness.<br>Prerequisites:<br>- Valid domain identifier.<br>- User must have access to metadata generation runs in the domain.
- HTTP: `GET /v2/domains/{domainIdentifier}/metadata-generation-runs` (success 200)
- CLI: `aws datazone list-metadata-generation-runs`
- boto3: `list_metadata_generation_runs` (client `datazone`)
- IAM actions: `datazone:ListMetadataGenerationRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListMetadataGenerationRunsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where you want to list metadata generation runs. |
| `status` | [MetadataGenerationRunStatus](shapes-2.md#metadatagenerationrunstatus) | query `status` | no |  | The status of the metadata generation runs. |
| `type` | [MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype) | query `type` | no |  | The type of the metadata generation runs. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of metadata generation runs is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of metadata generation runs, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListMetadataGenerationRuns to list the next set of revisions. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of metadata generation runs to return in a single call to ListMetadataGenerationRuns. When the number of metadata generation runs to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListMetadataGenerationRuns to list the next set of revisions. |
| `targetIdentifier` | string | query `targetIdentifier` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The target ID for which you want to list metadata generation runs. |

Response (`ListMetadataGenerationRunsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[MetadataGenerationRunItem](shapes-2.md#metadatagenerationrunitem)> | body |  | The results of the ListMetadataGenerationRuns action. |
| `nextToken` | string | body | length 1..8192 | When the number of metadata generation runs is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of metadata generation runs, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListMetadataGenerationRuns to list the next set of revisions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListNotebookRuns`

- Lists [notebook runs](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/notebooks.html) in Amazon SageMaker Unified Studio.
- HTTP: `GET /v2/domains/{domainIdentifier}/notebook-runs` (success 200)
- CLI: `aws datazone list-notebook-runs`
- boto3: `list_notebook_runs` (client `datazone`)
- IAM actions: `datazone:ListNotebookRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListNotebookRunsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which to list notebook runs. |
| `owningProjectIdentifier` | string | query `owningProjectIdentifier` | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook runs. |
| `notebookIdentifier` | string | query `notebookIdentifier` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook to filter runs by. |
| `status` | [NotebookRunStatus](shapes-2.md#notebookrunstatus) | query `status` | no |  | The status to filter notebook runs by. |
| `scheduleIdentifier` | string | query `scheduleIdentifier` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the schedule to filter notebook runs by. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of notebook runs to return in a single call. When the number of notebook runs exceeds the value of `MaxResults`, the response contains a `NextToken` value. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The sort order for the results. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of notebook runs is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of notebook runs, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListNotebookRuns` to list the next set of notebook runs. |

Response (`ListNotebookRunsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[NotebookRunSummary](shapes-4.md#notebookrunsummary)> | body |  | The results of the `ListNotebookRuns` action. |
| `nextToken` | string | body | length 1..8192 | When the number of notebook runs is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of notebook runs, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListNotebookRuns` to list the next set of notebook runs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListNotebooks`

- Lists [notebooks](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/notebooks.html) in Amazon SageMaker Unified Studio.
- HTTP: `GET /v2/domains/{domainIdentifier}/notebooks` (success 200)
- CLI: `aws datazone list-notebooks`
- boto3: `list_notebooks` (client `datazone`)
- IAM actions: `datazone:ListNotebooks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListNotebooksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which to list notebooks. |
| `owningProjectIdentifier` | string | query `owningProjectIdentifier` | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebooks. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of notebooks to return in a single call. When the number of notebooks exceeds the value of `MaxResults`, the response contains a `NextToken` value. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The sort order for the results. |
| `sortBy` | [SortKey](shapes-3.md#sortkey) | query `sortBy` | no |  | The field to sort the results by. |
| `status` | [NotebookStatus](shapes-2.md#notebookstatus) | query `status` | no |  | The status to filter notebooks by. |
| `type` | [NotebookType](shapes-2.md#notebooktype) | query `type` | no |  | The type to filter notebooks by. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of notebooks is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of notebooks, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListNotebooks` to list the next set of notebooks. |

Response (`ListNotebooksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[NotebookSummary](shapes-2.md#notebooksummary)> | body |  | The results of the `ListNotebooks` action. |
| `nextToken` | string | body | length 1..8192 | When the number of notebooks is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of notebooks, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListNotebooks` to list the next set of notebooks. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `GetMetadataGenerationRun`: `type` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is going to be deprecated, please use the 'types' field to provide the MetadataGenerationRun types", since "2025-11-21").
- Deprecated: output members of the operation `GetSubscriptionGrant`: `subscriptionId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Multiple subscriptions can exist for a single grant").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datazone.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/datazone/2018-05-10/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/datazone/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
