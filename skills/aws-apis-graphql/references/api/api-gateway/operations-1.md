---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json
---

# Amazon API Gateway operations (api-gateway) (part 1/3)

## Signature / Usage

Operations of `api-gateway` (sdkId `API Gateway`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateApiKey`, built from the `smithy.api#http` trait; no values or body.

```http
POST /apikeys HTTP/1.1
```

## Options / Props

### `CreateApiKey`

- Create an ApiKey resource.
- HTTP: `POST /apikeys` (success 201)
- CLI: `aws apigateway create-api-key`
- boto3: `create_api_key` (client `apigateway`)
- IAM actions: `apigateway:POST`, `apigateway:PUT`

Request (`CreateApiKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | no |  | The name of the ApiKey. |
| `description` | string | body | no |  | The description of the ApiKey. |
| `enabled` | boolean | body | no | model default `false` | Specifies whether the ApiKey can be used by callers. |
| `generateDistinctId` | boolean | body | no | model default `false` | Specifies whether (`true`) or not (`false`) the key identifier is distinct from the created API key value. This parameter is deprecated and should not be used. |
| `value` | string | body | no |  | Specifies a value of the API key. |
| `stageKeys` | list<[StageKey](shapes-1.md#stagekey)> | body | no |  | DEPRECATED FOR USAGE PLANS - Specifies stages associated with the API key. |
| `customerId` | string | body | no |  | An Amazon Web Services Marketplace customer identifier, when integrating with the Amazon Web Services SaaS Marketplace. |
| `tags` | map<string, string> | body | no |  | The key-value map of strings. The valid character set is [a-zA-Z+-=.\_:/]. The tag key can be up to 128 characters and must not start with `aws:`. The tag value can be up to 256 characters. |

Response (`ApiKey`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier of the API Key. |
| `value` | string | body |  | The value of the API Key. |
| `name` | string | body |  | The name of the API Key. |
| `customerId` | string | body |  | An Amazon Web Services Marketplace customer identifier, when integrating with the Amazon Web Services SaaS Marketplace. |
| `description` | string | body |  | The description of the API Key. |
| `enabled` | boolean | body | model default `false` | Specifies whether the API Key can be used by callers. |
| `createdDate` | timestamp | body |  | The timestamp when the API Key was created. |
| `lastUpdatedDate` | timestamp | body |  | The timestamp when the API Key was last updated. |
| `stageKeys` | list<string> | body |  | A list of Stage resources that are associated with the ApiKey resource. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateAuthorizer`

- Adds a new Authorizer resource to an existing RestApi resource.
- HTTP: `POST /restapis/{restApiId}/authorizers` (success 201)
- CLI: `aws apigateway create-authorizer`
- boto3: `create_authorizer` (client `apigateway`)
- IAM actions: `apigateway:POST`, `iam:PassRole`

Request (`CreateAuthorizerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `name` | string | body | yes |  | The name of the authorizer. |
| `type` | [AuthorizerType](shapes-1.md#authorizertype) | body | yes |  | The authorizer type. Valid values are `TOKEN` for a Lambda function using a single authorization token submitted in a custom header, `REQUEST` for a Lambda function using incoming request parameters, `COGNITO_USER_POOLS` for using an Amazon Cognito user pool, and `JWT` for using a native JWT authorizer with the trusted issuers, audiences, and signing algorithms that you declare. |
| `providerARNs` | list<string> | body | no |  | A list of the Amazon Cognito user pool ARNs for the `COGNITO_USER_POOLS` authorizer. Each element is of this format: `arn:aws:cognito-idp:{region}:{account_id}:userpool/{user_pool_id}`. For a `TOKEN` or `REQUEST` authorizer, this is not defined. This property is not supported for `JWT` authorizers. |
| `authType` | string | body | no |  | Optional customer-defined field, used in OpenAPI imports and exports without functional impact. |
| `authorizerUri` | string | body | no |  | Specifies the authorizer's Uniform Resource Identifier (URI). For `TOKEN` or `REQUEST` authorizers, this must be a well-formed Lambda function URI, for example, `arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:{account_id}:function:{lambda_function_name}/invocations`. In general, the URI has this form `arn:aws:apigateway:{region}:lambda:path/{service_api}`, where `{region}` is the same as the region hosting the Lambda function, `path` indicates that the remaining substring in the URI should be treated as the path to the resource, including the initial `/`. For Lambda functions, this is usually of the form `/2015-03-31/functions/[FunctionARN]/invocations`. This property is not supported for `JWT` authorizers. |
| `authorizerCredentials` | string | body | no |  | Specifies the required credentials as an IAM role for API Gateway to invoke the authorizer. To specify an IAM role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To use resource-based permissions on the Lambda function, specify null. This property is not supported for `JWT` authorizers. |
| `identitySource` | string | body | no |  | The identity source for which authorization is requested. For a `TOKEN` or `COGNITO_USER_POOLS` authorizer, this is required and specifies the request header mapping expression for the custom header holding the authorization token submitted by the client. For example, if the token header name is `Auth`, the header mapping expression is `method.request.header.Auth`. For the `REQUEST` authorizer, this is required when authorization caching is enabled. The value is a comma-separated string of one or more mapping expressions of the specified request parameters. For example, if an `Auth` header, a `Name` query string parameter are defined as identity sources, this value is `method.request.header.Auth, method.request.querystring.Name`. These parameters will be used to derive the authorization caching key and to perform runtime validation of the `REQUEST` authorizer by verifying all of the identity-related request parameters are present, not null and non-empty. Only when this is true does the authorizer invoke the authorizer Lambda function, otherwise, it returns a 401 Unauthorized response without calling the Lambda function. The valid value is a string of comma-separated mapping expressions of the specified request parameters. When the authorization caching is not enabled, this property is optional. For a `JWT` authorizer, this is required and must be a single request-header mapping expression, `method.request.header.<name>`, for example, `method.request.header.Authorization`. Query string parameters are not supported, and there is no default. |
| `identityValidationExpression` | string | body | no |  | A validation expression for the incoming identity token. For `TOKEN` authorizers, this value is a regular expression. For `COGNITO_USER_POOLS` authorizers, API Gateway will match the `aud` field of the incoming token from the client against the specified regular expression. It will invoke the authorizer's Lambda function when there is a match. Otherwise, it will return a 401 Unauthorized response without calling the Lambda function. The validation expression does not apply to the `REQUEST` or `JWT` authorizer. |
| `authorizerResultTtlInSeconds` | integer | body | no |  | The TTL in seconds of cached authorizer results. If it equals 0, authorization caching is disabled. If it is greater than 0, API Gateway will cache authorizer responses. If this field is not set, the default value is 300. The maximum value is 3600, or 1 hour. This property is not supported for `JWT` authorizers. |
| `jwtConfiguration` | [JwtConfigurationInput](shapes-1.md#jwtconfigurationinput) | body | no |  | The configuration for a JWT authorizer. Required for JWT authorizers. |

Response (`Authorizer`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier for the authorizer resource. |
| `name` | string | body |  | The name of the authorizer. |
| `type` | [AuthorizerType](shapes-1.md#authorizertype) | body |  | The authorizer type. Valid values are `TOKEN` for a Lambda function using a single authorization token submitted in a custom header, `REQUEST` for a Lambda function using incoming request parameters, `COGNITO_USER_POOLS` for using an Amazon Cognito user pool, and `JWT` for using a native JWT authorizer with the trusted issuers, audiences, and signing algorithms that you declare. |
| `providerARNs` | list<string> | body |  | A list of the Amazon Cognito user pool ARNs for the `COGNITO_USER_POOLS` authorizer. Each element is of this format: `arn:aws:cognito-idp:{region}:{account_id}:userpool/{user_pool_id}`. For a `TOKEN` or `REQUEST` authorizer, this is not defined. This property is not supported for `JWT` authorizers. |
| `authType` | string | body |  | Optional customer-defined field, used in OpenAPI imports and exports without functional impact. |
| `authorizerUri` | string | body |  | Specifies the authorizer's Uniform Resource Identifier (URI). For `TOKEN` or `REQUEST` authorizers, this must be a well-formed Lambda function URI, for example, `arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:{account_id}:function:{lambda_function_name}/invocations`. In general, the URI has this form `arn:aws:apigateway:{region}:lambda:path/{service_api}`, where `{region}` is the same as the region hosting the Lambda function, `path` indicates that the remaining substring in the URI should be treated as the path to the resource, including the initial `/`. For Lambda functions, this is usually of the form `/2015-03-31/functions/[FunctionARN]/invocations`. This property is not supported for `JWT` authorizers. |
| `authorizerCredentials` | string | body |  | Specifies the required credentials as an IAM role for API Gateway to invoke the authorizer. To specify an IAM role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To use resource-based permissions on the Lambda function, specify null. This property is not supported for `JWT` authorizers. |
| `identitySource` | string | body |  | The identity source for which authorization is requested. For a `TOKEN` or `COGNITO_USER_POOLS` authorizer, this is required and specifies the request header mapping expression for the custom header holding the authorization token submitted by the client. For example, if the token header name is `Auth`, the header mapping expression is `method.request.header.Auth`. For the `REQUEST` authorizer, this is required when authorization caching is enabled. The value is a comma-separated string of one or more mapping expressions of the specified request parameters. For example, if an `Auth` header, a `Name` query string parameter are defined as identity sources, this value is `method.request.header.Auth`, `method.request.querystring.Name`. These parameters will be used to derive the authorization caching key and to perform runtime validation of the `REQUEST` authorizer by verifying all of the identity-related request parameters are present, not null and non-empty. Only when this is true does the authorizer invoke the authorizer Lambda function, otherwise, it returns a 401 Unauthorized response without calling the Lambda function. The valid value is a string of comma-separated mapping expressions of the specified request parameters. When the authorization caching is not enabled, this property is optional. For a `JWT` authorizer, this is required and must be a single request-header mapping expression, `method.request.header.<name>`, for example, `method.request.header.Authorization`. Query string parameters are not supported, and there is no default. |
| `identityValidationExpression` | string | body |  | A validation expression for the incoming identity token. For `TOKEN` authorizers, this value is a regular expression. For `COGNITO_USER_POOLS` authorizers, API Gateway will match the `aud` field of the incoming token from the client against the specified regular expression. It will invoke the authorizer's Lambda function when there is a match. Otherwise, it will return a 401 Unauthorized response without calling the Lambda function. The validation expression does not apply to the `REQUEST` or `JWT` authorizer. |
| `authorizerResultTtlInSeconds` | integer | body |  | The TTL in seconds of cached authorizer results. If it equals 0, authorization caching is disabled. If it is greater than 0, API Gateway will cache authorizer responses. If this field is not set, the default value is 300. The maximum value is 3600, or 1 hour. This property is not supported for `JWT` authorizers. |
| `jwtConfiguration` | [JwtConfiguration](shapes-1.md#jwtconfiguration) | body |  | The configuration returned for a JWT authorizer. This field is present only when `type` is `JWT`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateBasePathMapping`

- Creates a new BasePathMapping resource.
- HTTP: `POST /domainnames/{domainName}/basepathmappings` (success 201)
- CLI: `aws apigateway create-base-path-mapping`
- boto3: `create_base_path_mapping` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`CreateBasePathMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainName` | string | uri | yes |  | The domain name of the BasePathMapping resource to create. |
| `domainNameId` | string | query `domainNameId` | no |  | The identifier for the domain name resource. Required for private custom domain names. |
| `basePath` | string | body | no |  | The base path name that callers of the API must provide as part of the URL after the domain name. This value must be unique for all of the mappings across a single API. Specify '(none)' if you do not want callers to specify a base path name after the domain name. |
| `restApiId` | string | body | yes |  | The string identifier of the associated RestApi. |
| `stage` | string | body | no |  | The name of the API's stage that you want to use for this mapping. Specify '(none)' if you want callers to explicitly specify the stage name after any base path name. |

Response (`BasePathMapping`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `basePath` | string | body |  | The base path name that callers of the API must provide as part of the URL after the domain name. |
| `restApiId` | string | body |  | The string identifier of the associated RestApi. |
| `stage` | string | body |  | The name of the associated stage. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateDeployment`

- Creates a Deployment resource, which makes a specified RestApi callable over the internet.
- HTTP: `POST /restapis/{restApiId}/deployments` (success 201)
- CLI: `aws apigateway create-deployment`
- boto3: `create_deployment` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`CreateDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `stageName` | string | body | no |  | The name of the Stage resource for the Deployment resource to create. |
| `stageDescription` | string | body | no |  | The description of the Stage resource for the Deployment resource to create. |
| `description` | string | body | no |  | The description for the Deployment resource to create. |
| `cacheClusterEnabled` | boolean | body | no |  | Enables a cache cluster for the Stage resource specified in the input. |
| `cacheClusterSize` | [CacheClusterSize](shapes-1.md#cacheclustersize) | body | no |  | The stage's cache capacity in GB. For more information about choosing a cache size, see [Enabling API caching to enhance responsiveness](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html). |
| `variables` | map<string, string> | body | no |  | A map that defines the stage variables for the Stage resource that is associated with the new deployment. Variable names can have alphanumeric and underscore characters, and the values must match `[A-Za-z0-9-._~:/?#&=,]+`. |
| `canarySettings` | [DeploymentCanarySettings](shapes-1.md#deploymentcanarysettings) | body | no |  | The input configuration for the canary deployment when the deployment is a canary release deployment. |
| `tracingEnabled` | boolean | body | no |  | Specifies whether active tracing with X-ray is enabled for the Stage. |

Response (`Deployment`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier for the deployment resource. |
| `description` | string | body |  | The description for the deployment resource. |
| `createdDate` | timestamp | body |  | The date and time that the deployment resource was created. |
| `apiSummary` | map<string, map<string, [MethodSnapshot](shapes-1.md#methodsnapshot)>> | body |  | A summary of the RestApi at the date and time that the deployment resource was created. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateDocumentationPart`

- Creates a documentation part.
- HTTP: `POST /restapis/{restApiId}/documentation/parts` (success 201)
- CLI: `aws apigateway create-documentation-part`
- boto3: `create_documentation_part` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`CreateDocumentationPartRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `location` | [DocumentationPartLocation](shapes-1.md#documentationpartlocation) | body | yes |  | The location of the targeted API entity of the to-be-created documentation part. |
| `properties` | string | body | yes |  | The new documentation content map of the targeted API entity. Enclosed key-value pairs are API-specific, but only OpenAPI-compliant key-value pairs can be exported and, hence, published. |

Response (`DocumentationPart`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The DocumentationPart identifier, generated by API Gateway when the `DocumentationPart` is created. |
| `location` | [DocumentationPartLocation](shapes-1.md#documentationpartlocation) | body |  | The location of the API entity to which the documentation applies. Valid fields depend on the targeted API entity type. All the valid location fields are not required. If not explicitly specified, a valid location field is treated as a wildcard and associated documentation content may be inherited by matching entities, unless overridden. |
| `properties` | string | body |  | A content map of API-specific key-value pairs describing the targeted API entity. The map must be encoded as a JSON string, e.g., `"{ \"description\": \"The API does ...\" }"`. Only OpenAPI-compliant documentation-related fields from the properties map are exported and, hence, published as part of the API entity definitions, while the original documentation parts are exported in a OpenAPI extension of `x-amazon-apigateway-documentation`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateDocumentationVersion`

- Creates a documentation version
- HTTP: `POST /restapis/{restApiId}/documentation/versions` (success 201)
- CLI: `aws apigateway create-documentation-version`
- boto3: `create_documentation_version` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`CreateDocumentationVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `documentationVersion` | string | body | yes |  | The version identifier of the new snapshot. |
| `stageName` | string | body | no |  | The stage name to be associated with the new documentation snapshot. |
| `description` | string | body | no |  | A description about the new documentation snapshot. |

Response (`DocumentationVersion`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `version` | string | body |  | The version identifier of the API documentation snapshot. |
| `createdDate` | timestamp | body |  | The date when the API documentation snapshot is created. |
| `description` | string | body |  | The description of the API documentation snapshot. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateDomainName`

- Creates a new domain name.
- HTTP: `POST /domainnames` (success 201)
- CLI: `aws apigateway create-domain-name`
- boto3: `create_domain_name` (client `apigateway`)
- IAM actions: `apigateway:AddCertificateToDomain`, `apigateway:POST`, `apigateway:PUT`, `apigateway:UpdateDomainNamePolicy`

Request (`CreateDomainNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainName` | string | body | yes |  | The name of the DomainName resource. |
| `certificateName` | string | body | no |  | The user-friendly name of the certificate that will be used by edge-optimized endpoint or private endpoint for this domain name. |
| `certificateBody` | string | body | no |  | [Deprecated] The body of the server certificate that will be used by edge-optimized endpoint or private endpoint for this domain name provided by your certificate authority. |
| `certificatePrivateKey` | string | body | no |  | [Deprecated] Your edge-optimized endpoint's domain name certificate's private key. |
| `certificateChain` | string | body | no |  | [Deprecated] The intermediate certificates and optionally the root certificate, one after the other without any blank lines, used by an edge-optimized endpoint for this domain name. If you include the root certificate, your certificate chain must start with intermediate certificates and end with the root certificate. Use the intermediate certificates that were provided by your certificate authority. Do not include any intermediaries that are not in the chain of trust path. |
| `certificateArn` | string | body | no |  | The reference to an Amazon Web Services-managed certificate that will be used by edge-optimized endpoint or private endpoint for this domain name. Certificate Manager is the only supported source. |
| `regionalCertificateName` | string | body | no |  | The user-friendly name of the certificate that will be used by regional endpoint for this domain name. |
| `regionalCertificateArn` | string | body | no |  | The reference to an Amazon Web Services-managed certificate that will be used by regional endpoint for this domain name. Certificate Manager is the only supported source. |
| `endpointConfiguration` | [EndpointConfiguration](shapes-1.md#endpointconfiguration) | body | no |  | The endpoint configuration of this DomainName showing the endpoint types and IP address types of the domain name. |
| `tags` | map<string, string> | body | no |  | The key-value map of strings. The valid character set is [a-zA-Z+-=.\_:/]. The tag key can be up to 128 characters and must not start with `aws:`. The tag value can be up to 256 characters. |
| `securityPolicy` | [SecurityPolicy](shapes-1.md#securitypolicy) | body | no |  | The Transport Layer Security (TLS) version + cipher suite for this DomainName. |
| `endpointAccessMode` | [EndpointAccessMode](shapes-1.md#endpointaccessmode) | body | no |  | The endpoint access mode of the DomainName. Only available for DomainNames that use security policies that start with `SecurityPolicy_`. |
| `mutualTlsAuthentication` | [MutualTlsAuthenticationInput](shapes-1.md#mutualtlsauthenticationinput) | body | no |  |  |
| `ownershipVerificationCertificateArn` | string | body | no |  | The ARN of the public certificate issued by ACM to validate ownership of your custom domain. Only required when configuring mutual TLS and using an ACM imported or private CA certificate ARN as the regionalCertificateArn. |
| `policy` | string | body | no |  | A stringified JSON policy document that applies to the `execute-api` service for this DomainName regardless of the caller and Method configuration. Supported only for private custom domain names. |
| `routingMode` | [RoutingMode](shapes-1.md#routingmode) | body | no |  | The routing mode for this domain name. The routing mode determines how API Gateway sends traffic from your custom domain name to your private APIs. |

Response (`DomainName`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | body |  | The custom domain name as an API host name, for example, `my-api.example.com`. |
| `domainNameId` | string | body |  | The identifier for the domain name resource. Supported only for private custom domain names. |
| `domainNameArn` | string | body |  | The ARN of the domain name. |
| `certificateName` | string | body |  | The name of the certificate that will be used by edge-optimized endpoint or private endpoint for this domain name. |
| `certificateArn` | string | body |  | The reference to an Amazon Web Services-managed certificate that will be used by edge-optimized endpoint or private endpoint for this domain name. Certificate Manager is the only supported source. |
| `certificateUploadDate` | timestamp | body |  | The timestamp when the certificate that was used by edge-optimized endpoint or private endpoint for this domain name was uploaded. |
| `regionalDomainName` | string | body |  | The domain name associated with the regional endpoint for this custom domain name. You set up this association by adding a DNS record that points the custom domain name to this regional domain name. The regional domain name is returned by API Gateway when you create a regional endpoint. |
| `regionalHostedZoneId` | string | body |  | The region-specific Amazon Route 53 Hosted Zone ID of the regional endpoint. For more information, see Set up a Regional Custom Domain Name and Amazon Web Services Regions and Endpoints for API Gateway. |
| `regionalCertificateName` | string | body |  | The name of the certificate that will be used for validating the regional domain name. |
| `regionalCertificateArn` | string | body |  | The reference to an Amazon Web Services-managed certificate that will be used for validating the regional domain name. Certificate Manager is the only supported source. |
| `distributionDomainName` | string | body |  | The domain name of the Amazon CloudFront distribution associated with this custom domain name for an edge-optimized endpoint. You set up this association when adding a DNS record pointing the custom domain name to this distribution name. For more information about CloudFront distributions, see the Amazon CloudFront documentation. |
| `distributionHostedZoneId` | string | body |  | The region-agnostic Amazon Route 53 Hosted Zone ID of the edge-optimized endpoint. The valid value is `Z2FDTNDATAQYW2` for all the regions. For more information, see Set up a Regional Custom Domain Name and Amazon Web Services Regions and Endpoints for API Gateway. |
| `endpointConfiguration` | [EndpointConfiguration](shapes-1.md#endpointconfiguration) | body |  | The endpoint configuration of this DomainName showing the endpoint types and IP address types of the domain name. |
| `domainNameStatus` | [DomainNameStatus](shapes-1.md#domainnamestatus) | body |  | The status of the DomainName migration. The valid values are `AVAILABLE` and `UPDATING`. If the status is `UPDATING`, the domain cannot be modified further until the existing operation is complete. If it is `AVAILABLE`, the domain can be updated. |
| `domainNameStatusMessage` | string | body |  | An optional text message containing detailed information about status of the DomainName migration. |
| `securityPolicy` | [SecurityPolicy](shapes-1.md#securitypolicy) | body |  | The Transport Layer Security (TLS) version + cipher suite for this DomainName. |
| `endpointAccessMode` | [EndpointAccessMode](shapes-1.md#endpointaccessmode) | body |  | The endpoint access mode of the DomainName. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |
| `mutualTlsAuthentication` | [MutualTlsAuthentication](shapes-1.md#mutualtlsauthentication) | body |  | The mutual TLS authentication configuration for a custom domain name. If specified, API Gateway performs two-way authentication between the client and the server. Clients must present a trusted certificate to access your API. |
| `ownershipVerificationCertificateArn` | string | body |  | The ARN of the public certificate issued by ACM to validate ownership of your custom domain. Only required when configuring mutual TLS and using an ACM imported or private CA certificate ARN as the regionalCertificateArn. |
| `managementPolicy` | string | body |  | A stringified JSON policy document that applies to the API Gateway Management service for this DomainName. This policy document controls access for access association sources to create domain name access associations with this DomainName. Supported only for private custom domain names. |
| `policy` | string | body |  | A stringified JSON policy document that applies to the `execute-api` service for this DomainName regardless of the caller and Method configuration. Supported only for private custom domain names. |
| `routingMode` | [RoutingMode](shapes-1.md#routingmode) | body |  | The routing mode for this domain name. The routing mode determines how API Gateway sends traffic from your custom domain name to your private APIs. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateDomainNameAccessAssociation`

- Creates a domain name access association resource between an access association source and a private custom domain name.
- HTTP: `POST /domainnameaccessassociations` (success 201)
- CLI: `aws apigateway create-domain-name-access-association`
- boto3: `create_domain_name_access_association` (client `apigateway`)
- IAM actions: `apigateway:CreateAccessAssociation`, `apigateway:POST`, `apigateway:PUT`

Request (`CreateDomainNameAccessAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainNameArn` | string | body | yes |  | The ARN of the domain name. |
| `accessAssociationSourceType` | [AccessAssociationSourceType](shapes-1.md#accessassociationsourcetype) | body | yes |  | The type of the domain name access association source. |
| `accessAssociationSource` | string | body | yes |  | The identifier of the domain name access association source. For a VPCE, the value is the VPC endpoint ID. |
| `tags` | map<string, string> | body | no |  | The key-value map of strings. The valid character set is [a-zA-Z+-=.\_:/]. The tag key can be up to 128 characters and must not start with `aws:`. The tag value can be up to 256 characters. |

Response (`DomainNameAccessAssociation`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainNameAccessAssociationArn` | string | body |  | The ARN of the domain name access association resource. |
| `domainNameArn` | string | body |  | The ARN of the domain name. |
| `accessAssociationSourceType` | [AccessAssociationSourceType](shapes-1.md#accessassociationsourcetype) | body |  | The type of the domain name access association source. |
| `accessAssociationSource` | string | body |  | The ARN of the domain name access association source. For a VPCE, the ARN must be a VPC endpoint. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateModel`

- Adds a new Model resource to an existing RestApi resource.
- HTTP: `POST /restapis/{restApiId}/models` (success 201)
- CLI: `aws apigateway create-model`
- boto3: `create_model` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`CreateModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The RestApi identifier under which the Model will be created. |
| `name` | string | body | yes |  | The name of the model. Must be alphanumeric. |
| `description` | string | body | no |  | The description of the model. |
| `schema` | string | body | no |  | The schema for the model. For `application/json` models, this should be JSON schema draft 4 model. The maximum size of the model is 400 KB. |
| `contentType` | string | body | yes |  | The content-type for the model. |

Response (`Model`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier for the model resource. |
| `name` | string | body |  | The name of the model. Must be an alphanumeric string. |
| `description` | string | body |  | The description of the model. |
| `schema` | string | body |  | The schema for the model. For `application/json` models, this should be JSON schema draft 4 model. Do not include "\*/" characters in the description of any properties because such "\*/" characters may be interpreted as the closing marker for comments in some languages, such as Java or JavaScript, causing the installation of your API's SDK generated by API Gateway to fail. |
| `contentType` | string | body |  | The content-type for the model. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateRequestValidator`

- Creates a RequestValidator of a given RestApi.
- HTTP: `POST /restapis/{restApiId}/requestvalidators` (success 201)
- CLI: `aws apigateway create-request-validator`
- boto3: `create_request_validator` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`CreateRequestValidatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `name` | string | body | no |  | The name of the to-be-created RequestValidator. |
| `validateRequestBody` | boolean | body | no | model default `false` | A Boolean flag to indicate whether to validate request body according to the configured model schema for the method (`true`) or not (`false`). |
| `validateRequestParameters` | boolean | body | no | model default `false` | A Boolean flag to indicate whether to validate request parameters, `true`, or not `false`. |

Response (`RequestValidator`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier of this RequestValidator. |
| `name` | string | body |  | The name of this RequestValidator |
| `validateRequestBody` | boolean | body | model default `false` | A Boolean flag to indicate whether to validate a request body according to the configured Model schema. |
| `validateRequestParameters` | boolean | body | model default `false` | A Boolean flag to indicate whether to validate request parameters (`true`) or not (`false`). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateResource`

- Creates a Resource resource.
- HTTP: `POST /restapis/{restApiId}/resources/{parentId}` (success 201)
- CLI: `aws apigateway create-resource`
- boto3: `create_resource` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`CreateResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `parentId` | string | uri | yes |  | The parent resource's identifier. |
| `pathPart` | string | body | yes |  | The last path segment for this resource. |

Response (`Resource`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The resource's identifier. |
| `parentId` | string | body |  | The parent resource's identifier. |
| `pathPart` | string | body |  | The last path segment for this resource. |
| `path` | string | body |  | The full path for this resource. |
| `resourceMethods` | map<string, [Method](shapes-1.md#method)> | body |  | Gets an API resource's method of a given HTTP verb. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateRestApi`

- Creates a new RestApi resource.
- HTTP: `POST /restapis` (success 201)
- CLI: `aws apigateway create-rest-api`
- boto3: `create_rest_api` (client `apigateway`)
- IAM actions: `apigateway:POST`, `apigateway:PUT`, `apigateway:UpdateRestApiPolicy`

Request (`CreateRestApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes |  | The name of the RestApi. |
| `description` | string | body | no |  | The description of the RestApi. |
| `version` | string | body | no |  | A version identifier for the API. |
| `cloneFrom` | string | body | no |  | The ID of the RestApi that you want to clone from. |
| `binaryMediaTypes` | list<string> | body | no |  | The list of binary media types supported by the RestApi. By default, the RestApi supports only UTF-8-encoded text payloads. |
| `minimumCompressionSize` | integer | body | no |  | A nullable integer that is used to enable compression (with non-negative between 0 and 10485760 (10M) bytes, inclusive) or disable compression (with a null value) on an API. When compression is enabled, compression or decompression is not applied on the payload if the payload size is smaller than this value. Setting it to zero allows compression for any payload size. |
| `apiKeySource` | [ApiKeySourceType](shapes-1.md#apikeysourcetype) | body | no |  | The source of the API key for metering requests according to a usage plan. Valid values are: `HEADER` to read the API key from the `X-API-Key` header of a request. `AUTHORIZER` to read the API key from the `UsageIdentifierKey` from a custom authorizer. |
| `endpointConfiguration` | [EndpointConfiguration](shapes-1.md#endpointconfiguration) | body | no |  | The endpoint configuration of this RestApi showing the endpoint types and IP address types of the API. |
| `policy` | string | body | no |  | A stringified JSON policy document that applies to this RestApi regardless of the caller and Method configuration. |
| `tags` | map<string, string> | body | no |  | The key-value map of strings. The valid character set is [a-zA-Z+-=.\_:/]. The tag key can be up to 128 characters and must not start with `aws:`. The tag value can be up to 256 characters. |
| `disableExecuteApiEndpoint` | boolean | body | no | model default `false` | Specifies whether clients can invoke your API by using the default `execute-api` endpoint. By default, clients can invoke your API with the default `https://{api_id}.execute-api.{region}.amazonaws.com` endpoint. To require that clients use a custom domain name to invoke your API, disable the default endpoint |
| `securityPolicy` | [SecurityPolicy](shapes-1.md#securitypolicy) | body | no |  | The Transport Layer Security (TLS) version + cipher suite for this RestApi. |
| `endpointAccessMode` | [EndpointAccessMode](shapes-1.md#endpointaccessmode) | body | no |  | The endpoint access mode of the RestApi. Only available for RestApis that use security policies that start with `SecurityPolicy_`. |

Response (`RestApi`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The API's identifier. This identifier is unique across all of your APIs in API Gateway. |
| `name` | string | body |  | The API's name. |
| `description` | string | body |  | The API's description. |
| `createdDate` | timestamp | body |  | The timestamp when the API was created. |
| `version` | string | body |  | A version identifier for the API. |
| `warnings` | list<string> | body |  | The warning messages reported when `failonwarnings` is turned on during API import. |
| `binaryMediaTypes` | list<string> | body |  | The list of binary media types supported by the RestApi. By default, the RestApi supports only UTF-8-encoded text payloads. |
| `minimumCompressionSize` | integer | body |  | A nullable integer that is used to enable compression (with non-negative between 0 and 10485760 (10M) bytes, inclusive) or disable compression (with a null value) on an API. When compression is enabled, compression or decompression is not applied on the payload if the payload size is smaller than this value. Setting it to zero allows compression for any payload size. |
| `apiKeySource` | [ApiKeySourceType](shapes-1.md#apikeysourcetype) | body |  | The source of the API key for metering requests according to a usage plan. Valid values are: >`HEADER` to read the API key from the `X-API-Key` header of a request. `AUTHORIZER` to read the API key from the `UsageIdentifierKey` from a custom authorizer. |
| `endpointConfiguration` | [EndpointConfiguration](shapes-1.md#endpointconfiguration) | body |  | The endpoint configuration of this RestApi showing the endpoint types and IP address types of the API. |
| `policy` | string | body |  | A stringified JSON policy document that applies to this RestApi regardless of the caller and Method configuration. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |
| `disableExecuteApiEndpoint` | boolean | body | model default `false` | Specifies whether clients can invoke your API by using the default `execute-api` endpoint. By default, clients can invoke your API with the default `https://{api_id}.execute-api.{region}.amazonaws.com` endpoint. To require that clients use a custom domain name to invoke your API, disable the default endpoint. |
| `rootResourceId` | string | body |  | The API's root resource ID. |
| `securityPolicy` | [SecurityPolicy](shapes-1.md#securitypolicy) | body |  | The Transport Layer Security (TLS) version + cipher suite for this RestApi. |
| `endpointAccessMode` | [EndpointAccessMode](shapes-1.md#endpointaccessmode) | body |  | The endpoint access mode of the RestApi. |
| `apiStatus` | [ApiStatus](shapes-1.md#apistatus) | body |  | The ApiStatus of the RestApi. |
| `apiStatusMessage` | string | body |  | The status message of the RestApi. When the status message is `UPDATING` you can still invoke it. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateStage`

- Creates a new Stage resource that references a pre-existing Deployment for the API.
- HTTP: `POST /restapis/{restApiId}/stages` (success 201)
- CLI: `aws apigateway create-stage`
- boto3: `create_stage` (client `apigateway`)
- IAM actions: `apigateway:POST`, `apigateway:PUT`

Request (`CreateStageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `stageName` | string | body | yes |  | The name for the Stage resource. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |
| `deploymentId` | string | body | yes |  | The identifier of the Deployment resource for the Stage resource. |
| `description` | string | body | no |  | The description of the Stage resource. |
| `cacheClusterEnabled` | boolean | body | no | model default `false` | Whether cache clustering is enabled for the stage. |
| `cacheClusterSize` | [CacheClusterSize](shapes-1.md#cacheclustersize) | body | no |  | The stage's cache capacity in GB. For more information about choosing a cache size, see [Enabling API caching to enhance responsiveness](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html). |
| `variables` | map<string, string> | body | no |  | A map that defines the stage variables for the new Stage resource. Variable names can have alphanumeric and underscore characters, and the values must match `[A-Za-z0-9-._~:/?#&=,]+`. |
| `documentationVersion` | string | body | no |  | The version of the associated API documentation. |
| `canarySettings` | [CanarySettings](shapes-1.md#canarysettings) | body | no |  | The canary deployment settings of this stage. |
| `tracingEnabled` | boolean | body | no | model default `false` | Specifies whether active tracing with X-ray is enabled for the Stage. |
| `tags` | map<string, string> | body | no |  | The key-value map of strings. The valid character set is [a-zA-Z+-=.\_:/]. The tag key can be up to 128 characters and must not start with `aws:`. The tag value can be up to 256 characters. |

Response (`Stage`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | body |  | The identifier of the Deployment that the stage points to. |
| `clientCertificateId` | string | body |  | The identifier of a client certificate for an API stage. |
| `stageName` | string | body |  | The name of the stage is the first path segment in the Uniform Resource Identifier (URI) of a call to API Gateway. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |
| `description` | string | body |  | The stage's description. |
| `cacheClusterEnabled` | boolean | body | model default `false` | Specifies whether a cache cluster is enabled for the stage. To activate a method-level cache, set `CachingEnabled` to `true` for a method. |
| `cacheClusterSize` | [CacheClusterSize](shapes-1.md#cacheclustersize) | body |  | The stage's cache capacity in GB. For more information about choosing a cache size, see [Enabling API caching to enhance responsiveness](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html). |
| `cacheClusterStatus` | [CacheClusterStatus](shapes-1.md#cacheclusterstatus) | body |  | The status of the cache cluster for the stage, if enabled. |
| `methodSettings` | map<string, [MethodSetting](shapes-1.md#methodsetting)> | body |  | A map that defines the method settings for a Stage resource. Keys (designated as `/{method_setting_key` below) are method paths defined as `{resource_path}/{http_method}` for an individual method override, or `/*/*` for overriding all methods in the stage. |
| `variables` | map<string, string> | body |  | A map that defines the stage variables for a Stage resource. Variable names can have alphanumeric and underscore characters, and the values must match `[A-Za-z0-9-._~:/?#&=,]+`. |
| `documentationVersion` | string | body |  | The version of the associated API documentation. |
| `accessLogSettings` | [AccessLogSettings](shapes-1.md#accesslogsettings) | body |  | Settings for logging access in this stage. |
| `canarySettings` | [CanarySettings](shapes-1.md#canarysettings) | body |  | Settings for the canary deployment in this stage. |
| `tracingEnabled` | boolean | body | model default `false` | Specifies whether active tracing with X-ray is enabled for the Stage. |
| `webAclArn` | string | body |  | The ARN of the WebAcl associated with the Stage. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |
| `createdDate` | timestamp | body |  | The timestamp when the stage was created. |
| `lastUpdatedDate` | timestamp | body |  | The timestamp when the stage last updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateUsagePlan`

- Creates a usage plan with the throttle and quota limits, as well as the associated API stages, specified in the payload.
- HTTP: `POST /usageplans` (success 201)
- CLI: `aws apigateway create-usage-plan`
- boto3: `create_usage_plan` (client `apigateway`)
- IAM actions: `apigateway:POST`, `apigateway:PUT`

Request (`CreateUsagePlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes |  | The name of the usage plan. |
| `description` | string | body | no |  | The description of the usage plan. |
| `apiStages` | list<[ApiStage](shapes-1.md#apistage)> | body | no |  | The associated API stages of the usage plan. |
| `throttle` | [ThrottleSettings](shapes-1.md#throttlesettings) | body | no |  | The throttling limits of the usage plan. |
| `quota` | [QuotaSettings](shapes-1.md#quotasettings) | body | no |  | The quota of the usage plan. |
| `tags` | map<string, string> | body | no |  | The key-value map of strings. The valid character set is [a-zA-Z+-=.\_:/]. The tag key can be up to 128 characters and must not start with `aws:`. The tag value can be up to 256 characters. |

Response (`UsagePlan`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier of a UsagePlan resource. |
| `name` | string | body |  | The name of a usage plan. |
| `description` | string | body |  | The description of a usage plan. |
| `apiStages` | list<[ApiStage](shapes-1.md#apistage)> | body |  | The associated API stages of a usage plan. |
| `throttle` | [ThrottleSettings](shapes-1.md#throttlesettings) | body |  | A map containing method level throttling information for API stage in a usage plan. |
| `quota` | [QuotaSettings](shapes-1.md#quotasettings) | body |  | The target maximum number of permitted requests per a given unit time interval. |
| `productCode` | string | body |  | The Amazon Web Services Marketplace product identifier to associate with the usage plan as a SaaS product on the Amazon Web Services Marketplace. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateUsagePlanKey`

- Creates a usage plan key for adding an existing API key to a usage plan.
- HTTP: `POST /usageplans/{usagePlanId}/keys` (success 201)
- CLI: `aws apigateway create-usage-plan-key`
- boto3: `create_usage_plan_key` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`CreateUsagePlanKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `usagePlanId` | string | uri | yes |  | The Id of the UsagePlan resource representing the usage plan containing the to-be-created UsagePlanKey resource representing a plan customer. |
| `keyId` | string | body | yes |  | The identifier of a UsagePlanKey resource for a plan customer. |
| `keyType` | string | body | yes |  | The type of a UsagePlanKey resource for a plan customer. |

Response (`UsagePlanKey`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The Id of a usage plan key. |
| `type` | string | body |  | The type of a usage plan key. Currently, the valid key type is `API_KEY`. |
| `value` | string | body |  | The value of a usage plan key. |
| `name` | string | body |  | The name of a usage plan key. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateVpcLink`

- Creates a VPC link, under the caller's account in a selected region, in an asynchronous operation that typically takes 2-4 minutes to complete and become operational. The caller must have permissions to create and update VPC Endpoint services.
- HTTP: `POST /vpclinks` (success 202)
- CLI: `aws apigateway create-vpc-link`
- boto3: `create_vpc_link` (client `apigateway`)
- IAM actions: `apigateway:POST`, `apigateway:PUT`

Request (`CreateVpcLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes |  | The name used to label and identify the VPC link. |
| `description` | string | body | no |  | The description of the VPC link. |
| `targetArns` | list<string> | body | yes |  | The ARN of the network load balancer of the VPC targeted by the VPC link. The network load balancer must be owned by the same Amazon Web Services account of the API owner. |
| `tags` | map<string, string> | body | no |  | The key-value map of strings. The valid character set is [a-zA-Z+-=.\_:/]. The tag key can be up to 128 characters and must not start with `aws:`. The tag value can be up to 256 characters. |

Response (`VpcLink`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier of the VpcLink. It is used in an Integration to reference this VpcLink. |
| `name` | string | body |  | The name used to label and identify the VPC link. |
| `description` | string | body |  | The description of the VPC link. |
| `targetArns` | list<string> | body |  | The ARN of the network load balancer of the VPC targeted by the VPC link. The network load balancer must be owned by the same Amazon Web Services account of the API owner. |
| `status` | [VpcLinkStatus](shapes-1.md#vpclinkstatus) | body |  | The status of the VPC link. The valid values are `AVAILABLE`, `PENDING`, `DELETING`, or `FAILED`. Deploying an API will wait if the status is `PENDING` and will fail if the status is `DELETING`. |
| `statusMessage` | string | body |  | A description about the VPC link status. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteApiKey`

- Deletes the ApiKey resource.
- HTTP: `DELETE /apikeys/{apiKey}` (success 202)
- CLI: `aws apigateway delete-api-key`
- boto3: `delete_api_key` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteApiKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `apiKey` | string | uri | yes |  | The identifier of the ApiKey resource to be deleted. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteAuthorizer`

- Deletes an existing Authorizer resource.
- HTTP: `DELETE /restapis/{restApiId}/authorizers/{authorizerId}` (success 202)
- CLI: `aws apigateway delete-authorizer`
- boto3: `delete_authorizer` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteAuthorizerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `authorizerId` | string | uri | yes |  | The identifier of the Authorizer resource. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteBasePathMapping`

- Deletes the BasePathMapping resource.
- HTTP: `DELETE /domainnames/{domainName}/basepathmappings/{basePath}` (success 202)
- CLI: `aws apigateway delete-base-path-mapping`
- boto3: `delete_base_path_mapping` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteBasePathMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainName` | string | uri | yes |  | The domain name of the BasePathMapping resource to delete. |
| `domainNameId` | string | query `domainNameId` | no |  | The identifier for the domain name resource. Supported only for private custom domain names. |
| `basePath` | string | uri | yes |  | The base path name of the BasePathMapping resource to delete.<br>To specify an empty base path, set this parameter to `'(none)'`. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteClientCertificate`

- Deletes the ClientCertificate resource.
- HTTP: `DELETE /clientcertificates/{clientCertificateId}` (success 202)
- CLI: `aws apigateway delete-client-certificate`
- boto3: `delete_client_certificate` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteClientCertificateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientCertificateId` | string | uri | yes |  | The identifier of the ClientCertificate resource to be deleted. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteDeployment`

- Deletes a Deployment resource. Deleting a deployment will only succeed if there are no Stage resources associated with it.
- HTTP: `DELETE /restapis/{restApiId}/deployments/{deploymentId}` (success 202)
- CLI: `aws apigateway delete-deployment`
- boto3: `delete_deployment` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `deploymentId` | string | uri | yes |  | The identifier of the Deployment resource to delete. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteDocumentationPart`

- Deletes a documentation part
- HTTP: `DELETE /restapis/{restApiId}/documentation/parts/{documentationPartId}` (success 202)
- CLI: `aws apigateway delete-documentation-part`
- boto3: `delete_documentation_part` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteDocumentationPartRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `documentationPartId` | string | uri | yes |  | The identifier of the to-be-deleted documentation part. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteDocumentationVersion`

- Deletes a documentation version.
- HTTP: `DELETE /restapis/{restApiId}/documentation/versions/{documentationVersion}` (success 202)
- CLI: `aws apigateway delete-documentation-version`
- boto3: `delete_documentation_version` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteDocumentationVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `documentationVersion` | string | uri | yes |  | The version identifier of a to-be-deleted documentation snapshot. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteDomainName`

- Deletes the DomainName resource.
- HTTP: `DELETE /domainnames/{domainName}` (success 202)
- CLI: `aws apigateway delete-domain-name`
- boto3: `delete_domain_name` (client `apigateway`)
- IAM actions: `apigateway:DELETE`, `apigateway:RemoveCertificateFromDomain`

Request (`DeleteDomainNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainName` | string | uri | yes |  | The name of the DomainName resource to be deleted. |
| `domainNameId` | string | query `domainNameId` | no |  | The identifier for the domain name resource. Supported only for private custom domain names. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteDomainNameAccessAssociation`

- Deletes the DomainNameAccessAssociation resource.<br>Only the Amazon Web Services account that created the DomainNameAccessAssociation resource can delete it. To stop an access association source in another Amazon Web Services account from accessing your private custom domain name, use the RejectDomainNameAccessAssociation operation.
- HTTP: `DELETE /domainnameaccessassociations/{domainNameAccessAssociationArn}` (success 202)
- CLI: `aws apigateway delete-domain-name-access-association`
- boto3: `delete_domain_name_access_association` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteDomainNameAccessAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainNameAccessAssociationArn` | string | uri | yes |  | The ARN of the domain name access association resource. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteGatewayResponse`

- Clears any customization of a GatewayResponse of a specified response type on the given RestApi and resets it with the default settings.
- HTTP: `DELETE /restapis/{restApiId}/gatewayresponses/{responseType}` (success 202)
- CLI: `aws apigateway delete-gateway-response`
- boto3: `delete_gateway_response` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteGatewayResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `responseType` | [GatewayResponseType](shapes-1.md#gatewayresponsetype) | uri | yes |  | The response type of the associated GatewayResponse. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteIntegration`

- Represents a delete integration.
- HTTP: `DELETE /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration` (success 204)
- CLI: `aws apigateway delete-integration`
- boto3: `delete_integration` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | Specifies a delete integration request's resource identifier. |
| `httpMethod` | string | uri | yes |  | Specifies a delete integration request's HTTP method. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteIntegrationResponse`

- Represents a delete integration response.
- HTTP: `DELETE /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}` (success 204)
- CLI: `aws apigateway delete-integration-response`
- boto3: `delete_integration_response` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteIntegrationResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | Specifies a delete integration response request's resource identifier. |
| `httpMethod` | string | uri | yes |  | Specifies a delete integration response request's HTTP method. |
| `statusCode` | string | uri | yes | pattern `^[1-5]\d\d$` | Specifies a delete integration response request's status code. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteMethod`

- Deletes an existing Method resource.
- HTTP: `DELETE /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}` (success 204)
- CLI: `aws apigateway delete-method`
- boto3: `delete_method` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteMethodRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The Resource identifier for the Method resource. |
| `httpMethod` | string | uri | yes |  | The HTTP verb of the Method resource. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteMethodResponse`

- Deletes an existing MethodResponse resource.
- HTTP: `DELETE /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}` (success 204)
- CLI: `aws apigateway delete-method-response`
- boto3: `delete_method_response` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteMethodResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The Resource identifier for the MethodResponse resource. |
| `httpMethod` | string | uri | yes |  | The HTTP verb of the Method resource. |
| `statusCode` | string | uri | yes | pattern `^[1-5]\d\d$` | The status code identifier for the MethodResponse resource. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteModel`

- Deletes a model.
- HTTP: `DELETE /restapis/{restApiId}/models/{modelName}` (success 202)
- CLI: `aws apigateway delete-model`
- boto3: `delete_model` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `modelName` | string | uri | yes |  | The name of the model to delete. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteRequestValidator`

- Deletes a RequestValidator of a given RestApi.
- HTTP: `DELETE /restapis/{restApiId}/requestvalidators/{requestValidatorId}` (success 202)
- CLI: `aws apigateway delete-request-validator`
- boto3: `delete_request_validator` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteRequestValidatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `requestValidatorId` | string | uri | yes |  | The identifier of the RequestValidator to be deleted. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteResource`

- Deletes a Resource resource.
- HTTP: `DELETE /restapis/{restApiId}/resources/{resourceId}` (success 202)
- CLI: `aws apigateway delete-resource`
- boto3: `delete_resource` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The identifier of the Resource resource. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteRestApi`

- Deletes the specified API.
- HTTP: `DELETE /restapis/{restApiId}` (success 202)
- CLI: `aws apigateway delete-rest-api`
- boto3: `delete_rest_api` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteRestApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteStage`

- Deletes a Stage resource.
- HTTP: `DELETE /restapis/{restApiId}/stages/{stageName}` (success 202)
- CLI: `aws apigateway delete-stage`
- boto3: `delete_stage` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteStageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `stageName` | string | uri | yes |  | The name of the Stage resource to delete. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteUsagePlan`

- Deletes a usage plan of a given plan Id.
- HTTP: `DELETE /usageplans/{usagePlanId}` (success 202)
- CLI: `aws apigateway delete-usage-plan`
- boto3: `delete_usage_plan` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteUsagePlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `usagePlanId` | string | uri | yes |  | The Id of the to-be-deleted usage plan. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteUsagePlanKey`

- Deletes a usage plan key and remove the underlying API key from the associated usage plan.
- HTTP: `DELETE /usageplans/{usagePlanId}/keys/{keyId}` (success 202)
- CLI: `aws apigateway delete-usage-plan-key`
- boto3: `delete_usage_plan_key` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteUsagePlanKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `usagePlanId` | string | uri | yes |  | The Id of the UsagePlan resource representing the usage plan containing the to-be-deleted UsagePlanKey resource representing a plan customer. |
| `keyId` | string | uri | yes |  | The Id of the UsagePlanKey resource to be deleted. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteVpcLink`

- Deletes an existing VpcLink of a specified identifier.
- HTTP: `DELETE /vpclinks/{vpcLinkId}` (success 202)
- CLI: `aws apigateway delete-vpc-link`
- boto3: `delete_vpc_link` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`DeleteVpcLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vpcLinkId` | string | uri | yes |  | The identifier of the VpcLink. It is used in an Integration to reference this VpcLink. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `FlushStageAuthorizersCache`

- Flushes all authorizer cache entries on a stage.
- HTTP: `DELETE /restapis/{restApiId}/stages/{stageName}/cache/authorizers` (success 202)
- CLI: `aws apigateway flush-stage-authorizers-cache`
- boto3: `flush_stage_authorizers_cache` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`FlushStageAuthorizersCacheRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `stageName` | string | uri | yes |  | The name of the stage to flush. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `FlushStageCache`

- Flushes a stage's cache.
- HTTP: `DELETE /restapis/{restApiId}/stages/{stageName}/cache/data` (success 202)
- CLI: `aws apigateway flush-stage-cache`
- boto3: `flush_stage_cache` (client `apigateway`)
- IAM actions: `apigateway:DELETE`

Request (`FlushStageCacheRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `stageName` | string | uri | yes |  | The name of the stage to flush its cache. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GenerateClientCertificate`

- Generates a ClientCertificate resource.
- HTTP: `POST /clientcertificates` (success 201)
- CLI: `aws apigateway generate-client-certificate`
- boto3: `generate_client_certificate` (client `apigateway`)
- IAM actions: `apigateway:POST`, `apigateway:PUT`

Request (`GenerateClientCertificateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `description` | string | body | no |  | The description of the ClientCertificate. |
| `tags` | map<string, string> | body | no |  | The key-value map of strings. The valid character set is [a-zA-Z+-=.\_:/]. The tag key can be up to 128 characters and must not start with `aws:`. The tag value can be up to 256 characters. |

Response (`ClientCertificate`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientCertificateId` | string | body |  | The identifier of the client certificate. |
| `description` | string | body |  | The description of the client certificate. |
| `pemEncodedCertificate` | string | body |  | The PEM-encoded public key of the client certificate, which can be used to configure certificate authentication in the integration endpoint . |
| `createdDate` | timestamp | body |  | The timestamp when the client certificate was created. |
| `expirationDate` | timestamp | body |  | The timestamp when the client certificate will expire. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetAccount`

- Gets information about the current Account resource.
- HTTP: `GET /account` (success 200)
- CLI: `aws apigateway get-account`
- boto3: `get_account` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetAccountRequest`):

(no members)

Response (`Account`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cloudwatchRoleArn` | string | body |  | The ARN of an Amazon CloudWatch role for the current Account. |
| `throttleSettings` | [ThrottleSettings](shapes-1.md#throttlesettings) | body |  | Specifies the API request limits configured for the current Account. |
| `features` | list<string> | body |  | A list of features supported for the account. When usage plans are enabled, the features list will include an entry of `"UsagePlans"`. |
| `apiKeyVersion` | string | body |  | The version of the API keys used for the account. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetApiKey`

- Gets information about the current ApiKey resource.
- HTTP: `GET /apikeys/{apiKey}` (success 200)
- CLI: `aws apigateway get-api-key`
- boto3: `get_api_key` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetApiKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `apiKey` | string | uri | yes |  | The identifier of the ApiKey resource. |
| `includeValue` | boolean | query `includeValue` | no |  | A boolean flag to specify whether (`true`) or not (`false`) the result contains the key value. |

Response (`ApiKey`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier of the API Key. |
| `value` | string | body |  | The value of the API Key. |
| `name` | string | body |  | The name of the API Key. |
| `customerId` | string | body |  | An Amazon Web Services Marketplace customer identifier, when integrating with the Amazon Web Services SaaS Marketplace. |
| `description` | string | body |  | The description of the API Key. |
| `enabled` | boolean | body | model default `false` | Specifies whether the API Key can be used by callers. |
| `createdDate` | timestamp | body |  | The timestamp when the API Key was created. |
| `lastUpdatedDate` | timestamp | body |  | The timestamp when the API Key was last updated. |
| `stageKeys` | list<string> | body |  | A list of Stage resources that are associated with the ApiKey resource. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetApiKeys`

- Gets information about the current ApiKeys resource.
- HTTP: `GET /apikeys` (success 200)
- CLI: `aws apigateway get-api-keys`
- boto3: `get_api_keys` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetApiKeysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |
| `nameQuery` | string | query `name` | no |  | The name of queried API keys. |
| `customerId` | string | query `customerId` | no |  | The identifier of a customer in Amazon Web Services Marketplace or an external system, such as a developer portal. |
| `includeValues` | boolean | query `includeValues` | no |  | A boolean flag to specify whether (`true`) or not (`false`) the result contains key values. |

Response (`ApiKeys`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `warnings` | list<string> | body |  | A list of warning messages logged during the import of API keys when the `failOnWarnings` option is set to true. |
| `items` | list<[ApiKey](shapes-1.md#apikey)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetAuthorizer`

- Describe an existing Authorizer resource.
- HTTP: `GET /restapis/{restApiId}/authorizers/{authorizerId}` (success 200)
- CLI: `aws apigateway get-authorizer`
- boto3: `get_authorizer` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetAuthorizerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `authorizerId` | string | uri | yes |  | The identifier of the Authorizer resource. |

Response (`Authorizer`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier for the authorizer resource. |
| `name` | string | body |  | The name of the authorizer. |
| `type` | [AuthorizerType](shapes-1.md#authorizertype) | body |  | The authorizer type. Valid values are `TOKEN` for a Lambda function using a single authorization token submitted in a custom header, `REQUEST` for a Lambda function using incoming request parameters, `COGNITO_USER_POOLS` for using an Amazon Cognito user pool, and `JWT` for using a native JWT authorizer with the trusted issuers, audiences, and signing algorithms that you declare. |
| `providerARNs` | list<string> | body |  | A list of the Amazon Cognito user pool ARNs for the `COGNITO_USER_POOLS` authorizer. Each element is of this format: `arn:aws:cognito-idp:{region}:{account_id}:userpool/{user_pool_id}`. For a `TOKEN` or `REQUEST` authorizer, this is not defined. This property is not supported for `JWT` authorizers. |
| `authType` | string | body |  | Optional customer-defined field, used in OpenAPI imports and exports without functional impact. |
| `authorizerUri` | string | body |  | Specifies the authorizer's Uniform Resource Identifier (URI). For `TOKEN` or `REQUEST` authorizers, this must be a well-formed Lambda function URI, for example, `arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:{account_id}:function:{lambda_function_name}/invocations`. In general, the URI has this form `arn:aws:apigateway:{region}:lambda:path/{service_api}`, where `{region}` is the same as the region hosting the Lambda function, `path` indicates that the remaining substring in the URI should be treated as the path to the resource, including the initial `/`. For Lambda functions, this is usually of the form `/2015-03-31/functions/[FunctionARN]/invocations`. This property is not supported for `JWT` authorizers. |
| `authorizerCredentials` | string | body |  | Specifies the required credentials as an IAM role for API Gateway to invoke the authorizer. To specify an IAM role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To use resource-based permissions on the Lambda function, specify null. This property is not supported for `JWT` authorizers. |
| `identitySource` | string | body |  | The identity source for which authorization is requested. For a `TOKEN` or `COGNITO_USER_POOLS` authorizer, this is required and specifies the request header mapping expression for the custom header holding the authorization token submitted by the client. For example, if the token header name is `Auth`, the header mapping expression is `method.request.header.Auth`. For the `REQUEST` authorizer, this is required when authorization caching is enabled. The value is a comma-separated string of one or more mapping expressions of the specified request parameters. For example, if an `Auth` header, a `Name` query string parameter are defined as identity sources, this value is `method.request.header.Auth`, `method.request.querystring.Name`. These parameters will be used to derive the authorization caching key and to perform runtime validation of the `REQUEST` authorizer by verifying all of the identity-related request parameters are present, not null and non-empty. Only when this is true does the authorizer invoke the authorizer Lambda function, otherwise, it returns a 401 Unauthorized response without calling the Lambda function. The valid value is a string of comma-separated mapping expressions of the specified request parameters. When the authorization caching is not enabled, this property is optional. For a `JWT` authorizer, this is required and must be a single request-header mapping expression, `method.request.header.<name>`, for example, `method.request.header.Authorization`. Query string parameters are not supported, and there is no default. |
| `identityValidationExpression` | string | body |  | A validation expression for the incoming identity token. For `TOKEN` authorizers, this value is a regular expression. For `COGNITO_USER_POOLS` authorizers, API Gateway will match the `aud` field of the incoming token from the client against the specified regular expression. It will invoke the authorizer's Lambda function when there is a match. Otherwise, it will return a 401 Unauthorized response without calling the Lambda function. The validation expression does not apply to the `REQUEST` or `JWT` authorizer. |
| `authorizerResultTtlInSeconds` | integer | body |  | The TTL in seconds of cached authorizer results. If it equals 0, authorization caching is disabled. If it is greater than 0, API Gateway will cache authorizer responses. If this field is not set, the default value is 300. The maximum value is 3600, or 1 hour. This property is not supported for `JWT` authorizers. |
| `jwtConfiguration` | [JwtConfiguration](shapes-1.md#jwtconfiguration) | body |  | The configuration returned for a JWT authorizer. This field is present only when `type` is `JWT`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetAuthorizers`

- Describe an existing Authorizers resource.
- HTTP: `GET /restapis/{restApiId}/authorizers` (success 200)
- CLI: `aws apigateway get-authorizers`
- boto3: `get_authorizers` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetAuthorizersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`Authorizers`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[Authorizer](shapes-1.md#authorizer)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetBasePathMapping`

- Describe a BasePathMapping resource.
- HTTP: `GET /domainnames/{domainName}/basepathmappings/{basePath}` (success 200)
- CLI: `aws apigateway get-base-path-mapping`
- boto3: `get_base_path_mapping` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetBasePathMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainName` | string | uri | yes |  | The domain name of the BasePathMapping resource to be described. |
| `domainNameId` | string | query `domainNameId` | no |  | The identifier for the domain name resource. Supported only for private custom domain names. |
| `basePath` | string | uri | yes |  | The base path name that callers of the API must provide as part of the URL after the domain name. This value must be unique for all of the mappings across a single API. Specify '(none)' if you do not want callers to specify any base path name after the domain name. |

Response (`BasePathMapping`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `basePath` | string | body |  | The base path name that callers of the API must provide as part of the URL after the domain name. |
| `restApiId` | string | body |  | The string identifier of the associated RestApi. |
| `stage` | string | body |  | The name of the associated stage. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetBasePathMappings`

- Represents a collection of BasePathMapping resources.
- HTTP: `GET /domainnames/{domainName}/basepathmappings` (success 200)
- CLI: `aws apigateway get-base-path-mappings`
- boto3: `get_base_path_mappings` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetBasePathMappingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainName` | string | uri | yes |  | The domain name of a BasePathMapping resource. |
| `domainNameId` | string | query `domainNameId` | no |  | The identifier for the domain name resource. Supported only for private custom domain names. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`BasePathMappings`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[BasePathMapping](shapes-1.md#basepathmapping)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetClientCertificate`

- Gets information about the current ClientCertificate resource.
- HTTP: `GET /clientcertificates/{clientCertificateId}` (success 200)
- CLI: `aws apigateway get-client-certificate`
- boto3: `get_client_certificate` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetClientCertificateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientCertificateId` | string | uri | yes |  | The identifier of the ClientCertificate resource to be described. |

Response (`ClientCertificate`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientCertificateId` | string | body |  | The identifier of the client certificate. |
| `description` | string | body |  | The description of the client certificate. |
| `pemEncodedCertificate` | string | body |  | The PEM-encoded public key of the client certificate, which can be used to configure certificate authentication in the integration endpoint . |
| `createdDate` | timestamp | body |  | The timestamp when the client certificate was created. |
| `expirationDate` | timestamp | body |  | The timestamp when the client certificate will expire. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetClientCertificates`

- Gets a collection of ClientCertificate resources.
- HTTP: `GET /clientcertificates` (success 200)
- CLI: `aws apigateway get-client-certificates`
- boto3: `get_client_certificates` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetClientCertificatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`ClientCertificates`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ClientCertificate](shapes-1.md#clientcertificate)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetDeployment`

- Gets information about a Deployment resource.
- HTTP: `GET /restapis/{restApiId}/deployments/{deploymentId}` (success 200)
- CLI: `aws apigateway get-deployment`
- boto3: `get_deployment` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `deploymentId` | string | uri | yes |  | The identifier of the Deployment resource to get information about. |
| `embed` | list<string> | query `embed` | no |  | A query parameter to retrieve the specified embedded resources of the returned Deployment resource in the response. In a REST API call, this `embed` parameter value is a list of comma-separated strings, as in `GET /restapis/{restapi_id}/deployments/{deployment_id}?embed=var1,var2`. The SDK and other platform-dependent libraries might use a different format for the list. Currently, this request supports only retrieval of the embedded API summary this way. Hence, the parameter value must be a single-valued list containing only the `"apisummary"` string. For example, `GET /restapis/{restapi_id}/deployments/{deployment_id}?embed=apisummary`. |

Response (`Deployment`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier for the deployment resource. |
| `description` | string | body |  | The description for the deployment resource. |
| `createdDate` | timestamp | body |  | The date and time that the deployment resource was created. |
| `apiSummary` | map<string, map<string, [MethodSnapshot](shapes-1.md#methodsnapshot)>> | body |  | A summary of the RestApi at the date and time that the deployment resource was created. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetDeployments`

- Gets information about a Deployments collection.
- HTTP: `GET /restapis/{restApiId}/deployments` (success 200)
- CLI: `aws apigateway get-deployments`
- boto3: `get_deployments` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetDeploymentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`Deployments`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[Deployment](shapes-1.md#deployment)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetDocumentationPart`

- Gets a documentation part.
- HTTP: `GET /restapis/{restApiId}/documentation/parts/{documentationPartId}` (success 200)
- CLI: `aws apigateway get-documentation-part`
- boto3: `get_documentation_part` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetDocumentationPartRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `documentationPartId` | string | uri | yes |  | The string identifier of the associated RestApi. |

Response (`DocumentationPart`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The DocumentationPart identifier, generated by API Gateway when the `DocumentationPart` is created. |
| `location` | [DocumentationPartLocation](shapes-1.md#documentationpartlocation) | body |  | The location of the API entity to which the documentation applies. Valid fields depend on the targeted API entity type. All the valid location fields are not required. If not explicitly specified, a valid location field is treated as a wildcard and associated documentation content may be inherited by matching entities, unless overridden. |
| `properties` | string | body |  | A content map of API-specific key-value pairs describing the targeted API entity. The map must be encoded as a JSON string, e.g., `"{ \"description\": \"The API does ...\" }"`. Only OpenAPI-compliant documentation-related fields from the properties map are exported and, hence, published as part of the API entity definitions, while the original documentation parts are exported in a OpenAPI extension of `x-amazon-apigateway-documentation`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetDocumentationParts`

- Gets documentation parts.
- HTTP: `GET /restapis/{restApiId}/documentation/parts` (success 200)
- CLI: `aws apigateway get-documentation-parts`
- boto3: `get_documentation_parts` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetDocumentationPartsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `type` | [DocumentationPartType](shapes-1.md#documentationparttype) | query `type` | no |  | The type of API entities of the to-be-retrieved documentation parts. |
| `nameQuery` | string | query `name` | no |  | The name of API entities of the to-be-retrieved documentation parts. |
| `path` | string | query `path` | no |  | The path of API entities of the to-be-retrieved documentation parts. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |
| `locationStatus` | [LocationStatusType](shapes-1.md#locationstatustype) | query `locationStatus` | no |  | The status of the API documentation parts to retrieve. Valid values are `DOCUMENTED` for retrieving DocumentationPart resources with content and `UNDOCUMENTED` for DocumentationPart resources without content. |

Response (`DocumentationParts`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DocumentationPart](shapes-1.md#documentationpart)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetDocumentationVersion`

- Gets a documentation version.
- HTTP: `GET /restapis/{restApiId}/documentation/versions/{documentationVersion}` (success 200)
- CLI: `aws apigateway get-documentation-version`
- boto3: `get_documentation_version` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetDocumentationVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `documentationVersion` | string | uri | yes |  | The version identifier of the to-be-retrieved documentation snapshot. |

Response (`DocumentationVersion`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `version` | string | body |  | The version identifier of the API documentation snapshot. |
| `createdDate` | timestamp | body |  | The date when the API documentation snapshot is created. |
| `description` | string | body |  | The description of the API documentation snapshot. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetDocumentationVersions`

- Gets documentation versions.
- HTTP: `GET /restapis/{restApiId}/documentation/versions` (success 200)
- CLI: `aws apigateway get-documentation-versions`
- boto3: `get_documentation_versions` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetDocumentationVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`DocumentationVersions`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DocumentationVersion](shapes-1.md#documentationversion)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateApiKey`: the model description of `generateDistinctId` says "Specifies whether (true) or not (false) the key identifier is distinct from the created API key value. This parameter is deprecated and should not be used.".
- Mentions deprecation: input members of the operation `CreateApiKey`: the model description of `stageKeys` says "DEPRECATED FOR USAGE PLANS - Specifies stages associated with the API key." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: input members of the operation `CreateDomainName`: the model description of `certificateBody` says "[Deprecated] The body of the server certificate that will be used by edge-optimized endpoint or private endpoint for this domain name provided by your certificate authority."; the model description of `certificatePrivateKey` says "[Deprecated] Your edge-optimized endpoint's domain name certificate's private key."; the model description of `certificateChain` says "[Deprecated] The intermediate certificates and optionally the root certificate, one after the other without any blank lines, used by an edge-optimized endpoint for this domain name. If you include the root certificate, your certificate chain must start with intermediate certificates and end with the root certificate. Use the intermediate certificates that were provided by your certificate authority. Do not include any intermediaries that are not in the chain of trust path.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/apigateway/2015-07-09/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `Stage.methodSettings` says or `/\*/\*` for overriding all methods in the stage.; the backslashes are Markdown escapes left inside the code element (a code span shows them literally); the key for all methods is `/*/*` (resource path `/*` and HTTP method `*`). The API Reference page of `Stage` (https://docs.aws.amazon.com/apigateway/latest/api/API_Stage.html, retrieved 2026-12-13) repeats the model text. The CloudFormation Template Reference (AWS::ApiGateway::Stage MethodSetting, `HttpMethod` / `ResourcePath`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-apigateway-stage-methodsetting.html, retrieved 2026-12-13) states "To apply settings to multiple resources and methods, specify an asterisk (`*`) for the `HttpMethod` and `/*` for the `ResourcePath`.". The table shows the corrected text "A map that defines the method settings for a Stage resource. Keys (designated as `/{method_setting_key` below) are method paths defined as `{resource_path}/{http_method}` for an individual method override, or `/*/*` for overriding all methods in the stage." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/apigateway/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
