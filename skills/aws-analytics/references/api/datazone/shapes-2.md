---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json
---

# Amazon DataZone data types (datazone) (part 2/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `datazone`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json#L24259-L24269 (shape `GlossaryUsageRestriction`, lines 24259-24269 of the model file, verbatim):

```json
    "com.amazonaws.datazone#GlossaryUsageRestriction": {
      "type": "enum",
      "members": {
        "ASSET_GOVERNED_TERMS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ASSET_GOVERNED_TERMS"
          }
        }
      }
    },
```

## Options / Props

### AssetListingDetails

- Kind: structure
- The details of an asset published in an Amazon DataZone catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `listingId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of an asset published in an Amazon DataZone catalog. |
| `listingStatus` | [ListingStatus](shapes-2.md#listingstatus) | yes |  | The status of an asset published in an Amazon DataZone catalog. |

### AuthenticationConfiguration

- Kind: structure
- The authentication configuration of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | The authentication type of a connection. |
| `secretArn` | string | no | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:secretsmanager:.*$` | The secret ARN of a connection. |
| `oAuth2Properties` | [OAuth2Properties](shapes-2.md#oauth2properties) | no |  | The oAuth2 properties of a connection. |

### AuthenticationConfigurationInput

- Kind: structure
- The authentication configuration of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | The authentication type of a connection. |
| `oAuth2Properties` | [OAuth2Properties](shapes-2.md#oauth2properties) | no |  | The oAuth2 properties of a connection. |
| `secretArn` | string | no | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:secretsmanager:.*$` | The secret ARN of a connection. |
| `kmsKeyArn` | string | no | pattern `^$\|arn:aws[a-z0-9-]*:kms:.*$` | The KMS key ARN of a connection. |
| `basicAuthenticationCredentials` | [BasicAuthenticationCredentials](shapes-1.md#basicauthenticationcredentials) | no | sensitive | The basic authentication credentials of a connection. |
| `customAuthenticationCredentials` | map<string, string> | no | sensitive | The custom authentication credentials of a connection. |

### AuthenticationConfigurationPatch

- Kind: structure
- The authentication configuration patch of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | no | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:secretsmanager:.*$` | The secret ARN of a connection. |
| `basicAuthenticationCredentials` | [BasicAuthenticationCredentials](shapes-1.md#basicauthenticationcredentials) | no | sensitive | The basic authentication credentials of a connection. |
| `oAuth2Properties` | [OAuth2PropertiesPatch](shapes-2.md#oauth2propertiespatch) | no |  | The OAuth2 properties, such as the client application, grant type, and token URL, that you want to update for a connection. Only the properties that you specify are updated; the connection keeps its existing values for the properties that you omit. |

### ConnectivityPropertiesPatch

- Kind: structure
- Contains the connectivity settings to update on an existing connection. Include only the fields you want to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length ..2048; pattern `^[\S\s]*$` | A description of the connectivity properties update. |
| `connectionProperties` | map<string, string> | no |  | The connection properties to update. |
| `authenticationConfiguration` | [AuthenticationConfigurationPatch](shapes-2.md#authenticationconfigurationpatch) | no |  | The authentication settings to update. |

### DataProductListing

- Kind: structure
- The data product listing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataProductId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product listing. |
| `dataProductRevision` | string | no | length 1..64 | The revision of the data product listing. |
| `createdAt` | timestamp | no |  | The timestamp at which the data product listing was created. |
| `forms` | string | no |  | The metadata forms of the data product listing. |
| `glossaryTerms` | list<[DetailedGlossaryTerm](shapes-1.md#detailedglossaryterm)> | no |  | The glossary terms of the data product listing. |
| `owningProjectId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the owning project of the data product listing. |
| `items` | list<[ListingSummary](shapes-2.md#listingsummary)> | no |  | The data assets of the data product listing. |

### DataSourceRunActivity

- Kind: structure
- The activity details of the data source run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `database` | string | yes | length 1..256; sensitive | The database included in the data source run activity. |
| `dataSourceRunId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source for the data source run activity. |
| `technicalName` | string | yes | length 1..256; sensitive | The technical name included in the data source run activity. |
| `dataAssetStatus` | [DataAssetActivityStatus](shapes-1.md#dataassetactivitystatus) | yes |  | The status of the asset included in the data source run activity. |
| `projectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The project ID included in the data source run activity. |
| `dataAssetId` | string | no |  | The identifier of the asset included in the data source run activity. |
| `technicalDescription` | string | no | length ..2048; sensitive | The technical description included in the data source run activity. |
| `errorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | no |  |  |
| `lineageSummary` | [LineageInfo](shapes-2.md#lineageinfo) | no |  | The data lineage summary. |
| `createdAt` | timestamp | yes |  | The timestamp of when data source run activity was created. |
| `updatedAt` | timestamp | yes |  | The timestamp of when data source run activity was updated. |

### DataSourceRunLineageSummary

- Kind: structure
- The run lineage summary of a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `importStatus` | [LineageImportStatus](shapes-2.md#lineageimportstatus) | no |  | The import status that's part of the run lineage summary of a data source. |

### EntityPattern

- Kind: structure
- The pattern describing the entities to be matched during the graph query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityType` | [GraphEntityType](shapes-2.md#graphentitytype) | yes |  | The type of entity to be matched during the graph query. |
| `identifier` | string | yes | length 1..2086 | The identifier of the root entity to start traversal from during the graph query. |
| `filters` | [FilterClause](shapes-1.md#filterclause) | no |  |  |

### EnvironmentDeploymentDetails

- Kind: structure
- The environment deployment details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `overallDeploymentStatus` | [OverallDeploymentStatus](shapes-2.md#overalldeploymentstatus) | no |  | The overall deployment status of the environment. |
| `environmentFailureReasons` | map<string, list<[EnvironmentError](shapes-1.md#environmenterror)>> | no |  | Environment failure reasons. |

### EventSummary

- Kind: union
- The event summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `openLineageRunEventSummary` | [OpenLineageRunEventSummary](shapes-2.md#openlineageruneventsummary) | no |  | The open lineage run event summary. |

### FormTypeData

- Kind: structure
- The details of the metadata form type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the form type exists. |
| `name` | string | yes | length 1..128; pattern `^(amazon.datazone.)?(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$`; sensitive | The name of the form type. |
| `revision` | string | yes | length 1..64 | The revision of the form type. |
| `model` | [Model](shapes-2.md#model) | no | sensitive | The model of the form type. |
| `status` | [FormTypeStatus](shapes-1.md#formtypestatus) | no |  | The status of the form type. |
| `owningProjectId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the form type. |
| `originDomainId` | string | no | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the form type was originally created. |
| `originProjectId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project in which the form type was originally created. |
| `createdAt` | timestamp | no |  | The timestamp of when the metadata form type was created. |
| `createdBy` | string | no |  | The Amazon DataZone user who created teh metadata form type. |
| `description` | string | no | length ..2048; sensitive | The description of the metadata form type. |
| `imports` | list<[Import](shapes-2.md#import)> | no | length 1..10 | The imports specified in the form type. |

### GitPropertiesOutput

- Kind: structure
- The properties of a Git connection returned by get and list operations, including connection status and any error details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeConnectionArn` | string | yes | length ..256; pattern `^arn:aws[^:]*:(codeconnections\|codestar-connections):[a-z0-9\-]+:\d{12}:connection/[a-f0-9\-]+$` | The ARN of the CodeConnections connection used to connect to the Git repository. |
| `repositoryId` | string | yes | length ..256; pattern `^[a-zA-Z0-9._\-]+(/[a-zA-Z0-9._\-]+)+$` | The ID of the Git repository. This is the owner and repository name, for example, owner/repo-name. |
| `defaultBranch` | string | yes | length ..256; pattern `^[a-zA-Z0-9._\-/]+$` | The default branch of the Git repository. |
| `status` | [ConnectionStatus](shapes-1.md#connectionstatus) | no |  | The status of the Git connection. |
| `errorMessage` | string | no |  | The error message that describes why the Git connection failed. This member is populated when the connection status is CREATE_FAILED or UPDATE_FAILED. |

### GitPropertiesPatch

- Kind: structure
- The properties used to update an existing Git connection, such as the CodeConnections ARN or the default branch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeConnectionArn` | string | no | length ..256; pattern `^arn:aws[^:]*:(codeconnections\|codestar-connections):[a-z0-9\-]+:\d{12}:connection/[a-f0-9\-]+$` | The ARN of the CodeConnections connection used to connect to the Git repository. |
| `defaultBranch` | string | no | length ..256; pattern `^[a-zA-Z0-9._\-/]+$` | The default branch of the Git repository. |

### GlossaryStatus

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ENABLED` |  |

### GlossaryTermEnforcementDetail

- Kind: structure
- The enforcement details of a glossary term.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requiredGlossaryTermIds` | list<string> | no | length 1..5 | The ID of the required glossary term. |

### GlossaryTermStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### GlossaryUsageRestriction

- Kind: enum

| Value | Description |
|---|---|
| `ASSET_GOVERNED_TERMS` |  |

### GlueConnectionPatch

- Kind: structure
- The Amazon Web Services Glue connection patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no |  | The description of the Amazon Web Services Glue connection patch. |
| `connectionProperties` | map<string, string> | no |  | The properties of the Amazon Web Services Glue connection patch. |
| `authenticationConfiguration` | [AuthenticationConfigurationPatch](shapes-2.md#authenticationconfigurationpatch) | no |  | The authentication configuration of the Amazon Web Services Glue connection patch. |

### GlueConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `SNOWFLAKE` |  |
| `BIGQUERY` |  |
| `DOCUMENTDB` |  |
| `DYNAMODB` |  |
| `MYSQL` |  |
| `OPENSEARCH` |  |
| `ORACLE` |  |
| `POSTGRESQL` |  |
| `REDSHIFT` |  |
| `SAPHANA` |  |
| `SQLSERVER` |  |
| `TERADATA` |  |
| `VERTICA` |  |
| `ICEBERGRESTCATALOG` | A generic Iceberg REST catalog connection type. |
| `SNOWFLAKEICEBERGRESTCATALOG` | A Snowflake Horizon (Iceberg REST) catalog connection type. |
| `DATABRICKSICEBERGRESTCATALOG` | A Databricks Unity Catalog (Iceberg REST) connection type. |
| `WORKDAYICEBERGRESTCATALOG` | A Workday Data Connect (Iceberg REST) catalog connection type. |
| `WORKDAYLDQ` | A Workday Live Data Query connection type. |

### GlueOAuth2Credentials

- Kind: structure
- The GlueOAuth2 credentials of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userManagedClientApplicationClientSecret` | string | no | length ..512; pattern `^[\x20-\x7E]*$` | The user managed client application client secret of the connection. |
| `accessToken` | string | no | length ..4096; pattern `^[\x20-\x7E]*$` | The access token of a connection. |
| `refreshToken` | string | no | length ..4096; pattern `^[\x20-\x7E]*$` | The refresh token of the connection. |
| `jwtToken` | string | no | length ..8000; pattern `^([a-zA-Z0-9_=]+)\.([a-zA-Z0-9_=]+)\.([a-zA-Z0-9_\-\+\/=]*)$` | The jwt token of the connection. |

### GluePropertiesOutput

- Kind: structure
- The properties of the Amazon Web Services Glue connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ConnectionStatus](shapes-1.md#connectionstatus) | no |  | The status of a connection. |
| `errorMessage` | string | no |  | The error message generated if the action is not completed successfully. |

### GluePropertiesPatch

- Kind: structure
- The Amazon Web Services Glue properties patch of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueConnectionInput` | [GlueConnectionPatch](shapes-2.md#glueconnectionpatch) | no |  | The Amazon Web Services Glue properties patch of a connection. |

### GovernanceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_MANAGED` |  |
| `USER_MANAGED` |  |

### GovernedEntityType

- Kind: enum

| Value | Description |
|---|---|
| `ASSET` |  |

### GrantedEntity

- Kind: union
- The details of a listing for which a subscription is granted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `listing` | [ListingRevision](shapes-2.md#listingrevision) | no |  | The listing for which a subscription is granted. |

### GrantedEntityInput

- Kind: union
- The details of a listing for which a subscription is to be granted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `listing` | [ListingRevisionInput](shapes-2.md#listingrevisioninput) | no |  | The listing for which a subscription is to be granted. |

### GraphEntityType

- Kind: enum

| Value | Description |
|---|---|
| `LINEAGE_NODE` |  |

### GreaterThanExpression

- Kind: structure
- Specifies whether the value is greater than an expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |
| `value` | string | yes |  | The value that might be greater than an expression. |

### GreaterThanOrEqualToExpression

- Kind: structure
- Specifies whether the value is greater than or equal to an expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |
| `value` | string | yes |  | The value that might be greater than or equal to an expression. |

### GroupDetails

- Kind: structure
- The details of a group in Amazon DataZone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupId` | string | yes |  | The identifier of the group in Amazon DataZone. |

### GroupPolicyGrantPrincipal

- Kind: union
- The group principal to whom the policy is granted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupIdentifier` | string | no | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  ]+)` | The ID Of the group of the group principal. |

### GroupProfileStatus

- Kind: enum

| Value | Description |
|---|---|
| `ASSIGNED` |  |
| `NOT_ASSIGNED` |  |

### GroupProfileSummary

- Kind: structure
- The details of a group profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | no | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain of a group profile. |
| `id` | string | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of a group profile. |
| `status` | [GroupProfileStatus](shapes-2.md#groupprofilestatus) | no |  | The status of a group profile. |
| `groupName` | string | no | length 1..1024; pattern `^[a-zA-Z_0-9+=,.@-]+$`; sensitive | The group name of a group profile. |
| `rolePrincipalArn` | string | no |  | The ARN of the IAM role principal. This role is associated with the group profile. |
| `rolePrincipalId` | string | no |  | The unique identifier of the IAM role principal. This principal is associated with the group profile. |

### GroupSearchType

- Kind: enum

| Value | Description |
|---|---|
| `SSO_GROUP` |  |
| `DATAZONE_SSO_GROUP` |  |
| `IAM_ROLE_SESSION_GROUP` |  |

### HyperPodOrchestrator

- Kind: enum

| Value | Description |
|---|---|
| `EKS` |  |
| `SLURM` |  |

### HyperPodPropertiesInput

- Kind: structure
- The hyper pod properties of a Amazon Web Services Glue properties patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | yes | length ..256 | The cluster name the hyper pod properties. |

### HyperPodPropertiesOutput

- Kind: structure
- The hyper pod properties of a Amazon Web Services Glue properties patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | yes |  | The cluster name the hyper pod properties. |
| `clusterArn` | string | no |  | The cluster ARN of the hyper pod properties. |
| `orchestrator` | [HyperPodOrchestrator](shapes-2.md#hyperpodorchestrator) | no |  | The orchestrator of the hyper pod properties. |

### IamPropertiesInput

- Kind: structure
- The IAM properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueLineageSyncEnabled` | boolean | no |  | Specifies whether Amazon Web Services Glue lineage sync is enabled for a connection. |
| `roleArn` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The ARN of the IAM role to associate with the connection as the project user role. To use this operation, you must have `iam:PassRole` permission for this role. |

### IamPropertiesOutput

- Kind: structure
- The IAM properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | no |  | The environment ID of the connection. |
| `glueLineageSyncEnabled` | boolean | no |  | Specifies whether Amazon Web Services Glue lineage sync is enabled for a connection. |

### IamPropertiesPatch

- Kind: structure
- The IAM properties patch of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueLineageSyncEnabled` | boolean | no |  | Specifies whether Amazon Web Services Glue lineage sync is enabled for a connection. |

### IamUserProfileDetails

- Kind: structure
- The details of the IAM user profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The ARN of the IAM user. |
| `principalId` | string | no |  | The principal ID as part of the IAM user profile details. |
| `sessionName` | string | no |  | The session name for IAM role sessions. |
| `groupProfileId` | string | no |  | The identifier of the group profile associated with the IAM user profile. This links the user to a specific group profile within the Amazon DataZone domain. |

### IdentityMapping

- Kind: structure
- Contains the configuration for mapping user identities to Snowflake users, including the username attribute and optional prefix applied during the mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usernameAttribute` | string | yes |  | The username attribute used for the identity mapping. |
| `prefix` | string | no |  | The prefix used for the identity mapping. |

### Import

- Kind: structure
- The details of the import of the metadata form type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^(amazon.datazone.)?(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$`; sensitive | The name of the import. |
| `revision` | string | yes | length 1..64 | The revision of the import. |

### InExpression

- Kind: structure
- Specifies whether values are in the expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |
| `values` | list<string> | yes |  | The values that might be in the expression. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InventorySearchScope

- Kind: enum

| Value | Description |
|---|---|
| `ASSET` |  |
| `GLOSSARY` |  |
| `GLOSSARY_TERM` |  |
| `DATA_PRODUCT` |  |

### IsNotNullExpression

- Kind: structure
- Specifies that the expression is not null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |

### IsNullExpression

- Kind: structure
- Specifies that the expression is null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |

### JobRunDetails

- Kind: union
- The details of a job run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lineageRunDetails` | [LineageRunDetails](shapes-2.md#lineagerundetails) | no |  | The data lineage details of a job run. |

### JobRunError

- Kind: structure
- The job run error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The job run error message. |

### JobRunMode

- Kind: enum

| Value | Description |
|---|---|
| `SCHEDULED` |  |
| `ON_DEMAND` |  |

### JobRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `SCHEDULED` |  |
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `PARTIALLY_SUCCEEDED` |  |
| `FAILED` |  |
| `ABORTED` |  |
| `TIMED_OUT` |  |
| `CANCELED` |  |

### JobRunSummary

- Kind: structure
- The job run summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | no | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID of the job run. |
| `jobId` | string | no |  | The job ID of a job run. |
| `jobType` | [JobType](shapes-2.md#jobtype) | no |  | The job type of a job run. |
| `runId` | string | no |  | The run ID of a job run. |
| `runMode` | [JobRunMode](shapes-2.md#jobrunmode) | no |  | The run mode of a job run. |
| `status` | [JobRunStatus](shapes-2.md#jobrunstatus) | no |  | The status of a job run. |
| `error` | [JobRunError](shapes-2.md#jobrunerror) | no |  | The error of a job run. |
| `createdBy` | string | no |  | The user who created the job run. |
| `createdAt` | timestamp | no |  | The timestamp at which job run was created. |
| `startTime` | timestamp | no |  | The start time of a job run. |
| `endTime` | timestamp | no |  | The end time of a job run. |

### JobType

- Kind: enum

| Value | Description |
|---|---|
| `LINEAGE` |  |

### LakeFormationConfiguration

- Kind: structure
- The Lake Formation configuration of the Data Lake blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `locationRegistrationRole` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The role that is used to manage read/write access to the chosen Amazon S3 bucket(s) for Data Lake using Amazon Web Services Lake Formation hybrid access mode. |
| `locationRegistrationExcludeS3Locations` | list<string> | no | length 0..20 | Specifies certain Amazon S3 locations if you do not want Amazon DataZone to automatically register them in hybrid mode. |

### LakehousePropertiesInput

- Kind: structure
- The lakehouse properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueLineageSyncEnabled` | boolean | no |  | Specifies whether to enable Glue lineage sync for tables managed by Glue crawlers. |

### LakehousePropertiesOutput

- Kind: structure
- The lakehouse properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueLineageSyncEnabled` | boolean | no |  | Specifies whether Glue lineage sync is enabled for tables managed by Glue crawlers. |

### LakehousePropertiesPatch

- Kind: structure
- The lakehouse properties of a connection properties patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueLineageSyncEnabled` | boolean | no |  | Specifies whether to enable Glue lineage sync for tables managed by Glue crawlers. |

### LessThanExpression

- Kind: structure
- Specifies that a value is less than an expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |
| `value` | string | yes |  | The value that might be less than the expression. |

### LessThanOrEqualToExpression

- Kind: structure
- Specifies that a value is less than or equal to an expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |
| `value` | string | yes |  | The value that might be less than or equal to an expression. |

### LikeExpression

- Kind: structure
- Specifies that a value is like the expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |
| `value` | string | yes |  | The value that might be like the expression. |

### LineageEventProcessingStatus

- Kind: enum

| Value | Description |
|---|---|
| `REQUESTED` |  |
| `PROCESSING` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### LineageEventSummary

- Kind: structure
- The data lineage event summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^[a-z0-9]{14}$` | The ID of the data lineage event. |
| `domainId` | string | no | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID of the lineage event. |
| `processingStatus` | [LineageEventProcessingStatus](shapes-2.md#lineageeventprocessingstatus) | no |  | The processing status of the data lineage event. |
| `eventTime` | timestamp | no |  | The time of the data lineage event. |
| `eventSummary` | [EventSummary](shapes-2.md#eventsummary) | no |  | The summary of the data lineate event. |
| `createdBy` | string | no |  | The user who created the data lineage event. |
| `createdAt` | timestamp | no |  | The timestamp at which data lineage event was created. |

### LineageImportStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `PARTIALLY_SUCCEEDED` |  |

### LineageInfo

- Kind: structure
- The data lineage information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | no |  | The data lineage event ID. |
| `eventStatus` | [LineageEventProcessingStatus](shapes-2.md#lineageeventprocessingstatus) | no |  | The data lineage event status. |
| `errorMessage` | string | no |  | The data lineage error message. |

### LineageNodeItem

- Kind: structure
- The summary and output forms of a LineageNode

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain of the data lineage node. |
| `name` | string | no |  | The name of the data lineage node. |
| `description` | string | no |  | The description of the data lineage node. |
| `createdAt` | timestamp | no |  | The timestamp at which the data lineage node was created. |
| `createdBy` | string | no |  | The user who created the data lineage node. |
| `updatedAt` | timestamp | no |  | The timestamp at which the data lineage node was updated. |
| `updatedBy` | string | no |  | The user who updated the data lineage node. |
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data lineage node. |
| `typeName` | string | yes |  | The name of the type of the data lineage node. |
| `typeRevision` | string | no | length 1..64 | The type of the revision of the data lineage node. |
| `sourceIdentifier` | string | no |  | The alternate ID of the data lineage node. |
| `eventTimestamp` | timestamp | no |  | The event timestamp of the data lineage node. |
| `formsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | no | length 0..10 | The forms included in the additional attributes of a data lineage node. |
| `upstreamLineageNodeIds` | list<string> | no |  | The IDs of the upstream data lineage nodes. |
| `downstreamLineageNodeIds` | list<string> | no |  | The IDs of the downstream data lineage nodes. |

### LineageNodeReference

- Kind: structure
- The reference details for the data lineage node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data lineage node. |
| `eventTimestamp` | timestamp | no |  | The event timestamp of the data lineage node. |

### LineageNodeSummary

- Kind: structure
- The summary of the data lineage node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain of the data lineage node. |
| `name` | string | no |  | The name of the data lineage node. |
| `description` | string | no |  | The description of the data lineage node. |
| `createdAt` | timestamp | no |  | The timestamp at which the data lineage node was created. |
| `createdBy` | string | no |  | The user who created the data lineage node. |
| `updatedAt` | timestamp | no |  | The timestamp at which the data lineage node was updated. |
| `updatedBy` | string | no |  | The user who updated the data lineage node. |
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data lineage node. |
| `typeName` | string | yes |  | The name of the type of the data lineage node. |
| `typeRevision` | string | no | length 1..64 | The type of the revision of the data lineage node. |
| `sourceIdentifier` | string | no |  | The alternate ID of the data lineage node. |
| `eventTimestamp` | timestamp | no |  | The event timestamp of the data lineage node. |

### LineageNodeTypeItem

- Kind: structure
- The details of a data lineage node type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the data lineage node type lives. |
| `name` | string | no |  | The name of the data lineage node type. |
| `description` | string | no |  | The description of the data lineage node type. |
| `createdAt` | timestamp | no |  | The timestamp at which the data lineage node type was created. |
| `createdBy` | string | no |  | The user who created the data lineage node type. |
| `updatedAt` | timestamp | no |  | The timestamp at which the data lineage node type was updated. |
| `updatedBy` | string | no |  | The user who updated the data lineage node type. |
| `revision` | string | yes | length 1..64 | The revision of the data lineage node type. |
| `formsOutput` | map<string, [FormEntryOutput](shapes-1.md#formentryoutput)> | yes | length 0..10 | The forms output of the data lineage node type. |

### LineageRunDetails

- Kind: structure
- The data lineage run details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sqlQueryRunDetails` | [LineageSqlQueryRunDetails](shapes-2.md#lineagesqlqueryrundetails) | no |  | The SQL query run details of a data lineage run. |

### LineageSqlQueryRunDetails

- Kind: structure
- The SQL query run details of a data lineage run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryStartTime` | timestamp | no |  | The query start time in the SQL query run details of a data lineage run. |
| `queryEndTime` | timestamp | no |  | The query end time in the SQL query run details of a data lineage run. |
| `totalQueriesProcessed` | integer | no |  | The total queries processed in the SQL query run details of a data lineage run. |
| `numQueriesFailed` | integer | no |  | The number of queries that failed in the SQL query run details of a data lineage run. |
| `errorMessages` | list<string> | no | length ..10 | The error message of the SQL query run details of a data lineage run. |

### LineageSyncSchedule

- Kind: structure
- The lineage sync schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schedule` | string | no | pattern `^cron\((\b[0-5]?[0-9]\b) (\b2[0-3]\b\|\b[0-1]?[0-9]\b) ([-?*,/\dLW]){1,83} ([-*,/\d]\|[a-zA-Z]{3}){1,23} ([-?#*,/\dL]\|[a-zA-Z]{3}){1,13} ([^\)]+)\)$` | The lineage sync schedule. |

### ListingRevision

- Kind: structure
- A revision of an asset published in a Amazon DataZone catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | An identifier of a revision of an asset published in a Amazon DataZone catalog. |
| `revision` | string | yes | length 1..64 | The details of a revision of an asset published in a Amazon DataZone catalog. |

### ListingRevisionInput

- Kind: structure
- A revision to be made to an asset published in a Amazon DataZone catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | An identifier of revision to be made to an asset published in a Amazon DataZone catalog. |
| `revision` | string | yes | length 1..64 | The details of a revision to be made to an asset published in a Amazon DataZone catalog. |

### ListingStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `INACTIVE` |  |

### ListingSummary

- Kind: structure
- The summary of the listing of the data product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `listingId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product listing. |
| `listingRevision` | string | no | length 1..64 | The revision of the data product listing. |
| `glossaryTerms` | list<[DetailedGlossaryTerm](shapes-1.md#detailedglossaryterm)> | no |  | The glossary terms of the data product. |

### ListingSummaryItem

- Kind: structure
- The results of the data product summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `listingId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product listing. |
| `listingRevision` | string | no | length 1..64 | The revision of the data product listing. |
| `glossaryTerms` | list<[DetailedGlossaryTerm](shapes-1.md#detailedglossaryterm)> | no |  | The glossary terms of the data product listing. |

### ManagedEndpointCredentials

- Kind: structure
- The managed endpoint credentials of the EMR on EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length ..64 | The identifier of the managed endpoint credentials. |
| `token` | string | no |  | The ARN of the managed endpoint credentials. |

### ManagedPolicyType

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_DOMAIN_UNIT` |  |
| `OVERRIDE_DOMAIN_UNIT_OWNERS` |  |
| `ADD_TO_PROJECT_MEMBER_POOL` |  |
| `OVERRIDE_PROJECT_OWNERS` |  |
| `CREATE_GLOSSARY` |  |
| `CREATE_FORM_TYPE` |  |
| `CREATE_ASSET_TYPE` |  |
| `CREATE_PROJECT` |  |
| `CREATE_ENVIRONMENT_PROFILE` |  |
| `DELEGATE_CREATE_ENVIRONMENT_PROFILE` |  |
| `CREATE_ENVIRONMENT` |  |
| `CREATE_ENVIRONMENT_FROM_BLUEPRINT` |  |
| `CREATE_PROJECT_FROM_PROJECT_PROFILE` |  |
| `USE_ASSET_TYPE` |  |

### MatchOffset

- Kind: structure
- The offset of a matched term.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startOffset` | integer | no |  | The 0-indexed number indicating the start position (inclusive) of a matched term. |
| `endOffset` | integer | no |  | The 0-indexed number indicating the end position (exclusive) of a matched term. |

### Member

- Kind: union
- The details about a project member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userIdentifier` | string | no |  | The user ID of a project member. |
| `groupIdentifier` | string | no |  | The ID of the group of a project member. |

### MetadataFormEnforcementDetail

- Kind: structure
- The enforcement details of a metadata form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requiredMetadataForms` | list<[MetadataFormReference](shapes-2.md#metadataformreference)> | no | length 1..5 | The required metadata forms. |

### MetadataFormReference

- Kind: structure
- The reference of a metadata form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `typeIdentifier` | string | yes | length 1..385; pattern `^(?!\.)[\w\.]*\w$` | The type ID of the metadata form reference. |
| `typeRevision` | string | yes | length 1..64 | The type revision of the metadata form reference. |

### MetadataFormSummary

- Kind: structure
- The summary of the metadata form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `formName` | string | no | length 1..128; pattern `^(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$` | The form name of the metadata form. |
| `typeName` | string | yes | length 1..128; pattern `^(amazon.datazone.)?(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$`; sensitive | The type name of the metadata form. |
| `typeRevision` | string | yes | length 1..64 | The type revision of the metadata form. |

### MetadataGenerationRunItem

- Kind: structure
- The metadata generation run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the metadata generation run was created. |
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the metadata generation run. |
| `target` | [MetadataGenerationRunTarget](shapes-2.md#metadatagenerationruntarget) | no |  | The asset for which metadata was generated. |
| `status` | [MetadataGenerationRunStatus](shapes-2.md#metadatagenerationrunstatus) | no |  | The status of the metadata generation run. |
| `type` | [MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype) | no | deprecated: This field is going to be deprecated, please use the 'types' field to provide the MetadataGenerationRun types | The type of the metadata generation run. |
| `types` | list<[MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype)> | no | length 1..2 | The types of the metadata generation run. |
| `createdAt` | timestamp | no |  | The timestamp at which the metadata generation run was created. |
| `createdBy` | string | no |  | The user who created the metadata generation run. |
| `owningProjectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that owns the asset for which the metadata generation was ran. |

### MetadataGenerationRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `IN_PROGRESS` |  |
| `CANCELED` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `PARTIALLY_SUCCEEDED` |  |

### MetadataGenerationRunTarget

- Kind: structure
- The asset for which metadata was generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [MetadataGenerationTargetType](shapes-2.md#metadatagenerationtargettype) | yes |  | The type of the asset for which metadata was generated. |
| `identifier` | string | yes |  | The ID of the metadata generation run's target. |
| `revision` | string | no | length 1..64 | The revision of the asset for which metadata was generated. |

### MetadataGenerationRunType

- Kind: enum

| Value | Description |
|---|---|
| `BUSINESS_DESCRIPTIONS` |  |
| `BUSINESS_NAMES` |  |
| `BUSINESS_GLOSSARY_ASSOCIATIONS` |  |

### MetadataGenerationRunTypeStat

- Kind: structure
- The statistics of the metadata generation run type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype) | yes |  | The type of the metadata generation run type statistics. |
| `status` | [MetadataGenerationRunStatus](shapes-2.md#metadatagenerationrunstatus) | yes |  | The status of the metadata generation run type statistics. |
| `errorMessage` | string | no |  | The error message displayed if the action fails to run. |

### MetadataGenerationTargetType

- Kind: enum

| Value | Description |
|---|---|
| `ASSET` |  |

### MlflowPropertiesInput

- Kind: structure
- The MLflow properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trackingServerArn` | string | no |  | The tracking server ARN as part of the MLflow properties of a connection. |

### MlflowPropertiesOutput

- Kind: structure
- The MLflow properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trackingServerArn` | string | no |  | The tracking server ARN as part of the MLflow properties of a connection. |

### MlflowPropertiesPatch

- Kind: structure
- The MLflow properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trackingServerArn` | string | no |  | The tracking server ARN as part of the MLflow properties of a connection. |

### Model

- Kind: union
- The model of the API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `smithy` | string | no | length 1..100000 | Indicates the smithy model of the API. |

### NameIdentifier

- Kind: structure
- The name identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name in the name identifier. |
| `namespace` | string | no |  | The namespace in the name identifier. |

### NetworkAccessType

- Kind: enum
- The network access type for a notebook run in Amazon SageMaker Unified Studio.

| Value | Description |
|---|---|
| `PUBLIC_INTERNET_ONLY` | The notebook run uses public internet access only. |
| `VPC_ONLY` | The notebook run uses VPC access only. |

### NetworkConfig

- Kind: structure
- The network configuration for a notebook run in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `networkAccessType` | [NetworkAccessType](shapes-2.md#networkaccesstype) | yes |  | The network access type for the notebook run. Valid values are `PUBLIC_INTERNET_ONLY` and `VPC_ONLY`. |
| `vpcId` | string | no |  | The identifier of the VPC for the notebook run. This is required when the network access type is `VPC_ONLY`. |
| `subnetIds` | list<string> | no | length ..10 | The identifiers of the subnets for the notebook run. You can specify up to 10 subnets. |
| `securityGroupIds` | list<string> | no | length ..5 | The identifiers of the security groups for the notebook run. You can specify up to 5 security groups. |

### NotEqualToExpression

- Kind: structure
- Specifies that a value is not equal to the expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |
| `value` | string | yes |  | The value that might not be equal to the expression. |

### NotInExpression

- Kind: structure
- Specifies that a value is not in the expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |
| `values` | list<string> | yes |  | The value that might not be in the expression. |

### NotLikeExpression

- Kind: structure
- Specifies that a value might be not like the expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |
| `value` | string | yes |  | The value that might not be like the expression. |

### NotebookError

- Kind: structure
- The error details of a notebook in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..256 | The error message. The maximum length is 256 characters. |

### NotebookExportError

- Kind: structure
- The error details of a failed notebook export in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..256 | The error message. The maximum length is 256 characters. |

### NotebookExportStatus

- Kind: enum
- The status of a notebook export in Amazon SageMaker Unified Studio.

| Value | Description |
|---|---|
| `IN_PROGRESS` | The notebook export is in progress. |
| `SUCCEEDED` | The notebook export succeeded. |
| `FAILED` | The notebook export failed. |

### NotebookRunError

- Kind: structure
- The error details of a failed notebook run in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..1024 | The error message. The maximum length is 1024 characters. |

### NotebookRunStatus

- Kind: enum
- The status of a notebook run in Amazon SageMaker Unified Studio.

| Value | Description |
|---|---|
| `QUEUED` | The notebook run is queued. |
| `STARTING` | The notebook run is starting. |
| `RUNNING` | The notebook run is running. |
| `STOPPING` | The notebook run is stopping. |
| `STOPPED` | The notebook run was stopped. |
| `SUCCEEDED` | The notebook run succeeded. |
| `FAILED` | The notebook run failed. |

### NotebookStatus

- Kind: enum
- The status of a notebook in Amazon SageMaker Unified Studio.

| Value | Description |
|---|---|
| `ACTIVE` | The notebook is active. |
| `ARCHIVED` | The notebook is archived. |
| `SYNC_IN_PROGRESS` | The notebook sync is in progress. |
| `SYNC_FAILED` | The notebook sync failed. |

### NotebookSummary

- Kind: structure
- The summary of a notebook in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook. |
| `name` | string | yes | length 1..256; sensitive | The name of the notebook. |
| `owningProjectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook. |
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `status` | [NotebookStatus](shapes-2.md#notebookstatus) | yes |  | The status of the notebook. |
| `type` | [NotebookType](shapes-2.md#notebooktype) | no |  | The type of the notebook. |
| `description` | string | no | length ..2048; sensitive | The description of the notebook. |
| `createdAt` | timestamp | no |  | The timestamp of when the notebook was created. |
| `createdBy` | string | no |  | The identifier of the user who created the notebook. |
| `updatedAt` | timestamp | no |  | The timestamp of when the notebook was last updated. |
| `updatedBy` | string | no |  | The identifier of the user who last updated the notebook. |

### NotebookType

- Kind: enum
- The type of a notebook in Amazon SageMaker Unified Studio.

| Value | Description |
|---|---|
| `DATA` | A data notebook. |
| `SQL` | A SQL notebook. |

### NotificationConfig

- Kind: structure
- The notification configuration for a notebook run in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `notifyOn` | list<[NotifyOnState](shapes-2.md#notifyonstate)> | yes | length 0..7 | The notebook run states that trigger notifications. You can specify up to 7 states, and the ordering of the states is not significant. |

### NotificationResource

- Kind: structure
- The details of the resource mentioned in a notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [NotificationResourceType](shapes-2.md#notificationresourcetype) | yes |  | The type of the resource mentioned in a notification. |
| `id` | string | yes |  | The ID of the resource mentioned in a notification. |
| `name` | string | no |  | The name of the resource mentioned in a notification. |

### NotificationResourceType

- Kind: enum

| Value | Description |
|---|---|
| `PROJECT` |  |

### NotificationRole

- Kind: enum

| Value | Description |
|---|---|
| `PROJECT_OWNER` |  |
| `PROJECT_CONTRIBUTOR` |  |
| `PROJECT_VIEWER` |  |
| `DOMAIN_OWNER` |  |
| `PROJECT_SUBSCRIBER` |  |

### NotificationType

- Kind: enum

| Value | Description |
|---|---|
| `TASK` |  |
| `EVENT` |  |

### NotifyOnState

- Kind: enum
- A notebook run state that triggers a notification in Amazon SageMaker Unified Studio.

| Value | Description |
|---|---|
| `SUCCEEDED` | Notify when the notebook run succeeds. |
| `FAILED` | Notify when the notebook run fails. |
| `STOPPED` | Notify when the notebook run is stopped. |
| `QUEUED` | Notify when the notebook run is queued. |
| `STARTING` | Notify when the notebook run is starting. |
| `RUNNING` | Notify when the notebook run is running. |
| `STOPPING` | Notify when the notebook run is stopping. |

### OAuth2ClientApplication

- Kind: structure
- The OAuth2Client application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userManagedClientApplicationClientId` | string | no | length ..2048; pattern `^\S+$` | The user managed client application client ID in the OAuth2Client application. |
| `aWSManagedClientApplicationReference` | string | no | length ..2048; pattern `^\S+$` | The Amazon Web Services managed client application reference in the OAuth2Client application. |

### OAuth2GrantType

- Kind: enum

| Value | Description |
|---|---|
| `AUTHORIZATION_CODE` |  |
| `CLIENT_CREDENTIALS` |  |
| `JWT_BEARER` |  |

### OAuth2Properties

- Kind: structure
- The OAuth2 properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuth2GrantType` | [OAuth2GrantType](shapes-2.md#oauth2granttype) | no |  | The OAuth2 grant type of the OAuth2 properties. |
| `oAuth2ClientApplication` | [OAuth2ClientApplication](shapes-2.md#oauth2clientapplication) | no |  | The OAuth2 client application of the OAuth2 properties. |
| `tokenUrl` | string | no | length ..256; pattern `^(https?)://[-a-zA-Z0-9+&@#/%?=~_\|!:,.;]*[-a-zA-Z0-9+&@#/%=~_\|]$` | The OAuth2 token URL of the OAuth2 properties. |
| `tokenUrlParametersMap` | map<string, string> | no |  | The OAuth2 token URL parameter map of the OAuth2 properties. |
| `authorizationCodeProperties` | [AuthorizationCodeProperties](shapes-1.md#authorizationcodeproperties) | no |  | The authorization code properties of the OAuth2 properties. |
| `oAuth2Credentials` | [GlueOAuth2Credentials](shapes-2.md#glueoauth2credentials) | no | sensitive | The OAuth2 credentials of the OAuth2 properties. |

### OAuth2PropertiesPatch

- Kind: structure
- Contains the OAuth2 properties, such as the client application, grant type, and token URL, that you want to update for a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oAuth2GrantType` | [OAuth2GrantType](shapes-2.md#oauth2granttype) | no |  | The OAuth2 grant type of the OAuth2 properties to update. |
| `oAuth2ClientApplication` | [OAuth2ClientApplication](shapes-2.md#oauth2clientapplication) | no |  | The OAuth2 client application of the OAuth2 properties to update. |
| `tokenUrl` | string | no | length ..256; pattern `^(https?)://[-a-zA-Z0-9+&@#/%?=~_\|!:,.;]*[-a-zA-Z0-9+&@#/%=~_\|]$` | The OAuth2 token URL of the OAuth2 properties to update. |
| `tokenUrlParametersMap` | map<string, string> | no |  | The OAuth2 token URL parameter map of the OAuth2 properties to update, for example the scope. If you specify an empty map, the existing parameters are kept. |

### OpenLineageRunEventSummary

- Kind: structure
- The open lineage run event summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventType` | [OpenLineageRunState](shapes-2.md#openlineagerunstate) | no |  | The event type of the open lineage run event summary. |
| `runId` | string | no |  | The runID of the open lineage run event summary. |
| `job` | [NameIdentifier](shapes-2.md#nameidentifier) | no |  | The job of the open lineage run event summary. |
| `inputs` | list<[NameIdentifier](shapes-2.md#nameidentifier)> | no |  | The inputs of the open lineage run event summary. |
| `outputs` | list<[NameIdentifier](shapes-2.md#nameidentifier)> | no |  | The outputs of the open lineage run event summary. |

### OpenLineageRunState

- Kind: enum

| Value | Description |
|---|---|
| `START` |  |
| `RUNNING` |  |
| `COMPLETE` |  |
| `ABORT` |  |
| `FAIL` |  |
| `OTHER` |  |

### OverallDeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_DEPLOYMENT` |  |
| `IN_PROGRESS` |  |
| `SUCCESSFUL` |  |
| `FAILED_VALIDATION` |  |
| `FAILED_DEPLOYMENT` |  |

### OverrideDomainUnitOwnersPolicyGrantDetail

- Kind: structure
- The grant details of the override domain unit owners policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeChildDomainUnits` | boolean | no |  | Specifies whether the policy is inherited by child domain units. |

### OverrideProjectOwnersPolicyGrantDetail

- Kind: structure
- The details of the override project owners policy grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeChildDomainUnits` | boolean | no |  | Specifies whether the policy is inherited by child domain units. |

### OwnerGroupProperties

- Kind: structure
- The properties of the domain unit owners group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupIdentifier` | string | yes | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  ]+)` | The ID of the domain unit owners group. |

### OwnerGroupPropertiesOutput

- Kind: structure
- The properties of the domain unit owners group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupId` | string | no |  | The ID of the domain unit owners group. |

### OwnerProperties

- Kind: union
- The properties of a domain unit's owner.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `user` | [OwnerUserProperties](shapes-2.md#owneruserproperties) | no |  | Specifies that the domain unit owner is a user. |
| `group` | [OwnerGroupProperties](shapes-2.md#ownergroupproperties) | no |  | Specifies that the domain unit owner is a group. |

### OwnerPropertiesOutput

- Kind: union
- The ID of the domain unit owners group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `user` | [OwnerUserPropertiesOutput](shapes-2.md#owneruserpropertiesoutput) | no |  | Specifies that the domain unit owner is a user. |
| `group` | [OwnerGroupPropertiesOutput](shapes-2.md#ownergrouppropertiesoutput) | no |  | Specifies that the domain unit owner is a group. |

### OwnerUserProperties

- Kind: structure
- The properties of the owner user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userIdentifier` | string | yes | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|^[a-zA-Z_0-9+=,.@-]+$\|^arn:aws:iam::\d{12}:.+$)` | The ID of the owner user. |

### OwnerUserPropertiesOutput

- Kind: structure
- The properties of the owner user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | no |  | The ID of the owner user. |

### PackageManager

- Kind: enum
- The package manager for a notebook run environment in Amazon SageMaker Unified Studio.

| Value | Description |
|---|---|
| `UV` | The UV package manager. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `MetadataGenerationRunItem`: `type` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is going to be deprecated, please use the 'types' field to provide the MetadataGenerationRun types", since "2025-11-21").
- Deprecated: members of the data type `MetadataGenerationRunStatus`: `SUBMITTED` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This metadata generation run status is going to be deprecated", since "2025-11-21").

## Related

- [README](README.md)
