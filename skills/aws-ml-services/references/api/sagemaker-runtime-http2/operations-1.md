---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-runtime-http2/service/2025-10-01/sagemaker-runtime-http2-2025-10-01.json
---

# Amazon SageMaker Runtime HTTP2 operations (sagemaker-runtime-http2)

## Signature / Usage

Operations of `sagemaker-runtime-http2` (sdkId `SageMaker Runtime HTTP2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `InvokeEndpointWithBidirectionalStream`, built from the `smithy.api#http` trait; no values or body. HTTP version omitted: this operation streams events in both directions, which requires HTTP/2.

```http
POST /endpoints/{EndpointName}/invocations-bidirectional-stream
```

## Options / Props

### `InvokeEndpointWithBidirectionalStream`

- Invokes a model endpoint with bidirectional streaming capabilities. This operation establishes a persistent connection that allows you to send multiple requests and receive streaming responses from the model in real-time.<br>Bidirectional streaming is useful for interactive applications such as chatbots, real-time translation, or any scenario where you need to maintain a conversation-like interaction with the model. The connection remains open, allowing you to send additional input and receive responses without establishing a new connection for each request.<br>For an overview of Amazon SageMaker AI, see [How It Works](https://docs.aws.amazon.com/sagemaker/latest/dg/how-it-works.html).<br>Amazon SageMaker AI strips all POST headers except those supported by the API. Amazon SageMaker AI might add additional headers. You should not rely on the behavior of headers outside those enumerated in the request syntax.<br>Calls to `InvokeEndpointWithBidirectionalStream` are authenticated by using Amazon Web Services Signature Version 4. For information, see [Authenticating Requests (Amazon Web Services Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sig-v4-authenticating-requests.html) in the Amazon S3 API Reference.<br>The bidirectional stream maintains the connection until either the client closes it or the model indicates completion. Each request and response in the stream is sent as an event with optional headers for data type and completion state.<br>Note:<br>Endpoints are scoped to an individual account, and are not public. The URL does not contain the account ID, but Amazon SageMaker AI determines the account ID from the authentication token that is supplied by the caller.
- HTTP: `POST /endpoints/{EndpointName}/invocations-bidirectional-stream`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: not listed (no boto3 client for this service in botocore 1.44.15)
- IAM actions: not listed in the Service Authorization Reference

Request (`InvokeEndpointWithBidirectionalStreamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EndpointName` | string | uri | yes | length ..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*` | The name of the endpoint to invoke. |
| `Body` | [RequestStreamEvent](shapes-1.md#requeststreamevent) | payload | yes |  | The request payload stream. |
| `TargetVariant` | string | header `X-Amzn-SageMaker-Target-Variant` | no | length ..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*` | Target variant for the request. |
| `ModelInvocationPath` | string | header `X-Amzn-SageMaker-Model-Invocation-Path` | no | length ..100; pattern `^[A-Za-z0-9\-._]+(?:/[A-Za-z0-9\-._]+)*$` | Model invocation path. |
| `ModelQueryString` | string | header `X-Amzn-SageMaker-Model-Query-String` | no | length ..2048; pattern `^[a-zA-Z0-9][A-Za-z0-9_-]*=(?:[A-Za-z0-9._~\-]\|%[0-9A-Fa-f]{2})+(?:&[a-zA-Z0-9][A-Za-z0-9_-]*=(?:[A-Za-z0-9._~\-]\|%[0-9A-Fa-f]{2})+)*$` | Model query string. |

Response (`InvokeEndpointWithBidirectionalStreamOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Body` | [ResponseStreamEvent](shapes-1.md#responsestreamevent) | payload |  | The response payload stream. |
| `InvokedProductionVariant` | string | header `X-Amzn-Invoked-Production-Variant` | length ..1024; pattern `\p{ASCII}*` | The invoked production variant. |

Errors: [`InputValidationError`](shapes-1.md#inputvalidationerror), [`InternalServerError`](shapes-1.md#internalservererror), [`InternalStreamFailure`](shapes-1.md#internalstreamfailure), [`ModelError`](shapes-1.md#modelerror), [`ModelStreamError`](shapes-1.md#modelstreamerror), [`ServiceUnavailableError`](shapes-1.md#serviceunavailableerror)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-runtime-http2/service/2025-10-01/sagemaker-runtime-http2-2025-10-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/tree/1.44.15/botocore/data (no client directory for this service) (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: not compared for this service. The Service Authorization Reference JSON (used only for a local cross-check; it states no license) is matched to operations by boto3 client name, and this service has none.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ (no namespace for this service) (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
