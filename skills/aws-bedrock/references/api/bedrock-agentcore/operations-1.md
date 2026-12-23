---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json
---

# Amazon Bedrock AgentCore operations (bedrock-agentcore) (part 1/2)

## Signature / Usage

Operations of `bedrock-agentcore` (sdkId `Bedrock AgentCore`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AuthorizePaymentIntent`, built from the `smithy.api#http` trait; no values or body.

```http
POST /payments/authorizePaymentIntent HTTP/1.1
```

## Options / Props

### `AuthorizePaymentIntent`

- Authorizes a payment intent with its payment connector. For the `FUTURE` capture strategy, the funds are held and the payment intent moves to `AUTHORIZED`. For the `INSTANT` capture strategy, the funds are captured and the payment intent moves to `CAPTURED`.<br>For Stripe, this operation verifies the authorization that the buyer confirmed in the browser. For PayPal and Amazon Pay, this operation creates the authorization with the payment provider.
- HTTP: `POST /payments/authorizePaymentIntent` (success 200)
- CLI: `aws bedrock-agentcore authorize-payment-intent`
- boto3: `authorize_payment_intent` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:AuthorizePaymentIntent`
- Idempotent

Request (`AuthorizePaymentIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment intent. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment intent. |
| `paymentIntentId` | string | body | yes | length 30..30; pattern `^payment-intent-[0-9a-zA-Z-]{15}$` | The ID of the payment intent to authorize. The payment intent must be in the `INITIATED` status. |
| `partnerCallbackResult` | string | body | no | length 1..4096; sensitive | The result that the payment provider returns after the buyer completes the provider's checkout. The content depends on the payment provider:<br>- Amazon Pay - Required. The Amazon Pay checkout session ID.<br>- PayPal - Not required.<br>- Stripe - Not required. The buyer confirms the payment in the browser. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`AuthorizePaymentIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentIntent` | [PaymentIntent](shapes-2.md#paymentintent) | body |  | The updated payment intent. Its status is `AUTHORIZED` for the `FUTURE` capture strategy and `CAPTURED` for the `INSTANT` capture strategy. Its `partnerAuthorizationReference` contains the payment provider's authorization reference.<br>For the `INSTANT` capture strategy, if the payment provider accepted the capture but hasn't settled it (capture status `CAPTURE_PENDING`), the payment intent stays `INITIATED`. Call `AuthorizePaymentIntent` again to refresh it. |
| `capture` | [Capture](shapes-2.md#capture) | body |  | The capture created at authorization, for the `INSTANT` capture strategy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `BatchCreateMemoryRecords`

- Creates multiple memory records in a single batch operation for the specified memory with custom content.
- HTTP: `POST /memories/{memoryId}/memoryRecords/batchCreate` (success 201)
- CLI: `aws bedrock-agentcore batch-create-memory-records`
- boto3: `batch_create_memory_records` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:BatchCreateMemoryRecords`, `bedrock-agentcore:UpdateMemoryRecordExpirySpecification`
- Idempotent

Request (`BatchCreateMemoryRecordsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique ID of the memory resource where records will be created. |
| `records` | list<[MemoryRecordCreateInput](shapes-2.md#memoryrecordcreateinput)> | body | yes | length ..100 | A list of memory record creation inputs to be processed in the batch operation. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier to ensure idempotent processing of the batch request. |
| `recordExpirySpecification` | [RecordExpirySpecification](shapes-3.md#recordexpiryspecification) | body | no |  | The record expiry (long-term memory time-to-live) applied to every record created by this request. Set `recordExpiryDurationDays` to the number of days after which the records expire. Only the expiry provided here is applied; the records' strategy association has no effect on their expiry. If you do not provide this value, the records do not expire. The `REMOVE` action does not apply when creating records. |

Response (`BatchCreateMemoryRecordsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successfulRecords` | list<[MemoryRecordOutput](shapes-2.md#memoryrecordoutput)> | body |  | A list of memory records that were successfully created during the batch operation. |
| `failedRecords` | list<[MemoryRecordOutput](shapes-2.md#memoryrecordoutput)> | body |  | A list of memory records that failed to be created, including error details for each failure. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `BatchDeleteMemoryRecords`

- Deletes multiple memory records in a single batch operation from the specified memory.
- HTTP: `POST /memories/{memoryId}/memoryRecords/batchDelete`
- CLI: `aws bedrock-agentcore batch-delete-memory-records`
- boto3: `batch_delete_memory_records` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:BatchDeleteMemoryRecords`

Request (`BatchDeleteMemoryRecordsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique ID of the memory resource where records will be deleted. |
| `records` | list<[MemoryRecordDeleteInput](shapes-2.md#memoryrecorddeleteinput)> | body | yes | length ..100 | A list of memory record deletion inputs to be processed in the batch operation. |

Response (`BatchDeleteMemoryRecordsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successfulRecords` | list<[MemoryRecordOutput](shapes-2.md#memoryrecordoutput)> | body |  | A list of memory records that were successfully deleted during the batch operation. |
| `failedRecords` | list<[MemoryRecordOutput](shapes-2.md#memoryrecordoutput)> | body |  | A list of memory records that failed to be deleted, including error details for each failure. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `BatchUpdateMemoryRecords`

- Updates multiple memory records with custom content in a single batch operation within the specified memory.
- HTTP: `POST /memories/{memoryId}/memoryRecords/batchUpdate`
- CLI: `aws bedrock-agentcore batch-update-memory-records`
- boto3: `batch_update_memory_records` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:BatchUpdateMemoryRecords`, `bedrock-agentcore:UpdateMemoryRecordExpirySpecification`

Request (`BatchUpdateMemoryRecordsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique ID of the memory resource where records will be updated. |
| `records` | list<[MemoryRecordUpdateInput](shapes-2.md#memoryrecordupdateinput)> | body | yes | length ..100 | A list of memory record update inputs to be processed in the batch operation. |
| `recordExpirySpecification` | [RecordExpirySpecification](shapes-3.md#recordexpiryspecification) | body | no |  | The record expiry (long-term memory time-to-live) applied to every record updated by this request. Set `recordExpiryDurationDays` to configure or overwrite the number of days after which the records expire, or set `action` to `REMOVE` to clear a previously configured expiry so that the records no longer expire.<br>When you do not provide this value, the service determines each record's expiry from its current state:<br>- If the record already has an expiry configured, the service resets and reapplies the expiry based on the last applied `recordExpiryDurationDays`.<br>- If the record does not have an expiry configured, no expiry is applied and the record remains non-expiring. This is the outcome regardless of whether the record's strategy configures an expiry.<br>Providing an explicit `recordExpiryDurationDays` always takes precedence: it overwrites an existing expiry, or sets one on a record that previously had none. |

Response (`BatchUpdateMemoryRecordsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successfulRecords` | list<[MemoryRecordOutput](shapes-2.md#memoryrecordoutput)> | body |  | A list of memory records that were successfully updated during the batch operation. |
| `failedRecords` | list<[MemoryRecordOutput](shapes-2.md#memoryrecordoutput)> | body |  | A list of memory records that failed to be updated, including error details for each failure. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `CancelPaymentIntent`

- Cancels a payment intent that hasn't been captured. You can cancel a payment intent in the `CREATED`, `INITIATED`, or `AUTHORIZED` status. A payment intent that the payment provider has authorized has its authorization released (voided). The payment intent moves to `CANCELLED`.<br>Supported for Stripe, PayPal, and Amazon Pay payment connectors. For the `SETUP` capture strategy, cancellation is supported for Stripe only.
- HTTP: `POST /payments/cancelPaymentIntent` (success 200)
- CLI: `aws bedrock-agentcore cancel-payment-intent`
- boto3: `cancel_payment_intent` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:CancelPaymentIntent`
- Idempotent

Request (`CancelPaymentIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment intent. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment intent. |
| `paymentIntentId` | string | body | yes | length 30..30; pattern `^payment-intent-[0-9a-zA-Z-]{15}$` | The ID of the payment intent to cancel. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CancelPaymentIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentIntent` | [PaymentIntent](shapes-2.md#paymentintent) | body |  | The updated payment intent, with the status `CANCELLED`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CapturePaymentIntent`

- Captures funds for a payment intent. For the `FUTURE` capture strategy, this operation captures funds that were held at authorization. For the `SETUP` capture strategy, it charges the saved payment method off-session. You don't call this operation for the `INSTANT` capture strategy, which captures the funds at authorization.<br>The payment intent moves to `CAPTURED` when the full amount is captured, or to `PARTIALLY_CAPTURED` when part of it is. Supported for Stripe, PayPal, and Amazon Pay payment connectors. Amazon Pay supports one capture per authorization.<br>If the payment provider accepts the capture but hasn't settled it yet, for example a PayPal capture with the status `PENDING`, the capture is returned with the status `CAPTURE_PENDING`. A pending capture isn't counted in the payment intent's `capturedAmount`, and the payment intent status doesn't change. Don't retry with a new `clientToken`, because the capture already exists with the payment provider. Later `CapturePaymentIntent` calls refresh pending captures, and `GetPaymentIntent` lists them.
- HTTP: `POST /payments/capturePaymentIntent` (success 200)
- CLI: `aws bedrock-agentcore capture-payment-intent`
- boto3: `capture_payment_intent` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:CapturePaymentIntent`
- Idempotent

Request (`CapturePaymentIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment intent. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment intent. |
| `paymentIntentId` | string | body | yes | length 30..30; pattern `^payment-intent-[0-9a-zA-Z-]{15}$` | The ID of the payment intent to capture. The payment intent must be in the `AUTHORIZED` or `PARTIALLY_CAPTURED` status, or, for the `SETUP` capture strategy, in the `SAVED` status. |
| `captureAmount` | [PaymentIntentAmount](shapes-2.md#paymentintentamount) | body | no |  | The amount to capture. If you omit it, the service captures the remaining authorized amount, or, for the `SETUP` capture strategy, charges the rest of the total amount. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier for this capture. The Amazon Web Services SDKs and the Amazon Web Services CLI generate one automatically.<br>Because you can capture a payment intent more than once, the token is what distinguishes a retry from a new capture. To retry a capture, use the same `clientToken`: the original result is returned, and the payment provider doesn't charge the buyer again. A new `clientToken` always requests a new capture. |

Response (`CapturePaymentIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentIntent` | [PaymentIntent](shapes-2.md#paymentintent) | body |  | The updated payment intent, with the status `CAPTURED` or `PARTIALLY_CAPTURED` and the updated `capturedAmount`. |
| `capture` | [Capture](shapes-2.md#capture) | body |  | The capture that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CompleteResourceTokenAuth`

- Confirms the user authentication session for obtaining OAuth2.0 tokens for a resource.
- HTTP: `POST /identities/CompleteResourceTokenAuth`
- CLI: `aws bedrock-agentcore complete-resource-token-auth`
- boto3: `complete_resource_token_auth` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:CompleteResourceTokenAuth`

Request (`CompleteResourceTokenAuthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userIdentifier` | [UserIdentifier](shapes-4.md#useridentifier) | body | yes |  | The OAuth2.0 token or user ID that was used to generate the workload access token used for initiating the user authorization flow to retrieve OAuth2.0 tokens. |
| `sessionUri` | string | body | yes | length 1..1024; pattern `^urn:ietf:params:oauth:request_uri:[a-zA-Z0-9-._~]+$` | Unique identifier for the user's authentication session for retrieving OAuth2 tokens. This ID tracks the authorization flow state across multiple requests and responses during the OAuth2 authentication process. |

Response (`CompleteResourceTokenAuthResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateABTest`

- Creates an A/B test for comparing agent configurations. A/B tests split traffic between a control variant and a treatment variant through a gateway, then evaluate performance using online evaluation configurations to determine which variant performs better.
- HTTP: `POST /ab-tests` (success 202)
- CLI: `aws bedrock-agentcore create-ab-test`
- boto3: `create_ab_test` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:CreateABTest`, `iam:PassRole`

Request (`CreateABTestRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the A/B test. Must be unique within your account. |
| `description` | string | body | no | length 1..200 | The description of the A/B test. |
| `gatewayArn` | string | body | yes | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway to use for traffic splitting. |
| `variants` | list<[Variant](shapes-4.md#variant)> | body | yes | length 2..2 | The list of variants for the A/B test. Must contain exactly two variants: a control (C) and a treatment (T1), each with a configuration bundle or target reference and a traffic weight. |
| `gatewayFilter` | [GatewayFilter](shapes-1.md#gatewayfilter) | body | no |  | Optional filter to restrict which gateway target paths are included in the A/B test. |
| `evaluationConfig` | [ABTestEvaluationConfig](shapes-2.md#abtestevaluationconfig) | body | yes |  | The evaluation configuration specifying which online evaluation configurations to use for measuring variant performance. |
| `roleArn` | string | body | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The IAM role ARN that grants permissions for the A/B test to access gateway and evaluation resources. |
| `enableOnCreate` | boolean | body | no |  | Whether to enable the A/B test immediately upon creation. If true, traffic splitting begins automatically. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |
| `tags` | map<string, string> | body | no | length 0..50 | A map of tag keys and values to associate with the A/B test. |

Response (`CreateABTestResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `abTestId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the created A/B test. |
| `abTestArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:ab-test/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the created A/B test. |
| `name` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the A/B test. |
| `status` | [ABTestStatus](shapes-1.md#abteststatus) | body |  | The status of the A/B test. |
| `executionStatus` | [ABTestExecutionStatus](shapes-1.md#abtestexecutionstatus) | body |  | The execution status indicating whether the A/B test is currently running. |
| `createdAt` | timestamp | body |  | The timestamp when the A/B test was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateBuyerApprovalUrl`

- Creates a URL that the buyer opens to approve the current version of a payment intent. The URL is opaque, and it must first be opened before the time in `expiresAt`.
- HTTP: `POST /payments/createBuyerApprovalUrl` (success 201)
- CLI: `aws bedrock-agentcore create-buyer-approval-url`
- boto3: `create_buyer_approval_url` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:CreateBuyerApprovalUrl`
- Idempotent

Request (`CreateBuyerApprovalUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment intent. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment intent. |
| `paymentIntentId` | string | body | yes | length 30..30; pattern `^payment-intent-[0-9a-zA-Z-]{15}$` | The ID of the payment intent whose current version the buyer approves. |
| `parentOrigin` | string | body | yes | length 1..2048 | The exact origin of the web page that is permitted to embed the buyer approval widget. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. A retry with the same token returns the original URL. |

Response (`CreateBuyerApprovalUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentIntentId` | string | body | length 30..30; pattern `^payment-intent-[0-9a-zA-Z-]{15}$` | The ID of the payment intent that the buyer approval URL is for. |
| `paymentIntentVersion` | integer | body | range 1.. | The version of the payment intent that the buyer approves through this URL. |
| `buyerApprovalUrl` | string | body | length 1..4096; sensitive | The URL that opens buyer approval for the payment intent. |
| `expiresAt` | timestamp | body |  | The time by which the URL must first be opened. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreateEvent`

- Creates an event in an AgentCore Memory resource. Events represent interactions or activities that occur within a session and are associated with specific actors.<br>To use this operation, you must have the `bedrock-agentcore:CreateEvent` permission.<br>This operation is subject to request rate limiting.
- HTTP: `POST /memories/{memoryId}/events` (success 201)
- CLI: `aws bedrock-agentcore create-event`
- boto3: `create_event` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:CreateEvent`
- Idempotent

Request (`CreateEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource in which to create the event. |
| `actorId` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_/]*(?::[a-zA-Z0-9-_/]+)*[a-zA-Z0-9-_/]*$` | The identifier of the actor associated with this event. An actor represents an entity that participates in sessions and generates events. |
| `sessionId` | string | body | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the session in which this event occurs. A session represents a sequence of related events. |
| `eventTimestamp` | timestamp | body | yes |  | The timestamp when the event occurred. If not specified, the current time is used. |
| `payload` | list<[PayloadType](shapes-3.md#payloadtype)> | body | yes | length ..100 | The content payload of the event. This can include conversational data, JSON data, or binary content. |
| `branch` | [Branch](shapes-1.md#branch) | body | no |  | The branch information for this event. Branches allow for organizing events into different conversation threads or paths. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, AgentCore ignores the request, but does not return an error. |
| `metadata` | map<string, [MetadataValue](shapes-2.md#metadatavalue)> | body | no | length 0..15 | The key-value metadata to attach to the event. |
| `extractionMode` | [ExtractionMode](shapes-1.md#extractionmode) | body | no |  | Controls long-term memory extraction for this event. When set to `SKIP`, the event is stored in short-term memory but is excluded from long-term memory extraction. If not specified, the event is processed for extraction as usual. |
| `extractionConfig` | [ExtractionConfig](shapes-1.md#extractionconfig) | body | no |  | The extraction configuration for long-term memory records. Use this parameter to specify namespace variable keys and their values for namespace substitution during extraction. |

Response (`CreateEventOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `event` | [Event](shapes-3.md#event) | body |  | The event that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-2.md#invalidinputexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-3.md#retryableconflictexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreatePaymentInstrument`

- Create a new payment instrument for a connector.
- HTTP: `POST /payments/createPaymentInstrument` (success 201)
- CLI: `aws bedrock-agentcore create-payment-instrument`
- boto3: `create_payment_instrument` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:CreatePaymentInstrument`
- Idempotent

Request (`CreatePaymentInstrumentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment instrument. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment instrument. |
| `paymentConnectorId` | string | body | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The ID of the payment connector to use for this instrument. |
| `paymentInstrumentType` | [PaymentInstrumentType](shapes-2.md#paymentinstrumenttype) | body | yes |  | The type of payment instrument being created. |
| `paymentInstrumentDetails` | [PaymentInstrumentDetails](shapes-2.md#paymentinstrumentdetails) | body | yes |  | The details of the payment instrument. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreatePaymentInstrumentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentInstrument` | [PaymentInstrument](shapes-2.md#paymentinstrument) | body |  | The created payment instrument. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`SubscriptionRequiredException`](shapes-3.md#subscriptionrequiredexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreatePaymentIntent`

- Amazon Bedrock AgentCore Payments (AgentCore Payments) lets you create and manage payment intents, which represent a buyer's intention to pay a merchant. `CreatePaymentIntent` creates a payment intent that records the checkout details, such as the line items, the total amount, and the return URL, and the payment connector that processes the payment.<br>Before the payment can proceed, the buyer approves the payment intent through the URL that `CreateBuyerApprovalUrl` returns.
- HTTP: `POST /payments/createPaymentIntent` (success 201)
- CLI: `aws bedrock-agentcore create-payment-intent`
- boto3: `create_payment_intent` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:CreatePaymentIntent`
- Idempotent

Request (`CreatePaymentIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment intent. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment intent. |
| `paymentConnectorId` | string | body | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The ID of the payment connector that processes this payment intent. |
| `checkoutDetails` | [PaymentIntentCheckoutDetails](shapes-2.md#paymentintentcheckoutdetails) | body | yes |  | The checkout details for this payment intent, including the line items and the total amount. |
| `captureStrategy` | [CaptureStrategy](shapes-1.md#capturestrategy) | body | yes |  | When the funds are captured. Valid values:<br>- `INSTANT` - Captures the funds when the payment intent is authorized.<br>- `FUTURE` - Holds the funds when the payment intent is authorized, so that you can capture them later with `CapturePaymentIntent`.<br>- `SETUP` - Saves a payment method without charging it. The service starts a Stripe-hosted Checkout Session in setup mode. Later `CapturePaymentIntent` calls charge the saved payment method off-session, one or more times, until the charges reach the total amount. Use it with the `UPTO` amount mode. Supported for Stripe payment connectors only. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreatePaymentIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentIntent` | [PaymentIntent](shapes-2.md#paymentintent) | body |  | The payment intent that you created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `CreatePaymentSession`

- Create a new payment session.
- HTTP: `POST /payments/createPaymentSession` (success 201)
- CLI: `aws bedrock-agentcore create-payment-session`
- boto3: `create_payment_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:CreatePaymentSession`
- Idempotent

Request (`CreatePaymentSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment session. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this session. |
| `limits` | [SessionLimits](shapes-3.md#sessionlimits) | body | no |  | The spending limits for this payment session. |
| `expiryTimeInMinutes` | integer | body | yes | range 15..480 | The session expiry time in minutes. Must be between 15 and 480 minutes. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreatePaymentSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentSession` | [PaymentSession](shapes-3.md#paymentsession) | body |  | The created payment session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`SubscriptionRequiredException`](shapes-3.md#subscriptionrequiredexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteABTest`

- Deletes an A/B test and its associated gateway rules.
- HTTP: `DELETE /ab-tests/{abTestId}` (success 202)
- CLI: `aws bedrock-agentcore delete-ab-test`
- boto3: `delete_ab_test` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:DeleteABTest`
- Idempotent

Request (`DeleteABTestRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `abTestId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the A/B test to delete. |

Response (`DeleteABTestResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `abTestId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the deleted A/B test. |
| `abTestArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:ab-test/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the deleted A/B test. |
| `status` | [ABTestStatus](shapes-1.md#abteststatus) | body |  | The status of the A/B test deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteBatchEvaluation`

- Deletes a batch evaluation and its associated results.
- HTTP: `DELETE /evaluations/batch-evaluate/{batchEvaluationId}` (success 202)
- CLI: `aws bedrock-agentcore delete-batch-evaluation`
- boto3: `delete_batch_evaluation` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:DeleteBatchEvaluation`
- Idempotent

Request (`DeleteBatchEvaluationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `batchEvaluationId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the batch evaluation to delete. |

Response (`DeleteBatchEvaluationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `batchEvaluationId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the deleted batch evaluation. |
| `batchEvaluationArn` | string | body |  | The Amazon Resource Name (ARN) of the deleted batch evaluation. |
| `status` | [BatchEvaluationStatus](shapes-1.md#batchevaluationstatus) | body |  | The status of the batch evaluation deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteCapacityProviderSession`

- Deletes a session associated with a capacity provider in Amazon Bedrock AgentCore and makes the session unavailable for further use. To delete a capacity provider session, specify both the capacity provider identifier and the session ID. After you delete a session, you cannot restart it.
- HTTP: `DELETE /capacity-providers/{capacityProviderId}/sessions/{sessionId}` (success 202)
- CLI: `aws bedrock-agentcore delete-capacity-provider-session`
- boto3: `delete_capacity_provider_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:DeleteCapacityProviderSession`
- Idempotent

Request (`DeleteCapacityProviderSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `capacityProviderId` | string | uri | yes | length 12..59; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The unique identifier of the capacity provider associated with the session. |
| `sessionId` | string | uri | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The unique identifier of the capacity provider session to delete. |

Response (`DeleteCapacityProviderSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capacityProviderArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:capacity-provider/[a-zA-Z][a-zA-Z0-9_]{0,47}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the capacity provider associated with the deleted session. |
| `sessionId` | string | body | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The unique identifier of the deleted capacity provider session. |
| `status` | [CapacityProviderSessionStatus](shapes-1.md#capacityprovidersessionstatus) | body |  | The current status of the capacity provider session. When the status is `Deleting`, the session is being deleted and is not available. When the status is `Deleted`, the session is no longer available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteDatasetGeneration`

- Deletes the record of a dataset generation. The examples the generation added stay in the dataset's draft. To remove them, find them with the `generationIds` filter of `ListDatasetExamples`, then call `DeleteDatasetExamples`.
- HTTP: `DELETE /datasets/{datasetId}/generations/{generationId}` (success 202)
- CLI: `aws bedrock-agentcore delete-dataset-generation`
- boto3: `delete_dataset_generation` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:DeleteDatasetGeneration`
- Idempotent

Request (`DeleteDatasetGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `generationId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the dataset generation. |

Response (`DeleteDatasetGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `generationId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the dataset generation. |
| `status` | [DatasetGenerationStatus](shapes-1.md#datasetgenerationstatus) | body |  | The status of the dataset generation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteEvent`

- Deletes an event from an AgentCore Memory resource. When you delete an event, it is permanently removed.<br>To use this operation, you must have the `bedrock-agentcore:DeleteEvent` permission.
- HTTP: `DELETE /memories/{memoryId}/actor/{actorId}/sessions/{sessionId}/events/{eventId}`
- CLI: `aws bedrock-agentcore delete-event`
- boto3: `delete_event` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:DeleteEvent`

Request (`DeleteEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource from which to delete the event. |
| `sessionId` | string | uri | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the session containing the event to delete. |
| `eventId` | string | uri | yes | pattern `^[0-9]+#[a-fA-F0-9]+$` | The identifier of the event to delete. |
| `actorId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_/]*(?::[a-zA-Z0-9-_/]+)*[a-zA-Z0-9-_/]*$` | The identifier of the actor associated with the event to delete. |

Response (`DeleteEventOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | body | pattern `^[0-9]+#[a-fA-F0-9]+$` | The identifier of the event that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-2.md#invalidinputexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteMemoryRecord`

- Deletes a memory record from an AgentCore Memory resource. When you delete a memory record, it is permanently removed.<br>To use this operation, you must have the `bedrock-agentcore:DeleteMemoryRecord` permission.
- HTTP: `DELETE /memories/{memoryId}/memoryRecords/{memoryRecordId}`
- CLI: `aws bedrock-agentcore delete-memory-record`
- boto3: `delete_memory_record` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:DeleteMemoryRecord`

Request (`DeleteMemoryRecordInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource from which to delete the memory record. |
| `memoryRecordId` | string | uri | yes | length 40..50; pattern `^mem-[a-zA-Z0-9-_]*$` | The identifier of the memory record to delete. |
| `namespace` | string | query `namespace` | no | length 1..1024; pattern `^[a-zA-Z0-9/*][a-zA-Z0-9-_/*]*(?::[a-zA-Z0-9-_/*]+)*[a-zA-Z0-9-_/*]*$` | The namespace of the memory record to delete. This value is used for IAM condition key authorization. |

Response (`DeleteMemoryRecordOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `memoryRecordId` | string | body | length 40..50; pattern `^mem-[a-zA-Z0-9-_]*$` | The identifier of the memory record that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-2.md#invalidinputexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeletePaymentInstrument`

- Deletes a payment instrument. This is a soft delete operation that preserves the record for audit and compliance purposes.
- HTTP: `POST /payments/deletePaymentInstrument` (success 200)
- CLI: `aws bedrock-agentcore delete-payment-instrument`
- boto3: `delete_payment_instrument` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:DeletePaymentInstrument`
- Idempotent

Request (`DeletePaymentInstrumentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID making the delete request. Must match the instrument's userId. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The payment manager ARN. Must match the instrument's paymentManagerArn. |
| `paymentConnectorId` | string | body | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The payment connector ID. Must match the instrument's paymentConnectorId. |
| `paymentInstrumentId` | string | body | yes | length 34..35; pattern `^(payment-instrument-[0-9a-zA-Z-]{15}\|aws\.agentcorepayments\.awsbilling\.v1)$` | The payment instrument ID to delete. |

Response (`DeletePaymentInstrumentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [PaymentInstrumentStatus](shapes-2.md#paymentinstrumentstatus) | body |  | The status of the instrument after deletion. Always DELETED for successful soft delete. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeletePaymentSession`

- Deletes a payment session. This permanently removes the payment session record.
- HTTP: `POST /payments/deletePaymentSession` (success 200)
- CLI: `aws bedrock-agentcore delete-payment-session`
- boto3: `delete_payment_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:DeletePaymentSession`
- Idempotent

Request (`DeletePaymentSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID making the delete request. Must match the session's userId. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The payment manager ARN. Must match the session's paymentManagerArn. |
| `paymentSessionId` | string | body | yes | length 31..31; pattern `^payment-session-[0-9a-zA-Z-]{15}$` | The payment session ID to delete. |

Response (`DeletePaymentSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [PaymentSessionStatus](shapes-2.md#paymentsessionstatus) | body |  | The status of the deletion. Always DELETED for successful hard delete. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `DeleteRecommendation`

- Deletes a recommendation and its associated results.
- HTTP: `DELETE /recommendations/{recommendationId}` (success 202)
- CLI: `aws bedrock-agentcore delete-recommendation`
- boto3: `delete_recommendation` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:DeleteRecommendation`
- Idempotent

Request (`DeleteRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationId` | string | uri | yes | pattern `^[0-9a-zA-Z_-]{1,48}-[0-9A-Z]{10}$` | The unique identifier of the recommendation to delete. |

Response (`DeleteRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendationId` | string | body | pattern `^[0-9a-zA-Z_-]{1,48}-[0-9A-Z]{10}$` | The unique identifier of the deleted recommendation. |
| `status` | [RecommendationStatus](shapes-3.md#recommendationstatus) | body |  | The status of the recommendation deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `Evaluate`

- Performs on-demand evaluation of agent traces using a specified evaluator. This synchronous API accepts traces in OpenTelemetry format and returns immediate scoring results with detailed explanations.
- HTTP: `POST /evaluations/evaluate/{evaluatorId}`
- CLI: `aws bedrock-agentcore evaluate`
- boto3: `evaluate` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:Evaluate`

Request (`EvaluateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `evaluatorId` | string | uri | yes | length 1..111; pattern `^(Builtin\.[a-zA-Z0-9._-]+\|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})$` | The unique identifier of the evaluator to use for scoring. Can be a built-in evaluator (e.g., `Builtin.Helpfulness`, `Builtin.Correctness`) or a custom evaluator Id created through the control plane API. |
| `evaluationInput` | [EvaluationInput](shapes-1.md#evaluationinput) | body | yes |  | The input data containing agent session spans to be evaluated. Includes a list of spans in OpenTelemetry format from supported frameworks like Strands (AgentCore Runtime) or LangGraph with OpenInference instrumentation. |
| `evaluationTarget` | [EvaluationTarget](shapes-1.md#evaluationtarget) | body | no |  | The specific trace or span IDs to evaluate within the provided input. Allows targeting evaluation at different levels: individual tool calls, single request-response interactions (traces), or entire conversation sessions. |
| `evaluationReferenceInputs` | list<[EvaluationReferenceInput](shapes-3.md#evaluationreferenceinput)> | body | no | length 1..1000; sensitive | Ground truth data to compare against agent responses during evaluation. Allows to provide expected responses, assertions, and expected tool trajectories at different evaluation levels. Session-level reference inputs apply to the entire conversation, while trace-level reference inputs target specific request-response interactions identified by trace ID. |

Response (`EvaluateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `evaluationResults` | list<[EvaluationResultContent](shapes-3.md#evaluationresultcontent)> | body |  | The detailed evaluation results containing scores, explanations, and metadata. Includes the evaluator information, numerical or categorical ratings based on the evaluator's rating scale, and token usage statistics for the evaluation process. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DuplicateIdException`](shapes-1.md#duplicateidexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetABTest`

- Retrieves detailed information about an A/B test, including its configuration, status, and statistical results.
- HTTP: `GET /ab-tests/{abTestId}`
- CLI: `aws bedrock-agentcore get-ab-test`
- boto3: `get_ab_test` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetABTest`
- Read-only

Request (`GetABTestRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `abTestId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the A/B test to retrieve. |

Response (`GetABTestResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `abTestId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the A/B test. |
| `abTestArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:ab-test/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the A/B test. |
| `name` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the A/B test. |
| `description` | string | body | length 1..200 | The description of the A/B test. |
| `status` | [ABTestStatus](shapes-1.md#abteststatus) | body |  | The current status of the A/B test. |
| `executionStatus` | [ABTestExecutionStatus](shapes-1.md#abtestexecutionstatus) | body |  | The execution status indicating whether the A/B test is currently running. |
| `gatewayArn` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):bedrock-agentcore:[a-z0-9-]{1,20}:[0-9]{12}:gateway/([0-9a-z][-]?){1,48}-[a-z0-9]{10}$` | The Amazon Resource Name (ARN) of the gateway used for traffic splitting. |
| `variants` | list<[Variant](shapes-4.md#variant)> | body | length 2..2 | The list of variants in the A/B test. |
| `gatewayFilter` | [GatewayFilter](shapes-1.md#gatewayfilter) | body |  | The gateway filter restricting which target paths are included. |
| `evaluationConfig` | [ABTestEvaluationConfig](shapes-2.md#abtestevaluationconfig) | body |  | The evaluation configuration for measuring variant performance. |
| `roleArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The IAM role ARN used by the A/B test. |
| `currentRunId` | string | body |  | The identifier of the current run of the A/B test. |
| `errorDetails` | list<string> | body | length ..1 | The error details if the A/B test encountered failures. |
| `startedAt` | timestamp | body |  | The timestamp when the A/B test was started. |
| `stoppedAt` | timestamp | body |  | The timestamp when the A/B test was stopped. |
| `maxDurationExpiresAt` | timestamp | body |  | The timestamp when the A/B test will automatically expire. |
| `createdAt` | timestamp | body |  | The timestamp when the A/B test was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the A/B test was last updated. |
| `results` | [ABTestResults](shapes-4.md#abtestresults) | body |  | The statistical results of the A/B test, including per-evaluator metrics and significance analysis. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetAgentCard`

- Retrieves the A2A agent card associated with an AgentCore Runtime agent.
- HTTP: `GET /runtimes/{agentRuntimeArn}/invocations/.well-known/agent-card.json` (success 200)
- CLI: `aws bedrock-agentcore get-agent-card`
- boto3: `get_agent_card` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetAgentCard`

Request (`GetAgentCardRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `runtimeSessionId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` | no | length 33..256 | The session ID that the AgentCore Runtime agent is using. |
| `agentRuntimeArn` | string | uri | yes |  | The ARN of the AgentCore Runtime agent for which you want to get the A2A agent card. |
| `qualifier` | string | query `qualifier` | no |  | Optional qualifier to specify an agent alias, such as `prod`code> or `dev`. If you don't provide a value, the DEFAULT alias is used. |

Response (`GetAgentCardResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `runtimeSessionId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The ID of the session associated with the AgentCore Runtime agent. |
| `agentCard` | document | payload |  | An agent card document that contains metadata and capabilities for an AgentCore Runtime agent. |
| `statusCode` | integer | status code |  | The status code of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-3.md#retryableconflictexception), [`RuntimeClientError`](shapes-3.md#runtimeclienterror), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetAgentInsight`

- Amazon Bedrock AgentCore Agent Insights identifies patterns detected across your agent sessions. Use Agent Insights to identify recurring issues and prioritize fixes.<br>Retrieves detailed information about an Amazon Bedrock AgentCore Agent Insight, including its archive status, affected sessions, and, when applicable, the batch evaluation that produced it.
- HTTP: `GET /agentinsights/{agentInsightId}`
- CLI: `aws bedrock-agentcore get-agent-insight`
- boto3: `get_agent_insight` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetAgentInsight`
- Read-only

Request (`GetAgentInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationName` | string | query `applicationName` | yes | length 1..256 | The application that the Agent Insight belongs to. |
| `agentInsightId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Agent Insight to retrieve. |

Response (`GetAgentInsightResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `type` | [InsightType](shapes-2.md#insighttype) | body |  |  |
| `name` | string | body | length 1..200; sensitive | A generated display label for the Agent Insight. This is a human-readable summary of the detected pattern, not an identifier. |
| `description` | string | body | length 1..4000; sensitive | A generated description of the Agent Insight that explains the detected pattern and its observed behavior across sessions. |
| `createdAt` | timestamp | body |  | The date and time when the Agent Insight was first created. |
| `affectedSessionCount` | integer | body | range 0.. | The number of sessions affected by the insight pattern. |
| `sampleSessions` | list<[SampleSession](shapes-3.md#samplesession)> | body | length 0..10 | A list of sample sessions that illustrate the Agent Insight, including per-session findings that point to the relevant spans or traces. |
| `rootCauses` | list<[InsightRootCause](shapes-3.md#insightrootcause)> | body | length 0..50 | The root causes identified for the Agent Insight, each with an explanation, an affected session count, an optional suggested fix, and sample sessions that illustrate the root cause. |
| `agentInsightId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the Agent Insight. |
| `applicationName` | string | body | length 1..256 | The application that the Agent Insight belongs to. |
| `batchEvaluationId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The Batch Evaluation that produced this Insight, when applicable. |
| `customerMetadataStatus` | [AgentInsightCustomerMetadataStatus](shapes-1.md#agentinsightcustomermetadatastatus) | body |  | Specifies whether customer-encrypted metadata is available for the Agent Insight. |
| `updatedAt` | timestamp | body |  | The date and time when the Agent Insight was last updated. |
| `archiveStatus` | [AgentInsightArchiveStatus](shapes-1.md#agentinsightarchivestatus) | body |  | Specifies whether the Agent Insight is active or archived. Valid values:<br>- `ACTIVE` - The insight is currently active.<br>- `ARCHIVED` - The insight has been archived. |
| `lastSeenAt` | timestamp | body |  | The most recent date and time when the insight pattern was observed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetBatchEvaluation`

- Retrieves detailed information about a batch evaluation, including its status, configuration, results, and any error details.
- HTTP: `GET /evaluations/batch-evaluate/{batchEvaluationId}`
- CLI: `aws bedrock-agentcore get-batch-evaluation`
- boto3: `get_batch_evaluation` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetBatchEvaluation`
- Read-only

Request (`GetBatchEvaluationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `batchEvaluationId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the batch evaluation to retrieve. |

Response (`GetBatchEvaluationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `batchEvaluationId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the batch evaluation. |
| `batchEvaluationArn` | string | body |  | The Amazon Resource Name (ARN) of the batch evaluation. |
| `batchEvaluationName` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the batch evaluation. |
| `status` | [BatchEvaluationStatus](shapes-1.md#batchevaluationstatus) | body |  | The current status of the batch evaluation. |
| `createdAt` | timestamp | body |  | The timestamp when the batch evaluation was created. |
| `evaluators` | list<[Evaluator](shapes-1.md#evaluator)> | body |  | The list of evaluators applied during the batch evaluation. |
| `insights` | list<[Insight](shapes-2.md#insight)> | body | length 0..10 | The list of insight analyses applied during the batch evaluation. |
| `dataSourceConfig` | [DataSourceConfig](shapes-3.md#datasourceconfig) | body |  | The data source configuration specifying where agent traces are pulled from. |
| `outputConfig` | [OutputConfig](shapes-3.md#outputconfig) | body |  | The output configuration specifying where evaluation results are written. |
| `evaluationResults` | [EvaluationJobResults](shapes-1.md#evaluationjobresults) | body |  | The aggregated evaluation results, including session completion counts and evaluator score summaries. |
| `insightResults` | list<[InsightResult](shapes-3.md#insightresult)> | body | length 0..50 | The insights generated when the batch evaluation includes the `Builtin.FailureAnalysis` evaluator. Each insight groups related failures found across the evaluated sessions. An empty list means that no failures were found. If the analysis fails, this field is omitted and `errorDetails` describes the error. |
| `failureAnalysisResult` | [FailureAnalysisResultContent](shapes-3.md#failureanalysisresultcontent) | body |  | The failure analysis results from insights, containing categorized failure clusters with root causes and recommendations. |
| `userIntentResult` | [UserIntentClusteringResultContent](shapes-4.md#userintentclusteringresultcontent) | body |  | The user intent clustering results from insights, containing grouped user intents across evaluated sessions. |
| `executionSummaryResult` | [ExecutionSummaryClusteringResultContent](shapes-1.md#executionsummaryclusteringresultcontent) | body |  | The execution summary clustering results from insights, containing grouped execution patterns across evaluated sessions. |
| `errorDetails` | list<string> | body | length ..1 | The error details if the batch evaluation encountered failures. |
| `description` | string | body | length ..200 | The description of the batch evaluation. |
| `updatedAt` | timestamp | body |  | The timestamp when the batch evaluation was last updated. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ARN of the KMS key used to encrypt evaluation data. |
| `datasetExecutionDetails` | [DatasetExecutionDetails](shapes-1.md#datasetexecutiondetails) | body |  | The details of the dataset and agent that the batch evaluation ran, including the dataset version and agent runtime version that the service resolved when the batch evaluation started. This field is present only if the batch evaluation was started with a `datasetExecutionConfig`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetBrowserSession`

- Retrieves detailed information about a specific browser session in Amazon Bedrock AgentCore. This operation returns the session's configuration, current status, associated streams, and metadata.<br>To get a browser session, you must specify both the browser identifier and the session ID. The response includes information about the session's viewport configuration, timeout settings, and stream endpoints.<br>The following operations are related to `GetBrowserSession`:<br>- [StartBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartBrowserSession.html)<br>- [ListBrowserSessions](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_ListBrowserSessions.html)<br>- [StopBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StopBrowserSession.html)
- HTTP: `GET /browsers/{browserIdentifier}/sessions/get` (success 200)
- CLI: `aws bedrock-agentcore get-browser-session`
- boto3: `get_browser_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetBrowserSession`
- Read-only

Request (`GetBrowserSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `browserIdentifier` | string | uri | yes |  | The unique identifier of the browser associated with the session. |
| `sessionId` | string | query `sessionId` | yes | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the browser session to retrieve. |

Response (`GetBrowserSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `browserIdentifier` | string | body |  | The identifier of the browser. |
| `sessionId` | string | body | pattern `^[0-9a-zA-Z]{1,40}$` | The identifier of the browser session. |
| `name` | string | body | length 1..100 | The name of the browser session. |
| `createdAt` | timestamp | body |  | The time at which the browser session was created. |
| `viewPort` | [ViewPort](shapes-4.md#viewport) | body |  |  |
| `extensions` | list<[BrowserExtension](shapes-3.md#browserextension)> | body | length 1..10 | The list of browser extensions that are configured in the browser session. |
| `enterprisePolicies` | list<[BrowserEnterprisePolicy](shapes-3.md#browserenterprisepolicy)> | body | length 0..100 | A list of files containing enterprise policies for the browser session. |
| `profileConfiguration` | [BrowserProfileConfiguration](shapes-1.md#browserprofileconfiguration) | body |  | The browser profile configuration associated with this session. Contains the profile identifier that links to persistent browser data such as cookies and local storage. |
| `sessionTimeoutSeconds` | integer | body | range 1..28800 | The timeout period for the browser session in seconds. |
| `status` | [BrowserSessionStatus](shapes-1.md#browsersessionstatus) | body |  | The current status of the browser session. Possible values include ACTIVE, STOPPING, and STOPPED. |
| `streams` | [BrowserSessionStream](shapes-2.md#browsersessionstream) | body |  | The streams associated with this browser session. These include the automation stream and live view stream. |
| `proxyConfiguration` | [ProxyConfiguration](shapes-3.md#proxyconfiguration) | body |  | The active proxy configuration for this browser session. This field is only present if proxy configuration was provided when the session was started using `StartBrowserSession`. The configuration includes proxy servers, domain bypass rules and the proxy authentication credentials. |
| `certificates` | list<[Certificate](shapes-3.md#certificate)> | body | length 1..200 | The list of certificates installed in the browser session. |
| `filesystemConfigurations` | list<[ToolsFileSystemConfiguration](shapes-4.md#toolsfilesystemconfiguration)> | body | length 0..10 | The file system configurations for the browser session. Each entry describes an access point and its mount path. |
| `sessionReplayArtifact` | string | body |  | The artifact containing the session replay information. |
| `lastUpdatedAt` | timestamp | body |  | The time at which the browser session was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetCodeInterpreterSession`

- Retrieves detailed information about a specific code interpreter session in Amazon Bedrock AgentCore. This operation returns the session's configuration, current status, and metadata.<br>To get a code interpreter session, you must specify both the code interpreter identifier and the session ID. The response includes information about the session's timeout settings and current status.<br>The following operations are related to `GetCodeInterpreterSession`:<br>- [StartCodeInterpreterSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartCodeInterpreterSession.html)<br>- [ListCodeInterpreterSessions](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_ListCodeInterpreterSessions.html)<br>- [StopCodeInterpreterSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StopCodeInterpreterSession.html)
- HTTP: `GET /code-interpreters/{codeInterpreterIdentifier}/sessions/get` (success 200)
- CLI: `aws bedrock-agentcore get-code-interpreter-session`
- boto3: `get_code_interpreter_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetCodeInterpreterSession`
- Read-only

Request (`GetCodeInterpreterSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `codeInterpreterIdentifier` | string | uri | yes |  | The unique identifier of the code interpreter associated with the session. |
| `sessionId` | string | query `sessionId` | yes | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the code interpreter session to retrieve. |

Response (`GetCodeInterpreterSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `codeInterpreterIdentifier` | string | body |  | The identifier of the code interpreter. |
| `sessionId` | string | body | pattern `^[0-9a-zA-Z]{1,40}$` | The identifier of the code interpreter session. |
| `name` | string | body | length 1..100 | The name of the code interpreter session. |
| `createdAt` | timestamp | body |  | The time at which the code interpreter session was created. |
| `sessionTimeoutSeconds` | integer | body | range 1..28800 | The timeout period for the code interpreter session in seconds. |
| `status` | [CodeInterpreterSessionStatus](shapes-1.md#codeinterpretersessionstatus) | body |  | The current status of the code interpreter session. Possible values include ACTIVE, STOPPING, and STOPPED. |
| `certificates` | list<[Certificate](shapes-3.md#certificate)> | body | length 1..200 | The list of certificates installed in the code interpreter session. |
| `filesystemConfigurations` | list<[ToolsFileSystemConfiguration](shapes-4.md#toolsfilesystemconfiguration)> | body | length 0..10 | The file system configurations for the code interpreter session. Each entry describes an access point and its mount path. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetDatasetGeneration`

- Gets a dataset generation, including its status, the request it was started with, its progress counts, its redaction summary and its errors. Call this operation to track a generation that you started with `StartDatasetGeneration`.
- HTTP: `GET /datasets/{datasetId}/generations/{generationId}`
- CLI: `aws bedrock-agentcore get-dataset-generation`
- boto3: `get_dataset_generation` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetDatasetGeneration`
- Read-only

Request (`GetDatasetGenerationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `datasetId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `generationId` | string | uri | yes | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the dataset generation. |

Response (`GetDatasetGenerationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `generationId` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The unique identifier of the dataset generation. |
| `name` | string | body | pattern `^[a-zA-Z][a-zA-Z0-9_-]{0,47}$` | The name of the dataset generation. |
| `description` | string | body | length ..200 | The description of the dataset generation. |
| `datasetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,110}$` | The unique identifier of the dataset. |
| `scenarioType` | [ScenarioType](shapes-3.md#scenariotype) | body |  | The type of scenario the generation produces. This is the value from the request, or `DYNAMIC` if the request didn't specify one. |
| `status` | [DatasetGenerationStatus](shapes-1.md#datasetgenerationstatus) | body |  | The status of the dataset generation. |
| `failureReason` | string | body |  | The reason the dataset generation failed. Present only when the status is `FAILED`. |
| `createdAt` | timestamp | body |  | The time at which the dataset generation started. |
| `updatedAt` | timestamp | body |  | The time at which the dataset generation last changed status. |
| `completedAt` | timestamp | body |  | The time at which the dataset generation finished. Present only when the generation has finished. |
| `source` | [GenerationSourceRecord](shapes-4.md#generationsourcerecord) | body |  | The source the generation was started with, including the resolved time window. If you selected sessions and traces by ID, the response gives the number of IDs instead of the IDs. |
| `generationResults` | [GenerationResults](shapes-1.md#generationresults) | body |  | Counts of the sessions, scenarios and examples the generation has processed. |
| `redactionSummary` | [RedactionSummary](shapes-3.md#redactionsummary) | body |  | A summary of what redaction found. Present only when the generation was started with redaction. |
| `errorDetails` | list<[GenerationErrorDetail](shapes-1.md#generationerrordetail)> | body | length ..10 | The errors the generation hit, grouped by error code. The list holds the 10 most frequent error codes, most frequent first. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetEvent`

- Retrieves information about a specific event in an AgentCore Memory resource.<br>To use this operation, you must have the `bedrock-agentcore:GetEvent` permission.
- HTTP: `GET /memories/{memoryId}/actor/{actorId}/sessions/{sessionId}/events/{eventId}`
- CLI: `aws bedrock-agentcore get-event`
- boto3: `get_event` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetEvent`
- Read-only

Request (`GetEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource containing the event. |
| `sessionId` | string | uri | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the session containing the event. |
| `actorId` | string | uri | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_/]*(?::[a-zA-Z0-9-_/]+)*[a-zA-Z0-9-_/]*$` | The identifier of the actor associated with the event. |
| `eventId` | string | uri | yes | pattern `^[0-9]+#[a-fA-F0-9]+$` | The identifier of the event to retrieve. |

Response (`GetEventOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `event` | [Event](shapes-3.md#event) | body |  | The requested event information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-2.md#invalidinputexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetMemoryRecord`

- Retrieves a specific memory record from an AgentCore Memory resource.<br>To use this operation, you must have the `bedrock-agentcore:GetMemoryRecord` permission.
- HTTP: `GET /memories/{memoryId}/memoryRecord/{memoryRecordId}`
- CLI: `aws bedrock-agentcore get-memory-record`
- boto3: `get_memory_record` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetMemoryRecord`
- Read-only

Request (`GetMemoryRecordInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource containing the memory record. |
| `memoryRecordId` | string | uri | yes | length 40..50; pattern `^mem-[a-zA-Z0-9-_]*$` | The identifier of the memory record to retrieve. |
| `namespace` | string | query `namespace` | no | length 1..1024; pattern `^[a-zA-Z0-9/*][a-zA-Z0-9-_/*]*(?::[a-zA-Z0-9-_/*]+)*[a-zA-Z0-9-_/*]*$` | The namespace of the memory record to retrieve. This value is used for IAM condition key authorization. |

Response (`GetMemoryRecordOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `memoryRecord` | [MemoryRecord](shapes-2.md#memoryrecord) | body |  | The requested memory record. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-2.md#invalidinputexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetPaymentInstrument`

- Get a payment instrument by ID.
- HTTP: `POST /payments/getPaymentInstrument` (success 200)
- CLI: `aws bedrock-agentcore get-payment-instrument`
- boto3: `get_payment_instrument` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetPaymentInstrument`
- Read-only

Request (`GetPaymentInstrumentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment instrument. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment instrument. |
| `paymentConnectorId` | string | body | no | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The ID of the payment connector. |
| `paymentInstrumentId` | string | body | yes | length 34..35; pattern `^(payment-instrument-[0-9a-zA-Z-]{15}\|aws\.agentcorepayments\.awsbilling\.v1)$` | The ID of the payment instrument to retrieve. |

Response (`GetPaymentInstrumentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentInstrument` | [PaymentInstrument](shapes-2.md#paymentinstrument) | body |  | The payment instrument details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetPaymentInstrumentBalance`

- Get the balance of a payment instrument.
- HTTP: `POST /payments/getPaymentInstrumentBalance` (success 200)
- CLI: `aws bedrock-agentcore get-payment-instrument-balance`
- boto3: `get_payment_instrument_balance` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetPaymentInstrumentBalance`
- Read-only

Request (`GetPaymentInstrumentBalanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment instrument. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment instrument. |
| `paymentConnectorId` | string | body | yes | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The ID of the payment connector associated with this instrument. |
| `paymentInstrumentId` | string | body | yes | length 34..35; pattern `^(payment-instrument-[0-9a-zA-Z-]{15}\|aws\.agentcorepayments\.awsbilling\.v1)$` | The ID of the payment instrument to query balance for. |
| `chain` | [BlockchainChainId](shapes-1.md#blockchainchainid) | body | yes |  | The specific blockchain chain to query balance on. Required because balances are chain-specific. |
| `token` | [InstrumentBalanceToken](shapes-2.md#instrumentbalancetoken) | body | yes |  | The token to query balance for. Only tokens supported for X402 payments are returned. |

Response (`GetPaymentInstrumentBalanceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentInstrumentId` | string | body | length 34..35; pattern `^(payment-instrument-[0-9a-zA-Z-]{15}\|aws\.agentcorepayments\.awsbilling\.v1)$` | The ID of the payment instrument. |
| `tokenBalance` | [TokenBalance](shapes-3.md#tokenbalance) | body |  | The balance of the supported token on the requested chain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetPaymentIntent`

- Gets a payment intent, including its checkout details, status, and captures.
- HTTP: `POST /payments/getPaymentIntent` (success 200)
- CLI: `aws bedrock-agentcore get-payment-intent`
- boto3: `get_payment_intent` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetPaymentIntent`
- Read-only

Request (`GetPaymentIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment intent. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment intent. |
| `paymentIntentId` | string | body | yes | length 30..30; pattern `^payment-intent-[0-9a-zA-Z-]{15}$` | The ID of the payment intent to get. |

Response (`GetPaymentIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentIntent` | [PaymentIntent](shapes-2.md#paymentintent) | body |  | The requested payment intent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetPaymentSession`

- Get a payment session.
- HTTP: `POST /payments/getPaymentSession` (success 200)
- CLI: `aws bedrock-agentcore get-payment-session`
- boto3: `get_payment_session` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetPaymentSession`
- Read-only

Request (`GetPaymentSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment session. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this session. |
| `paymentSessionId` | string | body | yes | length 31..31; pattern `^payment-session-[0-9a-zA-Z-]{15}$` | The ID of the payment session to retrieve. |

Response (`GetPaymentSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentSession` | [PaymentSession](shapes-3.md#paymentsession) | body |  | The payment session details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetRecommendation`

- Retrieves detailed information about a recommendation, including its configuration, status, and results.
- HTTP: `GET /recommendations/{recommendationId}`
- CLI: `aws bedrock-agentcore get-recommendation`
- boto3: `get_recommendation` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetRecommendation`
- Read-only

Request (`GetRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationId` | string | uri | yes | pattern `^[0-9a-zA-Z_-]{1,48}-[0-9A-Z]{10}$` | The unique identifier of the recommendation to retrieve. |

Response (`GetRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendationId` | string | body | pattern `^[0-9a-zA-Z_-]{1,48}-[0-9A-Z]{10}$` | The unique identifier of the recommendation. |
| `recommendationArn` | string | body | pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:recommendation/[0-9a-zA-Z_-]{1,48}-[0-9A-Z]{10}$` | The Amazon Resource Name (ARN) of the recommendation. |
| `name` | string | body | length ..100; pattern `^[a-zA-Z][a-zA-Z0-9_-]{0,47}$` | The name of the recommendation. |
| `description` | string | body | length ..4096 | The description of the recommendation. |
| `type` | [RecommendationType](shapes-3.md#recommendationtype) | body |  | The type of recommendation. |
| `recommendationConfig` | [RecommendationConfig](shapes-3.md#recommendationconfig) | body |  | The configuration for the recommendation. |
| `status` | [RecommendationStatus](shapes-3.md#recommendationstatus) | body |  | The current status of the recommendation. |
| `createdAt` | timestamp | body |  | The timestamp when the recommendation was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the recommendation was last updated. |
| `recommendationResult` | [RecommendationResult](shapes-3.md#recommendationresult) | body |  | The result of the recommendation, containing the optimized system prompt or tool descriptions. Only present when the recommendation status is `COMPLETED`. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(\|-cn\|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ARN of the KMS key used to encrypt recommendation data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetResourceApiKey`

- Retrieves the API key associated with an API key credential provider.
- HTTP: `POST /identities/api-key`
- CLI: `aws bedrock-agentcore get-resource-api-key`
- boto3: `get_resource_api_key` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetResourceApiKey`
- Read-only

Request (`GetResourceApiKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workloadIdentityToken` | string | body | yes | length 1..131072; sensitive | The identity token of the workload from which you want to retrieve the API key. |
| `resourceCredentialProviderName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The credential provider name for the resource from which you are retrieving the API key. |

Response (`GetResourceApiKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `apiKey` | string | body | length 1..65536; sensitive | The API key associated with the resource requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetResourceOauth2Token`

- Returns the OAuth 2.0 token of the provided resource.
- HTTP: `POST /identities/oauth2/token`
- CLI: `aws bedrock-agentcore get-resource-oauth2-token`
- boto3: `get_resource_oauth2_token` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetResourceOauth2Token`
- Read-only

Request (`GetResourceOauth2TokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workloadIdentityToken` | string | body | yes | length 1..131072; sensitive | The identity token of the workload from which you want to retrieve the OAuth2 token. |
| `resourceCredentialProviderName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | The name of the resource's credential provider. |
| `scopes` | list<string> | body | yes |  | The OAuth scopes being requested. |
| `oauth2Flow` | [Oauth2FlowType](shapes-2.md#oauth2flowtype) | body | yes |  | The type of flow to be performed. |
| `sessionUri` | string | body | no | length 1..1024; pattern `^urn:ietf:params:oauth:request_uri:[a-zA-Z0-9-._~]+$` | Unique identifier for the user's authentication session for retrieving OAuth2 tokens. This ID tracks the authorization flow state across multiple requests and responses during the OAuth2 authentication process. |
| `resourceOauth2ReturnUrl` | string | body | no | length 1..2048; pattern `^\w+:(\/?\/?)[^\s]+$` | The callback URL to redirect to after the OAuth 2.0 token retrieval is complete. This URL must be one of the provided URLs configured for the workload identity. |
| `forceAuthentication` | boolean | body | no |  | Indicates whether to always initiate a new three-legged OAuth (3LO) flow, regardless of any existing session. |
| `customParameters` | map<string, string> | body | no |  | A map of custom parameters to include in the authorization request to the resource credential provider. These parameters are in addition to the standard OAuth 2.0 flow parameters, and will not override them. |
| `customState` | string | body | no | length 1..4096; sensitive | An opaque string that will be sent back to the callback URL provided in resourceOauth2ReturnUrl. This state should be used to protect the callback URL of your application against CSRF attacks by ensuring the response corresponds to the original request. |
| `resources` | list<string> | body | no |  | The resources to include in the token request. These are used to specify the target resources for which the OAuth2 token is being requested. |
| `audiences` | list<string> | body | no |  | The audiences to include in the token request. These are used to specify the intended recipients of the OAuth2 token. |

Response (`GetResourceOauth2TokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `authorizationUrl` | string | body | length 1..; sensitive | The URL to initiate the authorization process, provided when the access token requires user authorization. |
| `accessToken` | string | body | length 1..131072; sensitive | The OAuth 2.0 access token to use. |
| `sessionUri` | string | body | length 1..1024; pattern `^urn:ietf:params:oauth:request_uri:[a-zA-Z0-9-._~]+$` | Unique identifier for the user's authorization session for retrieving OAuth2 tokens. This matches the sessionId from the request and can be used to track the session state. |
| `sessionStatus` | [SessionStatus](shapes-3.md#sessionstatus) | body |  | Status indicating whether the user's authorization session is in progress or has failed. This helps determine the next steps in the OAuth2 authentication flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetResourcePaymentToken`

- Generates authentication tokens for payment providers that use vendor-specific authentication mechanisms.
- HTTP: `POST /identities/payment/token`
- CLI: `aws bedrock-agentcore get-resource-payment-token`
- boto3: `get_resource_payment_token` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetResourcePaymentToken`
- Read-only

Request (`GetResourcePaymentTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workloadIdentityToken` | string | body | yes | length 1..131072; sensitive | Workload access token for authorization. |
| `resourceCredentialProviderName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9\-_]+$` | Name of the payment credential provider to use. |
| `paymentTokenRequest` | [PaymentTokenRequestInput](shapes-3.md#paymenttokenrequestinput) | body | yes |  | Vendor-specific token request input. Contains all request parameters in a type-safe, vendor-specific structure. |

Response (`GetResourcePaymentTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentTokenResponse` | [PaymentTokenResponseOutput](shapes-3.md#paymenttokenresponseoutput) | body |  | Vendor-specific token response output. Contains all response data in a type-safe, vendor-specific structure. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetWorkloadAccessToken`

- Obtains a workload access token for agentic workloads not acting on behalf of a user.
- HTTP: `POST /identities/GetWorkloadAccessToken`
- CLI: `aws bedrock-agentcore get-workload-access-token`
- boto3: `get_workload_access_token` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetWorkloadAccessToken`

Request (`GetWorkloadAccessTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workloadName` | string | body | yes | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The unique identifier for the registered workload. |

Response (`GetWorkloadAccessTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workloadAccessToken` | string | body | length 1..131072; sensitive | An opaque token representing the identity of both the workload and the user. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetWorkloadAccessTokenForJWT`

- Obtains a workload access token for agentic workloads acting on behalf of a user, using a JWT token.
- HTTP: `POST /identities/GetWorkloadAccessTokenForJWT`
- CLI: `aws bedrock-agentcore get-workload-access-token-for-jwt`
- boto3: `get_workload_access_token_for_jwt` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetWorkloadAccessTokenForJWT`

Request (`GetWorkloadAccessTokenForJWTRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workloadName` | string | body | yes | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The unique identifier for the registered workload. |
| `userToken` | string | body | yes | length 1..131072; pattern `^[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+$`; sensitive | The OAuth 2.0 token issued by the user's identity provider. |

Response (`GetWorkloadAccessTokenForJWTResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workloadAccessToken` | string | body | length 1..131072; sensitive | An opaque token representing the identity of both the workload and the user. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `GetWorkloadAccessTokenForUserId`

- Obtains a workload access token for agentic workloads acting on behalf of a user, using the user's ID.
- HTTP: `POST /identities/GetWorkloadAccessTokenForUserId`
- CLI: `aws bedrock-agentcore get-workload-access-token-for-user-id`
- boto3: `get_workload_access_token_for_user_id` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:GetWorkloadAccessTokenForUserId`

Request (`GetWorkloadAccessTokenForUserIdRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workloadName` | string | body | yes | length 3..255; pattern `^[A-Za-z0-9_.-]+$` | The name of the workload from which you want to retrieve the access token. |
| `userId` | string | body | yes | length 1..128 | The ID of the user for whom you are retrieving the access token. |

Response (`GetWorkloadAccessTokenForUserIdResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workloadAccessToken` | string | body | length 1..131072; sensitive | The access token for the specified workload. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`UnauthorizedException`](shapes-4.md#unauthorizedexception), [`ValidationException`](shapes-4.md#validationexception)

### `IngestData`

- Submits content directly for ingestion to generate long-term memory records in a AgentCore Memory resource.<br>To use this operation, you must have the `bedrock-agentcore:IngestData` permission.
- HTTP: `POST /memories/{memoryId}/ingest` (success 202)
- CLI: `aws bedrock-agentcore ingest-data`
- boto3: `ingest_data` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:IngestData`
- Idempotent

Request (`IngestDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `memoryId` | string | uri | yes | length 12..; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:memory/)?[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}$` | The identifier of the AgentCore Memory resource to ingest content into. |
| `source` | [ContentSource](shapes-3.md#contentsource) | body | yes |  | The content to ingest. Only inline content is supported. |
| `contentTimestamp` | timestamp | body | yes |  | The timestamp of when the content occurred. |
| `actorId` | string | body | yes | length 1..255; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_/]*(?::[a-zA-Z0-9-_/]+)*[a-zA-Z0-9-_/]*$` | The identifier of the actor associated with this content. An actor represents an entity that participates in sessions and generates content. |
| `sessionId` | string | body | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the session that the content belongs to. If not provided, a session identifier is generated and returned in the response. |
| `extractionConfig` | [ExtractionConfig](shapes-1.md#extractionconfig) | body | no |  | The extraction configuration for long-term memory records. Use this parameter to specify namespace variable keys and their values for namespace substitution during extraction. |
| `metadata` | map<string, [MetadataValue](shapes-2.md#metadatavalue)> | body | no | length 0..15 | The key-value metadata to attach to the content. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, AgentCore ignores the request, but does not return an error. |

Response (`IngestDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the session that the service ingested the content into. This value echoes the session identifier from the request, or the identifier that the service generated when you did not provide one. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceException`](shapes-3.md#serviceexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottledException`](shapes-3.md#throttledexception), [`ValidationException`](shapes-4.md#validationexception)

### `InitiatePaymentIntent`

- Initiates a payment intent with its payment connector after the buyer approves it. This operation creates a payment session with the payment provider, and it succeeds only after buyer approval is confirmed for the current version of the payment intent. The payment connector is the one that you specified when you created the payment intent.
- HTTP: `POST /payments/initiatePaymentIntent` (success 200)
- CLI: `aws bedrock-agentcore initiate-payment-intent`
- boto3: `initiate_payment_intent` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:InitiatePaymentIntent`
- Idempotent

Request (`InitiatePaymentIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `userId` | string | header `X-Amzn-Bedrock-AgentCore-Payments-User-Id` | no | length ..120 | The user ID associated with this payment intent. |
| `agentName` | string | header `X-Amzn-Bedrock-AgentCore-Payments-Agent-Name` | no | length ..256 | The agent name associated with this request, used for observability. |
| `paymentManagerArn` | string | body | yes | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager that owns this payment intent. |
| `paymentIntentId` | string | body | yes | length 30..30; pattern `^payment-intent-[0-9a-zA-Z-]{15}$` | The ID of the payment intent to initiate. |
| `clientToken` | string | body | no | length 33..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`InitiatePaymentIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `paymentManagerArn` | string | body | length 66..2048; pattern `^arn:(aws\|aws-[a-z0-9-]+):bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:payment-manager/[a-z0-9]([a-z0-9-]{0,47}[a-z0-9])?-[a-z0-9]{10}$` | The ARN of the payment manager. |
| `paymentConnectorId` | string | body | length 12..211; pattern `^([0-9a-z_][-]?){1,100}-[0-9a-z]{10}$` | The ID of the payment connector that the payment intent was initiated with. |
| `paymentIntentId` | string | body | length 30..30; pattern `^payment-intent-[0-9a-zA-Z-]{15}$` | The ID of the payment intent that was initiated. |
| `partnerIntentReference` | string | body | length 1..512 | The payment provider's reference for the payment session, which your checkout page uses to show the provider's payment experience. |
| `partnerIntentData` | document | body | sensitive | The data that your checkout page needs to show the payment provider's payment experience.<br>For the `SETUP` capture strategy, this contains the URL of the Stripe-hosted Checkout Session where the buyer saves a payment method without being charged. `InitiatePaymentIntent` creates this Checkout Session; `CreatePaymentIntent` doesn't. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `InvokeAgentRuntime`

- Sends a request to an agent or tool hosted in an Amazon Bedrock AgentCore Runtime and receives responses in real-time.<br>To invoke an agent, you can specify either the AgentCore Runtime ARN or the agent ID with an account ID, and provide a payload containing your request. When you use the agent ID instead of the full ARN, you don't need to URL-encode the identifier. You can optionally specify a qualifier to target a specific endpoint of the agent.<br>This operation supports streaming responses, allowing you to receive partial responses as they become available. We recommend using pagination to ensure that the operation returns quickly and successfully when processing large responses.<br>For example code, see [Invoke an AgentCore Runtime agent](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-invoke-agent.html).<br>If you're integrating your agent with OAuth, you can't use the Amazon Web Services SDK to call `InvokeAgentRuntime`. Instead, make a HTTPS request to `InvokeAgentRuntime`. For an example, see [Authenticate and authorize with Inbound Auth and Outbound Auth](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-oauth.html).<br>To use this operation, you must have the `bedrock-agentcore:InvokeAgentRuntime` permission. If you are making a call to `InvokeAgentRuntime` on behalf of a user ID with the `X-Amzn-Bedrock-AgentCore-Runtime-User-Id` header, You require permissions to both actions (`bedrock-agentcore:InvokeAgentRuntime` and `bedrock-agentcore:InvokeAgentRuntimeForUser`).
- HTTP: `POST /runtimes/{agentRuntimeArn}/invocations` (success 200)
- CLI: `aws bedrock-agentcore invoke-agent-runtime`
- boto3: `invoke_agent_runtime` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:InvokeAgentRuntime`, `bedrock-agentcore:InvokeAgentRuntimeForUser`

Request (`InvokeAgentRuntimeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `contentType` | string | header `Content-Type` | no | length 1..256 | The MIME type of the input data in the payload. This tells the agent runtime how to interpret the payload data. Common values include application/json for JSON data. |
| `accept` | string | header `Accept` | no | length 1..256 | The desired MIME type for the response from the agent runtime. This tells the agent runtime what format to use for the response data. Common values include application/json for JSON data. |
| `mcpSessionId` | string | header `Mcp-Session-Id` | no | length 1..1024 | The identifier of the MCP session. |
| `runtimeSessionId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` | no | length 33..256 | The identifier of the runtime session. |
| `mcpProtocolVersion` | string | header `Mcp-Protocol-Version` | no | length 1..1024 | The version of the MCP protocol being used. |
| `mcpMethod` | string | header `Mcp-Method` | no | length 1..1024 | The MCP method being invoked. For example, `tools/call`, `resources/read`, or `prompts/get`. |
| `mcpName` | string | header `Mcp-Name` | no | length 1..1024 | The name of the MCP resource, tool, or prompt being accessed. The value depends on the method:<br>- `tools/call` – The tool name.<br>- `resources/read` – The resource URI.<br>- `prompts/get` – The prompt name. |
| `runtimeUserId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-User-Id` | no | length 1..1024 | The identifier of the runtime user. |
| `traceId` | string | header `X-Amzn-Trace-Id` | no | length 0..128 | The trace identifier for request tracking. |
| `traceParent` | string | header `traceparent` | no | length 0..128 | The parent trace information for distributed tracing. |
| `traceState` | string | header `tracestate` | no | length 0..512 | The trace state information for distributed tracing. |
| `baggage` | string | header `baggage` | no | length 0..8192 | Additional context information for distributed tracing. |
| `agentRuntimeArn` | string | uri | yes |  | The identifier of the agent runtime to invoke. You can specify either the full Amazon Web Services Resource Name (ARN) or the agent ID. If you use the agent ID, you must also provide the `accountId` query parameter. |
| `qualifier` | string | query `qualifier` | no |  | The qualifier to use for the agent runtime. This is an endpoint name that points to a specific version. If not specified, Amazon Bedrock AgentCore uses the default endpoint of the agent runtime. |
| `accountId` | string | query `accountId` | no | pattern `^[0-9]{12}$` | The identifier of the Amazon Web Services account for the agent runtime resource. This parameter is required when you specify an agent ID instead of the full ARN for `agentRuntimeArn`. |
| `payload` | blob | payload | yes | length ..100000000; sensitive | The input data to send to the agent runtime. The format of this data depends on the specific agent configuration and must match the specified content type. For most agents, this is a JSON object containing the user's request. |

Response (`InvokeAgentRuntimeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `runtimeSessionId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the runtime session. |
| `sessionEndpointUrl` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Endpoint-Url` | length 1..128 | The HTTPS endpoint that addresses this runtime session directly. This value is returned only when the agent runtime is configured with allowed ports and direct runtime access is available for the session. If this value is not present, use `InvokeAgentRuntime` to communicate with the session. |
| `mcpSessionId` | string | header `Mcp-Session-Id` | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The identifier of the MCP session. |
| `mcpProtocolVersion` | string | header `Mcp-Protocol-Version` |  | The version of the MCP protocol being used. |
| `traceId` | string | header `X-Amzn-Trace-Id` |  | The trace identifier for request tracking. |
| `traceParent` | string | header `traceparent` |  | The parent trace information for distributed tracing. |
| `traceState` | string | header `tracestate` |  | The trace state information for distributed tracing. |
| `baggage` | string | header `baggage` |  | Additional context information for distributed tracing. |
| `contentType` | string | header `Content-Type` |  | The MIME type of the response data. This indicates how to interpret the response data. Common values include application/json for JSON data. |
| `response` | blob | payload | model default `""`; sensitive | The response data from the agent runtime. The format of this data depends on the specific agent configuration and the requested accept type. For most agents, this is a JSON object containing the agent's response to the user's request. |
| `statusCode` | integer | status code |  | The HTTP status code of the response. A status code of 200 indicates a successful operation. Other status codes indicate various error conditions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-3.md#retryableconflictexception), [`RuntimeClientError`](shapes-3.md#runtimeclienterror), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `InvokeAgentRuntimeCommand`

- Executes a command in a runtime session container and streams the output back to the caller. This operation allows you to run shell commands within the agent runtime environment and receive real-time streaming responses including standard output and standard error.<br>To invoke a command, you must specify the agent runtime ARN and a runtime session ID. The command execution supports streaming responses, allowing you to receive output as it becomes available through `contentStart`, `contentDelta`, and `contentStop` events.<br>To use this operation, you must have the `bedrock-agentcore:InvokeAgentRuntimeCommand` permission.
- HTTP: `POST /runtimes/{agentRuntimeArn}/commands` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `invoke_agent_runtime_command` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:InvokeAgentRuntimeCommand`

Request (`InvokeAgentRuntimeCommandRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `contentType` | string | header `Content-Type` | no | length 1..256 | The MIME type of the input data in the request payload. This tells the agent runtime how to interpret the payload data. Common values include application/json for JSON data. |
| `accept` | string | header `Accept` | no | length 1..256 | The desired MIME type for the response from the agent runtime command. This tells the agent runtime what format to use for the response data. Common values include application/json for JSON data. |
| `runtimeSessionId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` | no | length 33..256 | The unique identifier of the runtime session in which to execute the command. This session ID is used to maintain state and context across multiple command invocations. |
| `traceId` | string | header `X-Amzn-Trace-Id` | no | length 0..1024 | The trace identifier for request tracking. |
| `traceParent` | string | header `traceparent` | no | length 0..1024 | The parent trace information for distributed tracing. |
| `traceState` | string | header `tracestate` | no | length 0..512 | The trace state information for distributed tracing. |
| `baggage` | string | header `baggage` | no | length 0..8192 | Additional context information for distributed tracing. |
| `agentRuntimeArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the agent runtime on which to execute the command. This identifies the specific agent runtime environment where the command will run. |
| `qualifier` | string | query `qualifier` | no |  | The qualifier to use for the agent runtime. This is an endpoint name that points to a specific version. If not specified, Amazon Bedrock AgentCore uses the default endpoint of the agent runtime. |
| `accountId` | string | query `accountId` | no | pattern `^[0-9]{12}$` | The identifier of the Amazon Web Services account for the agent runtime resource. This parameter is required when you specify an agent ID instead of the full ARN for `agentRuntimeArn`. |
| `body` | [InvokeAgentRuntimeCommandRequestBody](shapes-2.md#invokeagentruntimecommandrequestbody) | payload | yes |  | The request body containing the command to execute and optional configuration parameters such as timeout settings. |

Response (`InvokeAgentRuntimeCommandResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `runtimeSessionId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The unique identifier of the runtime session in which the command was executed. |
| `traceId` | string | header `X-Amzn-Trace-Id` |  | The trace identifier for request tracking. |
| `traceParent` | string | header `traceparent` |  | The parent trace information for distributed tracing. |
| `traceState` | string | header `tracestate` |  | The trace state information for distributed tracing. |
| `baggage` | string | header `baggage` |  | Additional context information for distributed tracing. |
| `contentType` | string | header `Content-Type` |  | The MIME type of the response data. This indicates how to interpret the response data. Common values include application/json for JSON data. |
| `statusCode` | integer | status code |  | The HTTP status code of the response. A status code of 200 indicates a successful operation. Other status codes indicate various error conditions. |
| `stream` | [InvokeAgentRuntimeCommandStreamOutput](shapes-4.md#invokeagentruntimecommandstreamoutput) | payload |  | The streaming output from the command execution. This stream contains events that provide real-time updates including standard output, standard error, and completion status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-3.md#retryableconflictexception), [`RuntimeClientError`](shapes-3.md#runtimeclienterror), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `InvokeBrowser`

- Invokes an operating system-level action on a browser session in Amazon Bedrock AgentCore. This operation provides direct OS-level control over browser sessions, enabling mouse actions, keyboard input, and screenshots that the WebSocket-based Chrome DevTools Protocol (CDP) cannot handle — such as interacting with print dialogs, context menus, and JavaScript alerts.<br>You send a request with exactly one action in the `BrowserAction` union, and receive a corresponding result in the `BrowserActionResult` union.<br>The following operations are related to `InvokeBrowser`:<br>- [StartBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartBrowserSession.html)<br>- [GetBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetBrowserSession.html)<br>- [StopBrowserSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StopBrowserSession.html)
- HTTP: `POST /browsers/{browserIdentifier}/sessions/invoke` (success 200)
- CLI: `aws bedrock-agentcore invoke-browser`
- boto3: `invoke_browser` (client `bedrock-agentcore`)
- IAM actions: not listed in the Service Authorization Reference

Request (`InvokeBrowserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `browserIdentifier` | string | uri | yes |  | The unique identifier of the browser associated with the session. This must match the identifier used when creating the session with `StartBrowserSession`. |
| `sessionId` | string | header `x-amzn-browser-session-id` | yes | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the browser session on which to perform the action. This must be an active session created with `StartBrowserSession`. |
| `action` | [BrowserAction](shapes-3.md#browseraction) | body | yes |  | The browser action to perform. Exactly one member of the `BrowserAction` union must be set per request. |

Response (`InvokeBrowserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `result` | [BrowserActionResult](shapes-3.md#browseractionresult) | body |  | The result of the browser action. The member set in the result corresponds to the action that was performed. |
| `sessionId` | string | header `x-amzn-browser-session-id` | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the browser session on which the action was performed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `InvokeCodeInterpreter`

- Executes code within an active code interpreter session in Amazon Bedrock AgentCore. This operation processes the provided code, runs it in a secure environment, and returns the execution results including output, errors, and generated visualizations.<br>To execute code, you must specify the code interpreter identifier, session ID, and the code to run in the arguments parameter. The operation returns a stream containing the execution results, which can include text output, error messages, and data visualizations.<br>This operation is subject to request rate limiting based on your account's service quotas.<br>The following operations are related to `InvokeCodeInterpreter`:<br>- [StartCodeInterpreterSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartCodeInterpreterSession.html)<br>- [GetCodeInterpreterSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetCodeInterpreterSession.html)
- HTTP: `POST /code-interpreters/{codeInterpreterIdentifier}/tools/invoke` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `invoke_code_interpreter` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:InvokeCodeInterpreter`, `bedrock-agentcore:StartCodeInterpreterSession`

Request (`InvokeCodeInterpreterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `codeInterpreterIdentifier` | string | uri | yes |  | The unique identifier of the code interpreter associated with the session. This must match the identifier used when creating the session with `StartCodeInterpreterSession`. |
| `sessionId` | string | header `x-amzn-code-interpreter-session-id` | no | pattern `^[0-9a-zA-Z]{1,40}$` | The unique identifier of the code interpreter session to use. This must be an active session created with `StartCodeInterpreterSession`. If the session has expired or been stopped, the request will fail. |
| `traceId` | string | header `X-Amzn-Trace-Id` | no | length 0..1024 | The trace identifier for request tracking. |
| `traceParent` | string | header `traceparent` | no | length 0..1024 | The parent trace information for distributed tracing. |
| `name` | [ToolName](shapes-3.md#toolname) | body | yes |  | The name of the code interpreter to invoke. |
| `arguments` | [ToolArguments](shapes-3.md#toolarguments) | body | no |  | The arguments for the code interpreter. This includes the code to execute and any additional parameters such as the programming language, whether to clear the execution context, and other execution options. The structure of this parameter depends on the specific code interpreter being used. |

Response (`InvokeCodeInterpreterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | header `x-amzn-code-interpreter-session-id` | pattern `^[0-9a-zA-Z]{1,40}$` | The identifier of the code interpreter session. |
| `stream` | [CodeInterpreterStreamOutput](shapes-4.md#codeinterpreterstreamoutput) | payload |  | The stream containing the results of the code execution. This includes output, errors, and execution status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `InvokeHarness`

- Operation to invoke a Harness.
- HTTP: `POST /harnesses/invoke` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `invoke_harness` (client `bedrock-agentcore`)
- IAM actions: `bedrock-agentcore:InvokeAgentRuntime`, `bedrock-agentcore:InvokeHarness`

Request (`InvokeHarnessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `harnessArn` | string | query `harnessArn` | yes | pattern `^arn:([^:]+)?:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:harness/[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The ARN of the harness to invoke. |
| `qualifier` | string | query `qualifier` | no | pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The endpoint name to invoke. If omitted, the DEFAULT endpoint is used. |
| `runtimeSessionId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` | yes | length 33..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]*$` | The session ID for the invocation. Use the same session ID across requests to continue a conversation. |
| `runtimeUserId` | string | header `X-Amzn-Bedrock-AgentCore-Runtime-User-Id` | no |  | An identifier for the end user making the request. This value is passed through to the runtime container. |
| `traceParent` | string | header `traceparent` | no | length 0..1024 | W3C trace context parent header containing version, trace ID, parent span ID, and trace flags. |
| `traceState` | string | header `tracestate` | no | length 0..512 | W3C trace context state header for vendor-specific trace information. |
| `traceId` | string | header `X-Amzn-Trace-Id` | no | length 0..1024 | Trace ID for maintaining observability through the operation. |
| `baggage` | string | header `baggage` | no | length 0..8192 | W3C Baggage header for user-defined context propagation. Format: key1=value1,key2=value2 |
| `messages` | list<[HarnessMessage](shapes-2.md#harnessmessage)> | body | yes |  | The messages to send to the agent. |
| `model` | [HarnessModelConfiguration](shapes-1.md#harnessmodelconfiguration) | body | no |  | The model configuration to use for this invocation. If specified, overrides the harness default. |
| `systemPrompt` | list<[HarnessSystemContentBlock](shapes-1.md#harnesssystemcontentblock)> | body | no |  | The system prompt to use for this invocation. If specified, overrides the harness default. |
| `tools` | list<[HarnessTool](shapes-2.md#harnesstool)> | body | no |  | The tools available to the agent for this invocation. If specified, overrides the harness default. |
| `skills` | list<[HarnessSkill](shapes-1.md#harnessskill)> | body | no |  | The skills available to the agent for this invocation. If specified, overrides the harness default. |
| `allowedTools` | list<string> | body | no |  | The tools that the agent is allowed to use for this invocation. If specified, overrides the harness default. |
| `maxIterations` | integer | body | no |  | The maximum number of iterations the agent loop can execute. If specified, overrides the harness default. |
| `maxTokens` | integer | body | no |  | The maximum number of tokens the agent can generate per iteration. If specified, overrides the harness default. |
| `timeoutSeconds` | integer | body | no |  | The maximum duration in seconds for the agent loop execution. If specified, overrides the harness default. |
| `actorId` | string | body | no |  | The actor ID for memory operations. Overrides the actor ID configured on the harness. |

Response (`InvokeHarnessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `stream` | [InvokeHarnessStreamOutput](shapes-4.md#invokeharnessstreamoutput) | payload |  | The streaming output from the harness invocation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`RuntimeClientError`](shapes-3.md#runtimeclienterror), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/bedrock-agentcore/2024-02-28/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
