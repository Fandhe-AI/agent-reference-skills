---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json
---

# AmazonApiGatewayV2 data types (apigatewayv2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `apigatewayv2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json#L10981-L10987 (shape `None`, lines 10981-10987 of the model file, verbatim):

```json
    "com.amazonaws.apigatewayv2#None": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The none option.</p>"
      }
    },
```

## Options / Props

### ACMManaged

- Kind: structure
- Represents a domain name and certificate for a portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 10..2048 | The certificate ARN. |
| `DomainName` | string | yes | length 3..256 | The domain name. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AccessLogSettings

- Kind: structure
- Settings for logging access in a stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationArn` | string | no |  | The ARN of the CloudWatch Logs log group to receive access logs. |
| `Format` | string | no |  | A single line format of the access logs of data, as specified by selected $context variables. The format must include at least $context.requestId. |

### Api

- Kind: structure
- Represents an API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiEndpoint` | string | no |  | The URI of the API, of the form {api-id}.execute-api.{region}.amazonaws.com. The stage name is typically appended to this URI to form a complete path to a deployed API stage. |
| `ApiGatewayManaged` | boolean | no |  | Specifies whether an API is managed by API Gateway. You can't update or delete a managed API by using API Gateway. A managed API can be deleted only through the tooling or service that created it. |
| `ApiId` | string | no |  | The API ID. |
| `ApiKeySelectionExpression` | string | no |  | An API key selection expression. Supported only for WebSocket APIs. See [API Key Selection Expressions](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-selection-expressions.html#apigateway-websocket-api-apikey-selection-expressions). |
| `CorsConfiguration` | [Cors](shapes-1.md#cors) | no |  | A CORS configuration. Supported only for HTTP APIs. |
| `CreatedDate` | timestamp | no |  | The timestamp when the API was created. |
| `Description` | string | no |  | The description of the API. |
| `DisableSchemaValidation` | boolean | no |  | Avoid validating models when creating a deployment. Supported only for WebSocket APIs. |
| `DisableExecuteApiEndpoint` | boolean | no |  | Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that clients use a custom domain name to invoke your API, disable the default endpoint. |
| `ImportInfo` | list<string> | no |  | The validation information during API import. This may include particular properties of your OpenAPI definition which are ignored during import. Supported only for HTTP APIs. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address types that can invoke the API. |
| `Name` | string | yes |  | The name of the API. |
| `ProtocolType` | [ProtocolType](shapes-1.md#protocoltype) | yes |  | The API protocol. |
| `RouteSelectionExpression` | string | yes |  | The route selection expression for the API. For HTTP APIs, the routeSelectionExpression must be ${request.method} ${request.path}. If not provided, this will be the default for HTTP APIs. This property is required for WebSocket APIs. |
| `Tags` | map<string, string> | no |  | A collection of tags associated with the API. |
| `Version` | string | no |  | A version identifier for the API. |
| `Warnings` | list<string> | no |  | The warning messages reported when failonwarnings is turned on during API import. |

### ApiMapping

- Kind: structure
- Represents an API mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiId` | string | yes |  | The API identifier. |
| `ApiMappingId` | string | no |  | The API mapping identifier. |
| `ApiMappingKey` | string | no |  | The API mapping key. |
| `Stage` | string | yes |  | The API stage. |

### Authorization

- Kind: structure
- Represents an authorization configuration for a portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CognitoConfig` | [CognitoConfig](shapes-1.md#cognitoconfig) | no |  | The Amazon Cognito configuration. |
| `None` | [None](shapes-1.md#none) | no |  | Provide no authorization for your portal. This makes your portal publicly accesible on the web. |

### AuthorizationType

- Kind: enum
- The authorization type. For WebSocket APIs, valid values are NONE for open access, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda authorizer. For HTTP APIs, valid values are NONE for open access, JWT for using JSON Web Tokens, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda authorizer.

| Value | Description |
|---|---|
| `NONE` |  |
| `AWS_IAM` |  |
| `CUSTOM` |  |
| `JWT` |  |

### Authorizer

- Kind: structure
- Represents an authorizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizerCredentialsArn` | string | no |  | Specifies the required credentials as an IAM role for API Gateway to invoke the authorizer. To specify an IAM role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To use resource-based permissions on the Lambda function, don't specify this parameter. Supported only for REQUEST authorizers. |
| `AuthorizerId` | string | no |  | The authorizer identifier. |
| `AuthorizerPayloadFormatVersion` | string | no |  | Specifies the format of the payload sent to an HTTP API Lambda authorizer. Required for HTTP API Lambda authorizers. Supported values are 1.0 and 2.0. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html). |
| `AuthorizerResultTtlInSeconds` | integer | no | range 0..3600 | The time to live (TTL) for cached authorizer results, in seconds. If it equals 0, authorization caching is disabled. If it is greater than 0, API Gateway caches authorizer responses. The maximum value is 3600, or 1 hour. Supported only for HTTP API Lambda authorizers. |
| `AuthorizerType` | [AuthorizerType](shapes-1.md#authorizertype) | no |  | The authorizer type. Specify REQUEST for a Lambda function using incoming request parameters. Specify JWT to use JSON Web Tokens (supported only for HTTP APIs). |
| `AuthorizerUri` | string | no |  | The authorizer's Uniform Resource Identifier (URI). For REQUEST authorizers, this must be a well-formed Lambda function URI, for example, arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:{account_id}:function:{lambda_function_name}/invocations. In general, the URI has this form: arn:aws:apigateway:{region}:lambda:path/{service_api} , where {region} is the same as the region hosting the Lambda function, path indicates that the remaining substring in the URI should be treated as the path to the resource, including the initial /. For Lambda functions, this is usually of the form /2015-03-31/functions/[FunctionARN]/invocations. Supported only for REQUEST authorizers. |
| `EnableSimpleResponses` | boolean | no |  | Specifies whether a Lambda authorizer returns a response in a simple format. If enabled, the Lambda authorizer can return a boolean value instead of an IAM policy. Supported only for HTTP APIs. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html) |
| `IdentitySource` | list<string> | no |  | The identity source for which authorization is requested.<br>For a REQUEST authorizer, this is optional. The value is a set of one or more mapping expressions of the specified request parameters. The identity source can be headers, query string parameters, stage variables, and context parameters. For example, if an Auth header and a Name query string parameter are defined as identity sources, this value is route.request.header.Auth, route.request.querystring.Name for WebSocket APIs. For HTTP APIs, use selection expressions prefixed with $, for example, $request.header.Auth, $request.querystring.Name. These parameters are used to perform runtime validation for Lambda-based authorizers by verifying all of the identity-related request parameters are present in the request, not null, and non-empty. Only when this is true does the authorizer invoke the authorizer Lambda function. Otherwise, it returns a 401 Unauthorized response without calling the Lambda function. For HTTP APIs, identity sources are also used as the cache key when caching is enabled. To learn more, see [Working with AWS Lambda authorizers for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-lambda-authorizer.html).<br>For JWT, a single entry that specifies where to extract the JSON Web Token (JWT) from inbound requests. Currently only header-based and query parameter-based selections are supported, for example $request.header.Authorization. |
| `IdentityValidationExpression` | string | no |  | The validation expression does not apply to the REQUEST authorizer. |
| `JwtConfiguration` | [JWTConfiguration](shapes-1.md#jwtconfiguration) | no |  | Represents the configuration of a JWT authorizer. Required for the JWT authorizer type. Supported only for HTTP APIs. |
| `Name` | string | yes |  | The name of the authorizer. |

### AuthorizerType

- Kind: enum
- The authorizer type. Specify REQUEST for a Lambda function using incoming request parameters. Specify JWT to use JSON Web Tokens (supported only for HTTP APIs).

| Value | Description |
|---|---|
| `REQUEST` |  |
| `JWT` |  |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request is not valid, for example, the input is incomplete or incorrect. See the accompanying error message for details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | Describes the error encountered. |

### CognitoConfig

- Kind: structure
- The configuration for using Amazon Cognito user pools to control access to your portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppClientId` | string | yes | length 1..256 | The app client ID. |
| `UserPoolArn` | string | yes | length 20..2048 | The user pool ARN. |
| `UserPoolDomain` | string | yes | length 20..2048 | The user pool domain. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. See the accompanying error message for details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | Describes the error encountered. |

### ConnectionType

- Kind: enum
- Represents a connection type.

| Value | Description |
|---|---|
| `INTERNET` |  |
| `VPC_LINK` |  |

### ContentHandlingStrategy

- Kind: enum
- Specifies how to handle response payload content type conversions. Supported only for WebSocket APIs.

| Value | Description |
|---|---|
| `CONVERT_TO_BINARY` |  |
| `CONVERT_TO_TEXT` |  |

### Cors

- Kind: structure
- Represents a CORS configuration. Supported only for HTTP APIs. See [Configuring CORS](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-cors.html) for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowCredentials` | boolean | no |  | Specifies whether credentials are included in the CORS request. Supported only for HTTP APIs. |
| `AllowHeaders` | list<string> | no |  | Represents a collection of allowed headers. Supported only for HTTP APIs. |
| `AllowMethods` | list<string> | no |  | Represents a collection of allowed HTTP methods. Supported only for HTTP APIs. |
| `AllowOrigins` | list<string> | no |  | Represents a collection of allowed origins. Supported only for HTTP APIs. |
| `ExposeHeaders` | list<string> | no |  | Represents a collection of exposed headers. Supported only for HTTP APIs. |
| `MaxAge` | integer | no | range -1..86400 | The number of seconds that the browser should cache preflight request results. Supported only for HTTP APIs. |

### CustomColors

- Kind: structure
- Represents custom colors for a published portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccentColor` | string | yes | length 1..16 | Represents the accent color. |
| `BackgroundColor` | string | yes | length 1..16 | Represents the background color. |
| `ErrorValidationColor` | string | yes | length 1..16 | The errorValidationColor. |
| `HeaderColor` | string | yes | length 1..16 | Represents the header color. |
| `NavigationColor` | string | yes | length 1..16 | Represents the navigation color. |
| `TextColor` | string | yes | length 1..16 | Represents the text color. |

### Deployment

- Kind: structure
- An immutable representation of an API that can be called by users. A Deployment must be associated with a Stage for it to be callable over the internet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoDeployed` | boolean | no |  | Specifies whether a deployment was automatically released. |
| `CreatedDate` | timestamp | no |  | The date and time when the Deployment resource was created. |
| `DeploymentId` | string | no |  | The identifier for the deployment. |
| `DeploymentStatus` | [DeploymentStatus](shapes-1.md#deploymentstatus) | no |  | The status of the deployment: PENDING, FAILED, or SUCCEEDED. |
| `DeploymentStatusMessage` | string | no |  | May contain additional feedback on the status of an API deployment. |
| `Description` | string | no |  | The description for the deployment. |

### DeploymentStatus

- Kind: enum
- Represents a deployment status.

| Value | Description |
|---|---|
| `PENDING` |  |
| `FAILED` |  |
| `DEPLOYED` |  |

### DisplayContent

- Kind: structure
- The content of the product page.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Body` | string | yes | length 1..32768 | The body. |
| `Title` | string | yes | length 1..255 | The title. |

### DisplayContentOverrides

- Kind: structure
- Contains any values that override the default configuration generated from API Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Body` | string | no | length 1..32768 | By default, this is the documentation of your REST API from API Gateway. You can provide custom documentation to override this value. |
| `Endpoint` | string | no | length 1..1024 | The URL for your REST API. By default, API Gateway uses the default execute API endpoint. You can provide a custom domain to override this value. |
| `OperationName` | string | no | length 1..255 | The operation name of the product REST endpoint. |

### DisplayOrder

- Kind: structure
- The display order.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Contents` | list<[Section](shapes-1.md#section)> | no |  | Represents a list of sections which include section name and list of product REST endpoints for a product. |
| `OverviewPageArn` | string | no | length 20..2048 | The ARN of the overview page. |
| `ProductPageArns` | list<string> | no |  | The product page ARNs. |

### DomainName

- Kind: structure
- Represents a domain name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiMappingSelectionExpression` | string | no |  | The API mapping selection expression. |
| `DomainName` | string | yes |  | The name of the DomainName resource. |
| `DomainNameArn` | string | no |  |  |
| `DomainNameConfigurations` | list<[DomainNameConfiguration](shapes-1.md#domainnameconfiguration)> | no |  | The domain name configurations. |
| `MutualTlsAuthentication` | [MutualTlsAuthentication](shapes-1.md#mutualtlsauthentication) | no |  | The mutual TLS authentication configuration for a custom domain name. |
| `RoutingMode` | [RoutingMode](shapes-1.md#routingmode) | no |  | The routing mode. |
| `Tags` | map<string, string> | no |  | The collection of tags associated with a domain name. |

### DomainNameConfiguration

- Kind: structure
- The domain name configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiGatewayDomainName` | string | no |  | A domain name for the API. |
| `CertificateArn` | string | no |  | An AWS-managed certificate that will be used by the edge-optimized endpoint for this domain name. AWS Certificate Manager is the only supported source. |
| `CertificateName` | string | no |  | The user-friendly name of the certificate that will be used by the edge-optimized endpoint for this domain name. |
| `CertificateUploadDate` | timestamp | no |  | The timestamp when the certificate that was used by edge-optimized endpoint for this domain name was uploaded. |
| `DomainNameStatus` | [DomainNameStatus](shapes-1.md#domainnamestatus) | no |  | The status of the domain name migration. The valid values are AVAILABLE, UPDATING, PENDING_CERTIFICATE_REIMPORT, and PENDING_OWNERSHIP_VERIFICATION. If the status is UPDATING, the domain cannot be modified further until the existing operation is complete. If it is AVAILABLE, the domain can be updated. |
| `DomainNameStatusMessage` | string | no |  | An optional text message containing detailed information about status of the domain name migration. |
| `EndpointType` | [EndpointType](shapes-1.md#endpointtype) | no |  | The endpoint type. |
| `HostedZoneId` | string | no |  | The Amazon Route 53 Hosted Zone ID of the endpoint. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address types that can invoke the domain name. Use ipv4 to allow only IPv4 addresses to invoke your domain name, or use dualstack to allow both IPv4 and IPv6 addresses to invoke your domain name. |
| `SecurityPolicy` | [SecurityPolicy](shapes-1.md#securitypolicy) | no |  | The Transport Layer Security (TLS) version of the security policy for this domain name. The valid values are TLS_1_0 and TLS_1_2. |
| `OwnershipVerificationCertificateArn` | string | no |  | The ARN of the public certificate issued by ACM to validate ownership of your custom domain. Only required when configuring mutual TLS and using an ACM imported or private CA certificate ARN as the regionalCertificateArn |

### DomainNameStatus

- Kind: enum
- The status of the domain name migration. The valid values are AVAILABLE, UPDATING, PENDING_CERTIFICATE_REIMPORT, and PENDING_OWNERSHIP_VERIFICATION. If the status is UPDATING, the domain cannot be modified further until the existing operation is complete. If it is AVAILABLE, the domain can be updated.

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `UPDATING` |  |
| `PENDING_CERTIFICATE_REIMPORT` |  |
| `PENDING_OWNERSHIP_VERIFICATION` |  |

### EndpointConfigurationRequest

- Kind: structure
- Represents an endpoint configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmManaged` | [ACMManaged](shapes-1.md#acmmanaged) | no |  | Represents a domain name and certificate for a portal. |
| `None` | [None](shapes-1.md#none) | no |  | Use the default portal domain name that is generated and managed by API Gateway. |

### EndpointConfigurationResponse

- Kind: structure
- Represents an endpoint configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no | length 10..2048 | The ARN of the ACM certificate. |
| `DomainName` | string | no | length 3..256 | The domain name. |
| `PortalDefaultDomainName` | string | yes | length 3..256 | The portal default domain name. This domain name is generated and managed by API Gateway. |
| `PortalDomainHostedZoneId` | string | yes | length 1..64 | The portal domain hosted zone identifier. |

### EndpointDisplayContent

- Kind: structure
- Represents the endpoint display content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `None` | [None](shapes-1.md#none) | no |  | If your product REST endpoint contains no overrides, the none object is returned. |
| `Overrides` | [DisplayContentOverrides](shapes-1.md#displaycontentoverrides) | no |  | The overrides for endpoint display content. |

### EndpointDisplayContentResponse

- Kind: structure
- The product REST endpoint page.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Body` | string | no | length 1..32768 | The API documentation. |
| `Endpoint` | string | yes | length 1..1024 | The URL to invoke your REST API. |
| `OperationName` | string | no | length 1..255 | The operation name. |

### EndpointType

- Kind: enum
- Represents an endpoint type.

| Value | Description |
|---|---|
| `REGIONAL` |  |
| `EDGE` |  |

### IdentifierParts

- Kind: structure
- The identifier parts of a product REST endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Method` | string | yes | length 1..20 | The method of the product REST endpoint. |
| `Path` | string | yes | length 1..4096 | The path of the product REST endpoint. |
| `RestApiId` | string | yes | length 1..50 | The REST API ID of the product REST endpoint. |
| `Stage` | string | yes | length 1..128 | The stage of the product REST endpoint. |

### Integration

- Kind: structure
- Represents an integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiGatewayManaged` | boolean | no |  | Specifies whether an integration is managed by API Gateway. If you created an API using using quick create, the resulting integration is managed by API Gateway. You can update a managed integration, but you can't delete it. |
| `ConnectionId` | string | no |  | The ID of the VPC link for a private integration. Supported only for HTTP APIs. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The type of the network connection to the integration endpoint. Specify INTERNET for connections through the public routable internet or VPC_LINK for private connections between API Gateway and resources in a VPC. The default value is INTERNET. |
| `ContentHandlingStrategy` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | no |  | Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:<br>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.<br>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.<br>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification. |
| `CredentialsArn` | string | no |  | Specifies the credentials required for the integration, if any. For AWS integrations, three options are available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify the string arn:aws:iam::\*:user/\*. To use resource-based permissions on supported AWS services, specify null. |
| `Description` | string | no |  | Represents the description of an integration. |
| `IntegrationId` | string | no |  | Represents the identifier of an integration. |
| `IntegrationMethod` | string | no |  | Specifies the integration's HTTP method type. |
| `IntegrationResponseSelectionExpression` | string | no |  | The integration response selection expression for the integration. Supported only for WebSocket APIs. See [Integration Response Selection Expressions](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-selection-expressions.html#apigateway-websocket-api-integration-response-selection-expressions). |
| `IntegrationSubtype` | string | no |  | Supported only for HTTP API AWS_PROXY integrations. Specifies the AWS service action to invoke. To learn more, see [Integration subtype reference](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-aws-services-reference.html). |
| `IntegrationType` | [IntegrationType](shapes-1.md#integrationtype) | no |  | The integration type of an integration. One of the following:<br>AWS: for integrating the route or method request with an AWS service action, including the Lambda function-invoking action. With the Lambda function-invoking action, this is referred to as the Lambda custom integration. With any other AWS service action, this is known as AWS integration. Supported only for WebSocket APIs.<br>AWS_PROXY: for integrating the route or method request with a Lambda function or other AWS service action. This integration is also referred to as a Lambda proxy integration.<br>HTTP: for integrating the route or method request with an HTTP endpoint. This integration is also referred to as the HTTP custom integration. Supported only for WebSocket APIs.<br>HTTP_PROXY: for integrating the route or method request with an HTTP endpoint, with the client request passed through as-is. This is also referred to as HTTP proxy integration.<br>MOCK: for integrating the route or method request with API Gateway as a "loopback" endpoint without invoking any backend. Supported only for WebSocket APIs. |
| `IntegrationUri` | string | no |  | For a Lambda integration, specify the URI of a Lambda function.<br>For an HTTP integration, specify a fully-qualified URL.<br>For an HTTP API private integration, specify the ARN of an Application Load Balancer listener, Network Load Balancer listener, or AWS Cloud Map service. If you specify the ARN of an AWS Cloud Map service, API Gateway uses DiscoverInstances to identify resources. You can use query parameters to target specific resources. To learn more, see [DiscoverInstances](https://docs.aws.amazon.com/cloud-map/latest/api/API_DiscoverInstances.html). For private integrations, all resources must be owned by the same AWS account. |
| `PassthroughBehavior` | [PassthroughBehavior](shapes-1.md#passthroughbehavior) | no |  | Specifies the pass-through behavior for incoming requests based on the Content-Type header in the request, and the available mapping templates specified as the requestTemplates property on the Integration resource. There are three valid values: WHEN_NO_MATCH, WHEN_NO_TEMPLATES, and NEVER. Supported only for WebSocket APIs.<br>WHEN_NO_MATCH passes the request body for unmapped content types through to the integration backend without transformation.<br>NEVER rejects unmapped content types with an HTTP 415 Unsupported Media Type response.<br>WHEN_NO_TEMPLATES allows pass-through when the integration has no content types mapped to templates. However, if there is at least one content type defined, unmapped content types will be rejected with the same HTTP 415 Unsupported Media Type response. |
| `PayloadFormatVersion` | string | no |  | Specifies the format of the payload sent to an integration. Required for HTTP APIs. Supported values for Lambda proxy integrations are 1.0 and 2.0. For all other integrations, 1.0 is the only supported value. To learn more, see [Working with AWS Lambda proxy integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-lambda.html). |
| `RequestParameters` | map<string, string> | no |  | For WebSocket APIs, a key-value map specifying request parameters that are passed from the method request to the backend. The key is an integration request parameter name and the associated value is a method request parameter value or static value that must be enclosed within single quotes and pre-encoded as required by the backend. The method request parameter value must match the pattern of method.request.{location}.{name} , where {location} is querystring, path, or header; and {name} must be a valid and unique method request parameter name.<br>For HTTP API integrations with a specified integrationSubtype, request parameters are a key-value map specifying parameters that are passed to AWS_PROXY integrations. You can provide static values, or map request data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Working with AWS service integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-aws-services.html).<br>For HTTP API integrations, without a specified integrationSubtype request parameters are a key-value map specifying how to transform HTTP requests before sending them to backend integrations. The key should follow the pattern \<action>:\<header\|querystring\|path>.\<location>. The action can be append, overwrite or remove. For values, you can provide static values, or map request data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Transforming API requests and responses](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-parameter-mapping.html). |
| `RequestTemplates` | map<string, string> | no |  | Represents a map of Velocity templates that are applied on the request payload based on the value of the Content-Type header sent by the client. The content type value is the key in this map, and the template (as a String) is the value. Supported only for WebSocket APIs. |
| `ResponseParameters` | map<string, map<string, string>> | no |  | Supported only for HTTP APIs. You use response parameters to transform the HTTP response from a backend integration before returning the response to clients. Specify a key-value map from a selection key to response parameters. The selection key must be a valid HTTP status code within the range of 200-599. Response parameters are a key-value map. The key must match pattern \<action>:\<header>.\<location> or overwrite.statuscode. The action can be append, overwrite or remove. The value can be a static value, or map to response data, stage variables, or context variables that are evaluated at runtime. To learn more, see [Transforming API requests and responses](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-parameter-mapping.html). |
| `TemplateSelectionExpression` | string | no |  | The template selection expression for the integration. Supported only for WebSocket APIs. |
| `TimeoutInMillis` | integer | no | range 50..30000 | Custom timeout between 50 and 29,000 milliseconds for WebSocket APIs and between 50 and 30,000 milliseconds for HTTP APIs. The default timeout is 29 seconds for WebSocket APIs and 30 seconds for HTTP APIs. |
| `TlsConfig` | [TlsConfig](shapes-1.md#tlsconfig) | no |  | The TLS configuration for a private integration. If you specify a TLS configuration, private integration traffic uses the HTTPS protocol. Supported only for HTTP APIs. |

### IntegrationResponse

- Kind: structure
- Represents an integration response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentHandlingStrategy` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | no |  | Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:<br>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.<br>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.<br>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification. |
| `IntegrationResponseId` | string | no |  | The integration response ID. |
| `IntegrationResponseKey` | string | yes |  | The integration response key. |
| `ResponseParameters` | map<string, string> | no |  | A key-value map specifying response parameters that are passed to the method response from the backend. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of method.response.header.{name}, where name is a valid and unique header name. The mapped non-static value must match the pattern of integration.response.header.{name} or integration.response.body.{JSON-expression}, where name is a valid and unique response header name and JSON-expression is a valid JSON expression without the $ prefix. |
| `ResponseTemplates` | map<string, string> | no |  | The collection of response templates for the integration response as a string-to-string map of key-value pairs. Response templates are represented as a key/value map, with a content-type as the key and a template as the value. |
| `TemplateSelectionExpression` | string | no |  | The template selection expressions for the integration response. |

### IntegrationType

- Kind: enum
- Represents an API method integration type.

| Value | Description |
|---|---|
| `AWS` |  |
| `HTTP` |  |
| `MOCK` |  |
| `HTTP_PROXY` |  |
| `AWS_PROXY` |  |

### IpAddressType

- Kind: enum
- The IP address types that can invoke your API or domain name.

| Value | Description |
|---|---|
| `ipv4` |  |
| `dualstack` |  |

### JWTConfiguration

- Kind: structure
- Represents the configuration of a JWT authorizer. Required for the JWT authorizer type. Supported only for HTTP APIs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Audience` | list<string> | no |  | A list of the intended recipients of the JWT. A valid JWT must provide an aud that matches at least one entry in this list. See [RFC 7519](https://tools.ietf.org/html/rfc7519#section-4.1.3). Supported only for HTTP APIs. |
| `Issuer` | string | no |  | The base domain of the identity provider that issues JSON Web Tokens. For example, an Amazon Cognito user pool has the following format: https://cognito-idp.{region}.amazonaws.com/{userPoolId} . Required for the JWT authorizer type. Supported only for HTTP APIs. |

### LoggingLevel

- Kind: enum
- The logging level.

| Value | Description |
|---|---|
| `ERROR` |  |
| `INFO` |  |
| `OFF` |  |

### Model

- Kind: structure
- Represents a data model for an API. Supported only for WebSocket APIs. See [Create Models and Mapping Templates for Request and Response Mappings](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentType` | string | no |  | The content-type for the model, for example, "application/json". |
| `Description` | string | no |  | The description of the model. |
| `ModelId` | string | no |  | The model identifier. |
| `Name` | string | yes |  | The name of the model. Must be alphanumeric. |
| `Schema` | string | no |  | The schema for the model. For application/json models, this should be JSON schema draft 4 model. |

### MutualTlsAuthentication

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TruststoreUri` | string | no |  | An Amazon S3 URL that specifies the truststore for mutual TLS authentication, for example, s3://bucket-name/key-name. The truststore can contain certificates from public or private certificate authorities. To update the truststore, upload a new version to S3, and then update your custom domain name to use the new version. To update the truststore, you must have permissions to access the S3 object. |
| `TruststoreVersion` | string | no |  | The version of the S3 object that contains your truststore. To specify a version, you must have versioning enabled for the S3 bucket. |
| `TruststoreWarnings` | list<string> | no |  | A list of warnings that API Gateway returns while processing your truststore. Invalid certificates produce warnings. Mutual TLS is still enabled, but some clients might not be able to access your API. To resolve warnings, upload a new truststore to S3, and then update you domain name to use the new version. |

### MutualTlsAuthenticationInput

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TruststoreUri` | string | no |  | An Amazon S3 URL that specifies the truststore for mutual TLS authentication, for example, s3://bucket-name/key-name. The truststore can contain certificates from public or private certificate authorities. To update the truststore, upload a new version to S3, and then update your custom domain name to use the new version. To update the truststore, you must have permissions to access the S3 object. |
| `TruststoreVersion` | string | no |  | The version of the S3 object that contains your truststore. To specify a version, you must have versioning enabled for the S3 bucket. |

### None

- Kind: structure
- The none option.

(no members)

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource specified in the request was not found. See the message field for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | Describes the error encountered. |
| `ResourceType` | string | no |  | The resource type. |

### ParameterConstraints

- Kind: structure
- Validation constraints imposed on parameters of a request (path, query string, headers).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Required` | boolean | no |  | Whether or not the parameter is required. |

### PassthroughBehavior

- Kind: enum
- Represents passthrough behavior for an integration response. Supported only for WebSocket APIs.

| Value | Description |
|---|---|
| `WHEN_NO_MATCH` |  |
| `NEVER` |  |
| `WHEN_NO_TEMPLATES` |  |

### PortalContent

- Kind: structure
- Contains the content that is visible to portal consumers including the themes, display names, and description.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the portal. |
| `DisplayName` | string | yes | length 3..255 | The display name for the portal. |
| `Theme` | [PortalTheme](shapes-1.md#portaltheme) | yes |  | The theme for the portal. |

### PortalProductSummary

- Kind: structure
- Represents a portal product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | yes | length 0..1024 | The description. |
| `DisplayName` | string | yes | length 1..255 | The display name of a portal product. |
| `LastModified` | timestamp | yes |  | The timestamp when the portal product was last modified. |
| `PortalProductArn` | string | yes | length 20..2048 | The ARN of a portal product. |
| `PortalProductId` | string | yes | length 10..30; pattern `^[a-z0-9]+$` | The portal product identifier. |
| `Tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |

### PortalSummary

- Kind: structure
- Represents a portal summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Authorization` | [Authorization](shapes-1.md#authorization) | yes |  | The authorization of the portal. |
| `EndpointConfiguration` | [EndpointConfigurationResponse](shapes-1.md#endpointconfigurationresponse) | yes |  | The endpoint configuration of the portal. |
| `IncludedPortalProductArns` | list<string> | yes |  | The ARNs of the portal products included in the portal. |
| `LastModified` | timestamp | yes |  | The timestamp when the portal was last modified. |
| `LastPublished` | timestamp | no |  | The timestamp when the portal was last published. |
| `LastPublishedDescription` | string | no | length 0..1024 | The description of the portal the last time it was published. |
| `PortalArn` | string | yes | length 20..2048 | The ARN of the portal. |
| `PortalContent` | [PortalContent](shapes-1.md#portalcontent) | yes |  | Contains the content that is visible to portal consumers including the themes, display names, and description. |
| `PortalId` | string | yes | length 10..30; pattern `^[a-z0-9]+$` | The portal identifier. |
| `Preview` | [Preview](shapes-1.md#preview) | no |  | Represents the preview endpoint and the any possible error messages during preview generation. |
| `PublishStatus` | [PublishStatus](shapes-1.md#publishstatus) | no |  | The publish status. |
| `RumAppMonitorName` | string | no | length 0..255 | The CloudWatch RUM app monitor name. |
| `StatusException` | [StatusException](shapes-1.md#statusexception) | no |  | The status exception information. |
| `Tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |

### PortalTheme

- Kind: structure
- Defines the theme for a portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomColors` | [CustomColors](shapes-1.md#customcolors) | yes |  | Defines custom color values. |
| `LogoLastUploaded` | timestamp | no |  | The timestamp when the logo was last uploaded. |

### Preview

- Kind: structure
- Contains the preview status and preview URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PreviewStatus` | [PreviewStatus](shapes-1.md#previewstatus) | yes |  | The status of the preview. |
| `PreviewUrl` | string | no |  | The URL of the preview. |
| `StatusException` | [StatusException](shapes-1.md#statusexception) | no |  | The status exception information. |

### PreviewStatus

- Kind: enum
- Represents the preview status.

| Value | Description |
|---|---|
| `PREVIEW_IN_PROGRESS` |  |
| `PREVIEW_FAILED` |  |
| `PREVIEW_READY` |  |

### ProductPageSummaryNoBody

- Kind: structure
- Represents a product page summary without listing any page content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastModified` | timestamp | yes |  | The timestamp when the product page was last modified. |
| `PageTitle` | string | yes | length 1..255 | The page title. |
| `ProductPageArn` | string | yes | length 20..2048 | The ARN of the product page. |
| `ProductPageId` | string | yes | length 10..30; pattern `^[a-z0-9]+$` | The product page identifier. |

### ProductRestEndpointPageSummaryNoBody

- Kind: structure
- A summary of a product REST endpoint page, without providing the page content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | yes | length 1..1024 | The endpoint of the product REST endpoint page. |
| `LastModified` | timestamp | yes |  | The timestamp when the product REST endpoint page was last modified. |
| `OperationName` | string | no | length 1..255 | The operation name of the product REST endpoint. |
| `ProductRestEndpointPageArn` | string | yes | length 20..2048 | The ARN of the product REST endpoint page. |
| `ProductRestEndpointPageId` | string | yes | length 10..30; pattern `^[a-z0-9]+$` | The product REST endpoint page identifier. |
| `RestEndpointIdentifier` | [RestEndpointIdentifier](shapes-1.md#restendpointidentifier) | yes |  | The REST endpoint identifier. |
| `Status` | [Status](shapes-1.md#status) | yes |  | The status. |
| `StatusException` | [StatusException](shapes-1.md#statusexception) | no |  | The status exception information. |
| `TryItState` | [TryItState](shapes-1.md#tryitstate) | yes |  | The try it state of a product REST endpoint page. |

### ProtocolType

- Kind: enum
- Represents a protocol type.

| Value | Description |
|---|---|
| `WEBSOCKET` |  |
| `HTTP` |  |

### PublishStatus

- Kind: enum
- Represents a publish status.

| Value | Description |
|---|---|
| `PUBLISHED` |  |
| `PUBLISH_IN_PROGRESS` |  |
| `PUBLISH_FAILED` |  |
| `DISABLE_IN_PROGRESS` |  |
| `DISABLE_FAILED` |  |
| `DISABLED` |  |

### RestEndpointIdentifier

- Kind: structure
- The REST API endpoint identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentifierParts` | [IdentifierParts](shapes-1.md#identifierparts) | no |  | The identifier parts of the REST endpoint identifier. |

### Route

- Kind: structure
- Represents a route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiGatewayManaged` | boolean | no |  | Specifies whether a route is managed by API Gateway. If you created an API using quick create, the $default route is managed by API Gateway. You can't modify the $default route key. |
| `ApiKeyRequired` | boolean | no |  | Specifies whether an API key is required for this route. Supported only for WebSocket APIs. |
| `AuthorizationScopes` | list<string> | no |  | A list of authorization scopes configured on a route. The scopes are used with a JWT authorizer to authorize the method invocation. The authorization works by matching the route scopes against the scopes parsed from the access token in the incoming request. The method invocation is authorized if any route scope matches a claimed scope in the access token. Otherwise, the invocation is not authorized. When the route scope is configured, the client must provide an access token instead of an identity token for authorization purposes. |
| `AuthorizationType` | [AuthorizationType](shapes-1.md#authorizationtype) | no |  | The authorization type for the route. For WebSocket APIs, valid values are NONE for open access, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda authorizer For HTTP APIs, valid values are NONE for open access, JWT for using JSON Web Tokens, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda authorizer. |
| `AuthorizerId` | string | no |  | The identifier of the Authorizer resource to be associated with this route. The authorizer identifier is generated by API Gateway when you created the authorizer. |
| `ModelSelectionExpression` | string | no |  | The model selection expression for the route. Supported only for WebSocket APIs. |
| `OperationName` | string | no |  | The operation name for the route. |
| `RequestModels` | map<string, string> | no |  | The request models for the route. Supported only for WebSocket APIs. |
| `RequestParameters` | map<string, [ParameterConstraints](shapes-1.md#parameterconstraints)> | no |  | The request parameters for the route. Supported only for WebSocket APIs. |
| `RouteId` | string | no |  | The route ID. |
| `RouteKey` | string | yes |  | The route key for the route. |
| `RouteResponseSelectionExpression` | string | no |  | The route response selection expression for the route. Supported only for WebSocket APIs. |
| `Target` | string | no |  | The target for the route. |

### RouteResponse

- Kind: structure
- Represents a route response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelSelectionExpression` | string | no |  | Represents the model selection expression of a route response. Supported only for WebSocket APIs. |
| `ResponseModels` | map<string, string> | no |  | Represents the response models of a route response. |
| `ResponseParameters` | map<string, [ParameterConstraints](shapes-1.md#parameterconstraints)> | no |  | Represents the response parameters of a route response. |
| `RouteResponseId` | string | no |  | Represents the identifier of a route response. |
| `RouteResponseKey` | string | yes |  | Represents the route response key of a route response. |

### RouteSettings

- Kind: structure
- Represents a collection of route settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataTraceEnabled` | boolean | no |  | Specifies whether (true) or not (false) data trace logging is enabled for this route. This property affects the log entries pushed to Amazon CloudWatch Logs. Supported only for WebSocket APIs. |
| `DetailedMetricsEnabled` | boolean | no |  | Specifies whether detailed metrics are enabled. |
| `LoggingLevel` | [LoggingLevel](shapes-1.md#logginglevel) | no |  | Specifies the logging level for this route: INFO, ERROR, or OFF. This property affects the log entries pushed to Amazon CloudWatch Logs. Supported only for WebSocket APIs. |
| `ThrottlingBurstLimit` | integer | no |  | Specifies the throttling burst limit. |
| `ThrottlingRateLimit` | double | no |  | Specifies the throttling rate limit. |

### RoutingMode

- Kind: enum

| Value | Description |
|---|---|
| `API_MAPPING_ONLY` |  |
| `ROUTING_RULE_ONLY` |  |
| `ROUTING_RULE_THEN_API_MAPPING` |  |

### RoutingRule

- Kind: structure
- Represents a routing rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Actions` | list<[RoutingRuleAction](shapes-1.md#routingruleaction)> | no |  | The routing rule action. |
| `Conditions` | list<[RoutingRuleCondition](shapes-1.md#routingrulecondition)> | no |  | The routing rule condition. |
| `Priority` | integer | no | range 1..1000000 | The routing rule priority. |
| `RoutingRuleArn` | string | no |  | The routing rule ARN. |
| `RoutingRuleId` | string | no |  | The routing rule ID. |

### RoutingRuleAction

- Kind: structure
- The routing rule action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvokeApi` | [RoutingRuleActionInvokeApi](shapes-1.md#routingruleactioninvokeapi) | yes |  |  |

### RoutingRuleActionInvokeApi

- Kind: structure
- Represents an InvokeApi action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiId` | string | yes |  |  |
| `Stage` | string | yes |  |  |
| `StripBasePath` | boolean | no |  | The strip base path setting. |

### RoutingRuleCondition

- Kind: structure
- Represents a routing rule condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchBasePaths` | [RoutingRuleMatchBasePaths](shapes-1.md#routingrulematchbasepaths) | no |  | The base path to be matched. |
| `MatchHeaders` | [RoutingRuleMatchHeaders](shapes-1.md#routingrulematchheaders) | no |  | The headers to be matched. |

### RoutingRuleMatchBasePaths

- Kind: structure
- Represents a MatchBasePaths condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnyOf` | list<string> | yes |  | The string of the case sensitive base path to be matched. |

### RoutingRuleMatchHeaderValue

- Kind: structure
- Represents a MatchHeaderValue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Header` | string | yes |  |  |
| `ValueGlob` | string | yes |  |  |

### RoutingRuleMatchHeaders

- Kind: structure
- Represents a MatchHeaders condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnyOf` | list<[RoutingRuleMatchHeaderValue](shapes-1.md#routingrulematchheadervalue)> | yes |  | The header name and header value glob to be matched. The matchHeaders condition is matched if any of the header name and header value globs are matched. |

### Section

- Kind: structure
- Contains the section name and list of product REST endpoints for a product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductRestEndpointPageArns` | list<string> | yes |  | The ARNs of the product REST endpoint pages in a portal product. |
| `SectionName` | string | yes |  | The section name. |

### SecurityPolicy

- Kind: enum
- The Transport Layer Security (TLS) version of the security policy for this domain name. The valid values are TLS_1_0 and TLS_1_2.

| Value | Description |
|---|---|
| `TLS_1_0` |  |
| `TLS_1_2` |  |

### Stage

- Kind: structure
- Represents an API stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessLogSettings` | [AccessLogSettings](shapes-1.md#accesslogsettings) | no |  | Settings for logging access in this stage. |
| `ApiGatewayManaged` | boolean | no |  | Specifies whether a stage is managed by API Gateway. If you created an API using quick create, the $default stage is managed by API Gateway. You can't modify the $default stage. |
| `AutoDeploy` | boolean | no |  | Specifies whether updates to an API automatically trigger a new deployment. The default value is false. |
| `ClientCertificateId` | string | no |  | The identifier of a client certificate for a Stage. Supported only for WebSocket APIs. |
| `CreatedDate` | timestamp | no |  | The timestamp when the stage was created. |
| `DefaultRouteSettings` | [RouteSettings](shapes-1.md#routesettings) | no |  | Default route settings for the stage. |
| `DeploymentId` | string | no |  | The identifier of the Deployment that the Stage is associated with. Can't be updated if autoDeploy is enabled. |
| `Description` | string | no |  | The description of the stage. |
| `LastDeploymentStatusMessage` | string | no |  | Describes the status of the last deployment of a stage. Supported only for stages with autoDeploy enabled. |
| `LastUpdatedDate` | timestamp | no |  | The timestamp when the stage was last updated. |
| `RouteSettings` | map<string, [RouteSettings](shapes-1.md#routesettings)> | no |  | Route settings for the stage, by routeKey. |
| `StageName` | string | yes |  | The name of the stage. |
| `StageVariables` | map<string, string> | no |  | A map that defines the stage variables for a stage resource. Variable names can have alphanumeric and underscore characters, and the values must match [A-Za-z0-9-.\_~:/?#&=,]+. |
| `Tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |

### Status

- Kind: enum
- The status.

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### StatusException

- Kind: structure
- Represents a StatusException.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Exception` | string | no | length 1..256 | The exception. |
| `Message` | string | no | length 1..2048 | The error message. |

### TlsConfig

- Kind: structure
- The TLS configuration for a private integration. If you specify a TLS configuration, private integration traffic uses the HTTPS protocol. Supported only for HTTP APIs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerNameToVerify` | string | no |  | If you specify a server name, API Gateway uses it to verify the hostname on the integration's certificate. The server name is also included in the TLS handshake to support Server Name Indication (SNI) or virtual hosting. |

### TlsConfigInput

- Kind: structure
- The TLS configuration for a private integration. If you specify a TLS configuration, private integration traffic uses the HTTPS protocol. Supported only for HTTP APIs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerNameToVerify` | string | no |  | If you specify a server name, API Gateway uses it to verify the hostname on the integration's certificate. The server name is also included in the TLS handshake to support Server Name Indication (SNI) or virtual hosting. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- A limit has been exceeded. See the accompanying error message for details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitType` | string | no |  | The limit type. |
| `Message` | string | no |  | Describes the error encountered. |

### TryItState

- Kind: enum
- Represents the try it state for a product REST endpoint page.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### VpcLink

- Kind: structure
- Represents a VPC link.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedDate` | timestamp | no |  | The timestamp when the VPC link was created. |
| `Name` | string | yes |  | The name of the VPC link. |
| `SecurityGroupIds` | list<string> | yes |  | A list of security group IDs for the VPC link. |
| `SubnetIds` | list<string> | yes |  | A list of subnet IDs to include in the VPC link. |
| `Tags` | map<string, string> | no |  | Tags for the VPC link. |
| `VpcLinkId` | string | yes |  | The ID of the VPC link. |
| `VpcLinkStatus` | [VpcLinkStatus](shapes-1.md#vpclinkstatus) | no |  | The status of the VPC link. |
| `VpcLinkStatusMessage` | string | no |  | A message summarizing the cause of the status of the VPC link. |
| `VpcLinkVersion` | [VpcLinkVersion](shapes-1.md#vpclinkversion) | no |  | The version of the VPC link. |

### VpcLinkStatus

- Kind: enum
- The status of the VPC link.

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `FAILED` |  |
| `INACTIVE` |  |

### VpcLinkVersion

- Kind: enum
- The version of the VPC link.

| Value | Description |
|---|---|
| `V2` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
