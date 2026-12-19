---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog/service/2015-12-10/service-catalog-2015-12-10.json
---

# AWS Service Catalog data types (service-catalog)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `service-catalog`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog/service/2015-12-10/service-catalog-2015-12-10.json#L2273-L2283 (shape `CopyOption`, lines 2273-2283 of the model file, verbatim):

```json
    "com.amazonaws.servicecatalog#CopyOption": {
      "type": "enum",
      "members": {
        "CopyTags": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "CopyTags"
          }
        }
      }
    },
```

## Options / Props

### AccessLevelFilter

- Kind: structure
- The access level to use to filter results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [AccessLevelFilterKey](shapes-1.md#accesslevelfilterkey) | no |  | The access level.<br>- `Account` - Filter results based on the account.<br>- `Role` - Filter results based on the federated role of the specified user.<br>- `User` - Filter results based on the specified user. |
| `Value` | string | no |  | The user to which the access level applies. The only supported value is `self`. |

### AccessLevelFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `Account` |  |
| `Role` |  |
| `User` |  |

### AccessStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `UNDER_CHANGE` |  |
| `DISABLED` |  |

### BudgetDetail

- Kind: structure
- Information about a budget.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BudgetName` | string | no | length 1..100 | Name of the associated budget. |

### ChangeAction

- Kind: enum

| Value | Description |
|---|---|
| `ADD` |  |
| `MODIFY` |  |
| `REMOVE` |  |

### CloudWatchDashboard

- Kind: structure
- Information about a CloudWatch dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the CloudWatch dashboard. |

### CodeStarParameters

- Kind: structure
- The subtype containing details about the Codestar connection `Type`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionArn` | string | yes | length 1..1224; pattern `^arn:[a-z0-9][-.a-z0-9]{0,62}:codestar-connections:([a-z0-9][-.a-z0-9]{0,62})?:([a-z0-9][-.a-z0-9]{0,62})?:[^/].{0,1023}$` | The CodeStar ARN, which is the connection between Service Catalog and the external repository. |
| `Repository` | string | yes | length 1..100 | The specific repository where the product’s artifact-to-be-synced resides, formatted as "Account/Repo." |
| `Branch` | string | yes | length 1..250 | The specific branch where the artifact resides. |
| `ArtifactPath` | string | yes | length 1..4096 | The absolute path wehre the artifact resides within the repo and branch, formatted as "folder/file.json." |

### ConstraintDetail

- Kind: structure
- Information about a constraint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConstraintId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the constraint. |
| `Type` | string | no | length 1..1024 | The type of constraint.<br>- `LAUNCH`<br>- `NOTIFICATION`<br>- STACKSET<br>- `TEMPLATE` |
| `Description` | string | no | length 0..2000 | The description of the constraint. |
| `Owner` | string | no | pattern `^[0-9]{12}$` | The owner of the constraint. |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the product the constraint applies to. Note that a constraint applies to a specific instance of a product within a certain portfolio. |
| `PortfolioId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the portfolio the product resides in. The constraint applies only to the instance of the product that lives within this portfolio. |

### ConstraintSummary

- Kind: structure
- Summary information about a constraint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | length 1..1024 | The type of constraint.<br>- `LAUNCH`<br>- `NOTIFICATION`<br>- STACKSET<br>- `TEMPLATE` |
| `Description` | string | no | length 0..2000 | The description of the constraint. |

### CopyOption

- Kind: enum

| Value | Description |
|---|---|
| `CopyTags` |  |

### CopyProductStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### DescribePortfolioShareType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORGANIZATION` |  |
| `ORGANIZATIONAL_UNIT` |  |
| `ORGANIZATION_MEMBER_ACCOUNT` |  |

### DuplicateResourceException

- Kind: structure (error, client)
- The specified resource is a duplicate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### EngineWorkflowResourceIdentifier

- Kind: structure
- The ID for the provisioned product resources that are part of a resource group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UniqueTag` | [UniqueTagResourceIdentifier](shapes-1.md#uniquetagresourceidentifier) | no |  | The unique key-value pair for a tag that identifies provisioned product resources. |

### EngineWorkflowStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |

### EvaluationType

- Kind: enum

| Value | Description |
|---|---|
| `STATIC` |  |
| `DYNAMIC` |  |

### ExecutionParameter

- Kind: structure
- Details of an execution parameter value that is passed to a self-service action when executed on a provisioned product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..50 | The name of the execution parameter. |
| `Type` | string | no | length 1..1024 | The execution parameter type. |
| `DefaultValues` | list<string> | no | length 0..25 | The default values for the execution parameter. |

### FailedServiceActionAssociation

- Kind: structure
- An object containing information about the error, along with identifying information about the self-service action and its associations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceActionId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. For example, `act-fs7abcd89wxyz`. |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. For example, `prod-abcdzk7xy33qa`. |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. For example, `pa-4abcdjnxjj6ne`. |
| `ErrorCode` | [ServiceActionAssociationErrorCode](shapes-1.md#serviceactionassociationerrorcode) | no |  | The error code. Valid values are listed below. |
| `ErrorMessage` | string | no | length 1..1024 | A text description of the error. |

### InvalidParametersException

- Kind: structure (error, client)
- One or more parameters provided to the operation are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### InvalidStateException

- Kind: structure (error, client)
- An attempt was made to modify a resource that is in a state that is not valid. Check your resources to ensure that they are in valid states before retrying the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### LastSync

- Kind: structure
- Provides details about the product's connection sync and contains the following sub-fields.<br>- `LastSyncTime`<br>- `LastSyncStatus`<br>- `LastSyncStatusMessage`<br>- `LastSuccessfulSyncTime`<br>- `LastSuccessfulSyncProvisioningArtifactID`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastSyncTime` | timestamp | no |  | The time of the last attempted sync from the repository to the Service Catalog product. |
| `LastSyncStatus` | [LastSyncStatus](shapes-1.md#lastsyncstatus) | no |  | The current status of the sync. Responses include `SUCCEEDED` or `FAILED`. |
| `LastSyncStatusMessage` | string | no |  | The sync's status message. |
| `LastSuccessfulSyncTime` | timestamp | no |  | The time of the latest successful sync from the source repo artifact to the Service Catalog product. |
| `LastSuccessfulSyncProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The ProvisioningArtifactID of the ProvisioningArtifact created from the latest successful sync. |

### LastSyncStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |

### LaunchPath

- Kind: structure
- A launch path object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the launch path. |
| `Name` | string | no |  | The name of the launch path. |

### LaunchPathSummary

- Kind: structure
- Summary information about a product path for a user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the product path. |
| `ConstraintSummaries` | list<[ConstraintSummary](shapes-1.md#constraintsummary)> | no |  | The constraints on the portfolio-product relationship. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | The tags associated with this product path. |
| `Name` | string | no |  | The name of the portfolio that contains the product. |

### LimitExceededException

- Kind: structure (error, client)
- The current limits of the service would have been exceeded by this operation. Decrease your resource use or increase your service limits and retry the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### ListRecordHistorySearchFilter

- Kind: structure
- The search filter to use when listing history records.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The filter key.<br>- `product` - Filter results based on the specified product identifier.<br>- `provisionedproduct` - Filter results based on the provisioned product identifier. |
| `Value` | string | no |  | The filter value. |

### ListTagOptionsFilters

- Kind: structure
- Filters to use when listing TagOptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The TagOption key. |
| `Value` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The TagOption value. |
| `Active` | boolean | no |  | The active state. |

### OperationNotSupportedException

- Kind: structure (error, client)
- The operation is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### OrganizationNode

- Kind: structure
- Information about the organization node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [OrganizationNodeType](shapes-1.md#organizationnodetype) | no |  | The organization node type. |
| `Value` | string | no | pattern `^(^[0-9]{12}$)\|(^arn:aws:organizations::\d{12}:organization\/o-[a-z0-9]{10,32})\|(^o-[a-z0-9]{10,32}$)\|(^arn:aws:organizations::\d{12}:ou\/o-[a-z0-9]{10,32}\/ou-[0-9a-z]{4,32}-[0-9a-z]{8,32}$)\|(^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$)$` | The identifier of the organization node. |

### OrganizationNodeType

- Kind: enum

| Value | Description |
|---|---|
| `ORGANIZATION` |  |
| `ORGANIZATIONAL_UNIT` |  |
| `ACCOUNT` |  |

### ParameterConstraints

- Kind: structure
- The constraints that the administrator has put on the parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedValues` | list<string> | no |  | The values that the administrator has allowed for the parameter. |
| `AllowedPattern` | string | no |  | A regular expression that represents the patterns that allow for `String` types. The pattern must match the entire parameter value provided. |
| `ConstraintDescription` | string | no |  | A string that explains a constraint when the constraint is violated. For example, without a constraint description, a parameter that has an allowed pattern of `[A-Za-z0-9]+` displays the following error message when the user specifies an invalid value:<br>`Malformed input-Parameter MyParameter must match pattern [A-Za-z0-9]+`<br>By adding a constraint description, such as must only contain letters (uppercase and lowercase) and numbers, you can display the following customized error message:<br>`Malformed input-Parameter MyParameter must only contain uppercase and lowercase letters and numbers.` |
| `MaxLength` | string | no |  | An integer value that determines the largest number of characters you want to allow for `String` types. |
| `MinLength` | string | no |  | An integer value that determines the smallest number of characters you want to allow for `String` types. |
| `MaxValue` | string | no |  | A numeric value that determines the largest numeric value you want to allow for `Number` types. |
| `MinValue` | string | no |  | A numeric value that determines the smallest numeric value you want to allow for `Number` types. |

### PortfolioDetail

- Kind: structure
- Information about a portfolio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `ARN` | string | no | length 1..150 | The ARN assigned to the portfolio. |
| `DisplayName` | string | no | length 1..100 | The name to use for display purposes. |
| `Description` | string | no | length 0..2000 | The description of the portfolio. |
| `CreatedTime` | timestamp | no |  | The UTC time stamp of the creation time. |
| `ProviderName` | string | no | length 1..50 | The name of the portfolio provider. |

### PortfolioShareDetail

- Kind: structure
- Information about the portfolio share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the recipient entity that received the portfolio share. The recipient entity can be one of the following:<br>1. An external account.<br>2. An organziation member account.<br>3. An organzational unit (OU).<br>4. The organization itself. (This shares with every account in the organization). |
| `Type` | [DescribePortfolioShareType](shapes-1.md#describeportfoliosharetype) | no |  | The type of the portfolio share. |
| `Accepted` | boolean | no | model default `false` | Indicates whether the shared portfolio is imported by the recipient account. If the recipient is in an organization node, the share is automatically imported, and the field is always set to true. |
| `ShareTagOptions` | boolean | no | model default `false` | Indicates whether TagOptions sharing is enabled or disabled for the portfolio share. |
| `SharePrincipals` | boolean | no | model default `false` | Indicates if `Principal` sharing is enabled or disabled for the portfolio share. |

### PortfolioShareType

- Kind: enum

| Value | Description |
|---|---|
| `IMPORTED` |  |
| `AWS_SERVICECATALOG` |  |
| `AWS_ORGANIZATIONS` |  |

### Principal

- Kind: structure
- Information about a principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalARN` | string | no | length 1..1000 | The ARN of the principal (user, role, or group). This field allows for an ARN with no `accountID`, with or without wildcard characters if the `PrincipalType` is an `IAM_PATTERN`.<br>For more information, review [associate-principal-with-portfolio](https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/associate-principal-with-portfolio.html#options) in the Amazon Web Services CLI Command Reference. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | no |  | The principal type. The supported value is `IAM` if you use a fully defined ARN, or `IAM_PATTERN` if you use an ARN with no `accountID`, with or without wildcard characters. |

### PrincipalType

- Kind: enum

| Value | Description |
|---|---|
| `IAM` |  |
| `IAM_PATTERN` |  |

### ProductSource

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |

### ProductType

- Kind: enum

| Value | Description |
|---|---|
| `CLOUD_FORMATION_TEMPLATE` |  |
| `MARKETPLACE` |  |
| `TERRAFORM_OPEN_SOURCE` |  |
| `TERRAFORM_CLOUD` |  |
| `EXTERNAL` |  |

### ProductViewAggregationValue

- Kind: structure
- A single product view aggregation value/count pair, containing metadata about each product to which the calling user has access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The value of the product view aggregation. |
| `ApproximateCount` | integer | no | model default `0` | An approximate count of the products that match the value. |

### ProductViewDetail

- Kind: structure
- Information about a product view.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductViewSummary` | [ProductViewSummary](shapes-1.md#productviewsummary) | no |  | Summary information about the product view. |
| `Status` | [Status](shapes-1.md#status) | no |  | The status of the product.<br>- `AVAILABLE` - The product is ready for use.<br>- `CREATING` - Product creation has started; the product is not ready for use.<br>- `FAILED` - An action failed. |
| `ProductARN` | string | no | length 1..150 | The ARN of the product. |
| `CreatedTime` | timestamp | no |  | The UTC time stamp of the creation time. |
| `SourceConnection` | [SourceConnectionDetail](shapes-1.md#sourceconnectiondetail) | no |  | A top level `ProductViewDetail` response containing details about the product’s connection. Service Catalog returns this field for the `CreateProduct`, `UpdateProduct`, `DescribeProductAsAdmin`, and `SearchProductAsAdmin` APIs. This response contains the same fields as the `ConnectionParameters` request, with the addition of the `LastSync` response. |

### ProductViewFilterBy

- Kind: enum

| Value | Description |
|---|---|
| `FullTextSearch` |  |
| `Owner` |  |
| `ProductType` |  |
| `SourceProductId` |  |

### ProductViewSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Title` |  |
| `VersionCount` |  |
| `CreationDate` |  |

### ProductViewSummary

- Kind: structure
- Summary information about a product view.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product view identifier. |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `Name` | string | no | length 0..8191 | The name of the product. |
| `Owner` | string | no | length 0..8191 | The owner of the product. Contact the product administrator for the significance of this value. |
| `ShortDescription` | string | no | length 0..8191 | Short description of the product. |
| `Type` | [ProductType](shapes-1.md#producttype) | no | length 0..8191 | The product type. Contact the product administrator for the significance of this value. If this value is `MARKETPLACE`, the product was created by Amazon Web Services Marketplace. |
| `Distributor` | string | no |  | The distributor of the product. Contact the product administrator for the significance of this value. |
| `HasDefaultPath` | boolean | no | model default `false` | Indicates whether the product has a default path. If the product does not have a default path, call ListLaunchPaths to disambiguate between paths. Otherwise, ListLaunchPaths is not required, and the output of ProductViewSummary can be used directly with DescribeProvisioningParameters. |
| `SupportEmail` | string | no | length 0..254 | The email contact information to obtain support for this Product. |
| `SupportDescription` | string | no | length 0..8191 | The description of the support for this Product. |
| `SupportUrl` | string | no | length 0..2083 | The URL information to obtain support for this Product. |

### PropertyKey

- Kind: enum

| Value | Description |
|---|---|
| `OWNER` |  |
| `LAUNCH_ROLE` |  |

### ProvisionedProductAttribute

- Kind: structure
- Information about a provisioned product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..1224; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}\|arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The user-friendly name of the provisioned product. |
| `Arn` | string | no | length 1..1224; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}\|arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the provisioned product. |
| `Type` | string | no |  | The type of provisioned product. The supported values are `CFN_STACK`, `CFN_STACKSET`, `TERRAFORM_OPEN_SOURCE`, `TERRAFORM_CLOUD`, and `EXTERNAL`. |
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioned product. |
| `Status` | [ProvisionedProductStatus](shapes-1.md#provisionedproductstatus) | no |  | The current status of the provisioned product.<br>- `AVAILABLE` - Stable state, ready to perform any operation. The most recent operation succeeded and completed.<br>- `UNDER_CHANGE` - Transitive state. Operations performed might not have valid results. Wait for an `AVAILABLE` status before performing operations.<br>- `TAINTED` - Stable state, ready to perform any operation. The stack has completed the requested operation but is not exactly what was requested. For example, a request to update to a new version failed and the stack rolled back to the current version.<br>- `ERROR` - An unexpected error occurred. The provisioned product exists but the stack is not running. For example, CloudFormation received a parameter value that was not valid and could not launch the stack.<br>- `PLAN_IN_PROGRESS` - Transitive state. The plan operations were performed to provision a new product, but resources have not yet been created. After reviewing the list of resources to be created, execute the plan. Wait for an `AVAILABLE` status before performing operations. |
| `StatusMessage` | string | no |  | The current status message of the provisioned product. |
| `CreatedTime` | timestamp | no |  | The UTC time stamp of the creation time. |
| `IdempotencyToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |
| `LastRecordId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The record identifier of the last request performed on this provisioned product. |
| `LastProvisioningRecordId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The record identifier of the last request performed on this provisioned product of the following types:<br>- ProvisionProduct<br>- UpdateProvisionedProduct<br>- ExecuteProvisionedProductPlan<br>- TerminateProvisionedProduct |
| `LastSuccessfulProvisioningRecordId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The record identifier of the last successful request performed on this provisioned product of the following types:<br>- ProvisionProduct<br>- UpdateProvisionedProduct<br>- ExecuteProvisionedProductPlan<br>- TerminateProvisionedProduct |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | One or more tags. |
| `PhysicalId` | string | no |  | The assigned identifier for the resource, such as an EC2 instance ID or an S3 bucket name. |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `ProductName` | string | no | length 0..8191 | The name of the product. |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `ProvisioningArtifactName` | string | no | length 0..8192 | The name of the provisioning artifact. |
| `UserArn` | string | no |  | The Amazon Resource Name (ARN) of the user. |
| `UserArnSession` | string | no |  | The ARN of the user in the session. This ARN might contain a session ID. |

### ProvisionedProductDetail

- Kind: structure
- Information about a provisioned product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..1224; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}\|arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The user-friendly name of the provisioned product. |
| `Arn` | string | no | length 1..1224; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}\|arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of the provisioned product. |
| `Type` | string | no |  | The type of provisioned product. The supported values are `CFN_STACK`, `CFN_STACKSET`, `TERRAFORM_OPEN_SOURCE`, `TERRAFORM_CLOUD`, and `EXTERNAL`. |
| `Id` | string | no |  | The identifier of the provisioned product. |
| `Status` | [ProvisionedProductStatus](shapes-1.md#provisionedproductstatus) | no |  | The current status of the provisioned product.<br>- `AVAILABLE` - Stable state, ready to perform any operation. The most recent operation succeeded and completed.<br>- `UNDER_CHANGE` - Transitive state. Operations performed might not have valid results. Wait for an `AVAILABLE` status before performing operations.<br>- `TAINTED` - Stable state, ready to perform any operation. The stack has completed the requested operation but is not exactly what was requested. For example, a request to update to a new version failed and the stack rolled back to the current version.<br>- `ERROR` - An unexpected error occurred. The provisioned product exists but the stack is not running. For example, CloudFormation received a parameter value that was not valid and could not launch the stack.<br>- `PLAN_IN_PROGRESS` - Transitive state. The plan operations were performed to provision a new product, but resources have not yet been created. After reviewing the list of resources to be created, execute the plan. Wait for an `AVAILABLE` status before performing operations. |
| `StatusMessage` | string | no |  | The current status message of the provisioned product. |
| `CreatedTime` | timestamp | no |  | The UTC time stamp of the creation time. |
| `IdempotencyToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |
| `LastRecordId` | string | no |  | The record identifier of the last request performed on this provisioned product. |
| `LastProvisioningRecordId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The record identifier of the last request performed on this provisioned product of the following types:<br>- ProvisionProduct<br>- UpdateProvisionedProduct<br>- ExecuteProvisionedProductPlan<br>- TerminateProvisionedProduct |
| `LastSuccessfulProvisioningRecordId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The record identifier of the last successful request performed on this provisioned product of the following types:<br>- ProvisionProduct<br>- UpdateProvisionedProduct<br>- ExecuteProvisionedProductPlan<br>- TerminateProvisionedProduct |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. For example, `prod-abcdzk7xy33qa`. |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. For example, `pa-4abcdjnxjj6ne`. |
| `LaunchRoleArn` | string | no | length 1..1224; pattern `^arn:[a-z0-9-\.]{1,63}:iam::[a-z0-9-\.]{0,63}:role\/.{0,1023}$` | The ARN of the launch role associated with the provisioned product. |

### ProvisionedProductPlanDetails

- Kind: structure
- Information about a plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedTime` | timestamp | no |  | The UTC time stamp of the creation time. |
| `PathId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The path identifier of the product. This value is optional if the product has a default path, and required if the product has more than one path. To list the paths for a product, use ListLaunchPaths. |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `PlanName` | string | no |  | The name of the plan. |
| `PlanId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The plan identifier. |
| `ProvisionProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `ProvisionProductName` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]*$` | The user-friendly name of the provisioned product. |
| `PlanType` | [ProvisionedProductPlanType](shapes-1.md#provisionedproductplantype) | no |  | The plan type. |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `Status` | [ProvisionedProductPlanStatus](shapes-1.md#provisionedproductplanstatus) | no |  | The status. |
| `UpdatedTime` | timestamp | no |  | The UTC time stamp when the plan was last updated. |
| `NotificationArns` | list<string> | no | length 0..5 | Passed to CloudFormation. The SNS topic ARNs to which to publish stack-related events. |
| `ProvisioningParameters` | list<[UpdateProvisioningParameter](shapes-1.md#updateprovisioningparameter)> | no |  | Parameters specified by the administrator that are required for provisioning the product. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | One or more tags. |
| `StatusMessage` | string | no | pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The status message. |

### ProvisionedProductPlanStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_SUCCESS` |  |
| `CREATE_FAILED` |  |
| `EXECUTE_IN_PROGRESS` |  |
| `EXECUTE_SUCCESS` |  |
| `EXECUTE_FAILED` |  |

### ProvisionedProductPlanSummary

- Kind: structure
- Summary information about a plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlanName` | string | no |  | The name of the plan. |
| `PlanId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The plan identifier. |
| `ProvisionProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `ProvisionProductName` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]*$` | The user-friendly name of the provisioned product. |
| `PlanType` | [ProvisionedProductPlanType](shapes-1.md#provisionedproductplantype) | no |  | The plan type. |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |

### ProvisionedProductPlanType

- Kind: enum

| Value | Description |
|---|---|
| `CLOUDFORMATION` |  |

### ProvisionedProductStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `UNDER_CHANGE` |  |
| `TAINTED` |  |
| `ERROR` |  |
| `PLAN_IN_PROGRESS` |  |

### ProvisionedProductViewFilterBy

- Kind: enum

| Value | Description |
|---|---|
| `SearchQuery` |  |

### ProvisioningArtifact

- Kind: structure
- Information about a provisioning artifact. A provisioning artifact is also known as a product version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `Name` | string | no | length 0..8192 | The name of the provisioning artifact. |
| `Description` | string | no | length 0..8192 | The description of the provisioning artifact. |
| `CreatedTime` | timestamp | no |  | The UTC time stamp of the creation time. |
| `Guidance` | [ProvisioningArtifactGuidance](shapes-1.md#provisioningartifactguidance) | no |  | Information set by the administrator to provide guidance to end users about which provisioning artifacts to use. |

### ProvisioningArtifactDetail

- Kind: structure
- Information about a provisioning artifact (also known as a version) for a product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `Name` | string | no | length 0..8192 | The name of the provisioning artifact. |
| `Description` | string | no | length 0..8192 | The description of the provisioning artifact. |
| `Type` | [ProvisioningArtifactType](shapes-1.md#provisioningartifacttype) | no |  | The type of provisioning artifact.<br>- `CLOUD_FORMATION_TEMPLATE` - CloudFormation template<br>- `TERRAFORM_OPEN_SOURCE` - Terraform Open Source configuration file<br>- `TERRAFORM_CLOUD` - Terraform Cloud configuration file<br>- `EXTERNAL` - External configuration file |
| `CreatedTime` | timestamp | no |  | The UTC time stamp of the creation time. |
| `Active` | boolean | no |  | Indicates whether the product version is active. |
| `Guidance` | [ProvisioningArtifactGuidance](shapes-1.md#provisioningartifactguidance) | no |  | Information set by the administrator to provide guidance to end users about which provisioning artifacts to use. |
| `SourceRevision` | string | no | length 1..512 | Specifies the revision of the external artifact that was used to automatically sync the Service Catalog product and create the provisioning artifact. Service Catalog includes this response parameter as a high level field to the existing `ProvisioningArtifactDetail` type, which is returned as part of the response for `CreateProduct`, `UpdateProduct`, `DescribeProductAsAdmin`, `DescribeProvisioningArtifact`, `ListProvisioningArtifact`, and `UpdateProvisioningArticat` APIs.<br>This field only exists for Repo-Synced products. |

### ProvisioningArtifactGuidance

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `DEPRECATED` |  |

### ProvisioningArtifactOutput

- Kind: structure
- Provisioning artifact output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..255; pattern `^[a-zA-Z0-9]*$` | The provisioning artifact output key. |
| `Description` | string | no | length 0..1024 | Description of the provisioning artifact output key. |

### ProvisioningArtifactParameter

- Kind: structure
- Information about a parameter used to provision a product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterKey` | string | no | length 1..1000 | The parameter key. |
| `DefaultValue` | string | no |  | The default value. |
| `ParameterType` | string | no |  | The parameter type. |
| `IsNoEcho` | boolean | no | model default `false` | If this value is true, the value for this parameter is obfuscated from view when the parameter is retrieved. This parameter is used to hide sensitive information. |
| `Description` | string | no |  | The description of the parameter. |
| `ParameterConstraints` | [ParameterConstraints](shapes-1.md#parameterconstraints) | no |  | Constraints that the administrator has put on a parameter. |

### ProvisioningArtifactPreferences

- Kind: structure
- The user-defined preferences that will be applied during product provisioning, unless overridden by `ProvisioningPreferences` or `UpdateProvisioningPreferences`.<br>For more information on maximum concurrent accounts and failure tolerance, see [Stack set operation options](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html#stackset-ops-options) in the CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetAccounts` | list<string> | no |  | One or more Amazon Web Services accounts where stack instances are deployed from the stack set. These accounts can be scoped in `ProvisioningPreferences$StackSetAccounts` and `UpdateProvisioningPreferences$StackSetAccounts`.<br>Applicable only to a `CFN_STACKSET` provisioned product type. |
| `StackSetRegions` | list<string> | no |  | One or more Amazon Web Services Regions where stack instances are deployed from the stack set. These Regions can be scoped in `ProvisioningPreferences$StackSetRegions` and `UpdateProvisioningPreferences$StackSetRegions`.<br>Applicable only to a `CFN_STACKSET` provisioned product type. |

### ProvisioningArtifactProperties

- Kind: structure
- Information about a provisioning artifact (also known as a version) for a product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..8192 | The name of the provisioning artifact (for example, v1 v2beta). No spaces are allowed. |
| `Description` | string | no | length 0..8192 | The description of the provisioning artifact, including how it differs from the previous provisioning artifact. |
| `Info` | map<string, string> | no | length 1..100 | Specify the template source with one of the following options, but not both. Keys accepted: [ `LoadTemplateFromURL`, `ImportFromPhysicalId` ]<br>The URL of the CloudFormation template in Amazon S3 or GitHub in JSON format. Specify the URL in JSON format as follows:<br>`"LoadTemplateFromURL": "https://s3.amazonaws.com/cf-templates-ozkq9d3hgiq2-us-east-1/..."`<br>`ImportFromPhysicalId`: The physical id of the resource that contains the template. Currently only supports CloudFormation stack arn. Specify the physical id in JSON format as follows: `ImportFromPhysicalId: “arn:aws:cloudformation:[us-east-1]:[accountId]:stack/[StackName]/[resourceId]` |
| `Type` | [ProvisioningArtifactType](shapes-1.md#provisioningartifacttype) | no |  | The type of provisioning artifact.<br>- `CLOUD_FORMATION_TEMPLATE` - CloudFormation template<br>- `TERRAFORM_OPEN_SOURCE` - Terraform Open Source configuration file<br>- `TERRAFORM_CLOUD` - Terraform Cloud configuration file<br>- `EXTERNAL` - External configuration file |
| `DisableTemplateValidation` | boolean | no | model default `false` | If set to true, Service Catalog stops validating the specified provisioning artifact even if it is invalid.<br>Service Catalog does not support template validation for the `TERRAFORM_OS` product type. |

### ProvisioningArtifactPropertyName

- Kind: enum

| Value | Description |
|---|---|
| `Id` |  |

### ProvisioningArtifactSummary

- Kind: structure
- Summary information about a provisioning artifact (also known as a version) for a product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `Name` | string | no | length 0..8192 | The name of the provisioning artifact. |
| `Description` | string | no | length 0..8192 | The description of the provisioning artifact. |
| `CreatedTime` | timestamp | no |  | The UTC time stamp of the creation time. |
| `ProvisioningArtifactMetadata` | map<string, string> | no | length 1..100 | The metadata for the provisioning artifact. This is used with Amazon Web Services Marketplace products. |

### ProvisioningArtifactType

- Kind: enum

| Value | Description |
|---|---|
| `CLOUD_FORMATION_TEMPLATE` |  |
| `MARKETPLACE_AMI` |  |
| `MARKETPLACE_CAR` |  |
| `TERRAFORM_OPEN_SOURCE` |  |
| `TERRAFORM_CLOUD` |  |
| `EXTERNAL` |  |

### ProvisioningArtifactView

- Kind: structure
- An object that contains summary information about a product view and a provisioning artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductViewSummary` | [ProductViewSummary](shapes-1.md#productviewsummary) | no |  | Summary information about a product view. |
| `ProvisioningArtifact` | [ProvisioningArtifact](shapes-1.md#provisioningartifact) | no |  | Information about a provisioning artifact. A provisioning artifact is also known as a product version. |

### ProvisioningParameter

- Kind: structure
- Information about a parameter used to provision a product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..1000 | The parameter key. |
| `Value` | string | no | length 0..4096 | The parameter value. |

### ProvisioningPreferences

- Kind: structure
- The user-defined preferences that will be applied when updating a provisioned product. Not all preferences are applicable to all provisioned product type<br>One or more Amazon Web Services accounts that will have access to the provisioned product.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>The Amazon Web Services accounts specified should be within the list of accounts in the `STACKSET` constraint. To get the list of accounts in the `STACKSET` constraint, use the `DescribeProvisioningParameters` operation.<br>If no values are specified, the default value is all accounts from the `STACKSET` constraint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetAccounts` | list<string> | no |  | One or more Amazon Web Services accounts where the provisioned product will be available.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>The specified accounts should be within the list of accounts from the `STACKSET` constraint. To get the list of accounts in the `STACKSET` constraint, use the `DescribeProvisioningParameters` operation.<br>If no values are specified, the default value is all acounts from the `STACKSET` constraint. |
| `StackSetRegions` | list<string> | no |  | One or more Amazon Web Services Regions where the provisioned product will be available.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>The specified Regions should be within the list of Regions from the `STACKSET` constraint. To get the list of Regions in the `STACKSET` constraint, use the `DescribeProvisioningParameters` operation.<br>If no values are specified, the default value is all Regions from the `STACKSET` constraint. |
| `StackSetFailureToleranceCount` | integer | no | range 0.. | The number of accounts, per Region, for which this operation can fail before Service Catalog stops the operation in that Region. If the operation is stopped in a Region, Service Catalog doesn't attempt the operation in any subsequent Regions.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>Conditional: You must specify either `StackSetFailureToleranceCount` or `StackSetFailureTolerancePercentage`, but not both.<br>The default value is `0` if no value is specified. |
| `StackSetFailureTolerancePercentage` | integer | no | range 0..100 | The percentage of accounts, per Region, for which this stack operation can fail before Service Catalog stops the operation in that Region. If the operation is stopped in a Region, Service Catalog doesn't attempt the operation in any subsequent Regions.<br>When calculating the number of accounts based on the specified percentage, Service Catalog rounds down to the next whole number.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>Conditional: You must specify either `StackSetFailureToleranceCount` or `StackSetFailureTolerancePercentage`, but not both. |
| `StackSetMaxConcurrencyCount` | integer | no | range 1.. | The maximum number of accounts in which to perform this operation at one time. This is dependent on the value of `StackSetFailureToleranceCount`. `StackSetMaxConcurrentCount` is at most one more than the `StackSetFailureToleranceCount`.<br>Note that this setting lets you specify the maximum for operations. For large deployments, under certain circumstances the actual number of accounts acted upon concurrently may be lower due to service throttling.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>Conditional: You must specify either `StackSetMaxConcurrentCount` or `StackSetMaxConcurrentPercentage`, but not both. |
| `StackSetMaxConcurrencyPercentage` | integer | no | range 1..100 | The maximum percentage of accounts in which to perform this operation at one time.<br>When calculating the number of accounts based on the specified percentage, Service Catalog rounds down to the next whole number. This is true except in cases where rounding down would result is zero. In this case, Service Catalog sets the number as `1` instead.<br>Note that this setting lets you specify the maximum for operations. For large deployments, under certain circumstances the actual number of accounts acted upon concurrently may be lower due to service throttling.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>Conditional: You must specify either `StackSetMaxConcurrentCount` or `StackSetMaxConcurrentPercentage`, but not both. |

### RecordDetail

- Kind: structure
- Information about a request operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the record. |
| `ProvisionedProductName` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]*$` | The user-friendly name of the provisioned product. |
| `Status` | [RecordStatus](shapes-1.md#recordstatus) | no |  | The status of the provisioned product.<br>- `CREATED` - The request was created but the operation has not started.<br>- `IN_PROGRESS` - The requested operation is in progress.<br>- `IN_PROGRESS_IN_ERROR` - The provisioned product is under change but the requested operation failed and some remediation is occurring. For example, a rollback.<br>- `SUCCEEDED` - The requested operation has successfully completed.<br>- `FAILED` - The requested operation has unsuccessfully completed. Investigate using the error messages returned. |
| `CreatedTime` | timestamp | no |  | The UTC time stamp of the creation time. |
| `UpdatedTime` | timestamp | no |  | The time when the record was last updated. |
| `ProvisionedProductType` | string | no |  | The type of provisioned product. The supported values are `CFN_STACK`, `CFN_STACKSET`, `TERRAFORM_OPEN_SOURCE`, `TERRAFORM_CLOUD`, and `EXTERNAL`. |
| `RecordType` | string | no |  | The record type.<br>- `PROVISION_PRODUCT`<br>- `UPDATE_PROVISIONED_PRODUCT`<br>- `TERMINATE_PROVISIONED_PRODUCT` |
| `ProvisionedProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioned product. |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `PathId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The path identifier. |
| `RecordErrors` | list<[RecordError](shapes-1.md#recorderror)> | no |  | The errors that occurred. |
| `RecordTags` | list<[RecordTag](shapes-1.md#recordtag)> | no | length 0..50 | One or more tags. |
| `LaunchRoleArn` | string | no | length 1..1224; pattern `^arn:[a-z0-9-\.]{1,63}:iam::[a-z0-9-\.]{0,63}:role\/.{0,1023}$` | The ARN of the launch role associated with the provisioned product. |

### RecordError

- Kind: structure
- The error code and description resulting from an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The numeric value of the error. |
| `Description` | string | no |  | The description of the error. |

### RecordOutput

- Kind: structure
- The output for the product created as the result of a request. For example, the output for a CloudFormation-backed product that creates an S3 bucket would include the S3 bucket URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputKey` | string | no |  | The output key. |
| `OutputValue` | string | no |  | The output value. |
| `Description` | string | no |  | The description of the output. |

### RecordStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `IN_PROGRESS` |  |
| `IN_PROGRESS_IN_ERROR` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### RecordTag

- Kind: structure
- Information about a tag, which is a key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The key for this tag. |
| `Value` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The value for this tag. |

### Replacement

- Kind: enum

| Value | Description |
|---|---|
| `TRUE` |  |
| `FALSE` |  |
| `CONDITIONAL` |  |

### RequiresRecreation

- Kind: enum

| Value | Description |
|---|---|
| `NEVER` |  |
| `CONDITIONALLY` |  |
| `ALWAYS` |  |

### ResourceAttribute

- Kind: enum

| Value | Description |
|---|---|
| `PROPERTIES` |  |
| `METADATA` |  |
| `CREATIONPOLICY` |  |
| `UPDATEPOLICY` |  |
| `DELETIONPOLICY` |  |
| `TAGS` |  |

### ResourceChange

- Kind: structure
- Information about a resource change that will occur when a plan is executed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | no |  | The change action. |
| `LogicalResourceId` | string | no |  | The ID of the resource, as defined in the CloudFormation template. |
| `PhysicalResourceId` | string | no |  | The ID of the resource, if it was already created. |
| `ResourceType` | string | no | length 1..256 | The type of resource. |
| `Replacement` | [Replacement](shapes-1.md#replacement) | no |  | If the change type is `Modify`, indicates whether the existing resource is deleted and replaced with a new one. |
| `Scope` | list<[ResourceAttribute](shapes-1.md#resourceattribute)> | no |  | The change scope. |
| `Details` | list<[ResourceChangeDetail](shapes-1.md#resourcechangedetail)> | no |  | Information about the resource changes. |

### ResourceChangeDetail

- Kind: structure
- Information about a change to a resource attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | [ResourceTargetDefinition](shapes-1.md#resourcetargetdefinition) | no |  | Information about the resource attribute to be modified. |
| `Evaluation` | [EvaluationType](shapes-1.md#evaluationtype) | no |  | For static evaluations, the value of the resource attribute will change and the new value is known. For dynamic evaluations, the value might change, and any new value will be determined when the plan is updated. |
| `CausingEntity` | string | no |  | The ID of the entity that caused the change. |

### ResourceDetail

- Kind: structure
- Information about a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The identifier of the resource. |
| `ARN` | string | no |  | The ARN of the resource. |
| `Name` | string | no |  | The name of the resource. |
| `Description` | string | no |  | The description of the resource. |
| `CreatedTime` | timestamp | no |  | The creation time of the resource. |

### ResourceInUseException

- Kind: structure (error, client)
- A resource that is currently in use. Ensure that the resource is not in use and retry the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### ResourceTargetDefinition

- Kind: structure
- Information about a change to a resource attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [ResourceAttribute](shapes-1.md#resourceattribute) | no |  | The attribute to be changed. |
| `Name` | string | no |  | If the attribute is `Properties`, the value is the name of the property. Otherwise, the value is null. |
| `RequiresRecreation` | [RequiresRecreation](shapes-1.md#requiresrecreation) | no |  | If the attribute is `Properties`, indicates whether a change to this property causes the resource to be re-created. |

### ServiceActionAssociation

- Kind: structure
- A self-service action association consisting of the Action ID, the Product ID, and the Provisioning Artifact ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceActionId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. For example, `act-fs7abcd89wxyz`. |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. For example, `prod-abcdzk7xy33qa`. |
| `ProvisioningArtifactId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. For example, `pa-4abcdjnxjj6ne`. |

### ServiceActionAssociationErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `DUPLICATE_RESOURCE` |  |
| `INTERNAL_FAILURE` |  |
| `LIMIT_EXCEEDED` |  |
| `RESOURCE_NOT_FOUND` |  |
| `THROTTLING` |  |
| `INVALID_PARAMETER` |  |

### ServiceActionDefinitionKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `Version` |  |
| `AssumeRole` |  |
| `Parameters` |  |

### ServiceActionDefinitionType

- Kind: enum

| Value | Description |
|---|---|
| `SSM_AUTOMATION` |  |

### ServiceActionDetail

- Kind: structure
- An object containing detailed information about the self-service action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceActionSummary` | [ServiceActionSummary](shapes-1.md#serviceactionsummary) | no |  | Summary information about the self-service action. |
| `Definition` | map<[ServiceActionDefinitionKey](shapes-1.md#serviceactiondefinitionkey), string> | no | length 1..100 | A map that defines the self-service action. |

### ServiceActionSummary

- Kind: structure
- Detailed information about the self-service action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. |
| `Name` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-.]*$` | The self-service action name. |
| `Description` | string | no | length 0..1024 | The self-service action description. |
| `DefinitionType` | [ServiceActionDefinitionType](shapes-1.md#serviceactiondefinitiontype) | no |  | The self-service action definition type. For example, `SSM_AUTOMATION`. |

### ShareDetails

- Kind: structure
- Information about the portfolio share operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuccessfulShares` | list<string> | no |  | List of accounts for whom the operation succeeded. |
| `ShareErrors` | list<[ShareError](shapes-1.md#shareerror)> | no |  | List of errors. |

### ShareError

- Kind: structure
- Errors that occurred during the portfolio share operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Accounts` | list<string> | no |  | List of accounts impacted by the error. |
| `Message` | string | no |  | Information about the error. |
| `Error` | string | no |  | Error type that happened when processing the operation. |

### ShareStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `COMPLETED_WITH_ERRORS` |  |
| `ERROR` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### SourceConnection

- Kind: structure
- A top level `ProductViewDetail` response containing details about the product’s connection. Service Catalog returns this field for the `CreateProduct`, `UpdateProduct`, `DescribeProductAsAdmin`, and `SearchProductAsAdmin` APIs. This response contains the same fields as the `ConnectionParameters` request, with the addition of the `LastSync` response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SourceType](shapes-1.md#sourcetype) | no |  | The only supported `SourceConnection` type is Codestar. |
| `ConnectionParameters` | [SourceConnectionParameters](shapes-1.md#sourceconnectionparameters) | yes |  | The connection details based on the connection `Type`. |

### SourceConnectionDetail

- Kind: structure
- Provides details about the configured `SourceConnection`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SourceType](shapes-1.md#sourcetype) | no |  | The only supported `SourceConnection` type is Codestar. |
| `ConnectionParameters` | [SourceConnectionParameters](shapes-1.md#sourceconnectionparameters) | no |  | The connection details based on the connection `Type`. |
| `LastSync` | [LastSync](shapes-1.md#lastsync) | no |  | Provides details about the product's connection sync and contains the following sub-fields.<br>- `LastSyncTime`<br>- `LastSyncStatus`<br>- `LastSyncStatusMessage`<br>- `LastSuccessfulSyncTime`<br>- `LastSuccessfulSyncProvisioningArtifactID` |

### SourceConnectionParameters

- Kind: structure
- Provides connection details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeStar` | [CodeStarParameters](shapes-1.md#codestarparameters) | no |  | Provides `ConnectionType` details. |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `CODESTAR` |  |

### StackInstance

- Kind: structure
- An CloudFormation stack, in a specific account and Region, that's part of a stack set operation. A stack instance is a reference to an attempted or actual stack in a given account within a given Region. A stack instance can exist without a stack—for example, if the stack couldn't be created for some reason. A stack instance is associated with only one stack set. Each stack instance contains the ID of its associated stack set, as well as the ID of the actual stack and the stack status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Account` | string | no | pattern `^[0-9]{12}$` | The name of the Amazon Web Services account that the stack instance is associated with. |
| `Region` | string | no |  | The name of the Amazon Web Services Region that the stack instance is associated with. |
| `StackInstanceStatus` | [StackInstanceStatus](shapes-1.md#stackinstancestatus) | no |  | The status of the stack instance, in terms of its synchronization with its associated stack set.<br>- `INOPERABLE`: A `DeleteStackInstances` operation has failed and left the stack in an unstable state. Stacks in this state are excluded from further `UpdateStackSet` operations. You might need to perform a `DeleteStackInstances` operation, with `RetainStacks` set to true, to delete the stack instance, and then delete the stack manually.<br>- `OUTDATED`: The stack isn't currently up to date with the stack set because either the associated stack failed during a `CreateStackSet` or `UpdateStackSet` operation, or the stack was part of a `CreateStackSet` or `UpdateStackSet` operation that failed or was stopped before the stack was created or updated.<br>- `CURRENT`: The stack is currently up to date with the stack set. |

### StackInstanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CURRENT` |  |
| `OUTDATED` |  |
| `INOPERABLE` |  |

### StackSetOperationType

- Kind: enum

| Value | Description |
|---|---|
| `CREATE` |  |
| `UPDATE` |  |
| `DELETE` |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `CREATING` |  |
| `FAILED` |  |

### Tag

- Kind: structure
- Information about a tag. A tag is a key-value pair. Tags are propagated to the resources created when provisioning a product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag key. |
| `Value` | string | yes | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value for this key. |

### TagOptionDetail

- Kind: structure
- Information about a TagOption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The TagOption key. |
| `Value` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The TagOption value. |
| `Active` | boolean | no |  | The TagOption active state. |
| `Id` | string | no | length 1..100 | The TagOption identifier. |
| `Owner` | string | no |  | The Amazon Web Services account Id of the owner account that created the TagOption. |

### TagOptionNotMigratedException

- Kind: structure (error, client)
- An operation requiring TagOptions failed because the TagOptions migration process has not been performed for this account. Use the Amazon Web Services Management Console to perform the migration process before retrying the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024 |  |

### TagOptionSummary

- Kind: structure
- Summary information about a TagOption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The TagOption key. |
| `Values` | list<string> | no |  | The TagOption value. |

### UniqueTagResourceIdentifier

- Kind: structure
- The unique key-value pair for a tag that identifies provisioned product resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@]*)$` | A unique key that's attached to a resource. |
| `Value` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@]*)$` | A unique value that's attached to a resource. |

### UpdateProvisioningParameter

- Kind: structure
- The parameter key-value pair used to update a provisioned product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..1000 | The parameter key. |
| `Value` | string | no | length 0..4096 | The parameter value. |
| `UsePreviousValue` | boolean | no | model default `false` | If set to true, `Value` is ignored and the previous parameter value is kept. |

### UpdateProvisioningPreferences

- Kind: structure
- The user-defined preferences that will be applied when updating a provisioned product. Not all preferences are applicable to all provisioned product types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetAccounts` | list<string> | no |  | One or more Amazon Web Services accounts that will have access to the provisioned product.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>The Amazon Web Services accounts specified should be within the list of accounts in the `STACKSET` constraint. To get the list of accounts in the `STACKSET` constraint, use the `DescribeProvisioningParameters` operation.<br>If no values are specified, the default value is all accounts from the `STACKSET` constraint. |
| `StackSetRegions` | list<string> | no |  | One or more Amazon Web Services Regions where the provisioned product will be available.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>The specified Regions should be within the list of Regions from the `STACKSET` constraint. To get the list of Regions in the `STACKSET` constraint, use the `DescribeProvisioningParameters` operation.<br>If no values are specified, the default value is all Regions from the `STACKSET` constraint. |
| `StackSetFailureToleranceCount` | integer | no | range 0.. | The number of accounts, per Region, for which this operation can fail before Service Catalog stops the operation in that Region. If the operation is stopped in a Region, Service Catalog doesn't attempt the operation in any subsequent Regions.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>Conditional: You must specify either `StackSetFailureToleranceCount` or `StackSetFailureTolerancePercentage`, but not both.<br>The default value is `0` if no value is specified. |
| `StackSetFailureTolerancePercentage` | integer | no | range 0..100 | The percentage of accounts, per Region, for which this stack operation can fail before Service Catalog stops the operation in that Region. If the operation is stopped in a Region, Service Catalog doesn't attempt the operation in any subsequent Regions.<br>When calculating the number of accounts based on the specified percentage, Service Catalog rounds down to the next whole number.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>Conditional: You must specify either `StackSetFailureToleranceCount` or `StackSetFailureTolerancePercentage`, but not both. |
| `StackSetMaxConcurrencyCount` | integer | no | range 1.. | The maximum number of accounts in which to perform this operation at one time. This is dependent on the value of `StackSetFailureToleranceCount`. `StackSetMaxConcurrentCount` is at most one more than the `StackSetFailureToleranceCount`.<br>Note that this setting lets you specify the maximum for operations. For large deployments, under certain circumstances the actual number of accounts acted upon concurrently may be lower due to service throttling.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>Conditional: You must specify either `StackSetMaxConcurrentCount` or `StackSetMaxConcurrentPercentage`, but not both. |
| `StackSetMaxConcurrencyPercentage` | integer | no | range 1..100 | The maximum percentage of accounts in which to perform this operation at one time.<br>When calculating the number of accounts based on the specified percentage, Service Catalog rounds down to the next whole number. This is true except in cases where rounding down would result is zero. In this case, Service Catalog sets the number as `1` instead.<br>Note that this setting lets you specify the maximum for operations. For large deployments, under certain circumstances the actual number of accounts acted upon concurrently may be lower due to service throttling.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>Conditional: You must specify either `StackSetMaxConcurrentCount` or `StackSetMaxConcurrentPercentage`, but not both. |
| `StackSetOperationType` | [StackSetOperationType](shapes-1.md#stacksetoperationtype) | no |  | Determines what action Service Catalog performs to a stack set or a stack instance represented by the provisioned product. The default value is `UPDATE` if nothing is specified.<br>Applicable only to a `CFN_STACKSET` provisioned product type.<br>CREATE<br>Creates a new stack instance in the stack set represented by the provisioned product. In this case, only new stack instances are created based on accounts and Regions; if new ProductId or ProvisioningArtifactID are passed, they will be ignored.<br>UPDATE<br>Updates the stack set represented by the provisioned product and also its stack instances.<br>DELETE<br>Deletes a stack instance in the stack set represented by the provisioned product. |

### UsageInstruction

- Kind: structure
- Additional information provided by the administrator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The usage instruction type for the value. |
| `Value` | string | no |  | The usage instruction value for this type. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog/service/2015-12-10/service-catalog-2015-12-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
