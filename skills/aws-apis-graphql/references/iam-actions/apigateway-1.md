---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html
---

# Amazon API Gateway Management / Amazon API Gateway Management V2 IAM actions, resources and condition keys (`apigateway`) (part 1/2)

## Signature / Usage

Use `apigateway:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `apigateway` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/apigateway/latest/developerguide/security_iam_id-based-policy-examples.html (lines 83-96 of its Markdown twin https://docs.aws.amazon.com/apigateway/latest/developerguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "apigateway:GET"
      ],
      "Resource": [
        "arn:aws:apigateway:us-east-1::/apis/a123456789/*"
      ]
    }
  ]
}
```

## Options / Props

### Actions

#### Amazon API Gateway Management (`list_apigateway`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `apigateway:AddCertificateToDomain` | Grants permission to add certificates for mutual TLS authentication to a domain name. This is an additional authorization control for managing the DomainName resource due to the sensitive nature of mTLS | Permissions management, Write | DomainName, DomainNames | `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `aws:ResourceTag/${TagKey}` |
| `apigateway:CreateAccessAssociation` | Grants permission to create an access association from an access association source to a custom domain name for private APIs | Permissions management, Write | PrivateDomainName | `apigateway:Request/EndpointType`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DELETE` | Grants permission to delete a particular resource | Write | ApiKey, Authorizer, BasePathMapping, ClientCertificate, Deployment, DocumentationPart, DocumentationVersion, DomainName, DomainNameAccessAssociation, GatewayResponse, Integration, IntegrationResponse, Method, MethodResponse, Model, PrivateBasePathMapping, PrivateDomainName, RequestValidator, Resource, RestApi, Stage, Tags, Template, UsagePlan, UsagePlanKey, VpcLink | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `apigateway:Request/AuthorizerType`, `apigateway:Resource/AuthorizerType`, `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Request/ApiName`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Resource/ApiName`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat` |
| `apigateway:GET` | Grants permission to read a particular resource | Read | Account, ApiKey, ApiKeys, Authorizer, Authorizers, BasePathMapping, BasePathMappings, ClientCertificate, ClientCertificates, Deployment, Deployments, DocumentationPart, DocumentationParts, DocumentationVersion, DocumentationVersions, DomainName, DomainNameAccessAssociations, DomainNames, GatewayResponse, GatewayResponses, Integration, IntegrationResponse, Method, MethodResponse, Model, Models, PrivateBasePathMapping, PrivateBasePathMappings, PrivateDomainName, RequestValidator, RequestValidators, Resource, Resources, RestApi, RestApis, Sdk, Stage, Stages, Tags, UsagePlan, UsagePlanKey, UsagePlanKeys, UsagePlans, VpcLink, VpcLinks | `aws:ResourceTag/${TagKey}`, `apigateway:Request/AuthorizerType`, `apigateway:Resource/AuthorizerType`, `apigateway:Request/StageName`, `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `apigateway:Request/AccessAssociationSource`, `apigateway:Request/DomainNameArn`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Request/ApiName`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Resource/ApiName`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat` |
| `apigateway:PATCH` | Grants permission to update a particular resource | Write | Account, ApiKey, Authorizer, BasePathMapping, ClientCertificate, Deployment, DocumentationPart, DocumentationVersion, DomainName, GatewayResponse, Integration, IntegrationResponse, Method, MethodResponse, Model, PrivateBasePathMapping, PrivateDomainName, RequestValidator, Resource, RestApi, Stage, Template, UsagePlan, UsagePlanKey, VpcLink | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `aws:ResourceTag/${TagKey}`, `apigateway:Request/AuthorizerType`, `apigateway:Resource/AuthorizerType`, `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Request/ApiName`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Resource/ApiName`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat` |
| `apigateway:POST` | Grants permission to create a particular resource | Write | ApiKeys, Authorizers, BasePathMappings, ClientCertificates, Deployments, DocumentationParts, DocumentationVersions, DomainNameAccessAssociations, DomainNames, GatewayResponses, IntegrationResponse, MethodResponse, Models, PrivateBasePathMappings, RequestValidators, Resources, RestApis, Stages, UsagePlanKeys, UsagePlans, VpcLinks | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `apigateway:Request/AuthorizerType`, `apigateway:Request/StageName`, `apigateway:Request/AccessAssociationSource`, `apigateway:Request/DomainNameArn`, `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/RoutingMode`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat` |
| `apigateway:PUT` | Grants permission to update a particular resource | Write | DocumentationPart, GatewayResponse, IntegrationResponse, MethodResponse, RestApi, Tags | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Resource/SecurityPolicy` |
| `apigateway:RejectAccessAssociation` | Grants permission to reject an existing access association owned by another account to a custom domain name for private APIs | Permissions management, Write | PrivateDomainName | `apigateway:Request/EndpointType`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}` |
| `apigateway:RemoveCertificateFromDomain` | Grants permission to remove certificates for mutual TLS authentication from a domain name. This is an additional authorization control for managing the DomainName resource due to the sensitive nature of mTLS | Permissions management, Write | DomainName, DomainNames | `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/EndpointType`, `apigateway:Resource/MtlsTrustStoreUri`, `apigateway:Resource/MtlsTrustStoreVersion`, `apigateway:Resource/RoutingMode`, `apigateway:Resource/SecurityPolicy`, `aws:ResourceTag/${TagKey}` |
| `apigateway:SetWebACL` | Grants permission to set a WAF access control list (ACL). This is an additional authorization control for managing the Stage resource due to the sensitive nature of WebAcl's | Permissions management, Write | Stage, Stages | `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat`, `aws:ResourceTag/${TagKey}` |
| `apigateway:UpdateDomainNameManagementPolicy` | Grants permission to update the management policy of a custom domain name for private APIs | Permissions management, Write | PrivateDomainName | `apigateway:Request/EndpointType`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}` |
| `apigateway:UpdateDomainNamePolicy` | Grants permission to update the invoke policy of a custom domain name for private APIs | Permissions management, Write | DomainNames, PrivateDomainName | `apigateway:Request/EndpointType`, `apigateway:Request/MtlsTrustStoreUri`, `apigateway:Request/MtlsTrustStoreVersion`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}`, `apigateway:Resource/EndpointType` |
| `apigateway:UpdateRestApiPolicy` | Grants permission to manage the IAM resource policy for an API. This is an additional authorization control for managing an API due to the sensitive nature of the resource policy | Permissions management, Write | RestApi, RestApis | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Request/SecurityPolicy`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Resource/SecurityPolicy`, `aws:ResourceTag/${TagKey}` |

