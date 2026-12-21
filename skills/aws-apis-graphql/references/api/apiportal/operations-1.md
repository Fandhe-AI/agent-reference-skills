---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apiportal/service/2026-04-30/apiportal-2026-04-30.json
---

# APIPortal operations (apiportal)

## Signature / Usage

Operations of `apiportal` (sdkId `APIPortal`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateManagedApis`, built from the `smithy.api#http` trait; no values or body.

```http
POST /products/{productId}/associate HTTP/1.1
```

## Options / Props

### `AssociateManagedApis`

- Associate one or more Managed APIs with a product. Best-effort — IDs that fail are returned in {@link AssociateManagedApisResponse#failedItems}; IDs that succeed are omitted. Associating an already-associated Managed API is a no-op (not reported as failure).
- HTTP: `POST /products/{productId}/associate` (success 200)
- CLI: `aws apiportal associate-managed-apis`
- boto3: `associate_managed_apis` (client `apiportal`)
- IAM actions: `apiportal:AssociateManagedApis`

Request (`AssociateManagedApisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product to associate the Managed APIs with. |
| `managedApiIds` | list<string> | body | yes | length 1..25 |  |

Response (`AssociateManagedApisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failedItems` | list<[FailedManagedApiItem](shapes-1.md#failedmanagedapiitem)> | body |  | The Managed APIs that could not be processed. IDs not listed here succeeded. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateManagedApi`

- Promote a discovered API in the API inventory into the managed API list.
- HTTP: `POST /managedapis` (success 201)
- CLI: `aws apiportal create-managed-api`
- boto3: `create_managed_api` (client `apiportal`)
- IAM actions: `apiportal:CreateManagedApi`, `apiportal:TagResource`

Request (`CreateManagedApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `apiSignature` | [ApiSignature](shapes-1.md#apisignature) | body | yes |  | The resource, method, host, port, and path that identify the API. |
| `tags` | map<string, string> | body | no | length 1..50 |  |

Response (`CreateManagedApiResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `managedApiId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the Managed API. |
| `managedApiArn` | string | body | length 20..1011 | The ARN of the Managed API. |
| `apiSignature` | [ApiSignature](shapes-1.md#apisignature) | body |  | The attributes that identify the API. |
| `createdAt` | timestamp | body |  | When the resource was created. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreatePortal`

- Creates a portal that publishes documentation for the products it includes. Use UpdatePortalPublishStatus to publish it.
- HTTP: `POST /portals` (success 201)
- CLI: `aws apiportal create-portal`
- boto3: `create_portal` (client `apiportal`)
- IAM actions: `apiportal:CreatePortal`, `apiportal:GetProduct`, `apiportal:TagResource`

Request (`CreatePortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `portalContent` | [PortalContent](shapes-1.md#portalcontent) | body | yes |  | The portal's display name, description, and theme. |
| `endpointConfiguration` | [EndpointConfigurationRequest](shapes-1.md#endpointconfigurationrequest) | body | yes |  |  |
| `authorization` | [Authorization](shapes-1.md#authorization) | body | yes |  | How readers sign in to the portal, and whether fine-grained access control is on. |
| `includedProductArns` | list<string> | body | no | length 0..200 | The ARNs of the products the portal includes, up to 200. |
| `logoUri` | string | body | no | length 0..1092; pattern `^(s3://[a-z0-9.\-]+/[^/].*)?$` | The S3 location of the portal logo, in the form `s3://bucket/key`. |
| `rumAppMonitorName` | string | body | no | length 0..255 | The name of the CloudWatch RUM app monitor that collects reader telemetry for the portal. |
| `tags` | map<string, string> | body | no | length 1..50 |  |

Response (`CreatePortalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `portalId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the portal. |
| `portalArn` | string | body | length 20..1011 | The ARN of the portal. |
| `endpointConfiguration` | [EndpointConfigurationResponse](shapes-1.md#endpointconfigurationresponse) | body |  | The domain configuration of the portal. |
| `authorization` | [Authorization](shapes-1.md#authorization) | body |  | How readers sign in to the portal, and whether fine-grained access control is on. |
| `portalContent` | [PortalContent](shapes-1.md#portalcontent) | body |  | The portal's display name, description, and theme. |
| `includedProductArns` | list<string> | body | length 0..200 | The ARNs of the products the portal includes. |
| `publishStatus` | [PublishStatus](shapes-1.md#publishstatus) | body |  | The publish status of the portal. Absent if the portal has never been published. |
| `statusException` | [PortalStatusException](shapes-1.md#portalstatusexception) | body |  |  |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `publishedAt` | timestamp | body |  | When the portal was last published. |
| `publishDescription` | string | body | length 0..1024 | The description supplied with the most recent publish request. |
| `rumAppMonitorName` | string | body | length 0..255 | The name of the CloudWatch RUM app monitor that collects reader telemetry for the portal. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreatePortalPreview`

- Starts building a preview of the portal's current content. Use GetPortal to check the preview status and get the preview URL.
- HTTP: `POST /portals/{portalId}/preview` (success 202)
- CLI: `aws apiportal create-portal-preview`
- boto3: `create_portal_preview` (client `apiportal`)
- IAM actions: `apiportal:CreatePortalPreview`, `apiportal:GetProduct`

Request (`CreatePortalPreviewRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `portalId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the portal. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateProduct`

- Creates a product. A product groups Managed APIs with their API pages and product pages so a portal can publish them together.
- HTTP: `POST /products` (success 201)
- CLI: `aws apiportal create-product`
- boto3: `create_product` (client `apiportal`)
- IAM actions: `apiportal:CreateProduct`, `apiportal:TagResource`

Request (`CreateProductRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `displayName` | string | body | yes | length 1..255 | The name of the product, from 1 to 255 characters. |
| `description` | string | body | no | length 0..1024 | A description of the product, up to 1024 characters. |
| `tags` | map<string, string> | body | no | length 1..50 |  |
| `apiSelectionConfiguration` | [ApiSelectionConfiguration](shapes-1.md#apiselectionconfiguration) | body | no |  | How Managed APIs are selected for the product. The selection mode can't be changed after the product is created. |

Response (`CreateProductResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `productId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `productArn` | string | body | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}$` | The ARN of the product. |
| `displayName` | string | body | length 1..255 | The name of the product, from 1 to 255 characters. |
| `displayOrder` | [DisplayOrder](shapes-1.md#displayorder) | body |  | The order of the product's pages and API page sections in the portal navigation. |
| `description` | string | body | length 0..1024 | A description of the product, up to 1024 characters. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `tags` | map<string, string> | body | length 1..50 |  |
| `apiSelectionConfiguration` | [ApiSelectionConfiguration](shapes-1.md#apiselectionconfiguration) | body |  | How Managed APIs are selected for the product. |
| `status` | [ProductStatus](shapes-1.md#productstatus) | body |  |  |
| `failureReason` | [ProductFailureReason](shapes-1.md#productfailurereason) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateProductApiPage`

- Creates an API page that documents a Managed API in a product. The page content is generated asynchronously. Use `status` to track it.
- HTTP: `POST /products/{productId}/apipages` (success 201)
- CLI: `aws apiportal create-product-api-page`
- boto3: `create_product_api_page` (client `apiportal`)
- IAM actions: `apiportal:CreateProductApiPage`, `apiportal:TagResource`

Request (`CreateProductApiPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `managedApiId` | string | body | yes | length 10..30; pattern `^[a-z0-9]+$` | The Managed API this page documents. It must already be associated with the product, and the page's API identifier is taken from the Managed API rather than supplied by the caller. |
| `displayContent` | [ApiPageDisplayContent](shapes-1.md#apipagedisplaycontent) | body | no |  |  |
| `tryItState` | [TryItState](shapes-1.md#tryitstate) | body | no |  | Whether readers can call the API from the page with Try-It. Defaults to `DISABLED`. To enable it, the page's API URL must use HTTPS on a domain that supports Try-It. |
| `tags` | map<string, string> | body | no | length 1..50 |  |

Response (`CreateProductApiPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `productApiPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the API page. |
| `productApiPageArn` | string | body | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}/apipages/[a-z0-9]{10,30}$` | The ARN of the API page. |
| `apiId` | [ApiId](shapes-1.md#apiid) | body |  | The API the page documents. |
| `displayContent` | [ApiPageDisplayContentResponse](shapes-1.md#apipagedisplaycontentresponse) | body |  | The content shown on the page. |
| `tryItState` | [TryItState](shapes-1.md#tryitstate) | body |  | Whether Try-It is enabled on the page. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `status` | [Status](shapes-1.md#status) | body |  | The status of the page content: `IN_PROGRESS` while it is generated, then `AVAILABLE` or `FAILED`. |
| `statusException` | [ProductApiPageStatusException](shapes-1.md#productapipagestatusexception) | body |  |  |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateProductPage`

- Creates a product page with free-form documentation. A product can have up to 40 pages.
- HTTP: `POST /products/{productId}/productpages` (success 201)
- CLI: `aws apiportal create-product-page`
- boto3: `create_product_page` (client `apiportal`)
- IAM actions: `apiportal:CreateProductPage`, `apiportal:TagResource`

Request (`CreateProductPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `displayContent` | [DisplayContent](shapes-1.md#displaycontent) | body | yes |  | The title and body of the page. |
| `tags` | map<string, string> | body | no | length 1..50 |  |

Response (`CreateProductPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `productPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product page. |
| `productPageArn` | string | body | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}/productpages/[a-z0-9]{10,30}$` | The ARN of the product page. |
| `displayContent` | [DisplayContent](shapes-1.md#displaycontent) | body |  | The title and body of the page. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteDiscoveryConfiguration`

- Deletes the discovery configuration and stops any running discovery.
- HTTP: `DELETE /discovery-configuration`
- CLI: `aws apiportal delete-discovery-configuration`
- boto3: `delete_discovery_configuration` (client `apiportal`)
- IAM actions: `apiportal:DeleteDiscoveryConfiguration`
- Idempotent

Request (`DeleteDiscoveryConfigurationRequest`):

(no members)

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteManagedApi`

- Deletes a Managed API.
- HTTP: `DELETE /managedapis/{managedApiId}` (success 204)
- CLI: `aws apiportal delete-managed-api`
- boto3: `delete_managed_api` (client `apiportal`)
- IAM actions: `apiportal:DeleteManagedApi`
- Idempotent

Request (`DeleteManagedApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `managedApiId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the Managed API. |

Response (`DeleteManagedApiResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteOrganizationDiscoveryConfiguration`

- Deletes the organization-wide discovery configuration and stops any running discovery across the organization. Only the organization management account may call this operation.
- HTTP: `DELETE /org-discovery-configuration`
- CLI: `aws apiportal delete-organization-discovery-configuration`
- boto3: `delete_organization_discovery_configuration` (client `apiportal`)
- IAM actions: `apiportal:DeleteOrganizationDiscoveryConfiguration`
- Idempotent

Request (`DeleteOrganizationDiscoveryConfigurationRequest`):

(no members)

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeletePortal`

- Deletes a portal.
- HTTP: `DELETE /portals/{portalId}` (success 204)
- CLI: `aws apiportal delete-portal`
- boto3: `delete_portal` (client `apiportal`)
- IAM actions: `apiportal:DeletePortal`
- Idempotent

Request (`DeletePortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `portalId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the portal. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteProduct`

- Deletes a product.
- HTTP: `DELETE /products/{productId}` (success 204)
- CLI: `aws apiportal delete-product`
- boto3: `delete_product` (client `apiportal`)
- IAM actions: `apiportal:DeleteProduct`
- Idempotent

Request (`DeleteProductRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteProductApiPage`

- Deletes an API page.
- HTTP: `DELETE /products/{productId}/apipages/{productApiPageId}` (success 204)
- CLI: `aws apiportal delete-product-api-page`
- boto3: `delete_product_api_page` (client `apiportal`)
- IAM actions: `apiportal:DeleteProductApiPage`
- Idempotent

Request (`DeleteProductApiPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `productApiPageId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the API page. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteProductPage`

- Deletes a product page.
- HTTP: `DELETE /products/{productId}/productpages/{productPageId}` (success 204)
- CLI: `aws apiportal delete-product-page`
- boto3: `delete_product_page` (client `apiportal`)
- IAM actions: `apiportal:DeleteProductPage`
- Idempotent

Request (`DeleteProductPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `productPageId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product page. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteProductSharingPolicy`

- Deletes the sharing policy of a product. The product is no longer shared.
- HTTP: `DELETE /products/{productId}/sharingpolicy` (success 204)
- CLI: `aws apiportal delete-product-sharing-policy`
- boto3: `delete_product_sharing_policy` (client `apiportal`)
- IAM actions: `apiportal:DeleteProductSharingPolicy`
- Idempotent

Request (`DeleteProductSharingPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateManagedApis`

- Disassociate one or more Managed APIs from a product. Best-effort — IDs that fail are returned in {@link DisassociateManagedApisResponse#failedItems}; IDs that succeed are omitted. Disassociating an unmapped Managed API is a no-op (not reported as failure).
- HTTP: `POST /products/{productId}/disassociate` (success 200)
- CLI: `aws apiportal disassociate-managed-apis`
- boto3: `disassociate_managed_apis` (client `apiportal`)
- IAM actions: `apiportal:DisassociateManagedApis`

Request (`DisassociateManagedApisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product to disassociate the Managed APIs from. |
| `managedApiIds` | list<string> | body | yes | length 1..25 |  |

Response (`DisassociateManagedApisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failedItems` | list<[FailedManagedApiItem](shapes-1.md#failedmanagedapiitem)> | body |  | The Managed APIs that could not be processed. IDs not listed here succeeded. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetApiInventoryItem`

- Gets full details of a single API inventory item.
- HTTP: `GET /api-inventory/item`
- CLI: `aws apiportal get-api-inventory-item`
- boto3: `get_api_inventory_item` (client `apiportal`)
- IAM actions: `apiportal:GetApiInventoryItem`
- Read-only

Request (`GetApiInventoryItemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `method` | [HttpMethod](shapes-1.md#httpmethod) | query `method` | yes |  | The HTTP method of the API. |
| `host` | string | query `host` | yes | length 1..253; pattern `^[A-Za-z0-9.<>*-]+$` |  |
| `port` | integer | query `port` | yes | range 0..65535 | The port the API listens on, from 0 to 65535. |
| `path` | string | query `path` | yes | length 1..4096 | The request path of the API. |
| `resourceArn` | string | query `resourceArn` | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:([0-9]{12})?:.+$` | The ARN of the resource that serves the API, such as an API Gateway stage or a load balancer. |

Response (`GetApiInventoryItemResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `item` | [ApiInventoryItemDetail](shapes-1.md#apiinventoryitemdetail) | body |  | The details of the API inventory item. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetDiscoveryConfiguration`

- Retrieves the discovery configuration for the account and region.
- HTTP: `GET /discovery-configuration`
- CLI: `aws apiportal get-discovery-configuration`
- boto3: `get_discovery_configuration` (client `apiportal`)
- IAM actions: `apiportal:GetDiscoveryConfiguration`
- Read-only

Request (`GetDiscoveryConfigurationRequest`):

(no members)

Response (`GetDiscoveryConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `discoveryConfiguration` | [DiscoveryConfigurationData](shapes-1.md#discoveryconfigurationdata) | body |  | The discovery configuration for the account. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetManagedApi`

- Returns a Managed API, including its security posture findings.
- HTTP: `GET /managedapis/{managedApiId}` (success 200)
- CLI: `aws apiportal get-managed-api`
- boto3: `get_managed_api` (client `apiportal`)
- IAM actions: `apiportal:GetManagedApi`
- Read-only

Request (`GetManagedApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `managedApiId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the Managed API. |

Response (`GetManagedApiResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `managedApiId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the Managed API. |
| `managedApiArn` | string | body | length 20..1011 | The ARN of the Managed API. |
| `apiSignature` | [ApiSignature](shapes-1.md#apisignature) | body |  | The attributes that identify the API. |
| `createdAt` | timestamp | body |  | When the resource was created. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `findings` | list<[ManagedApiFinding](shapes-1.md#managedapifinding)> | body | length ..100 | The security posture findings for the API, up to 100. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetOrganizationDiscoveryConfiguration`

- Retrieves the organization-wide discovery configuration. Only the organization management account and registered delegated administrators may call this operation.
- HTTP: `GET /org-discovery-configuration`
- CLI: `aws apiportal get-organization-discovery-configuration`
- boto3: `get_organization_discovery_configuration` (client `apiportal`)
- IAM actions: `apiportal:GetOrganizationDiscoveryConfiguration`
- Read-only

Request (`GetOrganizationDiscoveryConfigurationRequest`):

(no members)

Response (`GetOrganizationDiscoveryConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `discoveryConfiguration` | [OrganizationDiscoveryConfigurationData](shapes-1.md#organizationdiscoveryconfigurationdata) | body |  | The discovery configuration for the organization. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetPortal`

- Returns the configuration, publish status, and preview status of a portal.
- HTTP: `GET /portals/{portalId}` (success 200)
- CLI: `aws apiportal get-portal`
- boto3: `get_portal` (client `apiportal`)
- IAM actions: `apiportal:GetPortal`
- Read-only

Request (`GetPortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `portalId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the portal. |

Response (`GetPortalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `portalId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the portal. |
| `portalArn` | string | body | length 20..1011 | The ARN of the portal. |
| `endpointConfiguration` | [EndpointConfigurationResponse](shapes-1.md#endpointconfigurationresponse) | body |  | The domain configuration of the portal. |
| `authorization` | [Authorization](shapes-1.md#authorization) | body |  | How readers sign in to the portal, and whether fine-grained access control is on. |
| `portalContent` | [PortalContent](shapes-1.md#portalcontent) | body |  | The portal's display name, description, and theme. |
| `includedProductArns` | list<string> | body | length 0..200 | The ARNs of the products the portal includes. |
| `publishStatus` | [PublishStatus](shapes-1.md#publishstatus) | body |  | The publish status of the portal. Absent if the portal has never been published. |
| `statusException` | [PortalStatusException](shapes-1.md#portalstatusexception) | body |  |  |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `publishedAt` | timestamp | body |  | When the portal was last published. |
| `publishDescription` | string | body | length 0..1024 | The description supplied with the most recent publish request. |
| `rumAppMonitorName` | string | body | length 0..255 | The name of the CloudWatch RUM app monitor that collects reader telemetry for the portal. |
| `preview` | [Preview](shapes-1.md#preview) | body |  | The most recent preview of the portal. Absent if no preview has been created. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetProduct`

- Returns a product. To read a product shared with you by another account, supply `resourceOwnerAccountId`.
- HTTP: `GET /products/{productId}` (success 200)
- CLI: `aws apiportal get-product`
- boto3: `get_product` (client `apiportal`)
- IAM actions: `apiportal:GetProduct`
- Read-only

Request (`GetProductRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `resourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no | pattern `^[0-9]{12}$` | The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account. |

Response (`GetProductResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `productId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `productArn` | string | body | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}$` | The ARN of the product. |
| `displayName` | string | body | length 1..255 | The name of the product, from 1 to 255 characters. |
| `displayOrder` | [DisplayOrder](shapes-1.md#displayorder) | body |  | The order of the product's pages and API page sections in the portal navigation. |
| `description` | string | body | length 0..1024 | A description of the product, up to 1024 characters. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `tags` | map<string, string> | body | length 1..50 |  |
| `apiSelectionConfiguration` | [ApiSelectionConfiguration](shapes-1.md#apiselectionconfiguration) | body |  | How Managed APIs are selected for the product. |
| `status` | [ProductStatus](shapes-1.md#productstatus) | body |  |  |
| `failureReason` | [ProductFailureReason](shapes-1.md#productfailurereason) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetProductApiPage`

- Returns an API page, including its body.
- HTTP: `GET /products/{productId}/apipages/{productApiPageId}` (success 200)
- CLI: `aws apiportal get-product-api-page`
- boto3: `get_product_api_page` (client `apiportal`)
- IAM actions: `apiportal:GetProductApiPage`
- Read-only

Request (`GetProductApiPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `productApiPageId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the API page. |
| `resourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no | pattern `^[0-9]{12}$` | The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account. |
| `includeRawDisplayContent` | boolean | query `includeRawDisplayContent` | no |  | Set to `true` to also return the page body in `rawDisplayContent`. |

Response (`GetProductApiPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `productApiPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the API page. |
| `productApiPageArn` | string | body | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}/apipages/[a-z0-9]{10,30}$` | The ARN of the API page. |
| `apiId` | [ApiId](shapes-1.md#apiid) | body |  | The API the page documents. |
| `displayContent` | [ApiPageDisplayContentResponse](shapes-1.md#apipagedisplaycontentresponse) | body |  | The content shown on the page. |
| `tryItState` | [TryItState](shapes-1.md#tryitstate) | body |  | Whether Try-It is enabled on the page. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `status` | [Status](shapes-1.md#status) | body |  | The status of the page content: `IN_PROGRESS` while it is generated, then `AVAILABLE` or `FAILED`. |
| `rawDisplayContent` | string | body |  | The Markdown body of the page. Returned only when `includeRawDisplayContent` is `true`. |
| `statusException` | [ProductApiPageStatusException](shapes-1.md#productapipagestatusexception) | body |  |  |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetProductPage`

- Returns a product page, including its body.
- HTTP: `GET /products/{productId}/productpages/{productPageId}` (success 200)
- CLI: `aws apiportal get-product-page`
- boto3: `get_product_page` (client `apiportal`)
- IAM actions: `apiportal:GetProductPage`
- Read-only

Request (`GetProductPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `productPageId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product page. |
| `resourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no | pattern `^[0-9]{12}$` | The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account. |

Response (`GetProductPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `productPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product page. |
| `productPageArn` | string | body | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}/productpages/[a-z0-9]{10,30}$` | The ARN of the product page. |
| `displayContent` | [DisplayContent](shapes-1.md#displaycontent) | body |  | The title and body of the page. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetProductSharingPolicy`

- Returns the sharing policy of a product.
- HTTP: `GET /products/{productId}/sharingpolicy` (success 200)
- CLI: `aws apiportal get-product-sharing-policy`
- boto3: `get_product_sharing_policy` (client `apiportal`)
- IAM actions: `apiportal:GetProductSharingPolicy`
- Read-only

Request (`GetProductSharingPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |

Response (`GetProductSharingPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `productId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `policyDocument` | string | body | length 1..307200 | The sharing policy as a JSON resource policy document. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListApiInventoryItems`

- Lists discovered API inventory items with filtering and pagination.
- HTTP: `POST /api-inventory`
- CLI: `aws apiportal list-api-inventory-items`
- boto3: `list_api_inventory_items` (client `apiportal`)
- IAM actions: `apiportal:ListApiInventoryItems`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListApiInventoryItemsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | [ApiInventoryFilters](shapes-1.md#apiinventoryfilters) | body | no |  | Filters that limit the results. Omit it to list every discovered API. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results to return in one page, from 1 to 100. |
| `nextToken` | string | body | no | length 1..2048 | The pagination token returned by a previous call. Omit it to get the first page. |

Response (`ListApiInventoryItemsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ApiInventoryItem](shapes-1.md#apiinventoryitem)> | body |  | The discovered APIs in this page of results. |
| `nextToken` | string | body | length 1..2048 | The token to pass in the next request to get the next page. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `ListDiscoveryStatuses`

- Lists discovery statuses for services.
- HTTP: `GET /discovery/statuses`
- CLI: `aws apiportal list-discovery-statuses`
- boto3: `list_discovery_statuses` (client `apiportal`)
- IAM actions: `apiportal:ListDiscoveryStatuses`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDiscoveryStatusesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `discoverySource` | [DiscoverySource](shapes-1.md#discoverysource) | query `discoverySource` | no |  |  |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in one page, from 1 to 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The pagination token returned by a previous call. Omit it to get the first page. |

Response (`ListDiscoveryStatusesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DiscoveryStatus](shapes-1.md#discoverystatus)> | body |  | The discovery status for each account and discovery source. |
| `nextToken` | string | body | length 1..2048 | The token to pass in the next request to get the next page. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListManagedApiEvents`

- Lists API-security events for a single managed API, most recent first. Returns up to 20 of the most recent events (not paginated).
- HTTP: `GET /managedapis/{managedApiId}/events` (success 200)
- CLI: `aws apiportal list-managed-api-events`
- boto3: `list_managed_api_events` (client `apiportal`)
- IAM actions: `apiportal:ListManagedApiEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListManagedApiEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `managedApiId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the Managed API. |
| `startedAfter` | timestamp | query `startedAfter` | no |  | Inclusive lower bound on each event's start time; only events that started at or after this time are returned. Optional; defaults to 30 days before the current time. |
| `startedBefore` | timestamp | query `startedBefore` | no |  | Exclusive upper bound on each event's start time; only events that started before this time are returned. Optional; defaults to the current time. |
| `maxResults` | integer | query `maxResults` | no | range 1..20 | The maximum number of results to return in one page, from 1 to 20. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The pagination token returned by a previous call. Omit it to get the first page. |

Response (`ListManagedApiEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ManagedApiEventSummary](shapes-1.md#managedapieventsummary)> | body |  |  |
| `nextToken` | string | body | length 1..2048 | The token to pass in the next request to get the next page. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListManagedApis`

- Lists the Managed APIs in your account.
- HTTP: `GET /managedapis` (success 200)
- CLI: `aws apiportal list-managed-apis`
- boto3: `list_managed_apis` (client `apiportal`)
- IAM actions: `apiportal:ListManagedApis`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListManagedApisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in one page, from 1 to 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The pagination token returned by a previous call. Omit it to get the first page. |
| `productId` | string | query `productId` | no | length 10..30; pattern `^[a-z0-9]+$` | Optional filter: when supplied, only Managed APIs associated with this product are returned. |

Response (`ListManagedApisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048 | The token to pass in the next request to get the next page. Absent when there are no more results. |
| `items` | list<[ManagedApiSummary](shapes-1.md#managedapisummary)> | body |  | The Managed APIs in this page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListPortals`

- Lists the portals in your account.
- HTTP: `GET /portals` (success 200)
- CLI: `aws apiportal list-portals`
- boto3: `list_portals` (client `apiportal`)
- IAM actions: `apiportal:ListPortals`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListPortalsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in one page, from 1 to 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The pagination token returned by a previous call. Omit it to get the first page. |

Response (`ListPortalsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[PortalSummary](shapes-1.md#portalsummary)> | body |  | The portals in this page of results. |
| `nextToken` | string | body | length 1..2048 | The token to pass in the next request to get the next page. Absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListProductApiPages`

- Lists the API pages in a product. The results do not include page bodies.
- HTTP: `GET /products/{productId}/apipages` (success 200)
- CLI: `aws apiportal list-product-api-pages`
- boto3: `list_product_api_pages` (client `apiportal`)
- IAM actions: `apiportal:ListProductApiPages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListProductApiPagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The pagination token returned by a previous call. Omit it to get the first page. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in one page, from 1 to 100. |
| `resourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no | pattern `^[0-9]{12}$` | The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account. |

Response (`ListProductApiPagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048 | The token to pass in the next request to get the next page. Absent when there are no more results. |
| `items` | list<[ProductApiPageSummaryNoBody](shapes-1.md#productapipagesummarynobody)> | body |  | The API pages in this page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListProductPages`

- Lists the product pages in a product. The results do not include page bodies.
- HTTP: `GET /products/{productId}/productpages` (success 200)
- CLI: `aws apiportal list-product-pages`
- boto3: `list_product_pages` (client `apiportal`)
- IAM actions: `apiportal:ListProductPages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListProductPagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The pagination token returned by a previous call. Omit it to get the first page. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in one page, from 1 to 100. |
| `resourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no | pattern `^[0-9]{12}$` | The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account. |

Response (`ListProductPagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048 | The token to pass in the next request to get the next page. Absent when there are no more results. |
| `items` | list<[ProductPageSummaryNoBody](shapes-1.md#productpagesummarynobody)> | body |  | The product pages in this page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListProducts`

- Lists products you own, products shared with you, or both.
- HTTP: `GET /products` (success 200)
- CLI: `aws apiportal list-products`
- boto3: `list_products` (client `apiportal`)
- IAM actions: `apiportal:ListProducts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListProductsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in one page, from 1 to 100. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | The pagination token returned by a previous call. Omit it to get the first page. |
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | query `resourceOwner` | no |  | Whose products to return: `SELF` for your own, `OTHER_ACCOUNTS` for products shared with you, or `ALL`. Defaults to `ALL`, or to `SELF` when `managedApiId` is supplied. |
| `managedApiId` | string | query `managedApiId` | no | length 10..30; pattern `^[a-z0-9]+$` | Optional filter: when supplied, only Products this Managed API is associated with are returned. |

Response (`ListProductsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048 | The token to pass in the next request to get the next page. Absent when there are no more results. |
| `items` | list<[ProductSummary](shapes-1.md#productsummary)> | body |  | The products in this page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListTagsForResource`

- Lists the tags for an API Portal resource. One of the three basic tagging operations generated for Tagris integration (ListTagsForResource / TagResource / UntagResource).
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws apiportal list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `apiportal`)
- IAM actions: `apiportal:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:([0-9]{12})?:.+$` | The ARN of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PutDiscoveryConfiguration`

- Creates or updates the discovery configuration
- HTTP: `PUT /discovery-configuration`
- CLI: `aws apiportal put-discovery-configuration`
- boto3: `put_discovery_configuration` (client `apiportal`)
- IAM actions: `apiportal:PutDiscoveryConfiguration`, `apiportal:TagResource`
- Idempotent

Request (`PutDiscoveryConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `discoverySources` | list<[DiscoverySource](shapes-1.md#discoverysource)> | body | no | length 1.. | The sources to discover APIs from. Omitting it removes all sources, which stops discovery for this configuration. |
| `excludedResources` | list<string> | body | no | length 0..50 | The ARNs of resources to leave out of discovery, up to 50. |
| `features` | list<[DiscoveryFeature](shapes-1.md#discoveryfeature)> | body | no |  | Optional capabilities to enable. Omitting it disables all of them, as with the other fields. |
| `tags` | map<string, string> | body | no | length 1..50 |  |

Response (`PutDiscoveryConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `discoveryConfiguration` | [DiscoveryConfigurationData](shapes-1.md#discoveryconfigurationdata) | body |  | The discovery configuration for the account. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `PutOrganizationDiscoveryConfiguration`

- Creates or updates the organization-wide discovery configuration. This is a singleton per organization. Only the organization management account and registered delegated administrators may call this operation.
- HTTP: `PUT /org-discovery-configuration`
- CLI: `aws apiportal put-organization-discovery-configuration`
- boto3: `put_organization_discovery_configuration` (client `apiportal`)
- IAM actions: `apiportal:PutOrganizationDiscoveryConfiguration`, `apiportal:TagResource`
- Idempotent

Request (`PutOrganizationDiscoveryConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `discoverySources` | list<[DiscoverySource](shapes-1.md#discoverysource)> | body | no | length 1.. | The sources to discover APIs from. Omitting it removes all sources, which stops discovery for this configuration. |
| `exclusionFilters` | [DiscoveryExclusionFilters](shapes-1.md#discoveryexclusionfilters) | body | no |  | Exclusion filters for organization-scoped discovery. @deprecated. Remove this once client (Console) moves to discoveryFilters |
| `discoveryFilters` | [OrganizationDiscoveryFilters](shapes-1.md#organizationdiscoveryfilters) | body | no |  | The accounts or organizational units to include in or exclude from discovery. |
| `features` | list<[DiscoveryFeature](shapes-1.md#discoveryfeature)> | body | no |  | Optional capabilities to enable. Omitting it disables all of them, as with the other fields. |
| `tags` | map<string, string> | body | no | length 1..50 |  |

Response (`PutOrganizationDiscoveryConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `discoveryConfiguration` | [OrganizationDiscoveryConfigurationData](shapes-1.md#organizationdiscoveryconfigurationdata) | body |  | The discovery configuration for the organization. |
| `tags` | map<string, string> | body | length 1..50 |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `PutProductSharingPolicy`

- Creates or replaces the sharing policy of a product. The policy controls which other accounts can read the product.
- HTTP: `PUT /products/{productId}/sharingpolicy` (success 200)
- CLI: `aws apiportal put-product-sharing-policy`
- boto3: `put_product_sharing_policy` (client `apiportal`)
- IAM actions: `apiportal:PutProductSharingPolicy`, `apiportal:TagResource`
- Idempotent

Request (`PutProductSharingPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `policyDocument` | string | body | yes | length 1..307200 | The sharing policy as a JSON resource policy document. |
| `tags` | map<string, string> | body | no | length 1..50 |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartDiscovery`

- Starts the API discovery process.
- HTTP: `POST /discovery/start`
- CLI: `aws apiportal start-discovery`
- boto3: `start_discovery` (client `apiportal`)
- IAM actions: `apiportal:StartDiscovery`

Request (`StartDiscoveryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | query `id` | yes | length 1..1600 | Identifier of the discovery configuration to start. Required. Today this is the configuration ARN, which carries the owner account id so a delegated admin or org admin can start an org-scoped configuration that lives in a different account. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StopDiscovery`

- Stops the running API discovery process.
- HTTP: `POST /discovery/stop`
- CLI: `aws apiportal stop-discovery`
- boto3: `stop_discovery` (client `apiportal`)
- IAM actions: `apiportal:StopDiscovery`

Request (`StopDiscoveryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | query `id` | yes | length 1..1600 | Identifier of the discovery configuration to stop. Required. Today this is the configuration ARN, which carries the owner account id so a delegated admin or org admin can stop an org-scoped configuration that lives in a different account. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Adds or updates tags on an API Portal resource. One of the three basic tagging operations generated for Tagris integration (ListTagsForResource / TagResource / UntagResource).
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws apiportal tag-resource`
- boto3: `tag_resource` (client `apiportal`)
- IAM actions: `apiportal:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:([0-9]{12})?:.+$` | The ARN of the resource. |
| `tags` | map<string, string> | body | yes | length 1..50 |  |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes tags from an API Portal resource. One of the three basic tagging operations generated for Tagris integration (ListTagsForResource / TagResource / UntagResource). tagKeys is a query string parameter: for tag-based access control (TBAC/ABAC) to work correctly, API Gateway requires the keys to be removed to be passed as a query string parameter.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws apiportal untag-resource`
- boto3: `untag_resource` (client `apiportal`)
- IAM actions: `apiportal:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:([0-9]{12})?:.+$` | The ARN of the resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | The keys of the tags to remove, up to 50. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdatePortal`

- Updates a portal. Only the fields supplied in the request are changed.
- HTTP: `PATCH /portals/{portalId}` (success 200)
- CLI: `aws apiportal update-portal`
- boto3: `update_portal` (client `apiportal`)
- IAM actions: `apiportal:GetProduct`, `apiportal:UpdatePortal`

Request (`UpdatePortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `portalId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the portal. |
| `portalContent` | [PortalContent](shapes-1.md#portalcontent) | body | no |  | The new display name, description, and theme. Omit it to keep the current values. |
| `endpointConfiguration` | [EndpointConfigurationRequest](shapes-1.md#endpointconfigurationrequest) | body | no |  |  |
| `authorization` | [Authorization](shapes-1.md#authorization) | body | no |  | The new authorization settings. Omit it to keep the current settings. |
| `rumAppMonitorName` | string | body | no | length 0..255 | The new CloudWatch RUM app monitor name. Omit it to keep the current value. |
| `includedProductArns` | list<string> | body | no | length 0..200 | The new list of product ARNs, up to 200. It replaces the current list. Omit it to keep the current list. |
| `logoUri` | string | body | no | length 0..1092; pattern `^(s3://[a-z0-9.\-]+/[^/].*)?$` | The new S3 location of the portal logo, in the form `s3://bucket/key`. An empty string removes the logo. Omit it to keep the current logo. |

Response (`UpdatePortalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `portalId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the portal. |
| `portalArn` | string | body | length 20..1011 | The ARN of the portal. |
| `endpointConfiguration` | [EndpointConfigurationResponse](shapes-1.md#endpointconfigurationresponse) | body |  | The domain configuration of the portal. |
| `authorization` | [Authorization](shapes-1.md#authorization) | body |  | How readers sign in to the portal, and whether fine-grained access control is on. |
| `portalContent` | [PortalContent](shapes-1.md#portalcontent) | body |  | The portal's display name, description, and theme. |
| `includedProductArns` | list<string> | body | length 0..200 | The ARNs of the products the portal includes. |
| `publishStatus` | [PublishStatus](shapes-1.md#publishstatus) | body |  | The publish status of the portal. Absent if the portal has never been published. |
| `statusException` | [PortalStatusException](shapes-1.md#portalstatusexception) | body |  |  |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `publishedAt` | timestamp | body |  | When the portal was last published. |
| `publishDescription` | string | body | length 0..1024 | The description supplied with the most recent publish request. |
| `rumAppMonitorName` | string | body | length 0..255 | The name of the CloudWatch RUM app monitor that collects reader telemetry for the portal. |
| `preview` | [Preview](shapes-1.md#preview) | body |  | The most recent preview of the portal. Absent if no preview has been created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdatePortalPublishStatus`

- Publishes or disables a portal. The change runs asynchronously. Use GetPortal to track `publishStatus`.
- HTTP: `POST /portals/{portalId}/publish` (success 202)
- CLI: `aws apiportal update-portal-publish-status`
- boto3: `update_portal_publish_status` (client `apiportal`)
- IAM actions: `apiportal:GetProduct`, `apiportal:UpdatePortalPublishStatus`

Request (`UpdatePortalPublishStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `portalId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the portal. |
| `status` | [DesiredPublishStatus](shapes-1.md#desiredpublishstatus) | body | yes |  |  |
| `description` | string | body | no | length 0..1024 | A description of this publish request, up to 1024 characters. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateProduct`

- Updates a product. Only the fields supplied in the request are changed.
- HTTP: `PATCH /products/{productId}` (success 200)
- CLI: `aws apiportal update-product`
- boto3: `update_product` (client `apiportal`)
- IAM actions: `apiportal:UpdateProduct`

Request (`UpdateProductRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `displayName` | string | body | no | length 1..255 | The new name of the product. Omit it to keep the current name. |
| `description` | string | body | no | length 0..1024 | The new description of the product. Omit it to keep the current description. |
| `displayOrder` | [DisplayOrder](shapes-1.md#displayorder) | body | no |  | The new page order. Omit it to keep the current order. |
| `apiSelectionConfiguration` | [ApiSelectionConfiguration](shapes-1.md#apiselectionconfiguration) | body | no |  | The new API selection settings. The selection mode must match the mode the product was created with. Omit it to keep the current settings. |

Response (`UpdateProductResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `productId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `productArn` | string | body | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}$` | The ARN of the product. |
| `displayName` | string | body | length 1..255 | The name of the product, from 1 to 255 characters. |
| `displayOrder` | [DisplayOrder](shapes-1.md#displayorder) | body |  | The order of the product's pages and API page sections in the portal navigation. |
| `description` | string | body | length 0..1024 | A description of the product, up to 1024 characters. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `apiSelectionConfiguration` | [ApiSelectionConfiguration](shapes-1.md#apiselectionconfiguration) | body |  | How Managed APIs are selected for the product. |
| `status` | [ProductStatus](shapes-1.md#productstatus) | body |  |  |
| `failureReason` | [ProductFailureReason](shapes-1.md#productfailurereason) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateProductApiPage`

- Updates an API page. Only the fields supplied in the request are changed.
- HTTP: `PATCH /products/{productId}/apipages/{productApiPageId}` (success 200)
- CLI: `aws apiportal update-product-api-page`
- boto3: `update_product_api_page` (client `apiportal`)
- IAM actions: `apiportal:UpdateProductApiPage`
- Idempotent

Request (`UpdateProductApiPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `productApiPageId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the API page. |
| `displayContent` | [ApiPageDisplayContent](shapes-1.md#apipagedisplaycontent) | body | no |  |  |
| `tryItState` | [TryItState](shapes-1.md#tryitstate) | body | no |  | The new Try-It setting. Omit it to keep the current setting. To enable it, the page's API URL must use HTTPS on a domain that supports Try-It. |

Response (`UpdateProductApiPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `productApiPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the API page. |
| `productApiPageArn` | string | body | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}/apipages/[a-z0-9]{10,30}$` | The ARN of the API page. |
| `apiId` | [ApiId](shapes-1.md#apiid) | body |  | The API the page documents. |
| `displayContent` | [ApiPageDisplayContentResponse](shapes-1.md#apipagedisplaycontentresponse) | body |  | The content shown on the page. |
| `tryItState` | [TryItState](shapes-1.md#tryitstate) | body |  | Whether Try-It is enabled on the page. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |
| `status` | [Status](shapes-1.md#status) | body |  | The status of the page content: `IN_PROGRESS` while it is generated, then `AVAILABLE` or `FAILED`. |
| `statusException` | [ProductApiPageStatusException](shapes-1.md#productapipagestatusexception) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateProductPage`

- Updates a product page.
- HTTP: `PATCH /products/{productId}/productpages/{productPageId}` (success 200)
- CLI: `aws apiportal update-product-page`
- boto3: `update_product_page` (client `apiportal`)
- IAM actions: `apiportal:UpdateProductPage`
- Idempotent

Request (`UpdateProductPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `productId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `productPageId` | string | uri | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product page. |
| `displayContent` | [DisplayContent](shapes-1.md#displaycontent) | body | no |  | The new title and body of the page. Omit it to keep the current content. |

Response (`UpdateProductPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `productPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product page. |
| `productPageArn` | string | body | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}/productpages/[a-z0-9]{10,30}$` | The ARN of the product page. |
| `displayContent` | [DisplayContent](shapes-1.md#displaycontent) | body |  | The title and body of the page. |
| `updatedAt` | timestamp | body |  | When the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apiportal/service/2026-04-30/apiportal-2026-04-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `PutOrganizationDiscoveryConfiguration`: the model description of `exclusionFilters` says "Exclusion filters for organization-scoped discovery. @deprecated. Remove this once client (Console) moves to discoveryFilters" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apiportal.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/apiportal/2026-04-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `ListManagedApiEvents` says "Returns up to 20 of the most recent events (not paginated)."; the AWS CLI Command Reference (apiportal list-managed-api-events) (https://docs.aws.amazon.com/cli/latest/reference/apiportal/list-managed-api-events.html, retrieved 2026-12-14) states "`list-managed-api-events` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results."; the operation has the `smithy.api#paginated` trait in the same model (inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`); its request has the query members `nextToken` ("The pagination token returned by a previous call. Omit it to get the first page.") and `maxResults` (1 to 20 per page), and its response has `nextToken` ("The token to pass in the next request to get the next page. Absent when there are no more results."). The same command reference page repeats the model text in its Description. The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/apiportal/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
