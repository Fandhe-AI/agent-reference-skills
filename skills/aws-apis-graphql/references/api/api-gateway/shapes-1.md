---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json
---

# Amazon API Gateway data types (api-gateway)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `api-gateway`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json#L32-L42 (shape `AccessAssociationSourceType`, lines 32-42 of the model file, verbatim):

```json
    "com.amazonaws.apigateway#AccessAssociationSourceType": {
      "type": "enum",
      "members": {
        "VPCE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "VPCE"
          }
        }
      }
    },
```

## Options / Props

### AccessAssociationSourceType

- Kind: enum

| Value | Description |
|---|---|
| `VPCE` |  |

### AccessLogSettings

- Kind: structure
- Access log settings, including the access log format and access log destination ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | string | no |  | A single line format of the access logs of data, as specified by selected $context variables. The format must include at least `$context.requestId`. |
| `destinationArn` | string | no |  | The Amazon Resource Name (ARN) of the CloudWatch Logs log group or Kinesis Data Firehose delivery stream to receive access logs. If you specify a Kinesis Data Firehose delivery stream, the stream name must begin with `amazon-apigateway-`. |

### ApiKey

- Kind: structure
- A resource that can be distributed to callers for executing Method resources that require an API key. API keys can be mapped to any Stage on any RestApi, which indicates that the callers with the API key can make requests to that stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The identifier of the API Key. |
| `value` | string | no |  | The value of the API Key. |
| `name` | string | no |  | The name of the API Key. |
| `customerId` | string | no |  | An Amazon Web Services Marketplace customer identifier, when integrating with the Amazon Web Services SaaS Marketplace. |
| `description` | string | no |  | The description of the API Key. |
| `enabled` | boolean | no | model default `false` | Specifies whether the API Key can be used by callers. |
| `createdDate` | timestamp | no |  | The timestamp when the API Key was created. |
| `lastUpdatedDate` | timestamp | no |  | The timestamp when the API Key was last updated. |
| `stageKeys` | list<string> | no |  | A list of Stage resources that are associated with the ApiKey resource. |
| `tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |

### ApiKeySourceType

- Kind: enum

| Value | Description |
|---|---|
| `HEADER` |  |
| `AUTHORIZER` |  |

### ApiKeysFormat

- Kind: enum

| Value | Description |
|---|---|
| `csv` |  |

### ApiStage

- Kind: structure
- API stage name of the associated API stage in a usage plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiId` | string | no |  | API Id of the associated API stage in a usage plan. |
| `stage` | string | no |  | API stage name of the associated API stage in a usage plan. |
| `throttle` | map<string, [ThrottleSettings](shapes-1.md#throttlesettings)> | no |  | Map containing method level throttling information for API stage in a usage plan. |

### ApiStatus

- Kind: enum

| Value | Description |
|---|---|
| `UPDATING` |  |
| `AVAILABLE` |  |
| `PENDING` |  |
| `FAILED` |  |

### Authorizer

- Kind: structure
- Represents an authorization layer for methods. If enabled on a method, API Gateway will activate the authorizer when a client calls the method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The identifier for the authorizer resource. |
| `name` | string | no |  | The name of the authorizer. |
| `type` | [AuthorizerType](shapes-1.md#authorizertype) | no |  | The authorizer type. Valid values are `TOKEN` for a Lambda function using a single authorization token submitted in a custom header, `REQUEST` for a Lambda function using incoming request parameters, `COGNITO_USER_POOLS` for using an Amazon Cognito user pool, and `JWT` for using a native JWT authorizer with the trusted issuers, audiences, and signing algorithms that you declare. |
| `providerARNs` | list<string> | no |  | A list of the Amazon Cognito user pool ARNs for the `COGNITO_USER_POOLS` authorizer. Each element is of this format: `arn:aws:cognito-idp:{region}:{account_id}:userpool/{user_pool_id}`. For a `TOKEN` or `REQUEST` authorizer, this is not defined. This property is not supported for `JWT` authorizers. |
| `authType` | string | no |  | Optional customer-defined field, used in OpenAPI imports and exports without functional impact. |
| `authorizerUri` | string | no |  | Specifies the authorizer's Uniform Resource Identifier (URI). For `TOKEN` or `REQUEST` authorizers, this must be a well-formed Lambda function URI, for example, `arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:{account_id}:function:{lambda_function_name}/invocations`. In general, the URI has this form `arn:aws:apigateway:{region}:lambda:path/{service_api}`, where `{region}` is the same as the region hosting the Lambda function, `path` indicates that the remaining substring in the URI should be treated as the path to the resource, including the initial `/`. For Lambda functions, this is usually of the form `/2015-03-31/functions/[FunctionARN]/invocations`. This property is not supported for `JWT` authorizers. |
| `authorizerCredentials` | string | no |  | Specifies the required credentials as an IAM role for API Gateway to invoke the authorizer. To specify an IAM role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To use resource-based permissions on the Lambda function, specify null. This property is not supported for `JWT` authorizers. |
| `identitySource` | string | no |  | The identity source for which authorization is requested. For a `TOKEN` or `COGNITO_USER_POOLS` authorizer, this is required and specifies the request header mapping expression for the custom header holding the authorization token submitted by the client. For example, if the token header name is `Auth`, the header mapping expression is `method.request.header.Auth`. For the `REQUEST` authorizer, this is required when authorization caching is enabled. The value is a comma-separated string of one or more mapping expressions of the specified request parameters. For example, if an `Auth` header, a `Name` query string parameter are defined as identity sources, this value is `method.request.header.Auth`, `method.request.querystring.Name`. These parameters will be used to derive the authorization caching key and to perform runtime validation of the `REQUEST` authorizer by verifying all of the identity-related request parameters are present, not null and non-empty. Only when this is true does the authorizer invoke the authorizer Lambda function, otherwise, it returns a 401 Unauthorized response without calling the Lambda function. The valid value is a string of comma-separated mapping expressions of the specified request parameters. When the authorization caching is not enabled, this property is optional. For a `JWT` authorizer, this is required and must be a single request-header mapping expression, `method.request.header.<name>`, for example, `method.request.header.Authorization`. Query string parameters are not supported, and there is no default. |
| `identityValidationExpression` | string | no |  | A validation expression for the incoming identity token. For `TOKEN` authorizers, this value is a regular expression. For `COGNITO_USER_POOLS` authorizers, API Gateway will match the `aud` field of the incoming token from the client against the specified regular expression. It will invoke the authorizer's Lambda function when there is a match. Otherwise, it will return a 401 Unauthorized response without calling the Lambda function. The validation expression does not apply to the `REQUEST` or `JWT` authorizer. |
| `authorizerResultTtlInSeconds` | integer | no |  | The TTL in seconds of cached authorizer results. If it equals 0, authorization caching is disabled. If it is greater than 0, API Gateway will cache authorizer responses. If this field is not set, the default value is 300. The maximum value is 3600, or 1 hour. This property is not supported for `JWT` authorizers. |
| `jwtConfiguration` | [JwtConfiguration](shapes-1.md#jwtconfiguration) | no |  | The configuration returned for a JWT authorizer. This field is present only when `type` is `JWT`. |

### AuthorizerType

- Kind: enum
- The authorizer type. Valid values are `TOKEN` for a Lambda function using a single authorization token submitted in a custom header, `REQUEST` for a Lambda function using incoming request parameters, `COGNITO_USER_POOLS` for using an Amazon Cognito user pool, and `JWT` for using a native JWT authorizer with the trusted issuers, audiences, and signing algorithms that you declare.

| Value | Description |
|---|---|
| `TOKEN` |  |
| `REQUEST` |  |
| `COGNITO_USER_POOLS` |  |
| `JWT` |  |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The submitted request is not valid, for example, the input is incomplete or incorrect. See the accompanying error message for details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BasePathMapping

- Kind: structure
- Represents the base path that callers of the API must provide as part of the URL after the domain name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `basePath` | string | no |  | The base path name that callers of the API must provide as part of the URL after the domain name. |
| `restApiId` | string | no |  | The string identifier of the associated RestApi. |
| `stage` | string | no |  | The name of the associated stage. |

### CacheClusterSize

- Kind: enum
- Returns the size of the CacheCluster.

| Value | Description |
|---|---|
| `0.5` |  |
| `1.6` |  |
| `6.1` |  |
| `13.5` |  |
| `28.4` |  |
| `58.2` |  |
| `118` |  |
| `237` |  |

### CacheClusterStatus

- Kind: enum
- Returns the status of the CacheCluster.

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `AVAILABLE` |  |
| `DELETE_IN_PROGRESS` |  |
| `NOT_AVAILABLE` |  |
| `FLUSH_IN_PROGRESS` |  |

### CanarySettings

- Kind: structure
- Configuration settings of a canary deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `percentTraffic` | double | no | model default `0` | The percent (0-100) of traffic diverted to a canary deployment. |
| `deploymentId` | string | no |  | The ID of the canary deployment. |
| `stageVariableOverrides` | map<string, string> | no |  | Stage variables overridden for a canary release deployment, including new stage variables introduced in the canary. These stage variables are represented as a string-to-string map between stage variable names and their values. |
| `useStageCache` | boolean | no | model default `false` | A Boolean flag to indicate whether the canary deployment uses the stage cache or not. |

### ClientCertificate

- Kind: structure
- Represents a client certificate used to configure client-side SSL authentication while sending requests to the integration endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientCertificateId` | string | no |  | The identifier of the client certificate. |
| `description` | string | no |  | The description of the client certificate. |
| `pemEncodedCertificate` | string | no |  | The PEM-encoded public key of the client certificate, which can be used to configure certificate authentication in the integration endpoint . |
| `createdDate` | timestamp | no |  | The timestamp when the client certificate was created. |
| `expirationDate` | timestamp | no |  | The timestamp when the client certificate will expire. |
| `tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request configuration has conflicts. For details, see the accompanying error message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `INTERNET` |  |
| `VPC_LINK` |  |

### ContentHandlingStrategy

- Kind: enum

| Value | Description |
|---|---|
| `CONVERT_TO_BINARY` |  |
| `CONVERT_TO_TEXT` |  |

### Deployment

- Kind: structure
- An immutable representation of a RestApi resource that can be called by users using Stages. A deployment must be associated with a Stage for it to be callable over the Internet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The identifier for the deployment resource. |
| `description` | string | no |  | The description for the deployment resource. |
| `createdDate` | timestamp | no |  | The date and time that the deployment resource was created. |
| `apiSummary` | map<string, map<string, [MethodSnapshot](shapes-1.md#methodsnapshot)>> | no |  | A summary of the RestApi at the date and time that the deployment resource was created. |

### DeploymentCanarySettings

- Kind: structure
- The input configuration for a canary deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `percentTraffic` | double | no | model default `0` | The percentage (0.0-100.0) of traffic routed to the canary deployment. |
| `stageVariableOverrides` | map<string, string> | no |  | A stage variable overrides used for the canary release deployment. They can override existing stage variables or add new stage variables for the canary release deployment. These stage variables are represented as a string-to-string map between stage variable names and their values. |
| `useStageCache` | boolean | no | model default `false` | A Boolean flag to indicate whether the canary release deployment uses the stage cache or not. |

### DocumentationPart

- Kind: structure
- A documentation part for a targeted API entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The DocumentationPart identifier, generated by API Gateway when the `DocumentationPart` is created. |
| `location` | [DocumentationPartLocation](shapes-1.md#documentationpartlocation) | no |  | The location of the API entity to which the documentation applies. Valid fields depend on the targeted API entity type. All the valid location fields are not required. If not explicitly specified, a valid location field is treated as a wildcard and associated documentation content may be inherited by matching entities, unless overridden. |
| `properties` | string | no |  | A content map of API-specific key-value pairs describing the targeted API entity. The map must be encoded as a JSON string, e.g., `"{ \"description\": \"The API does ...\" }"`. Only OpenAPI-compliant documentation-related fields from the properties map are exported and, hence, published as part of the API entity definitions, while the original documentation parts are exported in a OpenAPI extension of `x-amazon-apigateway-documentation`. |

### DocumentationPartLocation

- Kind: structure
- Specifies the target API entity to which the documentation applies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DocumentationPartType](shapes-1.md#documentationparttype) | yes |  | The type of API entity to which the documentation content applies. Valid values are `API`, `AUTHORIZER`, `MODEL`, `RESOURCE`, `METHOD`, `PATH_PARAMETER`, `QUERY_PARAMETER`, `REQUEST_HEADER`, `REQUEST_BODY`, `RESPONSE`, `RESPONSE_HEADER`, and `RESPONSE_BODY`. Content inheritance does not apply to any entity of the `API`, `AUTHORIZER`, `METHOD`, `MODEL`, `REQUEST_BODY`, or `RESOURCE` type. |
| `path` | string | no |  | The URL path of the target. It is a valid field for the API entity types of `RESOURCE`, `METHOD`, `PATH_PARAMETER`, `QUERY_PARAMETER`, `REQUEST_HEADER`, `REQUEST_BODY`, `RESPONSE`, `RESPONSE_HEADER`, and `RESPONSE_BODY`. The default value is `/` for the root resource. When an applicable child entity inherits the content of another entity of the same type with more general specifications of the other `location` attributes, the child entity's `path` attribute must match that of the parent entity as a prefix. |
| `method` | string | no |  | The HTTP verb of a method. It is a valid field for the API entity types of `METHOD`, `PATH_PARAMETER`, `QUERY_PARAMETER`, `REQUEST_HEADER`, `REQUEST_BODY`, `RESPONSE`, `RESPONSE_HEADER`, and `RESPONSE_BODY`. The default value is `*` for any method. When an applicable child entity inherits the content of an entity of the same type with more general specifications of the other `location` attributes, the child entity's `method` attribute must match that of the parent entity exactly. |
| `statusCode` | string | no | pattern `^([1-5]\d\d\|\*\|\s*)$` | The HTTP status code of a response. It is a valid field for the API entity types of `RESPONSE`, `RESPONSE_HEADER`, and `RESPONSE_BODY`. The default value is `*` for any status code. When an applicable child entity inherits the content of an entity of the same type with more general specifications of the other `location` attributes, the child entity's `statusCode` attribute must match that of the parent entity exactly. |
| `name` | string | no |  | The name of the targeted API entity. It is a valid and required field for the API entity types of `AUTHORIZER`, `MODEL`, `PATH_PARAMETER`, `QUERY_PARAMETER`, `REQUEST_HEADER`, `REQUEST_BODY` and `RESPONSE_HEADER`. It is an invalid field for any other entity type. |

### DocumentationPartType

- Kind: enum

| Value | Description |
|---|---|
| `API` |  |
| `AUTHORIZER` |  |
| `MODEL` |  |
| `RESOURCE` |  |
| `METHOD` |  |
| `PATH_PARAMETER` |  |
| `QUERY_PARAMETER` |  |
| `REQUEST_HEADER` |  |
| `REQUEST_BODY` |  |
| `RESPONSE` |  |
| `RESPONSE_HEADER` |  |
| `RESPONSE_BODY` |  |

### DocumentationVersion

- Kind: structure
- A snapshot of the documentation of an API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | no |  | The version identifier of the API documentation snapshot. |
| `createdDate` | timestamp | no |  | The date when the API documentation snapshot is created. |
| `description` | string | no |  | The description of the API documentation snapshot. |

### DomainName

- Kind: structure
- Represents a custom domain name as a user-friendly host name of an API (RestApi).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no |  | The custom domain name as an API host name, for example, `my-api.example.com`. |
| `domainNameId` | string | no |  | The identifier for the domain name resource. Supported only for private custom domain names. |
| `domainNameArn` | string | no |  | The ARN of the domain name. |
| `certificateName` | string | no |  | The name of the certificate that will be used by edge-optimized endpoint or private endpoint for this domain name. |
| `certificateArn` | string | no |  | The reference to an Amazon Web Services-managed certificate that will be used by edge-optimized endpoint or private endpoint for this domain name. Certificate Manager is the only supported source. |
| `certificateUploadDate` | timestamp | no |  | The timestamp when the certificate that was used by edge-optimized endpoint or private endpoint for this domain name was uploaded. |
| `regionalDomainName` | string | no |  | The domain name associated with the regional endpoint for this custom domain name. You set up this association by adding a DNS record that points the custom domain name to this regional domain name. The regional domain name is returned by API Gateway when you create a regional endpoint. |
| `regionalHostedZoneId` | string | no |  | The region-specific Amazon Route 53 Hosted Zone ID of the regional endpoint. For more information, see Set up a Regional Custom Domain Name and Amazon Web Services Regions and Endpoints for API Gateway. |
| `regionalCertificateName` | string | no |  | The name of the certificate that will be used for validating the regional domain name. |
| `regionalCertificateArn` | string | no |  | The reference to an Amazon Web Services-managed certificate that will be used for validating the regional domain name. Certificate Manager is the only supported source. |
| `distributionDomainName` | string | no |  | The domain name of the Amazon CloudFront distribution associated with this custom domain name for an edge-optimized endpoint. You set up this association when adding a DNS record pointing the custom domain name to this distribution name. For more information about CloudFront distributions, see the Amazon CloudFront documentation. |
| `distributionHostedZoneId` | string | no |  | The region-agnostic Amazon Route 53 Hosted Zone ID of the edge-optimized endpoint. The valid value is `Z2FDTNDATAQYW2` for all the regions. For more information, see Set up a Regional Custom Domain Name and Amazon Web Services Regions and Endpoints for API Gateway. |
| `endpointConfiguration` | [EndpointConfiguration](shapes-1.md#endpointconfiguration) | no |  | The endpoint configuration of this DomainName showing the endpoint types and IP address types of the domain name. |
| `domainNameStatus` | [DomainNameStatus](shapes-1.md#domainnamestatus) | no |  | The status of the DomainName migration. The valid values are `AVAILABLE` and `UPDATING`. If the status is `UPDATING`, the domain cannot be modified further until the existing operation is complete. If it is `AVAILABLE`, the domain can be updated. |
| `domainNameStatusMessage` | string | no |  | An optional text message containing detailed information about status of the DomainName migration. |
| `securityPolicy` | [SecurityPolicy](shapes-1.md#securitypolicy) | no |  | The Transport Layer Security (TLS) version + cipher suite for this DomainName. |
| `endpointAccessMode` | [EndpointAccessMode](shapes-1.md#endpointaccessmode) | no |  | The endpoint access mode of the DomainName. |
| `tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |
| `mutualTlsAuthentication` | [MutualTlsAuthentication](shapes-1.md#mutualtlsauthentication) | no |  | The mutual TLS authentication configuration for a custom domain name. If specified, API Gateway performs two-way authentication between the client and the server. Clients must present a trusted certificate to access your API. |
| `ownershipVerificationCertificateArn` | string | no |  | The ARN of the public certificate issued by ACM to validate ownership of your custom domain. Only required when configuring mutual TLS and using an ACM imported or private CA certificate ARN as the regionalCertificateArn. |
| `managementPolicy` | string | no |  | A stringified JSON policy document that applies to the API Gateway Management service for this DomainName. This policy document controls access for access association sources to create domain name access associations with this DomainName. Supported only for private custom domain names. |
| `policy` | string | no |  | A stringified JSON policy document that applies to the `execute-api` service for this DomainName regardless of the caller and Method configuration. Supported only for private custom domain names. |
| `routingMode` | [RoutingMode](shapes-1.md#routingmode) | no |  | The routing mode for this domain name. The routing mode determines how API Gateway sends traffic from your custom domain name to your private APIs. |

### DomainNameAccessAssociation

- Kind: structure
- Represents a domain name access association between an access association source and a private custom domain name. With a domain name access association, an access association source can invoke a private custom domain name while isolated from the public internet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainNameAccessAssociationArn` | string | no |  | The ARN of the domain name access association resource. |
| `domainNameArn` | string | no |  | The ARN of the domain name. |
| `accessAssociationSourceType` | [AccessAssociationSourceType](shapes-1.md#accessassociationsourcetype) | no |  | The type of the domain name access association source. |
| `accessAssociationSource` | string | no |  | The ARN of the domain name access association source. For a VPCE, the ARN must be a VPC endpoint. |
| `tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |

### DomainNameStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `UPDATING` |  |
| `PENDING` |  |
| `PENDING_CERTIFICATE_REIMPORT` |  |
| `PENDING_OWNERSHIP_VERIFICATION` |  |
| `FAILED` |  |

### EndpointAccessMode

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `STRICT` |  |

### EndpointConfiguration

- Kind: structure
- The endpoint configuration to indicate the types of endpoints an API (RestApi) or its custom domain name (DomainName) has and the IP address types that can invoke it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `types` | list<[EndpointType](shapes-1.md#endpointtype)> | no |  | A list of endpoint types of an API (RestApi) or its custom domain name (DomainName). For an edge-optimized API and its custom domain name, the endpoint type is `"EDGE"`. For a regional API and its custom domain name, the endpoint type is `REGIONAL`. For a private API, the endpoint type is `PRIVATE`. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address types that can invoke an API (RestApi) or a DomainName. Use `ipv4` to allow only IPv4 addresses to invoke an API or DomainName, or use `dualstack` to allow both IPv4 and IPv6 addresses to invoke an API or a DomainName. For the `PRIVATE` endpoint type, only `dualstack` is supported. |
| `vpcEndpointIds` | list<string> | no |  | A list of VpcEndpointIds of an API (RestApi) against which to create Route53 ALIASes. It is only supported for `PRIVATE` endpoint type. |

### EndpointType

- Kind: enum
- The endpoint type. The valid values are `EDGE` for edge-optimized API setup, most suitable for mobile applications; `REGIONAL` for regional API endpoint setup, most suitable for calling from Amazon Web Services Region; and `PRIVATE` for private APIs.

| Value | Description |
|---|---|
| `REGIONAL` |  |
| `EDGE` |  |
| `PRIVATE` |  |

### GatewayResponse

- Kind: structure
- A gateway response of a given response type and status code, with optional response parameters and mapping templates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responseType` | [GatewayResponseType](shapes-1.md#gatewayresponsetype) | no |  | The response type of the associated GatewayResponse. |
| `statusCode` | string | no | pattern `^[1-5]\d\d$` | The HTTP status code for this GatewayResponse. |
| `responseParameters` | map<string, string> | no |  | Response parameters (paths, query strings and headers) of the GatewayResponse as a string-to-string map of key-value pairs. |
| `responseTemplates` | map<string, string> | no |  | Response templates of the GatewayResponse as a string-to-string map of key-value pairs. |
| `defaultResponse` | boolean | no | model default `false` | A Boolean flag to indicate whether this GatewayResponse is the default gateway response (`true`) or not (`false`). A default gateway response is one generated by API Gateway without any customization by an API developer. |

### GatewayResponseType

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT_4XX` |  |
| `DEFAULT_5XX` |  |
| `RESOURCE_NOT_FOUND` |  |
| `UNAUTHORIZED` |  |
| `INVALID_API_KEY` |  |
| `ACCESS_DENIED` |  |
| `AUTHORIZER_FAILURE` |  |
| `AUTHORIZER_CONFIGURATION_ERROR` |  |
| `INVALID_SIGNATURE` |  |
| `EXPIRED_TOKEN` |  |
| `MISSING_AUTHENTICATION_TOKEN` |  |
| `INTEGRATION_FAILURE` |  |
| `INTEGRATION_TIMEOUT` |  |
| `API_CONFIGURATION_ERROR` |  |
| `UNSUPPORTED_MEDIA_TYPE` |  |
| `BAD_REQUEST_PARAMETERS` |  |
| `BAD_REQUEST_BODY` |  |
| `REQUEST_TOO_LARGE` |  |
| `THROTTLED` |  |
| `QUOTA_EXCEEDED` |  |
| `WAF_FILTERED` |  |

### Integration

- Kind: structure
- Represents an `HTTP`, `HTTP_PROXY`, `AWS`, `AWS_PROXY`, or Mock integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [IntegrationType](shapes-1.md#integrationtype) | no |  | Specifies an API method integration type. The valid value is one of the following:<br>For the HTTP and HTTP proxy integrations, each integration can specify a protocol (`http/https`), port and path. Standard 80 and 443 ports are supported as well as custom ports above 1024. An HTTP or HTTP proxy integration with a `connectionType` of `VPC_LINK` is referred to as a private integration and uses a VpcLink to connect API Gateway to a network load balancer of a VPC. |
| `httpMethod` | string | no |  | Specifies the integration's HTTP method type. For the Type property, if you specify `MOCK`, this property is optional. For Lambda integrations, you must set the integration method to `POST`. For all other types, you must specify this property. |
| `uri` | string | no |  | Specifies Uniform Resource Identifier (URI) of the integration endpoint.<br>For `HTTP` or `HTTP_PROXY` integrations, the URI must be a fully formed, encoded HTTP(S) URL according to the RFC-3986 specification for standard integrations. If `connectionType` is `VPC_LINK` specify the Network Load Balancer DNS name. For `AWS` or `AWS_PROXY` integrations, the URI is of the form `arn:aws:apigateway:{region}:{subdomain.service\|service}:path\|action/{service_api}`. Here, {Region} is the API Gateway region (e.g., us-east-1); {service} is the name of the integrated Amazon Web Services service (e.g., s3); and {subdomain} is a designated subdomain supported by certain Amazon Web Services service for fast host-name lookup. action can be used for an Amazon Web Services service action-based API, using an Action={name}&{p1}={v1}&p2={v2}... query string. The ensuing {service_api} refers to a supported action {name} plus any required input parameters. Alternatively, path can be used for an Amazon Web Services service path-based API. The ensuing service_api refers to the path to an Amazon Web Services service resource, including the region of the integrated Amazon Web Services service, if applicable. For example, for integration with the S3 API of GetObject, the uri can be either `arn:aws:apigateway:us-west-2:s3:action/GetObject&Bucket={bucket}&Key={key}` or `arn:aws:apigateway:us-west-2:s3:path/{bucket}/{key}` |
| `connectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The type of the network connection to the integration endpoint. The valid value is `INTERNET` for connections through the public routable internet or `VPC_LINK` for private connections between API Gateway and a network load balancer in a VPC. The default value is `INTERNET`. |
| `connectionId` | string | no |  | The ID of the VpcLink used for the integration when `connectionType=VPC_LINK` and undefined, otherwise. |
| `credentials` | string | no |  | Specifies the credentials required for the integration, if any. For Amazon Web Services integrations, three options are available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify the string `arn:aws:iam::*:user/*`. To use resource-based permissions on supported Amazon Web Services services, specify null. |
| `requestParameters` | map<string, string> | no |  | A key-value map specifying request parameters that are passed from the method request to the back end. The key is an integration request parameter name and the associated value is a method request parameter value or static value that must be enclosed within single quotes and pre-encoded as required by the back end. The method request parameter value must match the pattern of `method.request.{location}.{name}`, where `location` is `querystring`, `path`, or `header` and `name` must be a valid and unique method request parameter name. |
| `requestTemplates` | map<string, string> | no |  | Represents a map of Velocity templates that are applied on the request payload based on the value of the Content-Type header sent by the client. The content type value is the key in this map, and the template (as a String) is the value. |
| `passthroughBehavior` | string | no |  | Specifies how the method request body of an unmapped content type will be passed through the integration request to the back end without transformation. A content type is unmapped if no mapping template is defined in the integration or the content type does not match any of the mapped content types, as specified in `requestTemplates`. The valid value is one of the following: `WHEN_NO_MATCH`: passes the method request body through the integration request to the back end without transformation when the method request content type does not match any content type associated with the mapping templates defined in the integration request. `WHEN_NO_TEMPLATES`: passes the method request body through the integration request to the back end without transformation when no mapping template is defined in the integration request. If a template is defined when this option is selected, the method request of an unmapped content-type will be rejected with an HTTP 415 Unsupported Media Type response. `NEVER`: rejects the method request with an HTTP 415 Unsupported Media Type response when either the method request content type does not match any content type associated with the mapping templates defined in the integration request or no mapping template is defined in the integration request. |
| `contentHandling` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | no |  | Specifies how to handle request payload content type conversions. Supported values are `CONVERT_TO_BINARY` and `CONVERT_TO_TEXT`, with the following behaviors:<br>If this property is not defined, the request payload will be passed through from the method request to integration request without modification, provided that the `passthroughBehavior` is configured to support payload pass-through. |
| `timeoutInMillis` | integer | no | model default `0` | Custom timeout between 50 and 29,000 milliseconds. The default value is 29,000 milliseconds or 29 seconds. You can increase the default value to longer than 29 seconds for Regional or private APIs only. |
| `cacheNamespace` | string | no |  | Specifies a group of related cached parameters. By default, API Gateway uses the resource ID as the `cacheNamespace`. You can specify the same `cacheNamespace` across resources to return the same cached data for requests to different resources. |
| `cacheKeyParameters` | list<string> | no |  | A list of request parameters whose values API Gateway caches. To be valid values for `cacheKeyParameters`, these parameters must also be specified for Method `requestParameters`. |
| `integrationResponses` | map<string, [IntegrationResponse](shapes-1.md#integrationresponse)> | no |  | Specifies the integration's responses. |
| `tlsConfig` | [TlsConfig](shapes-1.md#tlsconfig) | no |  | Specifies the TLS configuration for an integration. |
| `responseTransferMode` | [ResponseTransferMode](shapes-1.md#responsetransfermode) | no |  | The response transfer mode of the integration. |
| `integrationTarget` | string | no |  | The ALB or NLB ARN to send the request to. |

### IntegrationResponse

- Kind: structure
- Represents an integration response. The status code must map to an existing MethodResponse, and parameters and templates can be used to transform the back-end response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | no | pattern `^[1-5]\d\d$` | Specifies the status code that is used to map the integration response to an existing MethodResponse. |
| `selectionPattern` | string | no |  | Specifies the regular expression (regex) pattern used to choose an integration response based on the response from the back end. For example, if the success response returns nothing and the error response returns some string, you could use the `.+` regex to match error response. However, make sure that the error response does not contain any newline (`\n`) character in such cases. If the back end is an Lambda function, the Lambda function error header is matched. For all other HTTP and Amazon Web Services back ends, the HTTP status code is matched. |
| `responseParameters` | map<string, string> | no |  | A key-value map specifying response parameters that are passed to the method response from the back end. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of `method.response.header.{name}`, where `name` is a valid and unique header name. The mapped non-static value must match the pattern of `integration.response.header.{name}` or `integration.response.body.{JSON-expression}`, where `name` is a valid and unique response header name and `JSON-expression` is a valid JSON expression without the `$` prefix. |
| `responseTemplates` | map<string, string> | no |  | Specifies the templates used to transform the integration response body. Response templates are represented as a key/value map, with a content-type as the key and a template as the value. |
| `contentHandling` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | no |  | Specifies how to handle response payload content type conversions. Supported values are `CONVERT_TO_BINARY` and `CONVERT_TO_TEXT`, with the following behaviors:<br>If this property is not defined, the response payload will be passed through from the integration response to the method response without modification. |

### IntegrationType

- Kind: enum
- The integration type. The valid value is `HTTP` for integrating an API method with an HTTP backend; `AWS` with any Amazon Web Services service endpoints; `MOCK` for testing without actually invoking the backend; `HTTP_PROXY` for integrating with the HTTP proxy integration; `AWS_PROXY` for integrating with the Lambda proxy integration.

| Value | Description |
|---|---|
| `HTTP` |  |
| `AWS` |  |
| `MOCK` |  |
| `HTTP_PROXY` |  |
| `AWS_PROXY` |  |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `dualstack` |  |

### JwtAdditionalClaim

- Kind: structure
- An additional claim rule for an issuer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `claimName` | string | yes |  | The name of the claim to check. The value cannot be empty and cannot be `iss`, `aud`, `exp`, `nbf`, `iat`, `scope`, or `scp`. |
| `format` | [JwtClaimFormat](shapes-1.md#jwtclaimformat) | yes |  | The format of the claim value. The only valid value is `SINGLE_STRING`. |
| `required` | boolean | no | model default `false` | Specifies whether the claim must be present in the token. Defaults to `false`. When `true`, the token must contain the claim. |
| `expectedValues` | list<string> | no |  | The accepted value for the claim. The value cannot be empty. When a value is specified, the claim must match it exactly, and the match is case-sensitive. When no value is specified, the claim only has to be present. |

### JwtClaimFormat

- Kind: enum
- The format of an additional claim value. The only valid value is `SINGLE_STRING`.

| Value | Description |
|---|---|
| `SINGLE_STRING` |  |

### JwtConfiguration

- Kind: structure
- The JWT configuration returned for a JWT authorizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuers` | list<[JwtIssuer](shapes-1.md#jwtissuer)> | no |  | The trusted issuers configured for the authorizer. |
| `defaultAlgorithms` | list<[JwtSigningAlgorithm](shapes-1.md#jwtsigningalgorithm)> | no |  | The signing algorithms configured for the authorizer. |

### JwtConfigurationInput

- Kind: structure
- The JWT configuration supplied for a JWT authorizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuers` | list<[JwtIssuerInput](shapes-1.md#jwtissuerinput)> | yes |  | The issuers that the authorizer trusts. Issuer URLs must be unique. |
| `defaultAlgorithms` | list<[JwtSigningAlgorithm](shapes-1.md#jwtsigningalgorithm)> | yes |  | The signing algorithms that the authorizer accepts, applied to every issuer. Valid values are `RS256`, `RS384`, `RS512`, `ES256`, `ES384`, and `ES512`. |

### JwtIssuer

- Kind: structure
- A trusted issuer in the returned JWT configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuer` | string | no |  | The OpenID Connect (OIDC) issuer URL. |
| `audiences` | list<string> | no |  | The audiences that the issuer can issue tokens for. |
| `additionalClaims` | list<[JwtAdditionalClaim](shapes-1.md#jwtadditionalclaim)> | no |  | The additional claim rules configured for this issuer. |
| `jwksUri` | string | no |  | The JSON Web Key Set (JWKS) URI that API Gateway resolved from the issuer's OpenID Connect discovery document. This value is read-only and cannot be set. |

### JwtIssuerInput

- Kind: structure
- A trusted issuer in the JWT configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuer` | string | yes |  | The OpenID Connect (OIDC) issuer URL. The value must be an absolute `https` URL that includes a host and has no user information, query, or fragment. It must exactly match the `iss` claim of the token, and the issuer's OIDC discovery document must name this exact issuer. |
| `audiences` | list<string> | yes |  | The audiences that the issuer can issue tokens for. None can be empty. The token's `aud` claim must contain at least one of these values. |
| `additionalClaims` | list<[JwtAdditionalClaim](shapes-1.md#jwtadditionalclaim)> | no |  | The additional claim rules for this issuer. Claim names must be unique within the issuer. |

### JwtSigningAlgorithm

- Kind: enum
- A JSON Web Signature (JWS) signing algorithm. Valid values are `RS256`, `RS384`, `RS512`, `ES256`, `ES384`, and `ES512`. HMAC (`HS256`, `HS384`, `HS512`) and `none` are not valid values.

| Value | Description |
|---|---|
| `RS256` |  |
| `RS384` |  |
| `RS512` |  |
| `ES256` |  |
| `ES384` |  |
| `ES512` |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- The request exceeded the rate limit. Retry after the specified time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryAfterSeconds` | string | no |  |  |
| `message` | string | no |  |  |

### LocationStatusType

- Kind: enum

| Value | Description |
|---|---|
| `DOCUMENTED` |  |
| `UNDOCUMENTED` |  |

### Method

- Kind: structure
- Represents a client-facing interface by which the client calls the API to access back-end resources. A Method resource is integrated with an Integration resource. Both consist of a request and one or more responses. The method request takes the client input that is passed to the back end through the integration request. A method response returns the output from the back end to the client through an integration response. A method request is embodied in a Method resource, whereas an integration request is embodied in an Integration resource. On the other hand, a method response is represented by a MethodResponse resource, whereas an integration response is represented by an IntegrationResponse resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `httpMethod` | string | no |  | The method's HTTP verb. |
| `authorizationType` | string | no |  | The method's authorization type. Valid values are `NONE` for open access, `AWS_IAM` for using Amazon Web Services IAM permissions, `CUSTOM` for using a custom authorizer, `COGNITO_USER_POOLS` for using a Cognito user pool, or `JWT` for using a JWT authorizer. |
| `authorizerId` | string | no |  | The identifier of an Authorizer to use on this method. The `authorizationType` must be `CUSTOM`. |
| `apiKeyRequired` | boolean | no |  | A boolean flag specifying whether a valid ApiKey is required to invoke this method. |
| `requestValidatorId` | string | no |  | The identifier of a RequestValidator for request validation. |
| `operationName` | string | no |  | A human-friendly operation identifier for the method. For example, you can assign the `operationName` of `ListPets` for the `GET /pets` method in the `PetStore` example. |
| `requestParameters` | map<string, boolean> | no |  | A key-value map defining required or optional method request parameters that can be accepted by API Gateway. A key is a method request parameter name matching the pattern of `method.request.{location}.{name}`, where `location` is `querystring`, `path`, or `header` and `name` is a valid and unique parameter name. The value associated with the key is a Boolean flag indicating whether the parameter is required (`true`) or optional (`false`). The method request parameter names defined here are available in Integration to be mapped to integration request parameters or templates. |
| `requestModels` | map<string, string> | no |  | A key-value map specifying data schemas, represented by Model resources, (as the mapped value) of the request payloads of given content types (as the mapping key). |
| `methodResponses` | map<string, [MethodResponse](shapes-1.md#methodresponse)> | no |  | Gets a method response associated with a given HTTP status code. |
| `methodIntegration` | [Integration](shapes-1.md#integration) | no |  | Gets the method's integration responsible for passing the client-submitted request to the back end and performing necessary transformations to make the request compliant with the back end. |
| `authorizationScopes` | list<string> | no |  | A list of authorization scopes configured on the method. The scopes are used with a `COGNITO_USER_POOLS` authorizer to authorize the method invocation. The authorization works by matching the method scopes against the scopes parsed from the access token in the incoming request. The method invocation is authorized if any method scopes matches a claimed scope in the access token. Otherwise, the invocation is not authorized. When the method scope is configured, the client must provide an access token instead of an identity token for authorization purposes. The scopes are also used with a `JWT` authorizer. When scopes are configured, the `scope` (or `scp`) claim of the token must contain at least one of the configured scopes. |

### MethodResponse

- Kind: structure
- Represents a method response of a given HTTP status code returned to the client. The method response is passed from the back end through the associated integration response that can be transformed using a mapping template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | no | pattern `^[1-5]\d\d$` | The method response's status code. |
| `responseParameters` | map<string, boolean> | no |  | A key-value map specifying required or optional response parameters that API Gateway can send back to the caller. A key defines a method response header and the value specifies whether the associated method response header is required or not. The expression of the key must match the pattern `method.response.header.{name}`, where `name` is a valid and unique header name. API Gateway passes certain integration response data to the method response headers specified here according to the mapping you prescribe in the API's IntegrationResponse. The integration response data that can be mapped include an integration response header expressed in `integration.response.header.{name}`, a static value enclosed within a pair of single quotes (e.g., `'application/json'`), or a JSON expression from the back-end response payload in the form of `integration.response.body.{JSON-expression}`, where `JSON-expression` is a valid JSON expression without the `$` prefix.) |
| `responseModels` | map<string, string> | no |  | Specifies the Model resources used for the response's content-type. Response models are represented as a key/value map, with a content-type as the key and a Model name as the value. |

### MethodSetting

- Kind: structure
- Specifies the method setting properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricsEnabled` | boolean | no | model default `false` | Specifies whether Amazon CloudWatch metrics are enabled for this method. |
| `loggingLevel` | string | no |  | Specifies the logging level for this method, which affects the log entries pushed to Amazon CloudWatch Logs. Valid values are `OFF`, `ERROR`, and `INFO`. Choose `ERROR` to write only error-level entries to CloudWatch Logs, or choose `INFO` to include all `ERROR` events as well as extra informational events. |
| `dataTraceEnabled` | boolean | no | model default `false` | Specifies whether data trace logging is enabled for this method, which affects the log entries pushed to Amazon CloudWatch Logs. This can be useful to troubleshoot APIs, but can result in logging sensitive data. We recommend that you don't enable this option for production APIs. |
| `throttlingBurstLimit` | integer | no | model default `0` | Specifies the throttling burst limit. |
| `throttlingRateLimit` | double | no | model default `0` | Specifies the throttling rate limit. |
| `cachingEnabled` | boolean | no | model default `false` | Specifies whether responses should be cached and returned for requests. A cache cluster must be enabled on the stage for responses to be cached. |
| `cacheTtlInSeconds` | integer | no | model default `0` | Specifies the time to live (TTL), in seconds, for cached responses. The higher the TTL, the longer the response will be cached. |
| `cacheDataEncrypted` | boolean | no | model default `false` | Specifies whether the cached responses are encrypted. |
| `requireAuthorizationForCacheControl` | boolean | no | model default `false` | Specifies whether authorization is required for a cache invalidation request. |
| `unauthorizedCacheControlHeaderStrategy` | [UnauthorizedCacheControlHeaderStrategy](shapes-1.md#unauthorizedcachecontrolheaderstrategy) | no |  | Specifies how to handle unauthorized requests for cache invalidation. |

### MethodSnapshot

- Kind: structure
- Represents a summary of a Method resource, given a particular date and time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationType` | string | no |  | The method's authorization type. Valid values are `NONE` for open access, `AWS_IAM` for using Amazon Web Services IAM permissions, `CUSTOM` for using a custom authorizer, or `COGNITO_USER_POOLS` for using a Cognito user pool. |
| `apiKeyRequired` | boolean | no | model default `false` | Specifies whether the method requires a valid ApiKey. |

### Model

- Kind: structure
- Represents the data structure of a method's request or response payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The identifier for the model resource. |
| `name` | string | no |  | The name of the model. Must be an alphanumeric string. |
| `description` | string | no |  | The description of the model. |
| `schema` | string | no |  | The schema for the model. For `application/json` models, this should be JSON schema draft 4 model. Do not include "\*/" characters in the description of any properties because such "\*/" characters may be interpreted as the closing marker for comments in some languages, such as Java or JavaScript, causing the installation of your API's SDK generated by API Gateway to fail. |
| `contentType` | string | no |  | The content-type for the model. |

### MutualTlsAuthentication

- Kind: structure
- The mutual TLS authentication configuration for a custom domain name. If specified, API Gateway performs two-way authentication between the client and the server. Clients must present a trusted certificate to access your API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `truststoreUri` | string | no |  | An Amazon S3 URL that specifies the truststore for mutual TLS authentication, for example `s3://bucket-name/key-name`. The truststore can contain certificates from public or private certificate authorities. To update the truststore, upload a new version to S3, and then update your custom domain name to use the new version. To update the truststore, you must have permissions to access the S3 object. |
| `truststoreVersion` | string | no |  | The version of the S3 object that contains your truststore. To specify a version, you must have versioning enabled for the S3 bucket. |
| `truststoreWarnings` | list<string> | no |  | A list of warnings that API Gateway returns while processing your truststore. Invalid certificates produce warnings. Mutual TLS is still enabled, but some clients might not be able to access your API. To resolve warnings, upload a new truststore to S3, and then update you domain name to use the new version. |

### MutualTlsAuthenticationInput

- Kind: structure
- The mutual TLS authentication configuration for a custom domain name. If specified, API Gateway performs two-way authentication between the client and the server. Clients must present a trusted certificate to access your API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `truststoreUri` | string | no |  | An Amazon S3 URL that specifies the truststore for mutual TLS authentication, for example `s3://bucket-name/key-name`. The truststore can contain certificates from public or private certificate authorities. To update the truststore, upload a new version to S3, and then update your custom domain name to use the new version. To update the truststore, you must have permissions to access the S3 object. |
| `truststoreVersion` | string | no |  | The version of the S3 object that contains your truststore. To specify a version, you must have versioning enabled for the S3 bucket |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource is not found. Make sure that the request URI is correct.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Op

- Kind: enum

| Value | Description |
|---|---|
| `add` |  |
| `remove` |  |
| `replace` |  |
| `move` |  |
| `copy` |  |
| `test` |  |

### PatchOperation

- Kind: structure
- For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `op` | [Op](shapes-1.md#op) | no |  | An update operation to be performed with this PATCH request. The valid value can be add, remove, replace or copy. Not all valid operations are supported for a given resource. Support of the operations depends on specific operational contexts. Attempts to apply an unsupported operation on a resource will return an error message.. |
| `path` | string | no |  | The op operation's target, as identified by a JSON Pointer value that references a location within the targeted resource. For example, if the target resource has an updateable property of {"name":"value"}, the path for this property is /name. If the name property value is a JSON object (e.g., {"name": {"child/name": "child-value"}}), the path for the child/name property will be /name/child~1name. Any slash ("/") character appearing in path names must be escaped with "~1", as shown in the example above. Each op operation can have only one path associated with it. |
| `value` | string | no |  | The new target value of the update operation. It is applicable for the add or replace operation. When using CLI to update a property of a JSON value, enclose the JSON object with a pair of single quotes in a Linux shell, e.g., '{"a": ...}'. |
| `from` | string | no |  | The copy update operation's source as identified by a JSON-Pointer value referencing the location within the targeted resource to copy the value from. For example, to promote a canary deployment, you copy the canary deployment ID to the affiliated deployment ID by calling a PATCH request on a Stage resource with "op":"copy", "from":"/canarySettings/deploymentId" and "path":"/deploymentId". |

### PutMode

- Kind: enum

| Value | Description |
|---|---|
| `merge` |  |
| `overwrite` |  |

### QuotaPeriodType

- Kind: enum

| Value | Description |
|---|---|
| `DAY` |  |
| `WEEK` |  |
| `MONTH` |  |

### QuotaSettings

- Kind: structure
- Quotas configured for a usage plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `limit` | integer | no | model default `0` | The target maximum number of requests that can be made in a given time period. |
| `offset` | integer | no | model default `0` | The number of requests subtracted from the given limit in the initial time period. |
| `period` | [QuotaPeriodType](shapes-1.md#quotaperiodtype) | no |  | The time period in which the limit applies. Valid values are "DAY", "WEEK" or "MONTH". |

### RequestValidator

- Kind: structure
- A set of validation rules for incoming Method requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The identifier of this RequestValidator. |
| `name` | string | no |  | The name of this RequestValidator |
| `validateRequestBody` | boolean | no | model default `false` | A Boolean flag to indicate whether to validate a request body according to the configured Model schema. |
| `validateRequestParameters` | boolean | no | model default `false` | A Boolean flag to indicate whether to validate request parameters (`true`) or not (`false`). |

### Resource

- Kind: structure
- Represents an API resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The resource's identifier. |
| `parentId` | string | no |  | The parent resource's identifier. |
| `pathPart` | string | no |  | The last path segment for this resource. |
| `path` | string | no |  | The full path for this resource. |
| `resourceMethods` | map<string, [Method](shapes-1.md#method)> | no |  | Gets an API resource's method of a given HTTP verb. |

### ResourceOwner

- Kind: enum

| Value | Description |
|---|---|
| `SELF` |  |
| `OTHER_ACCOUNTS` |  |

### ResponseTransferMode

- Kind: enum

| Value | Description |
|---|---|
| `BUFFERED` |  |
| `STREAM` |  |

### RestApi

- Kind: structure
- Represents a REST API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The API's identifier. This identifier is unique across all of your APIs in API Gateway. |
| `name` | string | no |  | The API's name. |
| `description` | string | no |  | The API's description. |
| `createdDate` | timestamp | no |  | The timestamp when the API was created. |
| `version` | string | no |  | A version identifier for the API. |
| `warnings` | list<string> | no |  | The warning messages reported when `failonwarnings` is turned on during API import. |
| `binaryMediaTypes` | list<string> | no |  | The list of binary media types supported by the RestApi. By default, the RestApi supports only UTF-8-encoded text payloads. |
| `minimumCompressionSize` | integer | no |  | A nullable integer that is used to enable compression (with non-negative between 0 and 10485760 (10M) bytes, inclusive) or disable compression (with a null value) on an API. When compression is enabled, compression or decompression is not applied on the payload if the payload size is smaller than this value. Setting it to zero allows compression for any payload size. |
| `apiKeySource` | [ApiKeySourceType](shapes-1.md#apikeysourcetype) | no |  | The source of the API key for metering requests according to a usage plan. Valid values are: >`HEADER` to read the API key from the `X-API-Key` header of a request. `AUTHORIZER` to read the API key from the `UsageIdentifierKey` from a custom authorizer. |
| `endpointConfiguration` | [EndpointConfiguration](shapes-1.md#endpointconfiguration) | no |  | The endpoint configuration of this RestApi showing the endpoint types and IP address types of the API. |
| `policy` | string | no |  | A stringified JSON policy document that applies to this RestApi regardless of the caller and Method configuration. |
| `tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |
| `disableExecuteApiEndpoint` | boolean | no | model default `false` | Specifies whether clients can invoke your API by using the default `execute-api` endpoint. By default, clients can invoke your API with the default `https://{api_id}.execute-api.{region}.amazonaws.com` endpoint. To require that clients use a custom domain name to invoke your API, disable the default endpoint. |
| `rootResourceId` | string | no |  | The API's root resource ID. |
| `securityPolicy` | [SecurityPolicy](shapes-1.md#securitypolicy) | no |  | The Transport Layer Security (TLS) version + cipher suite for this RestApi. |
| `endpointAccessMode` | [EndpointAccessMode](shapes-1.md#endpointaccessmode) | no |  | The endpoint access mode of the RestApi. |
| `apiStatus` | [ApiStatus](shapes-1.md#apistatus) | no |  | The ApiStatus of the RestApi. |
| `apiStatusMessage` | string | no |  | The status message of the RestApi. When the status message is `UPDATING` you can still invoke it. |

### RoutingMode

- Kind: enum

| Value | Description |
|---|---|
| `BASE_PATH_MAPPING_ONLY` |  |
| `ROUTING_RULE_ONLY` |  |
| `ROUTING_RULE_THEN_BASE_PATH_MAPPING` |  |

### SdkConfigurationProperty

- Kind: structure
- A configuration property of an SDK type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of a an SdkType configuration property. |
| `friendlyName` | string | no |  | The user-friendly name of an SdkType configuration property. |
| `description` | string | no |  | The description of an SdkType configuration property. |
| `required` | boolean | no | model default `false` | A boolean flag of an SdkType configuration property to indicate if the associated SDK configuration property is required (`true`) or not (`false`). |
| `defaultValue` | string | no |  | The default value of an SdkType configuration property. |

### SdkType

- Kind: structure
- A type of SDK that API Gateway can generate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The identifier of an SdkType instance. |
| `friendlyName` | string | no |  | The user-friendly name of an SdkType instance. |
| `description` | string | no |  | The description of an SdkType. |
| `configurationProperties` | list<[SdkConfigurationProperty](shapes-1.md#sdkconfigurationproperty)> | no |  | A list of configuration properties of an SdkType. |

### SecurityPolicy

- Kind: enum

| Value | Description |
|---|---|
| `TLS_1_0` |  |
| `TLS_1_2` |  |
| `SecurityPolicy_TLS13_1_3_2025_09` |  |
| `SecurityPolicy_TLS13_1_3_FIPS_2025_09` |  |
| `SecurityPolicy_TLS13_1_2_PFS_PQ_2025_09` |  |
| `SecurityPolicy_TLS13_1_2_FIPS_PQ_2025_09` |  |
| `SecurityPolicy_TLS13_1_2_FIPS_PFS_PQ_2025_09` |  |
| `SecurityPolicy_TLS13_1_2_Ext2_PQ_2025_09` |  |
| `SecurityPolicy_TLS13_1_2_Ext2_FIPS_PQ_2025_09` |  |
| `SecurityPolicy_TLS13_1_2_PQ_2025_09` |  |
| `SecurityPolicy_TLS13_1_2_2021_06` |  |
| `SecurityPolicy_TLS13_2025_EDGE` |  |
| `SecurityPolicy_TLS12_PFS_2025_EDGE` |  |
| `SecurityPolicy_TLS12_2018_EDGE` |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The requested service is not available. For details see the accompanying error message. Retry after the specified time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryAfterSeconds` | string | no |  |  |
| `message` | string | no |  |  |

### Stage

- Kind: structure
- Represents a unique identifier for a version of a deployed RestApi that is callable by users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The identifier of the Deployment that the stage points to. |
| `clientCertificateId` | string | no |  | The identifier of a client certificate for an API stage. |
| `stageName` | string | no |  | The name of the stage is the first path segment in the Uniform Resource Identifier (URI) of a call to API Gateway. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |
| `description` | string | no |  | The stage's description. |
| `cacheClusterEnabled` | boolean | no | model default `false` | Specifies whether a cache cluster is enabled for the stage. To activate a method-level cache, set `CachingEnabled` to `true` for a method. |
| `cacheClusterSize` | [CacheClusterSize](shapes-1.md#cacheclustersize) | no |  | The stage's cache capacity in GB. For more information about choosing a cache size, see [Enabling API caching to enhance responsiveness](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html). |
| `cacheClusterStatus` | [CacheClusterStatus](shapes-1.md#cacheclusterstatus) | no |  | The status of the cache cluster for the stage, if enabled. |
| `methodSettings` | map<string, [MethodSetting](shapes-1.md#methodsetting)> | no |  | A map that defines the method settings for a Stage resource. Keys (designated as `/{method_setting_key` below) are method paths defined as `{resource_path}/{http_method}` for an individual method override, or `/*/*` for overriding all methods in the stage. |
| `variables` | map<string, string> | no |  | A map that defines the stage variables for a Stage resource. Variable names can have alphanumeric and underscore characters, and the values must match `[A-Za-z0-9-._~:/?#&=,]+`. |
| `documentationVersion` | string | no |  | The version of the associated API documentation. |
| `accessLogSettings` | [AccessLogSettings](shapes-1.md#accesslogsettings) | no |  | Settings for logging access in this stage. |
| `canarySettings` | [CanarySettings](shapes-1.md#canarysettings) | no |  | Settings for the canary deployment in this stage. |
| `tracingEnabled` | boolean | no | model default `false` | Specifies whether active tracing with X-ray is enabled for the Stage. |
| `webAclArn` | string | no |  | The ARN of the WebAcl associated with the Stage. |
| `tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |
| `createdDate` | timestamp | no |  | The timestamp when the stage was created. |
| `lastUpdatedDate` | timestamp | no |  | The timestamp when the stage last updated. |

### StageKey

- Kind: structure
- A reference to a unique stage identified in the format `{restApiId}/{stage}`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `restApiId` | string | no |  | The string identifier of the associated RestApi. |
| `stageName` | string | no |  | The stage name associated with the stage key. |

### ThrottleSettings

- Kind: structure
- The API request rate limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `burstLimit` | integer | no | model default `0` | The API target request burst rate limit. This allows more requests through for a period of time than the target rate limit. |
| `rateLimit` | double | no | model default `0` | The API target request rate limit. |

### TlsConfig

- Kind: structure
- Specifies the TLS configuration for an integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `insecureSkipVerification` | boolean | no | model default `false` | Specifies whether or not API Gateway skips verification that the certificate for an integration endpoint is issued by a supported certificate authority. This isn’t recommended, but it enables you to use certificates that are signed by private certificate authorities, or certificates that are self-signed. If enabled, API Gateway still performs basic certificate validation, which includes checking the certificate's expiration date, hostname, and presence of a root certificate authority. Supported only for `HTTP` and `HTTP_PROXY` integrations.<br>Important:<br>Enabling `insecureSkipVerification` isn't recommended, especially for integrations with public HTTPS endpoints. If you enable `insecureSkipVerification`, you increase the risk of man-in-the-middle attacks. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The request has reached its throttling limit. Retry after the specified time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryAfterSeconds` | string | no |  |  |
| `message` | string | no |  |  |

### UnauthorizedCacheControlHeaderStrategy

- Kind: enum

| Value | Description |
|---|---|
| `FAIL_WITH_403` |  |
| `SUCCEED_WITH_RESPONSE_HEADER` |  |
| `SUCCEED_WITHOUT_RESPONSE_HEADER` |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- The request is denied because the caller has insufficient permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UsagePlan

- Kind: structure
- Represents a usage plan used to specify who can assess associated API stages. Optionally, target request rate and quota limits can be set. In some cases clients can exceed the targets that you set. Don’t rely on usage plans to control costs. Consider using [Amazon Web Services Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) to monitor costs and [WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html) to manage API requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The identifier of a UsagePlan resource. |
| `name` | string | no |  | The name of a usage plan. |
| `description` | string | no |  | The description of a usage plan. |
| `apiStages` | list<[ApiStage](shapes-1.md#apistage)> | no |  | The associated API stages of a usage plan. |
| `throttle` | [ThrottleSettings](shapes-1.md#throttlesettings) | no |  | A map containing method level throttling information for API stage in a usage plan. |
| `quota` | [QuotaSettings](shapes-1.md#quotasettings) | no |  | The target maximum number of permitted requests per a given unit time interval. |
| `productCode` | string | no |  | The Amazon Web Services Marketplace product identifier to associate with the usage plan as a SaaS product on the Amazon Web Services Marketplace. |
| `tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |

### UsagePlanKey

- Kind: structure
- Represents a usage plan key to identify a plan customer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The Id of a usage plan key. |
| `type` | string | no |  | The type of a usage plan key. Currently, the valid key type is `API_KEY`. |
| `value` | string | no |  | The value of a usage plan key. |
| `name` | string | no |  | The name of a usage plan key. |

### VpcLink

- Kind: structure
- An API Gateway VPC link for a RestApi to access resources in an Amazon Virtual Private Cloud (VPC).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The identifier of the VpcLink. It is used in an Integration to reference this VpcLink. |
| `name` | string | no |  | The name used to label and identify the VPC link. |
| `description` | string | no |  | The description of the VPC link. |
| `targetArns` | list<string> | no |  | The ARN of the network load balancer of the VPC targeted by the VPC link. The network load balancer must be owned by the same Amazon Web Services account of the API owner. |
| `status` | [VpcLinkStatus](shapes-1.md#vpclinkstatus) | no |  | The status of the VPC link. The valid values are `AVAILABLE`, `PENDING`, `DELETING`, or `FAILED`. Deploying an API will wait if the status is `PENDING` and will fail if the status is `DELETING`. |
| `statusMessage` | string | no |  | A description about the VPC link status. |
| `tags` | map<string, string> | no |  | The collection of tags. Each tag element is associated with a given resource. |

### VpcLinkStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `PENDING` |  |
| `DELETING` |  |
| `FAILED` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Corrected from the official docs: the model documentation of `Integration.credentials` says specify the string `arn:aws:iam::\*:user/\*`; the backslashes are Markdown escapes left inside the code element (a code span shows them literally), so the string shown is not the value to send. The API Reference page of `Integration` (https://docs.aws.amazon.com/apigateway/latest/api/API_Integration.html, retrieved 2026-12-13) repeats the model text. The Amazon API Gateway Version 2 API Reference (Integration, property `credentialsArn`, the same caller-identity pass-through option) (https://docs.aws.amazon.com/apigatewayv2/latest/api-reference/apis-apiid-integrations-integrationid.html, retrieved 2026-12-13) states "To require that the caller's identity be passed through from the request, specify the string `arn:aws:iam::*:user/*`.". The table shows the corrected text "Specifies the credentials required for the integration, if any. For Amazon Web Services integrations, three options are available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify the string `arn:aws:iam::*:user/*`. To use resource-based permissions on supported Amazon Web Services services, specify null." instead of the model text.
- Corrected from the official docs: the model documentation of `Stage.methodSettings` says or `/\*/\*` for overriding all methods in the stage.; the backslashes are Markdown escapes left inside the code element (a code span shows them literally); the key for all methods is `/*/*` (resource path `/*` and HTTP method `*`). The API Reference page of `Stage` (https://docs.aws.amazon.com/apigateway/latest/api/API_Stage.html, retrieved 2026-12-13) repeats the model text. The CloudFormation Template Reference (AWS::ApiGateway::Stage MethodSetting, `HttpMethod` / `ResourcePath`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-apigateway-stage-methodsetting.html, retrieved 2026-12-13) states "To apply settings to multiple resources and methods, specify an asterisk (`*`) for the `HttpMethod` and `/*` for the `ResourcePath`.". The table shows the corrected text "A map that defines the method settings for a Stage resource. Keys (designated as `/{method_setting_key` below) are method paths defined as `{resource_path}/{http_method}` for an individual method override, or `/*/*` for overriding all methods in the stage." instead of the model text.

## Related

- [README](README.md)
