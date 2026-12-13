---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewaymanagementapi/service/2018-11-29/apigatewaymanagementapi-2018-11-29.json
---

# AmazonApiGatewayManagementApi operations (apigatewaymanagementapi)

## Signature / Usage

Operations of `apigatewaymanagementapi` (sdkId `ApiGatewayManagementApi`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteConnection`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /@connections/{ConnectionId} HTTP/1.1
```

## Options / Props

### `DeleteConnection`

- Delete the connection with the provided id.
- HTTP: `DELETE /@connections/{ConnectionId}` (success 204)
- CLI: `aws apigatewaymanagementapi delete-connection`
- boto3: `delete_connection` (client `apigatewaymanagementapi`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectionId` | string | uri | yes |  |  |

Response: none

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`GoneException`](shapes-1.md#goneexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `GetConnection`

- Get information about the connection with the provided id.
- HTTP: `GET /@connections/{ConnectionId}` (success 200)
- CLI: `aws apigatewaymanagementapi get-connection`
- boto3: `get_connection` (client `apigatewaymanagementapi`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectionId` | string | uri | yes |  |  |

Response (`GetConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectedAt` | timestamp | body |  | The time in ISO 8601 format for when the connection was established. |
| `Identity` | [Identity](shapes-1.md#identity) | body |  |  |
| `LastActiveAt` | timestamp | body |  | The time in ISO 8601 format for when the connection was last active. |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`GoneException`](shapes-1.md#goneexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `PostToConnection`

- Sends the provided data to the specified connection.
- HTTP: `POST /@connections/{ConnectionId}` (success 200)
- CLI: `aws apigatewaymanagementapi post-to-connection`
- boto3: `post_to_connection` (client `apigatewaymanagementapi`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PostToConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Data` | blob | payload | yes | length 0..131072 | The data to be sent to the client specified by its connection id. |
| `ConnectionId` | string | uri | yes |  | The identifier of the connection that a specific client is using. |

Response: none

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`GoneException`](shapes-1.md#goneexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PayloadTooLargeException`](shapes-1.md#payloadtoolargeexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewaymanagementapi/service/2018-11-29/apigatewaymanagementapi-2018-11-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/apigatewaymanagementapi/2018-11-29/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/apigatewaymanagementapi/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
