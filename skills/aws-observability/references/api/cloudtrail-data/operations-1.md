---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail-data/service/2021-08-11/cloudtrail-data-2021-08-11.json
---

# AWS CloudTrail Data Service operations (cloudtrail-data)

## Signature / Usage

Operations of `cloudtrail-data` (sdkId `CloudTrail Data`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `PutAuditEvents`, built from the `smithy.api#http` trait; no values or body.

```http
POST /PutAuditEvents HTTP/1.1
```

## Options / Props

### `PutAuditEvents`

- Ingests your application events into CloudTrail Lake. A required parameter, `auditEvents`, accepts the JSON records (also called payload) of events that you want CloudTrail to ingest. You can add up to 100 of these events (or up to 1 MB) per `PutAuditEvents` request.
- HTTP: `POST /PutAuditEvents`
- CLI: `aws cloudtrail-data put-audit-events`
- boto3: `put_audit_events` (client `cloudtrail-data`)
- IAM actions: `cloudtrail-data:PutAuditEvents`

Request (`PutAuditEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `auditEvents` | list<[AuditEvent](shapes-1.md#auditevent)> | body | yes | length 1..100 | The JSON payload of events that you want to ingest. You can also point to the JSON event payload in a file. |
| `channelArn` | string | query `channelArn` | yes | pattern `^arn:.*$` | The ARN or ID (the ARN suffix) of a channel. |
| `externalId` | string | query `externalId` | no | length 2..1224; pattern `^[\w+=,.@:\/-]*$` | A unique identifier that is conditionally required when the channel's resource policy includes an external ID. This value can be any string, such as a passphrase or account number. |

Response (`PutAuditEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successful` | list<[AuditEventResultEntry](shapes-1.md#auditeventresultentry)> | body | length 0..100 | Lists events in the provided event payload that were successfully ingested into CloudTrail. |
| `failed` | list<[ResultErrorEntry](shapes-1.md#resulterrorentry)> | body | length 0..100 | Lists events in the provided event payload that could not be ingested into CloudTrail, and includes the error code and error message returned for events that could not be ingested. |

Errors: [`ChannelInsufficientPermission`](shapes-1.md#channelinsufficientpermission), [`ChannelNotFound`](shapes-1.md#channelnotfound), [`ChannelUnsupportedSchema`](shapes-1.md#channelunsupportedschema), [`DuplicatedAuditEventId`](shapes-1.md#duplicatedauditeventid), [`InvalidChannelARN`](shapes-1.md#invalidchannelarn), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail-data/service/2021-08-11/cloudtrail-data-2021-08-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail-data.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudtrail-data/2021-08-11/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudtrail-data/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
