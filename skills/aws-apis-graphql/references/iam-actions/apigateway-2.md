---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html
---

# Amazon API Gateway Management / Amazon API Gateway Management V2 IAM actions, resources and condition keys (`apigateway`) (part 2/2)

## Signature / Usage

Use `apigateway:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `apigateway` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

## Options / Props

### API operations and the actions they authorize (continued)

| Operation | SDK client | IAM actions |
|---|---|---|
| `UpdatePortal` | not listed | `apigateway:GetPortalProduct`, `apigateway:UpdatePortal` |
| `UpdatePortalProduct` | not listed | `apigateway:UpdatePortalProduct` |
| `UpdateProductPage` | not listed | `apigateway:UpdateProductPage` |
| `UpdateProductRestEndpointPage` | not listed | `apigateway:UpdateProductRestEndpointPage` |
| `UpdateRoute` | not listed | `apigateway:PATCH` |
| `UpdateRouteResponse` | not listed | `apigateway:PATCH` |
| `UpdateStage` | not listed | `apigateway:PATCH` |
| `UpdateVpcLink` | not listed | `apigateway:PATCH` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `apigateway:`.
- The documentation lists this prefix in 2 sections; this page merges them (union of resource types and condition keys per action).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Other parts of this prefix: [apigateway-1.md](apigateway-1.md).

## Related

- [README](README.md)