#### Amazon API Gateway Management V2 (`list_apigatewayv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `apigateway:CreatePortal` | Grants permission to create a Portal | Write | Portal\* | `apigateway:Request/CognitoUserPoolArn`, `apigateway:Request/PortalDisplayName`, `apigateway:Request/PortalDomainName`, `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apigateway:CreatePortalProduct` | Grants permission to create a Portal Product | Write | PortalProduct\* | `apigateway:Request/PortalProductDisplayName`, `apigateway:Resource/PortalProductDisplayName`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apigateway:CreateProductPage` | Grants permission to create a Product Page | Write | ProductPage\* | `apigateway:Request/ProductPageTitle`, `apigateway:Resource/ProductPageTitle`, `aws:ResourceTag/${TagKey}` |
| `apigateway:CreateProductRestEndpointPage` | Grants permission to create a Product REST Endpoint Page | Write | ProductRestEndpointPage\* | `apigateway:Request/Method`, `apigateway:Request/ProductRestEndpointPageEndpointPrefix`, `apigateway:Request/RestApiId`, `apigateway:Request/Stage`, `apigateway:Resource/Method`, `apigateway:Resource/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/RestApiId`, `apigateway:Resource/Stage`, `aws:ResourceTag/${TagKey}` |
| `apigateway:CreateRoutingRule` | Grants permission to create a routing rule | Write | RoutingRule\* | `apigateway:Request/ConditionBasePaths`, `apigateway:Request/Priority`, `apigateway:Resource/ConditionBasePaths`, `apigateway:Resource/Priority`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DELETE` | Grants permission to delete a particular resource | Write | AccessLogSettings, Api, ApiMapping, Authorizer, AuthorizersCache, Cors, Deployment, Integration, IntegrationResponse, Model, Route, RouteRequestParameter, RouteResponse, RouteSettings, Stage, VpcLink | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/AuthorizerUri`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat` |
| `apigateway:DeletePortal` | Grants permission to delete a Portal | Write | Portal\* | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DeletePortalProduct` | Grants permission to delete a Portal Product | Write | PortalProduct\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DeletePortalProductSharingPolicy` | Grants permission to delete a Portal Product Sharing Policy | Permissions management, Write | PortalProduct\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DeleteProductPage` | Grants permission to delete a Product Page | Write | ProductPage\* | `apigateway:Resource/ProductPageTitle`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DeleteProductRestEndpointPage` | Grants permission to delete a Product REST Endpoint Page | Write | PortalProduct\*, ProductRestEndpointPage\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}`, `apigateway:Resource/Method`, `apigateway:Resource/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/RestApiId`, `apigateway:Resource/Stage` |
| `apigateway:DeleteRoutingRule` | Grants permission to delete a routing rule | Write | RoutingRule\* | `apigateway:Resource/ConditionBasePaths`, `apigateway:Resource/Priority`, `aws:ResourceTag/${TagKey}` |
| `apigateway:DisablePortal` | Grants permission to disable a Portal | Write | Portal\* | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `apigateway:GET` | Grants permission to read a particular resource | Read | AccessLogSettings, Api, ApiMapping, ApiMappings, Apis, Authorizer, Authorizers, AuthorizersCache, Cors, Deployment, Deployments, ExportedAPI, Integration, IntegrationResponse, IntegrationResponses, Integrations, Model, ModelTemplate, Models, Route, RouteRequestParameter, RouteResponse, RouteResponses, RouteSettings, Routes, Stage, Stages, VpcLink, VpcLinks | `aws:ResourceTag/${TagKey}`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/AuthorizerUri`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `apigateway:Request/StageName`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat` |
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
| `apigateway:PATCH` | Grants permission to update a particular resource | Write | Api, ApiMapping, Authorizer, Deployment, Integration, IntegrationResponse, Model, Route, RouteRequestParameter, RouteResponse, Stage, VpcLink | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/AuthorizerUri`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat` |
| `apigateway:POST` | Grants permission to create a particular resource | Write | ApiMappings, Apis, Authorizers, Deployments, IntegrationResponse, IntegrationResponses, Integrations, Models, RouteResponses, Routes, Stages, VpcLinks | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Request/StageName`, `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat` |
| `apigateway:PUT` | Grants permission to update a particular resource | Write | Api, Apis, IntegrationResponse | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/AuthorizerUri`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apigateway:PreviewPortal` | Grants permission to preview a Portal | Write | Portal\* | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `apigateway:PublishPortal` | Grants permission to publish a Portal | Write | Portal\* | `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:ResourceTag/${TagKey}` |
| `apigateway:PutPortalProductSharingPolicy` | Grants permission to put a Portal Product Sharing Policy | Permissions management, Write | PortalProduct\* | `apigateway:Resource/PortalProductDisplayName`, `aws:ResourceTag/${TagKey}` |
| `apigateway:UpdatePortal` | Grants permission to update a Portal | Write | Portal\* | `apigateway:Request/CognitoUserPoolArn`, `apigateway:Request/PortalDisplayName`, `apigateway:Request/PortalDomainName`, `apigateway:Resource/CognitoUserPoolArn`, `apigateway:Resource/PortalDisplayName`, `apigateway:Resource/PortalDomainName`, `apigateway:Resource/PortalPublishStatus`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apigateway:UpdatePortalProduct` | Grants permission to update a Portal Product | Write | PortalProduct\* | `apigateway:Request/PortalProductDisplayName`, `apigateway:Resource/PortalProductDisplayName`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apigateway:UpdateProductPage` | Grants permission to update a Product Page | Write | ProductPage\* | `apigateway:Request/ProductPageTitle`, `apigateway:Resource/ProductPageTitle`, `aws:ResourceTag/${TagKey}` |
| `apigateway:UpdateProductRestEndpointPage` | Grants permission to update a Product REST Endpoint Page | Write | ProductRestEndpointPage\* | `apigateway:Request/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/Method`, `apigateway:Resource/ProductRestEndpointPageEndpointPrefix`, `apigateway:Resource/RestApiId`, `apigateway:Resource/Stage`, `aws:ResourceTag/${TagKey}` |
| `apigateway:UpdateRoutingRule` | Grants permission to update a routing rule using the PutRoutingRule API | Write | RoutingRule\* | `apigateway:Request/ConditionBasePaths`, `apigateway:Request/Priority`, `apigateway:Resource/ConditionBasePaths`, `apigateway:Resource/Priority`, `aws:ResourceTag/${TagKey}` |

### Resource types

#### Amazon API Gateway Management (`list_apigateway`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html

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
| `PrivateBasePathMapping` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}+${DomainIdentifier}/basepathmappings/${BasePath}` | `aws:ResourceTag/${TagKey}` |
| `PrivateBasePathMappings` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}+${DomainIdentifier}/basepathmappings` | `aws:ResourceTag/${TagKey}` |
| `PrivateDomainName` | `arn:${Partition}:apigateway:${Region}:${Account}:/domainnames/${DomainName}+${DomainIdentifier}` | `apigateway:Request/EndpointType`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RoutingMode`, `aws:ResourceTag/${TagKey}` |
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

