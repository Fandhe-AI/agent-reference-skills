---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json
---

# Amazon DataZone data types (datazone) (part 3/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `datazone`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json#L33941-L33951 (shape `ProjectProfileAction`, lines 33941-33951 of the model file, verbatim):

```json
    "com.amazonaws.datazone#ProjectProfileAction": {
      "type": "enum",
      "members": {
        "DISASSOCIATE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "DISASSOCIATE"
          }
        }
      }
    },
```

## Options / Props

### AccountPoolSummary

- Kind: structure
- The summary of the account pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | no | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain. |
| `id` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the account pool. |
| `name` | string | no | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the account pool. |
| `resolutionStrategy` | [ResolutionStrategy](shapes-3.md#resolutionstrategy) | no |  | The mechanism used to resolve the account selection from the account pool. |
| `domainUnitId` | string | no | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |
| `createdBy` | string | no |  | The user who created the account pool. |
| `updatedBy` | string | no |  | The user who updated the account pool. |

### AssetFilterConfiguration

- Kind: union
- The configuration details of the asset filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnConfiguration` | [ColumnFilterConfiguration](shapes-1.md#columnfilterconfiguration) | no |  | The column configuration of the asset filter. |
| `rowConfiguration` | [RowFilterConfiguration](shapes-3.md#rowfilterconfiguration) | no |  | The row configuration of the asset filter. |

### AssetPermission

- Kind: structure
- The asset permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The asset ID as part of the asset permissions. |
| `permissions` | [Permissions](shapes-3.md#permissions) | yes |  | The details as part of the asset permissions. |

### AssetTypesForRule

- Kind: structure
- The asset type for the rule details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `selectionMode` | [RuleScopeSelectionMode](shapes-3.md#rulescopeselectionmode) | yes |  | The selection mode for the rule. |
| `specificAssetTypes` | list<string> | no | length 1.. | The specific asset types that are included in the rule. |

### ConnectivityProperties

- Kind: structure
- Contains the network and authentication settings for a connection, including connection credentials, physical network requirements, and compute-environment validation options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionProperties` | map<string, string> | no |  | The connection properties for this configuration. |
| `physicalConnectionRequirements` | [PhysicalConnectionRequirements](shapes-3.md#physicalconnectionrequirements) | no |  | The physical network requirements for the connection, such as the subnet, security group, and VPC settings needed to reach the data source. |
| `name` | string | no | length 1..41; pattern `^[\u0020-\uD7FF\uE000-\uFFFF\t]*$` | The name of the connectivity configuration. |
| `description` | string | no | length ..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFF\r\n\t]*$` | The description of the connectivity configuration. |
| `validateCredentials` | boolean | no |  | Specifies whether to validate credentials for the connectivity configuration. Defaults to true if not specified. |
| `validateForComputeEnvironments` | list<[ComputeEnvironments](shapes-1.md#computeenvironments)> | no | length 1..50 | The compute environments to use when validating connectivity. The service validates that the connection is reachable from each specified environment. |
| `sparkProperties` | map<string, string> | no |  | The Spark properties for this configuration. |
| `athenaProperties` | map<string, string> | no |  | The Athena properties for this configuration. |
| `pythonProperties` | map<string, string> | no |  | The Python properties for this configuration. |
| `authenticationConfiguration` | [AuthenticationConfigurationInput](shapes-2.md#authenticationconfigurationinput) | no |  | The authentication settings for this configuration. |

### DataSourceConfigurationInput

- Kind: union
- The configuration of the data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueRunConfiguration` | [GlueRunConfigurationInput](shapes-3.md#gluerunconfigurationinput) | no |  | The configuration of the Amazon Web Services Glue data source. |
| `redshiftRunConfiguration` | [RedshiftRunConfigurationInput](shapes-3.md#redshiftrunconfigurationinput) | no |  | The configuration of the Amazon Redshift data source. |
| `sageMakerRunConfiguration` | [SageMakerRunConfigurationInput](shapes-3.md#sagemakerrunconfigurationinput) | no |  | The Amazon SageMaker run configuration. |

### DataSourceConfigurationOutput

- Kind: union
- The configuration of the data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueRunConfiguration` | [GlueRunConfigurationOutput](shapes-3.md#gluerunconfigurationoutput) | no |  | The configuration of the Amazon Web Services Glue data source. |
| `redshiftRunConfiguration` | [RedshiftRunConfigurationOutput](shapes-3.md#redshiftrunconfigurationoutput) | no |  | The configuration of the Amazon Redshift data source. |
| `sageMakerRunConfiguration` | [SageMakerRunConfigurationOutput](shapes-3.md#sagemakerrunconfigurationoutput) | no |  | The Amazon SageMaker run configuration. |

### DataSourceRunSummary

- Kind: structure
- The details of a data source run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source run. |
| `dataSourceId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source of the data source run. |
| `type` | [DataSourceRunType](shapes-1.md#datasourceruntype) | yes |  | The type of the data source run. |
| `status` | [DataSourceRunStatus](shapes-1.md#datasourcerunstatus) | yes |  | The status of the data source run. |
| `projectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The project ID of the data source run. |
| `runStatisticsForAssets` | [RunStatisticsForAssets](shapes-3.md#runstatisticsforassets) | no |  |  |
| `errorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | no |  |  |
| `createdAt` | timestamp | yes |  | The timestamp of when a data source run was created. |
| `updatedAt` | timestamp | yes |  | The timestamp of when a data source run was updated. |
| `startedAt` | timestamp | no |  | The timestamp of when a data source run was started. |
| `stoppedAt` | timestamp | no |  | The timestamp of when a data source run was stopped. |
| `lineageSummary` | [DataSourceRunLineageSummary](shapes-2.md#datasourcerunlineagesummary) | no |  | The run lineage summary of a data source. |

### EnvironmentBlueprintConfigurationItem

- Kind: structure
- The configuration details of an environment blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which an environment blueprint exists. |
| `environmentBlueprintId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment blueprint. |
| `provisioningRoleArn` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The ARN of the provisioning role specified in the environment blueprint configuration. |
| `environmentRolePermissionBoundary` | string | no | pattern `^arn:aws[^:]*:iam::(aws\|\d{12}):policy/[\w+=,.@-]*$` | The environment role permission boundary. |
| `manageAccessRoleArn` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The ARN of the manage access role specified in the environment blueprint configuration. |
| `enabledRegions` | list<string> | no | length 0.. | The enabled Amazon Web Services Regions specified in a blueprint configuration. |
| `regionalParameters` | map<string, map<string, string>> | no |  | The regional parameters of the environment blueprint. |
| `allowUserProvidedConfigurations` | boolean | no |  | Specifies whether user-provided resource configurations are allowed for the environment blueprint. |
| `createdAt` | timestamp | no |  | The timestamp of when an environment blueprint was created. |
| `updatedAt` | timestamp | no |  | The timestamp of when the environment blueprint was updated. |
| `resourceConfigurations` | list<[ResourceConfiguration](shapes-3.md#resourceconfiguration)> | no | length 0..10 | The resource configurations of the environment blueprint. |
| `provisioningConfigurations` | list<[ProvisioningConfiguration](shapes-3.md#provisioningconfiguration)> | no |  | The provisioning configuration of a blueprint. |

### EnvironmentBlueprintSummary

- Kind: structure
- The details of an environment blueprint summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the blueprint. |
| `name` | string | yes | length 1..64; pattern `^[\w -]+$` | The name of the blueprint. |
| `description` | string | no | length ..2048; sensitive | The description of a blueprint. |
| `provider` | string | yes |  | The provider of the blueprint. |
| `provisioningProperties` | [ProvisioningProperties](shapes-3.md#provisioningproperties) | yes |  | The provisioning properties of the blueprint. |
| `createdAt` | timestamp | no |  | The timestamp of when an environment blueprint was created. |
| `updatedAt` | timestamp | no |  | The timestamp of when the blueprint was enabled. |
| `blueprintCategory` | [BlueprintCategory](shapes-1.md#blueprintcategory) | no |  | The category of the environment blueprint. The only valid value is `TOOLING`. |

### EnvironmentConfig

- Kind: structure
- The environment configuration for a notebook run in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageVersion` | string | no |  | The image version for the notebook run environment. |
| `packageConfig` | [PackageConfig](shapes-3.md#packageconfig) | no |  | The package configuration for the notebook run environment. |

### EnvironmentConfiguration

- Kind: structure
- The configuration of an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[\w -]+$`; sensitive | The environment name. |
| `id` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$`; sensitive | The environment ID. |
| `environmentBlueprintId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The environment blueprint ID. |
| `description` | string | no | length ..2048; sensitive | The environment description. |
| `deploymentMode` | [DeploymentMode](shapes-1.md#deploymentmode) | no |  | The deployment mode of the environment. |
| `configurationParameters` | [EnvironmentConfigurationParametersDetails](shapes-1.md#environmentconfigurationparametersdetails) | no |  | The configuration parameters of the environment. |
| `awsAccount` | [AwsAccount](shapes-1.md#awsaccount) | no |  | The Amazon Web Services account of the environment. |
| `accountPools` | list<string> | no | length 1..10 | The account pools used by a custom project profile. |
| `awsRegion` | [Region](shapes-3.md#region) | no |  | The Amazon Web Services Region of the environment. |
| `deploymentOrder` | integer | no | range 0..16 | The deployment order of the environment. |

### GlueConnection

- Kind: structure
- The Amazon Web Services Glue connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the Amazon Web Services Glue connection. |
| `description` | string | no | length 0..2048 | The description of the Amazon Web Services Glue connection. |
| `connectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The type of the Amazon Web Services Glue connection. |
| `matchCriteria` | list<string> | no | length 0..10 | The match criteria of the Amazon Web Services Glue connection. |
| `connectionProperties` | map<string, string> | no |  | The properties of the Amazon Web Services Glue connection. |
| `sparkProperties` | map<string, string> | no |  | The Spark properties of the Amazon Web Services Glue connection. |
| `athenaProperties` | map<string, string> | no |  | The Amazon Athena properties of the Amazon Web Services Glue connection. |
| `pythonProperties` | map<string, string> | no |  | The Python properties of the Amazon Web Services Glue connection. |
| `physicalConnectionRequirements` | [PhysicalConnectionRequirements](shapes-3.md#physicalconnectionrequirements) | no |  | The physical connection requirements of the Amazon Web Services Glue connection. |
| `creationTime` | timestamp | no |  | The creation time of the Amazon Web Services Glue connection. |
| `lastUpdatedTime` | timestamp | no |  | The timestamp at which the Amazon Web Services Glue connection was last updated. |
| `lastUpdatedBy` | string | no |  | The user who last updated the Amazon Web Services Glue connection. |
| `status` | [ConnectionStatus](shapes-1.md#connectionstatus) | no |  | The status of the Amazon Web Services Glue connection. |
| `statusReason` | string | no | length 1..16384 | The status reason of the Amazon Web Services Glue connection. |
| `lastConnectionValidationTime` | timestamp | no |  | The last validation time of the Amazon Web Services Glue connection. |
| `authenticationConfiguration` | [AuthenticationConfiguration](shapes-2.md#authenticationconfiguration) | no |  | The authentication configuration of the Amazon Web Services Glue connection. |
| `connectionSchemaVersion` | integer | no | range 1..2 | The connection schema version of the Amazon Web Services Glue connection. |
| `compatibleComputeEnvironments` | list<[ComputeEnvironments](shapes-1.md#computeenvironments)> | no | length 1..50 | The compatible compute environments of the Amazon Web Services Glue connection. |

### GlueConnectionInput

- Kind: structure
- The Amazon Web Services Glue connecton input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionProperties` | map<string, string> | no |  | The connection properties of the Amazon Web Services Glue connection. |
| `physicalConnectionRequirements` | [PhysicalConnectionRequirements](shapes-3.md#physicalconnectionrequirements) | no |  | The physical connection requirements for the Amazon Web Services Glue connection. |
| `name` | string | no | length 1..255 | The name of the Amazon Web Services Glue connection. |
| `description` | string | no |  | The description of the Amazon Web Services Glue connection. |
| `connectionType` | [GlueConnectionType](shapes-2.md#glueconnectiontype) | no |  | The connection type of the Amazon Web Services Glue connection. |
| `matchCriteria` | string | no | length 0..10 | The match criteria of the Amazon Web Services Glue connection. |
| `validateCredentials` | boolean | no |  | Speciefies whether to validate credentials of the Amazon Web Services Glue connection. |
| `validateForComputeEnvironments` | list<[ComputeEnvironments](shapes-1.md#computeenvironments)> | no | length 1..50 | Speciefies whether to validate for compute environments of the Amazon Web Services Glue connection. |
| `sparkProperties` | map<string, string> | no |  | The Spark properties of the Amazon Web Services Glue connection. |
| `athenaProperties` | map<string, string> | no |  | The Amazon Athena properties of the Amazon Web Services Glue connection. |
| `pythonProperties` | map<string, string> | no |  | The Python properties of the Amazon Web Services Glue connection. |
| `authenticationConfiguration` | [AuthenticationConfigurationInput](shapes-2.md#authenticationconfigurationinput) | no |  | The authentication configuration of the Amazon Web Services Glue connection. |

### GluePropertiesInput

- Kind: structure
- The Amazon Web Services Glue properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueConnectionInput` | [GlueConnectionInput](shapes-3.md#glueconnectioninput) | no |  | The Amazon Web Services Glue connection. |

### GlueRunConfigurationInput

- Kind: structure
- The configuration details of the Amazon Web Services Glue data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataAccessRole` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]{1,128}$` | The data access role included in the configuration details of the Amazon Web Services Glue data source. |
| `relationalFilterConfigurations` | list<[RelationalFilterConfiguration](shapes-3.md#relationalfilterconfiguration)> | yes |  | The relational filter configurations included in the configuration details of the Amazon Web Services Glue data source. |
| `autoImportDataQualityResult` | boolean | no |  | Specifies whether to automatically import data quality metrics as part of the data source run. |
| `catalogName` | string | no | length 1..128 | The catalog name in the Amazon Web Services Glue run configuration. |

### GlueRunConfigurationOutput

- Kind: structure
- The configuration details of the Amazon Web Services Glue data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID included in the configuration details of the Amazon Web Services Glue data source. |
| `region` | string | no | length 4..16; pattern `[a-z]{2}-?(iso\|gov)?-{1}[a-z]*-{1}[0-9]` | The Amazon Web Services region included in the configuration details of the Amazon Web Services Glue data source. |
| `dataAccessRole` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]{1,128}$` | The data access role included in the configuration details of the Amazon Web Services Glue data source. |
| `relationalFilterConfigurations` | list<[RelationalFilterConfiguration](shapes-3.md#relationalfilterconfiguration)> | yes |  | The relational filter configurations included in the configuration details of the Amazon Web Services Glue data source. |
| `autoImportDataQualityResult` | boolean | no |  | Specifies whether to automatically import data quality metrics as part of the data source run. |
| `catalogName` | string | no | length 1..128 | The catalog name in the Amazon Web Services Glue run configuration. |

### GlueSelfGrantStatusOutput

- Kind: structure
- The details of the self granting status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `selfGrantStatusDetails` | list<[SelfGrantStatusDetail](shapes-3.md#selfgrantstatusdetail)> | yes |  | The details for the self granting status for a Glue data source. |

### MatchClause

- Kind: union
- A clause to match a query pattern

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationPattern` | [RelationPattern](shapes-3.md#relationpattern) | no |  | The pattern describing the query's relational traversal. |
| `entityPattern` | [EntityPattern](shapes-2.md#entitypattern) | no |  | The pattern describing the entities for the query to traverse. |

### OutputLocation

- Kind: union
- The output location for a notebook export in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Destination](shapes-3.md#s3destination) | no |  | The Amazon Simple Storage Service destination for the notebook export. |

### PackageConfig

- Kind: structure
- The package configuration for a notebook run environment in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packageManager` | [PackageManager](shapes-2.md#packagemanager) | yes | model default `"UV"` | The package manager for the notebook run environment. The default value is `UV`. |
| `packageSpecification` | string | no | length ..10240 | The package specification content for the notebook run environment. The maximum length is 10240 characters. |

### Permissions

- Kind: union
- The asset permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | list<[S3Permission](shapes-3.md#s3permission)> | no |  | The S3 details of the asset permissions. |

### PhysicalConnectionRequirements

- Kind: structure
- Physical connection requirements of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetId` | string | no | length ..32; pattern `^subnet-[a-z0-9]+$` | The subnet ID of the physical connection requirements of a connection. |
| `subnetIdList` | list<string> | no | length 1..50 | The subnet ID list of the physical connection requirements of a connection. |
| `securityGroupIdList` | list<string> | no | length 0..50 | The group ID list of the physical connection requirements of a connection. |
| `availabilityZone` | string | no | length 1..255 | The availability zone of the physical connection requirements of a connection. |

### PhysicalEndpoint

- Kind: structure
- The physical endpoints of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsLocation` | [AwsLocation](shapes-1.md#awslocation) | no |  | The location of a connection. |
| `glueConnectionName` | string | no |  | The Amazon Web Services Glue connection name. |
| `glueConnectionNames` | list<string> | no | length 1..16 | The Amazon Web Services Glue connection names in the physical endpoint. |
| `glueConnection` | [GlueConnection](shapes-3.md#glueconnection) | no |  | The Amazon Web Services Glue connection. |
| `enableTrustedIdentityPropagation` | boolean | no |  | Specified whether trusted identity propagation for the connection is enabled. |
| `host` | string | no |  | The host in the physical endpoints of a connection. |
| `port` | integer | no |  | The port in the physical endpoints of a connection. |
| `protocol` | [Protocol](shapes-3.md#protocol) | no |  | The protocol in the physical endpoints of a connection. |
| `stage` | string | no |  | The stage in the physical endpoints of a connection. |

### PredictionConfiguration

- Kind: structure
- The configuration of the prediction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `businessNameGeneration` | [BusinessNameGenerationConfiguration](shapes-1.md#businessnamegenerationconfiguration) | no |  | The business name generation mechanism. |

### ProjectDeletionError

- Kind: structure
- Specifies the error message that is returned if the operation cannot be successfully completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The code of the project deletion error. |
| `message` | string | no |  | The message of the project deletion error. |

### ProjectDesignation

- Kind: enum

| Value | Description |
|---|---|
| `OWNER` |  |
| `CONTRIBUTOR` |  |
| `PROJECT_CATALOG_STEWARD` |  |
| `USER_CREATED_DESIGNATION` |  |

### ProjectGrantFilter

- Kind: union
- The project grant filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainUnitFilter` | [DomainUnitFilterForProject](shapes-1.md#domainunitfilterforproject) | no |  | The domain unit filter of the project grant filter. |

### ProjectPolicyGrantPrincipal

- Kind: structure
- The project policy grant principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectDesignation` | [ProjectDesignation](shapes-3.md#projectdesignation) | yes |  | The project designation of the project policy grant principal. |
| `userCreatedDesignationId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the user-created designation granted to the project principal. Required when `projectDesignation` is `USER_CREATED_DESIGNATION`; must not be provided otherwise. |
| `projectIdentifier` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The project ID of the project policy grant principal. |
| `projectGrantFilter` | [ProjectGrantFilter](shapes-3.md#projectgrantfilter) | no |  | The project grant filter of the project policy grant principal. |

### ProjectProfileAction

- Kind: enum

| Value | Description |
|---|---|
| `DISASSOCIATE` |  |

### ProjectProfileSummary

- Kind: structure
- The summary of a project profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID of the project profile. |
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project profile. |
| `name` | string | yes | length 1..64; pattern `^[\w -]+$`; sensitive | The name of a project profile. |
| `description` | string | no | length ..2048; sensitive | The description of the project profile. |
| `status` | [Status](shapes-3.md#status) | no |  | The status of a project profile. |
| `createdBy` | string | yes |  | The user who created the project profile. |
| `createdAt` | timestamp | no |  | The timestamp of when the project profile was created. |
| `lastUpdatedAt` | timestamp | no |  | The timestamp at which a project profile was last updated. |
| `domainUnitId` | string | no | length 1..256; pattern `^[a-z0-9_\-]+$` | The domain unit ID of the project profile. |

### ProjectStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `MOVING` |  |

### ProjectSummary

- Kind: structure
- The details of a Amazon DataZone project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of a Amazon DataZone domain where the project exists. |
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of a project. |
| `name` | string | yes | length 1..64; pattern `^[\w -]+$`; sensitive | The name of a project. |
| `description` | string | no | length ..2048; sensitive | The description of a project. |
| `projectStatus` | [ProjectStatus](shapes-3.md#projectstatus) | no |  | The status of the project. |
| `failureReasons` | list<[ProjectDeletionError](shapes-3.md#projectdeletionerror)> | no |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `createdBy` | string | yes |  | The Amazon DataZone user who created the project. |
| `createdAt` | timestamp | no |  | The timestamp of when a project was created. |
| `updatedAt` | timestamp | no |  | The timestamp of when the project was updated. |
| `domainUnitId` | string | no | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |
| `projectCategory` | string | no |  | The category of the project. |

### ProjectsForRule

- Kind: structure
- Specifies projects in which the rule is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `selectionMode` | [RuleScopeSelectionMode](shapes-3.md#rulescopeselectionmode) | yes |  | The selection mode of the rule. |
| `specificProjects` | list<string> | no | length 1.. | The specific projects in which the rule is created. |

### Protocol

- Kind: enum

| Value | Description |
|---|---|
| `ATHENA` |  |
| `GLUE_INTERACTIVE_SESSION` |  |
| `HTTPS` |  |
| `JDBC` |  |
| `LIVY` |  |
| `ODBC` |  |
| `PRISM` |  |

### ProvisioningConfiguration

- Kind: union
- The provisioning configuration of the blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lakeFormationConfiguration` | [LakeFormationConfiguration](shapes-2.md#lakeformationconfiguration) | no |  | The Lake Formation configuration of the Data Lake blueprint. |

### ProvisioningProperties

- Kind: union
- The provisioning properties of an environment blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudFormation` | [CloudFormationProperties](shapes-1.md#cloudformationproperties) | no |  | The cloud formation properties included as part of the provisioning properties of an environment blueprint. |

### PutResourceConfiguration

- Kind: structure
- The resource configuration that is used to configure the environment blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64 | The name of the resource configuration. |
| `description` | string | no |  | The description of the resource configuration. |
| `region` | string | yes | length 4..16; pattern `^[a-z]{2}-?(iso\|gov)?-{1}[a-z]*-{1}[0-9]$` | The Amazon Web Services Region of the resource configuration. |
| `parameters` | map<string, string> | yes |  | The parameters of the resource configuration. |

### RecommendationConfiguration

- Kind: structure
- The recommendation to be updated as part of the `UpdateDataSource` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enableBusinessNameGeneration` | boolean | no |  | Specifies whether automatic business name generation is to be enabled or not as part of the recommendation configuration. |

### RedshiftClusterStorage

- Kind: structure
- The details of the Amazon Redshift cluster storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | yes | length 1..63; pattern `^[0-9a-z].[a-z0-9\-]*$` | The name of an Amazon Redshift cluster. |

### RedshiftCredentialConfiguration

- Kind: structure
- The details of the credentials required to access an Amazon Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretManagerArn` | string | yes | length ..256; pattern `^arn:aws[^:]*:secretsmanager:[a-z]{2}-?(iso\|gov)?-{1}[a-z]*-{1}[0-9]:\d{12}:secret:.*$` | The ARN of a secret manager for an Amazon Redshift cluster. |

### RedshiftLineageSyncConfigurationInput

- Kind: structure
- The Amaon Redshift lineage sync configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Specifies whether the Amaon Redshift lineage sync configuration is enabled. |
| `schedule` | [LineageSyncSchedule](shapes-2.md#lineagesyncschedule) | no |  | The schedule of the Amaon Redshift lineage sync configuration. |

### RedshiftLineageSyncConfigurationOutput

- Kind: structure
- The Amaon Redshift lineage sync configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lineageJobId` | string | no |  | The lineage job ID of the Amaon Redshift lineage sync configuration. |
| `enabled` | boolean | no |  | Specifies whether the Amaon Redshift lineage sync configuration is enabled. |
| `schedule` | [LineageSyncSchedule](shapes-2.md#lineagesyncschedule) | no |  | The schedule of teh Amaon Redshift lineage sync configuration. |

### RedshiftRunConfigurationInput

- Kind: structure
- The configuration details of the Amazon Redshift data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataAccessRole` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]{1,128}$` | The data access role included in the configuration details of the Amazon Redshift data source. |
| `relationalFilterConfigurations` | list<[RelationalFilterConfiguration](shapes-3.md#relationalfilterconfiguration)> | yes |  | The relational filger configurations included in the configuration details of the Amazon Redshift data source. |
| `redshiftCredentialConfiguration` | [RedshiftCredentialConfiguration](shapes-3.md#redshiftcredentialconfiguration) | no |  |  |
| `redshiftStorage` | [RedshiftStorage](shapes-3.md#redshiftstorage) | no |  |  |

### RedshiftRunConfigurationOutput

- Kind: structure
- The configuration details of the Amazon Redshift data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account included in the configuration details of the Amazon Redshift data source. |
| `region` | string | no | length 4..16; pattern `[a-z]{2}-?(iso\|gov)?-{1}[a-z]*-{1}[0-9]` | The Amazon Web Services region included in the configuration details of the Amazon Redshift data source. |
| `dataAccessRole` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]{1,128}$` | The data access role included in the configuration details of the Amazon Redshift data source. |
| `relationalFilterConfigurations` | list<[RelationalFilterConfiguration](shapes-3.md#relationalfilterconfiguration)> | yes |  | The relational filger configurations included in the configuration details of the Amazon Redshift data source. |
| `redshiftCredentialConfiguration` | [RedshiftCredentialConfiguration](shapes-3.md#redshiftcredentialconfiguration) | no |  |  |
| `redshiftStorage` | [RedshiftStorage](shapes-3.md#redshiftstorage) | yes |  |  |

### RedshiftSelfGrantStatusOutput

- Kind: structure
- The details for the self granting status for an Amazon Redshift data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `selfGrantStatusDetails` | list<[SelfGrantStatusDetail](shapes-3.md#selfgrantstatusdetail)> | yes |  | The details for the self granting status for an Amazon Redshift data source. |

### RedshiftServerlessStorage

- Kind: structure
- The details of the Amazon Redshift Serverless workgroup storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | yes | length 3..64; pattern `^[a-z0-9-]+$` | The name of the Amazon Redshift Serverless workgroup. |

### RedshiftStorage

- Kind: union
- The details of the Amazon Redshift storage as part of the configuration of an Amazon Redshift data source run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `redshiftClusterSource` | [RedshiftClusterStorage](shapes-3.md#redshiftclusterstorage) | no |  | The details of the Amazon Redshift cluster source. |
| `redshiftServerlessSource` | [RedshiftServerlessStorage](shapes-3.md#redshiftserverlessstorage) | no |  | The details of the Amazon Redshift Serverless workgroup source. |

### RedshiftStorageProperties

- Kind: union
- The Amazon Redshift storage properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no | length ..256 | The cluster name in the Amazon Redshift storage properties. |
| `workgroupName` | string | no | length ..256 | The workgroup name in the Amazon Redshift storage properties. |

### Region

- Kind: union
- The Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `regionName` | string | no | length 4..16; pattern `^[a-z]{2}-?(iso\|gov)?-{1}[a-z]*-{1}[0-9]$` | The Amazon Web Services Region name. |
| `regionNamePath` | string | no | length 1..2048 | The region name path. |

### RejectChoice

- Kind: structure
- The details of the automatically generated business metadata that is rejected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `predictionTarget` | string | yes |  | Specifies the target (for example, a column name) where a prediction can be rejected. |
| `predictionChoices` | list<integer> | no |  | Specifies the the automatically generated business metadata that can be rejected. |

### RejectRule

- Kind: structure
- Specifies the rule and the threshold under which a prediction can be rejected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rule` | [RejectRuleBehavior](shapes-3.md#rejectrulebehavior) | no |  | Specifies whether you want to reject the top prediction for all targets or none. |
| `threshold` | float | no |  | The confidence score that specifies the condition at which a prediction can be rejected. |

### RejectRuleBehavior

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `NONE` |  |

### RelationDirection

- Kind: enum

| Value | Description |
|---|---|
| `IN` |  |
| `OUT` |  |

### RelationPattern

- Kind: structure
- The pattern describing the query's relational traversal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationType` | [RelationType](shapes-3.md#relationtype) | yes |  | The type of relation to query. |
| `relationDirection` | [RelationDirection](shapes-3.md#relationdirection) | yes |  | The direction to query. |
| `maxPathLength` | integer | no | range 1..5 | The number of hops to query. |

### RelationType

- Kind: enum

| Value | Description |
|---|---|
| `LINEAGE` |  |

### RelationalFilterConfiguration

- Kind: structure
- The relational filter configuration for the data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `databaseName` | string | yes | length 1..128 | The database name specified in the relational filter configuration for the data source. |
| `schemaName` | string | no | length 1..128 | The schema name specified in the relational filter configuration for the data source. |
| `filterExpressions` | list<[FilterExpression](shapes-1.md#filterexpression)> | no |  | The filter expressions specified in the relational filter configuration for the data source. |

### ResolutionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `MANUAL` |  |

### Resource

- Kind: structure
- The details of a provisioned resource of this Amazon DataZone environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provider` | string | no |  | The provider of a provisioned resource of this Amazon DataZone environment. |
| `name` | string | no |  | The name of a provisioned resource of this Amazon DataZone environment. |
| `value` | string | yes |  | The value of a provisioned resource of this Amazon DataZone environment. |
| `type` | string | yes |  | The type of a provisioned resource of this Amazon DataZone environment. |

### ResourceConfiguration

- Kind: structure
- The details of the resource configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes |  | The identifier of the resource configuration. |
| `name` | string | yes |  | The name of the resource configuration. |
| `description` | string | no |  | The description of the resource configuration. |
| `region` | string | yes | length 4..16; pattern `^[a-z]{2}-?(iso\|gov)?-{1}[a-z]*-{1}[0-9]$` | The Amazon Web Services Region of the resource configuration. |
| `parameters` | map<string, string> | yes |  | The parameters of the resource configuration. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceTag

- Kind: structure
- The resource tag of the project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[\w \.:/=+@-]+$` | The key of the resource tag of the project. |
| `value` | string | yes | length ..256; pattern `^[\w \.:/=+@-]*$` | The value of the resource tag of the project. |
| `source` | [ResourceTagSource](shapes-3.md#resourcetagsource) | yes |  | The source of the resource tag of the project. |

### ResourceTagParameter

- Kind: structure
- The resource tag parameter of the project profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[\w \.:/=+@-]+$` | The key of the resource tag parameter of the project profile. |
| `value` | string | yes | length ..256; pattern `^[\w \.:/=+@-]*$` | The value of the resource tag parameter key of the project profile. |
| `isValueEditable` | boolean | yes |  | Specifies whether the value of the resource tag parameter of the project profile is editable at the project level. |

### ResourceTagSource

- Kind: enum

| Value | Description |
|---|---|
| `PROJECT` |  |
| `PROJECT_PROFILE` |  |

### ResultItem

- Kind: union
- Resulting entity from the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lineageNode` | [LineageNodeItem](shapes-2.md#lineagenodeitem) | no |  | Resulting data lineage node from the query. |

### RowFilter

- Kind: union
- The row filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expression` | [RowFilterExpression](shapes-3.md#rowfilterexpression) | no |  | The expression of the row filter. |
| `and` | list<[RowFilter](shapes-3.md#rowfilter)> | no |  | The 'and' clause of the row filter. |
| `or` | list<[RowFilter](shapes-3.md#rowfilter)> | no |  | The 'or' clause of the row filter. |

### RowFilterConfiguration

- Kind: structure
- The row filter configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rowFilter` | [RowFilter](shapes-3.md#rowfilter) | yes |  | The row filter. |
| `sensitive` | boolean | no | model default `true` | Specifies whether the row filter is sensitive. |

### RowFilterExpression

- Kind: union
- The row filter expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `equalTo` | [EqualToExpression](shapes-1.md#equaltoexpression) | no |  | The 'equal to' clause of the row filter expression. |
| `notEqualTo` | [NotEqualToExpression](shapes-2.md#notequaltoexpression) | no |  | The 'no equal to' clause of the row filter expression. |
| `greaterThan` | [GreaterThanExpression](shapes-2.md#greaterthanexpression) | no |  | The 'greater than' clause of the row filter expression. |
| `lessThan` | [LessThanExpression](shapes-2.md#lessthanexpression) | no |  | The 'less than' clause of the row filter expression. |
| `greaterThanOrEqualTo` | [GreaterThanOrEqualToExpression](shapes-2.md#greaterthanorequaltoexpression) | no |  | The 'greater than or equal to' clause of the filter expression. |
| `lessThanOrEqualTo` | [LessThanOrEqualToExpression](shapes-2.md#lessthanorequaltoexpression) | no |  | The 'less than or equal to' clause of the row filter expression. |
| `isNull` | [IsNullExpression](shapes-2.md#isnullexpression) | no |  | The 'is null' clause of the row filter expression. |
| `isNotNull` | [IsNotNullExpression](shapes-2.md#isnotnullexpression) | no |  | The 'is not null' clause of the row filter expression. |
| `in` | [InExpression](shapes-2.md#inexpression) | no |  | The 'in' clause of the row filter expression. |
| `notIn` | [NotInExpression](shapes-2.md#notinexpression) | no |  | The 'not in' clause of the row filter expression. |
| `like` | [LikeExpression](shapes-2.md#likeexpression) | no |  | The 'like' clause of the row filter expression. |
| `notLike` | [NotLikeExpression](shapes-2.md#notlikeexpression) | no |  | The 'not like' clause of the row filter expression. |

### RuleAction

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_LISTING_CHANGE_SET` |  |
| `CREATE_SUBSCRIPTION_REQUEST` |  |

### RuleDetail

- Kind: union
- The details of a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadataFormEnforcementDetail` | [MetadataFormEnforcementDetail](shapes-2.md#metadataformenforcementdetail) | no |  | The enforcement detail of the metadata form. |
| `glossaryTermEnforcementDetail` | [GlossaryTermEnforcementDetail](shapes-2.md#glossarytermenforcementdetail) | no |  | The enforcement details of a glossary term that's part of the metadata rule. |

### RuleScope

- Kind: structure
- The scope of a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetType` | [AssetTypesForRule](shapes-3.md#assettypesforrule) | no |  | The asset type included in the rule scope. |
| `dataProduct` | boolean | no |  | The data product included in the rule scope. |
| `project` | [ProjectsForRule](shapes-3.md#projectsforrule) | no |  | The project included in the rule scope. |

### RuleScopeSelectionMode

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `SPECIFIC` |  |

### RuleSummary

- Kind: structure
- The summary of the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the rule. |
| `revision` | string | no | length 1..64 | The revision of the rule. |
| `ruleType` | [RuleType](shapes-3.md#ruletype) | no |  | The type of the rule. |
| `name` | string | no | length 1..256; pattern `^[\w -]+$`; sensitive | The name of the rule. |
| `targetType` | [RuleTargetType](shapes-3.md#ruletargettype) | no |  | The target type of the rule. |
| `target` | [RuleTarget](shapes-3.md#ruletarget) | no |  | The target of the rule. |
| `action` | [RuleAction](shapes-3.md#ruleaction) | no |  | The action of the rule. |
| `scope` | [RuleScope](shapes-3.md#rulescope) | no |  | The scope of the rule. |
| `updatedAt` | timestamp | no |  | The timestamp at which the rule was last updated. |
| `lastUpdatedBy` | string | no |  | The timestamp at which the rule was last updated. |

### RuleTarget

- Kind: union
- The target of the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainUnitTarget` | [DomainUnitTarget](shapes-1.md#domainunittarget) | no |  | The ID of the domain unit. |

### RuleTargetType

- Kind: enum

| Value | Description |
|---|---|
| `DOMAIN_UNIT` |  |

### RuleType

- Kind: enum

| Value | Description |
|---|---|
| `METADATA_FORM_ENFORCEMENT` |  |
| `GLOSSARY_TERM_ENFORCEMENT` |  |

### RunStatisticsForAssets

- Kind: structure
- The asset statistics from the data source run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `added` | integer | no |  | The `added` statistic for the data source run. |
| `updated` | integer | no |  | The `updated` statistic for the data source run. |
| `unchanged` | integer | no |  | The `unchanged` statistic for the data source run. |
| `skipped` | integer | no |  | The `skipped` statistic for the data source run. |
| `failed` | integer | no |  | The `failed` statistic for the data source run. |

### S3Destination

- Kind: structure
- The Amazon Simple Storage Service destination for a notebook export in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | no | length 6..1024; pattern `^s3://.+$`; sensitive | The Amazon Simple Storage Service URI of the exported notebook. |

### S3File

- Kind: structure
- A single Amazon Simple Storage Service object to import as a notebook cell.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..1024; sensitive | The key of the Amazon Simple Storage Service object to import. |

### S3FilesLocation

- Kind: structure
- The Amazon Simple Storage Service objects to import as the cells of a notebook, specified as a bucket and an ordered list of object keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$`; sensitive | The name of the Amazon Simple Storage Service bucket that contains the files to import. |
| `fileList` | list<[S3File](shapes-3.md#s3file)> | yes | length 1..100 | The files to import. Cells are created in the order in which you list the files. You can specify between 1 and 100 files. |

### S3Permission

- Kind: enum

| Value | Description |
|---|---|
| `READ` |  |
| `WRITE` |  |

### S3PropertiesInput

- Kind: structure
- The Amazon S3 properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length ..2048; pattern `^s3://.+$` | The Amazon S3 URI that's part of the Amazon S3 properties of a connection. |
| `s3AccessGrantLocationId` | string | no | length ..64; pattern `^[a-zA-Z0-9\-]+$` | The Amazon S3 Access Grant location ID that's part of the Amazon S3 properties of a connection. |
| `registerS3AccessGrantLocation` | boolean | no |  | Specifies whether to register the Amazon S3 Access Grant location. |

### S3PropertiesOutput

- Kind: structure
- The Amazon S3 properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length ..2048; pattern `^s3://.+$` | The Amazon S3 URI that's part of the Amazon S3 properties of a connection. |
| `s3AccessGrantLocationId` | string | no | length ..64; pattern `^[a-zA-Z0-9\-]+$` | The Amazon S3 Access Grant location ID that's part of the Amazon S3 properties of a connection. |
| `registerS3AccessGrantLocation` | boolean | no |  | Specifies whether to register the Amazon S3 Access Grant location. |
| `status` | [ConnectionStatus](shapes-1.md#connectionstatus) | no |  | The status of the Amazon S3 connection. |
| `errorMessage` | string | no |  | The error message that gets displayed. |

### S3PropertiesPatch

- Kind: structure
- The Amazon S3 properties patch of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length ..2048; pattern `^s3://.+$` | The Amazon S3 URI that's part of the Amazon S3 properties patch of a connection. |
| `s3AccessGrantLocationId` | string | no | length ..64; pattern `^[a-zA-Z0-9\-]+$` | The Amazon S3 Access Grant location ID that's part of the Amazon S3 properties patch of a connection. |
| `registerS3AccessGrantLocation` | boolean | no |  | Specifies whether to register the Amazon S3 Access Grant location. |

### SageMakerRunConfigurationInput

- Kind: structure
- The Amazon SageMaker run configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trackingAssets` | map<string, list<string>> | yes | length 1..1 | The tracking assets of the Amazon SageMaker run. |

### SageMakerRunConfigurationOutput

- Kind: structure
- The Amazon SageMaker run configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon SageMaker account ID. |
| `region` | string | no | length 4..16; pattern `[a-z]{2}-?(iso\|gov)?-{1}[a-z]*-{1}[0-9]` | The Amazon SageMaker Region. |
| `trackingAssets` | map<string, list<string>> | yes | length 1..1 | The tracking assets of the Amazon SageMaker. |

### SearchInItem

- Kind: structure
- The details of the search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | string | yes | length 1..128 | The search attribute. |

### SearchOutputAdditionalAttribute

- Kind: enum

| Value | Description |
|---|---|
| `FORMS` |  |
| `TIME_SERIES_DATA_POINT_FORMS` |  |
| `TEXT_MATCH_RATIONALE` |  |

### SearchSort

- Kind: structure
- The details of the way to sort search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | string | yes | length 1..128 | The attribute detail of the way to sort search results. |
| `order` | [SortOrder](shapes-3.md#sortorder) | no |  | The order detail of the wya to sort search results. |

### SearchTypesResultItem

- Kind: union
- The details of the results of the `SearchTypes` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetTypeItem` | [AssetTypeItem](shapes-1.md#assettypeitem) | no |  | The asset type included in the results of the `SearchTypes` action. |
| `formTypeItem` | [FormTypeData](shapes-2.md#formtypedata) | no |  | The form type included in the results of the `SearchTypes` action. |
| `lineageNodeTypeItem` | [LineageNodeTypeItem](shapes-2.md#lineagenodetypeitem) | no |  | The details of a data lineage node type. |

### SelfGrantStatus

- Kind: enum

| Value | Description |
|---|---|
| `GRANT_PENDING` |  |
| `REVOKE_PENDING` |  |
| `GRANT_IN_PROGRESS` |  |
| `REVOKE_IN_PROGRESS` |  |
| `GRANTED` |  |
| `GRANT_FAILED` |  |
| `REVOKE_FAILED` |  |

### SelfGrantStatusDetail

- Kind: structure
- The details for the self granting status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `databaseName` | string | yes | length 1..128 | The name of the database used for the data source. |
| `schemaName` | string | no | length 1..128 | The name of the schema used in the data source. |
| `status` | [SelfGrantStatus](shapes-3.md#selfgrantstatus) | yes |  | The self granting status of the data source. |
| `failureCause` | string | no |  | The reason for why the operation failed. |

### SelfGrantStatusOutput

- Kind: union
- The details for the self granting status for a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueSelfGrantStatus` | [GlueSelfGrantStatusOutput](shapes-3.md#glueselfgrantstatusoutput) | no |  | The details for the self granting status for a Glue data source. |
| `redshiftSelfGrantStatus` | [RedshiftSelfGrantStatusOutput](shapes-3.md#redshiftselfgrantstatusoutput) | no |  | The details for the self granting status for an Amazon Redshift data source. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request has exceeded the specified service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### SortFieldAccountPool

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |

### SortFieldConnection

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |

### SortFieldProject

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |

### SortKey

- Kind: enum

| Value | Description |
|---|---|
| `CREATED_AT` |  |
| `UPDATED_AT` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### SourceLocation

- Kind: union
- The source location for a notebook import in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | string | no | length 1..1024; pattern `^s3://.+$`; sensitive | The Amazon Simple Storage Service URI of the notebook source file. |
| `s3Files` | [S3FilesLocation](shapes-3.md#s3fileslocation) | no |  | The Amazon Simple Storage Service objects to import as the notebook's cells. One cell is created for each object, in the order in which you list them. |

### SparkEmrPropertiesInput

- Kind: structure
- The Spark EMR properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `computeArn` | string | no | length ..2048; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:(elasticmapreduce\|emr-serverless\|emr-containers):.*` | The compute ARN of Spark EMR. |
| `instanceProfileArn` | string | no | length ..256 | The instance profile ARN of Spark EMR. |
| `javaVirtualEnv` | string | no | length ..256 | The java virtual env of the Spark EMR. |
| `logUri` | string | no | length ..256 | The log URI of the Spark EMR. |
| `pythonVirtualEnv` | string | no | length ..256 | The Python virtual env of the Spark EMR. |
| `runtimeRole` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]*$` | The runtime role of the Spark EMR. |
| `trustedCertificatesS3Uri` | string | no | length ..256 | The certificates S3 URI of the Spark EMR. |
| `managedEndpointArn` | string | no | length ..2048 | The managed endpoint ARN of the EMR on EKS cluster. |

### SparkEmrPropertiesPatch

- Kind: structure
- The Spark EMR properties patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `computeArn` | string | no | length ..2048; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:(elasticmapreduce\|emr-serverless\|emr-containers):.*` | The compute ARN in the Spark EMR properties patch. |
| `instanceProfileArn` | string | no | length ..256 | The instance profile ARN in the Spark EMR properties patch. |
| `javaVirtualEnv` | string | no | length ..256 | The Java virtual evn in the Spark EMR properties patch. |
| `logUri` | string | no | length ..256 | The log URI in the Spark EMR properties patch. |
| `pythonVirtualEnv` | string | no | length ..256 | The Python virtual env in the Spark EMR properties patch. |
| `runtimeRole` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]*$` | The runtime role in the Spark EMR properties patch. |
| `trustedCertificatesS3Uri` | string | no | length ..256 | The trusted certificates S3 URI in the Spark EMR properties patch. |
| `managedEndpointArn` | string | no | length ..2048 | The managed endpoint ARN of the EMR on EKS cluster. |

### SparkGlueArgs

- Kind: structure
- The Spark Amazon Web Services Glue args.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connection` | string | no |  | The connection in the Spark Amazon Web Services Glue args. |

### SparkGluePropertiesInput

- Kind: structure
- The Spark Amazon Web Services Glue properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `additionalArgs` | [SparkGlueArgs](shapes-3.md#sparkglueargs) | no |  | The additional args in the Spark Amazon Web Services Glue properties. |
| `glueConnectionName` | string | no | length ..256 | The Amazon Web Services Glue connection name in the Spark Amazon Web Services Glue properties. Specify either `glueConnectionName` or `glueConnectionNames`, but not both. |
| `glueConnectionNames` | list<string> | no | length 1..16 | The Amazon Web Services Glue connection names in the Spark Amazon Web Services Glue properties. Specify either `glueConnectionName` or `glueConnectionNames`, but not both. |
| `glueVersion` | string | no | length ..256 | The Amazon Web Services Glue version in the Spark Amazon Web Services Glue properties. |
| `idleTimeout` | integer | no |  | The idle timeout in the Spark Amazon Web Services Glue properties. |
| `javaVirtualEnv` | string | no | length ..256 | The Java virtual env in the Spark Amazon Web Services Glue properties. |
| `numberOfWorkers` | integer | no |  | The number of workers in the Spark Amazon Web Services Glue properties. |
| `pythonVirtualEnv` | string | no | length ..256 | The Python virtual env in the Spark Amazon Web Services Glue properties. |
| `workerType` | string | no | length ..256 | The worker type in the Spark Amazon Web Services Glue properties. |

### SparkGluePropertiesOutput

- Kind: structure
- The Spark Amazon Web Services Glue properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `additionalArgs` | [SparkGlueArgs](shapes-3.md#sparkglueargs) | no |  | The additional args in the Spark Amazon Web Services Glue properties. |
| `glueConnectionName` | string | no |  | The Amazon Web Services Glue connection name in the Spark Amazon Web Services Glue properties. |
| `glueConnectionNames` | list<string> | no | length 1..16 | The Amazon Web Services Glue connection names in the Spark Amazon Web Services Glue properties. |
| `glueVersion` | string | no |  | The Amazon Web Services Glue version in the Spark Amazon Web Services Glue properties. |
| `idleTimeout` | integer | no |  | The idle timeout in the Spark Amazon Web Services Glue properties. |
| `javaVirtualEnv` | string | no |  | The Java virtual env in the Spark Amazon Web Services Glue properties. |
| `numberOfWorkers` | integer | no |  | The number of workers in the Spark Amazon Web Services Glue properties. |
| `pythonVirtualEnv` | string | no |  | The Python virtual env in the Spark Amazon Web Services Glue properties. |
| `workerType` | string | no |  | The worker type in the Spark Amazon Web Services Glue properties. |

### SsoUserProfileDetails

- Kind: structure
- The SSO user profile detail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `username` | string | no | length 1..1024; pattern `^[a-zA-Z_0-9+=,.@-]+$`; sensitive | The username as part of the SSO user profile detail. |
| `firstName` | string | no | sensitive | The first name as part of the SSO user profile detail. |
| `lastName` | string | no | sensitive | The last name as part of the SSO user profile detail. |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### StorageConfig

- Kind: structure
- The storage configuration for a notebook run in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectS3Path` | string | no | length 1..1024; pattern `^s3://.+$` | The Amazon Simple Storage Service path for the project storage. |
| `kmsKeyArn` | string | no | length 1..1024; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ARN of the KMS key used for encryption. |

### SubscribedAsset

- Kind: structure
- The details of the asset for which the subscription grant is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the asset for which the subscription grant is created. |
| `assetRevision` | string | yes | length 1..64 | The revision of the asset for which the subscription grant is created. |
| `status` | [SubscriptionGrantStatus](shapes-3.md#subscriptiongrantstatus) | yes |  | The status of the asset for which the subscription grant is created. |
| `targetName` | string | no |  | The target name of the asset for which the subscription grant is created. |
| `failureCause` | [FailureCause](shapes-1.md#failurecause) | no |  | The failure cause included in the details of the asset for which the subscription grant is created. |
| `grantedTimestamp` | timestamp | no |  | The timestamp of when the subscription grant to the asset is created. |
| `failureTimestamp` | timestamp | no |  | The failure timestamp included in the details of the asset for which the subscription grant is created. |
| `assetScope` | [AssetScope](shapes-1.md#assetscope) | no |  | The asset scope of the subscribed asset. |
| `permissions` | [Permissions](shapes-3.md#permissions) | no |  | The asset permissions. |

### SubscribedAssetListing

- Kind: structure
- The details of the published asset for which the subscription grant is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the published asset for which the subscription grant is created. |
| `entityRevision` | string | no | length 1..64 | The revision of the published asset for which the subscription grant is created. |
| `entityType` | string | no | length 1..256; pattern `^[^\.]*` | The type of the published asset for which the subscription grant is created. |
| `forms` | string | no |  | The forms attached to the published asset for which the subscription grant is created. |
| `glossaryTerms` | list<[DetailedGlossaryTerm](shapes-1.md#detailedglossaryterm)> | no |  | The glossary terms attached to the published asset for which the subscription grant is created. |
| `assetScope` | [AssetScope](shapes-1.md#assetscope) | no |  | The asset scope of the subscribed asset listing. |
| `permissions` | [Permissions](shapes-3.md#permissions) | no |  | The asset permissions. |

### SubscribedGroup

- Kind: structure
- The group that subscribes to the asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the subscribed group. |
| `name` | string | no | length 1..1024; pattern `^[a-zA-Z_0-9+=,.@-]+$`; sensitive | The name of the subscribed group. |

### SubscribedGroupInput

- Kind: structure
- The details of the subscribed group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the subscribed group. |

### SubscribedIamPrincipal

- Kind: structure
- The IAM principal that subscribes to the asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalArn` | string | no | length 1..255; pattern `^arn:aws[^:]*:iam::\d{12}:(role\|user)(/[\w+=,.@-]*)*/[\w+=,.@-]+$` | The ARN of the subscribed IAM principal. |

### SubscribedIamPrincipalInput

- Kind: structure
- The details of the subscribed IAM principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no | length 1..255; pattern `^arn:aws[^:]*:iam::\d{12}:(role\|user)(/[\w+=,.@-]*)*/[\w+=,.@-]+$` | The ARN of the subscribed IAM principal. |

### SubscribedListing

- Kind: structure
- The details of the published asset for which the subscription grant is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the published asset for which the subscription grant is created. |
| `revision` | string | no | length 1..64 | The revision of the published asset for which the subscription grant is created. |
| `name` | string | yes | length 1..64 | The name of the published asset for which the subscription grant is created. |
| `description` | string | yes | length ..2048; sensitive | The description of the published asset for which the subscription grant is created. |
| `item` | [SubscribedListingItem](shapes-3.md#subscribedlistingitem) | yes |  | The published asset for which the subscription grant is created. |
| `ownerProjectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project of the published asset for which the subscription grant is created. |
| `ownerProjectName` | string | no |  | The name of the project that owns the published asset for which the subscription grant is created. |

### SubscribedListingInput

- Kind: structure
- The published asset for which the subscription grant is to be created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the published asset for which the subscription grant is to be created. |

### SubscribedListingItem

- Kind: union
- The published asset for which the subscription grant is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetListing` | [SubscribedAssetListing](shapes-3.md#subscribedassetlisting) | no |  | The asset for which the subscription grant is created. |
| `productListing` | [SubscribedProductListing](shapes-3.md#subscribedproductlisting) | no |  | The data product listing. |

### SubscribedPrincipalInput

- Kind: union
- The principal that is to be given a subscriptiong grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `project` | [SubscribedProjectInput](shapes-3.md#subscribedprojectinput) | no |  | The project that is to be given a subscription grant. |
| `user` | [SubscribedUserInput](shapes-3.md#subscribeduserinput) | no |  | The subscribed user. |
| `group` | [SubscribedGroupInput](shapes-3.md#subscribedgroupinput) | no |  | The subscribed group. |
| `iam` | [SubscribedIamPrincipalInput](shapes-3.md#subscribediamprincipalinput) | no |  | The subscribed IAM principal. |

### SubscribedProductListing

- Kind: structure
- The data product listing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product listing. |
| `entityRevision` | string | no | length 1..64 | The revision of the data product listing. |
| `glossaryTerms` | list<[DetailedGlossaryTerm](shapes-1.md#detailedglossaryterm)> | no |  | The glossary terms of the data product listing. |
| `name` | string | no |  | The name of the data product listing. |
| `description` | string | no |  | The description of the data product listing. |
| `assetListings` | list<[AssetInDataProductListingItem](shapes-1.md#assetindataproductlistingitem)> | no |  | The data assets of the data product listing. |

### SubscribedProject

- Kind: structure
- The project that has the subscription grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that has the subscription grant. |
| `name` | string | no | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the project that has the subscription grant. |

### SubscribedProjectInput

- Kind: structure
- The project that is to be given a subscription grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that is to be given a subscription grant. |

### SubscribedUserInput

- Kind: structure
- The subscribed user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the subscribed user. |

### SubscriptionGrantCreationMode

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `MANUAL` |  |

### SubscriptionGrantOverallStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `GRANT_FAILED` |  |
| `REVOKE_FAILED` |  |
| `GRANT_AND_REVOKE_FAILED` |  |
| `COMPLETED` |  |
| `INACCESSIBLE` |  |

### SubscriptionGrantStatus

- Kind: enum

| Value | Description |
|---|---|
| `GRANT_PENDING` |  |
| `REVOKE_PENDING` |  |
| `GRANT_IN_PROGRESS` |  |
| `REVOKE_IN_PROGRESS` |  |
| `GRANTED` |  |
| `REVOKED` |  |
| `GRANT_FAILED` |  |
| `REVOKE_FAILED` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
