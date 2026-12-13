---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json
---

# Amazon API Gateway operations (api-gateway) (part 3/3)

## Signature / Usage

Operations of `api-gateway` (sdkId `API Gateway`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateBasePathMapping`, built from the `smithy.api#http` trait; no values or body.

```http
PATCH /domainnames/{domainName}/basepathmappings/{basePath} HTTP/1.1
```

## Options / Props

### `UpdateBasePathMapping`

- Changes information about the BasePathMapping resource.
- HTTP: `PATCH /domainnames/{domainName}/basepathmappings/{basePath}` (success 200)
- CLI: `aws apigateway update-base-path-mapping`
- boto3: `update_base_path_mapping` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateBasePathMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainName` | string | uri | yes |  | The domain name of the BasePathMapping resource to change. |
| `domainNameId` | string | query `domainNameId` | no |  | The identifier for the domain name resource. Supported only for private custom domain names. |
| `basePath` | string | uri | yes |  | The base path of the BasePathMapping resource to change.<br>To specify an empty base path, set this parameter to `'(none)'`. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`BasePathMapping`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `basePath` | string | body |  | The base path name that callers of the API must provide as part of the URL after the domain name. |
| `restApiId` | string | body |  | The string identifier of the associated RestApi. |
| `stage` | string | body |  | The name of the associated stage. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateClientCertificate`

- Changes information about an ClientCertificate resource.
- HTTP: `PATCH /clientcertificates/{clientCertificateId}` (success 200)
- CLI: `aws apigateway update-client-certificate`
- boto3: `update_client_certificate` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateClientCertificateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientCertificateId` | string | uri | yes |  | The identifier of the ClientCertificate resource to be updated. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`ClientCertificate`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientCertificateId` | string | body |  | The identifier of the client certificate. |
| `description` | string | body |  | The description of the client certificate. |
| `pemEncodedCertificate` | string | body |  | The PEM-encoded public key of the client certificate, which can be used to configure certificate authentication in the integration endpoint . |
| `createdDate` | timestamp | body |  | The timestamp when the client certificate was created. |
| `expirationDate` | timestamp | body |  | The timestamp when the client certificate will expire. |
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateDeployment`

- Changes information about a Deployment resource.
- HTTP: `PATCH /restapis/{restApiId}/deployments/{deploymentId}` (success 200)
- CLI: `aws apigateway update-deployment`
- boto3: `update_deployment` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `deploymentId` | string | uri | yes |  | The replacement identifier for the Deployment resource to change information about. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`Deployment`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier for the deployment resource. |
| `description` | string | body |  | The description for the deployment resource. |
| `createdDate` | timestamp | body |  | The date and time that the deployment resource was created. |
| `apiSummary` | map<string, map<string, [MethodSnapshot](shapes-1.md#methodsnapshot)>> | body |  | A summary of the RestApi at the date and time that the deployment resource was created. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateDocumentationPart`

- Updates a documentation part.
- HTTP: `PATCH /restapis/{restApiId}/documentation/parts/{documentationPartId}` (success 200)
- CLI: `aws apigateway update-documentation-part`
- boto3: `update_documentation_part` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateDocumentationPartRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `documentationPartId` | string | uri | yes |  | The identifier of the to-be-updated documentation part. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`DocumentationPart`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The DocumentationPart identifier, generated by API Gateway when the `DocumentationPart` is created. |
| `location` | [DocumentationPartLocation](shapes-1.md#documentationpartlocation) | body |  | The location of the API entity to which the documentation applies. Valid fields depend on the targeted API entity type. All the valid location fields are not required. If not explicitly specified, a valid location field is treated as a wildcard and associated documentation content may be inherited by matching entities, unless overridden. |
| `properties` | string | body |  | A content map of API-specific key-value pairs describing the targeted API entity. The map must be encoded as a JSON string, e.g., `"{ \"description\": \"The API does ...\" }"`. Only OpenAPI-compliant documentation-related fields from the properties map are exported and, hence, published as part of the API entity definitions, while the original documentation parts are exported in a OpenAPI extension of `x-amazon-apigateway-documentation`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateDocumentationVersion`

- Updates a documentation version.
- HTTP: `PATCH /restapis/{restApiId}/documentation/versions/{documentationVersion}` (success 200)
- CLI: `aws apigateway update-documentation-version`
- boto3: `update_documentation_version` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateDocumentationVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `documentationVersion` | string | uri | yes |  | The version identifier of the to-be-updated documentation version. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`DocumentationVersion`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `version` | string | body |  | The version identifier of the API documentation snapshot. |
| `createdDate` | timestamp | body |  | The date when the API documentation snapshot is created. |
| `description` | string | body |  | The description of the API documentation snapshot. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateDomainName`

- Changes information about the DomainName resource.
- HTTP: `PATCH /domainnames/{domainName}` (success 200)
- CLI: `aws apigateway update-domain-name`
- boto3: `update_domain_name` (client `apigateway`)
- IAM actions: `apigateway:AddCertificateToDomain`, `apigateway:PATCH`, `apigateway:RemoveCertificateFromDomain`, `apigateway:UpdateDomainNameManagementPolicy`, `apigateway:UpdateDomainNamePolicy`

Request (`UpdateDomainNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainName` | string | uri | yes |  | The name of the DomainName resource to be changed. |
| `domainNameId` | string | query `domainNameId` | no |  | The identifier for the domain name resource. Supported only for private custom domain names. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateGatewayResponse`

- Updates a GatewayResponse of a specified response type on the given RestApi.
- HTTP: `PATCH /restapis/{restApiId}/gatewayresponses/{responseType}` (success 200)
- CLI: `aws apigateway update-gateway-response`
- boto3: `update_gateway_response` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateGatewayResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `responseType` | [GatewayResponseType](shapes-1.md#gatewayresponsetype) | uri | yes |  | The response type of the associated GatewayResponse. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`GatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `responseType` | [GatewayResponseType](shapes-1.md#gatewayresponsetype) | body |  | The response type of the associated GatewayResponse. |
| `statusCode` | string | body | pattern `^[1-5]\d\d$` | The HTTP status code for this GatewayResponse. |
| `responseParameters` | map<string, string> | body |  | Response parameters (paths, query strings and headers) of the GatewayResponse as a string-to-string map of key-value pairs. |
| `responseTemplates` | map<string, string> | body |  | Response templates of the GatewayResponse as a string-to-string map of key-value pairs. |
| `defaultResponse` | boolean | body | model default `false` | A Boolean flag to indicate whether this GatewayResponse is the default gateway response (`true`) or not (`false`). A default gateway response is one generated by API Gateway without any customization by an API developer. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateIntegration`

- Represents an update integration.
- HTTP: `PATCH /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration` (success 200)
- CLI: `aws apigateway update-integration`
- boto3: `update_integration` (client `apigateway`)
- IAM actions: `apigateway:PATCH`, `iam:PassRole`

Request (`UpdateIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | Represents an update integration request's resource identifier. |
| `httpMethod` | string | uri | yes |  | Represents an update integration request's HTTP method. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`Integration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `type` | [IntegrationType](shapes-1.md#integrationtype) | body |  | Specifies an API method integration type. The valid value is one of the following:<br>For the HTTP and HTTP proxy integrations, each integration can specify a protocol (`http/https`), port and path. Standard 80 and 443 ports are supported as well as custom ports above 1024. An HTTP or HTTP proxy integration with a `connectionType` of `VPC_LINK` is referred to as a private integration and uses a VpcLink to connect API Gateway to a network load balancer of a VPC. |
| `httpMethod` | string | body |  | Specifies the integration's HTTP method type. For the Type property, if you specify `MOCK`, this property is optional. For Lambda integrations, you must set the integration method to `POST`. For all other types, you must specify this property. |
| `uri` | string | body |  | Specifies Uniform Resource Identifier (URI) of the integration endpoint.<br>For `HTTP` or `HTTP_PROXY` integrations, the URI must be a fully formed, encoded HTTP(S) URL according to the RFC-3986 specification for standard integrations. If `connectionType` is `VPC_LINK` specify the Network Load Balancer DNS name. For `AWS` or `AWS_PROXY` integrations, the URI is of the form `arn:aws:apigateway:{region}:{subdomain.service\|service}:path\|action/{service_api}`. Here, {Region} is the API Gateway region (e.g., us-east-1); {service} is the name of the integrated Amazon Web Services service (e.g., s3); and {subdomain} is a designated subdomain supported by certain Amazon Web Services service for fast host-name lookup. action can be used for an Amazon Web Services service action-based API, using an Action={name}&{p1}={v1}&p2={v2}... query string. The ensuing {service_api} refers to a supported action {name} plus any required input parameters. Alternatively, path can be used for an Amazon Web Services service path-based API. The ensuing service_api refers to the path to an Amazon Web Services service resource, including the region of the integrated Amazon Web Services service, if applicable. For example, for integration with the S3 API of GetObject, the uri can be either `arn:aws:apigateway:us-west-2:s3:action/GetObject&Bucket={bucket}&Key={key}` or `arn:aws:apigateway:us-west-2:s3:path/{bucket}/{key}` |
| `connectionType` | [ConnectionType](shapes-1.md#connectiontype) | body |  | The type of the network connection to the integration endpoint. The valid value is `INTERNET` for connections through the public routable internet or `VPC_LINK` for private connections between API Gateway and a network load balancer in a VPC. The default value is `INTERNET`. |
| `connectionId` | string | body |  | The ID of the VpcLink used for the integration when `connectionType=VPC_LINK` and undefined, otherwise. |
| `credentials` | string | body |  | Specifies the credentials required for the integration, if any. For Amazon Web Services integrations, three options are available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify the string `arn:aws:iam::*:user/*`. To use resource-based permissions on supported Amazon Web Services services, specify null. |
| `requestParameters` | map<string, string> | body |  | A key-value map specifying request parameters that are passed from the method request to the back end. The key is an integration request parameter name and the associated value is a method request parameter value or static value that must be enclosed within single quotes and pre-encoded as required by the back end. The method request parameter value must match the pattern of `method.request.{location}.{name}`, where `location` is `querystring`, `path`, or `header` and `name` must be a valid and unique method request parameter name. |
| `requestTemplates` | map<string, string> | body |  | Represents a map of Velocity templates that are applied on the request payload based on the value of the Content-Type header sent by the client. The content type value is the key in this map, and the template (as a String) is the value. |
| `passthroughBehavior` | string | body |  | Specifies how the method request body of an unmapped content type will be passed through the integration request to the back end without transformation. A content type is unmapped if no mapping template is defined in the integration or the content type does not match any of the mapped content types, as specified in `requestTemplates`. The valid value is one of the following: `WHEN_NO_MATCH`: passes the method request body through the integration request to the back end without transformation when the method request content type does not match any content type associated with the mapping templates defined in the integration request. `WHEN_NO_TEMPLATES`: passes the method request body through the integration request to the back end without transformation when no mapping template is defined in the integration request. If a template is defined when this option is selected, the method request of an unmapped content-type will be rejected with an HTTP 415 Unsupported Media Type response. `NEVER`: rejects the method request with an HTTP 415 Unsupported Media Type response when either the method request content type does not match any content type associated with the mapping templates defined in the integration request or no mapping template is defined in the integration request. |
| `contentHandling` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body |  | Specifies how to handle request payload content type conversions. Supported values are `CONVERT_TO_BINARY` and `CONVERT_TO_TEXT`, with the following behaviors:<br>If this property is not defined, the request payload will be passed through from the method request to integration request without modification, provided that the `passthroughBehavior` is configured to support payload pass-through. |
| `timeoutInMillis` | integer | body | model default `0` | Custom timeout between 50 and 29,000 milliseconds. The default value is 29,000 milliseconds or 29 seconds. You can increase the default value to longer than 29 seconds for Regional or private APIs only. |
| `cacheNamespace` | string | body |  | Specifies a group of related cached parameters. By default, API Gateway uses the resource ID as the `cacheNamespace`. You can specify the same `cacheNamespace` across resources to return the same cached data for requests to different resources. |
| `cacheKeyParameters` | list<string> | body |  | A list of request parameters whose values API Gateway caches. To be valid values for `cacheKeyParameters`, these parameters must also be specified for Method `requestParameters`. |
| `integrationResponses` | map<string, [IntegrationResponse](shapes-1.md#integrationresponse)> | body |  | Specifies the integration's responses. |
| `tlsConfig` | [TlsConfig](shapes-1.md#tlsconfig) | body |  | Specifies the TLS configuration for an integration. |
| `responseTransferMode` | [ResponseTransferMode](shapes-1.md#responsetransfermode) | body |  | The response transfer mode of the integration. |
| `integrationTarget` | string | body |  | The ALB or NLB ARN to send the request to. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateIntegrationResponse`

- Represents an update integration response.
- HTTP: `PATCH /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}` (success 200)
- CLI: `aws apigateway update-integration-response`
- boto3: `update_integration_response` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateIntegrationResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | Specifies an update integration response request's resource identifier. |
| `httpMethod` | string | uri | yes |  | Specifies an update integration response request's HTTP method. |
| `statusCode` | string | uri | yes | pattern `^[1-5]\d\d$` | Specifies an update integration response request's status code. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`IntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | body | pattern `^[1-5]\d\d$` | Specifies the status code that is used to map the integration response to an existing MethodResponse. |
| `selectionPattern` | string | body |  | Specifies the regular expression (regex) pattern used to choose an integration response based on the response from the back end. For example, if the success response returns nothing and the error response returns some string, you could use the `.+` regex to match error response. However, make sure that the error response does not contain any newline (`\n`) character in such cases. If the back end is an Lambda function, the Lambda function error header is matched. For all other HTTP and Amazon Web Services back ends, the HTTP status code is matched. |
| `responseParameters` | map<string, string> | body |  | A key-value map specifying response parameters that are passed to the method response from the back end. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of `method.response.header.{name}`, where `name` is a valid and unique header name. The mapped non-static value must match the pattern of `integration.response.header.{name}` or `integration.response.body.{JSON-expression}`, where `name` is a valid and unique response header name and `JSON-expression` is a valid JSON expression without the `$` prefix. |
| `responseTemplates` | map<string, string> | body |  | Specifies the templates used to transform the integration response body. Response templates are represented as a key/value map, with a content-type as the key and a template as the value. |
| `contentHandling` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body |  | Specifies how to handle response payload content type conversions. Supported values are `CONVERT_TO_BINARY` and `CONVERT_TO_TEXT`, with the following behaviors:<br>If this property is not defined, the response payload will be passed through from the integration response to the method response without modification. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateMethod`

- Updates an existing Method resource.
- HTTP: `PATCH /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}` (success 200)
- CLI: `aws apigateway update-method`
- boto3: `update_method` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateMethodRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The Resource identifier for the Method resource. |
| `httpMethod` | string | uri | yes |  | The HTTP verb of the Method resource. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`Method`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `httpMethod` | string | body |  | The method's HTTP verb. |
| `authorizationType` | string | body |  | The method's authorization type. Valid values are `NONE` for open access, `AWS_IAM` for using Amazon Web Services IAM permissions, `CUSTOM` for using a custom authorizer, `COGNITO_USER_POOLS` for using a Cognito user pool, or `JWT` for using a JWT authorizer. |
| `authorizerId` | string | body |  | The identifier of an Authorizer to use on this method. The `authorizationType` must be `CUSTOM`. |
| `apiKeyRequired` | boolean | body |  | A boolean flag specifying whether a valid ApiKey is required to invoke this method. |
| `requestValidatorId` | string | body |  | The identifier of a RequestValidator for request validation. |
| `operationName` | string | body |  | A human-friendly operation identifier for the method. For example, you can assign the `operationName` of `ListPets` for the `GET /pets` method in the `PetStore` example. |
| `requestParameters` | map<string, boolean> | body |  | A key-value map defining required or optional method request parameters that can be accepted by API Gateway. A key is a method request parameter name matching the pattern of `method.request.{location}.{name}`, where `location` is `querystring`, `path`, or `header` and `name` is a valid and unique parameter name. The value associated with the key is a Boolean flag indicating whether the parameter is required (`true`) or optional (`false`). The method request parameter names defined here are available in Integration to be mapped to integration request parameters or templates. |
| `requestModels` | map<string, string> | body |  | A key-value map specifying data schemas, represented by Model resources, (as the mapped value) of the request payloads of given content types (as the mapping key). |
| `methodResponses` | map<string, [MethodResponse](shapes-1.md#methodresponse)> | body |  | Gets a method response associated with a given HTTP status code. |
| `methodIntegration` | [Integration](shapes-1.md#integration) | body |  | Gets the method's integration responsible for passing the client-submitted request to the back end and performing necessary transformations to make the request compliant with the back end. |
| `authorizationScopes` | list<string> | body |  | A list of authorization scopes configured on the method. The scopes are used with a `COGNITO_USER_POOLS` authorizer to authorize the method invocation. The authorization works by matching the method scopes against the scopes parsed from the access token in the incoming request. The method invocation is authorized if any method scopes matches a claimed scope in the access token. Otherwise, the invocation is not authorized. When the method scope is configured, the client must provide an access token instead of an identity token for authorization purposes. The scopes are also used with a `JWT` authorizer. When scopes are configured, the `scope` (or `scp`) claim of the token must contain at least one of the configured scopes. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateMethodResponse`

- Updates an existing MethodResponse resource.
- HTTP: `PATCH /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}` (success 201)
- CLI: `aws apigateway update-method-response`
- boto3: `update_method_response` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateMethodResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The Resource identifier for the MethodResponse resource. |
| `httpMethod` | string | uri | yes |  | The HTTP verb of the Method resource. |
| `statusCode` | string | uri | yes | pattern `^[1-5]\d\d$` | The status code for the MethodResponse resource. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`MethodResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | body | pattern `^[1-5]\d\d$` | The method response's status code. |
| `responseParameters` | map<string, boolean> | body |  | A key-value map specifying required or optional response parameters that API Gateway can send back to the caller. A key defines a method response header and the value specifies whether the associated method response header is required or not. The expression of the key must match the pattern `method.response.header.{name}`, where `name` is a valid and unique header name. API Gateway passes certain integration response data to the method response headers specified here according to the mapping you prescribe in the API's IntegrationResponse. The integration response data that can be mapped include an integration response header expressed in `integration.response.header.{name}`, a static value enclosed within a pair of single quotes (e.g., `'application/json'`), or a JSON expression from the back-end response payload in the form of `integration.response.body.{JSON-expression}`, where `JSON-expression` is a valid JSON expression without the `$` prefix.) |
| `responseModels` | map<string, string> | body |  | Specifies the Model resources used for the response's content-type. Response models are represented as a key/value map, with a content-type as the key and a Model name as the value. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateModel`

- Changes information about a model. The maximum size of the model is 400 KB.
- HTTP: `PATCH /restapis/{restApiId}/models/{modelName}` (success 200)
- CLI: `aws apigateway update-model`
- boto3: `update_model` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `modelName` | string | uri | yes |  | The name of the model to update. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`Model`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier for the model resource. |
| `name` | string | body |  | The name of the model. Must be an alphanumeric string. |
| `description` | string | body |  | The description of the model. |
| `schema` | string | body |  | The schema for the model. For `application/json` models, this should be JSON schema draft 4 model. Do not include "\*/" characters in the description of any properties because such "\*/" characters may be interpreted as the closing marker for comments in some languages, such as Java or JavaScript, causing the installation of your API's SDK generated by API Gateway to fail. |
| `contentType` | string | body |  | The content-type for the model. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateRequestValidator`

- Updates a RequestValidator of a given RestApi.
- HTTP: `PATCH /restapis/{restApiId}/requestvalidators/{requestValidatorId}` (success 200)
- CLI: `aws apigateway update-request-validator`
- boto3: `update_request_validator` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateRequestValidatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `requestValidatorId` | string | uri | yes |  | The identifier of RequestValidator to be updated. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`RequestValidator`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier of this RequestValidator. |
| `name` | string | body |  | The name of this RequestValidator |
| `validateRequestBody` | boolean | body | model default `false` | A Boolean flag to indicate whether to validate a request body according to the configured Model schema. |
| `validateRequestParameters` | boolean | body | model default `false` | A Boolean flag to indicate whether to validate request parameters (`true`) or not (`false`). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateResource`

- Changes information about a Resource resource.
- HTTP: `PATCH /restapis/{restApiId}/resources/{resourceId}` (success 200)
- CLI: `aws apigateway update-resource`
- boto3: `update_resource` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The identifier of the Resource resource. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`Resource`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The resource's identifier. |
| `parentId` | string | body |  | The parent resource's identifier. |
| `pathPart` | string | body |  | The last path segment for this resource. |
| `path` | string | body |  | The full path for this resource. |
| `resourceMethods` | map<string, [Method](shapes-1.md#method)> | body |  | Gets an API resource's method of a given HTTP verb. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateRestApi`

- Changes information about the specified API.
- HTTP: `PATCH /restapis/{restApiId}` (success 200)
- CLI: `aws apigateway update-rest-api`
- boto3: `update_rest_api` (client `apigateway`)
- IAM actions: `apigateway:PATCH`, `apigateway:UpdateRestApiPolicy`

Request (`UpdateRestApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateStage`

- Changes information about a Stage resource.
- HTTP: `PATCH /restapis/{restApiId}/stages/{stageName}` (success 200)
- CLI: `aws apigateway update-stage`
- boto3: `update_stage` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateStageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `stageName` | string | uri | yes |  | The name of the Stage resource to change information about. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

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

### `UpdateUsage`

- Grants a temporary extension to the remaining quota of a usage plan associated with a specified API key.
- HTTP: `PATCH /usageplans/{usagePlanId}/keys/{keyId}/usage` (success 200)
- CLI: `aws apigateway update-usage`
- boto3: `update_usage` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateUsageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `usagePlanId` | string | uri | yes |  | The Id of the usage plan associated with the usage data. |
| `keyId` | string | uri | yes |  | The identifier of the API key associated with the usage plan in which a temporary extension is granted to the remaining quota. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`Usage`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `usagePlanId` | string | body |  | The plan Id associated with this usage data. |
| `startDate` | string | body |  | The starting date of the usage data. |
| `endDate` | string | body |  | The ending date of the usage data. |
| `items` | map<string, list<list<long>>> | body |  | The usage data, as daily logs of used and remaining quotas, over the specified time interval indexed over the API keys in a usage plan. For example, `{..., "values" : { "{api_key}" : [ [0, 100], [10, 90], [100, 10]]}`, where `{api_key}` stands for an API key value and the daily log entry is of the format `[used quota, remaining quota]`. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateUsagePlan`

- Updates a usage plan of a given plan Id.
- HTTP: `PATCH /usageplans/{usagePlanId}` (success 200)
- CLI: `aws apigateway update-usage-plan`
- boto3: `update_usage_plan` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateUsagePlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `usagePlanId` | string | uri | yes |  | The Id of the to-be-updated usage plan. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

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

### `UpdateVpcLink`

- Updates an existing VpcLink of a specified identifier.
- HTTP: `PATCH /vpclinks/{vpcLinkId}` (success 200)
- CLI: `aws apigateway update-vpc-link`
- boto3: `update_vpc_link` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateVpcLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vpcLinkId` | string | uri | yes |  | The identifier of the VpcLink. It is used in an Integration to reference this VpcLink. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/apigateway/2015-07-09/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `Integration.credentials` says specify the string `arn:aws:iam::\*:user/\*`; the backslashes are Markdown escapes left inside the code element (a code span shows them literally), so the string shown is not the value to send. The API Reference page of `Integration` (https://docs.aws.amazon.com/apigateway/latest/api/API_Integration.html, retrieved 2026-12-13) repeats the model text. The Amazon API Gateway Version 2 API Reference (Integration, property `credentialsArn`, the same caller-identity pass-through option) (https://docs.aws.amazon.com/apigatewayv2/latest/api-reference/apis-apiid-integrations-integrationid.html, retrieved 2026-12-13) states "To require that the caller's identity be passed through from the request, specify the string `arn:aws:iam::*:user/*`.". The table shows the corrected text "Specifies the credentials required for the integration, if any. For Amazon Web Services integrations, three options are available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify the string `arn:aws:iam::*:user/*`. To use resource-based permissions on supported Amazon Web Services services, specify null." instead of the model text.
- Corrected from the official docs: the model documentation of `Stage.methodSettings` says or `/\*/\*` for overriding all methods in the stage.; the backslashes are Markdown escapes left inside the code element (a code span shows them literally); the key for all methods is `/*/*` (resource path `/*` and HTTP method `*`). The API Reference page of `Stage` (https://docs.aws.amazon.com/apigateway/latest/api/API_Stage.html, retrieved 2026-12-13) repeats the model text. The CloudFormation Template Reference (AWS::ApiGateway::Stage MethodSetting, `HttpMethod` / `ResourcePath`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-apigateway-stage-methodsetting.html, retrieved 2026-12-13) states "To apply settings to multiple resources and methods, specify an asterisk (`*`) for the `HttpMethod` and `/*` for the `ResourcePath`.". The table shows the corrected text "A map that defines the method settings for a Stage resource. Keys (designated as `/{method_setting_key` below) are method paths defined as `{resource_path}/{http_method}` for an individual method override, or `/*/*` for overriding all methods in the stage." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/apigateway/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
