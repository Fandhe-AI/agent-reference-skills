---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog/service/2015-12-10/service-catalog-2015-12-10.json
---

# AWS Service Catalog operations (service-catalog) (part 1/2)

## Signature / Usage

Operations of `service-catalog` (sdkId `Service Catalog`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptPortfolioShare`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWS242ServiceCatalogService.AcceptPortfolioShare
```

## Options / Props

### `AcceptPortfolioShare`

- Accepts an offer to share the specified portfolio.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.AcceptPortfolioShare`
- CLI: `aws servicecatalog accept-portfolio-share`
- boto3: `accept_portfolio_share` (client `servicecatalog`)
- IAM actions: `servicecatalog:AcceptPortfolioShare`

Request (`AcceptPortfolioShareInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `PortfolioShareType` | [PortfolioShareType](shapes-1.md#portfoliosharetype) | no |  | The type of shared portfolios to accept. The default is to accept imported portfolios.<br>- `AWS_ORGANIZATIONS` - Accept portfolios shared by the management account of your organization.<br>- `IMPORTED` - Accept imported portfolios.<br>- `AWS_SERVICECATALOG` - Not supported. (Throws ResourceNotFoundException.)<br>For example, `aws servicecatalog accept-portfolio-share --portfolio-id "port-2qwzkwxt3y5fk" --portfolio-share-type AWS_ORGANIZATIONS` |

Response (`AcceptPortfolioShareOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AssociateBudgetWithResource`

- Associates the specified budget with the specified resource.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.AssociateBudgetWithResource`
- CLI: `aws servicecatalog associate-budget-with-resource`
- boto3: `associate_budget_with_resource` (client `servicecatalog`)
- IAM actions: `servicecatalog:AssociateBudgetWithResource`

Request (`AssociateBudgetWithResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BudgetName` | string | yes | length 1..100 | The name of the budget you want to associate. |
| `ResourceId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The resource identifier. Either a portfolio-id or a product-id. |

Response (`AssociateBudgetWithResourceOutput`):

(no members)

Errors: [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AssociatePrincipalWithPortfolio`

- Associates the specified principal ARN with the specified portfolio.<br>If you share the portfolio with principal name sharing enabled, the `PrincipalARN` association is included in the share.<br>The `PortfolioID`, `PrincipalARN`, and `PrincipalType` parameters are required.<br>You can associate a maximum of 10 Principals with a portfolio using `PrincipalType` as `IAM_PATTERN`.<br>Note:<br>When you associate a principal with portfolio, a potential privilege escalation path may occur when that portfolio is then shared with other accounts. For a user in a recipient account who is not an Service Catalog Admin, but still has the ability to create Principals (Users/Groups/Roles), that user could create a role that matches a principal name association for the portfolio. Although this user may not know which principal names are associated through Service Catalog, they may be able to guess the user. If this potential escalation path is a concern, then Service Catalog recommends using `PrincipalType` as `IAM`. With this configuration, the `PrincipalARN` must already exist in the recipient account before it can be associated.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.AssociatePrincipalWithPortfolio`
- CLI: `aws servicecatalog associate-principal-with-portfolio`
- boto3: `associate_principal_with_portfolio` (client `servicecatalog`)
- IAM actions: `servicecatalog:AssociatePrincipalWithPortfolio`

Request (`AssociatePrincipalWithPortfolioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `PrincipalARN` | string | yes | length 1..1000 | The ARN of the principal (user, role, or group). If the `PrincipalType` is `IAM`, the supported value is a fully defined [IAM Amazon Resource Name (ARN)](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). If the `PrincipalType` is `IAM_PATTERN`, the supported value is an `IAM` ARN without an AccountID in the following format:<br>arn:partition:iam:::resource-type/resource-id<br>The ARN resource-id can be either:<br>- A fully formed resource-id. For example, arn:aws:iam:::role/resource-name or arn:aws:iam:::role/resource-path/resource-name<br>- A wildcard ARN. The wildcard ARN accepts `IAM_PATTERN` values with a "\*" or "?" in the resource-id segment of the ARN. For example arn:partition:service:::resource-type/resource-path/resource-name. The new symbols are exclusive to the resource-path and resource-name and cannot replace the resource-type or other ARN values.<br>The ARN path and principal name allow unlimited wildcard characters.<br>Examples of an acceptable wildcard ARN:<br>- arn:aws:iam:::role/ResourceName\_\*<br>- arn:aws:iam:::role/\*/ResourceName\_?<br>Examples of an unacceptable wildcard ARN:<br>- arn:aws:iam:::\*/ResourceName<br>You can associate multiple `IAM_PATTERN`s even if the account has no principal with that name.<br>The "?" wildcard character matches zero or one of any character. This is similar to ".?" in regular regex context. The "\*" wildcard character matches any number of any characters. This is similar to ".\*" in regular regex context.<br>In the IAM Principal ARN format (arn:partition:iam:::resource-type/resource-path/resource-name), valid resource-type values include user/, group/, or role/. The "?" and "\*" characters are allowed only after the resource-type in the resource-id segment. You can use special characters anywhere within the resource-id.<br>The "\*" character also matches the "/" character, allowing paths to be formed within the resource-id. For example, arn:aws:iam:::role/\*/ResourceName\_? matches both arn:aws:iam:::role/pathA/pathB/ResourceName_1 and arn:aws:iam:::role/pathA/ResourceName_1. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | yes |  | The principal type. The supported value is `IAM` if you use a fully defined Amazon Resource Name (ARN), or `IAM_PATTERN` if you use an ARN with no `accountID`, with or without wildcard characters. |

Response (`AssociatePrincipalWithPortfolioOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AssociateProductWithPortfolio`

- Associates the specified product with the specified portfolio.<br>A delegated admin is authorized to invoke this command.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.AssociateProductWithPortfolio`
- CLI: `aws servicecatalog associate-product-with-portfolio`
- boto3: `associate_product_with_portfolio` (client `servicecatalog`)
- IAM actions: `servicecatalog:AssociateProductWithPortfolio`

Request (`AssociateProductWithPortfolioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `SourcePortfolioId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the source portfolio. |

Response (`AssociateProductWithPortfolioOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AssociateServiceActionWithProvisioningArtifact`

- Associates a self-service action with a provisioning artifact.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.AssociateServiceActionWithProvisioningArtifact`
- CLI: `aws servicecatalog associate-service-action-with-provisioning-artifact`
- boto3: `associate_service_action_with_provisioning_artifact` (client `servicecatalog`)
- IAM actions: `servicecatalog:AssociateServiceActionWithProvisioningArtifact`

Request (`AssociateServiceActionWithProvisioningArtifactInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. For example, `prod-abcdzk7xy33qa`. |
| `ProvisioningArtifactId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. For example, `pa-4abcdjnxjj6ne`. |
| `ServiceActionId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. For example, `act-fs7abcd89wxyz`. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `IdempotencyToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests from the same Amazon Web Services account use the same idempotency token, the same response is returned for each repeated request. |

Response (`AssociateServiceActionWithProvisioningArtifactOutput`):

(no members)

Errors: [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AssociateTagOptionWithResource`

- Associate the specified TagOption with the specified portfolio or product.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.AssociateTagOptionWithResource`
- CLI: `aws servicecatalog associate-tag-option-with-resource`
- boto3: `associate_tag_option_with_resource` (client `servicecatalog`)
- IAM actions: `servicecatalog:AssociateTagOptionWithResource`

Request (`AssociateTagOptionWithResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes |  | The resource identifier. |
| `TagOptionId` | string | yes | length 1..100 | The TagOption identifier. |

Response (`AssociateTagOptionWithResourceOutput`):

(no members)

Errors: [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `BatchAssociateServiceActionWithProvisioningArtifact`

- Associates multiple self-service actions with provisioning artifacts.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.BatchAssociateServiceActionWithProvisioningArtifact`
- CLI: `aws servicecatalog batch-associate-service-action-with-provisioning-artifact`
- boto3: `batch_associate_service_action_with_provisioning_artifact` (client `servicecatalog`)
- IAM actions: `servicecatalog:BatchAssociateServiceActionWithProvisioningArtifact`

Request (`BatchAssociateServiceActionWithProvisioningArtifactInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceActionAssociations` | list<[ServiceActionAssociation](shapes-1.md#serviceactionassociation)> | yes | length 1..50 | One or more associations, each consisting of the Action ID, the Product ID, and the Provisioning Artifact ID. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |

Response (`BatchAssociateServiceActionWithProvisioningArtifactOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedServiceActionAssociations` | list<[FailedServiceActionAssociation](shapes-1.md#failedserviceactionassociation)> | length 0..50 | An object that contains a list of errors, along with information to help you identify the self-service action. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception)

### `BatchDisassociateServiceActionFromProvisioningArtifact`

- Disassociates a batch of self-service actions from the specified provisioning artifact.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.BatchDisassociateServiceActionFromProvisioningArtifact`
- CLI: `aws servicecatalog batch-disassociate-service-action-from-provisioning-artifact`
- boto3: `batch_disassociate_service_action_from_provisioning_artifact` (client `servicecatalog`)
- IAM actions: `servicecatalog:BatchDisassociateServiceActionFromProvisioningArtifact`

Request (`BatchDisassociateServiceActionFromProvisioningArtifactInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceActionAssociations` | list<[ServiceActionAssociation](shapes-1.md#serviceactionassociation)> | yes | length 1..50 | One or more associations, each consisting of the Action ID, the Product ID, and the Provisioning Artifact ID. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |

Response (`BatchDisassociateServiceActionFromProvisioningArtifactOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedServiceActionAssociations` | list<[FailedServiceActionAssociation](shapes-1.md#failedserviceactionassociation)> | length 0..50 | An object that contains a list of errors, along with information to help you identify the self-service action. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception)

### `CopyProduct`

- Copies the specified source product to the specified target product or a new product.<br>You can copy a product to the same account or another account. You can copy a product to the same Region or another Region. If you copy a product to another account, you must first share the product in a portfolio using CreatePortfolioShare.<br>This operation is performed asynchronously. To track the progress of the operation, use DescribeCopyProductStatus.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.CopyProduct`
- CLI: `aws servicecatalog copy-product`
- boto3: `copy_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:CopyProduct`

Request (`CopyProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `SourceProductArn` | string | yes | length 1..1224; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the source product. |
| `TargetProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the target product. By default, a new product is created. |
| `TargetProductName` | string | no | length 0..8191 | A name for the target product. The default is the name of the source product. |
| `SourceProvisioningArtifactIdentifiers` | list<map<[ProvisioningArtifactPropertyName](shapes-1.md#provisioningartifactpropertyname), string>> | no |  | The identifiers of the provisioning artifacts (also known as versions) of the product to copy. By default, all provisioning artifacts are copied. |
| `CopyOptions` | list<[CopyOption](shapes-1.md#copyoption)> | no |  | The copy options. If the value is `CopyTags`, the tags from the source product are copied to the target product. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |

Response (`CopyProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CopyProductToken` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The token to use to track the progress of the operation. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateConstraint`

- Creates a constraint.<br>A delegated admin is authorized to invoke this command.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.CreateConstraint`
- CLI: `aws servicecatalog create-constraint`
- boto3: `create_constraint` (client `servicecatalog`)
- IAM actions: `servicecatalog:CreateConstraint`, `iam:PassRole`

Request (`CreateConstraintInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `Parameters` | string | yes |  | The constraint parameters, in JSON format. The syntax depends on the constraint type as follows:<br>LAUNCH<br>You are required to specify either the `RoleArn` or the `LocalRoleName` but can't use both.<br>Specify the `RoleArn` property as follows:<br>`{"RoleArn" : "arn:aws:iam::123456789012:role/LaunchRole"}`<br>Specify the `LocalRoleName` property as follows:<br>`{"LocalRoleName": "SCBasicLaunchRole"}`<br>If you specify the `LocalRoleName` property, when an account uses the launch constraint, the IAM role with that name in the account will be used. This allows launch-role constraints to be account-agnostic so the administrator can create fewer resources per shared account.<br>Note:<br>The given role name must exist in the account used to create the launch constraint and the account of the user who launches a product with this launch constraint.<br>You cannot have both a `LAUNCH` and a `STACKSET` constraint.<br>You also cannot have more than one `LAUNCH` constraint on a product and portfolio.<br>NOTIFICATION<br>Specify the `NotificationArns` property as follows:<br>`{"NotificationArns" : ["arn:aws:sns:us-east-1:123456789012:Topic"]}`<br>RESOURCE_UPDATE<br>Specify the `TagUpdatesOnProvisionedProduct` property as follows:<br>`{"Version":"2.0","Properties":{"TagUpdateOnProvisionedProduct":"String"}}`<br>The `TagUpdatesOnProvisionedProduct` property accepts a string value of `ALLOWED` or `NOT_ALLOWED`.<br>STACKSET<br>Specify the `Parameters` property as follows:<br>`{"Version": "String", "Properties": {"AccountList": [ "String" ], "RegionList": [ "String" ], "AdminRole": "String", "ExecutionRole": "String"}}`<br>You cannot have both a `LAUNCH` and a `STACKSET` constraint.<br>You also cannot have more than one `STACKSET` constraint on a product and portfolio.<br>Products with a `STACKSET` constraint will launch an CloudFormation stack set.<br>TEMPLATE<br>Specify the `Rules` property. For more information, see [Template Constraint Rules](http://docs.aws.amazon.com/servicecatalog/latest/adminguide/reference-template_constraint_rules.html). |
| `Type` | string | yes | length 1..1024 | The type of constraint.<br>- `LAUNCH`<br>- `NOTIFICATION`<br>- `RESOURCE_UPDATE`<br>- `STACKSET`<br>- `TEMPLATE` |
| `Description` | string | no | length 0..2000 | The description of the constraint. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |

Response (`CreateConstraintOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConstraintDetail` | [ConstraintDetail](shapes-1.md#constraintdetail) |  | Information about the constraint. |
| `ConstraintParameters` | string |  | The constraint parameters. |
| `Status` | [Status](shapes-1.md#status) |  | The status of the current request. |

Errors: [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreatePortfolio`

- Creates a portfolio.<br>A delegated admin is authorized to invoke this command.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.CreatePortfolio`
- CLI: `aws servicecatalog create-portfolio`
- boto3: `create_portfolio` (client `servicecatalog`)
- IAM actions: `servicecatalog:CreatePortfolio`

Request (`CreatePortfolioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `DisplayName` | string | yes | length 1..100 | The name to use for display purposes. |
| `Description` | string | no | length 0..2000 | The description of the portfolio. |
| `ProviderName` | string | yes | length 1..50 | The name of the portfolio provider. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..20 | One or more tags. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |

Response (`CreatePortfolioOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortfolioDetail` | [PortfolioDetail](shapes-1.md#portfoliodetail) |  | Information about the portfolio. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | Information about the tags associated with the portfolio. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `CreatePortfolioShare`

- Shares the specified portfolio with the specified account or organization node. Shares to an organization node can only be created by the management account of an organization or by a delegated administrator. You can share portfolios to an organization, an organizational unit, or a specific account.<br>Note that if a delegated admin is de-registered, they can no longer create portfolio shares.<br>`AWSOrganizationsAccess` must be enabled in order to create a portfolio share to an organization node.<br>You can't share a shared resource, including portfolios that contain a shared product.<br>If the portfolio share with the specified account or organization node already exists, this action will have no effect and will not return an error. To update an existing share, you must use the `UpdatePortfolioShare` API instead.<br>Note:<br>When you associate a principal with portfolio, a potential privilege escalation path may occur when that portfolio is then shared with other accounts. For a user in a recipient account who is not an Service Catalog Admin, but still has the ability to create Principals (Users/Groups/Roles), that user could create a role that matches a principal name association for the portfolio. Although this user may not know which principal names are associated through Service Catalog, they may be able to guess the user. If this potential escalation path is a concern, then Service Catalog recommends using `PrincipalType` as `IAM`. With this configuration, the `PrincipalARN` must already exist in the recipient account before it can be associated.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.CreatePortfolioShare`
- CLI: `aws servicecatalog create-portfolio-share`
- boto3: `create_portfolio_share` (client `servicecatalog`)
- IAM actions: `servicecatalog:CreatePortfolioShare`

Request (`CreatePortfolioShareInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID. For example, `123456789012`. |
| `OrganizationNode` | [OrganizationNode](shapes-1.md#organizationnode) | no |  | The organization node to whom you are going to share. When you pass `OrganizationNode`, it creates `PortfolioShare` for all of the Amazon Web Services accounts that are associated to the `OrganizationNode`. The output returns a `PortfolioShareToken`, which enables the administrator to monitor the status of the `PortfolioShare` creation process. |
| `ShareTagOptions` | boolean | no | model default `false` | Enables or disables `TagOptions` sharing when creating the portfolio share. If this flag is not provided, TagOptions sharing is disabled. |
| `SharePrincipals` | boolean | no | model default `false` | This parameter is only supported for portfolios with an OrganizationalNode Type of `ORGANIZATION` or `ORGANIZATIONAL_UNIT`.<br>Enables or disables `Principal` sharing when creating the portfolio share. If you do not provide this flag, principal sharing is disabled.<br>When you enable Principal Name Sharing for a portfolio share, the share recipient account end users with a principal that matches any of the associated IAM patterns can provision products from the portfolio. Once shared, the share recipient can view associations of `PrincipalType`: `IAM_PATTERN` on their portfolio. You can create the principals in the recipient account before or after creating the share. |

Response (`CreatePortfolioShareOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortfolioShareToken` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio shares a unique identifier that only returns if the portfolio is shared to an organization node. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OperationNotSupportedException`](shapes-1.md#operationnotsupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateProduct`

- Creates a product.<br>A delegated admin is authorized to invoke this command.<br>The user or role that performs this operation must have the `cloudformation:GetTemplate` IAM policy permission. This policy permission is required when using the `ImportFromPhysicalId` template source in the information data section.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.CreateProduct`
- CLI: `aws servicecatalog create-product`
- boto3: `create_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:CreateProduct`, `codestar-connections:PassConnection`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `cloudformation:GetTemplate`

Request (`CreateProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Name` | string | yes | length 0..8191 | The name of the product. |
| `Owner` | string | yes | length 0..8191 | The owner of the product. |
| `Description` | string | no | length 0..8191 | The description of the product. |
| `Distributor` | string | no | length 0..8191 | The distributor of the product. |
| `SupportDescription` | string | no | length 0..8191 | The support information about the product. |
| `SupportEmail` | string | no | length 0..254 | The contact email for product support. |
| `SupportUrl` | string | no | length 0..2083 | The contact URL for product support.<br>`^https?:\/\//`/ is the pattern used to validate SupportUrl. |
| `ProductType` | [ProductType](shapes-1.md#producttype) | yes | length 0..8191 | The type of product. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..20 | One or more tags. |
| `ProvisioningArtifactParameters` | [ProvisioningArtifactProperties](shapes-1.md#provisioningartifactproperties) | no |  | The configuration of the provisioning artifact. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |
| `SourceConnection` | [SourceConnection](shapes-1.md#sourceconnection) | no |  | Specifies connection details for the created product and syncs the product to the connection source artifact. This automatically manages the product's artifacts based on changes to the source. The `SourceConnection` parameter consists of the following sub-fields.<br>- `Type`<br>- `ConnectionParamters` |

Response (`CreateProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProductViewDetail` | [ProductViewDetail](shapes-1.md#productviewdetail) |  | Information about the product view. |
| `ProvisioningArtifactDetail` | [ProvisioningArtifactDetail](shapes-1.md#provisioningartifactdetail) |  | Information about the provisioning artifact. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | Information about the tags associated with the product. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `CreateProvisionedProductPlan`

- Creates a plan.<br>A plan includes the list of resources to be created (when provisioning a new product) or modified (when updating a provisioned product) when the plan is executed.<br>You can create one plan for each provisioned product. To create a plan for an existing provisioned product, the product status must be AVAILABLE or TAINTED.<br>To view the resource changes in the change set, use DescribeProvisionedProductPlan. To create or modify the provisioned product, use ExecuteProvisionedProductPlan.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.CreateProvisionedProductPlan`
- CLI: `aws servicecatalog create-provisioned-product-plan`
- boto3: `create_provisioned_product_plan` (client `servicecatalog`)
- IAM actions: `servicecatalog:CreateProvisionedProductPlan`

Request (`CreateProvisionedProductPlanInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PlanName` | string | yes |  | The name of the plan. |
| `PlanType` | [ProvisionedProductPlanType](shapes-1.md#provisionedproductplantype) | yes |  | The plan type. |
| `NotificationArns` | list<string> | no | length 0..5 | Passed to CloudFormation. The SNS topic ARNs to which to publish stack-related events. |
| `PathId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The path identifier of the product. This value is optional if the product has a default path, and required if the product has more than one path. To list the paths for a product, use ListLaunchPaths. |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `ProvisionedProductName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]*$` | A user-friendly name for the provisioned product. This value must be unique for the Amazon Web Services account and cannot be updated after the product is provisioned. |
| `ProvisioningArtifactId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `ProvisioningParameters` | list<[UpdateProvisioningParameter](shapes-1.md#updateprovisioningparameter)> | no |  | Parameters specified by the administrator that are required for provisioning the product. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | One or more tags.<br>If the plan is for an existing provisioned product, the product must have a `RESOURCE_UPDATE` constraint with `TagUpdatesOnProvisionedProduct` set to `ALLOWED` to allow tag updates. |

Response (`CreateProvisionedProductPlanOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PlanName` | string |  | The name of the plan. |
| `PlanId` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The plan identifier. |
| `ProvisionProductId` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `ProvisionedProductName` | string | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]*$` | The user-friendly name of the provisioned product. |
| `ProvisioningArtifactId` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateProvisioningArtifact`

- Creates a provisioning artifact (also known as a version) for the specified product.<br>You cannot create a provisioning artifact for a product that was shared with you.<br>The user or role that performs this operation must have the `cloudformation:GetTemplate` IAM policy permission. This policy permission is required when using the `ImportFromPhysicalId` template source in the information data section.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.CreateProvisioningArtifact`
- CLI: `aws servicecatalog create-provisioning-artifact`
- boto3: `create_provisioning_artifact` (client `servicecatalog`)
- IAM actions: `servicecatalog:CreateProvisioningArtifact`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `cloudformation:GetTemplate`

Request (`CreateProvisioningArtifactInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `Parameters` | [ProvisioningArtifactProperties](shapes-1.md#provisioningartifactproperties) | yes |  | The configuration for the provisioning artifact. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |

Response (`CreateProvisioningArtifactOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisioningArtifactDetail` | [ProvisioningArtifactDetail](shapes-1.md#provisioningartifactdetail) |  | Information about the provisioning artifact. |
| `Info` | map<string, string> | length 1..100 | Specify the template source with one of the following options, but not both. Keys accepted: [ `LoadTemplateFromURL`, `ImportFromPhysicalId` ].<br>Use the URL of the CloudFormation template in Amazon S3 or GitHub in JSON format.<br>`LoadTemplateFromURL`<br>Use the URL of the CloudFormation template in Amazon S3 or GitHub in JSON format.<br>`ImportFromPhysicalId`<br>Use the physical id of the resource that contains the template; currently supports CloudFormation stack ARN. |
| `Status` | [Status](shapes-1.md#status) |  | The status of the current request. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateServiceAction`

- Creates a self-service action.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.CreateServiceAction`
- CLI: `aws servicecatalog create-service-action`
- boto3: `create_service_action` (client `servicecatalog`)
- IAM actions: `servicecatalog:CreateServiceAction`, `iam:PassRole`

Request (`CreateServiceActionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_\-.]*$` | The self-service action name. |
| `DefinitionType` | [ServiceActionDefinitionType](shapes-1.md#serviceactiondefinitiontype) | yes |  | The service action definition type. For example, `SSM_AUTOMATION`. |
| `Definition` | map<[ServiceActionDefinitionKey](shapes-1.md#serviceactiondefinitionkey), string> | yes | length 1..100 | The self-service action definition. Can be one of the following:<br>Name<br>The name of the Amazon Web Services Systems Manager document (SSM document). For example, `AWS-RestartEC2Instance`.<br>If you are using a shared SSM document, you must provide the ARN instead of the name.<br>Version<br>The Amazon Web Services Systems Manager automation document version. For example, `"Version": "1"`<br>AssumeRole<br>The Amazon Resource Name (ARN) of the role that performs the self-service actions on your behalf. For example, `"AssumeRole": "arn:aws:iam::12345678910:role/ActionRole"`.<br>To reuse the provisioned product launch role, set to `"AssumeRole": "LAUNCH_ROLE"`.<br>Parameters<br>The list of parameters in JSON format.<br>For example: `[{\"Name\":\"InstanceId\",\"Type\":\"TARGET\"}]` or `[{\"Name\":\"InstanceId\",\"Type\":\"TEXT_VALUE\"}]`. |
| `Description` | string | no | length 0..1024 | The self-service action description. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |

Response (`CreateServiceActionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceActionDetail` | [ServiceActionDetail](shapes-1.md#serviceactiondetail) |  | An object containing information about the self-service action. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateTagOption`

- Creates a TagOption.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.CreateTagOption`
- CLI: `aws servicecatalog create-tag-option`
- boto3: `create_tag_option` (client `servicecatalog`)
- IAM actions: `servicecatalog:CreateTagOption`

Request (`CreateTagOptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The TagOption key. |
| `Value` | string | yes | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The TagOption value. |

Response (`CreateTagOptionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagOptionDetail` | [TagOptionDetail](shapes-1.md#tagoptiondetail) |  | Information about the TagOption. |

Errors: [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `DeleteConstraint`

- Deletes the specified constraint.<br>A delegated admin is authorized to invoke this command.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DeleteConstraint`
- CLI: `aws servicecatalog delete-constraint`
- boto3: `delete_constraint` (client `servicecatalog`)
- IAM actions: `servicecatalog:DeleteConstraint`

Request (`DeleteConstraintInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the constraint. |

Response (`DeleteConstraintOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeletePortfolio`

- Deletes the specified portfolio.<br>You cannot delete a portfolio if it was shared with you or if it has associated products, users, constraints, or shared accounts.<br>A delegated admin is authorized to invoke this command.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DeletePortfolio`
- CLI: `aws servicecatalog delete-portfolio`
- boto3: `delete_portfolio` (client `servicecatalog`)
- IAM actions: `servicecatalog:DeletePortfolio`

Request (`DeletePortfolioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |

Response (`DeletePortfolioOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `DeletePortfolioShare`

- Stops sharing the specified portfolio with the specified account or organization node. Shares to an organization node can only be deleted by the management account of an organization or by a delegated administrator.<br>Note that if a delegated admin is de-registered, portfolio shares created from that account are removed.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DeletePortfolioShare`
- CLI: `aws servicecatalog delete-portfolio-share`
- boto3: `delete_portfolio_share` (client `servicecatalog`)
- IAM actions: `servicecatalog:DeletePortfolioShare`

Request (`DeletePortfolioShareInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `OrganizationNode` | [OrganizationNode](shapes-1.md#organizationnode) | no |  | The organization node to whom you are going to stop sharing. |

Response (`DeletePortfolioShareOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortfolioShareToken` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio share unique identifier. This will only be returned if delete is made to an organization node. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`OperationNotSupportedException`](shapes-1.md#operationnotsupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteProduct`

- Deletes the specified product.<br>You cannot delete a product if it was shared with you or is associated with a portfolio.<br>A delegated admin is authorized to invoke this command.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DeleteProduct`
- CLI: `aws servicecatalog delete-product`
- boto3: `delete_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:DeleteProduct`

Request (`DeleteProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |

Response (`DeleteProductOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `DeleteProvisionedProductPlan`

- Deletes the specified plan.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DeleteProvisionedProductPlan`
- CLI: `aws servicecatalog delete-provisioned-product-plan`
- boto3: `delete_provisioned_product_plan` (client `servicecatalog`)
- IAM actions: `servicecatalog:DeleteProvisionedProductPlan`

Request (`DeleteProvisionedProductPlanInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PlanId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The plan identifier. |
| `IgnoreErrors` | boolean | no | model default `false` | If set to true, Service Catalog stops managing the specified provisioned product even if it cannot delete the underlying resources. |

Response (`DeleteProvisionedProductPlanOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteProvisioningArtifact`

- Deletes the specified provisioning artifact (also known as a version) for the specified product.<br>You cannot delete a provisioning artifact associated with a product that was shared with you. You cannot delete the last provisioning artifact for a product, because a product must have at least one provisioning artifact.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DeleteProvisioningArtifact`
- CLI: `aws servicecatalog delete-provisioning-artifact`
- boto3: `delete_provisioning_artifact` (client `servicecatalog`)
- IAM actions: `servicecatalog:DeleteProvisioningArtifact`

Request (`DeleteProvisioningArtifactInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `ProvisioningArtifactId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |

Response (`DeleteProvisioningArtifactOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteServiceAction`

- Deletes a self-service action.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DeleteServiceAction`
- CLI: `aws servicecatalog delete-service-action`
- boto3: `delete_service_action` (client `servicecatalog`)
- IAM actions: `servicecatalog:DeleteServiceAction`

Request (`DeleteServiceActionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. For example, `act-fs7abcd89wxyz`. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `IdempotencyToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests from the same Amazon Web Services account use the same idempotency token, the same response is returned for each repeated request. |

Response (`DeleteServiceActionOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteTagOption`

- Deletes the specified TagOption.<br>You cannot delete a TagOption if it is associated with a product or portfolio.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DeleteTagOption`
- CLI: `aws servicecatalog delete-tag-option`
- boto3: `delete_tag_option` (client `servicecatalog`)
- IAM actions: `servicecatalog:DeleteTagOption`

Request (`DeleteTagOptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100 | The TagOption identifier. |

Response (`DeleteTagOptionOutput`):

(no members)

Errors: [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `DescribeConstraint`

- Gets information about the specified constraint.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeConstraint`
- CLI: `aws servicecatalog describe-constraint`
- boto3: `describe_constraint` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeConstraint`

Request (`DescribeConstraintInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the constraint. |

Response (`DescribeConstraintOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConstraintDetail` | [ConstraintDetail](shapes-1.md#constraintdetail) |  | Information about the constraint. |
| `ConstraintParameters` | string |  | The constraint parameters. |
| `Status` | [Status](shapes-1.md#status) |  | The status of the current request. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeCopyProductStatus`

- Gets the status of the specified copy product operation.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeCopyProductStatus`
- CLI: `aws servicecatalog describe-copy-product-status`
- boto3: `describe_copy_product_status` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeCopyProductStatus`

Request (`DescribeCopyProductStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `CopyProductToken` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The token for the copy product operation. This token is returned by CopyProduct. |

Response (`DescribeCopyProductStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CopyProductStatus` | [CopyProductStatus](shapes-1.md#copyproductstatus) |  | The status of the copy product operation. |
| `TargetProductId` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the copied product. |
| `StatusDetail` | string |  | The status message. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribePortfolio`

- Gets information about the specified portfolio.<br>A delegated admin is authorized to invoke this command.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribePortfolio`
- CLI: `aws servicecatalog describe-portfolio`
- boto3: `describe_portfolio` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribePortfolio`

Request (`DescribePortfolioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |

Response (`DescribePortfolioOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortfolioDetail` | [PortfolioDetail](shapes-1.md#portfoliodetail) |  | Information about the portfolio. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | Information about the tags associated with the portfolio. |
| `TagOptions` | list<[TagOptionDetail](shapes-1.md#tagoptiondetail)> |  | Information about the TagOptions associated with the portfolio. |
| `Budgets` | list<[BudgetDetail](shapes-1.md#budgetdetail)> |  | Information about the associated budgets. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribePortfolioShareStatus`

- Gets the status of the specified portfolio share operation. This API can only be called by the management account in the organization or by a delegated admin.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribePortfolioShareStatus`
- CLI: `aws servicecatalog describe-portfolio-share-status`
- boto3: `describe_portfolio_share_status` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribePortfolioShareStatus`

Request (`DescribePortfolioShareStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PortfolioShareToken` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The token for the portfolio share operation. This token is returned either by CreatePortfolioShare or by DeletePortfolioShare. |

Response (`DescribePortfolioShareStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortfolioShareToken` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The token for the portfolio share operation. For example, `share-6v24abcdefghi`. |
| `PortfolioId` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `OrganizationNodeValue` | string | pattern `^(^[0-9]{12}$)\|(^arn:aws:organizations::\d{12}:organization\/o-[a-z0-9]{10,32})\|(^o-[a-z0-9]{10,32}$)\|(^arn:aws:organizations::\d{12}:ou\/o-[a-z0-9]{10,32}\/ou-[0-9a-z]{4,32}-[0-9a-z]{8,32}$)\|(^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$)$` | Organization node identifier. It can be either account id, organizational unit id or organization id. |
| `Status` | [ShareStatus](shapes-1.md#sharestatus) |  | Status of the portfolio share operation. |
| `ShareDetails` | [ShareDetails](shapes-1.md#sharedetails) |  | Information about the portfolio share operation. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`OperationNotSupportedException`](shapes-1.md#operationnotsupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribePortfolioShares`

- Returns a summary of each of the portfolio shares that were created for the specified portfolio.<br>You can use this API to determine which accounts or organizational nodes this portfolio have been shared, whether the recipient entity has imported the share, and whether TagOptions are included with the share.<br>The `PortfolioId` and `Type` parameters are both required.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribePortfolioShares`
- CLI: `aws servicecatalog describe-portfolio-shares`
- boto3: `describe_portfolio_shares` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribePortfolioShares`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`DescribePortfolioSharesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The unique identifier of the portfolio for which shares will be retrieved. |
| `Type` | [DescribePortfolioShareType](shapes-1.md#describeportfoliosharetype) | yes |  | The type of portfolio share to summarize. This field acts as a filter on the type of portfolio share, which can be one of the following:<br>1. `ACCOUNT` - Represents an external account to account share.<br>2. `ORGANIZATION` - Represents a share to an organization. This share is available to every account in the organization.<br>3. `ORGANIZATIONAL_UNIT` - Represents a share to an organizational unit.<br>4. `ORGANIZATION_MEMBER_ACCOUNT` - Represents a share to an account in the organization. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `PageSize` | integer | no | range 0..100; model default `0` | The maximum number of items to return with this call. |

Response (`DescribePortfolioSharesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |
| `PortfolioShareDetails` | list<[PortfolioShareDetail](shapes-1.md#portfoliosharedetail)> |  | Summaries about each of the portfolio shares. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeProduct`

- Gets information about the specified product.<br>Note:<br>Running this operation with administrator access results in a failure. DescribeProductAsAdmin should be used instead.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeProduct`
- CLI: `aws servicecatalog describe-product`
- boto3: `describe_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeProduct`

Request (`DescribeProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `Name` | string | no | length 0..8191 | The product name. |

Response (`DescribeProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProductViewSummary` | [ProductViewSummary](shapes-1.md#productviewsummary) |  | Summary information about the product view. |
| `ProvisioningArtifacts` | list<[ProvisioningArtifact](shapes-1.md#provisioningartifact)> |  | Information about the provisioning artifacts for the specified product. |
| `Budgets` | list<[BudgetDetail](shapes-1.md#budgetdetail)> |  | Information about the associated budgets. |
| `LaunchPaths` | list<[LaunchPath](shapes-1.md#launchpath)> |  | Information about the associated launch paths. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeProductAsAdmin`

- Gets information about the specified product. This operation is run with administrator access.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeProductAsAdmin`
- CLI: `aws servicecatalog describe-product-as-admin`
- boto3: `describe_product_as_admin` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeProductAsAdmin`

Request (`DescribeProductAsAdminInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `Name` | string | no | length 0..8191 | The product name. |
| `SourcePortfolioId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The unique identifier of the shared portfolio that the specified product is associated with.<br>You can provide this parameter to retrieve the shared TagOptions associated with the product. If this parameter is provided and if TagOptions sharing is enabled in the portfolio share, the API returns both local and shared TagOptions associated with the product. Otherwise only local TagOptions will be returned. |

Response (`DescribeProductAsAdminOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProductViewDetail` | [ProductViewDetail](shapes-1.md#productviewdetail) |  | Information about the product view. |
| `ProvisioningArtifactSummaries` | list<[ProvisioningArtifactSummary](shapes-1.md#provisioningartifactsummary)> |  | Information about the provisioning artifacts (also known as versions) for the specified product. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | Information about the tags associated with the product. |
| `TagOptions` | list<[TagOptionDetail](shapes-1.md#tagoptiondetail)> |  | Information about the TagOptions associated with the product. |
| `Budgets` | list<[BudgetDetail](shapes-1.md#budgetdetail)> |  | Information about the associated budgets. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeProductView`

- Gets information about the specified product.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeProductView`
- CLI: `aws servicecatalog describe-product-view`
- boto3: `describe_product_view` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeProductView`

Request (`DescribeProductViewInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product view identifier. |

Response (`DescribeProductViewOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProductViewSummary` | [ProductViewSummary](shapes-1.md#productviewsummary) |  | Summary information about the product. |
| `ProvisioningArtifacts` | list<[ProvisioningArtifact](shapes-1.md#provisioningartifact)> |  | Information about the provisioning artifacts for the product. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeProvisionedProduct`

- Gets information about the specified provisioned product.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeProvisionedProduct`
- CLI: `aws servicecatalog describe-provisioned-product`
- boto3: `describe_provisioned_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeProvisionedProduct`

Request (`DescribeProvisionedProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The provisioned product identifier. You must provide the name or ID, but not both.<br>If you do not provide a name or ID, or you provide both name and ID, an `InvalidParametersException` will occur. |
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]*$` | The name of the provisioned product. You must provide the name or ID, but not both.<br>If you do not provide a name or ID, or you provide both name and ID, an `InvalidParametersException` will occur. |

Response (`DescribeProvisionedProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisionedProductDetail` | [ProvisionedProductDetail](shapes-1.md#provisionedproductdetail) |  | Information about the provisioned product. |
| `CloudWatchDashboards` | list<[CloudWatchDashboard](shapes-1.md#cloudwatchdashboard)> |  | Any CloudWatch dashboards that were created when provisioning the product. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeProvisionedProductPlan`

- Gets information about the resource changes for the specified plan.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeProvisionedProductPlan`
- CLI: `aws servicecatalog describe-provisioned-product-plan`
- boto3: `describe_provisioned_product_plan` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeProvisionedProductPlan`

Request (`DescribeProvisionedProductPlanInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PlanId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The plan identifier. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`DescribeProvisionedProductPlanOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisionedProductPlanDetails` | [ProvisionedProductPlanDetails](shapes-1.md#provisionedproductplandetails) |  | Information about the plan. |
| `ResourceChanges` | list<[ResourceChange](shapes-1.md#resourcechange)> |  | Information about the resource changes that will occur when the plan is executed. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeProvisioningArtifact`

- Gets information about the specified provisioning artifact (also known as a version) for the specified product.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeProvisioningArtifact`
- CLI: `aws servicecatalog describe-provisioning-artifact`
- boto3: `describe_provisioning_artifact` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeProvisioningArtifact`

Request (`DescribeProvisioningArtifactInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `ProvisioningArtifactName` | string | no | length 0..8192 | The provisioning artifact name. |
| `ProductName` | string | no | length 0..8191 | The product name. |
| `Verbose` | boolean | no | model default `false` | Indicates whether a verbose level of detail is enabled. |
| `IncludeProvisioningArtifactParameters` | boolean | no | model default `false` | Indicates if the API call response does or does not include additional details about the provisioning parameters. |

Response (`DescribeProvisioningArtifactOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisioningArtifactDetail` | [ProvisioningArtifactDetail](shapes-1.md#provisioningartifactdetail) |  | Information about the provisioning artifact. |
| `Info` | map<string, string> | length 1..100 | The URL of the CloudFormation template in Amazon S3 or GitHub in JSON format. |
| `Status` | [Status](shapes-1.md#status) |  | The status of the current request. |
| `ProvisioningArtifactParameters` | list<[ProvisioningArtifactParameter](shapes-1.md#provisioningartifactparameter)> |  | Information about the parameters used to provision the product. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeProvisioningParameters`

- Gets information about the configuration required to provision the specified product using the specified provisioning artifact.<br>If the output contains a TagOption key with an empty list of values, there is a TagOption conflict for that key. The end user cannot take action to fix the conflict, and launch is not blocked. In subsequent calls to ProvisionProduct, do not include conflicted TagOption keys as tags, or this causes the error "Parameter validation failed: Missing required parameter in Tags[N]:Value". Tag the provisioned product with the value `sc-tagoption-conflict-portfolioId-productId`.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeProvisioningParameters`
- CLI: `aws servicecatalog describe-provisioning-parameters`
- boto3: `describe_provisioning_parameters` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeProvisioningParameters`

Request (`DescribeProvisioningParametersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. You must provide the product name or ID, but not both. |
| `ProductName` | string | no | length 0..8191 | The name of the product. You must provide the name or ID, but not both. |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. You must provide the name or ID, but not both. |
| `ProvisioningArtifactName` | string | no | length 0..8192 | The name of the provisioning artifact. You must provide the name or ID, but not both. |
| `PathId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The path identifier of the product. This value is optional if the product has a default path, and required if the product has more than one path. To list the paths for a product, use ListLaunchPaths. You must provide the name or ID, but not both. |
| `PathName` | string | no | length 1..100 | The name of the path. You must provide the name or ID, but not both. |

Response (`DescribeProvisioningParametersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisioningArtifactParameters` | list<[ProvisioningArtifactParameter](shapes-1.md#provisioningartifactparameter)> |  | Information about the parameters used to provision the product. |
| `ConstraintSummaries` | list<[ConstraintSummary](shapes-1.md#constraintsummary)> |  | Information about the constraints used to provision the product. |
| `UsageInstructions` | list<[UsageInstruction](shapes-1.md#usageinstruction)> |  | Any additional metadata specifically related to the provisioning of the product. For example, see the `Version` field of the CloudFormation template. |
| `TagOptions` | list<[TagOptionSummary](shapes-1.md#tagoptionsummary)> |  | Information about the TagOptions associated with the resource. |
| `ProvisioningArtifactPreferences` | [ProvisioningArtifactPreferences](shapes-1.md#provisioningartifactpreferences) |  | An object that contains information about preferences, such as Regions and accounts, for the provisioning artifact. |
| `ProvisioningArtifactOutputs` | list<[ProvisioningArtifactOutput](shapes-1.md#provisioningartifactoutput)> | length 0..60; deprecated: This property is deprecated and returns the Id and Description of the Provisioning Artifact. Use ProvisioningArtifactOutputKeys instead to get the Keys and Descriptions of the outputs. | The output of the provisioning artifact. |
| `ProvisioningArtifactOutputKeys` | list<[ProvisioningArtifactOutput](shapes-1.md#provisioningartifactoutput)> | length 0..60 | A list of the keys and descriptions of the outputs. These outputs can be referenced from a provisioned product launched from this provisioning artifact. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeRecord`

- Gets information about the specified request operation.<br>Use this operation after calling a request operation (for example, ProvisionProduct, TerminateProvisionedProduct, or UpdateProvisionedProduct).<br>Note:<br>If a provisioned product was transferred to a new owner using UpdateProvisionedProductProperties, the new owner will be able to describe all past records for that product. The previous owner will no longer be able to describe the records, but will be able to use ListRecordHistory to see the product's history from when he was the owner.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeRecord`
- CLI: `aws servicecatalog describe-record`
- boto3: `describe_record` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeRecord`

Request (`DescribeRecordInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The record identifier of the provisioned product. This identifier is returned by the request operation. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |

Response (`DescribeRecordOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecordDetail` | [RecordDetail](shapes-1.md#recorddetail) |  | Information about the product. |
| `RecordOutputs` | list<[RecordOutput](shapes-1.md#recordoutput)> |  | Information about the product created as the result of a request. For example, the output for a CloudFormation-backed product that creates an S3 bucket would include the S3 bucket URL. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeServiceAction`

- Describes a self-service action.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeServiceAction`
- CLI: `aws servicecatalog describe-service-action`
- boto3: `describe_service_action` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeServiceAction`

Request (`DescribeServiceActionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |

Response (`DescribeServiceActionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceActionDetail` | [ServiceActionDetail](shapes-1.md#serviceactiondetail) |  | Detailed information about the self-service action. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeServiceActionExecutionParameters`

- Finds the default parameters for a specific self-service action on a specific provisioned product and returns a map of the results to the user.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeServiceActionExecutionParameters`
- CLI: `aws servicecatalog describe-service-action-execution-parameters`
- boto3: `describe_service_action_execution_parameters` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeServiceActionExecutionParameters`

Request (`DescribeServiceActionExecutionParametersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProvisionedProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioned product. |
| `ServiceActionId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |

Response (`DescribeServiceActionExecutionParametersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceActionParameters` | list<[ExecutionParameter](shapes-1.md#executionparameter)> |  | The parameters of the self-service action. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeTagOption`

- Gets information about the specified TagOption.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DescribeTagOption`
- CLI: `aws servicecatalog describe-tag-option`
- boto3: `describe_tag_option` (client `servicecatalog`)
- IAM actions: `servicecatalog:DescribeTagOption`

Request (`DescribeTagOptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100 | The TagOption identifier. |

Response (`DescribeTagOptionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagOptionDetail` | [TagOptionDetail](shapes-1.md#tagoptiondetail) |  | Information about the TagOption. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `DisableAWSOrganizationsAccess`

- Disable portfolio sharing through the Organizations service. This command will not delete your current shares, but prevents you from creating new shares throughout your organization. Current shares are not kept in sync with your organization structure if the structure changes after calling this API. Only the management account in the organization can call this API.<br>You cannot call this API if there are active delegated administrators in the organization.<br>Note that a delegated administrator is not authorized to invoke `DisableAWSOrganizationsAccess`.<br>Important:<br>If you share an Service Catalog portfolio in an organization within Organizations, and then disable Organizations access for Service Catalog, the portfolio access permissions will not sync with the latest changes to the organization structure. Specifically, accounts that you removed from the organization after disabling Service Catalog access will retain access to the previously shared portfolio.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DisableAWSOrganizationsAccess`
- CLI: `aws servicecatalog disable-aws-organizations-access`
- boto3: `disable_aws_organizations_access` (client `servicecatalog`)
- IAM actions: `servicecatalog:DisableAWSOrganizationsAccess`

Request (`DisableAWSOrganizationsAccessInput`):

(no members)

Response (`DisableAWSOrganizationsAccessOutput`):

(no members)

Errors: [`InvalidStateException`](shapes-1.md#invalidstateexception), [`OperationNotSupportedException`](shapes-1.md#operationnotsupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateBudgetFromResource`

- Disassociates the specified budget from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DisassociateBudgetFromResource`
- CLI: `aws servicecatalog disassociate-budget-from-resource`
- boto3: `disassociate_budget_from_resource` (client `servicecatalog`)
- IAM actions: `servicecatalog:DisassociateBudgetFromResource`

Request (`DisassociateBudgetFromResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BudgetName` | string | yes | length 1..100 | The name of the budget you want to disassociate. |
| `ResourceId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The resource identifier you want to disassociate from. Either a portfolio-id or a product-id. |

Response (`DisassociateBudgetFromResourceOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociatePrincipalFromPortfolio`

- Disassociates a previously associated principal ARN from a specified portfolio.<br>The `PrincipalType` and `PrincipalARN` must match the `AssociatePrincipalWithPortfolio` call request details. For example, to disassociate an association created with a `PrincipalARN` of `PrincipalType` IAM you must use the `PrincipalType` IAM when calling `DisassociatePrincipalFromPortfolio`.<br>For portfolios that have been shared with principal name sharing enabled: after disassociating a principal, share recipient accounts will no longer be able to provision products in this portfolio using a role matching the name of the associated principal.<br>For more information, review [associate-principal-with-portfolio](https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/associate-principal-with-portfolio.html#options) in the Amazon Web Services CLI Command Reference.<br>Note:<br>If you disassociate a principal from a portfolio, with PrincipalType as `IAM`, the same principal will still have access to the portfolio if it matches one of the associated principals of type `IAM_PATTERN`. To fully remove access for a principal, verify all the associated Principals of type `IAM_PATTERN`, and then ensure you disassociate any `IAM_PATTERN` principals that match the principal whose access you are removing.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DisassociatePrincipalFromPortfolio`
- CLI: `aws servicecatalog disassociate-principal-from-portfolio`
- boto3: `disassociate_principal_from_portfolio` (client `servicecatalog`)
- IAM actions: `servicecatalog:DisassociatePrincipalFromPortfolio`

Request (`DisassociatePrincipalFromPortfolioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `PrincipalARN` | string | yes | length 1..1000 | The ARN of the principal (user, role, or group). This field allows an ARN with no `accountID` with or without wildcard characters if `PrincipalType` is `IAM_PATTERN`. |
| `PrincipalType` | [PrincipalType](shapes-1.md#principaltype) | no |  | The supported value is `IAM` if you use a fully defined ARN, or `IAM_PATTERN` if you specify an `IAM` ARN with no AccountId, with or without wildcard characters. |

Response (`DisassociatePrincipalFromPortfolioOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateProductFromPortfolio`

- Disassociates the specified product from the specified portfolio.<br>A delegated admin is authorized to invoke this command.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DisassociateProductFromPortfolio`
- CLI: `aws servicecatalog disassociate-product-from-portfolio`
- boto3: `disassociate_product_from_portfolio` (client `servicecatalog`)
- IAM actions: `servicecatalog:DisassociateProductFromPortfolio`

Request (`DisassociateProductFromPortfolioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |

Response (`DisassociateProductFromPortfolioOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateServiceActionFromProvisioningArtifact`

- Disassociates the specified self-service action association from the specified provisioning artifact.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DisassociateServiceActionFromProvisioningArtifact`
- CLI: `aws servicecatalog disassociate-service-action-from-provisioning-artifact`
- boto3: `disassociate_service_action_from_provisioning_artifact` (client `servicecatalog`)
- IAM actions: `servicecatalog:DisassociateServiceActionFromProvisioningArtifact`

Request (`DisassociateServiceActionFromProvisioningArtifactInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. For example, `prod-abcdzk7xy33qa`. |
| `ProvisioningArtifactId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. For example, `pa-4abcdjnxjj6ne`. |
| `ServiceActionId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. For example, `act-fs7abcd89wxyz`. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `IdempotencyToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests from the same Amazon Web Services account use the same idempotency token, the same response is returned for each repeated request. |

Response (`DisassociateServiceActionFromProvisioningArtifactOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateTagOptionFromResource`

- Disassociates the specified TagOption from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.DisassociateTagOptionFromResource`
- CLI: `aws servicecatalog disassociate-tag-option-from-resource`
- boto3: `disassociate_tag_option_from_resource` (client `servicecatalog`)
- IAM actions: `servicecatalog:DisassociateTagOptionFromResource`

Request (`DisassociateTagOptionFromResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes |  | The resource identifier. |
| `TagOptionId` | string | yes | length 1..100 | The TagOption identifier. |

Response (`DisassociateTagOptionFromResourceOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `EnableAWSOrganizationsAccess`

- Enable portfolio sharing feature through Organizations. This API will allow Service Catalog to receive updates on your organization in order to sync your shares with the current structure. This API can only be called by the management account in the organization.<br>When you call this API, Service Catalog calls `organizations:EnableAWSServiceAccess` on your behalf so that your shares stay in sync with any changes in your Organizations structure.<br>Note that a delegated administrator is not authorized to invoke `EnableAWSOrganizationsAccess`.<br>Important:<br>If you have previously disabled Organizations access for Service Catalog, and then enable access again, the portfolio access permissions might not sync with the latest changes to the organization structure. Specifically, accounts that you removed from the organization after disabling Service Catalog access, and before you enabled access again, can retain access to the previously shared portfolio. As a result, an account that has been removed from the organization might still be able to create or manage Amazon Web Services resources when it is no longer authorized to do so. Amazon Web Services is working to resolve this issue.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.EnableAWSOrganizationsAccess`
- CLI: `aws servicecatalog enable-aws-organizations-access`
- boto3: `enable_aws_organizations_access` (client `servicecatalog`)
- IAM actions: `servicecatalog:EnableAWSOrganizationsAccess`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `organizations:EnableAWSServiceAccess`

Request (`EnableAWSOrganizationsAccessInput`):

(no members)

Response (`EnableAWSOrganizationsAccessOutput`):

(no members)

Errors: [`InvalidStateException`](shapes-1.md#invalidstateexception), [`OperationNotSupportedException`](shapes-1.md#operationnotsupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ExecuteProvisionedProductPlan`

- Provisions or modifies a product based on the resource changes for the specified plan.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ExecuteProvisionedProductPlan`
- CLI: `aws servicecatalog execute-provisioned-product-plan`
- boto3: `execute_provisioned_product_plan` (client `servicecatalog`)
- IAM actions: `servicecatalog:ExecuteProvisionedProductPlan`

Request (`ExecuteProvisionedProductPlanInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PlanId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The plan identifier. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |

Response (`ExecuteProvisionedProductPlanOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecordDetail` | [RecordDetail](shapes-1.md#recorddetail) |  | Information about the result of provisioning the product. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ExecuteProvisionedProductServiceAction`

- Executes a self-service action against a provisioned product.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ExecuteProvisionedProductServiceAction`
- CLI: `aws servicecatalog execute-provisioned-product-service-action`
- boto3: `execute_provisioned_product_service_action` (client `servicecatalog`)
- IAM actions: `servicecatalog:ExecuteProvisionedProductServiceAction`

Request (`ExecuteProvisionedProductServiceActionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProvisionedProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioned product. |
| `ServiceActionId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. For example, `act-fs7abcd89wxyz`. |
| `ExecuteToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | An idempotency token that uniquely identifies the execute request. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Parameters` | map<string, list<string>> | no | length 1..200 | A map of all self-service action parameters and their values. If a provided parameter is of a special type, such as `TARGET`, the provided value will override the default value generated by Service Catalog. If the parameters field is not provided, no additional parameters are passed and default values will be used for any special parameters such as `TARGET`. |

Response (`ExecuteProvisionedProductServiceActionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecordDetail` | [RecordDetail](shapes-1.md#recorddetail) |  | An object containing detailed information about the result of provisioning the product. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetAWSOrganizationsAccessStatus`

- Get the Access Status for Organizations portfolio share feature. This API can only be called by the management account in the organization or by a delegated admin.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.GetAWSOrganizationsAccessStatus`
- CLI: `aws servicecatalog get-aws-organizations-access-status`
- boto3: `get_aws_organizations_access_status` (client `servicecatalog`)
- IAM actions: `servicecatalog:GetAWSOrganizationsAccessStatus`

Request (`GetAWSOrganizationsAccessStatusInput`):

(no members)

Response (`GetAWSOrganizationsAccessStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessStatus` | [AccessStatus](shapes-1.md#accessstatus) |  | The status of the portfolio share feature. |

Errors: [`OperationNotSupportedException`](shapes-1.md#operationnotsupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetProvisionedProductOutputs`

- This API takes either a `ProvisonedProductId` or a `ProvisionedProductName`, along with a list of one or more output keys, and responds with the key/value pairs of those outputs.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.GetProvisionedProductOutputs`
- CLI: `aws servicecatalog get-provisioned-product-outputs`
- boto3: `get_provisioned_product_outputs` (client `servicecatalog`)
- IAM actions: `servicecatalog:GetProvisionedProductOutputs`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`GetProvisionedProductOutputsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProvisionedProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioned product that you want the outputs from. |
| `ProvisionedProductName` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]*$` | The name of the provisioned product that you want the outputs from. |
| `OutputKeys` | list<string> | no | length 0..60 | The list of keys that the API should return with their values. If none are provided, the API will return all outputs of the provisioned product. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`GetProvisionedProductOutputsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Outputs` | list<[RecordOutput](shapes-1.md#recordoutput)> |  | Information about the product created as the result of a request. For example, the output for a CloudFormation-backed product that creates an S3 bucket would include the S3 bucket URL. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ImportAsProvisionedProduct`

- Requests the import of a resource as an Service Catalog provisioned product that is associated to an Service Catalog product and provisioning artifact. Once imported, all supported governance actions are supported on the provisioned product.<br>Resource import only supports CloudFormation stack ARNs. CloudFormation StackSets, and non-root nested stacks, are not supported.<br>The CloudFormation stack must have one of the following statuses to be imported: `CREATE_COMPLETE`, `UPDATE_COMPLETE`, `UPDATE_ROLLBACK_COMPLETE`, `IMPORT_COMPLETE`, and `IMPORT_ROLLBACK_COMPLETE`.<br>Import of the resource requires that the CloudFormation stack template matches the associated Service Catalog product provisioning artifact.<br>Note:<br>When you import an existing CloudFormation stack into a portfolio, Service Catalog does not apply the product's associated constraints during the import process. Service Catalog applies the constraints after you call `UpdateProvisionedProduct` for the provisioned product.<br>The user or role that performs this operation must have the `cloudformation:GetTemplate` and `cloudformation:DescribeStacks` IAM policy permissions.<br>You can only import one provisioned product at a time. The product's CloudFormation stack must have the `IMPORT_COMPLETE` status before you import another.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ImportAsProvisionedProduct`
- CLI: `aws servicecatalog import-as-provisioned-product`
- boto3: `import_as_provisioned_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:ImportAsProvisionedProduct`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `cloudformation:GetTemplate`, `cloudformation:DescribeStacks`

Request (`ImportAsProvisionedProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `ProvisioningArtifactId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `ProvisionedProductName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]*$` | The user-friendly name of the provisioned product. The value must be unique for the Amazon Web Services account. The name cannot be updated after the product is provisioned. |
| `PhysicalId` | string | yes |  | The unique identifier of the resource to be imported. It only currently supports CloudFormation stack IDs. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request. |

Response (`ImportAsProvisionedProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecordDetail` | [RecordDetail](shapes-1.md#recorddetail) |  |  |

Errors: [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListAcceptedPortfolioShares`

- Lists all imported portfolios for which account-to-account shares were accepted by this account. By specifying the `PortfolioShareType`, you can list portfolios for which organizational shares were accepted by this account.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListAcceptedPortfolioShares`
- CLI: `aws servicecatalog list-accepted-portfolio-shares`
- boto3: `list_accepted_portfolio_shares` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListAcceptedPortfolioShares`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListAcceptedPortfolioSharesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `PageSize` | integer | no | range 0..100; model default `0` | The maximum number of items to return with this call. |
| `PortfolioShareType` | [PortfolioShareType](shapes-1.md#portfoliosharetype) | no |  | The type of shared portfolios to list. The default is to list imported portfolios.<br>- `AWS_ORGANIZATIONS` - List portfolios accepted and shared via organizational sharing by the management account or delegated administrator of your organization.<br>- `AWS_SERVICECATALOG` - Deprecated type.<br>- `IMPORTED` - List imported portfolios that have been accepted and shared through account-to-account sharing. |

Response (`ListAcceptedPortfolioSharesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortfolioDetails` | list<[PortfolioDetail](shapes-1.md#portfoliodetail)> |  | Information about the portfolios. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`OperationNotSupportedException`](shapes-1.md#operationnotsupportedexception)

### `ListBudgetsForResource`

- Lists all the budgets associated to the specified resource.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListBudgetsForResource`
- CLI: `aws servicecatalog list-budgets-for-resource`
- boto3: `list_budgets_for_resource` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListBudgetsForResource`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListBudgetsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ResourceId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The resource identifier. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`ListBudgetsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Budgets` | list<[BudgetDetail](shapes-1.md#budgetdetail)> |  | Information about the associated budgets. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListConstraintsForPortfolio`

- Lists the constraints for the specified portfolio and product.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListConstraintsForPortfolio`
- CLI: `aws servicecatalog list-constraints-for-portfolio`
- boto3: `list_constraints_for_portfolio` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListConstraintsForPortfolio`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListConstraintsForPortfolioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`ListConstraintsForPortfolioOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConstraintDetails` | list<[ConstraintDetail](shapes-1.md#constraintdetail)> |  | Information about the constraints. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListLaunchPaths`

- Lists the paths to the specified product. A path describes how the user gets access to a specified product and is necessary when provisioning a product. A path also determines the constraints that are put on a product. A path is dependent on a specific product, porfolio, and principal.<br>Note:<br>When provisioning a product that's been added to a portfolio, you must grant your user, group, or role access to the portfolio. For more information, see [Granting users access](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_users.html) in the Service Catalog User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListLaunchPaths`
- CLI: `aws servicecatalog list-launch-paths`
- boto3: `list_launch_paths` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListLaunchPaths`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListLaunchPathsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`ListLaunchPathsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LaunchPathSummaries` | list<[LaunchPathSummary](shapes-1.md#launchpathsummary)> |  | Information about the launch path. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListOrganizationPortfolioAccess`

- Lists the organization nodes that have access to the specified portfolio. This API can only be called by the management account in the organization or by a delegated admin.<br>If a delegated admin is de-registered, they can no longer perform this operation.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListOrganizationPortfolioAccess`
- CLI: `aws servicecatalog list-organization-portfolio-access`
- boto3: `list_organization_portfolio_access` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListOrganizationPortfolioAccess`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListOrganizationPortfolioAccessInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. For example, `port-2abcdext3y5fk`. |
| `OrganizationNodeType` | [OrganizationNodeType](shapes-1.md#organizationnodetype) | yes |  | The organization node type that will be returned in the output.<br>- `ORGANIZATION` - Organization that has access to the portfolio.<br>- `ORGANIZATIONAL_UNIT` - Organizational unit that has access to the portfolio within your organization.<br>- `ACCOUNT` - Account that has access to the portfolio within your organization. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |

Response (`ListOrganizationPortfolioAccessOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationNodes` | list<[OrganizationNode](shapes-1.md#organizationnode)> |  | Displays information about the organization nodes. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`OperationNotSupportedException`](shapes-1.md#operationnotsupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog/service/2015-12-10/service-catalog-2015-12-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `DescribeProvisioningParameters`: `ProvisioningArtifactOutputs` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated and returns the Id and Description of the Provisioning Artifact. Use ProvisioningArtifactOutputKeys instead to get the Keys and Descriptions of the outputs.").
- Mentions deprecation: input members of the operation `ListAcceptedPortfolioShares`: the model description of `PortfolioShareType` says "AWS_SERVICECATALOG - Deprecated type." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-catalog.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/servicecatalog/2015-12-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
