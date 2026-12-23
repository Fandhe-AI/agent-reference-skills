---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json
---

# Amazon DataZone data types (datazone) (part 1/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `datazone`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json#L951-L957 (shape `AllDomainUnitsGrantFilter`, lines 951-957 of the model file, verbatim):

```json
    "com.amazonaws.datazone#AllDomainUnitsGrantFilter": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The grant filter for all domain units.</p>"
      }
    },
```

## Options / Props

### AcceptChoice

- Kind: structure
- Specifies the prediction (aka, the automatically generated piece of metadata) and the target (for example, a column name) that can be accepted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `predictionTarget` | string | yes |  | Specifies the target (for example, a column name) where a prediction can be accepted. |
| `predictionChoice` | integer | no |  | Specifies the prediction (aka, the automatically generated piece of metadata) that can be accepted. |
| `editedValue` | string | no | length 1..5000; sensitive | The edit of the prediction. |

### AcceptRule

- Kind: structure
- Specifies the rule and the threshold under which a prediction can be accepted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rule` | [AcceptRuleBehavior](shapes-1.md#acceptrulebehavior) | no |  | Specifies whether you want to accept the top prediction for all targets or none. |
| `threshold` | float | no |  | The confidence score that specifies the condition at which a prediction can be accepted. |

### AcceptRuleBehavior

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `NONE` |  |

### AcceptedAssetScope

- Kind: structure
- The accepted asset scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The asset ID of the accepted asset scope. |
| `filterIds` | list<string> | yes |  | The filter IDs of the accepted asset scope. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccountInfo

- Kind: structure
- The account information within an account pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccountId` | string | yes | pattern `^\d{12}$` | The account ID. |
| `supportedRegions` | list<string> | yes | length 1..3 | The regions supported for an account within an account pool. |
| `awsAccountName` | string | no | length 1..256; sensitive | The account name. |

### AccountSource

