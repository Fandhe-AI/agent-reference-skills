---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-gateway-runtime/service/2026-10-01/sagemaker-gateway-runtime-2026-10-01.json
---

# Amazon SageMaker Gateway Runtime operations (sagemaker-gateway-runtime)

## Signature / Usage

Operations of `sagemaker-gateway-runtime` (sdkId `SageMaker Gateway Runtime`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `InvokeGlobalInferenceGateway`, built from the `smithy.api#http` trait; no values or body.

```http
POST /global-inference-gateway/{GatewayId}/invocations HTTP/1.1
```

## Options / Props

### `InvokeGlobalInferenceGateway`

- Buffered (non-streaming) inference. Returns the full OpenAI completion body. Errors carry their origin in the `Message` prefix. Every typed error's text is in the `Message` member (JSON key `Message`), and starts with one of these prefixes: \* `Global Inference Gateway:` -- the gateway rejected or failed the request itself: validation, authorization, throttling, routing (the gateway or model was not found, or no capacity is available), a gateway limit or time limit, or failing to reach the inference gateway (`Global Inference Gateway: could not reach the inference gateway: <reason>`, or `Global Inference Gateway: timed out waiting for the inference gateway`). This includes the 400 for an invalid request and the 413 for a request body that is too large. \* `inference gateway:` -- the inference gateway serving the model returned an error status. The message gives that status code and up to 256 bytes of its error message, for example `inference gateway: 503 <message>`. A BadGatewayException can instead read `inference gateway: response ended unexpectedly`, with no status, when the inference gateway's connection failed while it was sending the response. \* `inference gateway (<component>):` -- the same, when the inference gateway reports which of its components produced the error, for example `inference gateway (model server): 502 <message>`. The component is one of: \* `config` -- the inference gateway's configuration and proxy layer. \* `scheduler` -- the inference gateway's request scheduler. \* `model selector` -- the inference gateway's model selector. \* `model server` -- the model server. Every error status the inference gateway returns is a typed error, chosen by that status: \* 400 and any other 4xx not listed here -- a 400 validation error. \* 401 and 403 -- AccessDeniedException (403). \* 404 -- ResourceNotFoundException. \* 408 -- GatewayTimeoutException (504). \* 429 -- ThrottlingException, with the `Retry-After` header. \* 502, and 500, 503 or any other 5xx not listed here -- BadGatewayException (502). A 500 or 503 from the inference gateway comes after the request was dispatched, so it is not modeled as retryable, and the gateway may already have tried another inference gateway. Standard SDK retry modes may still retry a 5xx status; set max attempts to 1 if a repeated inference is unacceptable. \* 504 -- GatewayTimeoutException.
- HTTP: `POST /global-inference-gateway/{GatewayId}/invocations` (success 200)
- CLI: `aws sagemaker-gateway-runtime invoke-global-inference-gateway`
- boto3: `invoke_global_inference_gateway` (client `sagemaker-gateway-runtime`)
- IAM actions: `sagemaker:InvokeGlobalInferenceGateway`

Request (`InvokeGlobalInferenceGatewayInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GatewayId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the Global Inference Gateway to invoke. IAM policies refer to the gateway by its ARN, `arn:<partition>:sagemaker:<region>:<account>:global-inference-gateway/<id>`. |
| `Accept` | string | header `Accept` | no |  | The MIME type you want for the response. It is passed to the model server. |
| `ContentType` | string | header `Content-Type` | yes | length 1..1024 | The MIME type of the request body. Pass `application/json` (parameters such as `charset=utf-8` are allowed): the body is one OpenAI JSON object. The Global Inference Gateway rejects other content types with a 415 error. |
| `CustomerIdentityToken` | string | header `X-Amzn-SageMaker-Customer-Identity-Token` | no | sensitive | Per-caller customer identity token (a JWT), forwarded unchanged to the inference gateway, which validates it. The gateway does not use it to authorize the request. Include it in the SigV4 signed headers so it cannot be altered in transit. Redacted from logs, metrics and traces. |
| `Body` | blob | payload | yes | length ..10485760; sensitive | The inference request body: one OpenAI JSON object, at most 10 MiB. Its content is passed to the model server unchanged, except that the request is always sent with `"stream": false`: this operation returns one JSON document, so a `"stream": true` in the body is overridden (use InvokeGlobalInferenceGatewayWithResponseStream to stream). A body that is not one JSON object, or that repeats the top-level `model` key with different values, is rejected with a 400 validation error. A body larger than 10 MiB is rejected with PayloadTooLargeException (413). The gateway reads only `model` and `stream`, and does not store the body. |

Response (`InvokeGlobalInferenceGatewayOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Body` | blob | payload | length ..10485760; sensitive | The model server's OpenAI completion JSON, returned unchanged. A response larger than 10 MiB fails with BadGatewayException (502). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`PayloadTooLargeException`](shapes-1.md#payloadtoolargeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `InvokeGlobalInferenceGatewayWithResponseStream`

- Streaming inference. Returns an AWS event stream of PayloadPart events that carry the model server's server-sent event (SSE) bytes, so SDKs decode the stream into events for you. The errors listed for this operation, other than ModelStreamError and InternalStreamFailure, are returned before the response starts (before the 200 status), so they end the request, not the stream. None of them can occur after the 200. ModelStreamError and InternalStreamFailure appear only as events in the stream, after the 200. Once the 200 is sent, the stream carries the response as PayloadPart events. If reading the inference gateway's response fails, the stream carries one InternalStreamFailure event and then ends. ModelStreamError is reserved and is not currently sent. Errors carry their origin in the `Message` prefix. Every typed error's text is in the `Message` member (JSON key `Message`), and starts with one of these prefixes: \* `Global Inference Gateway:` -- the gateway rejected or failed the request itself: validation, authorization, throttling, routing (the gateway or model was not found, or no capacity is available), a gateway limit or time limit, or failing to reach the inference gateway (`Global Inference Gateway: could not reach the inference gateway: <reason>`, or `Global Inference Gateway: timed out waiting for the inference gateway`). This includes the 400 for an invalid request and the 413 for a request body that is too large. \* `inference gateway:` -- the inference gateway serving the model returned an error status. The message gives that status code and up to 256 bytes of its error message, for example `inference gateway: 503 <message>`. \* `inference gateway (<component>):` -- the same, when the inference gateway reports which of its components produced the error, for example `inference gateway (model server): 502 <message>`. The component is one of: \* `config` -- the inference gateway's configuration and proxy layer. \* `scheduler` -- the inference gateway's request scheduler. \* `model selector` -- the inference gateway's model selector. \* `model server` -- the model server. An InternalStreamFailure event's `Message` uses the same prefixes, with the same text the buffered operation uses for the same failure. Its `inference gateway:` message carries no status: `inference gateway: response ended unexpectedly` when the inference gateway's connection failed while it was sending the response. Every error status the inference gateway returns before the 200 is a typed error, chosen by that status as for InvokeGlobalInferenceGateway: \* 400 and any other 4xx not listed here -- a 400 validation error. \* 401 and 403 -- AccessDeniedException (403). \* 404 -- ResourceNotFoundException. \* 408 -- GatewayTimeoutException (504). \* 429 -- ThrottlingException, with the `Retry-After` header. \* 502, and 500, 503 or any other 5xx not listed here -- BadGatewayException (502). A 500 or 503 from the inference gateway comes after the request was dispatched, so it is not modeled as retryable, and the gateway may already have tried another inference gateway. Standard SDK retry modes may still retry a 5xx status; set max attempts to 1 if a repeated inference is unacceptable. \* 504 -- GatewayTimeoutException.
- HTTP: `POST /global-inference-gateway/{GatewayId}/invocations-response-stream` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `invoke_global_inference_gateway_with_response_stream` (client `sagemaker-gateway-runtime`)
- IAM actions: `sagemaker:InvokeGlobalInferenceGatewayWithResponseStream`

Request (`InvokeGlobalInferenceGatewayWithResponseStreamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GatewayId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the Global Inference Gateway to invoke, as for InvokeGlobalInferenceGateway. |
| `Accept` | string | header `Accept` | no |  | The MIME type you want for the response. It is passed to the model server. |
| `ContentType` | string | header `Content-Type` | yes | length 1..1024 | The MIME type of the request body, as for InvokeGlobalInferenceGateway. Pass `application/json`. |
| `CustomerIdentityToken` | string | header `X-Amzn-SageMaker-Customer-Identity-Token` | no | sensitive | The customer identity token (a JWT), as for InvokeGlobalInferenceGateway. It is passed unchanged to the inference gateway, which validates it. |
| `Body` | blob | payload | yes | length ..10485760; sensitive | The inference request body, as for InvokeGlobalInferenceGateway, except that the request is always sent with `"stream": true`: this operation returns an event stream, so a `"stream": false` in the body (or no `stream` key) is overridden. A body larger than 10 MiB is rejected with PayloadTooLargeException (413). |

Response (`InvokeGlobalInferenceGatewayWithResponseStreamOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Body` | [ResponseStream](shapes-1.md#responsestream) | payload |  | The response as an AWS event stream (application/vnd.amazon.eventstream). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`GatewayTimeoutException`](shapes-1.md#gatewaytimeoutexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InternalStreamFailure`](shapes-1.md#internalstreamfailure), [`ModelStreamError`](shapes-1.md#modelstreamerror), [`PayloadTooLargeException`](shapes-1.md#payloadtoolargeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-gateway-runtime/service/2026-10-01/sagemaker-gateway-runtime-2026-10-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `InvokeGlobalInferenceGateway`: `sagemaker:InvokeGlobalInferenceGateway` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeGlobalInferenceGateway.html) | `InvokeGlobalInferenceGatewayWithResponseStream`: `sagemaker:InvokeGlobalInferenceGatewayWithResponseStream` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeGlobalInferenceGatewayWithResponseStream.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker-gateway-runtime/2026-10-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker-gateway-runtime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
