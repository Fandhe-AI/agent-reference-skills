---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json
---

# Amazon CloudFront operations (cloudfront) (part 4/4)

## Signature / Usage

Operations of `cloudfront` (sdkId `CloudFront`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteStreamingDistribution`

- Delete a streaming distribution. To delete an RTMP distribution using the CloudFront API, perform the following steps.<br>To delete an RTMP distribution using the CloudFront API:<br>- Disable the RTMP distribution.<br>- Submit a `GET Streaming Distribution Config` request to get the current configuration and the `Etag` header for the distribution.<br>- Update the XML document that was returned in the response to your `GET Streaming Distribution Config` request to change the value of `Enabled` to `false`.<br>- Submit a `PUT Streaming Distribution Config` request to update the configuration for your distribution. In the request body, include the XML document that you updated in Step 3. Then set the value of the HTTP `If-Match` header to the value of the `ETag` header that CloudFront returned when you submitted the `GET Streaming Distribution Config` request in Step 2.<br>- Review the response to the `PUT Streaming Distribution Config` request to confirm that the distribution was successfully disabled.<br>- Submit a `GET Streaming Distribution Config` request to confirm that your changes have propagated. When propagation is complete, the value of `Status` is `Deployed`.<br>- Submit a `DELETE Streaming Distribution` request. Set the value of the HTTP `If-Match` header to the value of the `ETag` header that CloudFront returned when you submitted the `GET Streaming Distribution Config` request in Step 2.<br>- Review the response to your `DELETE Streaming Distribution` request to confirm that the distribution was successfully deleted.<br>For information about deleting a distribution using the CloudFront console, see [Deleting a Distribution](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowToDeleteDistribution.html) in the Amazon CloudFront Developer Guide.
- HTTP: `DELETE /2020-05-31/streaming-distribution/{Id}` (success 204)
- CLI: `aws cloudfront delete-streaming-distribution`
- boto3: `delete_streaming_distribution` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteStreamingDistribution`

Request (`DeleteStreamingDistributionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The distribution ID. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when you disabled the streaming distribution. For example: `E2QWRUHAPOMQZL`. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchStreamingDistribution`](shapes-2.md#nosuchstreamingdistribution), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`StreamingDistributionNotDisabled`](shapes-3.md#streamingdistributionnotdisabled)

### `DeleteTrustStore`

- Deletes a trust store.
- HTTP: `DELETE /2020-05-31/trust-store/{Id}` (success 204)
- CLI: `aws cloudfront delete-trust-store`
- boto3: `delete_trust_store` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteTrustStore`

Request (`DeleteTrustStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..64 | The trust store's ID. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the trust store you are deleting. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CannotDeleteEntityWhileInUse`](shapes-1.md#cannotdeleteentitywhileinuse), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `DeleteVpcOrigin`

- Delete an Amazon CloudFront VPC origin.
- HTTP: `DELETE /2020-05-31/vpc-origin/{Id}` (success 202)
- CLI: `aws cloudfront delete-vpc-origin`
- boto3: `delete_vpc_origin` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteVpcOrigin`

Request (`DeleteVpcOriginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The VPC origin ID. |
| `IfMatch` | string | header `If-Match` | yes |  | The version identifier of the VPC origin to delete. This is the `ETag` value returned in the response to GetVpcOrigin. |

Response (`DeleteVpcOriginResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcOrigin` | [VpcOrigin](shapes-3.md#vpcorigin) | payload |  | The VPC origin. |
| `ETag` | string | header `ETag` |  | The VPC origin ETag. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CannotDeleteEntityWhileInUse`](shapes-1.md#cannotdeleteentitywhileinuse), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalDelete`](shapes-1.md#illegaldelete), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `DeleteVpcOrigin`, lines 9275-9306 of the model file, verbatim): To delete a VPC origin

```json
          {
            "title": "To delete a VPC origin",
            "documentation": "The following command deletes a VPC origin:",
            "input": {
              "Id": "vo_BQwjxxQxjCaBcQLzJUFkDM",
              "IfMatch": "E1F83G8C2ARO7P"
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
                "LastModifiedTime": "2024-10-15T17:57:08.965Z",
                "Id": "vo_BQwjxxQxjCaBcQLzJUFkDM",
                "Arn": "arn:aws:cloudfront::123456789012:vpcorigin/vo_BQwjxxQxjCaBcQLzJUFkDM"
              },
              "ETag": "E1PA6795UKMFR9"
            }
          }
```

### `DescribeConnectionFunction`

- Describes a connection function.
- HTTP: `GET /2020-05-31/connection-function/{Identifier}/describe` (success 200)
- CLI: `aws cloudfront describe-connection-function`
- boto3: `describe_connection_function` (client `cloudfront`)
- IAM actions: `cloudfront:DescribeConnectionFunction`

Request (`DescribeConnectionFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes |  | The connection function's identifier. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | query `Stage` | no |  | The connection function's stage. |

Response (`DescribeConnectionFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionFunctionSummary` | [ConnectionFunctionSummary](shapes-2.md#connectionfunctionsummary) | payload |  | The connection function's summary. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the connection function. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `DescribeFunction`

- Gets configuration information and metadata about a CloudFront function, but not the function's code. To get a function's code, use `GetFunction`.<br>To get configuration information and metadata about a function, you must provide the function's name and stage. To get these values, you can use `ListFunctions`.
- HTTP: `GET /2020-05-31/function/{Name}/describe` (success 200)
- CLI: `aws cloudfront describe-function`
- boto3: `describe_function` (client `cloudfront`)
- IAM actions: `cloudfront:DescribeFunction`

Request (`DescribeFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the function that you are getting information about. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | query `Stage` | no |  | The function's stage, either `DEVELOPMENT` or `LIVE`. |

Response (`DescribeFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionSummary` | [FunctionSummary](shapes-2.md#functionsummary) | payload |  | Contains configuration information and metadata about a CloudFront function. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the CloudFront function. |

Errors: [`NoSuchFunctionExists`](shapes-2.md#nosuchfunctionexists), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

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

Example from the model (`smithy.api#examples` of `UpdateVpcOrigin`, lines 26743-26788 of the model file, verbatim): To update a VPC origin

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

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/cloudfront/2020-05-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
