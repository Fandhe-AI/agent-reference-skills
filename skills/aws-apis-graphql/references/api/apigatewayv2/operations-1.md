---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json
---

# AmazonApiGatewayV2 operations (apigatewayv2) (part 1/3)

## Signature / Usage

Operations of `apigatewayv2` (sdkId `ApiGatewayV2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateApi`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v2/apis HTTP/1.1
```

## Options / Props

### `CreateApi`

- Creates an Api resource.
- HTTP: `POST /v2/apis` (success 201)
- CLI: `aws apigatewayv2 create-api`
- boto3: `create_api` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`, `iam:PassRole`

Request (`CreateApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiKeySelectionExpression` | string | body | no |  | An API key selection expression. Supported only for WebSocket APIs. See [API Key Selection Expressions](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-selection-expressions.html#apigateway-websocket-api-apikey-selection-expressions). |
| `CorsConfiguration` | [Cors](shapes-1.md#cors) | body | no |  | A CORS configuration. Supported only for HTTP APIs. See [Configuring CORS](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-cors.html) for more information. |
| `CredentialsArn` | string | body | no |  | This property is part of quick create. It specifies the credentials required for the integration, if any. For a Lambda integration, three options are available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify arn:aws:iam::\*:user/\*. To use resource-based permissions on supported AWS services, specify null. Currently, this property is not used for HTTP integrations. Supported only for HTTP APIs. |
| `Description` | string | body | no |  | The description of the API. |
| `DisableSchemaValidation` | boolean | body | no |  | Avoid validating models when creating a deployment. Supported only for WebSocket APIs. |
| `DisableExecuteApiEndpoint` | boolean | body | no |  | Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that clients use a custom domain name to invoke your API, disable the default endpoint. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | no |  | The IP address types that can invoke the API. |
| `Name` | string | body | yes |  | The name of the API. |
| `ProtocolType` | [ProtocolType](shapes-1.md#protocoltype) | body | yes |  | The API protocol. |
| `RouteKey` | string | body | no |  | This property is part of quick create. If you don't specify a routeKey, a default route of $default is created. The $default route acts as a catch-all for any request made to your API, for a particular stage. The $default route key can't be modified. You can add routes after creating the API, and you can update the route keys of additional routes. Supported only for HTTP APIs. |
| `RouteSelectionExpression` | string | body | no |  | The route selection expression for the API. For HTTP APIs, the routeSelectionExpression must be ${request.method} ${request.path}. If not provided, this will be the default for HTTP APIs. This property is required for WebSocket APIs. |
| `Tags` | map<string, string> | body | no |  | The collection of tags. Each tag element is associated with a given resource. |
| `Target` | string | body | no |  | This property is part of quick create. Quick create produces an API with an integration, a default catch-all route, and a default stage which is configured to automatically deploy changes. For HTTP integrations, specify a fully qualified URL. For Lambda integrations, specify a function ARN. The type of the integration will be HTTP_PROXY or AWS_PROXY, respectively. Supported only for HTTP APIs. |
| `Version` | string | body | no |  | A version identifier for the API. |

Response (`CreateApiResponse`):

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

### `CreateApiMapping`

- Creates an API mapping.
- HTTP: `POST /v2/domainnames/{DomainName}/apimappings` (success 201)
- CLI: `aws apigatewayv2 create-api-mapping`
- boto3: `create_api_mapping` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`

Request (`CreateApiMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | body | yes |  | The API identifier. |
| `ApiMappingKey` | string | body | no |  | The API mapping key. |
| `DomainName` | string | uri | yes |  | The domain name. |
| `Stage` | string | body | yes |  | The API stage. |

Response (`CreateApiMappingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiId` | string | body |  | The API identifier. |
| `ApiMappingId` | string | body |  | The API mapping identifier. |
| `ApiMappingKey` | string | body |  | The API mapping key. |
| `Stage` | string | body |  | The API stage. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateAuthorizer`

- Creates an Authorizer for an API.
- HTTP: `POST /v2/apis/{ApiId}/authorizers` (success 201)
- CLI: `aws apigatewayv2 create-authorizer`
- boto3: `create_authorizer` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`, `iam:PassRole`

Request (`CreateAuthorizerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `AuthorizerCredentialsArn` | string | body | no |  | Specifies the required credentials as an IAM role for API Gateway to invoke the authorizer. To specify an IAM role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To use resource-based permissions on the Lambda function, don't specify this parameter. Supported only for REQUEST authorizers. |
| `AuthorizerPayloadFormatVersion` | string | body | no |  | Specifies the format of the payload sent to an HTTP API Lambda authorizer. Required for HTTP API Lambda authorizers. Supported values are 1.0 and 2.0. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html). |
| `AuthorizerResultTtlInSeconds` | integer | body | no | range 0..3600 | The time to live (TTL) for cached authorizer results, in seconds. If it equals 0, authorization caching is disabled. If it is greater than 0, API Gateway caches authorizer responses. The maximum value is 3600, or 1 hour. Supported only for HTTP API Lambda authorizers. |
| `AuthorizerType` | [AuthorizerType](shapes-1.md#authorizertype) | body | yes |  | The authorizer type. Specify REQUEST for a Lambda function using incoming request parameters. Specify JWT to use JSON Web Tokens (supported only for HTTP APIs). |
| `AuthorizerUri` | string | body | no |  | The authorizer's Uniform Resource Identifier (URI). For REQUEST authorizers, this must be a well-formed Lambda function URI, for example, arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:{account_id}:function:{lambda_function_name}/invocations. In general, the URI has this form: arn:aws:apigateway:{region}:lambda:path/{service_api} , where {region} is the same as the region hosting the Lambda function, path indicates that the remaining substring in the URI should be treated as the path to the resource, including the initial /. For Lambda functions, this is usually of the form /2015-03-31/functions/[FunctionARN]/invocations. Supported only for REQUEST authorizers. |
| `EnableSimpleResponses` | boolean | body | no |  | Specifies whether a Lambda authorizer returns a response in a simple format. By default, a Lambda authorizer must return an IAM policy. If enabled, the Lambda authorizer can return a boolean value instead of an IAM policy. Supported only for HTTP APIs. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html) |
| `IdentitySource` | list<string> | body | yes |  | The identity source for which authorization is requested.<br>For a REQUEST authorizer, this is optional. The value is a set of one or more mapping expressions of the specified request parameters. The identity source can be headers, query string parameters, stage variables, and context parameters. For example, if an Auth header and a Name query string parameter are defined as identity sources, this value is route.request.header.Auth, route.request.querystring.Name for WebSocket APIs. For HTTP APIs, use selection expressions prefixed with $, for example, $request.header.Auth, $request.querystring.Name. These parameters are used to perform runtime validation for Lambda-based authorizers by verifying all of the identity-related request parameters are present in the request, not null, and non-empty. Only when this is true does the authorizer invoke the authorizer Lambda function. Otherwise, it returns a 401 Unauthorized response without calling the Lambda function. For HTTP APIs, identity sources are also used as the cache key when caching is enabled. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html).<br>For JWT, a single entry that specifies where to extract the JSON Web Token (JWT) from inbound requests. Currently only header-based and query parameter-based selections are supported, for example $request.header.Authorization. |
| `IdentityValidationExpression` | string | body | no |  | This parameter is not used. |
| `JwtConfiguration` | [JWTConfiguration](shapes-1.md#jwtconfiguration) | body | no |  | Represents the configuration of a JWT authorizer. Required for the JWT authorizer type. Supported only for HTTP APIs. |
| `Name` | string | body | yes |  | The name of the authorizer. |

Response (`CreateAuthorizerResponse`):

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

### `CreateDeployment`

- Creates a Deployment for an API.
- HTTP: `POST /v2/apis/{ApiId}/deployments` (success 201)
- CLI: `aws apigatewayv2 create-deployment`
- boto3: `create_deployment` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`

Request (`CreateDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `Description` | string | body | no |  | The description for the deployment resource. |
| `StageName` | string | body | no |  | The name of the Stage resource for the Deployment resource to create. |

Response (`CreateDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AutoDeployed` | boolean | body |  | Specifies whether a deployment was automatically released. |
| `CreatedDate` | timestamp | body |  | The date and time when the Deployment resource was created. |
| `DeploymentId` | string | body |  | The identifier for the deployment. |
| `DeploymentStatus` | [DeploymentStatus](shapes-1.md#deploymentstatus) | body |  | The status of the deployment: PENDING, FAILED, or SUCCEEDED. |
| `DeploymentStatusMessage` | string | body |  | May contain additional feedback on the status of an API deployment. |
| `Description` | string | body |  | The description for the deployment. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateDomainName`

- Creates a domain name.
- HTTP: `POST /v2/domainnames` (success 201)
- CLI: `aws apigatewayv2 create-domain-name`
- boto3: `create_domain_name` (client `apigatewayv2`)
- IAM actions: `apigateway:AddCertificateToDomain`, `apigateway:POST`, `apigateway:PUT`, `apigateway:UpdateDomainNamePolicy`

Request (`CreateDomainNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | body | yes |  | The domain name. |
| `DomainNameConfigurations` | list<[DomainNameConfiguration](shapes-1.md#domainnameconfiguration)> | body | no |  | The domain name configurations. |
| `MutualTlsAuthentication` | [MutualTlsAuthenticationInput](shapes-1.md#mutualtlsauthenticationinput) | body | no |  | The mutual TLS authentication configuration for a custom domain name. |
| `RoutingMode` | [RoutingMode](shapes-1.md#routingmode) | body | no |  | The routing mode. |
| `Tags` | map<string, string> | body | no |  | The collection of tags associated with a domain name. |

Response (`CreateDomainNameResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiMappingSelectionExpression` | string | body |  | The API mapping selection expression. |
| `DomainName` | string | body |  | The name of the DomainName resource. |
| `DomainNameArn` | string | body |  |  |
| `DomainNameConfigurations` | list<[DomainNameConfiguration](shapes-1.md#domainnameconfiguration)> | body |  | The domain name configurations. |
| `MutualTlsAuthentication` | [MutualTlsAuthentication](shapes-1.md#mutualtlsauthentication) | body |  | The mutual TLS authentication configuration for a custom domain name. |
| `RoutingMode` | [RoutingMode](shapes-1.md#routingmode) | body |  | The routing mode. |
| `Tags` | map<string, string> | body |  | The collection of tags associated with a domain name. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateIntegration`

- Creates an Integration.
- HTTP: `POST /v2/apis/{ApiId}/integrations` (success 201)
- CLI: `aws apigatewayv2 create-integration`
- boto3: `create_integration` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`, `iam:PassRole`

Request (`CreateIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ConnectionId` | string | body | no |  | The ID of the VPC link for a private integration. Supported only for HTTP APIs. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | body | no |  | The type of the network connection to the integration endpoint. Specify INTERNET for connections through the public routable internet or VPC_LINK for private connections between API Gateway and resources in a VPC. The default value is INTERNET. |
| `ContentHandlingStrategy` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body | no |  | Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:<br>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.<br>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.<br>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification. |
| `CredentialsArn` | string | body | no |  | Specifies the credentials required for the integration, if any. For AWS integrations, three options are available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify the string arn:aws:iam::\*:user/\*. To use resource-based permissions on supported AWS services, specify null. |
| `Description` | string | body | no |  | The description of the integration. |
| `IntegrationMethod` | string | body | no |  | Specifies the integration's HTTP method type. |
| `IntegrationSubtype` | string | body | no |  | Supported only for HTTP API AWS_PROXY integrations. Specifies the AWS service action to invoke. To learn more, see [Integration subtype reference](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-aws-services-reference.html). |
| `IntegrationType` | [IntegrationType](shapes-1.md#integrationtype) | body | yes |  | The integration type of an integration. One of the following:<br>AWS: for integrating the route or method request with an AWS service action, including the Lambda function-invoking action. With the Lambda function-invoking action, this is referred to as the Lambda custom integration. With any other AWS service action, this is known as AWS integration. Supported only for WebSocket APIs.<br>AWS_PROXY: for integrating the route or method request with a Lambda function or other AWS service action. This integration is also referred to as a Lambda proxy integration.<br>HTTP: for integrating the route or method request with an HTTP endpoint. This integration is also referred to as the HTTP custom integration. Supported only for WebSocket APIs.<br>HTTP_PROXY: for integrating the route or method request with an HTTP endpoint, with the client request passed through as-is. This is also referred to as HTTP proxy integration. For HTTP API private integrations, use an HTTP_PROXY integration.<br>MOCK: for integrating the route or method request with API Gateway as a "loopback" endpoint without invoking any backend. Supported only for WebSocket APIs. |
| `IntegrationUri` | string | body | no |  | For a Lambda integration, specify the URI of a Lambda function.<br>For an HTTP integration, specify a fully-qualified URL.<br>For an HTTP API private integration, specify the ARN of an Application Load Balancer listener, Network Load Balancer listener, or AWS Cloud Map service. If you specify the ARN of an AWS Cloud Map service, API Gateway uses DiscoverInstances to identify resources. You can use query parameters to target specific resources. To learn more, see [DiscoverInstances](https://docs.aws.amazon.com/cloud-map/latest/api/API_DiscoverInstances.html). For private integrations, all resources must be owned by the same AWS account. |
| `PassthroughBehavior` | [PassthroughBehavior](shapes-1.md#passthroughbehavior) | body | no |  | Specifies the pass-through behavior for incoming requests based on the Content-Type header in the request, and the available mapping templates specified as the requestTemplates property on the Integration resource. There are three valid values: WHEN_NO_MATCH, WHEN_NO_TEMPLATES, and NEVER. Supported only for WebSocket APIs.<br>WHEN_NO_MATCH passes the request body for unmapped content types through to the integration backend without transformation.<br>NEVER rejects unmapped content types with an HTTP 415 Unsupported Media Type response.<br>WHEN_NO_TEMPLATES allows pass-through when the integration has no content types mapped to templates. However, if there is at least one content type defined, unmapped content types will be rejected with the same HTTP 415 Unsupported Media Type response. |
| `PayloadFormatVersion` | string | body | no |  | Specifies the format of the payload sent to an integration. Required for HTTP APIs. Supported values for Lambda proxy integrations are 1.0 and 2.0. For all other integrations, 1.0 is the only supported value. To learn more, see [Working with AWS Lambda proxy integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-lambda.html). |
| `RequestParameters` | map<string, string> | body | no |  | For WebSocket APIs, a key-value map specifying request parameters that are passed from the method request to the backend. The key is an integration request parameter name and the associated value is a method request parameter value or static value that must be enclosed within single quotes and pre-encoded as required by the backend. The method request parameter value must match the pattern of method.request.{location}.{name} , where {location} is querystring, path, or header; and {name} must be a valid and unique method request parameter name.<br>For HTTP API integrations with a specified integrationSubtype, request parameters are a key-value map specifying parameters that are passed to AWS_PROXY integrations. You can provide static values, or map request data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Working with AWS service integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-aws-services.html).<br>For HTTP API integrations without a specified integrationSubtype request parameters are a key-value map specifying how to transform HTTP requests before sending them to the backend. The key should follow the pattern \<action>:\<header\|querystring\|path>.\<location> where action can be append, overwrite or remove. For values, you can provide static values, or map request data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Transforming API requests and responses](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-parameter-mapping.html). |
| `RequestTemplates` | map<string, string> | body | no |  | Represents a map of Velocity templates that are applied on the request payload based on the value of the Content-Type header sent by the client. The content type value is the key in this map, and the template (as a String) is the value. Supported only for WebSocket APIs. |
| `ResponseParameters` | map<string, map<string, string>> | body | no |  | Supported only for HTTP APIs. You use response parameters to transform the HTTP response from a backend integration before returning the response to clients. Specify a key-value map from a selection key to response parameters. The selection key must be a valid HTTP status code within the range of 200-599. Response parameters are a key-value map. The key must match pattern \<action>:\<header>.\<location> or overwrite.statuscode. The action can be append, overwrite or remove. The value can be a static value, or map to response data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Transforming API requests and responses](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-parameter-mapping.html). |
| `TemplateSelectionExpression` | string | body | no |  | The template selection expression for the integration. |
| `TimeoutInMillis` | integer | body | no | range 50..30000 | Custom timeout between 50 and 29,000 milliseconds for WebSocket APIs and between 50 and 30,000 milliseconds for HTTP APIs. The default timeout is 29 seconds for WebSocket APIs and 30 seconds for HTTP APIs. |
| `TlsConfig` | [TlsConfigInput](shapes-1.md#tlsconfiginput) | body | no |  | The TLS configuration for a private integration. If you specify a TLS configuration, private integration traffic uses the HTTPS protocol. Supported only for HTTP APIs. |

Response (`CreateIntegrationResult`):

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

### `CreateIntegrationResponse`

- Creates an IntegrationResponses.
- HTTP: `POST /v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses` (success 201)
- CLI: `aws apigatewayv2 create-integration-response`
- boto3: `create_integration_response` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`

Request (`CreateIntegrationResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ContentHandlingStrategy` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body | no |  | Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:<br>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.<br>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.<br>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification. |
| `IntegrationId` | string | uri | yes |  | The integration ID. |
| `IntegrationResponseKey` | string | body | yes |  | The integration response key. |
| `ResponseParameters` | map<string, string> | body | no |  | A key-value map specifying response parameters that are passed to the method response from the backend. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of method.response.header.{name}, where {name} is a valid and unique header name. The mapped non-static value must match the pattern of integration.response.header.{name} or integration.response.body.{JSON-expression}, where {name} is a valid and unique response header name and {JSON-expression} is a valid JSON expression without the $ prefix. |
| `ResponseTemplates` | map<string, string> | body | no |  | The collection of response templates for the integration response as a string-to-string map of key-value pairs. Response templates are represented as a key/value map, with a content-type as the key and a template as the value. |
| `TemplateSelectionExpression` | string | body | no |  | The template selection expression for the integration response. Supported only for WebSocket APIs. |

Response (`CreateIntegrationResponseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContentHandlingStrategy` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body |  | Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:<br>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.<br>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.<br>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification. |
| `IntegrationResponseId` | string | body |  | The integration response ID. |
| `IntegrationResponseKey` | string | body |  | The integration response key. |
| `ResponseParameters` | map<string, string> | body |  | A key-value map specifying response parameters that are passed to the method response from the backend. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of method.response.header.{name}, where name is a valid and unique header name. The mapped non-static value must match the pattern of integration.response.header.{name} or integration.response.body.{JSON-expression}, where name is a valid and unique response header name and JSON-expression is a valid JSON expression without the $ prefix. |
| `ResponseTemplates` | map<string, string> | body |  | The collection of response templates for the integration response as a string-to-string map of key-value pairs. Response templates are represented as a key/value map, with a content-type as the key and a template as the value. |
| `TemplateSelectionExpression` | string | body |  | The template selection expressions for the integration response. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateModel`

- Creates a Model for an API.
- HTTP: `POST /v2/apis/{ApiId}/models` (success 201)
- CLI: `aws apigatewayv2 create-model`
- boto3: `create_model` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`

Request (`CreateModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ContentType` | string | body | no |  | The content-type for the model, for example, "application/json". |
| `Description` | string | body | no |  | The description of the model. |
| `Name` | string | body | yes |  | The name of the model. Must be alphanumeric. |
| `Schema` | string | body | yes |  | The schema for the model. For application/json models, this should be JSON schema draft 4 model. |

Response (`CreateModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContentType` | string | body |  | The content-type for the model, for example, "application/json". |
| `Description` | string | body |  | The description of the model. |
| `ModelId` | string | body |  | The model identifier. |
| `Name` | string | body |  | The name of the model. Must be alphanumeric. |
| `Schema` | string | body |  | The schema for the model. For application/json models, this should be JSON schema draft 4 model. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreatePortal`

- Creates a portal.
- HTTP: `POST /v2/portals` (success 201)
- CLI: `aws apigatewayv2 create-portal`
- boto3: `create_portal` (client `apigatewayv2`)
- IAM actions: `apigateway:CreatePortal`, `apigateway:GetPortalProduct`, `apigateway:POST`

Request (`CreatePortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Authorization` | [Authorization](shapes-1.md#authorization) | body | yes |  | The authentication configuration for the portal. |
| `EndpointConfiguration` | [EndpointConfigurationRequest](shapes-1.md#endpointconfigurationrequest) | body | yes |  | The domain configuration for the portal. Use a default domain provided by API Gateway or provide a fully-qualified domain name that you own. |
| `IncludedPortalProductArns` | list<string> | body | no |  | The ARNs of the portal products included in the portal. |
| `LogoUri` | string | body | no | length 0..1092 | The URI for the portal logo image that is displayed in the portal header. |
| `PortalContent` | [PortalContent](shapes-1.md#portalcontent) | body | yes |  | The content of the portal. |
| `RumAppMonitorName` | string | body | no | length 0..255 | The name of the Amazon CloudWatch RUM app monitor for the portal. |
| `Tags` | map<string, string> | body | no |  | The collection of tags. Each tag element is associated with a given resource. |

Response (`CreatePortalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Authorization` | [Authorization](shapes-1.md#authorization) | body |  | The authorization for the portal. Supports Cognito-based user authentication or no authentication. |
| `EndpointConfiguration` | [EndpointConfigurationResponse](shapes-1.md#endpointconfigurationresponse) | body |  | The endpoint configuration. |
| `IncludedPortalProductArns` | list<string> | body |  | The ARNs of the portal products included in the portal. |
| `LastModified` | timestamp | body |  | The timestamp when the portal configuration was last modified. |
| `LastPublished` | timestamp | body |  | The timestamp when the portal was last published. |
| `LastPublishedDescription` | string | body | length 0..1024 | A user-written description of the changes made in the last published version of the portal. |
| `PortalArn` | string | body | length 20..2048 | The ARN of the portal. |
| `PortalContent` | [PortalContent](shapes-1.md#portalcontent) | body |  | The name, description, and theme for the portal. |
| `PortalId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The portal identifier. |
| `PublishStatus` | [PublishStatus](shapes-1.md#publishstatus) | body |  | The current publishing status of the portal. |
| `RumAppMonitorName` | string | body | length 0..255 | The name of the Amazon CloudWatch RUM app monitor. |
| `StatusException` | [StatusException](shapes-1.md#statusexception) | body |  | Error information for failed portal operations. Contains details about any issues encountered during portal creation or publishing. |
| `Tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreatePortalProduct`

- Creates a new portal product.
- HTTP: `POST /v2/portalproducts` (success 201)
- CLI: `aws apigatewayv2 create-portal-product`
- boto3: `create_portal_product` (client `apigatewayv2`)
- IAM actions: `apigateway:CreatePortalProduct`, `apigateway:POST`

Request (`CreatePortalProductRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..1024 | A description of the portal product. |
| `DisplayName` | string | body | yes | length 1..255 | The name of the portal product as it appears in a published portal. |
| `Tags` | map<string, string> | body | no |  | The collection of tags. Each tag element is associated with a given resource. |

Response (`CreatePortalProductResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | body | length 0..1024 | A description of the portal product. |
| `DisplayName` | string | body | length 1..255 | The display name for the portal product. |
| `DisplayOrder` | [DisplayOrder](shapes-1.md#displayorder) | body |  | The visual ordering of the product pages and product REST endpoint pages in a published portal. |
| `LastModified` | timestamp | body |  | The timestamp when the portal product was last modified. |
| `PortalProductArn` | string | body | length 20..2048 | The ARN of the portal product. |
| `PortalProductId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The portal product identifier. |
| `Tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateProductPage`

- Creates a new product page for a portal product.
- HTTP: `POST /v2/portalproducts/{PortalProductId}/productpages` (success 201)
- CLI: `aws apigatewayv2 create-product-page`
- boto3: `create_product_page` (client `apigatewayv2`)
- IAM actions: `apigateway:CreateProductPage`

Request (`CreateProductPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DisplayContent` | [DisplayContent](shapes-1.md#displaycontent) | body | yes |  | The content of the product page. |
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |

Response (`CreateProductPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DisplayContent` | [DisplayContent](shapes-1.md#displaycontent) | body |  | The content of the product page. |
| `LastModified` | timestamp | body |  | The timestamp when the product page was last modified. |
| `ProductPageArn` | string | body | length 20..2048 | The ARN of the product page. |
| `ProductPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The product page identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateProductRestEndpointPage`

- Creates a product REST endpoint page for a portal product.
- HTTP: `POST /v2/portalproducts/{PortalProductId}/productrestendpointpages` (success 201)
- CLI: `aws apigatewayv2 create-product-rest-endpoint-page`
- boto3: `create_product_rest_endpoint_page` (client `apigatewayv2`)
- IAM actions: `apigateway:CreateProductRestEndpointPage`

Request (`CreateProductRestEndpointPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DisplayContent` | [EndpointDisplayContent](shapes-1.md#endpointdisplaycontent) | body | no |  | The content of the product REST endpoint page. |
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |
| `RestEndpointIdentifier` | [RestEndpointIdentifier](shapes-1.md#restendpointidentifier) | body | yes |  | The REST endpoint identifier. |
| `TryItState` | [TryItState](shapes-1.md#tryitstate) | body | no |  | The try it state of the product REST endpoint page. |

Response (`CreateProductRestEndpointPageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DisplayContent` | [EndpointDisplayContentResponse](shapes-1.md#endpointdisplaycontentresponse) | body |  | The display content. |
| `LastModified` | timestamp | body |  | The timestamp when the product REST endpoint page was last modified. |
| `ProductRestEndpointPageArn` | string | body | length 20..2048 | The ARN of the product REST endpoint page. |
| `ProductRestEndpointPageId` | string | body | length 10..30; pattern `^[a-z0-9]+$` | The product REST endpoint page identifier. |
| `RestEndpointIdentifier` | [RestEndpointIdentifier](shapes-1.md#restendpointidentifier) | body |  | The REST endpoint identifier. |
| `Status` | [Status](shapes-1.md#status) | body |  | The status. |
| `StatusException` | [StatusException](shapes-1.md#statusexception) | body |  | The status exception information. |
| `TryItState` | [TryItState](shapes-1.md#tryitstate) | body |  | The try it state. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateRoute`

- Creates a Route for an API.
- HTTP: `POST /v2/apis/{ApiId}/routes` (success 201)
- CLI: `aws apigatewayv2 create-route`
- boto3: `create_route` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`

Request (`CreateRouteRequest`):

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
| `RouteKey` | string | body | yes |  | The route key for the route. |
| `RouteResponseSelectionExpression` | string | body | no |  | The route response selection expression for the route. Supported only for WebSocket APIs. |
| `Target` | string | body | no |  | The target for the route. |

Response (`CreateRouteResult`):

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

### `CreateRouteResponse`

- Creates a RouteResponse for a Route.
- HTTP: `POST /v2/apis/{ApiId}/routes/{RouteId}/routeresponses` (success 201)
- CLI: `aws apigatewayv2 create-route-response`
- boto3: `create_route_response` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`

Request (`CreateRouteResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ModelSelectionExpression` | string | body | no |  | The model selection expression for the route response. Supported only for WebSocket APIs. |
| `ResponseModels` | map<string, string> | body | no |  | The response models for the route response. |
| `ResponseParameters` | map<string, [ParameterConstraints](shapes-1.md#parameterconstraints)> | body | no |  | The route response parameters. |
| `RouteId` | string | uri | yes |  | The route ID. |
| `RouteResponseKey` | string | body | yes |  | The route response key. |

Response (`CreateRouteResponseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ModelSelectionExpression` | string | body |  | Represents the model selection expression of a route response. Supported only for WebSocket APIs. |
| `ResponseModels` | map<string, string> | body |  | Represents the response models of a route response. |
| `ResponseParameters` | map<string, [ParameterConstraints](shapes-1.md#parameterconstraints)> | body |  | Represents the response parameters of a route response. |
| `RouteResponseId` | string | body |  | Represents the identifier of a route response. |
| `RouteResponseKey` | string | body |  | Represents the route response key of a route response. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateRoutingRule`

- Creates a RoutingRule.
- HTTP: `POST /v2/domainnames/{DomainName}/routingrules` (success 201)
- CLI: `aws apigatewayv2 create-routing-rule`
- boto3: `create_routing_rule` (client `apigatewayv2`)
- IAM actions: `apigateway:CreateRoutingRule`

Request (`CreateRoutingRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Actions` | list<[RoutingRuleAction](shapes-1.md#routingruleaction)> | body | yes |  | Represents a routing rule action. The only supported action is invokeApi. |
| `Conditions` | list<[RoutingRuleCondition](shapes-1.md#routingrulecondition)> | body | yes |  | Represents a condition. Conditions can contain up to two matchHeaders conditions and one matchBasePaths conditions. API Gateway evaluates header conditions and base path conditions together. You can only use AND between header and base path conditions. |
| `DomainName` | string | uri | yes |  | The domain name. |
| `DomainNameId` | string | query `domainNameId` | no |  | The domain name ID. |
| `Priority` | integer | body | yes | range 1..1000000 | Represents the priority of the routing rule. |

Response (`CreateRoutingRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Actions` | list<[RoutingRuleAction](shapes-1.md#routingruleaction)> | body |  | Represents a routing rule action. The only supported action is invokeApi. |
| `Conditions` | list<[RoutingRuleCondition](shapes-1.md#routingrulecondition)> | body |  | Represents a condition. Conditions can contain up to two matchHeaders conditions and one matchBasePaths conditions. API Gateway evaluates header conditions and base path conditions together. You can only use AND between header and base path conditions. |
| `Priority` | integer | body | range 1..1000000 | Represents the priority of the routing rule. |
| `RoutingRuleArn` | string | body |  | The ARN of the domain name. |
| `RoutingRuleId` | string | body |  | The routing rule ID. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateStage`

- Creates a Stage for an API.
- HTTP: `POST /v2/apis/{ApiId}/stages` (success 201)
- CLI: `aws apigatewayv2 create-stage`
- boto3: `create_stage` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`, `apigateway:PUT`

Request (`CreateStageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccessLogSettings` | [AccessLogSettings](shapes-1.md#accesslogsettings) | body | no |  | Settings for logging access in this stage. |
| `ApiId` | string | uri | yes |  | The API identifier. |
| `AutoDeploy` | boolean | body | no |  | Specifies whether updates to an API automatically trigger a new deployment. The default value is false. |
| `ClientCertificateId` | string | body | no |  | The identifier of a client certificate for a Stage. Supported only for WebSocket APIs. |
| `DefaultRouteSettings` | [RouteSettings](shapes-1.md#routesettings) | body | no |  | The default route settings for the stage. |
| `DeploymentId` | string | body | no |  | The deployment identifier of the API stage. |
| `Description` | string | body | no |  | The description for the API stage. |
| `RouteSettings` | map<string, [RouteSettings](shapes-1.md#routesettings)> | body | no |  | Route settings for the stage, by routeKey. |
| `StageName` | string | body | yes |  | The name of the stage. |
| `StageVariables` | map<string, string> | body | no |  | A map that defines the stage variables for a Stage. Variable names can have alphanumeric and underscore characters, and the values must match [A-Za-z0-9-.\_~:/?#&=,]+. |
| `Tags` | map<string, string> | body | no |  | The collection of tags. Each tag element is associated with a given resource. |

Response (`CreateStageResponse`):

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

### `CreateVpcLink`

- Creates a VPC link.
- HTTP: `POST /v2/vpclinks` (success 201)
- CLI: `aws apigatewayv2 create-vpc-link`
- boto3: `create_vpc_link` (client `apigatewayv2`)
- IAM actions: `apigateway:POST`, `apigateway:PUT`

Request (`CreateVpcLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes |  | The name of the VPC link. |
| `SecurityGroupIds` | list<string> | body | no |  | A list of security group IDs for the VPC link. |
| `SubnetIds` | list<string> | body | yes |  | A list of subnet IDs to include in the VPC link. |
| `Tags` | map<string, string> | body | no |  | A list of tags. |

Response (`CreateVpcLinkResponse`):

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteAccessLogSettings`

- Deletes the AccessLogSettings for a Stage. To disable access logging for a Stage, delete its AccessLogSettings.
- HTTP: `DELETE /v2/apis/{ApiId}/stages/{StageName}/accesslogsettings` (success 204)
- CLI: `aws apigatewayv2 delete-access-log-settings`
- boto3: `delete_access_log_settings` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteAccessLogSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `StageName` | string | uri | yes |  | The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteApi`

- Deletes an Api resource.
- HTTP: `DELETE /v2/apis/{ApiId}` (success 204)
- CLI: `aws apigatewayv2 delete-api`
- boto3: `delete_api` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteApiMapping`

- Deletes an API mapping.
- HTTP: `DELETE /v2/domainnames/{DomainName}/apimappings/{ApiMappingId}` (success 204)
- CLI: `aws apigatewayv2 delete-api-mapping`
- boto3: `delete_api_mapping` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteApiMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiMappingId` | string | uri | yes |  | The API mapping identifier. |
| `DomainName` | string | uri | yes |  | The domain name. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteAuthorizer`

- Deletes an Authorizer.
- HTTP: `DELETE /v2/apis/{ApiId}/authorizers/{AuthorizerId}` (success 204)
- CLI: `aws apigatewayv2 delete-authorizer`
- boto3: `delete_authorizer` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteAuthorizerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `AuthorizerId` | string | uri | yes |  | The authorizer identifier. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteCorsConfiguration`

- Deletes a CORS configuration.
- HTTP: `DELETE /v2/apis/{ApiId}/cors` (success 204)
- CLI: `aws apigatewayv2 delete-cors-configuration`
- boto3: `delete_cors_configuration` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteCorsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteDeployment`

- Deletes a Deployment.
- HTTP: `DELETE /v2/apis/{ApiId}/deployments/{DeploymentId}` (success 204)
- CLI: `aws apigatewayv2 delete-deployment`
- boto3: `delete_deployment` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `DeploymentId` | string | uri | yes |  | The deployment ID. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteDomainName`

- Deletes a domain name.
- HTTP: `DELETE /v2/domainnames/{DomainName}` (success 204)
- CLI: `aws apigatewayv2 delete-domain-name`
- boto3: `delete_domain_name` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`, `apigateway:RemoveCertificateFromDomain`

Request (`DeleteDomainNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes |  | The domain name. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteIntegration`

- Deletes an Integration.
- HTTP: `DELETE /v2/apis/{ApiId}/integrations/{IntegrationId}` (success 204)
- CLI: `aws apigatewayv2 delete-integration`
- boto3: `delete_integration` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `IntegrationId` | string | uri | yes |  | The integration ID. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteIntegrationResponse`

- Deletes an IntegrationResponses.
- HTTP: `DELETE /v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}` (success 204)
- CLI: `aws apigatewayv2 delete-integration-response`
- boto3: `delete_integration_response` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteIntegrationResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `IntegrationId` | string | uri | yes |  | The integration ID. |
| `IntegrationResponseId` | string | uri | yes |  | The integration response ID. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteModel`

- Deletes a Model.
- HTTP: `DELETE /v2/apis/{ApiId}/models/{ModelId}` (success 204)
- CLI: `aws apigatewayv2 delete-model`
- boto3: `delete_model` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ModelId` | string | uri | yes |  | The model ID. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeletePortal`

- Deletes a portal.
- HTTP: `DELETE /v2/portals/{PortalId}` (success 204)
- CLI: `aws apigatewayv2 delete-portal`
- boto3: `delete_portal` (client `apigatewayv2`)
- IAM actions: `apigateway:DeletePortal`

Request (`DeletePortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalId` | string | uri | yes |  | The portal identifier. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeletePortalProduct`

- Deletes a portal product.
- HTTP: `DELETE /v2/portalproducts/{PortalProductId}` (success 204)
- CLI: `aws apigatewayv2 delete-portal-product`
- boto3: `delete_portal_product` (client `apigatewayv2`)
- IAM actions: `apigateway:DeletePortalProduct`

Request (`DeletePortalProductRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeletePortalProductSharingPolicy`

- Deletes the sharing policy for a portal product.
- HTTP: `DELETE /v2/portalproducts/{PortalProductId}/sharingpolicy` (success 204)
- CLI: `aws apigatewayv2 delete-portal-product-sharing-policy`
- boto3: `delete_portal_product_sharing_policy` (client `apigatewayv2`)
- IAM actions: `apigateway:DeletePortalProductSharingPolicy`

Request (`DeletePortalProductSharingPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteProductPage`

- Deletes a product page of a portal product.
- HTTP: `DELETE /v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}` (success 204)
- CLI: `aws apigatewayv2 delete-product-page`
- boto3: `delete_product_page` (client `apigatewayv2`)
- IAM actions: `apigateway:DeleteProductPage`

Request (`DeleteProductPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |
| `ProductPageId` | string | uri | yes |  | The portal product identifier. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteProductRestEndpointPage`

- Deletes a product REST endpoint page.
- HTTP: `DELETE /v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}` (success 204)
- CLI: `aws apigatewayv2 delete-product-rest-endpoint-page`
- boto3: `delete_product_rest_endpoint_page` (client `apigatewayv2`)
- IAM actions: `apigateway:DeleteProductRestEndpointPage`

Request (`DeleteProductRestEndpointPageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalProductId` | string | uri | yes |  | The portal product identifier. |
| `ProductRestEndpointPageId` | string | uri | yes |  | The product REST endpoint identifier. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteRoute`

- Deletes a Route.
- HTTP: `DELETE /v2/apis/{ApiId}/routes/{RouteId}` (success 204)
- CLI: `aws apigatewayv2 delete-route`
- boto3: `delete_route` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteRouteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `RouteId` | string | uri | yes |  | The route ID. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteRouteRequestParameter`

- Deletes a route request parameter. Supported only for WebSocket APIs.
- HTTP: `DELETE /v2/apis/{ApiId}/routes/{RouteId}/requestparameters/{RequestParameterKey}` (success 204)
- CLI: `aws apigatewayv2 delete-route-request-parameter`
- boto3: `delete_route_request_parameter` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteRouteRequestParameterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `RequestParameterKey` | string | uri | yes |  | The route request parameter key. |
| `RouteId` | string | uri | yes |  | The route ID. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteRouteResponse`

- Deletes a RouteResponse.
- HTTP: `DELETE /v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}` (success 204)
- CLI: `aws apigatewayv2 delete-route-response`
- boto3: `delete_route_response` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteRouteResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `RouteId` | string | uri | yes |  | The route ID. |
| `RouteResponseId` | string | uri | yes |  | The route response ID. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteRouteSettings`

- Deletes the RouteSettings for a stage.
- HTTP: `DELETE /v2/apis/{ApiId}/stages/{StageName}/routesettings/{RouteKey}` (success 204)
- CLI: `aws apigatewayv2 delete-route-settings`
- boto3: `delete_route_settings` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteRouteSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `RouteKey` | string | uri | yes |  | The route key. |
| `StageName` | string | uri | yes |  | The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteRoutingRule`

- Deletes a routing rule.
- HTTP: `DELETE /v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}` (success 204)
- CLI: `aws apigatewayv2 delete-routing-rule`
- boto3: `delete_routing_rule` (client `apigatewayv2`)
- IAM actions: `apigateway:DeleteRoutingRule`
- Idempotent

Request (`DeleteRoutingRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes |  | The domain name. |
| `DomainNameId` | string | query `domainNameId` | no |  | The domain name ID. |
| `RoutingRuleId` | string | uri | yes |  | The routing rule ID. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteStage`

- Deletes a Stage.
- HTTP: `DELETE /v2/apis/{ApiId}/stages/{StageName}` (success 204)
- CLI: `aws apigatewayv2 delete-stage`
- boto3: `delete_stage` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteStageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `StageName` | string | uri | yes |  | The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |

Response: none

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteVpcLink`

- Deletes a VPC link.
- HTTP: `DELETE /v2/vpclinks/{VpcLinkId}` (success 202)
- CLI: `aws apigatewayv2 delete-vpc-link`
- boto3: `delete_vpc_link` (client `apigatewayv2`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteVpcLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VpcLinkId` | string | uri | yes |  | The ID of the VPC link. |

Response (`DeleteVpcLinkResponse`):

(no members)

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DisablePortal`

- Deletes the publication of a portal portal.
- HTTP: `DELETE /v2/portals/{PortalId}/publish` (success 204)
- CLI: `aws apigatewayv2 disable-portal`
- boto3: `disable_portal` (client `apigatewayv2`)
- IAM actions: `apigateway:DisablePortal`

Request (`DisablePortalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PortalId` | string | uri | yes |  | The portal identifier. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ExportApi`

- (no description in the model)
- HTTP: `GET /v2/apis/{ApiId}/exports/{Specification}` (success 200)
- CLI: `aws apigatewayv2 export-api`
- boto3: `export_api` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`ExportApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `ExportVersion` | string | query `exportVersion` | no |  | The version of the API Gateway export algorithm. API Gateway uses the latest version by default. Currently, the only supported version is 1.0. |
| `IncludeExtensions` | boolean | query `includeExtensions` | no |  | Specifies whether to include [API Gateway extensions](https://docs.aws.amazon.com//apigateway/latest/developerguide/api-gateway-swagger-extensions.html) in the exported API definition. API Gateway extensions are included by default. |
| `OutputType` | string | query `outputType` | yes |  | The output type of the exported definition file. Valid values are JSON and YAML. |
| `Specification` | string | uri | yes |  | The version of the API specification to use. OAS30, for OpenAPI 3.0, is the only supported value. |
| `StageName` | string | query `stageName` | no |  | The name of the API stage to export. If you don't specify this property, a representation of the latest API configuration is exported. |

Response (`ExportApiResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `body` | blob | payload |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetApi`

- Gets an Api resource.
- HTTP: `GET /v2/apis/{ApiId}` (success 200)
- CLI: `aws apigatewayv2 get-api`
- boto3: `get_api` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |

Response (`GetApiResponse`):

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

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetApiMapping`

- Gets an API mapping.
- HTTP: `GET /v2/domainnames/{DomainName}/apimappings/{ApiMappingId}` (success 200)
- CLI: `aws apigatewayv2 get-api-mapping`
- boto3: `get_api_mapping` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetApiMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiMappingId` | string | uri | yes |  | The API mapping identifier. |
| `DomainName` | string | uri | yes |  | The domain name. |

Response (`GetApiMappingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiId` | string | body |  | The API identifier. |
| `ApiMappingId` | string | body |  | The API mapping identifier. |
| `ApiMappingKey` | string | body |  | The API mapping key. |
| `Stage` | string | body |  | The API stage. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetApiMappings`

- Gets API mappings.
- HTTP: `GET /v2/domainnames/{DomainName}/apimappings` (success 200)
- CLI: `aws apigatewayv2 get-api-mappings`
- boto3: `get_api_mappings` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetApiMappingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes |  | The domain name. |
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetApiMappingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ApiMapping](shapes-1.md#apimapping)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetApis`

- Gets a collection of Api resources.
- HTTP: `GET /v2/apis` (success 200)
- CLI: `aws apigatewayv2 get-apis`
- boto3: `get_apis` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetApisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetApisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[Api](shapes-1.md#api)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetAuthorizer`

- Gets an Authorizer.
- HTTP: `GET /v2/apis/{ApiId}/authorizers/{AuthorizerId}` (success 200)
- CLI: `aws apigatewayv2 get-authorizer`
- boto3: `get_authorizer` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetAuthorizerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `AuthorizerId` | string | uri | yes |  | The authorizer identifier. |

Response (`GetAuthorizerResponse`):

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

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetAuthorizers`

- Gets the Authorizers for an API.
- HTTP: `GET /v2/apis/{ApiId}/authorizers` (success 200)
- CLI: `aws apigatewayv2 get-authorizers`
- boto3: `get_authorizers` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetAuthorizersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetAuthorizersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[Authorizer](shapes-1.md#authorizer)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetDeployment`

- Gets a Deployment.
- HTTP: `GET /v2/apis/{ApiId}/deployments/{DeploymentId}` (success 200)
- CLI: `aws apigatewayv2 get-deployment`
- boto3: `get_deployment` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `DeploymentId` | string | uri | yes |  | The deployment ID. |

Response (`GetDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AutoDeployed` | boolean | body |  | Specifies whether a deployment was automatically released. |
| `CreatedDate` | timestamp | body |  | The date and time when the Deployment resource was created. |
| `DeploymentId` | string | body |  | The identifier for the deployment. |
| `DeploymentStatus` | [DeploymentStatus](shapes-1.md#deploymentstatus) | body |  | The status of the deployment: PENDING, FAILED, or SUCCEEDED. |
| `DeploymentStatusMessage` | string | body |  | May contain additional feedback on the status of an API deployment. |
| `Description` | string | body |  | The description for the deployment. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetDeployments`

- Gets the Deployments for an API.
- HTTP: `GET /v2/apis/{ApiId}/deployments` (success 200)
- CLI: `aws apigatewayv2 get-deployments`
- boto3: `get_deployments` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetDeploymentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetDeploymentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[Deployment](shapes-1.md#deployment)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetDomainName`

- Gets a domain name.
- HTTP: `GET /v2/domainnames/{DomainName}` (success 200)
- CLI: `aws apigatewayv2 get-domain-name`
- boto3: `get_domain_name` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetDomainNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes |  | The domain name. |

Response (`GetDomainNameResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApiMappingSelectionExpression` | string | body |  | The API mapping selection expression. |
| `DomainName` | string | body |  | The name of the DomainName resource. |
| `DomainNameArn` | string | body |  | The ARN of the DomainName resource. |
| `DomainNameConfigurations` | list<[DomainNameConfiguration](shapes-1.md#domainnameconfiguration)> | body |  | The domain name configurations. |
| `MutualTlsAuthentication` | [MutualTlsAuthentication](shapes-1.md#mutualtlsauthentication) | body |  | The mutual TLS authentication configuration for a custom domain name. |
| `RoutingMode` | [RoutingMode](shapes-1.md#routingmode) | body |  | The routing mode. |
| `Tags` | map<string, string> | body |  | The collection of tags associated with a domain name. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetDomainNames`

- Gets the domain names for an AWS account.
- HTTP: `GET /v2/domainnames` (success 200)
- CLI: `aws apigatewayv2 get-domain-names`
- boto3: `get_domain_names` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetDomainNamesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetDomainNamesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[DomainName](shapes-1.md#domainname)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetIntegration`

- Gets an Integration.
- HTTP: `GET /v2/apis/{ApiId}/integrations/{IntegrationId}` (success 200)
- CLI: `aws apigatewayv2 get-integration`
- boto3: `get_integration` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `IntegrationId` | string | uri | yes |  | The integration ID. |

Response (`GetIntegrationResult`):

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

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetIntegrationResponse`

- Gets an IntegrationResponses.
- HTTP: `GET /v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}` (success 200)
- CLI: `aws apigatewayv2 get-integration-response`
- boto3: `get_integration_response` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetIntegrationResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `IntegrationId` | string | uri | yes |  | The integration ID. |
| `IntegrationResponseId` | string | uri | yes |  | The integration response ID. |

Response (`GetIntegrationResponseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContentHandlingStrategy` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body |  | Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:<br>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.<br>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.<br>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification. |
| `IntegrationResponseId` | string | body |  | The integration response ID. |
| `IntegrationResponseKey` | string | body |  | The integration response key. |
| `ResponseParameters` | map<string, string> | body |  | A key-value map specifying response parameters that are passed to the method response from the backend. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of method.response.header.{name}, where name is a valid and unique header name. The mapped non-static value must match the pattern of integration.response.header.{name} or integration.response.body.{JSON-expression}, where name is a valid and unique response header name and JSON-expression is a valid JSON expression without the $ prefix. |
| `ResponseTemplates` | map<string, string> | body |  | The collection of response templates for the integration response as a string-to-string map of key-value pairs. Response templates are represented as a key/value map, with a content-type as the key and a template as the value. |
| `TemplateSelectionExpression` | string | body |  | The template selection expressions for the integration response. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetIntegrationResponses`

- Gets the IntegrationResponses for an Integration.
- HTTP: `GET /v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses` (success 200)
- CLI: `aws apigatewayv2 get-integration-responses`
- boto3: `get_integration_responses` (client `apigatewayv2`)
- IAM actions: `apigateway:GET`

Request (`GetIntegrationResponsesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApiId` | string | uri | yes |  | The API identifier. |
| `IntegrationId` | string | uri | yes |  | The integration ID. |
| `MaxResults` | string | query `maxResults` | no |  | The maximum number of elements to be returned for this resource. |
| `NextToken` | string | query `nextToken` | no |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Response (`GetIntegrationResponsesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[IntegrationResponse](shapes-1.md#integrationresponse)> | body |  | The elements from this collection. |
| `NextToken` | string | body |  | The next page of elements from this collection. Not valid for the last element of the collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/apigatewayv2/2018-11-29/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/apigatewayv2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