- Kind: union
- The source of accounts for the account pool. In the current release, it's either a static list of accounts provided by the customer or a custom Amazon Web Services Lambda handler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accounts` | list<[AccountInfo](shapes-1.md#accountinfo)> | no | length 1..25 | The static list of accounts within an account pool. |
| `customAccountPoolHandler` | [CustomAccountPoolHandler](shapes-1.md#customaccountpoolhandler) | no |  | The custom Amazon Web Services Lambda handler within an account pool. |

### ActionParameters

- Kind: union
- The parameters of the environment action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsConsoleLink` | [AwsConsoleLinkParameters](shapes-1.md#awsconsolelinkparameters) | no |  | The console link specified as part of the environment action. |

### AddToProjectMemberPoolPolicyGrantDetail

- Kind: structure
- The details of the policy grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeChildDomainUnits` | boolean | no |  | Specifies whether the policy grant is applied to child domain units. |

### AdditionalAttributes

- Kind: structure
- Additional details on the queried entity that can be requested in the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `formNames` | list<string> | no | length 1..10 | Names of forms on the query entity that can be requested in the response. |

### AggregationListItem

- Kind: structure
- An aggregation list item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | string | yes | length 1..128 | An attribute on which to compute aggregations. |
| `displayValue` | string | no | length 1..100 | The display value of the aggregation list item. Supported values include `value` and `glossaryTerm.name`. |

### AggregationOutput

- Kind: structure
- The aggregation for an attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | string | no | length 1..128 | The attribute for this aggregation. |
| `displayValue` | string | no | length 1..100 | The display value of the aggregation output item. |
| `items` | list<[AggregationOutputItem](shapes-1.md#aggregationoutputitem)> | no |  | A list of aggregation output items. |

### AggregationOutputItem

- Kind: structure
- An aggregation output item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | no |  | The attribute value of the aggregation output item. |
| `count` | integer | no |  | The count of the aggregation output item. |
| `displayValue` | string | no |  | The display value of the aggregation. If the attribute being aggregated corresponds to the id of a public resource, the service automatically resolves the id to the provided display value. |

### AllDomainUnitsGrantFilter

- Kind: structure
- The grant filter for all domain units.

(no members)

### AllUsersGrantFilter

- Kind: structure
- The all users grant filter.

(no members)

### AmazonQPropertiesInput

- Kind: structure
- The Amazon Q properties of the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isEnabled` | boolean | yes |  | Specifies whether Amazon Q is enabled for the connection. |
| `profileArn` | string | no | length ..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:[0-9]*:.*` | The profile ARN of the connection's Amazon Q properties. |
| `authMode` | string | no | length ..128 | The authentication mode of the connection's Amazon Q properties. |

### AmazonQPropertiesOutput

- Kind: structure
- The Amazon Q properties of the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isEnabled` | boolean | yes |  | Specifies whether Amazon Q is enabled for the connection. |
| `profileArn` | string | no | length ..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:[0-9]*:.*` | The profile ARN of the connection's Amazon Q properties. |
| `authMode` | string | no | length ..128 | The authentication mode of the connection's Amazon Q properties. |

### AmazonQPropertiesPatch

- Kind: structure
- The Amazon Q properties of the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isEnabled` | boolean | yes |  | Specifies whether Amazon Q is enabled for the connection. |
| `profileArn` | string | no | length ..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:[0-9]*:.*` | The profile ARN of the connection's Amazon Q properties. |
| `authMode` | string | no | length ..128 | The authentication mode of the connection's Amazon Q properties. |

### AssetFilterSummary

- Kind: structure
- The summary of the asset filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset filter. |
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the asset filter lives. |
| `assetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data asset. |
| `name` | string | yes | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the asset filter. |
| `description` | string | no | length ..2048; sensitive | The description of the asset filter. |
| `status` | [FilterStatus](shapes-1.md#filterstatus) | no |  | The status of the asset filter. |
| `effectiveColumnNames` | list<string> | no |  | The effective column names of the asset filter. |
| `effectiveRowFilter` | string | no |  | The effective row filter of the asset filter. |
| `createdAt` | timestamp | no |  | The timestamp at which the asset filter was created. |
| `errorMessage` | string | no |  | The error message that is displayed if the action does not succeed. |

### AssetInDataProductListingItem

- Kind: structure
- The listing of the asset in a data product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityId` | string | no |  | The entity ID of the listing of the asset in a data product. |
| `entityRevision` | string | no |  | The entity revision of the listing of the asset in a data product. |
| `entityType` | string | no |  | The entity type of the listing of the asset in a data product. |

### AssetOwnershipTransfer

- Kind: structure
- The details of an asset ownership transfer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [AssetOwnershipTransferStatus](shapes-1.md#assetownershiptransferstatus) | yes |  | The status of the ownership transfer. Valid values:<br>- `IN_PROGRESS` — The transfer is in progress. Requests that change the asset or its listing fail until the transfer completes.<br>- `SUCCEEDED` — The transfer completed. The target project owns the asset, its listing, and the subscriptions to the asset.<br>- `FAILED` — The transfer didn't complete, and the service rolled back its changes. The source project owns the asset. |
| `sourceProjectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that owned the asset when the transfer started. |
| `targetProjectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that the asset is transferred to. |
| `startedAt` | timestamp | no |  | The timestamp of when the transfer started. |
| `updatedAt` | timestamp | no |  | The timestamp of when the status of the transfer was last updated. |

### AssetOwnershipTransferStatus

- Kind: enum
- The state of an asset ownership transfer, which indicates whether the transfer is in progress, succeeded, or failed.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### AssetRevision

- Kind: structure
- The revision of an inventory asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | no | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The Amazon DataZone user who created the inventory asset. |
| `id` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the inventory asset revision. |
| `revision` | string | no | length 1..64 | The revision details of the inventory asset. |
| `createdBy` | string | no |  | The Amazon DataZone user who created the asset revision. |
| `createdAt` | timestamp | no |  | The timestamp of when an inventory asset revison was created. |

### AssetScope

- Kind: structure
- The asset scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The asset ID of the asset scope. |
| `filterIds` | list<string> | yes |  | The filter IDs of the asset scope. |
| `status` | string | yes |  | The status of the asset scope. |
| `scopeName` | string | no |  | The name of the materialized asset scope. |
| `errorMessage` | string | no |  | The error message of the asset scope. |

### AssetTargetNameMap

- Kind: structure
- The name map for assets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the inventory asset. |
| `targetName` | string | yes |  | The target name in the asset target name map. |

### AssetTypeItem

- Kind: structure
- The details of the asset type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain where the asset type exists. |
| `name` | string | yes | length 1..256; pattern `^[^\.]*` | The name of the asset type. |
| `revision` | string | yes | length 1..64 | The revision of the asset type. |
| `description` | string | no | length ..2048; sensitive | The description of the asset type. |
| `formsOutput` | map<string, [FormEntryOutput](shapes-1.md#formentryoutput)> | yes | length 0..10 | The forms included in the details of the asset type. |
| `owningProjectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone project that owns the asset type. |
| `originDomainId` | string | no | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain where the asset type was originally created. |
| `originProjectId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone project where the asset type exists. |
| `createdAt` | timestamp | no |  | The timestamp of when the asset type was created. |
| `createdBy` | string | no |  | The Amazon DataZone user who created the asset type. |
| `updatedAt` | timestamp | no |  | The timestamp of when the asset type was updated. |
| `updatedBy` | string | no |  | The Amazon DataZone user who updated the asset type. |

### AthenaPropertiesInput

- Kind: structure
- The Amazon Athena properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | no | length ..64 | The Amazon Athena workgroup name of a connection. |

### AthenaPropertiesOutput

- Kind: structure
- The Amazon Athena properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | no | length ..64 | The Amazon Athena workgroup name of a connection. |

### AthenaPropertiesPatch

- Kind: structure
- The Amazon Athena properties patch of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workgroupName` | string | no | length ..64 | The Amazon Athena workgroup name of a connection. |

### AttributeEntityType

- Kind: enum

| Value | Description |
|---|---|
| `ASSET` |  |
| `LISTING` |  |

### AttributeError

- Kind: structure
- The attribute error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributeIdentifier` | string | yes | length 1..256 | The attribute ID as part of the attribute error. |
| `code` | string | yes |  | The code generated as part of the attribute error. |
| `message` | string | yes |  | The message generated as part of the attribute error. |

### AttributeInput

- Kind: structure
- The attribute input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributeIdentifier` | string | yes | length 1..256 | The ID of the attribute. |
| `forms` | list<[FormInput](shapes-1.md#forminput)> | yes | length 0..10; sensitive | The metadata forms as part of the attribute input. |

### AuthType

- Kind: enum

| Value | Description |
|---|---|
| `IAM_IDC` |  |
| `DISABLED` |  |

### AuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `OAUTH2` |  |
| `CUSTOM` |  |

### AuthorizationCodeProperties

- Kind: structure
- The authorization code properties of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationCode` | string | no | length 1..4096 | The authorization code of a connection. |
| `redirectUri` | string | no | length ..512 | The redirect URI of a connection. |

### AwsAccount

- Kind: union
- The account ID of a project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccountId` | string | no | pattern `^\d{12}$` | The account ID of a project. |
| `awsAccountIdPath` | string | no | length 1..2048 | The account ID path of a project. |

### AwsConsoleLinkParameters

- Kind: structure
- The parameters of the console link specified as part of the environment action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | no |  | The URI of the console link specified as part of the environment action. |

### AwsLocation

- Kind: structure
- The location of a project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessRole` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]*$` | The access role of a connection. |
| `awsAccountId` | string | no | pattern `^\d{12}$` | The account ID of a connection. |
| `awsRegion` | string | no | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Region of a connection. |
| `iamConnectionId` | string | no | length ..128 | The IAM connection ID of a connection. |

### BasicAuthenticationCredentials

- Kind: structure
- The basic authentication credentials of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userName` | string | no | length ..512; pattern `^\S+$` | The user name for the connecion. |
| `password` | string | no | length ..512; pattern `^.*$` | The password for a connection. |

### BatchGetAttributeOutput

- Kind: structure
- The results of the BatchGetAttribute action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributeIdentifier` | string | yes | length 1..256 | The attribute ID. |
| `forms` | list<[FormOutput](shapes-1.md#formoutput)> | no | length 0..10 | The metadata forms that are part of the results of the BatchGetAttribute action. |

### BatchPutAttributeOutput

- Kind: structure
- The results of the BatchPutAttribute action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributeIdentifier` | string | yes | length 1..256 | The attribute ID. |

### BlueprintCategory

- Kind: enum

| Value | Description |
|---|---|
| `TOOLING` |  |

### BusinessNameGenerationConfiguration

- Kind: structure
- The configuration of the business name generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Specifies whether the business name generation is enabled. |

### CellInformation

- Kind: structure
- The information about a cell in a notebook run in Amazon SageMaker Unified Studio.

(no members)

### ChangeAction

- Kind: enum

| Value | Description |
|---|---|
| `PUBLISH` |  |
| `UNPUBLISH` |  |

### CloudFormationProperties

- Kind: structure
- Part of the provisioning properties of the environment blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateUrl` | string | yes |  | The template URL of the cloud formation provisioning properties of the environment blueprint. |

### ColumnFilterConfiguration

- Kind: structure
- The column configuration of the asset filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includedColumnNames` | list<string> | no |  | Specifies whether to include column names. |

### ComputeConfig

- Kind: structure
- The compute configuration for a notebook run in Amazon SageMaker Unified Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceType` | string | no | pattern `^(ml\|sc)\.[a-z][0-9]+[a-z]*\.[a-z0-9]+$` | The instance type for the notebook run compute. |
| `environmentVersion` | string | no |  | The environment version for the notebook run compute. |

### ComputeEnvironments

- Kind: enum

| Value | Description |
|---|---|
| `SPARK` |  |
| `ATHENA` |  |
| `PYTHON` |  |

### ConfigurableActionParameter

- Kind: structure
- The details of the parameters for the configurable environment action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The key of the configurable action parameter. |
| `value` | string | no |  | The value of the configurable action parameter. |

### ConfigurableActionTypeAuthorization

- Kind: enum

| Value | Description |
|---|---|
| `IAM` |  |
| `HTTPS` |  |

### ConfigurableEnvironmentAction

- Kind: structure
- The configurable action of a Amazon DataZone environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of a configurable action in a Amazon DataZone environment. |
| `auth` | [ConfigurableActionTypeAuthorization](shapes-1.md#configurableactiontypeauthorization) | no |  | The authentication type of a configurable action of a Amazon DataZone environment. |
| `parameters` | list<[ConfigurableActionParameter](shapes-1.md#configurableactionparameter)> | yes |  | The parameters of a configurable action in a Amazon DataZone environment. |

### Configuration

- Kind: structure
- The configuration of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `classification` | string | no | length ..64; pattern `^[\w][\w\.\-\_]*$` | The classification of the connection configuration. |
| `properties` | map<string, string> | no |  | The properties of the connection configuration. |

### ConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `FAILED` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There is a conflict while performing this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ConnectionCredentials

- Kind: structure
- The credentials of a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | no |  | The access key ID of a connection. |
| `secretAccessKey` | string | no |  | The secret access key of a connection. |
| `sessionToken` | string | no |  | The session token of a connection credentials. |
| `expiration` | timestamp | no |  | The expiration of the connection credentials. |

### ConnectionScope

- Kind: enum

| Value | Description |
|---|---|
| `DOMAIN` |  |
| `PROJECT` |  |

### ConnectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |
| `READY` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETED` |  |

### ConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `ATHENA` |  |
| `BIGQUERY` |  |
| `DATABRICKS` |  |
| `DOCUMENTDB` |  |
| `DYNAMODB` |  |
| `HYPERPOD` |  |
| `IAM` |  |
| `MYSQL` |  |
| `OPENSEARCH` |  |
| `ORACLE` |  |
| `POSTGRESQL` |  |
| `REDSHIFT` |  |
| `S3` |  |
| `SAPHANA` |  |
| `SNOWFLAKE` |  |
| `SPARK` |  |
| `SQLSERVER` |  |
| `TERADATA` |  |
| `VERTICA` |  |
| `WORKFLOWS_MWAA` |  |
| `AMAZON_Q` |  |
| `MLFLOW` |  |
| `VPC` |  |
| `GIT` | A Git connection type. |
| `ICEBERGRESTCATALOG` | A generic Iceberg REST catalog connection type. |
| `SNOWFLAKEICEBERGRESTCATALOG` | A Snowflake Horizon (Iceberg REST) catalog connection type. |
| `DATABRICKSICEBERGRESTCATALOG` | A Databricks Unity Catalog (Iceberg REST) connection type. |
| `WORKDAYICEBERGRESTCATALOG` | A Workday Data Connect (Iceberg REST) catalog connection type. |
| `WORKDAYLDQ` | A Workday Live Data Query connection type. |

### CreateAssetTypePolicyGrantDetail

- Kind: structure
- The details of the policy grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeChildDomainUnits` | boolean | no |  | Specifies whether the policy grant is applied to child domain units. |

### CreateDomainUnitPolicyGrantDetail

- Kind: structure
- The details of the policy grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeChildDomainUnits` | boolean | no |  | Specifies whether the policy grant is applied to child domain units. |

### CreateEnvironmentProfilePolicyGrantDetail

- Kind: structure
- The details of the policy grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainUnitId` | string | no | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |

### CreateFormTypePolicyGrantDetail

- Kind: structure
- The details of the policy grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeChildDomainUnits` | boolean | no |  | Specifies whether the policy grant is applied to child domain units. |

### CreateGlossaryPolicyGrantDetail

- Kind: structure
- The details of the policy grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeChildDomainUnits` | boolean | no |  | Specifies whether the policy grant is applied to child domain units. |

### CreateProjectFromProjectProfilePolicyGrantDetail

- Kind: structure
- Specifies whether to create a project from project profile policy grant details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeChildDomainUnits` | boolean | no |  | Specifies whether to include child domain units when creating a project from project profile policy grant details |
| `projectProfiles` | list<string> | no |  | Specifies project profiles when creating a project from project profile policy grant details |

### CreateProjectPolicyGrantDetail

- Kind: structure
- The details of the policy grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeChildDomainUnits` | boolean | no |  | Specifies whether the policy grant is applied to child domain units. |

### CustomAccountPoolHandler

- Kind: structure
- The custom Amazon Web Services Lambda handler within an account pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaFunctionArn` | string | yes | pattern `^arn:(?:aws\|aws-cn\|aws-us-gov):lambda:(?:[a-z]{2}(?:-gov)?-[a-z]+-\d{1,}):(\d{12}):function:[a-zA-Z0-9-_]+(?::[a-zA-Z0-9-_]+)?(?:\$[\w-]+)?$` | The ARN of the Amazon Web Services Lambda function for the custom Amazon Web Services Lambda handler. |
| `lambdaExecutionRoleArn` | string | no | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]*$` | The ARN of the IAM role that enables Amazon SageMaker Unified Studio to invoke the Amazon Web Services Lambda funtion if the account source is the custom account pool handler. |

### CustomParameter

- Kind: structure
- The details of user parameters of an environment blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyName` | string | yes | pattern `^[a-zA-Z_][a-zA-Z0-9_]*$` | The key name of the parameter. |
| `description` | string | no | length ..2048; sensitive | The description of the parameter. |
| `fieldType` | string | yes |  | The filed type of the parameter. |
| `defaultValue` | string | no |  | The default value of the parameter. |
| `isEditable` | boolean | no |  | Specifies whether the parameter is editable. |
| `isOptional` | boolean | no |  | Specifies whether the custom parameter is optional. |
| `isUpdateSupported` | boolean | no |  | Specifies whether a parameter value can be updated after creation. |

### DataAssetActivityStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `PUBLISHING_FAILED` |  |
| `SUCCEEDED_CREATED` |  |
| `SUCCEEDED_UPDATED` |  |
| `SKIPPED_ALREADY_IMPORTED` |  |
| `SKIPPED_ARCHIVED` |  |
| `SKIPPED_NO_ACCESS` |  |
| `UNCHANGED` |  |

### DataProductItem

- Kind: structure
- The data product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemType` | [DataProductItemType](shapes-1.md#dataproductitemtype) | yes |  | The type of the data product. |
| `identifier` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product. |
| `revision` | string | no | length 1..64 | The revision of the data product. |
| `glossaryTerms` | list<string> | no | length 1..2 | The glossary terms of the data product. |

### DataProductItemType

- Kind: enum

| Value | Description |
|---|---|
| `ASSET` |  |

### DataProductRevision

- Kind: structure
- The data product revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | no | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the data product revision lives. |
| `id` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data product revision. |
| `revision` | string | no | length 1..64 | The data product revision. |
| `createdAt` | timestamp | no |  | The timestamp at which the data product revision was created. |
| `createdBy` | string | no |  | The user who created the data product revision. |

### DataProductStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `CREATING` |  |
| `CREATE_FAILED` |  |

### DataSourceErrorMessage

- Kind: structure
- The details of the error message that is returned if the operation cannot be successfully completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorType` | [DataSourceErrorType](shapes-1.md#datasourceerrortype) | yes |  | The type of the error message that is returned if the operation cannot be successfully completed. |
| `errorDetail` | string | no |  | The details of the error message that is returned if the operation cannot be successfully completed. |

### DataSourceErrorType

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_DENIED_EXCEPTION` |  |
| `CONFLICT_EXCEPTION` |  |
| `INTERNAL_SERVER_EXCEPTION` |  |
| `RESOURCE_NOT_FOUND_EXCEPTION` |  |
| `SERVICE_QUOTA_EXCEEDED_EXCEPTION` |  |
| `THROTTLING_EXCEPTION` |  |
| `VALIDATION_EXCEPTION` |  |

### DataSourceRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `REQUESTED` |  |
| `RUNNING` |  |
| `FAILED` |  |
| `PARTIALLY_SUCCEEDED` |  |
| `SUCCESS` |  |

### DataSourceRunType

- Kind: enum

| Value | Description |
|---|---|
| `PRIORITIZED` |  |
| `SCHEDULED` |  |

### DataSourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `FAILED_CREATION` |  |
| `READY` |  |
| `UPDATING` |  |
| `FAILED_UPDATE` |  |
| `RUNNING` |  |
| `DELETING` |  |
| `FAILED_DELETION` |  |

### DataZoneEntityType

- Kind: enum

| Value | Description |
|---|---|
| `DOMAIN_UNIT` |  |

### DeleteProgress

- Kind: structure
- The progress of a domain deletion, including the number of projects that Amazon DataZone successfully deleted. Amazon DataZone returns this structure in the response to a `GetDomain` request while a cascade deletion is in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `successfullyDeletedProjectCount` | integer | no |  | The number of projects that Amazon DataZone successfully deleted during the domain deletion. |

### Deployment

- Kind: structure
- The details of the last deployment of the environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The identifier of the last deployment of the environment. |
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) | no |  | The type of the last deployment of the environment. |
| `deploymentStatus` | [DeploymentStatus](shapes-1.md#deploymentstatus) | no |  | The status of the last deployment of the environment. |
| `failureReason` | [EnvironmentError](shapes-1.md#environmenterror) | no |  | The failure reason of the last deployment of the environment. |
| `messages` | list<string> | no |  | The messages of the last deployment of the environment. |
| `isDeploymentComplete` | boolean | no |  | Specifies whether the last deployment of the environment is complete. |

### DeploymentMode

- Kind: enum

| Value | Description |
|---|---|
| `ON_CREATE` |  |
| `ON_DEMAND` |  |

### DeploymentProperties

- Kind: structure
- The deployment properties of the Amazon DataZone blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTimeoutMinutes` | integer | no | range 1..225 | The start timeout of the environment blueprint deployment. |
| `endTimeoutMinutes` | integer | no | range 1..225 | The end timeout of the environment blueprint deployment. |

### DeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESSFUL` |  |
| `FAILED` |  |
| `PENDING_DEPLOYMENT` |  |

### DeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `CREATE` |  |
| `UPDATE` |  |
| `DELETE` |  |

### DesignationSummary

- Kind: structure
- The summary representation of a designation returned by `ListDesignations`. The summary omits the Cedar permit policy. Call `GetDesignation` to retrieve the full designation record including the policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain that contains the designation. |
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique ID of the designation. |
| `name` | string | yes | length 1..64; pattern `^[\w -]+$` | The name of the designation. The name is unique within the domain. |
| `description` | string | no | length ..2048; sensitive | A human-readable description of the designation and its intended use. |
| `designationType` | [DesignationType](shapes-1.md#designationtype) | no |  | The classification of this designation. Valid values:<br>- `MANAGED` — System-defined designation.<br>- `USER_CREATED` — User-created designation. |
| `deletionProtection` | boolean | yes |  | Specifies whether deletion protection is enabled for this designation. When `true`, `DeleteDesignation` is rejected until protection is disabled through `UpdateDesignation`. |
| `createdBy` | string | yes |  | The identifier of the Amazon DataZone user who created the designation. |
| `createdAt` | timestamp | no |  | The date and time when the designation was created. |
| `updatedAt` | timestamp | no |  | The date and time when the designation was last updated. |

### DesignationType

- Kind: enum
- The classification of a designation.

| Value | Description |
|---|---|
| `MANAGED` | System-defined designation that cannot be modified or deleted. |
| `USER_CREATED` | Created by a user via the CreateDesignation API. |

### DetailedGlossaryTerm

- Kind: structure
- Details of a glossary term attached to the inventory asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..256; sensitive | The name of a glossary term attached to the inventory asset. |
| `shortDescription` | string | no | length ..1024; sensitive | The shoft description of a glossary term attached to the inventory asset. |

### DomainStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `AVAILABLE` |  |
| `CREATION_FAILED` |  |
| `DELETING` |  |
| `DELETED` |  |
| `DELETION_FAILED` |  |

### DomainSummary

- Kind: structure
- A summary of a Amazon DataZone domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain. |
| `name` | string | yes | sensitive | A name of an Amazon DataZone domain. |
| `description` | string | no | sensitive | A description of an Amazon DataZone domain. |
| `arn` | string | yes |  | The ARN of the Amazon DataZone domain. |
| `managedAccountId` | string | yes |  | The identifier of the Amazon Web Services account that manages the domain. |
| `status` | [DomainStatus](shapes-1.md#domainstatus) | yes |  | The status of the Amazon DataZone domain. |
| `portalUrl` | string | no |  | The data portal URL for the Amazon DataZone domain. |
| `createdAt` | timestamp | yes |  | A timestamp of when a Amazon DataZone domain was created. |
| `lastUpdatedAt` | timestamp | no |  | A timestamp of when a Amazon DataZone domain was last updated. |
| `domainVersion` | [DomainVersion](shapes-1.md#domainversion) | no |  | The domain version. |

### DomainUnitDesignation

- Kind: enum

| Value | Description |
|---|---|
| `OWNER` |  |

### DomainUnitFilterForProject

- Kind: structure
- The domain unit filter of the project grant filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainUnit` | string | yes | length 1..256; pattern `^[a-z0-9_\-]+$` | The domain unit ID to use in the filter. |
| `includeChildDomainUnits` | boolean | no | model default `false` | Specifies whether to include child domain units. |

### DomainUnitGrantFilter

- Kind: union
- The grant filter for the domain unit. In the current release of Amazon DataZone, the only supported filter is the `allDomainUnitsGrantFilter`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allDomainUnitsGrantFilter` | [AllDomainUnitsGrantFilter](shapes-1.md#alldomainunitsgrantfilter) | no |  | Specifies a grant filter containing all domain units. |

### DomainUnitGroupProperties

- Kind: structure
- The properties of a domain unit group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupId` | string | no |  | The ID of the domain unit group. |

### DomainUnitOwnerProperties

- Kind: union
- The properties of the domain unit owner.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `user` | [DomainUnitUserProperties](shapes-1.md#domainunituserproperties) | no |  | Indicates that the domain unit owner is a user. |
| `group` | [DomainUnitGroupProperties](shapes-1.md#domainunitgroupproperties) | no |  | Indicates that the domain unit owner is a group. |

### DomainUnitPolicyGrantPrincipal

- Kind: structure
- The domain unit principal to whom the policy is granted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainUnitDesignation` | [DomainUnitDesignation](shapes-1.md#domainunitdesignation) | yes |  | Specifes the designation of the domain unit users. |
| `domainUnitIdentifier` | string | no | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |
| `domainUnitGrantFilter` | [DomainUnitGrantFilter](shapes-1.md#domainunitgrantfilter) | no |  | The grant filter for the domain unit. |

### DomainUnitSummary

- Kind: structure
- The summary of the domain unit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the domain unit summary. |
| `id` | string | yes | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit summary. |

### DomainUnitTarget

- Kind: structure
- The target for the domain unit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainUnitId` | string | yes | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |
| `includeChildDomainUnits` | boolean | no |  | Specifies whether to apply a rule to the child domain units. |

### DomainUnitUserProperties

- Kind: structure
- The properties of the domain unit user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | no |  | The ID of teh domain unit user. |

### DomainVersion

- Kind: enum

| Value | Description |
|---|---|
| `V1` |  |
| `V2` |  |

### EdgeDirection

- Kind: enum

| Value | Description |
|---|---|
| `UPSTREAM` |  |
| `DOWNSTREAM` |  |

### EnableSetting

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### EncryptionConfiguration

- Kind: structure
- The encryption configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the KMS key to use for encryption. This field is required only when `sseAlgorithm` is set to `aws:kms`. |
| `sseAlgorithm` | string | no |  | The server-side encryption algorithm to use. Valid values are AES256 for S3-managed encryption keys, or aws:kms for Amazon Web Services KMS-managed encryption keys. If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see [Permissions requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html). |

### EntityType

- Kind: enum

| Value | Description |
|---|---|
| `ASSET` |  |
| `DATA_PRODUCT` |  |

### EnvironmentActionSummary

- Kind: structure
- The details about the specified action configured for an environment. For example, the details of the specified console links for an analytics tool that is available in this environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The Amazon DataZone domain ID of the environment action. |
| `environmentId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The environment ID of the environment action. |
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment action. |
| `name` | string | yes |  | The name of the environment action. |
| `parameters` | [ActionParameters](shapes-1.md#actionparameters) | yes |  | The parameters of the environment action. |
| `description` | string | no |  | The environment action description. |

### EnvironmentConfigurationParameter

- Kind: structure
- The environment configuration parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^[a-zA-Z_][a-zA-Z0-9_]*$` | The name of the environment configuration parameter. |
| `value` | string | no |  | The value of the environment configuration parameter. |
| `isEditable` | boolean | no |  | Specifies whether the environment parameter is editable. |

### EnvironmentConfigurationParametersDetails

- Kind: structure
- The details of the environment configuration parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ssmPath` | string | no | length 1..2048 | Ssm path environment configuration parameters. |
| `parameterOverrides` | list<[EnvironmentConfigurationParameter](shapes-1.md#environmentconfigurationparameter)> | no |  | The parameter overrides. |
| `resolvedParameters` | list<[EnvironmentConfigurationParameter](shapes-1.md#environmentconfigurationparameter)> | no |  | The resolved environment configuration parameters. |

### EnvironmentConfigurationUserParameter

- Kind: structure
- The environment configuration user parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment. |
| `environmentBlueprintId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment blueprint. |
| `environmentResolvedAccount` | [EnvironmentResolvedAccount](shapes-1.md#environmentresolvedaccount) | no |  | Specifies the account/Region that is to be used during project creation for a particular blueprint. |
| `environmentConfigurationName` | string | no | length 1..64; pattern `^[\w -]+$`; sensitive | The environment configuration name. |
| `environmentParameters` | list<[EnvironmentParameter](shapes-1.md#environmentparameter)> | no |  | The environment parameters. |

### EnvironmentError

- Kind: structure
- The failure reasons for the environment deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The error code for the failure reason for the environment deployment. |
| `message` | string | yes |  | The error message for the failure reason for the environment deployment. |

### EnvironmentParameter

- Kind: structure
- The parameter details of an evironment profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of an environment profile parameter. |
| `value` | string | no |  | The value of an environment profile parameter. |

### EnvironmentProfileSummary

- Kind: structure
- The details of an environment profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[a-zA-Z0-9_-]{0,36}$` | The identifier of the environment profile. |
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the environment profile exists. |
| `awsAccountId` | string | no | pattern `^\d{12}$` | The identifier of an Amazon Web Services account in which an environment profile exists. |
| `awsAccountRegion` | string | no | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services Region in which an environment profile exists. |
| `createdBy` | string | yes |  | The Amazon DataZone user who created the environment profile. |
| `createdAt` | timestamp | no |  | The timestamp of when an environment profile was created. |
| `updatedAt` | timestamp | no |  | The timestamp of when the environment profile was updated. |
| `name` | string | yes | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the environment profile. |
| `description` | string | no | length ..2048; sensitive | The description of the environment profile. |
| `environmentBlueprintId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of a blueprint with which an environment profile is created. |
| `projectId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of a project in which an environment profile exists. |

### EnvironmentResolvedAccount

- Kind: structure
- Specifies the account/Region that is to be used during project creation for a particular blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccountId` | string | yes | pattern `^\d{12}$` | The ID of the resolved account. |
| `regionName` | string | yes | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The name of the resolved Region. |
| `sourceAccountPoolId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the account pool. |

### EnvironmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETE_FAILED` |  |
| `VALIDATION_FAILED` |  |
| `SUSPENDED` |  |
| `DISABLED` |  |
| `EXPIRED` |  |
| `DELETED` |  |
| `INACCESSIBLE` |  |

### EnvironmentSummary

- Kind: structure
- The details of an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectId` | string | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project in which the environment exists. |
| `id` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment. |
| `domainId` | string | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the environment exists. |
| `createdBy` | string | yes |  | The Amazon DataZone user who created the environment. |
| `createdAt` | timestamp | no |  | The timestamp of when the environment was created. |
| `updatedAt` | timestamp | no |  | The timestamp of when the environment was updated. |
| `name` | string | yes | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the environment. |
| `description` | string | no | length ..2048; sensitive | The description of the environment. |
| `environmentProfileId` | string | no | pattern `^[a-zA-Z0-9_-]{0,36}$`; model default `""` | The identifier of the environment profile with which the environment was created. |
| `awsAccountId` | string | no | pattern `^\d{12}$` | The identifier of the Amazon Web Services account in which an environment exists. |
| `awsAccountRegion` | string | no | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services Region in which an environment exists. |
| `provider` | string | yes |  | The provider of the environment. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | no |  | The status of the environment. |
| `environmentConfigurationId` | string | no | pattern `^[a-zA-Z0-9_-]{1,36}$`; sensitive | The configuration ID with which the environment is created. |
| `environmentConfigurationName` | string | no | length 1..64; pattern `^[\w -]+$`; sensitive | The configuration name with which the environment is created. |

### EqualToExpression

- Kind: structure
- Specifies whether the value is equal to an expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes |  | The name of the column. |
| `value` | string | yes |  | The value that might be equal to an expression. |

### FailureCause

- Kind: structure
- Specifies the error message that is returned if the operation cannot be successfully completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The description of the error message. |

### FailureReason

- Kind: structure
- The details of a resource deletion failure during a cascade deletion of the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The identifier of the resource that failed to delete. |
| `message` | string | no |  | The error message associated with the resource that failed to delete. |

### FileFormat

- Kind: enum
- The file format for a notebook export in Amazon SageMaker Unified Studio.

| Value | Description |
|---|---|
| `PDF` | Export the notebook as a PDF file. |
| `IPYNB` | Export the notebook as a Jupyter notebook (.ipynb) file. |

### Filter

- Kind: structure
- A search filter in Amazon DataZone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attribute` | string | yes | length 1..128 | A search filter attribute in Amazon DataZone. |
| `value` | string | no | length ..128; model default `""` | A search filter string value in Amazon DataZone. |
| `intValue` | long | no |  | A search filter integer value in Amazon DataZone. |
| `operator` | [FilterOperator](shapes-1.md#filteroperator) | no | model default `"EQ"` | Specifies the search filter operator. |

### FilterClause

- Kind: union
- A search filter clause in Amazon DataZone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [Filter](shapes-1.md#filter) | no |  | A search filter in Amazon DataZone. |
| `and` | list<[FilterClause](shapes-1.md#filterclause)> | no | length 1..100 | The 'and' search filter clause in Amazon DataZone. |
| `or` | list<[FilterClause](shapes-1.md#filterclause)> | no | length 1..100 | The 'or' search filter clause in Amazon DataZone. |

### FilterExpression

- Kind: structure
- A filter expression in Amazon DataZone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [FilterExpressionType](shapes-1.md#filterexpressiontype) | yes |  | The search filter explresison type. |
| `expression` | string | yes | length 1..2048 | The search filter expression. |

### FilterExpressionType

- Kind: enum

| Value | Description |
|---|---|
| `INCLUDE` |  |
| `EXCLUDE` |  |

### FilterOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQ` |  |
| `LE` |  |
| `LT` |  |
| `GE` |  |
| `GT` |  |
| `TEXT_SEARCH` |  |

### FilterStatus

- Kind: enum

| Value | Description |
|---|---|
| `VALID` |  |
| `INVALID` |  |

### FormEntryInput

- Kind: structure
- The details of the form entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `typeIdentifier` | string | yes | length 1..385; pattern `^(?!\.)[\w\.]*\w$` | The type ID of the form entry. |
| `typeRevision` | string | yes | length 1..64 | The type revision of the form entry. |
| `required` | boolean | no |  | Specifies whether a form entry is required. |

### FormEntryOutput

- Kind: structure
- The details of the form entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `typeName` | string | yes | length 1..128; pattern `^(amazon.datazone.)?(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$`; sensitive | The name of the type of the form entry. |
| `typeRevision` | string | yes | length 1..64 | The type revision of the form entry. |
| `required` | boolean | no |  | Specifies whether a form entry is required. |

### FormInput

- Kind: structure
- The details of a metadata form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `formName` | string | yes | length 1..128; pattern `^(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$` | The name of the metadata form. |
| `typeIdentifier` | string | no | length 1..385; pattern `^(?!\.)[\w\.]*\w$` | The ID of the metadata form type. |
| `typeRevision` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The revision of the metadata form type. |
| `content` | string | no | length ..300000 | The content of the metadata form. |

### FormOutput

- Kind: structure
- The details of a metadata form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `formName` | string | yes | length 1..128; pattern `^(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$` | The name of the metadata form. |
| `typeName` | string | no | length 1..128; pattern `^(amazon.datazone.)?(?![0-9_])\w+$\|^_\w*[a-zA-Z0-9]\w*$`; sensitive | The name of the metadata form type. |
| `typeRevision` | string | no | length 1..64 | The revision of the metadata form type. |
| `content` | string | no |  | The content of the metadata form. |

### FormTypeStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### GitMetadata

- Kind: structure
- The Git metadata for a notebook sync operation in Amazon SageMaker Unified Studio. Contains information about the Git repository, branch, and commit associated with the notebook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectionId` | string | yes | length 1..40; pattern `^[a-zA-Z0-9_-]+$` | The identifier of the Git connection. |
| `repository` | string | yes | length 1..512; sensitive | The name of the Git repository. |
| `branch` | string | yes | length 1..256; sensitive | The name of the Git branch. |
| `commitHash` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]+$` | The commit hash in the Git repository. |
| `fileName` | string | no | length 1..255 | The name of the file in the Git repository. |
| `committedAt` | timestamp | no |  | The timestamp of when the commit was made. |
| `commitMessage` | string | no | length 0..2048; sensitive | The commit message associated with the Git commit. |

### GitPropertiesInput

- Kind: structure
- Contains the Git connection properties that you specify when creating a Git connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `codeConnectionArn` | string | yes | length ..256; pattern `^arn:aws[^:]*:(codeconnections\|codestar-connections):[a-z0-9\-]+:\d{12}:connection/[a-f0-9\-]+$` | The ARN of the CodeConnections connection used to connect to the Git repository. |
| `repositoryId` | string | yes | length ..256; pattern `^[a-zA-Z0-9._\-]+(/[a-zA-Z0-9._\-]+)+$` | The ID of the Git repository. This is the owner and repository name, for example, owner/repo-name. |
| `defaultBranch` | string | yes | length ..256; pattern `^[a-zA-Z0-9._\-/]+$` | The default branch of the Git repository. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
