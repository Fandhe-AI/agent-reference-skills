---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog/service/2015-12-10/service-catalog-2015-12-10.json
---

# AWS Service Catalog operations (service-catalog) (part 2/2)

## Signature / Usage

Operations of `service-catalog` (sdkId `Service Catalog`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListPortfolioAccess`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWS242ServiceCatalogService.ListPortfolioAccess
```

## Options / Props

### `ListPortfolioAccess`

- Lists the account IDs that have access to the specified portfolio.<br>A delegated admin can list the accounts that have access to the shared portfolio. Note that if a delegated admin is de-registered, they can no longer perform this operation.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListPortfolioAccess`
- CLI: `aws servicecatalog list-portfolio-access`
- boto3: `list_portfolio_access` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListPortfolioAccess`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListPortfolioAccessInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `OrganizationParentId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The ID of an organization node the portfolio is shared with. All children of this node with an inherited portfolio share will be returned. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `PageSize` | integer | no | range 0..100; model default `0` | The maximum number of items to return with this call. |

Response (`ListPortfolioAccessOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountIds` | list<string> |  | Information about the Amazon Web Services accounts with access to the portfolio. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListPortfolios`

- Lists all portfolios in the catalog.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListPortfolios`
- CLI: `aws servicecatalog list-portfolios`
- boto3: `list_portfolios` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListPortfolios`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListPortfoliosInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `PageSize` | integer | no | range 0..100; model default `0` | The maximum number of items to return with this call. |

Response (`ListPortfoliosOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortfolioDetails` | list<[PortfolioDetail](shapes-1.md#portfoliodetail)> |  | Information about the portfolios. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception)

### `ListPortfoliosForProduct`

- Lists all portfolios that the specified product is associated with.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListPortfoliosForProduct`
- CLI: `aws servicecatalog list-portfolios-for-product`
- boto3: `list_portfolios_for_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListPortfoliosForProduct`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListPortfoliosForProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `PageSize` | integer | no | range 0..100; model default `0` | The maximum number of items to return with this call. |

Response (`ListPortfoliosForProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortfolioDetails` | list<[PortfolioDetail](shapes-1.md#portfoliodetail)> |  | Information about the portfolios. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListPrincipalsForPortfolio`

- Lists all `PrincipalARN`s and corresponding `PrincipalType`s associated with the specified portfolio.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListPrincipalsForPortfolio`
- CLI: `aws servicecatalog list-principals-for-portfolio`
- boto3: `list_principals_for_portfolio` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListPrincipalsForPortfolio`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListPrincipalsForPortfolioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`ListPrincipalsForPortfolioOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Principals` | list<[Principal](shapes-1.md#principal)> |  | The `PrincipalARN`s and corresponding `PrincipalType`s associated with the portfolio. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListProvisionedProductPlans`

- Lists the plans for the specified provisioned product or all plans to which the user has access.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListProvisionedProductPlans`
- CLI: `aws servicecatalog list-provisioned-product-plans`
- boto3: `list_provisioned_product_plans` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListProvisionedProductPlans`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, items `ProvisionedProductPlans`, pageSize `PageSize`

Request (`ListProvisionedProductPlansInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProvisionProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `AccessLevelFilter` | [AccessLevelFilter](shapes-1.md#accesslevelfilter) | no |  | The access level to use to obtain results. The default is `User`. |

Response (`ListProvisionedProductPlansOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisionedProductPlans` | list<[ProvisionedProductPlanSummary](shapes-1.md#provisionedproductplansummary)> |  | Information about the plans. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListProvisioningArtifacts`

- Lists all provisioning artifacts (also known as versions) for the specified product.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListProvisioningArtifacts`
- CLI: `aws servicecatalog list-provisioning-artifacts`
- boto3: `list_provisioning_artifacts` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListProvisioningArtifacts`

Request (`ListProvisioningArtifactsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |

Response (`ListProvisioningArtifactsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisioningArtifactDetails` | list<[ProvisioningArtifactDetail](shapes-1.md#provisioningartifactdetail)> |  | Information about the provisioning artifacts. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListProvisioningArtifactsForServiceAction`

- Lists all provisioning artifacts (also known as versions) for the specified self-service action.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListProvisioningArtifactsForServiceAction`
- CLI: `aws servicecatalog list-provisioning-artifacts-for-service-action`
- boto3: `list_provisioning_artifacts_for_service_action` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListProvisioningArtifactsForServiceAction`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListProvisioningArtifactsForServiceActionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceActionId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. For example, `act-fs7abcd89wxyz`. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |

Response (`ListProvisioningArtifactsForServiceActionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisioningArtifactViews` | list<[ProvisioningArtifactView](shapes-1.md#provisioningartifactview)> |  | An array of objects with information about product views and provisioning artifacts. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListRecordHistory`

- Lists the specified requests or all performed requests.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListRecordHistory`
- CLI: `aws servicecatalog list-record-history`
- boto3: `list_record_history` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListRecordHistory`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, items `RecordDetails`, pageSize `PageSize`

Request (`ListRecordHistoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `AccessLevelFilter` | [AccessLevelFilter](shapes-1.md#accesslevelfilter) | no |  | The access level to use to obtain results. The default is `User`. |
| `SearchFilter` | [ListRecordHistorySearchFilter](shapes-1.md#listrecordhistorysearchfilter) | no |  | The search filter to scope the results. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`ListRecordHistoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecordDetails` | list<[RecordDetail](shapes-1.md#recorddetail)> |  | The records, in reverse chronological order. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception)

### `ListResourcesForTagOption`

- Lists the resources associated with the specified TagOption.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListResourcesForTagOption`
- CLI: `aws servicecatalog list-resources-for-tag-option`
- boto3: `list_resources_for_tag_option` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListResourcesForTagOption`
- Paginated: inputToken `PageToken`, outputToken `PageToken`, pageSize `PageSize`

Request (`ListResourcesForTagOptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagOptionId` | string | yes | length 1..100 | The TagOption identifier. |
| `ResourceType` | string | no |  | The resource type.<br>- `Portfolio`<br>- `Product` |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`ListResourcesForTagOptionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceDetails` | list<[ResourceDetail](shapes-1.md#resourcedetail)> |  | Information about the resources. |
| `PageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `ListServiceActions`

- Lists all self-service actions.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListServiceActions`
- CLI: `aws servicecatalog list-service-actions`
- boto3: `list_service_actions` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListServiceActions`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListServiceActionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`ListServiceActionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceActionSummaries` | list<[ServiceActionSummary](shapes-1.md#serviceactionsummary)> |  | An object containing information about the service actions associated with the provisioning artifact. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception)

### `ListServiceActionsForProvisioningArtifact`

- Returns a paginated list of self-service actions associated with the specified Product ID and Provisioning Artifact ID.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListServiceActionsForProvisioningArtifact`
- CLI: `aws servicecatalog list-service-actions-for-provisioning-artifact`
- boto3: `list_service_actions_for_provisioning_artifact` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListServiceActionsForProvisioningArtifact`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`ListServiceActionsForProvisioningArtifactInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. For example, `prod-abcdzk7xy33qa`. |
| `ProvisioningArtifactId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. For example, `pa-4abcdjnxjj6ne`. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |

Response (`ListServiceActionsForProvisioningArtifactOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceActionSummaries` | list<[ServiceActionSummary](shapes-1.md#serviceactionsummary)> |  | An object containing information about the self-service actions associated with the provisioning artifact. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListStackInstancesForProvisionedProduct`

- Returns summary information about stack instances that are associated with the specified `CFN_STACKSET` type provisioned product. You can filter for stack instances that are associated with a specific Amazon Web Services account name or Region.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListStackInstancesForProvisionedProduct`
- CLI: `aws servicecatalog list-stack-instances-for-provisioned-product`
- boto3: `list_stack_instances_for_provisioned_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListStackInstancesForProvisionedProduct`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, items `StackInstances`, pageSize `PageSize`

Request (`ListStackInstancesForProvisionedProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProvisionedProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioned product. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |

Response (`ListStackInstancesForProvisionedProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StackInstances` | list<[StackInstance](shapes-1.md#stackinstance)> |  | List of stack instances. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTagOptions`

- Lists the specified TagOptions or all TagOptions.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ListTagOptions`
- CLI: `aws servicecatalog list-tag-options`
- boto3: `list_tag_options` (client `servicecatalog`)
- IAM actions: `servicecatalog:ListTagOptions`
- Paginated: inputToken `PageToken`, outputToken `PageToken`, pageSize `PageSize`

Request (`ListTagOptionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | [ListTagOptionsFilters](shapes-1.md#listtagoptionsfilters) | no |  | The search filters. If no search filters are specified, the output includes all TagOptions. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`ListTagOptionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagOptionDetails` | list<[TagOptionDetail](shapes-1.md#tagoptiondetail)> |  | Information about the TagOptions. |
| `PageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `NotifyProvisionProductEngineWorkflowResult`

- Notifies the result of the provisioning engine execution.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.NotifyProvisionProductEngineWorkflowResult`
- CLI: `aws servicecatalog notify-provision-product-engine-workflow-result`
- boto3: `notify_provision_product_engine_workflow_result` (client `servicecatalog`)
- IAM actions: `servicecatalog:NotifyProvisionProductEngineWorkflowResult`

Request (`NotifyProvisionProductEngineWorkflowResultInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowToken` | string | yes | length 1..20000; pattern `^[0-9A-Za-z+\/=]+$` | The encrypted contents of the provisioning engine execution payload that Service Catalog sends after the Terraform product provisioning workflow starts. |
| `RecordId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the record. |
| `Status` | [EngineWorkflowStatus](shapes-1.md#engineworkflowstatus) | yes |  | The status of the provisioning engine execution. |
| `FailureReason` | string | no | length 1..2048; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The reason why the provisioning engine execution failed. |
| `ResourceIdentifier` | [EngineWorkflowResourceIdentifier](shapes-1.md#engineworkflowresourceidentifier) | no |  | The ID for the provisioned product resources that are part of a resource group. |
| `Outputs` | list<[RecordOutput](shapes-1.md#recordoutput)> | no |  | The output of the provisioning engine execution. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The idempotency token that identifies the provisioning engine execution. |

Response (`NotifyProvisionProductEngineWorkflowResultOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `NotifyTerminateProvisionedProductEngineWorkflowResult`

- Notifies the result of the terminate engine execution.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.NotifyTerminateProvisionedProductEngineWorkflowResult`
- CLI: `aws servicecatalog notify-terminate-provisioned-product-engine-workflow-result`
- boto3: `notify_terminate_provisioned_product_engine_workflow_result` (client `servicecatalog`)
- IAM actions: `servicecatalog:NotifyTerminateProvisionedProductEngineWorkflowResult`

Request (`NotifyTerminateProvisionedProductEngineWorkflowResultInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowToken` | string | yes | length 1..20000; pattern `^[0-9A-Za-z+\/=]+$` | The encrypted contents of the terminate engine execution payload that Service Catalog sends after the Terraform product terminate workflow starts. |
| `RecordId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the record. |
| `Status` | [EngineWorkflowStatus](shapes-1.md#engineworkflowstatus) | yes |  | The status of the terminate engine execution. |
| `FailureReason` | string | no | length 1..2048; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The reason why the terminate engine execution failed. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The idempotency token that identifies the terminate engine execution. |

Response (`NotifyTerminateProvisionedProductEngineWorkflowResultOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `NotifyUpdateProvisionedProductEngineWorkflowResult`

- Notifies the result of the update engine execution.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.NotifyUpdateProvisionedProductEngineWorkflowResult`
- CLI: `aws servicecatalog notify-update-provisioned-product-engine-workflow-result`
- boto3: `notify_update_provisioned_product_engine_workflow_result` (client `servicecatalog`)
- IAM actions: `servicecatalog:NotifyUpdateProvisionedProductEngineWorkflowResult`

Request (`NotifyUpdateProvisionedProductEngineWorkflowResultInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowToken` | string | yes | length 1..20000; pattern `^[0-9A-Za-z+\/=]+$` | The encrypted contents of the update engine execution payload that Service Catalog sends after the Terraform product update workflow starts. |
| `RecordId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the record. |
| `Status` | [EngineWorkflowStatus](shapes-1.md#engineworkflowstatus) | yes |  | The status of the update engine execution. |
| `FailureReason` | string | no | length 1..2048; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The reason why the update engine execution failed. |
| `Outputs` | list<[RecordOutput](shapes-1.md#recordoutput)> | no |  | The output of the update engine execution. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The idempotency token that identifies the update engine execution. |

Response (`NotifyUpdateProvisionedProductEngineWorkflowResultOutput`):

(no members)

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ProvisionProduct`

- Provisions the specified product.<br>A provisioned product is a resourced instance of a product. For example, provisioning a product that's based on an CloudFormation template launches an CloudFormation stack and its underlying resources. You can check the status of this request using DescribeRecord.<br>If the request contains a tag key with an empty list of values, there's a tag conflict for that key. Don't include conflicted keys as tags, or this will cause the error "Parameter validation failed: Missing required parameter in Tags[N]:Value".<br>Note:<br>When provisioning a product that's been added to a portfolio, you must grant your user, group, or role access to the portfolio. For more information, see [Granting users access](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_users.html) in the Service Catalog User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ProvisionProduct`
- CLI: `aws servicecatalog provision-product`
- boto3: `provision_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:ProvisionProduct`

Request (`ProvisionProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. You must provide the name or ID, but not both. |
| `ProductName` | string | no | length 0..8191 | The name of the product. You must provide the name or ID, but not both. |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. You must provide the name or ID, but not both. |
| `ProvisioningArtifactName` | string | no | length 0..8192 | The name of the provisioning artifact. You must provide the name or ID, but not both. |
| `PathId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The path identifier of the product. This value is optional if the product has a default path, and required if the product has more than one path. To list the paths for a product, use ListLaunchPaths. You must provide the name or ID, but not both. |
| `PathName` | string | no | length 1..100 | The name of the path. You must provide the name or ID, but not both. |
| `ProvisionedProductName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]*$` | A user-friendly name for the provisioned product. This value must be unique for the Amazon Web Services account and cannot be updated after the product is provisioned. |
| `ProvisioningParameters` | list<[ProvisioningParameter](shapes-1.md#provisioningparameter)> | no |  | Parameters specified by the administrator that are required for provisioning the product. |
| `ProvisioningPreferences` | [ProvisioningPreferences](shapes-1.md#provisioningpreferences) | no |  | An object that contains information about the provisioning preferences for a stack set. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | One or more tags. |
| `NotificationArns` | list<string> | no | length 0..5 | Passed to CloudFormation. The SNS topic ARNs to which to publish stack-related events. |
| `ProvisionToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | An idempotency token that uniquely identifies the provisioning request. |

Response (`ProvisionProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecordDetail` | [RecordDetail](shapes-1.md#recorddetail) |  | Information about the result of provisioning the product. |

Errors: [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RejectPortfolioShare`

- Rejects an offer to share the specified portfolio.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.RejectPortfolioShare`
- CLI: `aws servicecatalog reject-portfolio-share`
- boto3: `reject_portfolio_share` (client `servicecatalog`)
- IAM actions: `servicecatalog:RejectPortfolioShare`

Request (`RejectPortfolioShareInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `PortfolioShareType` | [PortfolioShareType](shapes-1.md#portfoliosharetype) | no |  | The type of shared portfolios to reject. The default is to reject imported portfolios.<br>- `AWS_ORGANIZATIONS` - Reject portfolios shared by the management account of your organization.<br>- `IMPORTED` - Reject imported portfolios.<br>- `AWS_SERVICECATALOG` - Not supported. (Throws ResourceNotFoundException.)<br>For example, `aws servicecatalog reject-portfolio-share --portfolio-id "port-2qwzkwxt3y5fk" --portfolio-share-type AWS_ORGANIZATIONS` |

Response (`RejectPortfolioShareOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ScanProvisionedProducts`

- Lists the provisioned products that are available (not terminated).<br>To use additional filtering, see SearchProvisionedProducts.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.ScanProvisionedProducts`
- CLI: `aws servicecatalog scan-provisioned-products`
- boto3: `scan_provisioned_products` (client `servicecatalog`)
- IAM actions: `servicecatalog:ScanProvisionedProducts`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, items `ProvisionedProducts`, pageSize `PageSize`

Request (`ScanProvisionedProductsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `AccessLevelFilter` | [AccessLevelFilter](shapes-1.md#accesslevelfilter) | no |  | The access level to use to obtain results. The default is `User`. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`ScanProvisionedProductsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisionedProducts` | list<[ProvisionedProductDetail](shapes-1.md#provisionedproductdetail)> |  | Information about the provisioned products. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception)

### `SearchProducts`

- Gets information about the products to which the caller has access.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.SearchProducts`
- CLI: `aws servicecatalog search-products`
- boto3: `search_products` (client `servicecatalog`)
- IAM actions: `servicecatalog:SearchProducts`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`SearchProductsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Filters` | map<[ProductViewFilterBy](shapes-1.md#productviewfilterby), list<string>> | no |  | The search filters. If no search filters are specified, the output includes all products to which the caller has access. |
| `PageSize` | integer | no | range 0..100; model default `0` | The maximum number of items to return with this call. |
| `SortBy` | [ProductViewSortBy](shapes-1.md#productviewsortby) | no |  | The sort field. If no value is specified, the results are not sorted. |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | The sort order. If no value is specified, the results are not sorted. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`SearchProductsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProductViewSummaries` | list<[ProductViewSummary](shapes-1.md#productviewsummary)> |  | Information about the product views. |
| `ProductViewAggregations` | map<string, list<[ProductViewAggregationValue](shapes-1.md#productviewaggregationvalue)>> |  | The product view aggregations. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception)

### `SearchProductsAsAdmin`

- Gets information about the products for the specified portfolio or all products.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.SearchProductsAsAdmin`
- CLI: `aws servicecatalog search-products-as-admin`
- boto3: `search_products_as_admin` (client `servicecatalog`)
- IAM actions: `servicecatalog:SearchProductsAsAdmin`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`SearchProductsAsAdminInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `Filters` | map<[ProductViewFilterBy](shapes-1.md#productviewfilterby), list<string>> | no |  | The search filters. If no search filters are specified, the output includes all products to which the administrator has access. |
| `SortBy` | [ProductViewSortBy](shapes-1.md#productviewsortby) | no |  | The sort field. If no value is specified, the results are not sorted. |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | The sort order. If no value is specified, the results are not sorted. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |
| `PageSize` | integer | no | range 0..20; model default `0` | The maximum number of items to return with this call. |
| `ProductSource` | [ProductSource](shapes-1.md#productsource) | no |  | Access level of the source of the product. |

Response (`SearchProductsAsAdminOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProductViewDetails` | list<[ProductViewDetail](shapes-1.md#productviewdetail)> |  | Information about the product views. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `SearchProvisionedProducts`

- Gets information about the provisioned products that meet the specified criteria.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.SearchProvisionedProducts`
- CLI: `aws servicecatalog search-provisioned-products`
- boto3: `search_provisioned_products` (client `servicecatalog`)
- IAM actions: `servicecatalog:SearchProvisionedProducts`
- Paginated: inputToken `PageToken`, outputToken `NextPageToken`, pageSize `PageSize`

Request (`SearchProvisionedProductsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `AccessLevelFilter` | [AccessLevelFilter](shapes-1.md#accesslevelfilter) | no |  | The access level to use to obtain results. The default is `Account`. |
| `Filters` | map<[ProvisionedProductViewFilterBy](shapes-1.md#provisionedproductviewfilterby), list<string>> | no |  | The search filters.<br>When the key is `SearchQuery`, the searchable fields are `arn`, `createdTime`, `id`, `lastRecordId`, `idempotencyToken`, `name`, `physicalId`, `productId`, `provisioningArtifactId`, `type`, `status`, `tags`, `userArn`, `userArnSession`, `lastProvisioningRecordId`, `lastSuccessfulProvisioningRecordId`, `productName`, and `provisioningArtifactName`.<br>Example: `"SearchQuery":["status:AVAILABLE"]` |
| `SortBy` | string | no |  | The sort field. If no value is specified, the results are not sorted. The valid values are `arn`, `id`, `name`, and `lastRecordId`. |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | The sort order. If no value is specified, the results are not sorted. |
| `PageSize` | integer | no | range 0..100; model default `0` | The maximum number of items to return with this call. |
| `PageToken` | string | no | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token for the next set of results. To retrieve the first set of results, use null. |

Response (`SearchProvisionedProductsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisionedProducts` | list<[ProvisionedProductAttribute](shapes-1.md#provisionedproductattribute)> |  | Information about the provisioned products. |
| `TotalResultsCount` | integer | model default `0` | The number of provisioned products found. |
| `NextPageToken` | string | length 0..2024; pattern `^[\u0009\u000a\u000d\u0020-\uD7FF\uE000-\uFFFD]*$` | The page token to use to retrieve the next set of results. If there are no additional results, this value is null. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception)

### `TerminateProvisionedProduct`

- Terminates the specified provisioned product.<br>This operation does not delete any records associated with the provisioned product.<br>You can check the status of this request using DescribeRecord.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.TerminateProvisionedProduct`
- CLI: `aws servicecatalog terminate-provisioned-product`
- boto3: `terminate_provisioned_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:TerminateProvisionedProduct`

Request (`TerminateProvisionedProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProvisionedProductName` | string | no | length 1..1224; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}\|arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The name of the provisioned product. You cannot specify both `ProvisionedProductName` and `ProvisionedProductId`. |
| `ProvisionedProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioned product. You cannot specify both `ProvisionedProductName` and `ProvisionedProductId`. |
| `TerminateToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | An idempotency token that uniquely identifies the termination request. This token is only valid during the termination process. After the provisioned product is terminated, subsequent requests to terminate the same provisioned product always return ResourceNotFound. |
| `IgnoreErrors` | boolean | no | model default `false` | If set to true, Service Catalog stops managing the specified provisioned product even if it cannot delete the underlying resources. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `RetainPhysicalResources` | boolean | no | model default `false` | When this boolean parameter is set to true, the `TerminateProvisionedProduct` API deletes the Service Catalog provisioned product. However, it does not remove the CloudFormation stack, stack set, or the underlying resources of the deleted provisioned product. The default value is false. |

Response (`TerminateProvisionedProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecordDetail` | [RecordDetail](shapes-1.md#recorddetail) |  | Information about the result of this request. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateConstraint`

- Updates the specified constraint.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.UpdateConstraint`
- CLI: `aws servicecatalog update-constraint`
- boto3: `update_constraint` (client `servicecatalog`)
- IAM actions: `servicecatalog:UpdateConstraint`, `iam:PassRole`

Request (`UpdateConstraintInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the constraint. |
| `Description` | string | no | length 0..2000 | The updated description of the constraint. |
| `Parameters` | string | no |  | The constraint parameters, in JSON format. The syntax depends on the constraint type as follows:<br>LAUNCH<br>You are required to specify either the `RoleArn` or the `LocalRoleName` but can't use both.<br>Specify the `RoleArn` property as follows:<br>`{"RoleArn" : "arn:aws:iam::123456789012:role/LaunchRole"}`<br>Specify the `LocalRoleName` property as follows:<br>`{"LocalRoleName": "SCBasicLaunchRole"}`<br>If you specify the `LocalRoleName` property, when an account uses the launch constraint, the IAM role with that name in the account will be used. This allows launch-role constraints to be account-agnostic so the administrator can create fewer resources per shared account.<br>Note:<br>The given role name must exist in the account used to create the launch constraint and the account of the user who launches a product with this launch constraint.<br>You cannot have both a `LAUNCH` and a `STACKSET` constraint.<br>You also cannot have more than one `LAUNCH` constraint on a product and portfolio.<br>NOTIFICATION<br>Specify the `NotificationArns` property as follows:<br>`{"NotificationArns" : ["arn:aws:sns:us-east-1:123456789012:Topic"]}`<br>RESOURCE_UPDATE<br>Specify the `TagUpdatesOnProvisionedProduct` property as follows:<br>`{"Version":"2.0","Properties":{"TagUpdateOnProvisionedProduct":"String"}}`<br>The `TagUpdatesOnProvisionedProduct` property accepts a string value of `ALLOWED` or `NOT_ALLOWED`.<br>STACKSET<br>Specify the `Parameters` property as follows:<br>`{"Version": "String", "Properties": {"AccountList": [ "String" ], "RegionList": [ "String" ], "AdminRole": "String", "ExecutionRole": "String"}}`<br>You cannot have both a `LAUNCH` and a `STACKSET` constraint.<br>You also cannot have more than one `STACKSET` constraint on a product and portfolio.<br>Products with a `STACKSET` constraint will launch an CloudFormation stack set.<br>TEMPLATE<br>Specify the `Rules` property. For more information, see [Template Constraint Rules](http://docs.aws.amazon.com/servicecatalog/latest/adminguide/reference-template_constraint_rules.html). |

Response (`UpdateConstraintOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConstraintDetail` | [ConstraintDetail](shapes-1.md#constraintdetail) |  | Information about the constraint. |
| `ConstraintParameters` | string |  | The constraint parameters. |
| `Status` | [Status](shapes-1.md#status) |  | The status of the current request. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdatePortfolio`

- Updates the specified portfolio.<br>You cannot update a product that was shared with you.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.UpdatePortfolio`
- CLI: `aws servicecatalog update-portfolio`
- boto3: `update_portfolio` (client `servicecatalog`)
- IAM actions: `servicecatalog:UpdatePortfolio`

Request (`UpdatePortfolioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The portfolio identifier. |
| `DisplayName` | string | no | length 1..100 | The name to use for display purposes. |
| `Description` | string | no | length 0..2000 | The updated description of the portfolio. |
| `ProviderName` | string | no | length 1..50 | The updated name of the portfolio provider. |
| `AddTags` | list<[Tag](shapes-1.md#tag)> | no | length 0..20 | The tags to add. |
| `RemoveTags` | list<string> | no |  | The tags to remove. |

Response (`UpdatePortfolioOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortfolioDetail` | [PortfolioDetail](shapes-1.md#portfoliodetail) |  | Information about the portfolio. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | Information about the tags associated with the portfolio. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `UpdatePortfolioShare`

- Updates the specified portfolio share. You can use this API to enable or disable `TagOptions` sharing or Principal sharing for an existing portfolio share.<br>The portfolio share cannot be updated if the `CreatePortfolioShare` operation is `IN_PROGRESS`, as the share is not available to recipient entities. In this case, you must wait for the portfolio share to be completed.<br>You must provide the `accountId` or organization node in the input, but not both.<br>If the portfolio is shared to both an external account and an organization node, and both shares need to be updated, you must invoke `UpdatePortfolioShare` separately for each share type.<br>This API cannot be used for removing the portfolio share. You must use `DeletePortfolioShare` API for that action.<br>Note:<br>When you associate a principal with portfolio, a potential privilege escalation path may occur when that portfolio is then shared with other accounts. For a user in a recipient account who is not an Service Catalog Admin, but still has the ability to create Principals (Users/Groups/Roles), that user could create a role that matches a principal name association for the portfolio. Although this user may not know which principal names are associated through Service Catalog, they may be able to guess the user. If this potential escalation path is a concern, then Service Catalog recommends using `PrincipalType` as `IAM`. With this configuration, the `PrincipalARN` must already exist in the recipient account before it can be associated.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.UpdatePortfolioShare`
- CLI: `aws servicecatalog update-portfolio-share`
- boto3: `update_portfolio_share` (client `servicecatalog`)
- IAM actions: `servicecatalog:UpdatePortfolioShare`

Request (`UpdatePortfolioShareInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `PortfolioId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The unique identifier of the portfolio for which the share will be updated. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account Id of the recipient account. This field is required when updating an external account to account type share. |
| `OrganizationNode` | [OrganizationNode](shapes-1.md#organizationnode) | no |  |  |
| `ShareTagOptions` | boolean | no |  | Enables or disables `TagOptions` sharing for the portfolio share. If this field is not provided, the current state of TagOptions sharing on the portfolio share will not be modified. |
| `SharePrincipals` | boolean | no |  | A flag to enables or disables `Principals` sharing in the portfolio. If this field is not provided, the current state of the `Principals` sharing on the portfolio share will not be modified. |

Response (`UpdatePortfolioShareOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PortfolioShareToken` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The token that tracks the status of the `UpdatePortfolioShare` operation for external account to account or organizational type sharing. |
| `Status` | [ShareStatus](shapes-1.md#sharestatus) |  | The status of `UpdatePortfolioShare` operation. You can also obtain the operation status using `DescribePortfolioShareStatus` API. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`OperationNotSupportedException`](shapes-1.md#operationnotsupportedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateProduct`

- Updates the specified product.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.UpdateProduct`
- CLI: `aws servicecatalog update-product`
- boto3: `update_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:UpdateProduct`, `codestar-connections:PassConnection`

Request (`UpdateProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `Name` | string | no | length 0..8191 | The updated product name. |
| `Owner` | string | no | length 0..8191 | The updated owner of the product. |
| `Description` | string | no | length 0..8191 | The updated description of the product. |
| `Distributor` | string | no | length 0..8191 | The updated distributor of the product. |
| `SupportDescription` | string | no | length 0..8191 | The updated support description for the product. |
| `SupportEmail` | string | no | length 0..254 | The updated support email for the product. |
| `SupportUrl` | string | no | length 0..2083 | The updated support URL for the product. |
| `AddTags` | list<[Tag](shapes-1.md#tag)> | no | length 0..20 | The tags to add to the product. |
| `RemoveTags` | list<string> | no |  | The tags to remove from the product. |
| `SourceConnection` | [SourceConnection](shapes-1.md#sourceconnection) | no |  | Specifies connection details for the updated product and syncs the product to the connection source artifact. This automatically manages the product's artifacts based on changes to the source. The `SourceConnection` parameter consists of the following sub-fields.<br>- `Type`<br>- `ConnectionParamters` |

Response (`UpdateProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProductViewDetail` | [ProductViewDetail](shapes-1.md#productviewdetail) |  | Information about the product view. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | Information about the tags associated with the product. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

### `UpdateProvisionedProduct`

- Requests updates to the configuration of the specified provisioned product.<br>If there are tags associated with the object, they cannot be updated or added. Depending on the specific updates requested, this operation can update with no interruption, with some interruption, or replace the provisioned product entirely.<br>You can check the status of this request using DescribeRecord.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.UpdateProvisionedProduct`
- CLI: `aws servicecatalog update-provisioned-product`
- boto3: `update_provisioned_product` (client `servicecatalog`)
- IAM actions: `servicecatalog:UpdateProvisionedProduct`

Request (`UpdateProvisionedProductInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProvisionedProductName` | string | no | length 1..1224; pattern `^[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}\|arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The name of the provisioned product. You cannot specify both `ProvisionedProductName` and `ProvisionedProductId`. |
| `ProvisionedProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioned product. You must provide the name or ID, but not both. |
| `ProductId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the product. You must provide the name or ID, but not both. |
| `ProductName` | string | no | length 0..8191 | The name of the product. You must provide the name or ID, but not both. |
| `ProvisioningArtifactId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `ProvisioningArtifactName` | string | no | length 0..8192 | The name of the provisioning artifact. You must provide the name or ID, but not both. |
| `PathId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The path identifier. This value is optional if the product has a default path, and required if the product has more than one path. You must provide the name or ID, but not both. |
| `PathName` | string | no | length 1..100 | The name of the path. You must provide the name or ID, but not both. |
| `ProvisioningParameters` | list<[UpdateProvisioningParameter](shapes-1.md#updateprovisioningparameter)> | no |  | The new parameters. |
| `ProvisioningPreferences` | [UpdateProvisioningPreferences](shapes-1.md#updateprovisioningpreferences) | no |  | An object that contains information about the provisioning preferences for a stack set. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | One or more tags. Requires the product to have `RESOURCE_UPDATE` constraint with `TagUpdatesOnProvisionedProduct` set to `ALLOWED` to allow tag updates. |
| `UpdateToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The idempotency token that uniquely identifies the provisioning update request. |

Response (`UpdateProvisionedProductOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RecordDetail` | [RecordDetail](shapes-1.md#recorddetail) |  | Information about the result of the request. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateProvisionedProductProperties`

- Requests updates to the properties of the specified provisioned product.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.UpdateProvisionedProductProperties`
- CLI: `aws servicecatalog update-provisioned-product-properties`
- boto3: `update_provisioned_product_properties` (client `servicecatalog`)
- IAM actions: `servicecatalog:UpdateProvisionedProductProperties`, `iam:PassRole`

Request (`UpdateProvisionedProductPropertiesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProvisionedProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioned product. |
| `ProvisionedProductProperties` | map<[PropertyKey](shapes-1.md#propertykey), string> | yes | length 1..100 | A map that contains the provisioned product properties to be updated.<br>The `LAUNCH_ROLE` key accepts role ARNs. This key allows an administrator to call `UpdateProvisionedProductProperties` to update the launch role that is associated with a provisioned product. This role is used when an end user calls a provisioning operation such as `UpdateProvisionedProduct`, `TerminateProvisionedProduct`, or `ExecuteProvisionedProductServiceAction`. Only a role ARN is valid. A user ARN is invalid.<br>The `OWNER` key accepts user ARNs, IAM role ARNs, and STS assumed-role ARNs. The owner is the user that has permission to see, update, terminate, and execute service actions in the provisioned product.<br>The administrator can change the owner of a provisioned product to another IAM or STS entity within the same account. Both end user owners and administrators can see ownership history of the provisioned product using the `ListRecordHistory` API. The new owner can describe all past records for the provisioned product using the `DescribeRecord` API. The previous owner can no longer use `DescribeRecord`, but can still see the product's history from when he was an owner using `ListRecordHistory`.<br>If a provisioned product ownership is assigned to an end user, they can see and perform any action through the API or Service Catalog console such as update, terminate, and execute service actions. If an end user provisions a product and the owner is updated to someone else, they will no longer be able to see or perform any actions through API or the Service Catalog console on that provisioned product. |
| `IdempotencyToken` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The idempotency token that uniquely identifies the provisioning product update request. |

Response (`UpdateProvisionedProductPropertiesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisionedProductId` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The provisioned product identifier. |
| `ProvisionedProductProperties` | map<[PropertyKey](shapes-1.md#propertykey), string> | length 1..100 | A map that contains the properties updated. |
| `RecordId` | string | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the record. |
| `Status` | [RecordStatus](shapes-1.md#recordstatus) |  | The status of the request. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateProvisioningArtifact`

- Updates the specified provisioning artifact (also known as a version) for the specified product.<br>You cannot update a provisioning artifact for a product that was shared with you.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.UpdateProvisioningArtifact`
- CLI: `aws servicecatalog update-provisioning-artifact`
- boto3: `update_provisioning_artifact` (client `servicecatalog`)
- IAM actions: `servicecatalog:UpdateProvisioningArtifact`

Request (`UpdateProvisioningArtifactInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |
| `ProductId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The product identifier. |
| `ProvisioningArtifactId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The identifier of the provisioning artifact. |
| `Name` | string | no | length 0..8192 | The updated name of the provisioning artifact. |
| `Description` | string | no | length 0..8192 | The updated description of the provisioning artifact. |
| `Active` | boolean | no |  | Indicates whether the product version is active.<br>Inactive provisioning artifacts are invisible to end users. End users cannot launch or update a provisioned product from an inactive provisioning artifact. |
| `Guidance` | [ProvisioningArtifactGuidance](shapes-1.md#provisioningartifactguidance) | no |  | Information set by the administrator to provide guidance to end users about which provisioning artifacts to use.<br>The `DEFAULT` value indicates that the product version is active.<br>The administrator can set the guidance to `DEPRECATED` to inform users that the product version is deprecated. Users are able to make updates to a provisioned product of a deprecated version but cannot launch new provisioned products using a deprecated version. |

Response (`UpdateProvisioningArtifactOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvisioningArtifactDetail` | [ProvisioningArtifactDetail](shapes-1.md#provisioningartifactdetail) |  | Information about the provisioning artifact. |
| `Info` | map<string, string> | length 1..100 | The URL of the CloudFormation template in Amazon S3 or GitHub in JSON format. |
| `Status` | [Status](shapes-1.md#status) |  | The status of the current request. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateServiceAction`

- Updates a self-service action.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.UpdateServiceAction`
- CLI: `aws servicecatalog update-service-action`
- boto3: `update_service_action` (client `servicecatalog`)
- IAM actions: `servicecatalog:UpdateServiceAction`, `iam:PassRole`

Request (`UpdateServiceActionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]*$` | The self-service action identifier. |
| `Name` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\-.]*$` | The self-service action name. |
| `Definition` | map<[ServiceActionDefinitionKey](shapes-1.md#serviceactiondefinitionkey), string> | no | length 1..100 | A map that defines the self-service action. |
| `Description` | string | no | length 0..1024 | The self-service action description. |
| `AcceptLanguage` | string | no | length 0..100 | The language code.<br>- `jp` - Japanese<br>- `zh` - Chinese |

Response (`UpdateServiceActionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceActionDetail` | [ServiceActionDetail](shapes-1.md#serviceactiondetail) |  | Detailed information about the self-service action. |

Errors: [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateTagOption`

- Updates the specified TagOption.
- HTTP: `POST /` with `X-Amz-Target: AWS242ServiceCatalogService.UpdateTagOption`
- CLI: `aws servicecatalog update-tag-option`
- boto3: `update_tag_option` (client `servicecatalog`)
- IAM actions: `servicecatalog:UpdateTagOption`

Request (`UpdateTagOptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100 | The TagOption identifier. |
| `Value` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The updated value. |
| `Active` | boolean | no |  | The updated active state. |

Response (`UpdateTagOptionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagOptionDetail` | [TagOptionDetail](shapes-1.md#tagoptiondetail) |  | Information about the TagOption. |

Errors: [`DuplicateResourceException`](shapes-1.md#duplicateresourceexception), [`InvalidParametersException`](shapes-1.md#invalidparametersexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagOptionNotMigratedException`](shapes-1.md#tagoptionnotmigratedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/service-catalog/service/2015-12-10/service-catalog-2015-12-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `UpdateProvisioningArtifact`: the model description of `Guidance` says "The administrator can set the guidance to DEPRECATED to inform users that the product version is deprecated. Users are able to make updates to a provisioned product of a deprecated version but cannot launch new provisioned products using a deprecated version." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-catalog.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/servicecatalog/2015-12-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