#### Amazon API Gateway Management V2 (`list_apigatewayv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `AccessLogSettings` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/stages/${StageName}/accesslogsettings` | `aws:ResourceTag/${TagKey}` |
| `Api` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}` | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `apigateway:Resource/ApiKeyRequired`, `apigateway:Resource/ApiName`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/AuthorizerUri`, `apigateway:Resource/DisableExecuteApiEndpoint`, `apigateway:Resource/EndpointType`, `apigateway:Resource/RouteAuthorizationType`, `aws:ResourceTag/${TagKey}` |
| `ApiMapping` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}/apimappings/${ApiMappingId}` | `aws:ResourceTag/${TagKey}` |
| `ApiMappings` | `arn:${Partition}:apigateway:${Region}::/domainnames/${DomainName}/apimappings` | `aws:ResourceTag/${TagKey}` |
| `Apis` | `arn:${Partition}:apigateway:${Region}::/apis` | `apigateway:Request/ApiKeyRequired`, `apigateway:Request/ApiName`, `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `apigateway:Request/DisableExecuteApiEndpoint`, `apigateway:Request/EndpointType`, `apigateway:Request/RouteAuthorizationType`, `aws:ResourceTag/${TagKey}` |
| `Authorizer` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/authorizers/${AuthorizerId}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/authorizers/${AuthorizerId}` | `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `apigateway:Resource/AuthorizerType`, `apigateway:Resource/AuthorizerUri`, `aws:ResourceTag/${TagKey}` |
| `Authorizers` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/authorizers, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/authorizers` | `apigateway:Request/AuthorizerType`, `apigateway:Request/AuthorizerUri`, `aws:ResourceTag/${TagKey}` |
| `AuthorizersCache` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/stages/${StageName}/cache/authorizers` | `aws:ResourceTag/${TagKey}` |
| `Cors` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/cors` | `aws:ResourceTag/${TagKey}` |
| `Deployment` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/deployments/${DeploymentId}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/deployments/${DeploymentId}` | `aws:ResourceTag/${TagKey}` |
| `Deployments` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/deployments, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/deployments` | `apigateway:Request/StageName`, `aws:ResourceTag/${TagKey}` |
| `ExportedAPI` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/exports/${Specification}` | `aws:ResourceTag/${TagKey}` |
| `Integration` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/integrations/${IntegrationId}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/resources/${ResourceId}/methods/${HttpMethodType}/integration` | `aws:ResourceTag/${TagKey}` |
| `IntegrationResponse` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/integrations/${IntegrationId}/integrationresponses/${IntegrationResponseId}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/resources/${ResourceId}/methods/${HttpMethodType}/integration/responses/${StatusCode}` | `aws:ResourceTag/${TagKey}` |
| `IntegrationResponses` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/integrations/${IntegrationId}/integrationresponses` | `aws:ResourceTag/${TagKey}` |
| `Integrations` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/integrations` | `aws:ResourceTag/${TagKey}` |
| `Model` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/models/${ModelId}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/models/${ModelName}` | `aws:ResourceTag/${TagKey}` |
| `ModelTemplate` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/models/${ModelId}/template` | `aws:ResourceTag/${TagKey}` |
| `Models` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/models, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/models` | `aws:ResourceTag/${TagKey}` |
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
| `Stage` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/stages/${StageName}, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/stages/${StageName}` | `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `apigateway:Resource/AccessLoggingDestination`, `apigateway:Resource/AccessLoggingFormat`, `aws:ResourceTag/${TagKey}` |
| `Stages` | `arn:${Partition}:apigateway:${Region}::/apis/${ApiId}/stages, arn:${Partition}:apigateway:${Region}::/restapis/${RestApiId}/stages` | `apigateway:Request/AccessLoggingDestination`, `apigateway:Request/AccessLoggingFormat`, `aws:ResourceTag/${TagKey}` |
| `VpcLink` | `arn:${Partition}:apigateway:${Region}::/vpclinks/${VpcLinkId}` | `aws:ResourceTag/${TagKey}` |
| `VpcLinks` | `arn:${Partition}:apigateway:${Region}::/vpclinks` | `aws:ResourceTag/${TagKey}` |

### Condition keys

#### Amazon API Gateway Management (`list_apigateway`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html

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

#### Amazon API Gateway Management V2 (`list_apigatewayv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html

