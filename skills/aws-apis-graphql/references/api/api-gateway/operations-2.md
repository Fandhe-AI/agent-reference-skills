---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json
---

# Amazon API Gateway operations (api-gateway) (part 2/3)

## Signature / Usage

Operations of `api-gateway` (sdkId `API Gateway`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetDomainName`, built from the `smithy.api#http` trait; no values or body.

```http
GET /domainnames/{domainName} HTTP/1.1
```

## Options / Props

### `GetDomainName`

- Represents a domain name that is contained in a simpler, more intuitive URL that can be called.
- HTTP: `GET /domainnames/{domainName}` (success 200)
- CLI: `aws apigateway get-domain-name`
- boto3: `get_domain_name` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetDomainNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainName` | string | uri | yes |  | The name of the DomainName resource. |
| `domainNameId` | string | query `domainNameId` | no |  | The identifier for the domain name resource. Required for private custom domain names. |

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetDomainNameAccessAssociations`

- Represents a collection on DomainNameAccessAssociations resources.
- HTTP: `GET /domainnameaccessassociations` (success 200)
- CLI: `aws apigateway get-domain-name-access-associations`
- boto3: `get_domain_name_access_associations` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetDomainNameAccessAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | query `resourceOwner` | no |  | The owner of the domain name access association. Use `SELF` to only list the domain name access associations owned by your own account. Use `OTHER_ACCOUNTS` to list the domain name access associations with your private custom domain names that are owned by other Amazon Web Services accounts. |

Response (`DomainNameAccessAssociations`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DomainNameAccessAssociation](shapes-1.md#domainnameaccessassociation)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetDomainNames`

- Represents a collection of DomainName resources.
- HTTP: `GET /domainnames` (success 200)
- CLI: `aws apigateway get-domain-names`
- boto3: `get_domain_names` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetDomainNamesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |
| `resourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | query `resourceOwner` | no |  | The owner of the domain name access association. |

Response (`DomainNames`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DomainName](shapes-1.md#domainname)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetExport`

- Exports a deployed version of a RestApi in a specified format.
- HTTP: `GET /restapis/{restApiId}/stages/{stageName}/exports/{exportType}` (success 200)
- CLI: `aws apigateway get-export`
- boto3: `get_export` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `stageName` | string | uri | yes |  | The name of the Stage that will be exported. |
| `exportType` | string | uri | yes |  | The type of export. Acceptable values are 'oas30' for OpenAPI 3.0.x and 'swagger' for Swagger/OpenAPI 2.0. |
| `parameters` | map<string, string> | query `*` | no |  | A key-value map of query string parameters that specify properties of the export, depending on the requested `exportType`. For `exportType` `oas30` and `swagger`, any combination of the following parameters are supported: `extensions='integrations'` or `extensions='apigateway'` will export the API with x-amazon-apigateway-integration extensions. `extensions='authorizers'` will export the API with x-amazon-apigateway-authorizer extensions. `postman` will export the API with Postman extensions, allowing for import to the Postman tool |
| `accepts` | string | header `Accept` | no |  | The content-type of the export, for example `application/json`. Currently `application/json` and `application/yaml` are supported for `exportType` of`oas30` and `swagger`. This should be specified in the `Accept` header for direct API requests. |

Response (`ExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `contentType` | string | header `Content-Type` |  | The content-type header value in the HTTP response. This will correspond to a valid 'accept' type in the request. |
| `contentDisposition` | string | header `Content-Disposition` |  | The content-disposition header value in the HTTP response. |
| `body` | blob | payload |  | The binary blob response to GetExport, which contains the export. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetGatewayResponse`

- Gets a GatewayResponse of a specified response type on the given RestApi.
- HTTP: `GET /restapis/{restApiId}/gatewayresponses/{responseType}` (success 200)
- CLI: `aws apigateway get-gateway-response`
- boto3: `get_gateway_response` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetGatewayResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `responseType` | [GatewayResponseType](shapes-1.md#gatewayresponsetype) | uri | yes |  | The response type of the associated GatewayResponse. |

Response (`GatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `responseType` | [GatewayResponseType](shapes-1.md#gatewayresponsetype) | body |  | The response type of the associated GatewayResponse. |
| `statusCode` | string | body | pattern `^[1-5]\d\d$` | The HTTP status code for this GatewayResponse. |
| `responseParameters` | map<string, string> | body |  | Response parameters (paths, query strings and headers) of the GatewayResponse as a string-to-string map of key-value pairs. |
| `responseTemplates` | map<string, string> | body |  | Response templates of the GatewayResponse as a string-to-string map of key-value pairs. |
| `defaultResponse` | boolean | body | model default `false` | A Boolean flag to indicate whether this GatewayResponse is the default gateway response (`true`) or not (`false`). A default gateway response is one generated by API Gateway without any customization by an API developer. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetGatewayResponses`

- Gets the GatewayResponses collection on the given RestApi. If an API developer has not added any definitions for gateway responses, the result will be the API Gateway-generated default GatewayResponses collection for the supported response types.
- HTTP: `GET /restapis/{restApiId}/gatewayresponses` (success 200)
- CLI: `aws apigateway get-gateway-responses`
- boto3: `get_gateway_responses` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetGatewayResponsesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. The GatewayResponse collection does not support pagination and the position does not apply here. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. The GatewayResponses collection does not support pagination and the limit does not apply here. |

Response (`GatewayResponses`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[GatewayResponse](shapes-1.md#gatewayresponse)> | body |  | Returns the entire collection, because of no pagination support. |
| `position` | string | body |  | The current pagination position in the paged result set. The GatewayResponse collection does not support pagination and the position does not apply here. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetIntegration`

- Get the integration settings.
- HTTP: `GET /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration` (success 200)
- CLI: `aws apigateway get-integration`
- boto3: `get_integration` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | Specifies a get integration request's resource identifier |
| `httpMethod` | string | uri | yes |  | Specifies a get integration request's HTTP method. |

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetIntegrationResponse`

- Represents a get integration response.
- HTTP: `GET /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}` (success 200)
- CLI: `aws apigateway get-integration-response`
- boto3: `get_integration_response` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetIntegrationResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | Specifies a get integration response request's resource identifier. |
| `httpMethod` | string | uri | yes |  | Specifies a get integration response request's HTTP method. |
| `statusCode` | string | uri | yes | pattern `^[1-5]\d\d$` | Specifies a get integration response request's status code. |

Response (`IntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | body | pattern `^[1-5]\d\d$` | Specifies the status code that is used to map the integration response to an existing MethodResponse. |
| `selectionPattern` | string | body |  | Specifies the regular expression (regex) pattern used to choose an integration response based on the response from the back end. For example, if the success response returns nothing and the error response returns some string, you could use the `.+` regex to match error response. However, make sure that the error response does not contain any newline (`\n`) character in such cases. If the back end is an Lambda function, the Lambda function error header is matched. For all other HTTP and Amazon Web Services back ends, the HTTP status code is matched. |
| `responseParameters` | map<string, string> | body |  | A key-value map specifying response parameters that are passed to the method response from the back end. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of `method.response.header.{name}`, where `name` is a valid and unique header name. The mapped non-static value must match the pattern of `integration.response.header.{name}` or `integration.response.body.{JSON-expression}`, where `name` is a valid and unique response header name and `JSON-expression` is a valid JSON expression without the `$` prefix. |
| `responseTemplates` | map<string, string> | body |  | Specifies the templates used to transform the integration response body. Response templates are represented as a key/value map, with a content-type as the key and a template as the value. |
| `contentHandling` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body |  | Specifies how to handle response payload content type conversions. Supported values are `CONVERT_TO_BINARY` and `CONVERT_TO_TEXT`, with the following behaviors:<br>If this property is not defined, the response payload will be passed through from the integration response to the method response without modification. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetMethod`

- Describe an existing Method resource.
- HTTP: `GET /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}` (success 200)
- CLI: `aws apigateway get-method`
- boto3: `get_method` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetMethodRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The Resource identifier for the Method resource. |
| `httpMethod` | string | uri | yes |  | Specifies the method request's HTTP method type. |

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

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetMethodResponse`

- Describes a MethodResponse resource.
- HTTP: `GET /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}` (success 200)
- CLI: `aws apigateway get-method-response`
- boto3: `get_method_response` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetMethodResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The Resource identifier for the MethodResponse resource. |
| `httpMethod` | string | uri | yes |  | The HTTP verb of the Method resource. |
| `statusCode` | string | uri | yes | pattern `^[1-5]\d\d$` | The status code for the MethodResponse resource. |

Response (`MethodResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | body | pattern `^[1-5]\d\d$` | The method response's status code. |
| `responseParameters` | map<string, boolean> | body |  | A key-value map specifying required or optional response parameters that API Gateway can send back to the caller. A key defines a method response header and the value specifies whether the associated method response header is required or not. The expression of the key must match the pattern `method.response.header.{name}`, where `name` is a valid and unique header name. API Gateway passes certain integration response data to the method response headers specified here according to the mapping you prescribe in the API's IntegrationResponse. The integration response data that can be mapped include an integration response header expressed in `integration.response.header.{name}`, a static value enclosed within a pair of single quotes (e.g., `'application/json'`), or a JSON expression from the back-end response payload in the form of `integration.response.body.{JSON-expression}`, where `JSON-expression` is a valid JSON expression without the `$` prefix.) |
| `responseModels` | map<string, string> | body |  | Specifies the Model resources used for the response's content-type. Response models are represented as a key/value map, with a content-type as the key and a Model name as the value. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetModel`

- Describes an existing model defined for a RestApi resource.
- HTTP: `GET /restapis/{restApiId}/models/{modelName}` (success 200)
- CLI: `aws apigateway get-model`
- boto3: `get_model` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The RestApi identifier under which the Model exists. |
| `modelName` | string | uri | yes |  | The name of the model as an identifier. |
| `flatten` | boolean | query `flatten` | no | model default `false` | A query parameter of a Boolean value to resolve (`true`) all external model references and returns a flattened model schema or not (`false`) The default is `false`. |

Response (`Model`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier for the model resource. |
| `name` | string | body |  | The name of the model. Must be an alphanumeric string. |
| `description` | string | body |  | The description of the model. |
| `schema` | string | body |  | The schema for the model. For `application/json` models, this should be JSON schema draft 4 model. Do not include "\*/" characters in the description of any properties because such "\*/" characters may be interpreted as the closing marker for comments in some languages, such as Java or JavaScript, causing the installation of your API's SDK generated by API Gateway to fail. |
| `contentType` | string | body |  | The content-type for the model. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetModelTemplate`

- Generates a sample mapping template that can be used to transform a payload into the structure of a model.
- HTTP: `GET /restapis/{restApiId}/models/{modelName}/default_template` (success 200)
- CLI: `aws apigateway get-model-template`
- boto3: `get_model_template` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetModelTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `modelName` | string | uri | yes |  | The name of the model for which to generate a template. |

Response (`Template`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `value` | string | body |  | The Apache Velocity Template Language (VTL) template content used for the template resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetModels`

- Describes existing Models defined for a RestApi resource.
- HTTP: `GET /restapis/{restApiId}/models` (success 200)
- CLI: `aws apigateway get-models`
- boto3: `get_models` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`Models`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[Model](shapes-1.md#model)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetRequestValidator`

- Gets a RequestValidator of a given RestApi.
- HTTP: `GET /restapis/{restApiId}/requestvalidators/{requestValidatorId}` (success 200)
- CLI: `aws apigateway get-request-validator`
- boto3: `get_request_validator` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetRequestValidatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `requestValidatorId` | string | uri | yes |  | The identifier of the RequestValidator to be retrieved. |

Response (`RequestValidator`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier of this RequestValidator. |
| `name` | string | body |  | The name of this RequestValidator |
| `validateRequestBody` | boolean | body | model default `false` | A Boolean flag to indicate whether to validate a request body according to the configured Model schema. |
| `validateRequestParameters` | boolean | body | model default `false` | A Boolean flag to indicate whether to validate request parameters (`true`) or not (`false`). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetRequestValidators`

- Gets the RequestValidators collection of a given RestApi.
- HTTP: `GET /restapis/{restApiId}/requestvalidators` (success 200)
- CLI: `aws apigateway get-request-validators`
- boto3: `get_request_validators` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetRequestValidatorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`RequestValidators`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[RequestValidator](shapes-1.md#requestvalidator)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetResource`

- Lists information about a resource.
- HTTP: `GET /restapis/{restApiId}/resources/{resourceId}` (success 200)
- CLI: `aws apigateway get-resource`
- boto3: `get_resource` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The identifier for the Resource resource. |
| `embed` | list<string> | query `embed` | no |  | A query parameter to retrieve the specified resources embedded in the returned Resource representation in the response. This `embed` parameter value is a list of comma-separated strings. Currently, the request supports only retrieval of the embedded Method resources this way. The query parameter value must be a single-valued list and contain the `"methods"` string. For example, `GET /restapis/{restapi_id}/resources/{resource_id}?embed=methods`. |

Response (`Resource`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The resource's identifier. |
| `parentId` | string | body |  | The parent resource's identifier. |
| `pathPart` | string | body |  | The last path segment for this resource. |
| `path` | string | body |  | The full path for this resource. |
| `resourceMethods` | map<string, [Method](shapes-1.md#method)> | body |  | Gets an API resource's method of a given HTTP verb. |

Errors: [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetResources`

- Lists information about a collection of Resource resources.
- HTTP: `GET /restapis/{restApiId}/resources` (success 200)
- CLI: `aws apigateway get-resources`
- boto3: `get_resources` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |
| `embed` | list<string> | query `embed` | no |  | A query parameter used to retrieve the specified resources embedded in the returned Resources resource in the response. This `embed` parameter value is a list of comma-separated strings. Currently, the request supports only retrieval of the embedded Method resources this way. The query parameter value must be a single-valued list and contain the `"methods"` string. For example, `GET /restapis/{restapi_id}/resources?embed=methods`. |

Response (`Resources`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[Resource](shapes-1.md#resource)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetRestApi`

- Lists the RestApi resource in the collection.
- HTTP: `GET /restapis/{restApiId}` (success 200)
- CLI: `aws apigateway get-rest-api`
- boto3: `get_rest_api` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetRestApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetRestApis`

- Lists the RestApis resources for your collection.
- HTTP: `GET /restapis` (success 200)
- CLI: `aws apigateway get-rest-apis`
- boto3: `get_rest_apis` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetRestApisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`RestApis`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[RestApi](shapes-1.md#restapi)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetSdk`

- Generates a client SDK for a RestApi and Stage.
- HTTP: `GET /restapis/{restApiId}/stages/{stageName}/sdks/{sdkType}` (success 200)
- CLI: `aws apigateway get-sdk`
- boto3: `get_sdk` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetSdkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `stageName` | string | uri | yes |  | The name of the Stage that the SDK will use. |
| `sdkType` | string | uri | yes |  | The language for the generated SDK. Currently `java`, `javascript`, `android`, `objectivec` (for iOS), `swift` (for iOS), and `ruby` are supported. |
| `parameters` | map<string, string> | query `*` | no |  | A string-to-string key-value map of query parameters `sdkType`-dependent properties of the SDK. For `sdkType` of `objectivec` or `swift`, a parameter named `classPrefix` is required. For `sdkType` of `android`, parameters named `groupId`, `artifactId`, `artifactVersion`, and `invokerPackage` are required. For `sdkType` of `java`, parameters named `serviceName` and `javaPackageName` are required. |

Response (`SdkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `contentType` | string | header `Content-Type` |  | The content-type header value in the HTTP response. |
| `contentDisposition` | string | header `Content-Disposition` |  | The content-disposition header value in the HTTP response. |
| `body` | blob | payload |  | The binary blob response to GetSdk, which contains the generated SDK. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetSdkType`

- Gets an SDK type.
- HTTP: `GET /sdktypes/{id}` (success 200)
- CLI: `aws apigateway get-sdk-type`
- boto3: `get_sdk_type` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetSdkTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The identifier of the queried SdkType instance. |

Response (`SdkType`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The identifier of an SdkType instance. |
| `friendlyName` | string | body |  | The user-friendly name of an SdkType instance. |
| `description` | string | body |  | The description of an SdkType. |
| `configurationProperties` | list<[SdkConfigurationProperty](shapes-1.md#sdkconfigurationproperty)> | body |  | A list of configuration properties of an SdkType. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetSdkTypes`

- Gets SDK types
- HTTP: `GET /sdktypes` (success 200)
- CLI: `aws apigateway get-sdk-types`
- boto3: `get_sdk_types` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetSdkTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`SdkTypes`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[SdkType](shapes-1.md#sdktype)> | body |  | The current page of elements from this collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetStage`

- Gets information about a Stage resource.
- HTTP: `GET /restapis/{restApiId}/stages/{stageName}` (success 200)
- CLI: `aws apigateway get-stage`
- boto3: `get_stage` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetStageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `stageName` | string | uri | yes |  | The name of the Stage resource to get information about. |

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

### `GetStages`

- Gets information about one or more Stage resources.
- HTTP: `GET /restapis/{restApiId}/stages` (success 200)
- CLI: `aws apigateway get-stages`
- boto3: `get_stages` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetStagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `deploymentId` | string | query `deploymentId` | no |  | The stages' deployment identifiers. |

Response (`Stages`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `item` | list<[Stage](shapes-1.md#stage)> | body |  | The current page of elements from this collection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetTags`

- Gets the Tags collection for a given resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws apigateway get-tags`
- boto3: `get_tags` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of a resource that can be tagged. |
| `position` | string | query `position` | no |  | (Not currently supported) The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | (Not currently supported) The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`Tags`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The collection of tags. Each tag element is associated with a given resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetUsage`

- Gets the usage data of a usage plan in a specified time interval.
- HTTP: `GET /usageplans/{usagePlanId}/usage` (success 200)
- CLI: `aws apigateway get-usage`
- boto3: `get_usage` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetUsageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `usagePlanId` | string | uri | yes |  | The Id of the usage plan associated with the usage data. |
| `keyId` | string | query `keyId` | no |  | The Id of the API key associated with the resultant usage data. |
| `startDate` | string | query `startDate` | yes |  | The starting date (e.g., 2016-01-01) of the usage data. |
| `endDate` | string | query `endDate` | yes |  | The ending date (e.g., 2016-12-31) of the usage data. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`Usage`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `usagePlanId` | string | body |  | The plan Id associated with this usage data. |
| `startDate` | string | body |  | The starting date of the usage data. |
| `endDate` | string | body |  | The ending date of the usage data. |
| `items` | map<string, list<list<long>>> | body |  | The usage data, as daily logs of used and remaining quotas, over the specified time interval indexed over the API keys in a usage plan. For example, `{..., "values" : { "{api_key}" : [ [0, 100], [10, 90], [100, 10]]}`, where `{api_key}` stands for an API key value and the daily log entry is of the format `[used quota, remaining quota]`. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetUsagePlan`

- Gets a usage plan of a given plan identifier.
- HTTP: `GET /usageplans/{usagePlanId}` (success 200)
- CLI: `aws apigateway get-usage-plan`
- boto3: `get_usage_plan` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetUsagePlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `usagePlanId` | string | uri | yes |  | The identifier of the UsagePlan resource to be retrieved. |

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetUsagePlanKey`

- Gets a usage plan key of a given key identifier.
- HTTP: `GET /usageplans/{usagePlanId}/keys/{keyId}` (success 200)
- CLI: `aws apigateway get-usage-plan-key`
- boto3: `get_usage_plan_key` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetUsagePlanKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `usagePlanId` | string | uri | yes |  | The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved UsagePlanKey resource representing a plan customer. |
| `keyId` | string | uri | yes |  | The key Id of the to-be-retrieved UsagePlanKey resource representing a plan customer. |

Response (`UsagePlanKey`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The Id of a usage plan key. |
| `type` | string | body |  | The type of a usage plan key. Currently, the valid key type is `API_KEY`. |
| `value` | string | body |  | The value of a usage plan key. |
| `name` | string | body |  | The name of a usage plan key. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetUsagePlanKeys`

- Gets all the usage plan keys representing the API keys added to a specified usage plan.
- HTTP: `GET /usageplans/{usagePlanId}/keys` (success 200)
- CLI: `aws apigateway get-usage-plan-keys`
- boto3: `get_usage_plan_keys` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetUsagePlanKeysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `usagePlanId` | string | uri | yes |  | The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved UsagePlanKey resource representing a plan customer. |
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |
| `nameQuery` | string | query `name` | no |  | A query parameter specifying the name of the to-be-returned usage plan keys. |

Response (`UsagePlanKeys`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[UsagePlanKey](shapes-1.md#usageplankey)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetUsagePlans`

- Gets all the usage plans of the caller's account.
- HTTP: `GET /usageplans` (success 200)
- CLI: `aws apigateway get-usage-plans`
- boto3: `get_usage_plans` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetUsagePlansRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `keyId` | string | query `keyId` | no |  | The identifier of the API key associated with the usage plans. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`UsagePlans`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[UsagePlan](shapes-1.md#usageplan)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetVpcLink`

- Gets a specified VPC link under the caller's account in a region.
- HTTP: `GET /vpclinks/{vpcLinkId}` (success 200)
- CLI: `aws apigateway get-vpc-link`
- boto3: `get_vpc_link` (client `apigateway`)
- IAM actions: `apigateway:GET`

Request (`GetVpcLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vpcLinkId` | string | uri | yes |  | The identifier of the VpcLink. It is used in an Integration to reference this VpcLink. |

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetVpcLinks`

- Gets the VpcLinks collection under the caller's account in a selected region.
- HTTP: `GET /vpclinks` (success 200)
- CLI: `aws apigateway get-vpc-links`
- boto3: `get_vpc_links` (client `apigateway`)
- IAM actions: `apigateway:GET`
- Paginated: inputToken `position`, outputToken `position`, items `items`, pageSize `limit`

Request (`GetVpcLinksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `position` | string | query `position` | no |  | The current pagination position in the paged result set. |
| `limit` | integer | query `limit` | no |  | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. |

Response (`VpcLinks`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[VpcLink](shapes-1.md#vpclink)> | body |  | The current page of elements from this collection. |
| `position` | string | body |  | The current pagination position in the paged result set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ImportApiKeys`

- Import API keys from an external source, such as a CSV-formatted file.
- HTTP: `POST /apikeys?mode=import` (success 201)
- CLI: `aws apigateway import-api-keys`
- boto3: `import_api_keys` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`ImportApiKeysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `body` | blob | payload | yes |  | The payload of the POST request to import API keys. For the payload format, see API Key File Format. |
| `format` | [ApiKeysFormat](shapes-1.md#apikeysformat) | query `format` | yes |  | A query parameter to specify the input format to imported API keys. Currently, only the `csv` format is supported. |
| `failOnWarnings` | boolean | query `failonwarnings` | no | model default `false` | A query parameter to indicate whether to rollback ApiKey importation (`true`) or not (`false`) when error is encountered. |

Response (`ApiKeyIds`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | body |  | A list of all the ApiKey identifiers. |
| `warnings` | list<string> | body |  | A list of warning messages. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ImportDocumentationParts`

- Imports documentation parts
- HTTP: `PUT /restapis/{restApiId}/documentation/parts` (success 200)
- CLI: `aws apigateway import-documentation-parts`
- boto3: `import_documentation_parts` (client `apigateway`)
- IAM actions: `apigateway:PUT`

Request (`ImportDocumentationPartsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `mode` | [PutMode](shapes-1.md#putmode) | query `mode` | no |  | A query parameter to indicate whether to overwrite (`overwrite`) any existing DocumentationParts definition or to merge (`merge`) the new definition into the existing one. The default value is `merge`. |
| `failOnWarnings` | boolean | query `failonwarnings` | no | model default `false` | A query parameter to specify whether to rollback the documentation importation (`true`) or not (`false`) when a warning is encountered. The default value is `false`. |
| `body` | blob | payload | yes |  | Raw byte array representing the to-be-imported documentation parts. To import from an OpenAPI file, this is a JSON object. |

Response (`DocumentationPartIds`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | body |  | A list of the returned documentation part identifiers. |
| `warnings` | list<string> | body |  | A list of warning messages reported during import of documentation parts. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ImportRestApi`

- A feature of the API Gateway control service for creating a new API from an external API definition file.
- HTTP: `POST /restapis?mode=import` (success 201)
- CLI: `aws apigateway import-rest-api`
- boto3: `import_rest_api` (client `apigateway`)
- IAM actions: `apigateway:POST`, `apigateway:UpdateRestApiPolicy`, `iam:PassRole`

Request (`ImportRestApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `failOnWarnings` | boolean | query `failonwarnings` | no | model default `false` | A query parameter to indicate whether to rollback the API creation (`true`) or not (`false`) when a warning is encountered. The default value is `false`. |
| `parameters` | map<string, string> | query `*` | no |  | A key-value map of context-specific query string parameters specifying the behavior of different API importing operations. The following shows operation-specific parameters and their supported values.<br>To exclude DocumentationParts from the import, set `parameters` as `ignore=documentation`.<br>To configure the endpoint type, set `parameters` as `endpointConfigurationTypes=EDGE`, `endpointConfigurationTypes=REGIONAL`, or `endpointConfigurationTypes=PRIVATE`. The default endpoint type is `EDGE`.<br>To handle imported `basepath`, set `parameters` as `basepath=ignore`, `basepath=prepend` or `basepath=split`. |
| `body` | blob | payload | yes |  | The POST request body containing external API definitions. Currently, only OpenAPI definition JSON/YAML files are supported. The maximum size of the API definition file is 6MB. |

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

### `PutGatewayResponse`

- Creates a customization of a GatewayResponse of a specified response type and status code on the given RestApi.
- HTTP: `PUT /restapis/{restApiId}/gatewayresponses/{responseType}` (success 201)
- CLI: `aws apigateway put-gateway-response`
- boto3: `put_gateway_response` (client `apigateway`)
- IAM actions: `apigateway:PUT`

Request (`PutGatewayResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `responseType` | [GatewayResponseType](shapes-1.md#gatewayresponsetype) | uri | yes |  | The response type of the associated GatewayResponse |
| `statusCode` | string | body | no | pattern `^[1-5]\d\d$` | The HTTP status code of the GatewayResponse. |
| `responseParameters` | map<string, string> | body | no |  | Response parameters (paths, query strings and headers) of the GatewayResponse as a string-to-string map of key-value pairs. |
| `responseTemplates` | map<string, string> | body | no |  | Response templates of the GatewayResponse as a string-to-string map of key-value pairs. |

Response (`GatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `responseType` | [GatewayResponseType](shapes-1.md#gatewayresponsetype) | body |  | The response type of the associated GatewayResponse. |
| `statusCode` | string | body | pattern `^[1-5]\d\d$` | The HTTP status code for this GatewayResponse. |
| `responseParameters` | map<string, string> | body |  | Response parameters (paths, query strings and headers) of the GatewayResponse as a string-to-string map of key-value pairs. |
| `responseTemplates` | map<string, string> | body |  | Response templates of the GatewayResponse as a string-to-string map of key-value pairs. |
| `defaultResponse` | boolean | body | model default `false` | A Boolean flag to indicate whether this GatewayResponse is the default gateway response (`true`) or not (`false`). A default gateway response is one generated by API Gateway without any customization by an API developer. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `PutIntegration`

- Sets up a method's integration.
- HTTP: `PUT /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration` (success 201)
- CLI: `aws apigateway put-integration`
- boto3: `put_integration` (client `apigateway`)
- IAM actions: `apigateway:PUT`, `iam:PassRole`

Request (`PutIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | Specifies a put integration request's resource ID. |
| `httpMethod` | string | uri | yes |  | Specifies the HTTP method for the integration. |
| `type` | [IntegrationType](shapes-1.md#integrationtype) | body | yes |  | Specifies a put integration input's type. |
| `integrationHttpMethod` | string | body | no |  | The HTTP method for the integration. |
| `uri` | string | body | no |  | Specifies Uniform Resource Identifier (URI) of the integration endpoint. For HTTP or `HTTP_PROXY` integrations, the URI must be a fully formed, encoded HTTP(S) URL according to the RFC-3986 specification, for either standard integration, where `connectionType` is not `VPC_LINK`, or private integration, where `connectionType` is `VPC_LINK`. For a private HTTP integration, the URI is not used for routing. For `AWS` or `AWS_PROXY` integrations, the URI is of the form `arn:aws:apigateway:{region}:{subdomain.service\|service}:path\|action/{service_api`}. Here, {Region} is the API Gateway region (e.g., us-east-1); {service} is the name of the integrated Amazon Web Services service (e.g., s3); and {subdomain} is a designated subdomain supported by certain Amazon Web Services service for fast host-name lookup. action can be used for an Amazon Web Services service action-based API, using an Action={name}&{p1}={v1}&p2={v2}... query string. The ensuing {service_api} refers to a supported action {name} plus any required input parameters. Alternatively, path can be used for an Amazon Web Services service path-based API. The ensuing service_api refers to the path to an Amazon Web Services service resource, including the region of the integrated Amazon Web Services service, if applicable. For example, for integration with the S3 API of `GetObject`, the `uri` can be either `arn:aws:apigateway:us-west-2:s3:action/GetObject&Bucket={bucket}&Key={key}` or `arn:aws:apigateway:us-west-2:s3:path/{bucket}/{key}`. |
| `connectionType` | [ConnectionType](shapes-1.md#connectiontype) | body | no |  | The type of the network connection to the integration endpoint. The valid value is `INTERNET` for connections through the public routable internet or `VPC_LINK` for private connections between API Gateway and a network load balancer in a VPC. The default value is `INTERNET`. |
| `connectionId` | string | body | no |  | The ID of the VpcLink used for the integration. Specify this value only if you specify `VPC_LINK` as the connection type. |
| `credentials` | string | body | no |  | Specifies whether credentials are required for a put integration. |
| `requestParameters` | map<string, string> | body | no |  | A key-value map specifying request parameters that are passed from the method request to the back end. The key is an integration request parameter name and the associated value is a method request parameter value or static value that must be enclosed within single quotes and pre-encoded as required by the back end. The method request parameter value must match the pattern of `method.request.{location}.{name}`, where `location` is `querystring`, `path`, or `header` and `name` must be a valid and unique method request parameter name. |
| `requestTemplates` | map<string, string> | body | no |  | Represents a map of Velocity templates that are applied on the request payload based on the value of the Content-Type header sent by the client. The content type value is the key in this map, and the template (as a String) is the value. |
| `passthroughBehavior` | string | body | no |  | Specifies the pass-through behavior for incoming requests based on the Content-Type header in the request, and the available mapping templates specified as the `requestTemplates` property on the Integration resource. There are three valid values: `WHEN_NO_MATCH`, `WHEN_NO_TEMPLATES`, and `NEVER`. |
| `cacheNamespace` | string | body | no |  | Specifies a group of related cached parameters. By default, API Gateway uses the resource ID as the `cacheNamespace`. You can specify the same `cacheNamespace` across resources to return the same cached data for requests to different resources. |
| `cacheKeyParameters` | list<string> | body | no |  | A list of request parameters whose values API Gateway caches. To be valid values for `cacheKeyParameters`, these parameters must also be specified for Method `requestParameters`. |
| `contentHandling` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body | no |  | Specifies how to handle request payload content type conversions. Supported values are `CONVERT_TO_BINARY` and `CONVERT_TO_TEXT`, with the following behaviors:<br>If this property is not defined, the request payload will be passed through from the method request to integration request without modification, provided that the `passthroughBehavior` is configured to support payload pass-through. |
| `timeoutInMillis` | integer | body | no |  | Custom timeout between 50 and 29,000 milliseconds. The default value is 29,000 milliseconds or 29 seconds. You can increase the default value to longer than 29 seconds for Regional or private APIs only. |
| `tlsConfig` | [TlsConfig](shapes-1.md#tlsconfig) | body | no |  |  |
| `responseTransferMode` | [ResponseTransferMode](shapes-1.md#responsetransfermode) | body | no |  | The response transfer mode of the integration. |
| `integrationTarget` | string | body | no |  | The ALB or NLB ARN to send the request to. |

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

### `PutIntegrationResponse`

- Represents a put integration.
- HTTP: `PUT /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}` (success 201)
- CLI: `aws apigateway put-integration-response`
- boto3: `put_integration_response` (client `apigateway`)
- IAM actions: `apigateway:PUT`

Request (`PutIntegrationResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | Specifies a put integration response request's resource identifier. |
| `httpMethod` | string | uri | yes |  | Specifies a put integration response request's HTTP method. |
| `statusCode` | string | uri | yes | pattern `^[1-5]\d\d$` | Specifies the status code that is used to map the integration response to an existing MethodResponse. |
| `selectionPattern` | string | body | no |  | Specifies the selection pattern of a put integration response. |
| `responseParameters` | map<string, string> | body | no |  | A key-value map specifying response parameters that are passed to the method response from the back end. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of `method.response.header.{name}`, where `name` is a valid and unique header name. The mapped non-static value must match the pattern of `integration.response.header.{name}` or `integration.response.body.{JSON-expression}`, where `name` must be a valid and unique response header name and `JSON-expression` a valid JSON expression without the `$` prefix. |
| `responseTemplates` | map<string, string> | body | no |  | Specifies a put integration response's templates. |
| `contentHandling` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body | no |  | Specifies how to handle response payload content type conversions. Supported values are `CONVERT_TO_BINARY` and `CONVERT_TO_TEXT`, with the following behaviors:<br>If this property is not defined, the response payload will be passed through from the integration response to the method response without modification. |

Response (`IntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | body | pattern `^[1-5]\d\d$` | Specifies the status code that is used to map the integration response to an existing MethodResponse. |
| `selectionPattern` | string | body |  | Specifies the regular expression (regex) pattern used to choose an integration response based on the response from the back end. For example, if the success response returns nothing and the error response returns some string, you could use the `.+` regex to match error response. However, make sure that the error response does not contain any newline (`\n`) character in such cases. If the back end is an Lambda function, the Lambda function error header is matched. For all other HTTP and Amazon Web Services back ends, the HTTP status code is matched. |
| `responseParameters` | map<string, string> | body |  | A key-value map specifying response parameters that are passed to the method response from the back end. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of `method.response.header.{name}`, where `name` is a valid and unique header name. The mapped non-static value must match the pattern of `integration.response.header.{name}` or `integration.response.body.{JSON-expression}`, where `name` is a valid and unique response header name and `JSON-expression` is a valid JSON expression without the `$` prefix. |
| `responseTemplates` | map<string, string> | body |  | Specifies the templates used to transform the integration response body. Response templates are represented as a key/value map, with a content-type as the key and a template as the value. |
| `contentHandling` | [ContentHandlingStrategy](shapes-1.md#contenthandlingstrategy) | body |  | Specifies how to handle response payload content type conversions. Supported values are `CONVERT_TO_BINARY` and `CONVERT_TO_TEXT`, with the following behaviors:<br>If this property is not defined, the response payload will be passed through from the integration response to the method response without modification. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `PutMethod`

- Add a method to an existing Resource resource.
- HTTP: `PUT /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}` (success 201)
- CLI: `aws apigateway put-method`
- boto3: `put_method` (client `apigateway`)
- IAM actions: `apigateway:PUT`

Request (`PutMethodRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The Resource identifier for the new Method resource. |
| `httpMethod` | string | uri | yes |  | Specifies the method request's HTTP method type. |
| `authorizationType` | string | body | yes |  | The method's authorization type. Valid values are `NONE` for open access, `AWS_IAM` for using Amazon Web Services IAM permissions, `CUSTOM` for using a custom authorizer, `COGNITO_USER_POOLS` for using a Cognito user pool, or `JWT` for using a JWT authorizer. |
| `authorizerId` | string | body | no |  | Specifies the identifier of an Authorizer to use on this Method, if the type is CUSTOM or COGNITO_USER_POOLS. The authorizer identifier is generated by API Gateway when you created the authorizer. |
| `apiKeyRequired` | boolean | body | no | model default `false` | Specifies whether the method required a valid ApiKey. |
| `operationName` | string | body | no |  | A human-friendly operation identifier for the method. For example, you can assign the `operationName` of `ListPets` for the `GET /pets` method in the `PetStore` example. |
| `requestParameters` | map<string, boolean> | body | no |  | A key-value map defining required or optional method request parameters that can be accepted by API Gateway. A key defines a method request parameter name matching the pattern of `method.request.{location}.{name}`, where `location` is `querystring`, `path`, or `header` and `name` is a valid and unique parameter name. The value associated with the key is a Boolean flag indicating whether the parameter is required (`true`) or optional (`false`). The method request parameter names defined here are available in Integration to be mapped to integration request parameters or body-mapping templates. |
| `requestModels` | map<string, string> | body | no |  | Specifies the Model resources used for the request's content type. Request models are represented as a key/value map, with a content type as the key and a Model name as the value. |
| `requestValidatorId` | string | body | no |  | The identifier of a RequestValidator for validating the method request. |
| `authorizationScopes` | list<string> | body | no |  | A list of authorization scopes configured on the method. The scopes are used with a `COGNITO_USER_POOLS` authorizer to authorize the method invocation. The authorization works by matching the method scopes against the scopes parsed from the access token in the incoming request. The method invocation is authorized if any method scopes matches a claimed scope in the access token. Otherwise, the invocation is not authorized. When the method scope is configured, the client must provide an access token instead of an identity token for authorization purposes. The scopes are also used with a `JWT` authorizer. When scopes are configured, the `scope` (or `scp`) claim of the token must contain at least one of the configured scopes. |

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `PutMethodResponse`

- Adds a MethodResponse to an existing Method resource.
- HTTP: `PUT /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}` (success 201)
- CLI: `aws apigateway put-method-response`
- boto3: `put_method_response` (client `apigateway`)
- IAM actions: `apigateway:PUT`

Request (`PutMethodResponseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | The Resource identifier for the Method resource. |
| `httpMethod` | string | uri | yes |  | The HTTP verb of the Method resource. |
| `statusCode` | string | uri | yes | pattern `^[1-5]\d\d$` | The method response's status code. |
| `responseParameters` | map<string, boolean> | body | no |  | A key-value map specifying required or optional response parameters that API Gateway can send back to the caller. A key defines a method response header name and the associated value is a Boolean flag indicating whether the method response parameter is required or not. The method response header names must match the pattern of `method.response.header.{name}`, where `name` is a valid and unique header name. The response parameter names defined here are available in the integration response to be mapped from an integration response header expressed in `integration.response.header.{name}`, a static value enclosed within a pair of single quotes (e.g., `'application/json'`), or a JSON expression from the back-end response payload in the form of `integration.response.body.{JSON-expression}`, where `JSON-expression` is a valid JSON expression without the `$` prefix.) |
| `responseModels` | map<string, string> | body | no |  | Specifies the Model resources used for the response's content type. Response models are represented as a key/value map, with a content type as the key and a Model name as the value. |

Response (`MethodResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | body | pattern `^[1-5]\d\d$` | The method response's status code. |
| `responseParameters` | map<string, boolean> | body |  | A key-value map specifying required or optional response parameters that API Gateway can send back to the caller. A key defines a method response header and the value specifies whether the associated method response header is required or not. The expression of the key must match the pattern `method.response.header.{name}`, where `name` is a valid and unique header name. API Gateway passes certain integration response data to the method response headers specified here according to the mapping you prescribe in the API's IntegrationResponse. The integration response data that can be mapped include an integration response header expressed in `integration.response.header.{name}`, a static value enclosed within a pair of single quotes (e.g., `'application/json'`), or a JSON expression from the back-end response payload in the form of `integration.response.body.{JSON-expression}`, where `JSON-expression` is a valid JSON expression without the `$` prefix.) |
| `responseModels` | map<string, string> | body |  | Specifies the Model resources used for the response's content-type. Response models are represented as a key/value map, with a content-type as the key and a Model name as the value. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `PutRestApi`

- A feature of the API Gateway control service for updating an existing API with an input of external API definitions. The update can take the form of merging the supplied definition into the existing API or overwriting the existing API.
- HTTP: `PUT /restapis/{restApiId}` (success 200)
- CLI: `aws apigateway put-rest-api`
- boto3: `put_rest_api` (client `apigateway`)
- IAM actions: `apigateway:PUT`, `apigateway:UpdateRestApiPolicy`, `iam:PassRole`

Request (`PutRestApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `mode` | [PutMode](shapes-1.md#putmode) | query `mode` | no |  | The `mode` query parameter to specify the update mode. Valid values are "merge" and "overwrite". By default, the update mode is "merge". |
| `failOnWarnings` | boolean | query `failonwarnings` | no | model default `false` | A query parameter to indicate whether to rollback the API update (`true`) or not (`false`) when a warning is encountered. The default value is `false`. |
| `parameters` | map<string, string> | query `*` | no |  | Custom header parameters as part of the request. For example, to exclude DocumentationParts from an imported API, set `ignore=documentation` as a `parameters` value, as in the CLI command of `aws apigateway import-rest-api --parameters ignore=documentation --body 'file:///path/to/imported-api-body.json'`. |
| `body` | blob | payload | yes |  | The PUT request body containing external API definitions. Currently, only OpenAPI definition JSON/YAML files are supported. The maximum size of the API definition file is 6MB. |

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

### `RejectDomainNameAccessAssociation`

- Rejects a domain name access association with a private custom domain name.<br>To reject a domain name access association with an access association source in another Amazon Web Services account, use this operation. To remove a domain name access association with an access association source in your own account, use the DeleteDomainNameAccessAssociation operation.
- HTTP: `POST /rejectdomainnameaccessassociations` (success 202)
- CLI: `aws apigateway reject-domain-name-access-association`
- boto3: `reject_domain_name_access_association` (client `apigateway`)
- IAM actions: `apigateway:RejectAccessAssociation`

Request (`RejectDomainNameAccessAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainNameAccessAssociationArn` | string | query `domainNameAccessAssociationArn` | yes |  | The ARN of the domain name access association resource. |
| `domainNameArn` | string | query `domainNameArn` | yes |  | The ARN of the domain name. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `TagResource`

- Adds or updates a tag on a given resource.
- HTTP: `PUT /tags/{resourceArn}` (success 204)
- CLI: `aws apigateway tag-resource`
- boto3: `tag_resource` (client `apigateway`)
- IAM actions: `apigateway:PATCH`, `apigateway:POST`, `apigateway:PUT`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of a resource that can be tagged. |
| `tags` | map<string, string> | body | yes |  | The key-value map of strings. The valid character set is [a-zA-Z+-=.\_:/]. The tag key can be up to 128 characters and must not start with `aws:`. The tag value can be up to 256 characters. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `TestInvokeAuthorizer`

- Simulate the execution of an Authorizer in your RestApi with headers, parameters, and an incoming request body.
- HTTP: `POST /restapis/{restApiId}/authorizers/{authorizerId}` (success 200)
- CLI: `aws apigateway test-invoke-authorizer`
- boto3: `test_invoke_authorizer` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`TestInvokeAuthorizerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `authorizerId` | string | uri | yes |  | Specifies a test invoke authorizer request's Authorizer ID. |
| `headers` | map<string, string> | body | no |  | A key-value map of headers to simulate an incoming invocation request. This is where the incoming authorization token, or identity source, should be specified. |
| `multiValueHeaders` | map<string, list<string>> | body | no |  | The headers as a map from string to list of values to simulate an incoming invocation request. This is where the incoming authorization token, or identity source, may be specified. |
| `pathWithQueryString` | string | body | no |  | The URI path, including query string, of the simulated invocation request. Use this to specify path parameters and query string parameters. |
| `body` | string | body | no |  | The simulated request body of an incoming invocation request. |
| `stageVariables` | map<string, string> | body | no |  | A key-value map of stage variables to simulate an invocation on a deployed Stage. |
| `additionalContext` | map<string, string> | body | no |  | A key-value map of additional context variables. |

Response (`TestInvokeAuthorizerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clientStatus` | integer | body | model default `0` | The HTTP status code that the client would have received. Value is 0 if the authorizer succeeded. |
| `log` | string | body |  | The API Gateway execution log for the test authorizer request. |
| `latency` | long | body | model default `0` | The execution latency, in ms, of the test authorizer request. |
| `principalId` | string | body |  | The principal identity returned by the Authorizer |
| `policy` | string | body |  | The JSON policy document returned by the Authorizer |
| `authorization` | map<string, list<string>> | body |  | The authorization response. |
| `claims` | map<string, string> | body |  | The open identity claims, with any supported custom attributes, returned from the Cognito Your User Pool configured for the API. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `TestInvokeMethod`

- Simulate the invocation of a Method in your RestApi with headers, parameters, and an incoming request body.
- HTTP: `POST /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}` (success 200)
- CLI: `aws apigateway test-invoke-method`
- boto3: `test_invoke_method` (client `apigateway`)
- IAM actions: `apigateway:POST`

Request (`TestInvokeMethodRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `resourceId` | string | uri | yes |  | Specifies a test invoke method request's resource ID. |
| `httpMethod` | string | uri | yes |  | Specifies a test invoke method request's HTTP method. |
| `pathWithQueryString` | string | body | no |  | The URI path, including query string, of the simulated invocation request. Use this to specify path parameters and query string parameters. |
| `body` | string | body | no |  | The simulated request body of an incoming invocation request. |
| `headers` | map<string, string> | body | no |  | A key-value map of headers to simulate an incoming invocation request. |
| `multiValueHeaders` | map<string, list<string>> | body | no |  | The headers as a map from string to list of values to simulate an incoming invocation request. |
| `clientCertificateId` | string | body | no |  | A ClientCertificate identifier to use in the test invocation. API Gateway will use the certificate when making the HTTPS request to the defined back-end endpoint. |
| `stageVariables` | map<string, string> | body | no |  | A key-value map of stage variables to simulate an invocation on a deployed Stage. |

Response (`TestInvokeMethodResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | integer | body | model default `0` | The HTTP status code. |
| `body` | string | body |  | The body of the HTTP response. |
| `headers` | map<string, string> | body |  | The headers of the HTTP response. |
| `multiValueHeaders` | map<string, list<string>> | body |  | The headers of the HTTP response as a map from string to list of values. |
| `log` | string | body |  | The API Gateway execution log for the test invoke request. |
| `latency` | long | body | model default `0` | The execution latency, in ms, of the test invoke request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UntagResource`

- Removes a tag from a given resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws apigateway untag-resource`
- boto3: `untag_resource` (client `apigateway`)
- IAM actions: `apigateway:DELETE`, `apigateway:PATCH`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of a resource that can be tagged. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | The Tag keys to delete. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateAccount`

- Changes information about the current Account resource.
- HTTP: `PATCH /account` (success 200)
- CLI: `aws apigateway update-account`
- boto3: `update_account` (client `apigateway`)
- IAM actions: `apigateway:PATCH`, `iam:PassRole`

Request (`UpdateAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

Response (`Account`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cloudwatchRoleArn` | string | body |  | The ARN of an Amazon CloudWatch role for the current Account. |
| `throttleSettings` | [ThrottleSettings](shapes-1.md#throttlesettings) | body |  | Specifies the API request limits configured for the current Account. |
| `features` | list<string> | body |  | A list of features supported for the account. When usage plans are enabled, the features list will include an entry of `"UsagePlans"`. |
| `apiKeyVersion` | string | body |  | The version of the API keys used for the account. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateApiKey`

- Changes information about an ApiKey resource.
- HTTP: `PATCH /apikeys/{apiKey}` (success 200)
- CLI: `aws apigateway update-api-key`
- boto3: `update_api_key` (client `apigateway`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateApiKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `apiKey` | string | uri | yes |  | The identifier of the ApiKey resource to be updated. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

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

### `UpdateAuthorizer`

- Updates an existing Authorizer resource. For a `JWT` authorizer, the only JWT patch operation is `replace` on the path `/jwtConfiguration`. Its value is the complete configuration as a JSON string in the `JwtConfigurationInput` shape. This replaces the entire configuration; nothing from the previous configuration is retained. A `replace` operation on the path `/type` is supported in both directions.
- HTTP: `PATCH /restapis/{restApiId}/authorizers/{authorizerId}` (success 200)
- CLI: `aws apigateway update-authorizer`
- boto3: `update_authorizer` (client `apigateway`)
- IAM actions: `apigateway:PATCH`, `iam:PassRole`

Request (`UpdateAuthorizerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `restApiId` | string | uri | yes |  | The string identifier of the associated RestApi. |
| `authorizerId` | string | uri | yes |  | The identifier of the Authorizer resource. |
| `patchOperations` | list<[PatchOperation](shapes-1.md#patchoperation)> | body | no |  | For more information about supported patch operations, see [Patch Operations](https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html). |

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
