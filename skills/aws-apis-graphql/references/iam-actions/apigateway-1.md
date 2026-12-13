---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html
---

# Amazon API Gateway Management / Amazon API Gateway Management V2 IAM actions, resources and condition keys (`apigateway`) (part 1/2)

## Signature / Usage

Use `apigateway:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `apigateway` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `apigateway:AddCertificateToDomain` | Grants permission to add certificates for mutual TLS authentication to a domain name. This is an additional authorization control for managing the DomainName resource due to the sensitive nature of mTLS | Permissions management, Write | DomainName, DomainNames | `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `aws:ResourceTag/${TagKey}` |
| `apigateway:CreateAccessAssociation` | Grants permission to create an access association from an access association source to a custom domain name for private APIs | Permissions management, Write | PrivateDomainName | `apigateway:Request/EndpointType`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DELETE` | Grants permission to delete a particular resource | Write | ApiKey, Authorizer, BasePathMapping, ClientCertificate, Deployment, DocumentationPart, DocumentationVersion, DomainName, DomainNameAccessAssociation, GatewayResponse, Integration, IntegrationResponse, Method, MethodResponse, Model, PrivateBasePathMapping, PrivateDomainName, RequestValidator, Resource, RestApi, Stage, Tags, Template, UsagePlan, UsagePlanKey, VpcLink, AccessLogSettings, Api, ApiMapping, AuthorizersCache, Cors, Route, RouteRequestParameter, RouteResponse, RouteSettings | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `apigateway:Request/AuthorizerType`, `apigateway:Resource/AuthorizerType`, `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Request/ApiName`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Resource/ApiName`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat`, `apigateway:Request/AuthorizerUri`, `apigateway:Resource/AuthorizerUri` |
| `apigateway:GET` | Grants permission to read a particular resource | Read | Account, ApiKey, ApiKeys, Authorizer, Authorizers, BasePathMapping, BasePathMappings, ClientCertificate, ClientCertificates, Deployment, Deployments, DocumentationPart, DocumentationParts, DocumentationVersion, DocumentationVersions, DomainName, DomainNameAccessAssociations, DomainNames, GatewayResponse, GatewayResponses, Integration, IntegrationResponse, Method, MethodResponse, Model, Models, PrivateBasePathMapping, PrivateBasePathMappings, PrivateDomainName, RequestValidator, RequestValidators, Resource, Resources, RestApi, RestApis, Sdk, Stage, Stages, Tags, UsagePlan, UsagePlanKey, UsagePlanKeys, UsagePlans, VpcLink, VpcLinks, AccessLogSettings, Api, ApiMapping, ApiMappings, Apis, AuthorizersCache, Cors, ExportedAPI, IntegrationResponses, Integrations, ModelTemplate, Route, RouteRequestParameter, RouteResponse, RouteResponses, RouteSettings, Routes | `aws:ResourceTag/${TagKey}`, `apigateway:Request/AuthorizerType`, `apigateway:Resource/AuthorizerType`, `apigateway:Request/StageName`, `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `apigateway:Request/AccessAssociationSource`, `apigateway:Request/DomainNameArn`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Request/ApiName`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Resource/ApiName`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat`, `apigateway:Request/AuthorizerUri`, `apigateway:Resource/AuthorizerUri` |
| `apigateway:PATCH` | Grants permission to update a particular resource | Write | Account, ApiKey, Authorizer, BasePathMapping, ClientCertificate, Deployment, DocumentationPart, DocumentationVersion, DomainName, GatewayResponse, Integration, IntegrationResponse, Method, MethodResponse, Model, PrivateBasePathMapping, PrivateDomainName, RequestValidator, Resource, RestApi, Stage, Template, UsagePlan, UsagePlanKey, VpcLink, Api, ApiMapping, Route, RouteRequestParameter, RouteResponse | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `aws:ResourceTag/${TagKey}`, `apigateway:Request/AuthorizerType`, `apigateway:Resource/AuthorizerType`, `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Request/ApiName`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Resource/ApiName`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat`, `apigateway:Request/AuthorizerUri`, `apigateway:Resource/AuthorizerUri` |
| `apigateway:POST` | Grants permission to create a particular resource | Write | ApiKeys, Authorizers, BasePathMappings, ClientCertificates, Deployments, DocumentationParts, DocumentationVersions, DomainNameAccessAssociations, DomainNames, GatewayResponses, IntegrationResponse, MethodResponse, Models, PrivateBasePathMappings, RequestValidators, Resources, RestApis, Stages, UsagePlanKeys, UsagePlans, VpcLinks, ApiMappings, Apis, IntegrationResponses, Integrations, RouteResponses, Routes | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `apigateway:Request/AuthorizerType`, `apigateway:Request/StageName`, `apigateway:Request/AccessAssociationSource`, `apigateway:Request/DomainNameArn`, `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/RoutingMode`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Request/AuthorizerUri` |
| `apigateway:PUT` | Grants permission to update a particular resource | Write | DocumentationPart, GatewayResponse, IntegrationResponse, MethodResponse, RestApi, Tags, Api, Apis | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Resource/SecurityPolicy`, `apigateway:Request/AuthorizerUri`, `apigateway:Resource/AuthorizerUri` |
| `apigateway:RejectAccessAssociation` | Grants permission to reject an existing access association owned by another account to a custom domain name for private APIs | Permissions management, Write | PrivateDomainName | `apigateway:Request/EndpointType`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}` |
| `apigateway:RemoveCertificateFromDomain` | Grants permission to remove certificates for mutual TLS authentication from a domain name. This is an additional authorization control for managing the DomainName resource due to the sensitive nature of mTLS | Permissions management, Write | DomainName, DomainNames | `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `aws:ResourceTag/${TagKey}` |
| `apigateway:SetWebACL` | Grants permission to set a WAF access control list (ACL). This is an additional authorization control for managing the Stage resource due to the sensitive nature of WebAcl's | Permissions management, Write | Stage, Stages | `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat`, `aws:ResourceTag/${TagKey}` |
| `apigateway:UpdateDomainNameManagementPolicy` | Grants permission to update the management policy of a custom domain name for private APIs | Permissions management, Write | PrivateDomainName | `apigateway:Request/EndpointType`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}` |
| `apigateway:UpdateDomainNamePolicy` | Grants permission to update the invoke policy of a custom domain name for private APIs | Permissions management, Write | DomainNames, PrivateDomainName | `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}`, `apigateway:Resource/EndpointType` |
| `apigateway:UpdateRestApiPolicy` | Grants permission to manage the IAM resource policy for an API. This is an additional authorization control for managing an API due to the sensitive nature of the resource policy | Permissions management, Write | RestApi, RestApis | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Resource/SecurityPolicy`, `aws:ResourceTag/${TagKey}` |
| `apigateway:CreatePortal` | Grants permission to create a Portal | Write | Portal\* | `apigateway:Request/CognitoUserPoolArn`, `apigateway:Request/PortalDisplayName`, `apigateway:Request/PortalDomainName`, `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apigateway:CreatePortalProduct` | Grants permission to create a Portal Product | Write | PortalProduct\* | `apigateway:Request/PortalProductDisplayName`, `apigateway:Resource/PortalProductDisplayName`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apigateway:CreateProductPage` | Grants permission to create a Product Page | Write | ProductPage\* | `apigateway:Request/ProductPageTitle`, `apigateway:Resource/ProductPageTitle`, `aws:ResourceTag/${TagKey}` |
| `apigateway:CreateProductRestEndpointPage` | Grants permission to create a Product REST Endpoint Page | Write | ProductRestEndpointPage\* | `apigateway:Request/Method`, `apigateway:Request/ProductRestEndpointPageEndpointPrefix`, `apigateway:Request/RestApiId`, `apigateway:Request/Stage`, `apigateway:Resource/Method`, `apigateway:Resource/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/RestApiId`, `apigateway:Resource/Stage`, `aws:ResourceTag/${TagKey}` |
| `apigateway:CreateRoutingRule` | Grants permission to create a routing rule | Write | RoutingRule\* | `apigateway:Request/ConditionBasePaths`, `apigateway:Request/Priority`, `apigateway:Resource/ConditionBasePaths`, `apigateway:Resource/Priority`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DeletePortal` | Grants permission to delete a Portal | Write | Portal\* | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DeletePortalProduct` | Grants permission to delete a Portal Product | Write | PortalProduct\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DeletePortalProductSharingPolicy` | Grants permission to delete a Portal Product Sharing Policy | Permissions management, Write | PortalProduct\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DeleteProductPage` | Grants permission to delete a Product Page | Write | ProductPage\* | `apigateway:Resource/ProductPageTitle`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DeleteProductRestEndpointPage` | Grants permission to delete a Product REST Endpoint Page | Write | PortalProduct\*, ProductRestEndpointPage\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}`, `apigateway:Resource/Method`, `apigateway:Resource/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/RestApiId`, `apigateway:Resource/Stage` |
| `apigateway:DeleteRoutingRule` | Grants permission to delete a routing rule | Write | RoutingRule\* | `apigateway:Resource/ConditionBasePaths`, `apigateway:Resource/Priority`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DisablePortal` | Grants permission to disable a Portal | Write | Portal\* | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `apigateway:GetPortal` | Grants permission to read a Portal | Read | Portal\* | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `apigateway:GetPortalProduct` | Grants permission to read a Portal Product | Read | PortalProduct\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}` |
| `apigateway:GetPortalProductSharingPolicy` | Grants permission to read a Portal Product Sharing Policy | Read | PortalProduct\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}` |
| `apigateway:GetProductPage` | Grants permission to read a Product Page | Read | PortalProduct, ProductPage\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}`, `apigateway:Resource/ProductPageTitle` |
| `apigateway:GetProductRestEndpointPage` | Grants permission to read a Product REST Endpoint Page | Read | PortalProduct, ProductRestEndpointPage\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}`, `apigateway:Resource/Method`, `apigateway:Resource/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/RestApiId`, `apigateway:Resource/Stage` |
| `apigateway:GetRoutingRule` | Grants permission to read a routing rule | Read | RoutingRule\* | `apigateway:Resource/ConditionBasePaths`, `apigateway:Resource/Priority`, `aws:ResourceTag/${TagKey}` |
| `apigateway:ListPortalProducts` | Grants permission to list Portal Products | List | PortalProduct\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}` |
| `apigateway:ListPortals` | Grants permission to list Portals | List | Portal\* | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `apigateway:ListProductPages` | Grants permission to list Product Pages | List | PortalProduct, ProductPage\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}`, `apigateway:Resource/ProductPageTitle` |
| `apigateway:ListProductRestEndpointPages` | Grants permission to list Product REST Endpoint Pages | List | PortalProduct, ProductRestEndpointPage\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}`, `apigateway:Resource/Method`, `apigateway:Resource/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/RestApiId`, `apigateway:Resource/Stage` |
| `apigateway:ListRoutingRules` | Grants permission to list routing rules under a domain name | List | RoutingRule\* | `apigateway:Resource/ConditionBasePaths`, `apigateway:Resource/Priority`, `aws:ResourceTag/${TagKey}` |
| `apigateway:PreviewPortal` | Grants permission to preview a Portal | Write | Portal\* | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `apigateway:PublishPortal` | Grants permission to publish a Portal | Write | Portal\* | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `apigateway:PutPortalProductSharingPolicy` | Grants permission to put a Portal Product Sharing Policy | Permissions management, Write | PortalProduct\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}` |
| `apigateway:UpdatePortal` | Grants permission to update a Portal | Write | Portal\* | `apigateway:Request/CognitoUserPoolArn`, `apigateway:Request/PortalDisplayName`, `apigateway:Request/PortalDomainName`, `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apigateway:UpdatePortalProduct` | Grants permission to update a Portal Product | Write | PortalProduct\* | `apigateway:Request/PortalProductDisplayName`, `apigateway:Resource/PortalProductDisplayName`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apigateway:UpdateProductPage` | Grants permission to update a Product Page | Write | ProductPage\* | `apigateway:Request/ProductPageTitle`, `apigateway:Resource/ProductPageTitle`, `aws:ResourceTag/${TagKey}` |
| `apigateway:UpdateProductRestEndpointPage` | Grants permission to update a Product REST Endpoint Page | Write | ProductRestEndpointPage\* | `apigateway:Request/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/Method`, `apigateway:Resource/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/RestApiId`, `apigateway:Resource/Stage`, `aws:ResourceTag/${TagKey}` |
| `apigateway:UpdateRoutingRule` | Grants permission to update a routing rule using the PutRoutingRule API | Write | RoutingRule\* | `apigateway:Request/ConditionBasePaths`, `apigateway:Request/Priority`, `apigateway:Resource/ConditionBasePaths`, `apigateway:Resource/Priority`, `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Account` | `arn:${Partition}:apigateway:${Region}::/account` | not listed |
| `ApiKey` | `arn:${Partition}:apigateway:${Region}::/apikeys/${ApiKeyId}` | `aws:ResourceTag/${TagKey}` |
| `ApiKeys` | `arn:${Partition}:apigateway:${Region}::/apikeys` | `aws:ResourceTag/${TagKey}` |
| `Authorizer` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/authorizers/${AuthorizerId}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/authorizers/${AuthorizerId}` | `apigateway:Request/AuthorizerType`, `apigateway:Resource/AuthorizerType`, `aws:ResourceTag/${TagKey}` |
| `Authorizers` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/authorizers, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/authorizers` | `apigateway:Request/AuthorizerType`, `aws:ResourceTag/${TagKey}` |
| `BasePathMapping` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}/basepathmappings/${BasePath}` | `aws:ResourceTag/${TagKey}` |
| `BasePathMappings` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}/basepathmappings` | `aws:ResourceTag/${TagKey}` |
| `ClientCertificate` | `arn:${Partition}:apigateway:${Region}::/clientcertificates/${ClientCertificateId}` | `aws:ResourceTag/${TagKey}` |
| `ClientCertificates` | `arn:${Partition}:apigateway:${Region}::/clientcertificates` | `aws:ResourceTag/${TagKey}` |
| `Deployment` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/deployments/${DeploymentId}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/deployments/${DeploymentId}` | `aws:ResourceTag/${TagKey}` |
| `Deployments` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/deployments, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/deployments` | `apigateway:Request/StageName`, `aws:ResourceTag/${TagKey}` |
| `DocumentationPart` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/documentation/parts/${DocumentationPartId}` | `aws:ResourceTag/${TagKey}` |
| `DocumentationParts` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/documentation/parts` | `aws:ResourceTag/${TagKey}` |
| `DocumentationVersion` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/documentation/versions/${DocumentationVersionId}` | `aws:ResourceTag/${TagKey}` |
| `DocumentationVersions` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/documentation/versions` | `aws:ResourceTag/${TagKey}` |
| `DomainName` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}` | `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `aws:ResourceTag/${TagKey}` |
| `DomainNameAccessAssociation` | `arn:${Partition}:apigateway:${Region}:${Account}:/domainnameaccessassociations/domainname/${DomainName}/${SourceType}/${SourceId}` | not listed |
| `DomainNameAccessAssociations` | `arn:${Partition}:apigateway:${Region}:${Account}:/domainnameaccessassociations` | `apigateway:Request/AccessAssociationSource`, `apigateway:Request/DomainNameArn`, `aws:ResourceTag/${TagKey}` |
| `DomainNames` | `arn:${Partition}:apigateway:${Region}::/domainnames` | `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}` |
| `GatewayResponse` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/gatewayresponses/${ResponseType}` | `aws:ResourceTag/${TagKey}` |
| `GatewayResponses` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/gatewayresponses` | `aws:ResourceTag/${TagKey}` |
| `Integration` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/integrations/${IntegrationId}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/resources/${ResourceId}/methods/${HttpMethodType}/integration` | `aws:ResourceTag/${TagKey}` |
| `IntegrationResponse` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/integrations/${IntegrationId}/integrationresponses/${IntegrationResponseId}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/resources/${ResourceId}/methods/${HttpMethodType}/integration/responses/${StatusCode}` | `aws:ResourceTag/${TagKey}` |
| `Method` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/resources/${ResourceId}/methods/${HttpMethodType}` | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/RouteAuthorizationType`, `aws:ResourceTag/${TagKey}` |
| `MethodResponse` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/resources/${ResourceId}/methods/${HttpMethodType}/responses/${StatusCode}` | `aws:ResourceTag/${TagKey}` |
| `Model` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/models/${ModelId}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/models/${ModelName}` | `aws:ResourceTag/${TagKey}` |
| `Models` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/models, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/models` | `aws:ResourceTag/${TagKey}` |
| `PrivateBasePathMapping` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}\+${DomainIdentifier}/basepathmappings/${BasePath}` | `aws:ResourceTag/${TagKey}` |
| `PrivateBasePathMappings` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}\+${DomainIdentifier}/basepathmappings` | `aws:ResourceTag/${TagKey}` |
| `PrivateDomainName` | `arn:${Partition}:apigateway:${Region}:${Account}:/domainnames/${DomainName}\+${DomainIdentifier}` | `apigateway:Request/EndpointType`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}` |
| `RequestValidator` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/requestvalidators/${RequestValidatorId}` | `aws:ResourceTag/${TagKey}` |
| `RequestValidators` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/requestvalidators` | `aws:ResourceTag/${TagKey}` |
| `Resource` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/resources/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `Resources` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/resources` | `aws:ResourceTag/${TagKey}` |
| `RestApi` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}` | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Resource/SecurityPolicy`, `aws:ResourceTag/${TagKey}` |
| `RestApis` | `arn:${Partition}:apigateway:${Region}::/restapis` | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Request/SecurityPolicy`, `aws:ResourceTag/${TagKey}` |
| `Sdk` | `arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/stages/${StageName}/sdks/${SdkType}` | `aws:ResourceTag/${TagKey}` |
| `Stage` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/stages/${StageName}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/stages/${StageName}` | `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat`, `aws:ResourceTag/${TagKey}` |
| `Stages` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/stages, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/stages` | `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `aws:ResourceTag/${TagKey}` |
| `Tags` | `arn:${Partition}:apigateway:${Region}::/tags/${UrlEncodedResourceARN}` | not listed |
| `Template` | `arn:${Partition}:apigateway:${Region}::/restapis/models/${ModelName}/template` | `aws:ResourceTag/${TagKey}` |
| `UsagePlan` | `arn:${Partition}:apigateway:${Region}::/usageplans/${UsagePlanId}` | `aws:ResourceTag/${TagKey}` |
| `UsagePlanKey` | `arn:${Partition}:apigateway:${Region}::/usageplans/${UsagePlanId}/keys/${Id}` | `aws:ResourceTag/${TagKey}` |
| `UsagePlanKeys` | `arn:${Partition}:apigateway:${Region}::/usageplans/${UsagePlanId}/keys` | `aws:ResourceTag/${TagKey}` |
| `UsagePlans` | `arn:${Partition}:apigateway:${Region}::/usageplans` | `aws:ResourceTag/${TagKey}` |
| `VpcLink` | `arn:${Partition}:apigateway:${Region}::/vpclinks/${VpcLinkId}` | `aws:ResourceTag/${TagKey}` |
| `VpcLinks` | `arn:${Partition}:apigateway:${Region}::/vpclinks` | `aws:ResourceTag/${TagKey}` |
| `AccessLogSettings` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/stages/${StageName}/accesslogsettings` | `aws:ResourceTag/${TagKey}` |
| `Api` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}` | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/AuthorizerUri`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `aws:ResourceTag/${TagKey}` |
| `ApiMapping` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}/apimappings/${ApiMappingId}` | `aws:ResourceTag/${TagKey}` |
| `ApiMappings` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}/apimappings` | `aws:ResourceTag/${TagKey}` |
| `Apis` | `arn:${Partition}:apigateway:${Region}::/apis` | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `aws:ResourceTag/${TagKey}` |
| `AuthorizersCache` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/stages/${StageName}/cache/authorizers` | `aws:ResourceTag/${TagKey}` |
| `Cors` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/cors` | `aws:ResourceTag/${TagKey}` |
| `ExportedAPI` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/exports/${Specification}` | `aws:ResourceTag/${TagKey}` |
| `IntegrationResponses` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/integrations/${IntegrationId}/integrationresponses` | `aws:ResourceTag/${TagKey}` |
| `Integrations` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/integrations` | `aws:ResourceTag/${TagKey}` |
| `ModelTemplate` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/models/${ModelId}/template` | `aws:ResourceTag/${TagKey}` |
| `Portal` | `arn:${Partition}:apigateway:${Region}:${Account}:/portals/${PortalId}` | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `PortalProduct` | `arn:${Partition}:apigateway:${Region}:${Account}:/portalproducts/${PortalProductId}` | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}` |
| `ProductPage` | `arn:${Partition}:apigateway:${Region}:${Account}:/portalproducts/${PortalProductId}/productpages/${ProductPageId}` | `apigateway:Resource/ProductPageTitle`, `aws:ResourceTag/${TagKey}` |
| `ProductRestEndpointPage` | `arn:${Partition}:apigateway:${Region}:${Account}:/portalproducts/${PortalProductId}/productrestendpointpages/${ProductRestEndpointPageId}` | `apigateway:Resource/Method`, `apigateway:Resource/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/RestApiId`, `apigateway:Resource/Stage`, `aws:ResourceTag/${TagKey}` |
| `Route` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/routes/${RouteId}` | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/RouteAuthorizationType`, `aws:ResourceTag/${TagKey}` |
| `RouteRequestParameter` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/routes/${RouteId}/requestparameters/${RequestParameterKey}` | `aws:ResourceTag/${TagKey}` |
| `RouteResponse` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/routes/${RouteId}/routeresponses/${RouteResponseId}` | `aws:ResourceTag/${TagKey}` |
| `RouteResponses` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/routes/${RouteId}/routeresponses` | `aws:ResourceTag/${TagKey}` |
| `RouteSettings` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/stages/${StageName}/routesettings/${RouteKey}` | `aws:ResourceTag/${TagKey}` |
| `Routes` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/routes` | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/RouteAuthorizationType`, `aws:ResourceTag/${TagKey}` |
| `RoutingRule` | `arn:${Partition}:apigateway:${Region}:${Account}:/domainnames/${DomainName}/routingrules/${RoutingRuleId}` | `apigateway:Resource/ConditionBasePaths`, `apigateway:Resource/Priority`, `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `apigateway:Request/AccessAssociationSource` | Filters access by access association source. Available during the CreateDomainNameAccessAssociation operation | String |
| `apigateway:Request/AccessLoggingDestination` | Filters access by access log destination. Available during the CreateStage and UpdateStage operations | String |
| `apigateway:Request/AccessLoggingFormat` | Filters access by access log format. Available during the CreateStage and UpdateStage operations | String |
| `apigateway:Request/ApiKeyRequired` | Filters access by whether an API key is required or not. Available during the CreateMethod and PutMethod operations. Also available as a collection during import and reimport | ArrayOfBool |
| `apigateway:Request/ApiName` | Filters access by API name. Available during the CreateRestApi and UpdateRestApi operations | String |
| `apigateway:Request/AuthorizerType` | Filters access by type of authorizer in the request, for example TOKEN, REQUEST, JWT. Available during CreateAuthorizer and UpdateAuthorizer. Also available during import and reimport as an ArrayOfString | ArrayOfString |
| `apigateway:Request/DisableExecuteApiEndpoint` | Filters access by status of the default execute-api endpoint. Available during the CreateRestApi and DeleteRestApi operations | Bool |
| `apigateway:Request/DomainNameArn` | Filters access by domain name ARN. Available during the CreateDomainNameAccessAssociation operation | ARN |
| `apigateway:Request/EndpointType` | Filters access by endpoint type. Available during the CreateDomainName, UpdateDomainName, CreateRestApi, and UpdateRestApi operations | ArrayOfString |
| `apigateway:Request/MtlsTrustStoreUri` | Filters access by URI of the truststore used for mutual TLS authentication. Available during the CreateDomainName and UpdateDomainName operations | String |
| `apigateway:Request/MtlsTrustStoreVersion` | Filters access by version of the truststore used for mutual TLS authentication. Available during the CreateDomainName and UpdateDomainName operations | String |
| `apigateway:Request/RouteAuthorizationType` | Filters access by authorization type, for example NONE, AWS\_IAM, CUSTOM, JWT, COGNITO\_USER\_POOLS. Available during the CreateMethod and PutMethod operations Also available as a collection during import | ArrayOfString |
| `apigateway:Request/RoutingMode` | Filters access by routing mode of the domain name. Available during the CreateDomainName and UpdateDomainName operations | String |
| `apigateway:Request/SecurityPolicy` | Filters access by TLS version. Available during the CreateDomain and UpdateDomain operations | ArrayOfString |
| `apigateway:Request/StageName` | Filters access by stage name of the deployment that you attempt to create. Available during the CreateDeployment operation | String |
| `apigateway:Resource/AccessLoggingDestination` | Filters access by access log destination of the current Stage resource. Available during the UpdateStage and DeleteStage operations | String |
| `apigateway:Resource/AccessLoggingFormat` | Filters access by access log format of the current Stage resource. Available during the UpdateStage and DeleteStage operations | String |
| `apigateway:Resource/ApiKeyRequired` | Filters access by whether an API key is required or not for the existing Method resource. Available during the PutMethod and DeleteMethod operations. Also available as a collection during reimport | ArrayOfBool |
| `apigateway:Resource/ApiName` | Filters access by API name of the existing RestApi resource. Available during UpdateRestApi and DeleteRestApi operations | String |
| `apigateway:Resource/AuthorizerType` | Filters access by the current type of authorizer, for example TOKEN, REQUEST, JWT. Available during UpdateAuthorizer and DeleteAuthorizer operations. Also available during reimport as an ArrayOfString | ArrayOfString |
| `apigateway:Resource/DisableExecuteApiEndpoint` | Filters access by status of the default execute-api endpoint of the current RestApi resource. Available during UpdateRestApi and DeleteRestApi operations | Bool |
| `apigateway:Resource/EndpointType` | Filters access by endpoint type. Available during the UpdateDomainName, DeleteDomainName, UpdateRestApi, and DeleteRestApi operations | ArrayOfString |
| `apigateway:Resource/MtlsTrustStoreUri` | Filters access by URI of the truststore used for mutual TLS authentication. Available during UpdateDomainName and DeleteDomainName operations | String |
| `apigateway:Resource/MtlsTrustStoreVersion` | Filters access by version of the truststore used for mutual TLS authentication. Available during UpdateDomainName and DeleteDomainName operations | String |
| `apigateway:Resource/RouteAuthorizationType` | Filters access by authorization type of the existing Method resource, for example NONE, AWS\_IAM, CUSTOM, JWT, COGNITO\_USER\_POOLS. Available during the PutMethod and DeleteMethod operations. Also available as a collection during reimport | ArrayOfString |
| `apigateway:Resource/RoutingMode` | Filters access by routing mode of the domain name. Available during the UpdateDomainName and DeleteDomainName operations | String |
| `apigateway:Resource/SecurityPolicy` | Filters access by TLS version. Available during UpdateDomain and DeleteDomain operations | ArrayOfString |
| `aws:RequestTag/${TagKey}` | Filters access by the tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in the request | ArrayOfString |
| `apigateway:Request/AuthorizerUri` | Filters access by URI of a Lambda authorizer function. Available during CreateAuthorizer and UpdateAuthorizer. Also available during import and reimport as an ArrayOfString | ArrayOfString |
| `apigateway:Request/CognitoUserPoolArn` | Filters access by a Portal's CognitoUserPoolArn that is passed in the request | ARN |
| `apigateway:Request/ConditionBasePaths` | Filters access by base paths defined on the condition of a routing rule. Available during the CreateRoutingRule and UpdateRoutingRule operations | ArrayOfString |
| `apigateway:Request/Method` | Filters access by a ProductRestEndpointPage's HTTP Method that is passed in the request | String |
| `apigateway:Request/PortalDisplayName` | Filters access by a Portal's Display Name that is passed in the request | String |
| `apigateway:Request/PortalDomainName` | Filters access by a Portal's vanity domain name that is passed in the request | String |
| `apigateway:Request/PortalProductDisplayName` | Filters access by a PortalProduct's Display Name that is passed in the request | String |
| `apigateway:Request/Priority` | Filters access by priority of the routing rule. Available during the CreateRoutingRule and UpdateRoutingRule operations | Numeric |
| `apigateway:Request/ProductPageTitle` | Filters access by a ProductPage's Title that is passed in the request | String |
| `apigateway:Request/ProductRestEndpointPageEndpointPrefix` | Filters access by a ProductRestEndpointPage's EndpointPrefix that is passed in the request | String |
| `apigateway:Request/RestApiId` | Filters access by a ProductRestEndpointPage's Amazon API Gateway API ID that is passed in the request | String |
| `apigateway:Request/Stage` | Filters access by a ProductRestEndpointPage's Amazon API Gateway Stage Name that is passed in the request | String |
| `apigateway:Resource/AuthorizerUri` | Filters access by the URI of the current Lambda authorizer associated with the current API. Available during UpdateAuthorizer and DeleteAuthorizer. Also available as a collection during reimport | ArrayOfString |
| `apigateway:Resource/CognitoUserPoolArn` | Filters access by a Portal's CognitoUserPoolArn associated with the resource | ARN |
| `apigateway:Resource/ConditionBasePaths` | Filters access by base paths defined on the condition of the existing routing rule. Available during the UpdateRoutingRule and DeleteRoutingRule operations | ArrayOfString |
| `apigateway:Resource/Method` | Filters access by a ProductRestEndpointPage's HTTP Method associated with the resource | String |
| `apigateway:Resource/PortalDisplayName` | Filters access by a Portal's Display Name associated with the resource | String |
| `apigateway:Resource/PortalDomainName` | Filters access by a Portal's vanity domain name associated with the resource | String |
| `apigateway:Resource/PortalProductDisplayName` | Filters access by a PortalProduct's Display Name associated with the resource | String |
| `apigateway:Resource/PortalPublishStatus` | Filters access by a Portal's published status associated with the resource | String |
| `apigateway:Resource/Priority` | Filters access by priority of the existing routing rule. Available during the UpdateRoutingRule and DeleteRoutingRule operations | Numeric |
| `apigateway:Resource/ProductPageTitle` | Filters access by a ProductPage's Title associated with the resource | String |
| `apigateway:Resource/ProductRestEndpointPageEndpointPrefix` | Filters access by a ProductRestEndpointPage's EndpointPrefix associated with the resource | String |
| `apigateway:Resource/RestApiId` | Filters access by a ProductRestEndpointPage's Amazon API Gateway API ID associated with the resource | String |
| `apigateway:Resource/Stage` | Filters access by a ProductRestEndpointPage's Amazon API Gateway Stage Name associated with the resource | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateApiKey` | not listed | `apigateway:POST`, `apigateway:PUT` |
| `CreateAuthorizer` | not listed | `apigateway:POST`, `iam:PassRole` |
| `CreateBasePathMapping` | not listed | `apigateway:POST` |
| `CreateDeployment` | not listed | `apigateway:POST` |
| `CreateDocumentationPart` | not listed | `apigateway:POST` |
| `CreateDocumentationVersion` | not listed | `apigateway:POST` |
| `CreateDomainName` | not listed | `apigateway:AddCertificateToDomain`, `apigateway:POST`, `apigateway:PUT`, `apigateway:UpdateDomainNamePolicy` |
| `CreateDomainNameAccessAssociation` | not listed | `apigateway:CreateAccessAssociation`, `apigateway:POST`, `apigateway:PUT` |
| `CreateModel` | not listed | `apigateway:POST` |
| `CreateRequestValidator` | not listed | `apigateway:POST` |
| `CreateResource` | not listed | `apigateway:POST` |
| `CreateRestApi` | not listed | `apigateway:POST`, `apigateway:PUT`, `apigateway:UpdateRestApiPolicy` |
| `CreateStage` | not listed | `apigateway:POST`, `apigateway:PUT` |
| `CreateUsagePlan` | not listed | `apigateway:POST`, `apigateway:PUT` |
| `CreateUsagePlanKey` | not listed | `apigateway:POST` |
| `CreateVpcLink` | not listed | `apigateway:POST`, `apigateway:PUT` |
| `DeleteApiKey` | not listed | `apigateway:DELETE` |
| `DeleteAuthorizer` | not listed | `apigateway:DELETE` |
| `DeleteBasePathMapping` | not listed | `apigateway:DELETE` |
| `DeleteClientCertificate` | not listed | `apigateway:DELETE` |
| `DeleteDeployment` | not listed | `apigateway:DELETE` |
| `DeleteDocumentationPart` | not listed | `apigateway:DELETE` |
| `DeleteDocumentationVersion` | not listed | `apigateway:DELETE` |
| `DeleteDomainName` | not listed | `apigateway:DELETE`, `apigateway:RemoveCertificateFromDomain` |
| `DeleteDomainNameAccessAssociation` | not listed | `apigateway:DELETE` |
| `DeleteGatewayResponse` | not listed | `apigateway:DELETE` |
| `DeleteIntegration` | not listed | `apigateway:DELETE` |
| `DeleteIntegrationResponse` | not listed | `apigateway:DELETE` |
| `DeleteMethod` | not listed | `apigateway:DELETE` |
| `DeleteMethodResponse` | not listed | `apigateway:DELETE` |
| `DeleteModel` | not listed | `apigateway:DELETE` |
| `DeleteRequestValidator` | not listed | `apigateway:DELETE` |
| `DeleteResource` | not listed | `apigateway:DELETE` |
| `DeleteRestApi` | not listed | `apigateway:DELETE` |
| `DeleteStage` | not listed | `apigateway:DELETE` |
| `DeleteUsagePlan` | not listed | `apigateway:DELETE` |
| `DeleteUsagePlanKey` | not listed | `apigateway:DELETE` |
| `DeleteVpcLink` | not listed | `apigateway:DELETE` |
| `FlushStageAuthorizersCache` | not listed | `apigateway:DELETE` |
| `FlushStageCache` | not listed | `apigateway:DELETE` |
| `GenerateClientCertificate` | not listed | `apigateway:POST`, `apigateway:PUT` |
| `GetAccount` | not listed | `apigateway:GET` |
| `GetApiKey` | not listed | `apigateway:GET` |
| `GetApiKeys` | not listed | `apigateway:GET` |
| `GetAuthorizer` | not listed | `apigateway:GET` |
| `GetAuthorizers` | not listed | `apigateway:GET` |
| `GetBasePathMapping` | not listed | `apigateway:GET` |
| `GetBasePathMappings` | not listed | `apigateway:GET` |
| `GetClientCertificate` | not listed | `apigateway:GET` |
| `GetClientCertificates` | not listed | `apigateway:GET` |
| `GetDeployment` | not listed | `apigateway:GET` |
| `GetDeployments` | not listed | `apigateway:GET` |
| `GetDocumentationPart` | not listed | `apigateway:GET` |
| `GetDocumentationParts` | not listed | `apigateway:GET` |
| `GetDocumentationVersion` | not listed | `apigateway:GET` |
| `GetDocumentationVersions` | not listed | `apigateway:GET` |
| `GetDomainName` | not listed | `apigateway:GET` |
| `GetDomainNameAccessAssociations` | not listed | `apigateway:GET` |
| `GetDomainNames` | not listed | `apigateway:GET` |
| `GetExport` | not listed | `apigateway:GET` |
| `GetGatewayResponse` | not listed | `apigateway:GET` |
| `GetGatewayResponses` | not listed | `apigateway:GET` |
| `GetIntegration` | not listed | `apigateway:GET` |
| `GetIntegrationResponse` | not listed | `apigateway:GET` |
| `GetMethod` | not listed | `apigateway:GET` |
| `GetMethodResponse` | not listed | `apigateway:GET` |
| `GetModel` | not listed | `apigateway:GET` |
| `GetModelTemplate` | not listed | `apigateway:GET` |
| `GetModels` | not listed | `apigateway:GET` |
| `GetRequestValidator` | not listed | `apigateway:GET` |
| `GetRequestValidators` | not listed | `apigateway:GET` |
| `GetResource` | not listed | `apigateway:GET` |
| `GetResources` | not listed | `apigateway:GET` |
| `GetRestApi` | not listed | `apigateway:GET` |
| `GetRestApis` | not listed | `apigateway:GET` |
| `GetSdk` | not listed | `apigateway:GET` |
| `GetSdkType` | not listed | `apigateway:GET` |
| `GetSdkTypes` | not listed | `apigateway:GET` |
| `GetStage` | not listed | `apigateway:GET` |
| `GetStages` | not listed | `apigateway:GET` |
| `GetTags` | not listed | `apigateway:GET` |
| `GetUsage` | not listed | `apigateway:GET` |
| `GetUsagePlan` | not listed | `apigateway:GET` |
| `GetUsagePlanKey` | not listed | `apigateway:GET` |
| `GetUsagePlanKeys` | not listed | `apigateway:GET` |
| `GetUsagePlans` | not listed | `apigateway:GET` |
| `GetVpcLink` | not listed | `apigateway:GET` |
| `GetVpcLinks` | not listed | `apigateway:GET` |
| `ImportApiKeys` | not listed | `apigateway:POST` |
| `ImportDocumentationParts` | not listed | `apigateway:PUT` |
| `ImportRestApi` | not listed | `apigateway:POST`, `apigateway:UpdateRestApiPolicy`, `iam:PassRole` |
| `PutGatewayResponse` | not listed | `apigateway:PUT` |
| `PutIntegration` | not listed | `apigateway:PUT`, `iam:PassRole` |
| `PutIntegrationResponse` | not listed | `apigateway:PUT` |
| `PutMethod` | not listed | `apigateway:PUT` |
| `PutMethodResponse` | not listed | `apigateway:PUT` |
| `PutRestApi` | not listed | `apigateway:PUT`, `apigateway:UpdateRestApiPolicy`, `iam:PassRole` |
| `RejectDomainNameAccessAssociation` | not listed | `apigateway:RejectAccessAssociation` |
| `TagResource` | not listed | `apigateway:PATCH`, `apigateway:POST`, `apigateway:PUT` |
| `TestInvokeAuthorizer` | not listed | `apigateway:POST` |
| `TestInvokeMethod` | not listed | `apigateway:POST` |
| `UntagResource` | not listed | `apigateway:DELETE`, `apigateway:PATCH` |
| `UpdateAccount` | not listed | `apigateway:PATCH`, `iam:PassRole` |
| `UpdateApiKey` | not listed | `apigateway:PATCH` |
| `UpdateAuthorizer` | not listed | `apigateway:PATCH`, `iam:PassRole` |
| `UpdateBasePathMapping` | not listed | `apigateway:PATCH` |
| `UpdateClientCertificate` | not listed | `apigateway:PATCH` |
| `UpdateDeployment` | not listed | `apigateway:PATCH` |
| `UpdateDocumentationPart` | not listed | `apigateway:PATCH` |
| `UpdateDocumentationVersion` | not listed | `apigateway:PATCH` |
| `UpdateDomainName` | not listed | `apigateway:AddCertificateToDomain`, `apigateway:PATCH`, `apigateway:RemoveCertificateFromDomain`, `apigateway:UpdateDomainNameManagementPolicy`, `apigateway:UpdateDomainNamePolicy` |
| `UpdateGatewayResponse` | not listed | `apigateway:PATCH` |
| `UpdateIntegration` | not listed | `apigateway:PATCH`, `iam:PassRole` |
| `UpdateIntegrationResponse` | not listed | `apigateway:PATCH` |
| `UpdateMethod` | not listed | `apigateway:PATCH` |
| `UpdateMethodResponse` | not listed | `apigateway:PATCH` |
| `UpdateModel` | not listed | `apigateway:PATCH` |
| `UpdateRequestValidator` | not listed | `apigateway:PATCH` |
| `UpdateResource` | not listed | `apigateway:PATCH` |
| `UpdateRestApi` | not listed | `apigateway:PATCH`, `apigateway:UpdateRestApiPolicy` |
| `UpdateStage` | not listed | `apigateway:PATCH` |
| `UpdateUsage` | not listed | `apigateway:PATCH` |
| `UpdateUsagePlan` | not listed | `apigateway:PATCH` |
| `UpdateVpcLink` | not listed | `apigateway:PATCH` |
| `CreateApi` | not listed | `apigateway:POST`, `iam:PassRole` |
| `CreateApiMapping` | not listed | `apigateway:POST` |
| `CreateAuthorizer` | not listed | `apigateway:POST`, `iam:PassRole` |
| `CreateDeployment` | not listed | `apigateway:POST` |
| `CreateDomainName` | not listed | `apigateway:AddCertificateToDomain`, `apigateway:POST`, `apigateway:PUT`, `apigateway:UpdateDomainNamePolicy` |
| `CreateIntegration` | not listed | `apigateway:POST`, `iam:PassRole` |
| `CreateIntegrationResponse` | not listed | `apigateway:POST` |
| `CreateModel` | not listed | `apigateway:POST` |
| `CreatePortal` | not listed | `apigateway:CreatePortal`, `apigateway:GetPortalProduct`, `apigateway:POST` |
| `CreatePortalProduct` | not listed | `apigateway:CreatePortalProduct`, `apigateway:POST` |
| `CreateProductPage` | not listed | `apigateway:CreateProductPage` |
| `CreateProductRestEndpointPage` | not listed | `apigateway:CreateProductRestEndpointPage` |
| `CreateRoute` | not listed | `apigateway:POST` |
| `CreateRouteResponse` | not listed | `apigateway:POST` |
| `CreateRoutingRule` | not listed | `apigateway:CreateRoutingRule` |
| `CreateStage` | not listed | `apigateway:POST`, `apigateway:PUT` |
| `CreateVpcLink` | not listed | `apigateway:POST`, `apigateway:PUT` |
| `DeleteAccessLogSettings` | not listed | `apigateway:DELETE` |
| `DeleteApi` | not listed | `apigateway:DELETE` |
| `DeleteApiMapping` | not listed | `apigateway:DELETE` |
| `DeleteAuthorizer` | not listed | `apigateway:DELETE` |
| `DeleteCorsConfiguration` | not listed | `apigateway:DELETE` |
| `DeleteDeployment` | not listed | `apigateway:DELETE` |
| `DeleteDomainName` | not listed | `apigateway:DELETE`, `apigateway:RemoveCertificateFromDomain` |
| `DeleteIntegration` | not listed | `apigateway:DELETE` |
| `DeleteIntegrationResponse` | not listed | `apigateway:DELETE` |
| `DeleteModel` | not listed | `apigateway:DELETE` |
| `DeletePortal` | not listed | `apigateway:DeletePortal` |
| `DeletePortalProduct` | not listed | `apigateway:DeletePortalProduct` |
| `DeletePortalProductSharingPolicy` | not listed | `apigateway:DeletePortalProductSharingPolicy` |
| `DeleteProductPage` | not listed | `apigateway:DeleteProductPage` |
| `DeleteProductRestEndpointPage` | not listed | `apigateway:DeleteProductRestEndpointPage` |
| `DeleteRoute` | not listed | `apigateway:DELETE` |
| `DeleteRouteRequestParameter` | not listed | `apigateway:DELETE` |
| `DeleteRouteResponse` | not listed | `apigateway:DELETE` |
| `DeleteRouteSettings` | not listed | `apigateway:DELETE` |
| `DeleteRoutingRule` | not listed | `apigateway:DeleteRoutingRule` |
| `DeleteStage` | not listed | `apigateway:DELETE` |
| `DeleteVpcLink` | not listed | `apigateway:DELETE` |
| `DisablePortal` | not listed | `apigateway:DisablePortal` |
| `ExportApi` | not listed | `apigateway:GET` |
| `GetApi` | not listed | `apigateway:GET` |
| `GetApiMapping` | not listed | `apigateway:GET` |
| `GetApiMappings` | not listed | `apigateway:GET` |
| `GetApis` | not listed | `apigateway:GET` |
| `GetAuthorizer` | not listed | `apigateway:GET` |
| `GetAuthorizers` | not listed | `apigateway:GET` |
| `GetDeployment` | not listed | `apigateway:GET` |
| `GetDeployments` | not listed | `apigateway:GET` |
| `GetDomainName` | not listed | `apigateway:GET` |
| `GetDomainNames` | not listed | `apigateway:GET` |
| `GetIntegration` | not listed | `apigateway:GET` |
| `GetIntegrationResponse` | not listed | `apigateway:GET` |
| `GetIntegrationResponses` | not listed | `apigateway:GET` |
| `GetIntegrations` | not listed | `apigateway:GET` |
| `GetModel` | not listed | `apigateway:GET` |
| `GetModelTemplate` | not listed | `apigateway:GET` |
| `GetModels` | not listed | `apigateway:GET` |
| `GetPortal` | not listed | `apigateway:GetPortal` |
| `GetPortalProduct` | not listed | `apigateway:GetPortalProduct` |
| `GetPortalProductSharingPolicy` | not listed | `apigateway:GetPortalProductSharingPolicy` |
| `GetProductPage` | not listed | `apigateway:GetProductPage` |
| `GetProductRestEndpointPage` | not listed | `apigateway:GetProductRestEndpointPage` |
| `GetRoute` | not listed | `apigateway:GET` |
| `GetRouteResponse` | not listed | `apigateway:GET` |
| `GetRouteResponses` | not listed | `apigateway:GET` |
| `GetRoutes` | not listed | `apigateway:GET` |
| `GetRoutingRule` | not listed | `apigateway:GetRoutingRule` |
| `GetStage` | not listed | `apigateway:GET` |
| `GetStages` | not listed | `apigateway:GET` |
| `GetTags` | not listed | `apigateway:GET` |
| `GetVpcLink` | not listed | `apigateway:GET` |
| `GetVpcLinks` | not listed | `apigateway:GET` |
| `ImportApi` | not listed | `apigateway:POST`, `apigateway:PUT`, `iam:PassRole` |
| `ListPortalProducts` | not listed | `apigateway:ListPortalProducts` |
| `ListPortals` | not listed | `apigateway:ListPortals` |
| `ListProductPages` | not listed | `apigateway:ListProductPages` |
| `ListProductRestEndpointPages` | not listed | `apigateway:ListProductRestEndpointPages` |
| `ListRoutingRules` | not listed | `apigateway:ListRoutingRules` |
| `PreviewPortal` | not listed | `apigateway:GetPortalProduct`, `apigateway:PreviewPortal` |
| `PublishPortal` | not listed | `apigateway:GetPortalProduct`, `apigateway:PublishPortal` |
| `PutPortalProductSharingPolicy` | not listed | `apigateway:PutPortalProductSharingPolicy` |
| `PutRoutingRule` | not listed | `apigateway:UpdateRoutingRule` |
| `ReimportApi` | not listed | `apigateway:DELETE`, `apigateway:POST`, `apigateway:PUT`, `iam:PassRole` |
| `ResetAuthorizersCache` | not listed | `apigateway:DELETE` |
| `TagResource` | not listed | `apigateway:PATCH`, `apigateway:POST`, `apigateway:PUT` |
| `UntagResource` | not listed | `apigateway:DELETE`, `apigateway:PATCH` |
| `UpdateApi` | not listed | `apigateway:PATCH`, `iam:PassRole` |
| `UpdateApiMapping` | not listed | `apigateway:PATCH` |
| `UpdateAuthorizer` | not listed | `apigateway:PATCH`, `iam:PassRole` |
| `UpdateDeployment` | not listed | `apigateway:PATCH` |
| `UpdateDomainName` | not listed | `apigateway:AddCertificateToDomain`, `apigateway:PATCH`, `apigateway:RemoveCertificateFromDomain`, `apigateway:UpdateDomainNameManagementPolicy`, `apigateway:UpdateDomainNamePolicy` |
| `UpdateIntegration` | not listed | `apigateway:PATCH`, `iam:PassRole` |
| `UpdateIntegrationResponse` | not listed | `apigateway:PATCH` |
| `UpdateModel` | not listed | `apigateway:PATCH` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `apigateway:`.
- The documentation lists this prefix in 2 sections; this page merges them (union of resource types and condition keys per action).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Other parts of this prefix: [apigateway-2.md](apigateway-2.md).

## Related

- [README](README.md)
