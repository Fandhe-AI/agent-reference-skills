---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html
---

# Amazon API Gateway Management / Amazon API Gateway Management V2 IAM actions, resources and condition keys (`apigateway`) (part 2/2)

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

### Condition keys (continued)

#### Amazon API Gateway Management V2 (`list_apigatewayv2`) (continued)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html

| Condition key | Description | Type |
|---|---|---|
| `apigateway:Resource/RoutingMode` | Filters access by routing mode of the existing domain name. Available during the UpdateDomainName and DeleteDomainName operations | String |
| `apigateway:Resource/SecurityPolicy` | Filters access by TLS version. Available during the UpdateDomainName and DeleteDomainName operations | ArrayOfString |
| `apigateway:Resource/Stage` | Filters access by a ProductRestEndpointPage's Amazon API Gateway Stage Name associated with the resource | String |
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

#### Amazon API Gateway Management (`list_apigateway`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html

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

#### Amazon API Gateway Management V2 (`list_apigatewayv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html

| Operation | SDK client | IAM actions |
|---|---|---|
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
| `UpdatePortal` | not listed | `apigateway:GetPortalProduct`, `apigateway:UpdatePortal` |
| `UpdatePortalProduct` | not listed | `apigateway:UpdatePortalProduct` |
| `UpdateProductPage` | not listed | `apigateway:UpdateProductPage` |
| `UpdateProductRestEndpointPage` | not listed | `apigateway:UpdateProductRestEndpointPage` |
| `UpdateRoute` | not listed | `apigateway:PATCH` |
| `UpdateRouteResponse` | not listed | `apigateway:PATCH` |
| `UpdateStage` | not listed | `apigateway:PATCH` |
| `UpdateVpcLink` | not listed | `apigateway:PATCH` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/apigateway/latest/developerguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/apigateway/latest/developerguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 83-96 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- The documentation lists this prefix in 2 sections (separate pages of the Service Authorization Reference). This page does not merge them: each table has one sub-table per section, headed by the section title and followed by the URL of its page, so an action, resource type or condition key that appears in several sections has one row per section with that section's own description, access level, resource types and condition keys.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Other parts of this prefix: [apigateway-1.md](apigateway-1.md).

## Related

- [README](README.md)
