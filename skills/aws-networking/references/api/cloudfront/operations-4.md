---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json
---

# Amazon CloudFront operations (cloudfront) (part 4/4)

## Signature / Usage

Operations of `cloudfront` (sdkId `CloudFront`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `UpdateVpcOrigin`

- Update an Amazon CloudFront VPC origin in your account.
- HTTP: `PUT /2020-05-31/vpc-origin/{Id}` (success 202)
- CLI: `aws cloudfront update-vpc-origin`
- boto3: `update_vpc_origin` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateVpcOrigin`

Request (`UpdateVpcOriginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VpcOriginEndpointConfig` | [VpcOriginEndpointConfig](shapes-3.md#vpcoriginendpointconfig) | payload | yes |  | The VPC origin endpoint configuration. |
| `Id` | string | uri | yes |  | The VPC origin ID. |
| `IfMatch` | string | header `If-Match` | yes |  | The VPC origin to update, if a match occurs. |

Response (`UpdateVpcOriginResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcOrigin` | [VpcOrigin](shapes-3.md#vpcorigin) | payload |  | The VPC origin. |
| `ETag` | string | header `ETag` |  | The VPC origin ETag. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CannotUpdateEntityWhileInUse`](shapes-1.md#cannotupdateentitywhileinuse), [`EntityAlreadyExists`](shapes-1.md#entityalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `UpdateVpcOrigin`, lines 26520-26565 of the model file, verbatim): To update a VPC origin

```json
          {
            "title": "To update a VPC origin",
            "documentation": "The following command updates a VPC origin:",
            "input": {
              "VpcOriginEndpointConfig": {
                "Name": "my-vpcorigin-name",
                "Arn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-alb-us-west-2/e6aa5c7d26415c6d",
                "HTTPPort": 80,
                "HTTPSPort": 443,
                "OriginProtocolPolicy": "match-viewer",
                "OriginSslProtocols": {
                  "Quantity": 2,
                  "Items": [
                    "TLSv1.1",
                    "TLSv1.2"
                  ]
                }
              },
              "Id": "vo_BQwjxxQxjCaBcQLzJUFkDM",
              "IfMatch": "ETVPDKIKX0DER"
            },
            "output": {
              "VpcOrigin": {
                "Status": "Deploying",
                "VpcOriginEndpointConfig": {
                  "Name": "my-vpcorigin-name",
                  "OriginSslProtocols": {
                    "Items": [
                      "TLSv1.1",
                      "TLSv1.2"
                    ],
                    "Quantity": 2
                  },
                  "OriginProtocolPolicy": "match-viewer",
                  "HTTPPort": 80,
                  "HTTPSPort": 443,
                  "Arn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-alb-us-west-2/e6aa5c7d26415c6d"
                },
                "CreatedTime": "2024-10-15T17:19:42.318Z",
                "LastModifiedTime": "2024-10-15T17:47:08.133Z",
                "Id": "vo_BQwjxxQxjCaBcQLzJUFkDM",
                "Arn": "arn:aws:cloudfront::123456789012:vpcorigin/vo_BQwjxxQxjCaBcQLzJUFkDM"
              },
              "ETag": "E3UN6WX5RRO2AG"
            }
          }
```

### `VerifyDnsConfiguration`

- Verify the DNS configuration for your domain names. This API operation checks whether your domain name points to the correct routing endpoint of the connection group, such as d111111abcdef8.cloudfront.net. You can use this API operation to troubleshoot and resolve DNS configuration issues.
- HTTP: `POST /2020-05-31/verify-dns-configuration` (success 200)
- CLI: `aws cloudfront verify-dns-configuration`
- boto3: `verify_dns_configuration` (client `cloudfront`)
- IAM actions: `cloudfront:VerifyDnsConfiguration`

Request (`VerifyDnsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Domain` | string | body | no |  | The domain name that you're verifying. |
| `Identifier` | string | body | yes |  | The identifier of the distribution tenant. You can specify the ARN, ID, or name of the distribution tenant. |

Response (`VerifyDnsConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DnsConfigurationList` | list<[DnsConfiguration](shapes-1.md#dnsconfiguration)> | body |  | The list of domain names, their statuses, and a description of each status. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudfront/2020-05-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
