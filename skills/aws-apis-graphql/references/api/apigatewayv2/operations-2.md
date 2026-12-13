---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json
---

# AmazonApiGatewayV2 operations (apigatewayv2) (part 2/3)

## Signature / Usage

Operations of `apigatewayv2` (sdkId `ApiGatewayV2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetIntegrations`, built from the `smithy.api#http` trait; no values or body.

```http
GET /v2/apis/{ApiId}/integrations HTTP/1.1
```

## Options / Props

### `GetIntegrations`

- Gets the Integrations for an API.
- HTTP: `GET /v2/apis/{ApiId}/integrations` (success 200)
- CLI: `aws apigatewayv2 get-integrations`
- boto3: `get_integrations` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetIntegrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetIntegrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[Integration](shapes-1.md#integration)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetModel`

- Gets a Model.
- HTTP: `GET /v2/apis/{ApiId}/models/{ModelId}` (success 200)
- CLI: `aws apigatewayv2 get-model`
- boto3: `get_model` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ModelId` | string | uri | yes |  | The model ID. |

Response (`GetModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContentType` | string | body |  | The content-type for the model, for example, "application/json". |
| `Description` | string | body |  | The description of the model. |
| `ModelId` | string | body |  | The model identifier. |
| `Name` | string | body |  | The name of the model. Must be alphanumeric. |
| `Schema` | string | body |  | The schema for the model. For application/json models, this should be JSON schema draft 4 model. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetModelTemplate`

- Gets a model template.
- HTTP: `GET /v2/apis/{ApiId}/models/{ModelId}/template` (success 200)
- CLI: `aws apigatewayv2 get-model-template`
- boto3: `get_model_template` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetModelTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ModelId` | string | uri | yes |  | The model ID. |

Response (`GetModelTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | body |  | The template value. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetModels`

- Gets the Models for an API.
- HTTP: `GET /v2/apis/{ApiId}/models` (success 200)
- CLI: `aws apigatewayv2 get-models`
- boto3: `get_models` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[Model](shapes-1.md#model)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetPortal`

- Gets a portal.
- HTTP: `GET /v2/portals/{PortalId}` (success 200)
- CLI: `aws apigatewayv2 get-portal`
- boto3: `get_portal` (client `apigatewayv2`)
- IAM actions: `apigateway:GetPortal`

Request (`GetPortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalId` | string | uri | yes |  | The portal identifier. |

Response (`GetPortalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Authorization` | [Authorization](shapes-1.md#authorization) | body |  | The authorization for the portal. |
| `EndpointConfiguration` | [EndpointConfigurationResponse](shapes-1.md#endpointconfigurationresponse) | body |  | The endpoint configuration. |
| `IncludedPortalProductArns` | list<string> | body |  | The ARNs of the portal products included in the portal. |
| `LastModified` | timestamp | body |  | The timestamp when the portal was last modified. |
| `LastPublished` | timestamp | body |  | The timestamp when the portal was last published. |
| `LastPublishedDescription` | string | body | length 0..1024 | The publish description used when the portal was last published. |
| `PortalArn` | string | body | length 20..2048 | The ARN of the portal. |
| `PortalContent` | [PortalContent](shapes-1.md#portalcontent) | body |  | Contains the content that is visible to portal consumers including the themes, display names, and description. |
| `PortalId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The portal identifier. |
| `Preview` | [Preview](shapes-1.md#preview) | body |  | Represents the preview endpoint and the any possible error messages during preview generation. |
| `PublishStatus` | [PublishStatus](shapes-1.md#publishstatus) | body |  | The publish status of a portal. |
| `RumAppMonitorName` | string | body | length 0..255 | The CloudWatch RUM app monitor name. |
| `StatusException` | [StatusException](shapes-1.md#statusexception) | body |  | The status exception information. |
| `Tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetPortalProduct`

- Gets a portal product.
- HTTP: `GET /v2/portalproducts/{PortalProductId}` (success 200)
- CLI: `aws apigatewayv2 get-portal-product`
- boto3: `get_portal_product` (client `apigatewayv2`)
- IAM actions: `apigateway:GetPortalProduct`

Request (`GetPortalProductRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |
| `ResourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no |  | The account ID of the resource owner of the portal product. |

Response (`GetPortalProductResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body | length 0..1024 | The description of a portal product. |
| `DisplayName` | string | body | length 1..255 | The display name. |
| `DisplayOrder` | [DisplayOrder](shapes-1.md#displayorder) | body |  | The display order. |
| `LastModified` | timestamp | body |  | The timestamp when the portal product was last modified. |
| `PortalProductArn` | string | body | length 20..2048 | The ARN of the portal product. |
| `PortalProductId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The portal product identifier. |
| `Tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetPortalProductSharingPolicy`

- Gets the sharing policy for a portal product.
- HTTP: `GET /v2/portalproducts/{PortalProductId}/sharingpolicy` (success 200)
- CLI: `aws apigatewayv2 get-portal-product-sharing-policy`
- boto3: `get_portal_product_sharing_policy` (client `apigatewayv2`)
- IAM actions: `apigateway:GetPortalProductSharingPolicy`

Request (`GetPortalProductSharingPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |

Response (`GetPortalProductSharingPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyDocument` | string | body | length 1..307200 | The product sharing policy. |
| `PortalProductId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The portal product identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetProductPage`

- Gets a product page of a portal product.
- HTTP: `GET /v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}` (success 200)
- CLI: `aws apigatewayv2 get-product-page`
- boto3: `get_product_page` (client `apigatewayv2`)
- IAM actions: `apigateway:GetProductPage`

Request (`GetProductPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |
| `ProductPageId` | string | uri | yes |  | The portal product identifier. |
| `ResourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no |  | The account ID of the resource owner of the portal product. |

Response (`GetProductPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DisplayContent` | [DisplayContent](shapes-1.md#displaycontent) | body |  | The content of the product page. |
| `LastModified` | timestamp | body |  | The timestamp when the product page was last modified. |
| `ProductPageArn` | string | body | length 20..2048 | The ARN of the product page. |
| `ProductPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The product page identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetProductRestEndpointPage`

- Gets a product REST endpoint page.
- HTTP: `GET /v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}` (success 200)
- CLI: `aws apigatewayv2 get-product-rest-endpoint-page`
- boto3: `get_product_rest_endpoint_page` (client `apigatewayv2`)
- IAM actions: `apigateway:GetProductRestEndpointPage`

Request (`GetProductRestEndpointPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IncludeRawDisplayContent` | string | query `includeRawDisplayContent` | no |  | The query parameter to include raw display content. |
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |
| `ProductRestEndpointPageId` | string | uri | yes |  | The product REST endpoint identifier. |
| `ResourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no |  | The account ID of the resource owner of the portal product. |

Response (`GetProductRestEndpointPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DisplayContent` | [EndpointDisplayContentResponse](shapes-1.md#endpointdisplaycontentresponse) | body |  | The content of the product REST endpoint page. |
| `LastModified` | timestamp | body |  | The timestamp when the product REST endpoint page was last modified. |
| `ProductRestEndpointPageArn` | string | body | length 20..2048 | The ARN of the product REST endpoint page. |
| `ProductRestEndpointPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The product REST endpoint page identifier. |
| `RawDisplayContent` | string | body |  | The raw display content of the product REST endpoint page. |
| `RestEndpointIdentifier` | [RestEndpointIdentifier](shapes-1.md#restendpointidentifier) | body |  | The REST endpoint identifier. |
| `Status` | [Status](shapes-1.md#status) | body |  | The status of the product REST endpoint page. |
| `StatusException` | [StatusException](shapes-1.md#statusexception) | body |  | The status exception information. |
| `TryItState` | [TryItState](shapes-1.md#tryitstate) | body |  | The try it state. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetRoute`

- Gets a Route.
- HTTP: `GET /v2/apis/{ApiId}/routes/{RouteId}` (success 200)
- CLI: `aws apigatewayv2 get-route`
- boto3: `get_route` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetRouteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `RouteId` | string | uri | yes |  | The route ID. |

Response (`GetRouteResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiGatewayManaged` | boolean | body |  | Specifies whether a route is managed by API Gateway. If you created an API using quick create, the $default route is managed by API Gateway. You can't modify the $default route key. |
| `ApiKeyRequired` | boolean | body |  | Specifies whether an API key is required for this route. Supported only for WebSocket APIs. |
| `AuthorizationScopes` | list<string> | body |  | A list of authorization scopes configured on a route. The scopes are used with a JWT authorizer to authorize the method invocation. The authorization works by matching the route scopes against the scopes parsed from the access token in the incoming request. The method invocation is authorized if any route scope matches a claimed scope in the access token. Otherwise, the invocation is not authorized. When the route scope is configured, the client must provide an access token instead of an identity token for authorization purposes. |
| `AuthorizationType` | [AuthorizationType](shapes-1.md#authorizationtype) | body |  | The authorization type for the route. For WebSocket APIs, valid values are NONE for open access, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda authorizer For HTTP APIs, valid values are NONE for open access, JWT for using JSON Web Tokens, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda authorizer. |
| `AuthorizerId` | string | body |  | The identifier of the Authorizer resource to be associated with this route. The authorizer identifier is generated by API Gateway when you created the authorizer. |
| `ModelSelectionExpression` | string | body |  | The model selection expression for the route. Supported only for WebSocket APIs. |
| `OperationName` | string | body |  | The operation name for the route. |
| `RequestModels` | map<string, string> | body |  | The request models for the route. Supported only for WebSocket APIs. |
| `RequestParameters` | map<string, [ParameterConstraints](shapes-1.md#parameterconstraints)> | body |  | The request parameters for the route. Supported only for WebSocket APIs. |
| `RouteId` | string | body |  | The route ID. |
| `RouteKey` | string | body |  | The route key for the route. |
| `RouteResponseSelectionExpression` | string | body |  | The route response selection expression for the route. Supported only for WebSocket APIs. |
| `Target` | string | body |  | The target for the route. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetRouteResponse`

- Gets a RouteResponse.
- HTTP: `GET /v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}` (success 200)
- CLI: `aws apigatewayv2 get-route-response`
- boto3: `get_route_response` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetRouteResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `RouteId` | string | uri | yes |  | The route ID. |
| `RouteResponseId` | string | uri | yes |  | The route response ID. |

Response (`GetRouteResponseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ModelSelectionExpression` | string | body |  | Represents the model selection expression of a route response. Supported only for WebSocket APIs. |
| `ResponseModels` | map<string, string> | body |  | Represents the response models of a route response. |
| `ResponseParameters` | map<string, [ParameterConstraints](shapes-1.md#parameterconstraints)> | body |  | Represents the response parameters of a route response. |
| `RouteResponseId` | string | body |  | Represents the identifier of a route response. |
| `RouteResponseKey` | string | body |  | Represents the route response key of a route response. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetRouteResponses`

- Gets the RouteResponses for a Route.
- HTTP: `GET /v2/apis/{ApiId}/routes/{RouteId}/routeresponses` (success 200)
- CLI: `aws apigatewayv2 get-route-responses`
- boto3: `get_route_responses` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetRouteResponsesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |
| `RouteId` | string | uri | yes |  | The route ID. |

Response (`GetRouteResponsesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[RouteResponse](shapes-1.md#routeresponse)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetRoutes`

- Gets the Routes for an API.
- HTTP: `GET /v2/apis/{ApiId}/routes` (success 200)
- CLI: `aws apigatewayv2 get-routes`
- boto3: `get_routes` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetRoutesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetRoutesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[Route](shapes-1.md#route)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetRoutingRule`

- Gets a routing rule.
- HTTP: `GET /v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}` (success 200)
- CLI: `aws apigatewayv2 get-routing-rule`
- boto3: `get_routing_rule` (client `apigatewayv2`)
- IAM actions: `apigateway:GetRoutingRule`

Request (`GetRoutingRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes |  | The domain name. |
| `DomainNameId` | string | query `domainNameId` | no |  | The domain name ID. |
| `RoutingRuleId` | string | uri | yes |  | The routing rule ID. |

Response (`GetRoutingRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Actions` | list<[RoutingRuleAction](shapes-1.md#routingruleaction)> | body |  | The resulting action based on matching a routing rules condition. Only InvokeApi is supported. |
| `Conditions` | list<[RoutingRuleCondition](shapes-1.md#routingrulecondition)> | body |  | The conditions of the routing rule. |
| `Priority` | integer | body | range 1..1000000 | The order in which API Gateway evaluates a rule. Priority is evaluated from the lowest value to the highest value. |
| `RoutingRuleArn` | string | body |  | The routing rule ARN. |
| `RoutingRuleId` | string | body |  | The routing rule ID. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetStage`

- Gets a Stage.
- HTTP: `GET /v2/apis/{ApiId}/stages/{StageName}` (success 200)
- CLI: `aws apigatewayv2 get-stage`
- boto3: `get_stage` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetStageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `StageName` | string | uri | yes |  | The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |

Response (`GetStageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessLogSettings` | [AccessLogSettings](shapes-1.md#accesslogsettings) | body |  | Settings for logging access in this stage. |
| `ApiGatewayManaged` | boolean | body |  | Specifies whether a stage is managed by API Gateway. If you created an API using quick create, the $default stage is managed by API Gateway. You can't modify the $default stage. |
| `AutoDeploy` | boolean | body |  | Specifies whether updates to an API automatically trigger a new deployment. The default value is false. |
| `ClientCertificateId` | string | body |  | The identifier of a client certificate for a Stage. Supported only for WebSocket APIs. |
| `CreatedDate` | timestamp | body |  | The timestamp when the stage was created. |
| `DefaultRouteSettings` | [RouteSettings](shapes-1.md#routesettings) | body |  | Default route settings for the stage. |
| `DeploymentId` | string | body |  | The identifier of the Deployment that the Stage is associated with. Can't be updated if autoDeploy is enabled. |
| `Description` | string | body |  | The description of the stage. |
| `LastDeploymentStatusMessage` | string | body |  | Describes the status of the last deployment of a stage. Supported only for stages with autoDeploy enabled. |
| `LastUpdatedDate` | timestamp | body |  | The timestamp when the stage was last updated. |
| `RouteSettings` | map<string, [RouteSettings](shapes-1.md#routesettings)> | body |  | Route settings for the stage, by routeKey. |
| `StageName` | string | body |  | The name of the stage. |
| `StageVariables` | map<string, string> | body |  | A map that defines the stage variables for a stage resource. Variable names can have alphanumeric and underscore characters, and the values must match [A-Za-z0-9-.\_~:/?#&=,]+. |
| `Tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetStages`

- Gets the Stages for an API.
- HTTP: `GET /v2/apis/{ApiId}/stages` (success 200)
- CLI: `aws apigatewayv2 get-stages`
- boto3: `get_stages` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetStagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetStagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[Stage](shapes-1.md#stage)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTags`

- Gets a collection of Tag resources.
- HTTP: `GET /v2/tags/{ResourceArn}` (success 200)
- CLI: `aws apigatewayv2 get-tags`
- boto3: `get_tags` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The resource ARN for the tag. |

Response (`GetTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetVpcLink`

- Gets a VPC link.
- HTTP: `GET /v2/vpclinks/{VpcLinkId}` (success 200)
- CLI: `aws apigatewayv2 get-vpc-link`
- boto3: `get_vpc_link` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetVpcLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VpcLinkId` | string | uri | yes |  | The ID of the VPC link. |

Response (`GetVpcLinkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreatedDate` | timestamp | body |  | The timestamp when the VPC link was created. |
| `Name` | string | body |  | The name of the VPC link. |
| `SecurityGroupIds` | list<string> | body |  | A list of security group IDs for the VPC link. |
| `SubnetIds` | list<string> | body |  | A list of subnet IDs to include in the VPC link. |
| `Tags` | map<string, string> | body |  | Tags for the VPC link. |
| `VpcLinkId` | string | body |  | The ID of the VPC link. |
| `VpcLinkStatus` | [VpcLinkStatus](shapes-1.md#vpclinkstatus) | body |  | The status of the VPC link. |
| `VpcLinkStatusMessage` | string | body |  | A message summarizing the cause of the status of the VPC link. |
| `VpcLinkVersion` | [VpcLinkVersion](shapes-1.md#vpclinkversion) | body |  | The version of the VPC link. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetVpcLinks`

- Gets a collection of VPC links.
- HTTP: `GET /v2/vpclinks` (success 200)
- CLI: `aws apigatewayv2 get-vpc-links`
- boto3: `get_vpc_links` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetVpcLinksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetVpcLinksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[VpcLink](shapes-1.md#vpclink)> | body |  | A collection of VPC links. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ImportApi`

- Imports an API.
- HTTP: `PUT /v2/apis` (success 201)
- CLI: `aws apigatewayv2 import-api`
- boto3: `import_api` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`, `apigateway:PUT`, `iam:PassRole`

Request (`ImportApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Basepath` | string | query `basepath` | no |  | Specifies how to interpret the base path of the API during import. Valid values are ignore, prepend, and split. The default value is ignore. To learn more, see [Set the OpenAPI basePath Property](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-import-api-basePath.html). Supported only for HTTP APIs. |
| `Body` | string | body | yes |  | The OpenAPI definition. Supported only for HTTP APIs. |
| `FailOnWarnings` | boolean | query `failOnWarnings` | no |  | Specifies whether to rollback the API creation when a warning is encountered. By default, API creation continues if a warning is encountered. |

Response (`ImportApiResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiEndpoint` | string | body |  | The URI of the API, of the form {api-id}.execute-api.{region}.amazonaws.com. The stage name is typically appended to this URI to form a complete path to a deployed API stage. |
| `ApiGatewayManaged` | boolean | body |  | Specifies whether an API is managed by API Gateway. You can't update or delete a managed API by using API Gateway. A managed API can be deleted only through the tooling or service that created it. |
| `ApiId` | string | body |  | The API ID. |
| `ApiKeySelectionExpression` | string | body |  | An API key selection expression. Supported only for WebSocket APIs. See [API Key Selection Expressions](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-selection-expressions.html#apigateway-websocket-api-apikey-selection-expressions). |
| `CorsConfiguration` | [Cors](shapes-1.md#cors) | body |  | A CORS configuration. Supported only for HTTP APIs. |
| `CreatedDate` | timestamp | body |  | The timestamp when the API was created. |
| `Description` | string | body |  | The description of the API. |
| `DisableSchemaValidation` | boolean | body |  | Avoid validating models when creating a deployment. Supported only for WebSocket APIs. |
| `DisableExecuteApiEndpoint` | boolean | body |  | Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that clients use a custom domain name to invoke your API, disable the default endpoint. |
| `ImportInfo` | list<string> | body |  | The validation information during API import. This may include particular properties of your OpenAPI definition which are ignored during import. Supported only for HTTP APIs. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body |  | The IP address types that can invoke the API. |
| `Name` | string | body |  | The name of the API. |
| `ProtocolType` | [ProtocolType](shapes-1.md#protocoltype) | body |  | The API protocol. |
| `RouteSelectionExpression` | string | body |  | The route selection expression for the API. For HTTP APIs, the routeSelectionExpression must be ${request.method} ${request.path}. If not provided, this will be the default for HTTP APIs. This property is required for WebSocket APIs. |
| `Tags` | map<string, string> | body |  | A collection of tags associated with the API. |
| `Version` | string | body |  | A version identifier for the API. |
| `Warnings` | list<string> | body |  | The warning messages reported when failonwarnings is turned on during API import. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListPortalProducts`

- Lists portal products.
- HTTP: `GET /v2/portalproducts` (success 200)
- CLI: `aws apigatewayv2 list-portal-products`
- boto3: `list_portal_products` (client `apigatewayv2`)
- IAM actions: `apigateway:ListPortalProducts`

Request (`ListPortalProductsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |
| `ResourceOwner` | string | query `resourceOwner` | no |  | The resource owner of the portal product. |

Response (`ListPortalProductsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[PortalProductSummary](shapes-1.md#portalproductsummary)> | body |  | The elements from this collection. |
| `NextToken` | string | body | length 1..2048 | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListPortals`

- Lists portals.
- HTTP: `GET /v2/portals` (success 200)
- CLI: `aws apigatewayv2 list-portals`
- boto3: `list_portals` (client `apigatewayv2`)
- IAM actions: `apigateway:ListPortals`

Request (`ListPortalsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`ListPortalsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[PortalSummary](shapes-1.md#portalsummary)> | body |  | The elements from this collection. |
| `NextToken` | string | body | length 1..2048 | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListProductPages`

- Lists the product pages for a portal product.
- HTTP: `GET /v2/portalproducts/{PortalProductId}/productpages` (success 200)
- CLI: `aws apigatewayv2 list-product-pages`
- boto3: `list_product_pages` (client `apigatewayv2`)
- IAM actions: `apigateway:ListProductPages`

Request (`ListProductPagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |
| `ResourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no |  | The account ID of the resource owner of the portal product. |

Response (`ListProductPagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ProductPageSummaryNoBody](shapes-1.md#productpagesummarynobody)> | body |  | The elements from this collection. |
| `NextToken` | string | body | length 1..2048 | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListProductRestEndpointPages`

- Lists the product REST endpoint pages of a portal product.
- HTTP: `GET /v2/portalproducts/{PortalProductId}/productrestendpointpages` (success 200)
- CLI: `aws apigatewayv2 list-product-rest-endpoint-pages`
- boto3: `list_product_rest_endpoint_pages` (client `apigatewayv2`)
- IAM actions: `apigateway:ListProductRestEndpointPages`

Request (`ListProductRestEndpointPagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |
| `ResourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no |  | The account ID of the resource owner of the portal product. |

Response (`ListProductRestEndpointPagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ProductRestEndpointPageSummaryNoBody](shapes-1.md#productrestendpointpagesummarynobody)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListRoutingRules`

- Lists routing rules.
- HTTP: `GET /v2/domainnames/{DomainName}/routingrules` (success 200)
- CLI: `aws apigatewayv2 list-routing-rules`
- boto3: `list_routing_rules` (client `apigatewayv2`)
- IAM actions: `apigateway:ListRoutingRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RoutingRules`, pageSize `MaxResults`

Request (`ListRoutingRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes |  | The domain name. |
| `DomainNameId` | string | query `domainNameId` | no |  | The domain name ID. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`ListRoutingRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  |  |
| `RoutingRules` | list<[RoutingRule](shapes-1.md#routingrule)> | body |  | The routing rules. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PreviewPortal`

- Creates a portal preview.
- HTTP: `POST /v2/portals/{PortalId}/preview` (success 202)
- CLI: `aws apigatewayv2 preview-portal`
- boto3: `preview_portal` (client `apigatewayv2`)
- IAM actions: `apigateway:GetPortalProduct`, `apigateway:PreviewPortal`

Request (`PreviewPortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalId` | string | uri | yes |  | The portal identifier. |

Response (`PreviewPortalResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PublishPortal`

- Publishes a portal.
- HTTP: `POST /v2/portals/{PortalId}/publish` (success 202)
- CLI: `aws apigatewayv2 publish-portal`
- boto3: `publish_portal` (client `apigatewayv2`)
- IAM actions: `apigateway:GetPortalProduct`, `apigateway:PublishPortal`

Request (`PublishPortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..1024 | The description of the portal. When the portal is published, this description becomes the last published description. |
| `PortalId` | string | uri | yes |  | The portal identifier. |

Response (`PublishPortalResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutPortalProductSharingPolicy`

- Updates the sharing policy for a portal product.
- HTTP: `PUT /v2/portalproducts/{PortalProductId}/sharingpolicy` (success 200)
- CLI: `aws apigatewayv2 put-portal-product-sharing-policy`
- boto3: `put_portal_product_sharing_policy` (client `apigatewayv2`)
- IAM actions: `apigateway:PutPortalProductSharingPolicy`

Request (`PutPortalProductSharingPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyDocument` | string | body | yes | length 1..307200 | The product sharing policy. |
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |

Response (`PutPortalProductSharingPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutRoutingRule`

- Updates a routing rule.
- HTTP: `PUT /v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}` (success 200)
- CLI: `aws apigatewayv2 put-routing-rule`
- boto3: `put_routing_rule` (client `apigatewayv2`)
- IAM actions: `apigateway:UpdateRoutingRule`
- Idempotent

Request (`PutRoutingRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Actions` | list<[RoutingRuleAction](shapes-1.md#routingruleaction)> | body | yes |  | The routing rule action. |
| `Conditions` | list<[RoutingRuleCondition](shapes-1.md#routingrulecondition)> | body | yes |  | The routing rule condition. |
| `DomainName` | string | uri | yes |  | The domain name. |
| `DomainNameId` | string | query `domainNameId` | no |  | The domain name ID. |
| `Priority` | integer | body | yes | range 1..1000000 | The routing rule priority. |
| `RoutingRuleId` | string | uri | yes |  | The routing rule ID. |

Response (`PutRoutingRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Actions` | list<[RoutingRuleAction](shapes-1.md#routingruleaction)> | body |  | The routing rule action. |
| `Conditions` | list<[RoutingRuleCondition](shapes-1.md#routingrulecondition)> | body |  | The conditions of the routing rule. |
| `Priority` | integer | body | range 1..1000000 | The routing rule priority. |
| `RoutingRuleArn` | string | body |  | The routing rule ARN. |
| `RoutingRuleId` | string | body |  | The routing rule ID. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ReimportApi`

- Puts an Api resource.
- HTTP: `PUT /v2/apis/{ApiId}` (success 201)
- CLI: `aws apigatewayv2 reimport-api`
- boto3: `reimport_api` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`, `apigateway:POST`, `apigateway:PUT`, `iam:PassRole`

Request (`ReimportApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `Basepath` | string | query `basepath` | no |  | Specifies how to interpret the base path of the API during import. Valid values are ignore, prepend, and split. The default value is ignore. To learn more, see [Set the OpenAPI basePath Property](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-import-api-basePath.html). Supported only for HTTP APIs. |
| `Body` | string | body | yes |  | The OpenAPI definition. Supported only for HTTP APIs. |
| `FailOnWarnings` | boolean | query `failOnWarnings` | no |  | Specifies whether to rollback the API creation when a warning is encountered. By default, API creation continues if a warning is encountered. |

Response (`ReimportApiResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiEndpoint` | string | body |  | The URI of the API, of the form {api-id}.execute-api.{region}.amazonaws.com. The stage name is typically appended to this URI to form a complete path to a deployed API stage. |
| `ApiGatewayManaged` | boolean | body |  | Specifies whether an API is managed by API Gateway. You can't update or delete a managed API by using API Gateway. A managed API can be deleted only through the tooling or service that created it. |
| `ApiId` | string | body |  | The API ID. |
| `ApiKeySelectionExpression` | string | body |  | An API key selection expression. Supported only for WebSocket APIs. See [API Key Selection Expressions](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-selection-expressions.html#apigateway-websocket-api-apikey-selection-expressions). |
| `CorsConfiguration` | [Cors](shapes-1.md#cors) | body |  | A CORS configuration. Supported only for HTTP APIs. |
| `CreatedDate` | timestamp | body |  | The timestamp when the API was created. |
| `Description` | string | body |  | The description of the API. |
| `DisableSchemaValidation` | boolean | body |  | Avoid validating models when creating a deployment. Supported only for WebSocket APIs. |
| `DisableExecuteApiEndpoint` | boolean | body |  | Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that clients use a custom domain name to invoke your API, disable the default endpoint. |
| `ImportInfo` | list<string> | body |  | The validation information during API import. This may include particular properties of your OpenAPI definition which are ignored during import. Supported only for HTTP APIs. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body |  | The IP address types that can invoke the API. |
| `Name` | string | body |  | The name of the API. |
| `ProtocolType` | [ProtocolType](shapes-1.md#protocoltype) | body |  | The API protocol. |
| `RouteSelectionExpression` | string | body |  | The route selection expression for the API. For HTTP APIs, the routeSelectionExpression must be ${request.method} ${request.path}. If not provided, this will be the default for HTTP APIs. This property is required for WebSocket APIs. |
| `Tags` | map<string, string> | body |  | A collection of tags associated with the API. |
| `Version` | string | body |  | A version identifier for the API. |
| `Warnings` | list<string> | body |  | The warning messages reported when failonwarnings is turned on during API import. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ResetAuthorizersCache`

- Resets all authorizer cache entries on a stage. Supported only for HTTP APIs.
- HTTP: `DELETE /v2/apis/{ApiId}/stages/{StageName}/cache/authorizers` (success 204)
- CLI: `aws apigatewayv2 reset-authorizers-cache`
- boto3: `reset_authorizers_cache` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`ResetAuthorizersCacheRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `StageName` | string | uri | yes |  | The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores, or be $default. Maximum length is 128 characters. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `TagResource`

- Creates a new Tag resource to represent a tag.
- HTTP: `POST /v2/tags/{ResourceArn}` (success 201)
- CLI: `aws apigatewayv2 tag-resource`
- boto3: `tag_resource` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`, `apigateway:POST`, `apigateway:PUT`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The resource ARN for the tag. |
| `Tags` | map<string, string> | body | no |  | The collection of tags. Each tag element is associated with a given resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UntagResource`

- Deletes a Tag.
- HTTP: `DELETE /v2/tags/{ResourceArn}` (success 204)
- CLI: `aws apigatewayv2 untag-resource`
- boto3: `untag_resource` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`, `apigateway:PATCH`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The resource ARN for the tag. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | The Tag keys to delete |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateApi`

- Updates an Api resource.
- HTTP: `PATCH /v2/apis/{ApiId}` (success 200)
- CLI: `aws apigatewayv2 update-api`
- boto3: `update_api` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`, `iam:PassRole`

Request (`UpdateApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ApiKeySelectionExpression` | string | body | no |  | An API key selection expression. Supported only for WebSocket APIs. See [API Key Selection Expressions](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-selection-expressions.html#apigateway-websocket-api-apikey-selection-expressions). |
| `CorsConfiguration` | [Cors](shapes-1.md#cors) | body | no |  | A CORS configuration. Supported only for HTTP APIs. |
| `CredentialsArn` | string | body | no |  | This property is part of quick create. It specifies the credentials required for the integration, if any. For a Lambda integration, three options are available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify arn:aws:iam::\*:user/\*. To use resource-based permissions on supported AWS services, don't specify this parameter. Currently, this property is not used for HTTP integrations. If provided, this value replaces the credentials associated with the quick create integration. Supported only for HTTP APIs. |
| `Description` | string | body | no |  | The description of the API. |
| `DisableSchemaValidation` | boolean | body | no |  | Avoid validating models when creating a deployment. Supported only for WebSocket APIs. |
| `DisableExecuteApiEndpoint` | boolean | body | no |  | Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that clients use a custom domain name to invoke your API, disable the default endpoint. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | no |  | The IP address types that can invoke your API or domain name. |
| `Name` | string | body | no |  | The name of the API. |
| `RouteKey` | string | body | no |  | This property is part of quick create. If not specified, the route created using quick create is kept. Otherwise, this value replaces the route key of the quick create route. Additional routes may still be added after the API is updated. Supported only for HTTP APIs. |
| `RouteSelectionExpression` | string | body | no |  | The route selection expression for the API. For HTTP APIs, the routeSelectionExpression must be ${request.method} ${request.path}. If not provided, this will be the default for HTTP APIs. This property is required for WebSocket APIs. |
| `Target` | string | body | no |  | This property is part of quick create. For HTTP integrations, specify a fully qualified URL. For Lambda integrations, specify a function ARN. The type of the integration will be HTTP_PROXY or AWS_PROXY, respectively. The value provided updates the integration URI and integration type. You can update a quick-created target, but you can't remove it from an API. Supported only for HTTP APIs. |
| `Version` | string | body | no |  | A version identifier for the API. |

Response (`UpdateApiResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiEndpoint` | string | body |  | The URI of the API, of the form {api-id}.execute-api.{region}.amazonaws.com. The stage name is typically appended to this URI to form a complete path to a deployed API stage. |
| `ApiGatewayManaged` | boolean | body |  | Specifies whether an API is managed by API Gateway. You can't update or delete a managed API by using API Gateway. A managed API can be deleted only through the tooling or service that created it. |
| `ApiId` | string | body |  | The API ID. |
| `ApiKeySelectionExpression` | string | body |  | An API key selection expression. Supported only for WebSocket APIs. See [API Key Selection Expressions](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-selection-expressions.html#apigateway-websocket-api-apikey-selection-expressions). |
| `CorsConfiguration` | [Cors](shapes-1.md#cors) | body |  | A CORS configuration. Supported only for HTTP APIs. |
| `CreatedDate` | timestamp | body |  | The timestamp when the API was created. |
| `Description` | string | body |  | The description of the API. |
| `DisableSchemaValidation` | boolean | body |  | Avoid validating models when creating a deployment. Supported only for WebSocket APIs. |
| `DisableExecuteApiEndpoint` | boolean | body |  | Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that clients use a custom domain name to invoke your API, disable the default endpoint. |
| `ImportInfo` | list<string> | body |  | The validation information during API import. This may include particular properties of your OpenAPI definition which are ignored during import. Supported only for HTTP APIs. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body |  | The IP address types that can invoke the API. |
| `Name` | string | body |  | The name of the API. |
| `ProtocolType` | [ProtocolType](shapes-1.md#protocoltype) | body |  | The API protocol. |
| `RouteSelectionExpression` | string | body |  | The route selection expression for the API. For HTTP APIs, the routeSelectionExpression must be ${request.method} ${request.path}. If not provided, this will be the default for HTTP APIs. This property is required for WebSocket APIs. |
| `Tags` | map<string, string> | body |  | A collection of tags associated with the API. |
| `Version` | string | body |  | A version identifier for the API. |
| `Warnings` | list<string> | body |  | The warning messages reported when failonwarnings is turned on during API import. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateApiMapping`

- The API mapping.
- HTTP: `PATCH /v2/domainnames/{DomainName}/apimappings/{ApiMappingId}` (success 200)
- CLI: `aws apigatewayv2 update-api-mapping`
- boto3: `update_api_mapping` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateApiMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | body | yes |  | The API identifier. |
| `ApiMappingId` | string | uri | yes |  | The API mapping identifier. |
| `ApiMappingKey` | string | body | no |  | The API mapping key. |
| `DomainName` | string | uri | yes |  | The domain name. |
| `Stage` | string | body | no |  | The API stage. |

Response (`UpdateApiMappingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiId` | string | body |  | The API identifier. |
| `ApiMappingId` | string | body |  | The API mapping identifier. |
| `ApiMappingKey` | string | body |  | The API mapping key. |
| `Stage` | string | body |  | The API stage. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateAuthorizer`

- Updates an Authorizer.
- HTTP: `PATCH /v2/apis/{ApiId}/authorizers/{AuthorizerId}` (success 200)
- CLI: `aws apigatewayv2 update-authorizer`
- boto3: `update_authorizer` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`, `iam:PassRole`

Request (`UpdateAuthorizerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `AuthorizerCredentialsArn` | string | body | no |  | Specifies the required credentials as an IAM role for API Gateway to invoke the authorizer. To specify an IAM role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To use resource-based permissions on the Lambda function, don't specify this parameter. |
| `AuthorizerId` | string | uri | yes |  | The authorizer identifier. |
| `AuthorizerPayloadFormatVersion` | string | body | no |  | Specifies the format of the payload sent to an HTTP API Lambda authorizer. Required for HTTP API Lambda authorizers. Supported values are 1.0 and 2.0. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html). |
| `AuthorizerResultTtlInSeconds` | integer | body | no | range 0..3600 | The time to live (TTL) for cached authorizer results, in seconds. If it equals 0, authorization caching is disabled. If it is greater than 0, API Gateway caches authorizer responses. The maximum value is 3600, or 1 hour. Supported only for HTTP API Lambda authorizers. |
| `AuthorizerType` | [AuthorizerType](shapes-1.md#authorizertype) | body | no |  | The authorizer type. Specify REQUEST for a Lambda function using incoming request parameters. Specify JWT to use JSON Web Tokens (supported only for HTTP APIs). |
| `AuthorizerUri` | string | body | no |  | The authorizer's Uniform Resource Identifier (URI). For REQUEST authorizers, this must be a well-formed Lambda function URI, for example, arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:{account_id}:function:{lambda_function_name}/invocations. In general, the URI has this form: arn:aws:apigateway:{region}:lambda:path/{service_api} , where {region} is the same as the region hosting the Lambda function, path indicates that the remaining substring in the URI should be treated as the path to the resource, including the initial /. For Lambda functions, this is usually of the form /2015-03-31/functions/[FunctionARN]/invocations. Supported only for REQUEST authorizers. |
| `EnableSimpleResponses` | boolean | body | no |  | Specifies whether a Lambda authorizer returns a response in a simple format. By default, a Lambda authorizer must return an IAM policy. If enabled, the Lambda authorizer can return a boolean value instead of an IAM policy. Supported only for HTTP APIs. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html) |
| `IdentitySource` | list<string> | body | no |  | The identity source for which authorization is requested.<br>For a REQUEST authorizer, this is optional. The value is a set of one or more mapping expressions of the specified request parameters. The identity source can be headers, query string parameters, stage variables, and context parameters. For example, if an Auth header and a Name query string parameter are defined as identity sources, this value is route.request.header.Auth, route.request.querystring.Name for WebSocket APIs. For HTTP APIs, use selection expressions prefixed with $, for example, $request.header.Auth, $request.querystring.Name. These parameters are used to perform runtime validation for Lambda-based authorizers by verifying all of the identity-related request parameters are present in the request, not null, and non-empty. Only when this is true does the authorizer invoke the authorizer Lambda function. Otherwise, it returns a 401 Unauthorized response without calling the Lambda function. For HTTP APIs, identity sources are also used as the cache key when caching is enabled. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html).<br>For JWT, a single entry that specifies where to extract the JSON Web Token (JWT) from inbound requests. Currently only header-based and query parameter-based selections are supported, for example $request.header.Authorization. |
| `IdentityValidationExpression` | string | body | no |  | This parameter is not used. |
| `JwtConfiguration` | [JWTConfiguration](shapes-1.md#jwtconfiguration) | body | no |  | Represents the configuration of a JWT authorizer. Required for the JWT authorizer type. Supported only for HTTP APIs. |
| `Name` | string | body | no |  | The name of the authorizer. |

Response (`UpdateAuthorizerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AuthorizerCredentialsArn` | string | body |  | Specifies the required credentials as an IAM role for API Gateway to invoke the authorizer. To specify an IAM role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To use resource-based permissions on the Lambda function, don't specify this parameter. Supported only for REQUEST authorizers. |
| `AuthorizerId` | string | body |  | The authorizer identifier. |
| `AuthorizerPayloadFormatVersion` | string | body |  | Specifies the format of the payload sent to an HTTP API Lambda authorizer. Required for HTTP API Lambda authorizers. Supported values are 1.0 and 2.0. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html). |
| `AuthorizerResultTtlInSeconds` | integer | body | range 0..3600 | The time to live (TTL) for cached authorizer results, in seconds. If it equals 0, authorization caching is disabled. If it is greater than 0, API Gateway caches authorizer responses. The maximum value is 3600, or 1 hour. Supported only for HTTP API Lambda authorizers. |
| `AuthorizerType` | [AuthorizerType](shapes-1.md#authorizertype) | body |  | The authorizer type. Specify REQUEST for a Lambda function using incoming request parameters. Specify JWT to use JSON Web Tokens (supported only for HTTP APIs). |
| `AuthorizerUri` | string | body |  | The authorizer's Uniform Resource Identifier (URI). For REQUEST authorizers, this must be a well-formed Lambda function URI, for example, arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:{account_id}:function:{lambda_function_name}/invocations. In general, the URI has this form: arn:aws:apigateway:{region}:lambda:path/{service_api} , where {region} is the same as the region hosting the Lambda function, path indicates that the remaining substring in the URI should be treated as the path to the resource, including the initial /. For Lambda functions, this is usually of the form /2015-03-31/functions/[FunctionARN]/invocations. Supported only for REQUEST authorizers. |
| `EnableSimpleResponses` | boolean | body |  | Specifies whether a Lambda authorizer returns a response in a simple format. If enabled, the Lambda authorizer can return a boolean value instead of an IAM policy. Supported only for HTTP APIs. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html) |
| `IdentitySource` | list<string> | body |  | The identity source for which authorization is requested.<br>For a REQUEST authorizer, this is optional. The value is a set of one or more mapping expressions of the specified request parameters. The identity source can be headers, query string parameters, stage variables, and context parameters. For example, if an Auth header and a Name query string parameter are defined as identity sources, this value is route.request.header.Auth, route.request.querystring.Name for WebSocket APIs. For HTTP APIs, use selection expressions prefixed with $, for example, $request.header.Auth, $request.querystring.Name. These parameters are used to perform runtime validation for Lambda-based authorizers by verifying all of the identity-related request parameters are present in the request, not null, and non-empty. Only when this is true does the authorizer invoke the authorizer Lambda function. Otherwise, it returns a 401 Unauthorized response without calling the Lambda function. For HTTP APIs, identity sources are also used as the cache key when caching is enabled. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html).<br>For JWT, a single entry that specifies where to extract the JSON Web Token (JWT) from inbound requests. Currently only header-based and query parameter-based selections are supported, for example $request.header.Authorization. |
| `IdentityValidationExpression` | string | body |  | The validation expression does not apply to the REQUEST authorizer. |
| `JwtConfiguration` | [JWTConfiguration](shapes-1.md#jwtconfiguration) | body |  | Represents the configuration of a JWT authorizer. Required for the JWT authorizer type. Supported only for HTTP APIs. |
| `Name` | string | body |  | The name of the authorizer. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateDeployment`

- Updates a Deployment.
- HTTP: `PATCH /v2/apis/{ApiId}/deployments/{DeploymentId}` (success 200)
- CLI: `aws apigatewayv2 update-deployment`
- boto3: `update_deployment` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `DeploymentId` | string | uri | yes |  | The deployment ID. |
| `Description` | string | body | no |  | The description for the deployment resource. |

Response (`UpdateDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AutoDeployed` | boolean | body |  | Specifies whether a deployment was automatically released. |
| `CreatedDate` | timestamp | body |  | The date and time when the Deployment resource was created. |
| `DeploymentId` | string | body |  | The identifier for the deployment. |
| `DeploymentStatus` | [DeploymentStatus](shapes-1.md#deploymentstatus) | body |  | The status of the deployment: PENDING, FAILED, or SUCCEEDED. |
| `DeploymentStatusMessage` | string | body |  | May contain additional feedback on the status of an API deployment. |
| `Description` | string | body |  | The description for the deployment. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateDomainName`

- Updates a domain name.
- HTTP: `PATCH /v2/domainnames/{DomainName}` (success 200)
- CLI: `aws apigatewayv2 update-domain-name`
- boto3: `update_domain_name` (client `apigatewayv2`)
- IAM actions: `apigateway:AddCertificateToDomain`, `apigateway:PATCH`, `apigateway:RemoveCertificateFromDomain`, `apigateway:UpdateDomainNameManagementPolicy`, `apigateway:UpdateDomainNamePolicy`

Request (`UpdateDomainNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes |  | The domain name. |
| `DomainNameConfigurations` | list<[DomainNameConfiguration](shapes-1.md#domainnameconfiguration)> | body | no |  | The domain name configurations. |
| `MutualTlsAuthentication` | [MutualTlsAuthenticationInput](shapes-1.md#mutualtlsauthenticationinput) | body | no |  | The mutual TLS authentication configuration for a custom domain name. |
| `RoutingMode` | [RoutingMode](shapes-1.md#routingmode) | body | no |  | The routing mode. |

Response (`UpdateDomainNameResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiMappingSelectionExpression` | string | body |  | The API mapping selection expression. |
| `DomainName` | string | body |  | The name of the DomainName resource. |
| `DomainNameArn` | string | body |  | The ARN of the DomainName resource. |
| `DomainNameConfigurations` | list<[DomainNameConfiguration](shapes-1.md#domainnameconfiguration)> | body |  | The domain name configurations. |
| `MutualTlsAuthentication` | [MutualTlsAuthentication](shapes-1.md#mutualtlsauthentication) | body |  | The mutual TLS authentication configuration for a custom domain name. |
| `RoutingMode` | [RoutingMode](shapes-1.md#routingmode) | body |  | The routing mode. |
| `Tags` | map<string, string> | body |  | The collection of tags associated with a domain name. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateIntegration`

- Updates an Integration.
- HTTP: `PATCH /v2/apis/{ApiId}/integrations/{IntegrationId}` (success 200)
- CLI: `aws apigatewayv2 update-integration`
- boto3: `update_integration` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`, `iam:PassRole`

Request (`UpdateIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ConnectionId` | string | body | no |  | The ID of the VPC link for a private integration. Supported only for HTTP APIs. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | body | no |  | The type of the network connection to the integration endpoint. Specify INTERNET for connections through the public routable internet or VPC_LINK for private connections between API Gateway and resources in a VPC. The default value is INTERNET. |
| `ContentHandlingStrategy` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body | no |  | Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:<br>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.<br>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.<br>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification. |
| `CredentialsArn` | string | body | no |  | Specifies the credentials required for the integration, if any. For AWS integrations, three options are available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify the string arn:aws:iam::\*:user/\*. To use resource-based permissions on supported AWS services, specify null. |
| `Description` | string | body | no |  | The description of the integration |
| `IntegrationId` | string | uri | yes |  | The integration ID. |
| `IntegrationMethod` | string | body | no |  | Specifies the integration's HTTP method type. |
| `IntegrationSubtype` | string | body | no |  | Supported only for HTTP API AWS_PROXY integrations. Specifies the AWS service action to invoke. To learn more, see [Integration subtype reference](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-aws-services-reference.html). |
| `IntegrationType` | [IntegrationType](shapes-1.md#integrationtype) | body | no |  | The integration type of an integration. One of the following:<br>AWS: for integrating the route or method request with an AWS service action, including the Lambda function-invoking action. With the Lambda function-invoking action, this is referred to as the Lambda custom integration. With any other AWS service action, this is known as AWS integration. Supported only for WebSocket APIs.<br>AWS_PROXY: for integrating the route or method request with a Lambda function or other AWS service action. This integration is also referred to as a Lambda proxy integration.<br>HTTP: for integrating the route or method request with an HTTP endpoint. This integration is also referred to as the HTTP custom integration. Supported only for WebSocket APIs.<br>HTTP_PROXY: for integrating the route or method request with an HTTP endpoint, with the client request passed through as-is. This is also referred to as HTTP proxy integration. For HTTP API private integrations, use an HTTP_PROXY integration.<br>MOCK: for integrating the route or method request with API Gateway as a "loopback" endpoint without invoking any backend. Supported only for WebSocket APIs. |
| `IntegrationUri` | string | body | no |  | For a Lambda integration, specify the URI of a Lambda function.<br>For an HTTP integration, specify a fully-qualified URL.<br>For an HTTP API private integration, specify the ARN of an Application Load Balancer listener, Network Load Balancer listener, or AWS Cloud Map service. If you specify the ARN of an AWS Cloud Map service, API Gateway uses DiscoverInstances to identify resources. You can use query parameters to target specific resources. To learn more, see [DiscoverInstances](https://docs.aws.amazon.com/cloud-map/latest/api/API_DiscoverInstances.html). For private integrations, all resources must be owned by the same AWS account. |
| `PassthroughBehavior` | [PassthroughBehavior](shapes-1.md#passthroughbehavior) | body | no |  | Specifies the pass-through behavior for incoming requests based on the Content-Type header in the request, and the available mapping templates specified as the requestTemplates property on the Integration resource. There are three valid values: WHEN_NO_MATCH, WHEN_NO_TEMPLATES, and NEVER. Supported only for WebSocket APIs.<br>WHEN_NO_MATCH passes the request body for unmapped content types through to the integration backend without transformation.<br>NEVER rejects unmapped content types with an HTTP 415 Unsupported Media Type response.<br>WHEN_NO_TEMPLATES allows pass-through when the integration has no content types mapped to templates. However, if there is at least one content type defined, unmapped content types will be rejected with the same HTTP 415 Unsupported Media Type response. |
| `PayloadFormatVersion` | string | body | no |  | Specifies the format of the payload sent to an integration. Required for HTTP APIs. Supported values for Lambda proxy integrations are 1.0 and 2.0. For all other integrations, 1.0 is the only supported value. To learn more, see [Working with AWS Lambda proxy integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-lambda.html). |
| `RequestParameters` | map<string, string> | body | no |  | For WebSocket APIs, a key-value map specifying request parameters that are passed from the method request to the backend. The key is an integration request parameter name and the associated value is a method request parameter value or static value that must be enclosed within single quotes and pre-encoded as required by the backend. The method request parameter value must match the pattern of method.request.{location}.{name} , where {location} is querystring, path, or header; and {name} must be a valid and unique method request parameter name.<br>For HTTP API integrations with a specified integrationSubtype, request parameters are a key-value map specifying parameters that are passed to AWS_PROXY integrations. You can provide static values, or map request data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Working with AWS service integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-aws-services.html).<br>For HTTP API integrations, without a specified integrationSubtype request parameters are a key-value map specifying how to transform HTTP requests before sending them to the backend. The key should follow the pattern \<action>:\<header\|querystring\|path>.\<location> where action can be append, overwrite or remove. For values, you can provide static values, or map request data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Transforming API requests and responses](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-parameter-mapping.html). |
| `RequestTemplates` | map<string, string> | body | no |  | Represents a map of Velocity templates that are applied on the request payload based on the value of the Content-Type header sent by the client. The content type value is the key in this map, and the template (as a String) is the value. Supported only for WebSocket APIs. |
| `ResponseParameters` | map<string, map<string, string>> | body | no |  | Supported only for HTTP APIs. You use response parameters to transform the HTTP response from a backend integration before returning the response to clients. Specify a key-value map from a selection key to response parameters. The selection key must be a valid HTTP status code within the range of 200-599. Response parameters are a key-value map. The key must match pattern \<action>:\<header>.\<location> or overwrite.statuscode. The action can be append, overwrite or remove. The value can be a static value, or map to response data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Transforming API requests and responses](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-parameter-mapping.html). |
| `TemplateSelectionExpression` | string | body | no |  | The template selection expression for the integration. |
| `TimeoutInMillis` | integer | body | no | range 50..30000 | Custom timeout between 50 and 29,000 milliseconds for WebSocket APIs and between 50 and 30,000 milliseconds for HTTP APIs. The default timeout is 29 seconds for WebSocket APIs and 30 seconds for HTTP APIs. |
| `TlsConfig` | [TlsConfigInput](shapes-1.md#tlsconfiginput) | body | no |  | The TLS configuration for a private integration. If you specify a TLS configuration, private integration traffic uses the HTTPS protocol. Supported only for HTTP APIs. |

Response (`UpdateIntegrationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiGatewayManaged` | boolean | body |  | Specifies whether an integration is managed by API Gateway. If you created an API using using quick create, the resulting integration is managed by API Gateway. You can update a managed integration, but you can't delete it. |
| `ConnectionId` | string | body |  | The ID of the VPC link for a private integration. Supported only for HTTP APIs. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | body |  | The type of the network connection to the integration endpoint. Specify INTERNET for connections through the public routable internet or VPC_LINK for private connections between API Gateway and resources in a VPC. The default value is INTERNET. |
| `ContentHandlingStrategy` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body |  | Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:<br>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.<br>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.<br>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification. |
| `CredentialsArn` | string | body |  | Specifies the credentials required for the integration, if any. For AWS integrations, three options are available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify the string arn:aws:iam::\*:user/\*. To use resource-based permissions on supported AWS services, specify null. |
| `Description` | string | body |  | Represents the description of an integration. |
| `IntegrationId` | string | body |  | Represents the identifier of an integration. |
| `IntegrationMethod` | string | body |  | Specifies the integration's HTTP method type. |
| `IntegrationResponseSelectionExpression` | string | body |  | The integration response selection expression for the integration. Supported only for WebSocket APIs. See [Integration Response Selection Expressions](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-selection-expressions.html#apigateway-websocket-api-integration-response-selection-expressions). |
| `IntegrationSubtype` | string | body |  | Supported only for HTTP API AWS_PROXY integrations. Specifies the AWS service action to invoke. To learn more, see [Integration subtype reference](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-aws-services-reference.html). |
| `IntegrationType` | [IntegrationType](shapes-1.md#integrationtype) | body |  | The integration type of an integration. One of the following:<br>AWS: for integrating the route or method request with an AWS service action, including the Lambda function-invoking action. With the Lambda function-invoking action, this is referred to as the Lambda custom integration. With any other AWS service action, this is known as AWS integration. Supported only for WebSocket APIs.<br>AWS_PROXY: for integrating the route or method request with a Lambda function or other AWS service action. This integration is also referred to as a Lambda proxy integration.<br>HTTP: for integrating the route or method request with an HTTP endpoint. This integration is also referred to as the HTTP custom integration. Supported only for WebSocket APIs.<br>HTTP_PROXY: for integrating the route or method request with an HTTP endpoint, with the client request passed through as-is. This is also referred to as HTTP proxy integration.<br>MOCK: for integrating the route or method request with API Gateway as a "loopback" endpoint without invoking any backend. Supported only for WebSocket APIs. |
| `IntegrationUri` | string | body |  | For a Lambda integration, specify the URI of a Lambda function.<br>For an HTTP integration, specify a fully-qualified URL.<br>For an HTTP API private integration, specify the ARN of an Application Load Balancer listener, Network Load Balancer listener, or AWS Cloud Map service. If you specify the ARN of an AWS Cloud Map service, API Gateway uses DiscoverInstances to identify resources. You can use query parameters to target specific resources. To learn more, see [DiscoverInstances](https://docs.aws.amazon.com/cloud-map/latest/api/API_DiscoverInstances.html). For private integrations, all resources must be owned by the same AWS account. |
| `PassthroughBehavior` | [PassthroughBehavior](shapes-1.md#passthroughbehavior) | body |  | Specifies the pass-through behavior for incoming requests based on the Content-Type header in the request, and the available mapping templates specified as the requestTemplates property on the Integration resource. There are three valid values: WHEN_NO_MATCH, WHEN_NO_TEMPLATES, and NEVER. Supported only for WebSocket APIs.<br>WHEN_NO_MATCH passes the request body for unmapped content types through to the integration backend without transformation.<br>NEVER rejects unmapped content types with an HTTP 415 Unsupported Media Type response.<br>WHEN_NO_TEMPLATES allows pass-through when the integration has no content types mapped to templates. However, if there is at least one content type defined, unmapped content types will be rejected with the same HTTP 415 Unsupported Media Type response. |
| `PayloadFormatVersion` | string | body |  | Specifies the format of the payload sent to an integration. Required for HTTP APIs. Supported values for Lambda proxy integrations are 1.0 and 2.0. For all other integrations, 1.0 is the only supported value. To learn more, see [Working with AWS Lambda proxy integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-lambda.html). |
| `RequestParameters` | map<string, string> | body |  | For WebSocket APIs, a key-value map specifying request parameters that are passed from the method request to the backend. The key is an integration request parameter name and the associated value is a method request parameter value or static value that must be enclosed within single quotes and pre-encoded as required by the backend. The method request parameter value must match the pattern of method.request.{location}.{name} , where {location} is querystring, path, or header; and {name} must be a valid and unique method request parameter name.<br>For HTTP API integrations with a specified integrationSubtype, request parameters are a key-value map specifying parameters that are passed to AWS_PROXY integrations. You can provide static values, or map request data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Working with AWS service integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-aws-services.html).<br>For HTTP API integrations, without a specified integrationSubtype request parameters are a key-value map specifying how to transform HTTP requests before sending them to backend integrations. The key should follow the pattern \<action>:\<header\|querystring\|path>.\<location>. The action can be append, overwrite or remove. For values, you can provide static values, or map request data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Transforming API requests and responses](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-parameter-mapping.html). |
| `RequestTemplates` | map<string, string> | body |  | Represents a map of Velocity templates that are applied on the request payload based on the value of the Content-Type header sent by the client. The content type value is the key in this map, and the template (as a String) is the value. Supported only for WebSocket APIs. |
| `ResponseParameters` | map<string, map<string, string>> | body |  | Supported only for HTTP APIs. You use response parameters to transform the HTTP response from a backend integration before returning the response to clients. Specify a key-value map from a selection key to response parameters. The selection key must be a valid HTTP status code within the range of 200-599. Response parameters are a key-value map. The key must match pattern \<action>:\<header>.\<location> or overwrite.statuscode. The action can be append, overwrite or remove. The value can be a static value, or map to response data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Transforming API requests and responses](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-parameter-mapping.html). |
| `TemplateSelectionExpression` | string | body |  | The template selection expression for the integration. Supported only for WebSocket APIs. |
| `TimeoutInMillis` | integer | body | range 50..30000 | Custom timeout between 50 and 29,000 milliseconds for WebSocket APIs and between 50 and 30,000 milliseconds for HTTP APIs. The default timeout is 29 seconds for WebSocket APIs and 30 seconds for HTTP APIs. |
| `TlsConfig` | [TlsConfig](shapes-1.md#tlsconfig) | body |  | The TLS configuration for a private integration. If you specify a TLS configuration, private integration traffic uses the HTTPS protocol. Supported only for HTTP APIs. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateIntegrationResponse`

- Updates an IntegrationResponses.
- HTTP: `PATCH /v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}` (success 200)
- CLI: `aws apigatewayv2 update-integration-response`
- boto3: `update_integration_response` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateIntegrationResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ContentHandlingStrategy` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body | no |  | Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:<br>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.<br>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.<br>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification. |
| `IntegrationId` | string | uri | yes |  | The integration ID. |
| `IntegrationResponseId` | string | uri | yes |  | The integration response ID. |
| `IntegrationResponseKey` | string | body | no |  | The integration response key. |
| `ResponseParameters` | map<string, string> | body | no |  | A key-value map specifying response parameters that are passed to the method response from the backend. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of method.response.header.{name} , where name is a valid and unique header name. The mapped non-static value must match the pattern of integration.response.header.{name} or integration.response.body.{JSON-expression} , where {name} is a valid and unique response header name and {JSON-expression} is a valid JSON expression without the $ prefix. |
| `ResponseTemplates` | map<string, string> | body | no |  | The collection of response templates for the integration response as a string-to-string map of key-value pairs. Response templates are represented as a key/value map, with a content-type as the key and a template as the value. |
| `TemplateSelectionExpression` | string | body | no |  | The template selection expression for the integration response. Supported only for WebSocket APIs. |

Response (`UpdateIntegrationResponseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContentHandlingStrategy` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body |  | Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:<br>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.<br>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.<br>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification. |
| `IntegrationResponseId` | string | body |  | The integration response ID. |
| `IntegrationResponseKey` | string | body |  | The integration response key. |
| `ResponseParameters` | map<string, string> | body |  | A key-value map specifying response parameters that are passed to the method response from the backend. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of method.response.header.{name}, where name is a valid and unique header name. The mapped non-static value must match the pattern of integration.response.header.{name} or integration.response.body.{JSON-expression}, where name is a valid and unique response header name and JSON-expression is a valid JSON expression without the $ prefix. |
| `ResponseTemplates` | map<string, string> | body |  | The collection of response templates for the integration response as a string-to-string map of key-value pairs. Response templates are represented as a key/value map, with a content-type as the key and a template as the value. |
| `TemplateSelectionExpression` | string | body |  | The template selection expressions for the integration response. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateModel`

- Updates a Model.
- HTTP: `PATCH /v2/apis/{ApiId}/models/{ModelId}` (success 200)
- CLI: `aws apigatewayv2 update-model`
- boto3: `update_model` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ContentType` | string | body | no |  | The content-type for the model, for example, "application/json". |
| `Description` | string | body | no |  | The description of the model. |
| `ModelId` | string | uri | yes |  | The model ID. |
| `Name` | string | body | no |  | The name of the model. |
| `Schema` | string | body | no |  | The schema for the model. For application/json models, this should be JSON schema draft 4 model. |

Response (`UpdateModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContentType` | string | body |  | The content-type for the model, for example, "application/json". |
| `Description` | string | body |  | The description of the model. |
| `ModelId` | string | body |  | The model identifier. |
| `Name` | string | body |  | The name of the model. Must be alphanumeric. |
| `Schema` | string | body |  | The schema for the model. For application/json models, this should be JSON schema draft 4 model. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdatePortal`

- Updates a portal.
- HTTP: `PATCH /v2/portals/{PortalId}` (success 200)
- CLI: `aws apigatewayv2 update-portal`
- boto3: `update_portal` (client `apigatewayv2`)
- IAM actions: `apigateway:GetPortalProduct`, `apigateway:UpdatePortal`

Request (`UpdatePortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Authorization` | [Authorization](shapes-1.md#authorization) | body | no |  | The authorization of the portal. |
| `EndpointConfiguration` | [EndpointConfigurationRequest](shapes-1.md#endpointconfigurationrequest) | body | no |  | Represents an endpoint configuration. |
| `IncludedPortalProductArns` | list<string> | body | no |  | The ARNs of the portal products included in the portal. |
| `LogoUri` | string | body | no | length 0..1092 | The logo URI. |
| `PortalContent` | [PortalContent](shapes-1.md#portalcontent) | body | no |  | Contains the content that is visible to portal consumers including the themes, display names, and description. |
| `PortalId` | string | uri | yes |  | The portal identifier. |
| `RumAppMonitorName` | string | body | no | length 0..255 | The CloudWatch RUM app monitor name. |

Response (`UpdatePortalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Authorization` | [Authorization](shapes-1.md#authorization) | body |  | The authorization for the portal. |
| `EndpointConfiguration` | [EndpointConfigurationResponse](shapes-1.md#endpointconfigurationresponse) | body |  | The endpoint configuration. |
| `IncludedPortalProductArns` | list<string> | body |  | The ARNs of the portal products included in the portal. |
| `LastModified` | timestamp | body |  | The timestamp when the portal was last modified. |
| `LastPublished` | timestamp | body |  | The timestamp when the portal was last published. |
| `LastPublishedDescription` | string | body | length 0..1024 | The description associated with the last time the portal was published. |
| `PortalArn` | string | body | length 20..2048 | The ARN of the portal. |
| `PortalContent` | [PortalContent](shapes-1.md#portalcontent) | body |  | Contains the content that is visible to portal consumers including the themes, display names, and description. |
| `PortalId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The portal identifier. |
| `Preview` | [Preview](shapes-1.md#preview) | body |  | Represents the preview endpoint and the any possible error messages during preview generation. |
| `PublishStatus` | [PublishStatus](shapes-1.md#publishstatus) | body |  | The publishStatus. |
| `RumAppMonitorName` | string | body | length 0..255 | The CloudWatch RUM app monitor name. |
| `StatusException` | [StatusException](shapes-1.md#statusexception) | body |  | The status exception information. |
| `Tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdatePortalProduct`

- Updates the portal product.
- HTTP: `PATCH /v2/portalproducts/{PortalProductId}` (success 200)
- CLI: `aws apigatewayv2 update-portal-product`
- boto3: `update_portal_product` (client `apigatewayv2`)
- IAM actions: `apigateway:UpdatePortalProduct`

Request (`UpdatePortalProductRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..1024 | The description. |
| `DisplayName` | string | body | no | length 1..255 | The displayName. |
| `DisplayOrder` | [DisplayOrder](shapes-1.md#displayorder) | body | no |  | The display order. |
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |

Response (`UpdatePortalProductResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body | length 0..1024 | The description of the portal product. |
| `DisplayName` | string | body | length 1..255 | The display name of a portal product. |
| `DisplayOrder` | [DisplayOrder](shapes-1.md#displayorder) | body |  | The display order that the portal products will appear in a portal. |
| `LastModified` | timestamp | body |  | The timestamp when the portal product was last modified. |
| `PortalProductArn` | string | body | length 20..2048 | The ARN of the portal product. |
| `PortalProductId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The portal product identifier. |
| `Tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateProductPage`

- Updates a product page of a portal product.
- HTTP: `PATCH /v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}` (success 200)
- CLI: `aws apigatewayv2 update-product-page`
- boto3: `update_product_page` (client `apigatewayv2`)
- IAM actions: `apigateway:UpdateProductPage`

Request (`UpdateProductPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DisplayContent` | [DisplayContent](shapes-1.md#displaycontent) | body | no |  | The content of the product page. |
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |
| `ProductPageId` | string | uri | yes |  | The portal product identifier. |

Response (`UpdateProductPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DisplayContent` | [DisplayContent](shapes-1.md#displaycontent) | body |  | The content of the product page. |
| `LastModified` | timestamp | body |  | The timestamp when the product page was last modified. |
| `ProductPageArn` | string | body | length 20..2048 | The ARN of the product page. |
| `ProductPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The product page identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateProductRestEndpointPage`

- Updates a product REST endpoint page.
- HTTP: `PATCH /v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}` (success 200)
- CLI: `aws apigatewayv2 update-product-rest-endpoint-page`
- boto3: `update_product_rest_endpoint_page` (client `apigatewayv2`)
- IAM actions: `apigateway:UpdateProductRestEndpointPage`

Request (`UpdateProductRestEndpointPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DisplayContent` | [EndpointDisplayContent](shapes-1.md#endpointdisplaycontent) | body | no |  | The display content. |
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |
| `ProductRestEndpointPageId` | string | uri | yes |  | The product REST endpoint identifier. |
| `TryItState` | [TryItState](shapes-1.md#tryitstate) | body | no |  | The try it state of a product REST endpoint page. |

Response (`UpdateProductRestEndpointPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DisplayContent` | [EndpointDisplayContentResponse](shapes-1.md#endpointdisplaycontentresponse) | body |  | The content of the product REST endpoint page. |
| `LastModified` | timestamp | body |  | The timestamp when the product REST endpoint page was last modified. |
| `ProductRestEndpointPageArn` | string | body | length 20..2048 | The ARN of the product REST endpoint page. |
| `ProductRestEndpointPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The product REST endpoint page identifier. |
| `RestEndpointIdentifier` | [RestEndpointIdentifier](shapes-1.md#restendpointidentifier) | body |  | The REST endpoint identifier. |
| `Status` | [Status](shapes-1.md#status) | body |  | The status. |
| `StatusException` | [StatusException](shapes-1.md#statusexception) | body |  | The status exception information. |
| `TryItState` | [TryItState](shapes-1.md#tryitstate) | body |  | The try it state of a product REST endpoint page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateRoute`

- Updates a Route.
- HTTP: `PATCH /v2/apis/{ApiId}/routes/{RouteId}` (success 200)
- CLI: `aws apigatewayv2 update-route`
- boto3: `update_route` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateRouteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ApiKeyRequired` | boolean | body | no |  | Specifies whether an API key is required for the route. Supported only for WebSocket APIs. |
| `AuthorizationScopes` | list<string> | body | no |  | The authorization scopes supported by this route. |
| `AuthorizationType` | [AuthorizationType](shapes-1.md#authorizationtype) | body | no |  | The authorization type for the route. For WebSocket APIs, valid values are NONE for open access, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda authorizer For HTTP APIs, valid values are NONE for open access, JWT for using JSON Web Tokens, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda authorizer. |
| `AuthorizerId` | string | body | no |  | The identifier of the Authorizer resource to be associated with this route. The authorizer identifier is generated by API Gateway when you created the authorizer. |
| `ModelSelectionExpression` | string | body | no |  | The model selection expression for the route. Supported only for WebSocket APIs. |
| `OperationName` | string | body | no |  | The operation name for the route. |
| `RequestModels` | map<string, string> | body | no |  | The request models for the route. Supported only for WebSocket APIs. |
| `RequestParameters` | map<string, [ParameterConstraints](shapes-1.md#parameterconstraints)> | body | no |  | The request parameters for the route. Supported only for WebSocket APIs. |
| `RouteId` | string | uri | yes |  | The route ID. |
| `RouteKey` | string | body | no |  | The route key for the route. |
| `RouteResponseSelectionExpression` | string | body | no |  | The route response selection expression for the route. Supported only for WebSocket APIs. |
| `Target` | string | body | no |  | The target for the route. |

Response (`UpdateRouteResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiGatewayManaged` | boolean | body |  | Specifies whether a route is managed by API Gateway. If you created an API using quick create, the $default route is managed by API Gateway. You can't modify the $default route key. |
| `ApiKeyRequired` | boolean | body |  | Specifies whether an API key is required for this route. Supported only for WebSocket APIs. |
| `AuthorizationScopes` | list<string> | body |  | A list of authorization scopes configured on a route. The scopes are used with a JWT authorizer to authorize the method invocation. The authorization works by matching the route scopes against the scopes parsed from the access token in the incoming request. The method invocation is authorized if any route scope matches a claimed scope in the access token. Otherwise, the invocation is not authorized. When the route scope is configured, the client must provide an access token instead of an identity token for authorization purposes. |
| `AuthorizationType` | [AuthorizationType](shapes-1.md#authorizationtype) | body |  | The authorization type for the route. For WebSocket APIs, valid values are NONE for open access, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda authorizer For HTTP APIs, valid values are NONE for open access, JWT for using JSON Web Tokens, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda authorizer. |
| `AuthorizerId` | string | body |  | The identifier of the Authorizer resource to be associated with this route. The authorizer identifier is generated by API Gateway when you created the authorizer. |
| `ModelSelectionExpression` | string | body |  | The model selection expression for the route. Supported only for WebSocket APIs. |
| `OperationName` | string | body |  | The operation name for the route. |
| `RequestModels` | map<string, string> | body |  | The request models for the route. Supported only for WebSocket APIs. |
| `RequestParameters` | map<string, [ParameterConstraints](shapes-1.md#parameterconstraints)> | body |  | The request parameters for the route. Supported only for WebSocket APIs. |
| `RouteId` | string | body |  | The route ID. |
| `RouteKey` | string | body |  | The route key for the route. |
| `RouteResponseSelectionExpression` | string | body |  | The route response selection expression for the route. Supported only for WebSocket APIs. |
| `Target` | string | body |  | The target for the route. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateRouteResponse`

- Updates a RouteResponse.
- HTTP: `PATCH /v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}` (success 200)
- CLI: `aws apigatewayv2 update-route-response`
- boto3: `update_route_response` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateRouteResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ModelSelectionExpression` | string | body | no |  | The model selection expression for the route response. Supported only for WebSocket APIs. |
| `ResponseModels` | map<string, string> | body | no |  | The response models for the route response. |
| `ResponseParameters` | map<string, [ParameterConstraints](shapes-1.md#parameterconstraints)> | body | no |  | The route response parameters. |
| `RouteId` | string | uri | yes |  | The route ID. |
| `RouteResponseId` | string | uri | yes |  | The route response ID. |
| `RouteResponseKey` | string | body | no |  | The route response key. |

Response (`UpdateRouteResponseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ModelSelectionExpression` | string | body |  | Represents the model selection expression of a route response. Supported only for WebSocket APIs. |
| `ResponseModels` | map<string, string> | body |  | Represents the response models of a route response. |
| `ResponseParameters` | map<string, [ParameterConstraints](shapes-1.md#parameterconstraints)> | body |  | Represents the response parameters of a route response. |
| `RouteResponseId` | string | body |  | Represents the identifier of a route response. |
| `RouteResponseKey` | string | body |  | Represents the route response key of a route response. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateStage`

- Updates a Stage.
- HTTP: `PATCH /v2/apis/{ApiId}/stages/{StageName}` (success 200)
- CLI: `aws apigatewayv2 update-stage`
- boto3: `update_stage` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateStageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccessLogSettings` | [AccessLogSettings](shapes-1.md#accesslogsettings) | body | no |  | Settings for logging access in this stage. |
| `ApiId` | string | uri | yes |  | The API identifier. |
| `AutoDeploy` | boolean | body | no |  | Specifies whether updates to an API automatically trigger a new deployment. The default value is false. |
| `ClientCertificateId` | string | body | no |  | The identifier of a client certificate for a Stage. |
| `DefaultRouteSettings` | [RouteSettings](shapes-1.md#routesettings) | body | no |  | The default route settings for the stage. |
| `DeploymentId` | string | body | no |  | The deployment identifier for the API stage. Can't be updated if autoDeploy is enabled. |
| `Description` | string | body | no |  | The description for the API stage. |
| `RouteSettings` | map<string, [RouteSettings](shapes-1.md#routesettings)> | body | no |  | Route settings for the stage. |
| `StageName` | string | uri | yes |  | The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores, or be $default. Maximum length is 128 characters. |
| `StageVariables` | map<string, string> | body | no |  | A map that defines the stage variables for a Stage. Variable names can have alphanumeric and underscore characters, and the values must match [A-Za-z0-9-.\_~:/?#&=,]+. |

Response (`UpdateStageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessLogSettings` | [AccessLogSettings](shapes-1.md#accesslogsettings) | body |  | Settings for logging access in this stage. |
| `ApiGatewayManaged` | boolean | body |  | Specifies whether a stage is managed by API Gateway. If you created an API using quick create, the $default stage is managed by API Gateway. You can't modify the $default stage. |
| `AutoDeploy` | boolean | body |  | Specifies whether updates to an API automatically trigger a new deployment. The default value is false. |
| `ClientCertificateId` | string | body |  | The identifier of a client certificate for a Stage. Supported only for WebSocket APIs. |
| `CreatedDate` | timestamp | body |  | The timestamp when the stage was created. |
| `DefaultRouteSettings` | [RouteSettings](shapes-1.md#routesettings) | body |  | Default route settings for the stage. |
| `DeploymentId` | string | body |  | The identifier of the Deployment that the Stage is associated with. Can't be updated if autoDeploy is enabled. |
| `Description` | string | body |  | The description of the stage. |
| `LastDeploymentStatusMessage` | string | body |  | Describes the status of the last deployment of a stage. Supported only for stages with autoDeploy enabled. |
| `LastUpdatedDate` | timestamp | body |  | The timestamp when the stage was last updated. |
| `RouteSettings` | map<string, [RouteSettings](shapes-1.md#routesettings)> | body |  | Route settings for the stage, by routeKey. |
| `StageName` | string | body |  | The name of the stage. |
| `StageVariables` | map<string, string> | body |  | A map that defines the stage variables for a stage resource. Variable names can have alphanumeric and underscore characters, and the values must match [A-Za-z0-9-.\_~:/?#&=,]+. |
| `Tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/apigatewayv2/2018-11-29/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/apigatewayv2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
