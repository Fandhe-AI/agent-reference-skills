---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json
---

# AmazonApiGatewayV2 operations (apigatewayv2) (part 3/3)

## Signature / Usage

Operations of `apigatewayv2` (sdkId `ApiGatewayV2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateVpcLink`, built from the `smithy.api#http` trait; no values or body.

```http
PATCH /v2/vpclinks/{VpcLinkId} HTTP/1.1
```

## Options / Props

### `UpdateVpcLink`

- Updates a VPC link.
- HTTP: `PATCH /v2/vpclinks/{VpcLinkId}` (success 200)
- CLI: `aws apigatewayv2 update-vpc-link`
- boto3: `update_vpc_link` (client `apigatewayv2`)
- IAM actions: `apigateway:PATCH`

Request (`UpdateVpcLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | no |  | The name of the VPC link. |
| `VpcLinkId` | string | uri | yes |  | The ID of the VPC link. |

Response (`UpdateVpcLinkResponse`):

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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/apigatewayv2/2018-11-29/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/apigatewayv2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