| Condition key | Description | Type |
|---|---|---|
| `apigateway:Request/AccessLoggingDestination` | Filters access by access log destination. Available during the CreateStage and UpdateStage operations | String |
| `apigateway:Request/AccessLoggingFormat` | Filters access by access log format. Available during the CreateStage and UpdateStage operations | String |
| `apigateway:Request/ApiKeyRequired` | Filters access by the requirement of API. Available during the CreateRoute and UpdateRoute operations. Also available as a collection during import and reimport | ArrayOfBool |
| `apigateway:Request/ApiName` | Filters access by API name. Available during the CreateApi and UpdateApi operations | String |
| `apigateway:Request/AuthorizerType` | Filters access by type of authorizer in the request, for example REQUEST or JWT. Available during CreateAuthorizer and UpdateAuthorizer. Also available during import and reimport as an ArrayOfString | ArrayOfString |
| `apigateway:Request/AuthorizerUri` | Filters access by URI of a Lambda authorizer function. Available during CreateAuthorizer and UpdateAuthorizer. Also available during import and reimport as an ArrayOfString | ArrayOfString |
| `apigateway:Request/CognitoUserPoolArn` | Filters access by a Portal's CognitoUserPoolArn that is passed in the request | ARN |
| `apigateway:Request/ConditionBasePaths` | Filters access by base paths defined on the condition of a routing rule. Available during the CreateRoutingRule and UpdateRoutingRule operations | ArrayOfString |
| `apigateway:Request/DisableExecuteApiEndpoint` | Filters access by status of the default execute-api endpoint. Available during the CreateApi and UpdateApi operations | Bool |
| `apigateway:Request/EndpointType` | Filters access by endpoint type. Available during the CreateDomainName, UpdateDomainName, CreateApi, and UpdateApi operations | ArrayOfString |
| `apigateway:Request/Method` | Filters access by a ProductRestEndpointPage's HTTP Method that is passed in the request | String |
| `apigateway:Request/MtlsTrustStoreUri` | Filters access by URI of the truststore used for mutual TLS authentication. Available during the CreateDomainName and UpdateDomainName operations | String |
| `apigateway:Request/MtlsTrustStoreVersion` | Filters access by version of the truststore used for mutual TLS authentication. Available during the CreateDomainName and UpdateDomainName operations | String |
| `apigateway:Request/PortalDisplayName` | Filters access by a Portal's Display Name that is passed in the request | String |
| `apigateway:Request/PortalDomainName` | Filters access by a Portal's vanity domain name that is passed in the request | String |
| `apigateway:Request/PortalProductDisplayName` | Filters access by a PortalProduct's Display Name that is passed in the request | String |
| `apigateway:Request/Priority` | Filters access by priority of the routing rule. Available during the CreateRoutingRule and UpdateRoutingRule operations | Numeric |
| `apigateway:Request/ProductPageTitle` | Filters access by a ProductPage's Title that is passed in the request | String |
| `apigateway:Request/ProductRestEndpointPageEndpointPrefix` | Filters access by a ProductRestEndpointPage's EndpointPrefix that is passed in the request | String |
| `apigateway:Request/RestApiId` | Filters access by a ProductRestEndpointPage's Amazon API Gateway API ID that is passed in the request | String |
| `apigateway:Request/RouteAuthorizationType` | Filters access by authorization type, for example NONE, AWS\_IAM, CUSTOM, JWT. Available during the CreateRoute and UpdateRoute operations. Also available as a collection during import | ArrayOfString |
| `apigateway:Request/RoutingMode` | Filters access by routing mode of the domain name. Available during the CreateDomainName and UpdateDomainName operations | String |
| `apigateway:Request/SecurityPolicy` | Filters access by TLS version. Available during the CreateDomain and UpdateDomain operations | ArrayOfString |
| `apigateway:Request/Stage` | Filters access by a ProductRestEndpointPage's Amazon API Gateway Stage Name that is passed in the request | String |
| `apigateway:Request/StageName` | Filters access by stage name of the deployment that you attempt to create. Available during the CreateDeployment operation | String |
| `apigateway:Resource/AccessLoggingDestination` | Filters access by access log destination of the current Stage resource. Available during the UpdateStage and DeleteStage operations | String |
| `apigateway:Resource/AccessLoggingFormat` | Filters access by access log format of the current Stage resource. Available during the UpdateStage and DeleteStage operations | String |
| `apigateway:Resource/ApiKeyRequired` | Filters access by the requirement of API key for the existing Route resource. Available during the UpdateRoute and DeleteRoute operations. Also available as a collection during reimport | ArrayOfBool |
| `apigateway:Resource/ApiName` | Filters access by API name. Available during the UpdateApi and DeleteApi operations | String |
| `apigateway:Resource/AuthorizerType` | Filters access by the current type of authorizer, for example REQUEST or JWT. Available during UpdateAuthorizer and DeleteAuthorizer operations. Also available during import and reimport as an ArrayOfString | ArrayOfString |
| `apigateway:Resource/AuthorizerUri` | Filters access by the URI of the current Lambda authorizer associated with the current API. Available during UpdateAuthorizer and DeleteAuthorizer. Also available as a collection during reimport | ArrayOfString |
| `apigateway:Resource/CognitoUserPoolArn` | Filters access by a Portal's CognitoUserPoolArn associated with the resource | ARN |
| `apigateway:Resource/ConditionBasePaths` | Filters access by base paths defined on the condition of the existing routing rule. Available during the UpdateRoutingRule and DeleteRoutingRule operations | ArrayOfString |
| `apigateway:Resource/DisableExecuteApiEndpoint` | Filters access by status of the default execute-api endpoint. Available during the UpdateApi and DeleteApi operations | Bool |
| `apigateway:Resource/EndpointType` | Filters access by endpoint type. Available during the UpdateDomainName, DeleteDomainName, UpdateApi, and DeleteApi operations | ArrayOfString |
| `apigateway:Resource/Method` | Filters access by a ProductRestEndpointPage's HTTP Method associated with the resource | String |
| `apigateway:Resource/MtlsTrustStoreUri` | Filters access by URI of the truststore used for mutual TLS authentication. Available during the UpdateDomainName and DeleteDomainName operations | String |
| `apigateway:Resource/MtlsTrustStoreVersion` | Filters access by version of the truststore used for mutual TLS authentication. Available during the UpdateDomainName and DeleteDomainName operations | String |
| `apigateway:Resource/PortalDisplayName` | Filters access by a Portal's Display Name associated with the resource | String |
| `apigateway:Resource/PortalDomainName` | Filters access by a Portal's vanity domain name associated with the resource | String |
| `apigateway:Resource/PortalProductDisplayName` | Filters access by a PortalProduct's Display Name associated with the resource | String |
| `apigateway:Resource/PortalPublishStatus` | Filters access by a Portal's published status associated with the resource | String |
| `apigateway:Resource/Priority` | Filters access by priority of the existing routing rule. Available during the UpdateRoutingRule and DeleteRoutingRule operations | Numeric |
| `apigateway:Resource/ProductPageTitle` | Filters access by a ProductPage's Title associated with the resource | String |
| `apigateway:Resource/ProductRestEndpointPageEndpointPrefix` | Filters access by a ProductRestEndpointPage's EndpointPrefix associated with the resource | String |
| `apigateway:Resource/RestApiId` | Filters access by a ProductRestEndpointPage's Amazon API Gateway API ID associated with the resource | String |
| `apigateway:Resource/RouteAuthorizationType` | Filters access by authorization type of the existing Route resource, for example NONE, AWS\_IAM, CUSTOM. Available during the UpdateRoute and DeleteRoute operations. Also available as a collection during reimport | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/apigateway/latest/developerguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/apigateway/latest/developerguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 83-96 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- The documentation lists this prefix in 2 sections (separate pages of the Service Authorization Reference). This page does not merge them: each table has one sub-table per section, headed by the section title and followed by the URL of its page, so an action, resource type or condition key that appears in several sections has one row per section with that section's own description, access level, resource types and condition keys.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Other parts of this prefix: [apigateway-2.md](apigateway-2.md).

## Related

- [README](README.md)
