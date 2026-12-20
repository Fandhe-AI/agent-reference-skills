---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-inference-router-runtime/service/2026-01-01/sagemaker-inference-router-runtime-2026-01-01.json
---

# Amazon SageMaker Inference Router Runtime operations (sagemaker-inference-router-runtime)

## Signature / Usage

Operations of `sagemaker-inference-router-runtime` (sdkId `SageMaker Inference Router Runtime`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `InvokeInferenceRouter`

- Sends a real-time inference request to an inference router. In the request, you name the routing target, and the router sends the request to one of the routing target's destinations. The response includes the destination that served the request and the reason that the router chose it.<br>The following limits apply:<br>- The maximum request payload is 6 MB. A request with a larger body fails with HTTP status code 413.<br>- Your model has up to 60 seconds for each attempt, the same limit as `InvokeEndpoint`. If your account has a higher model execution timeout for `InvokeEndpoint`, it doesn't apply through an inference router. For models that take longer, use `InvokeInferenceRouterAsync`.<br>If a destination returns an error that the router can retry, such as a throttling error, before your model produces a response, the router retries the request once on another destination. A request that times out on a destination isn't retried. Because a request can make two attempts, set your client read timeout to at least 170 seconds.<br>The caller needs permission to invoke the inference router and every destination of the routing target. For information about permissions, see [Route requests across Regions with inference routers](https://docs.aws.amazon.com/sagemaker/latest/dg/inference-router.html).
- HTTP: `POST /inference-routers/{InferenceRouterName}/invocations`
- CLI: `aws sagemaker-inference-router-runtime invoke-inference-router`
- boto3: `invoke_inference_router` (client `sagemaker-inference-router-runtime`)
- IAM actions: `sagemaker:InvokeInferenceRouter`

Request (`InvokeInferenceRouterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InferenceRouterName` | string | uri | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the inference router to invoke. |
| `RoutingTargetName` | string | header `X-Amzn-SageMaker-Routing-Target-Name` | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the routing target in the inference router. The routing target lists the destinations that can serve the request. |
| `ContentType` | string | header `Content-Type` | no | length ..1024; pattern `^\p{ASCII}*$` | The MIME type of the input data in the request body. The router passes it to the destination. |
| `Accept` | string | header `Accept` | no | length ..1024; pattern `^\p{ASCII}*$` | The MIME type that you want for the inference response. The router passes it to the destination. |
| `InferenceId` | string | header `X-Amzn-SageMaker-Inference-Id` | no | length 1..64; pattern `^\S[\p{Print}]*$` | An identifier for the inference request. The router passes it to the destination. |
| `PrefixAwareId` | string | header `X-Amzn-SageMaker-Prefix-Aware-Id` | no | length 1..64; pattern `^\S[\p{Print}]*$` | An optional, stable identifier that serves as a routing hint for prefix-aware routing. The router passes it to the destination that serves the request. Within that destination, requests with the same prefix and the same identifier go to the same instance. If requests from different applications might have the same prompt prefix, set a different identifier for each application to differentiate their routing decisions.<br>Applies only to destination endpoints configured with a `RoutingStrategy` of `PREFIX_AWARE`. |
| `CustomAttributes` | string | header `X-Amzn-SageMaker-Custom-Attributes` | no | length ..1024; pattern `^\p{ASCII}*$`; sensitive | Provides additional information about the inference request. The value is an opaque string that the router passes, unchanged, to the model container of the destination that serves the request. The value can contain up to 1,024 visible US-ASCII characters. |
| `Body` | blob | payload | yes | length ..6291456; sensitive | The input data for the inference, in the format that your model expects. The body can't be empty. |

Response (`InvokeInferenceRouterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Body` | blob | payload | length ..6291456; sensitive | The inference that the model returned. |
| `ContentType` | string | header `Content-Type` | length ..1024; pattern `^\p{ASCII}*$` | The MIME type of the inference returned in the response body. |
| `InvokedRoutedResourceArn` | string | header `X-Amzn-SageMaker-Invoked-Routed-Resource-Arn` | length ..1024; pattern `^\p{ASCII}*$` | The Amazon Resource Name (ARN) of the endpoint or inference component that served the request. |
| `RoutingReason` | string | header `X-Amzn-SageMaker-Invoked-Routing-Reason` | length ..1024; pattern `^\p{ASCII}*$` | The reason that the router chose the destination that served the request. Possible values:<br>- `local-preferred` – The destination is a healthy destination in the router's Region.<br>- `capacity-available` – No destination in the router's Region could take the request, and two or more destinations in other Regions could.<br>- `only-healthy` – No destination in the router's Region could take the request, and exactly one destination in another Region could.<br>- `failover` – The router moved the request away from destinations in its Region because they were overloaded or returning errors. You also see this value when the router can't assess destination health, and when no destination is healthy and the router tries one anyway. |
| `InvokedProductionVariant` | string | header `X-Amzn-Invoked-Production-Variant` | length ..1024; pattern `^\p{ASCII}*$` | The production variant of the destination endpoint that served the request. |
| `CustomAttributes` | string | header `X-Amzn-SageMaker-Custom-Attributes` | length ..1024; pattern `^\p{ASCII}*$`; sensitive | Provides additional information in the response about the inference. This is the value that the model container of the destination returned, unchanged. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalDependencyException`](shapes-1.md#internaldependencyexception), [`InternalFailure`](shapes-1.md#internalfailure), [`ModelError`](shapes-1.md#modelerror), [`ModelNotReadyException`](shapes-1.md#modelnotreadyexception), [`RequestTimeoutException`](shapes-1.md#requesttimeoutexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `InvokeInferenceRouter`, lines 122-135 of the model file, verbatim): Invoke an inference router

```json
          {
            "title": "Invoke an inference router",
            "documentation": "The following example sends a JSON request to the my-target routing target of the my-router inference router. The response shows that a destination in the router's Region served the request.",
            "input": {
              "InferenceRouterName": "my-router",
              "RoutingTargetName": "my-target",
              "ContentType": "application/json",
              "Body": "{\"instances\": [[1.0, 2.0, 5.0]]}"
            },
            "output": {
              "ContentType": "application/json",
              "RoutingReason": "local-preferred"
            }
          }
```

### `InvokeInferenceRouterAsync`

- Submits an asynchronous inference request to an inference router. Before you call this operation, upload the input data to Amazon S3 in the router's Amazon Web Services Region. The router returns as soon as it accepts the request, and sends the request to one of the destinations of the routing target. The destination reads the input from Amazon S3, and the inference response is written to the Amazon S3 output path that the routing target specifies.<br>If a destination doesn't start the request within the routing target's `MaxTimeInBacklogSeconds`, the router moves the request to another destination. After your model starts processing the request, the request doesn't move. If no destination can take the request before `RequestTTLSeconds` runs out, or every destination has been tried, the router writes a failure object to the `FailureLocation` and publishes a notification to the routing target's error topic, if one is configured.<br>For information about the permissions that the caller and each destination need, see [Send asynchronous requests through an inference router](https://docs.aws.amazon.com/sagemaker/latest/dg/inference-router-async.html).
- HTTP: `POST /inference-routers/{InferenceRouterName}/async-invocations` (success 202)
- CLI: `aws sagemaker-inference-router-runtime invoke-inference-router-async`
- boto3: `invoke_inference_router_async` (client `sagemaker-inference-router-runtime`)
- IAM actions: `sagemaker:InvokeInferenceRouterAsync`

Request (`InvokeInferenceRouterAsyncInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InferenceRouterName` | string | uri | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the inference router to invoke. |
| `RoutingTargetName` | string | header `X-Amzn-SageMaker-Routing-Target-Name` | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the routing target in the inference router. The routing target must be configured for asynchronous inference. |
| `ContentType` | string | header `X-Amzn-SageMaker-Content-Type` | no | length ..1024; pattern `^\p{ASCII}*$` | The MIME type of the input data in Amazon S3. The router passes it to the destination. |
| `Accept` | string | header `X-Amzn-SageMaker-Accept` | no | length ..1024; pattern `^\p{ASCII}*$` | The MIME type that you want for the inference response. The router passes it to the destination. |
| `CustomAttributes` | string | header `X-Amzn-SageMaker-Custom-Attributes` | no | length ..1024; pattern `^\p{ASCII}*$`; sensitive | Provides additional information about the inference request. The value is an opaque string that the router passes, unchanged, to the model container of the destination that serves the request. The value can contain up to 1,024 visible US-ASCII characters. |
| `InferenceId` | string | header `X-Amzn-SageMaker-Inference-Id` | no | length 1..64; pattern `^\S[\p{Print}]*$` | An identifier for the inference request. If you don't provide one, SageMaker AI generates one and returns it in the response. |
| `InputLocation` | string | header `X-Amzn-SageMaker-InputLocation` | yes | length 1..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI of the object that contains the input data for the inference. The bucket must be in the inference router's Amazon Web Services Region and owned by the router's account. The destination endpoint's execution role reads the object, and the destination's asynchronous inference limits apply to it. |
| `S3OutputPathExtension` | string | header `X-Amzn-SageMaker-S3OutputPathExtension` | no | length 1..512; pattern `^(?!s3:\|https:)[a-zA-Z0-9!_.*'()/-]+$` | The path extension that is appended to the routing target's Amazon S3 output path where the inference response is stored. |
| `Filename` | string | header `X-Amzn-SageMaker-Filename` | no | length 1..64; pattern `^(?!.*\..*\.)[a-zA-Z0-9][a-zA-Z0-9-_\.]*$` | The file name of the inference response stored in Amazon S3. If you don't provide one, SageMaker AI generates one. |
| `RequestTTLSeconds` | integer | header `X-Amzn-SageMaker-RequestTTLSeconds` | no | range 60..21600 | The time to live of the request, in seconds, measured from when the router accepts it. If no destination starts the request in this time, the request fails. The default is 21,600 seconds (6 hours). |
| `InvocationTimeoutSeconds` | integer | header `X-Amzn-SageMaker-InvocationTimeoutSeconds` | no | range 1..3600 | The maximum time, in seconds, that a destination can spend processing the request before the request is marked as expired. The default is 900 seconds (15 minutes). |

Response (`InvokeInferenceRouterAsyncOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InferenceId` | string | body | length ..1024; pattern `^\p{ASCII}*$` | The identifier for the inference request. This is the `InferenceId` that you provided, or the one that SageMaker AI generated. |
| `OutputLocation` | string | header `X-Amzn-SageMaker-OutputLocation` | length ..1024; pattern `^\p{ASCII}*$` | The Amazon S3 URI where the inference response is written. The location doesn't change if the router moves the request to another destination. |
| `FailureLocation` | string | header `X-Amzn-SageMaker-FailureLocation` | length ..1024; pattern `^\p{ASCII}*$` | The Amazon S3 URI where the failure details are written if the inference fails. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalFailure`](shapes-1.md#internalfailure), [`RequestTimeoutException`](shapes-1.md#requesttimeoutexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-inference-router-runtime/service/2026-01-01/sagemaker-inference-router-runtime-2026-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `InvokeInferenceRouter`: `sagemaker:InvokeInferenceRouter` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeInferenceRouter.html) | `InvokeInferenceRouterAsync`: `sagemaker:InvokeInferenceRouterAsync` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeInferenceRouterAsync.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker-inference-router-runtime/2026-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker-inference-router-runtime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
