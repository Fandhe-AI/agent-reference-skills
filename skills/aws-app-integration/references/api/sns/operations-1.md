---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sns/service/2010-03-31/sns-2010-03-31.json
---

# Amazon Simple Notification Service operations (sns)

## Signature / Usage

Operations of `sns` (sdkId `SNS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddPermission`, built from the `awsQuery` protocol (`Action` and the service `version`); no values or body.

```http
POST / HTTP/1.1

Action=AddPermission&Version=2010-03-31
```

## Options / Props

### `AddPermission`

- Adds a statement to a topic's access control policy, granting access for the specified Amazon Web Services accounts to the specified actions.<br>Note:<br>To remove the ability to change topic permissions, you must deny permissions to the `AddPermission`, `RemovePermission`, and `SetTopicAttributes` actions in your IAM policy.
- HTTP: `POST /` with `Action=AddPermission`
- CLI: `aws sns add-permission`
- boto3: `add_permission` (client `sns`)
- IAM actions: `sns:AddPermission`

Request (`AddPermissionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The ARN of the topic whose access control policy you wish to modify. |
| `Label` | string | yes |  | A unique identifier for the new policy statement. |
| `AWSAccountId` | list<string> | yes |  | The Amazon Web Services account IDs of the users (principals) who will be given access to the specified actions. The users must have Amazon Web Services account, but do not need to be signed up for this service. |
| `ActionName` | list<string> | yes |  | The action you want to allow for the specified principal(s).<br>Valid values: Any Amazon SNS action name, for example `Publish`. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `CheckIfPhoneNumberIsOptedOut`

- Accepts a phone number and indicates whether the phone holder has opted out of receiving SMS messages from your Amazon Web Services account. You cannot send SMS messages to a number that is opted out.<br>To resume sending messages, you can opt in the number by using the `OptInPhoneNumber` action.
- HTTP: `POST /` with `Action=CheckIfPhoneNumberIsOptedOut`
- CLI: `aws sns check-if-phone-number-is-opted-out`
- boto3: `check_if_phone_number_is_opted_out` (client `sns`)
- IAM actions: `sns:CheckIfPhoneNumberIsOptedOut`

Request (`CheckIfPhoneNumberIsOptedOutInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `phoneNumber` | string | yes | sensitive | The phone number for which you want to check the opt out status. |

Response (`CheckIfPhoneNumberIsOptedOutResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `isOptedOut` | boolean | model default `false` | Indicates whether the phone number is opted out:<br>- `true` – The phone number is opted out, meaning you cannot publish SMS messages to it.<br>- `false` – The phone number is opted in, meaning you can publish SMS messages to it. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `ConfirmSubscription`

- Verifies an endpoint owner's intent to receive messages by validating the token sent to the endpoint by an earlier `Subscribe` action. If the token is valid, the action creates a new subscription and returns its Amazon Resource Name (ARN). This call requires an AWS signature only when the `AuthenticateOnUnsubscribe` flag is set to "true".
- HTTP: `POST /` with `Action=ConfirmSubscription`
- CLI: `aws sns confirm-subscription`
- boto3: `confirm_subscription` (client `sns`)
- IAM actions: `sns:ConfirmSubscription`

Request (`ConfirmSubscriptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The ARN of the topic for which you wish to confirm a subscription. |
| `Token` | string | yes |  | Short-lived token sent to an endpoint during the `Subscribe` action. |
| `AuthenticateOnUnsubscribe` | string | no |  | Disallows unauthenticated unsubscribes of the subscription. If the value of this parameter is `true` and the request has an Amazon Web Services signature, then only the topic owner and the subscription owner can unsubscribe the endpoint. The unsubscribe action requires Amazon Web Services authentication. |

Response (`ConfirmSubscriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubscriptionArn` | string |  | The ARN of the created subscription. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`FilterPolicyLimitExceededException`](shapes-1.md#filterpolicylimitexceededexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ReplayLimitExceededException`](shapes-1.md#replaylimitexceededexception), [`SubscriptionLimitExceededException`](shapes-1.md#subscriptionlimitexceededexception)

### `CreatePlatformApplication`

- Creates a platform application object for one of the supported push notification services, such as APNS and GCM (Firebase Cloud Messaging), to which devices and mobile apps may register. You must specify `PlatformPrincipal` and `PlatformCredential` attributes when using the `CreatePlatformApplication` action.<br>`PlatformPrincipal` and `PlatformCredential` are received from the notification service.<br>- For ADM, `PlatformPrincipal` is `client id` and `PlatformCredential` is `client secret`.<br>- For APNS and `APNS_SANDBOX` using certificate credentials, `PlatformPrincipal` is `SSL certificate` and `PlatformCredential` is `private key`.<br>- For APNS and `APNS_SANDBOX` using token credentials, `PlatformPrincipal` is `signing key ID` and `PlatformCredential` is `signing key`.<br>- For Baidu, `PlatformPrincipal` is `API key` and `PlatformCredential` is `secret key`.<br>- For GCM (Firebase Cloud Messaging) using key credentials, there is no `PlatformPrincipal`. The `PlatformCredential` is `API key`.<br>- For GCM (Firebase Cloud Messaging) using token credentials, there is no `PlatformPrincipal`. The `PlatformCredential` is a JSON formatted private key file. When using the Amazon Web Services CLI or Amazon Web Services SDKs, the file must be in string format and special characters must be ignored. To format the file correctly, Amazon SNS recommends using the following command: `SERVICE_JSON=$(jq @json < service.json)`.<br>- For MPNS, `PlatformPrincipal` is `TLS certificate` and `PlatformCredential` is `private key`.<br>- For WNS, `PlatformPrincipal` is `Package Security Identifier` and `PlatformCredential` is `secret key`.<br>You can use the returned `PlatformApplicationArn` as an attribute for the `CreatePlatformEndpoint` action.
- HTTP: `POST /` with `Action=CreatePlatformApplication`
- CLI: `aws sns create-platform-application`
- boto3: `create_platform_application` (client `sns`)
- IAM actions: `sns:CreatePlatformApplication`, `iam:PassRole`

Request (`CreatePlatformApplicationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Application names must be made up of only uppercase and lowercase ASCII letters, numbers, underscores, hyphens, and periods, and must be between 1 and 256 characters long. |
| `Platform` | string | yes |  | The following platforms are supported: ADM (Amazon Device Messaging), APNS (Apple Push Notification Service), APNS_SANDBOX, and GCM (Firebase Cloud Messaging). |
| `Attributes` | map<string, string> | yes |  | For a list of attributes, see [`SetPlatformApplicationAttributes`](https://docs.aws.amazon.com/sns/latest/api/API_SetPlatformApplicationAttributes.html). |

Response (`CreatePlatformApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PlatformApplicationArn` | string |  | `PlatformApplicationArn` is returned. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `CreatePlatformEndpoint`

- Creates an endpoint for a device and mobile app on one of the supported push notification services, such as GCM (Firebase Cloud Messaging) and APNS. `CreatePlatformEndpoint` requires the `PlatformApplicationArn` that is returned from `CreatePlatformApplication`. You can use the returned `EndpointArn` to send a message to a mobile app or by the `Subscribe` action for subscription to a topic. The `CreatePlatformEndpoint` action is idempotent, so if the requester already owns an endpoint with the same device token and attributes, that endpoint's ARN is returned without creating a new endpoint. For more information, see [Using Amazon SNS Mobile Push Notifications](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePush.html).<br>When using `CreatePlatformEndpoint` with Baidu, two attributes must be provided: ChannelId and UserId. The token field must also contain the ChannelId. For more information, see [Creating an Amazon SNS Endpoint for Baidu](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePushBaiduEndpoint.html).
- HTTP: `POST /` with `Action=CreatePlatformEndpoint`
- CLI: `aws sns create-platform-endpoint`
- boto3: `create_platform_endpoint` (client `sns`)
- IAM actions: `sns:CreatePlatformEndpoint`

Request (`CreatePlatformEndpointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformApplicationArn` | string | yes |  | `PlatformApplicationArn` returned from CreatePlatformApplication is used to create a an endpoint. |
| `Token` | string | yes |  | Unique identifier created by the notification service for an app on a device. The specific name for Token will vary, depending on which notification service is being used. For example, when using APNS as the notification service, you need the device token. Alternatively, when using GCM (Firebase Cloud Messaging) or ADM, the device token equivalent is called the registration ID. |
| `CustomUserData` | string | no |  | Arbitrary user data to associate with the endpoint. Amazon SNS does not use this data. The data must be in UTF-8 format and less than 2KB. |
| `Attributes` | map<string, string> | no |  | For a list of attributes, see [`SetEndpointAttributes`](https://docs.aws.amazon.com/sns/latest/api/API_SetEndpointAttributes.html). |

Response (`CreateEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointArn` | string |  | EndpointArn returned from CreateEndpoint action. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `CreateSMSSandboxPhoneNumber`

- Adds a destination phone number to an Amazon Web Services account in the SMS sandbox and sends a one-time password (OTP) to that phone number.<br>When you start using Amazon SNS to send SMS messages, your Amazon Web Services account is in the SMS sandbox. The SMS sandbox provides a safe environment for you to try Amazon SNS features without risking your reputation as an SMS sender. While your Amazon Web Services account is in the SMS sandbox, you can use all of the features of Amazon SNS. However, you can send SMS messages only to verified destination phone numbers. For more information, including how to move out of the sandbox to send messages without restrictions, see [SMS sandbox](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) in the Amazon SNS Developer Guide.
- HTTP: `POST /` with `Action=CreateSMSSandboxPhoneNumber`
- CLI: `aws sns create-sms-sandbox-phone-number`
- boto3: `create_sms_sandbox_phone_number` (client `sns`)
- IAM actions: `sns:CreateSMSSandboxPhoneNumber`

Request (`CreateSMSSandboxPhoneNumberInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PhoneNumber` | string | yes | length 0..20; pattern `^(\+[0-9]{8,}\|[0-9]{0,9})$`; sensitive | The destination phone number to verify. On verification, Amazon SNS adds this phone number to the list of verified phone numbers that you can send SMS messages to. |
| `LanguageCode` | [LanguageCodeString](shapes-1.md#languagecodestring) | no |  | The language to use for sending the OTP. The default value is `en-US`. |

Response (`CreateSMSSandboxPhoneNumberResult`):

(no members)

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`OptedOutException`](shapes-1.md#optedoutexception), [`ThrottledException`](shapes-1.md#throttledexception), [`UserErrorException`](shapes-1.md#usererrorexception)

### `CreateTopic`

- Creates a topic to which notifications can be published. Users can create at most 100,000 standard topics (at most 1,000 FIFO topics). For more information, see [Creating an Amazon SNS topic](https://docs.aws.amazon.com/sns/latest/dg/sns-create-topic.html) in the Amazon SNS Developer Guide. This action is idempotent, so if the requester already owns a topic with the specified name, that topic's ARN is returned without creating a new topic.
- HTTP: `POST /` with `Action=CreateTopic`
- CLI: `aws sns create-topic`
- boto3: `create_topic` (client `sns`)
- IAM actions: `sns:CreateTopic`, `sns:PutDataProtectionPolicy`, `sns:TagResource`, `iam:PassRole`

Request (`CreateTopicInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the topic you want to create.<br>Constraints: Topic names must be made up of only uppercase and lowercase ASCII letters, numbers, underscores, and hyphens, and must be between 1 and 256 characters long.<br>For a FIFO (first-in-first-out) topic, the name must end with the `.fifo` suffix. |
| `Attributes` | map<string, string> | no |  | A map of attributes with their corresponding values.<br>The following lists names, descriptions, and values of the special request parameters that the `CreateTopic` action uses:<br>- `DeliveryPolicy` – The policy that defines how Amazon SNS retries failed deliveries to HTTP/S endpoints.<br>- `DisplayName` – The display name to use for a topic with SMS, `email`, and `email-json` subscriptions. For `email` and `email-json` subscriptions, the display name is used as the sender name for regular notification messages. Subscription confirmation and unsubscribe confirmation emails always use "Amazon Web Services Notifications" as the sender name.<br>- `MaximumMessageSize` – The maximum size, in bytes, of a message that can be published to the topic. Valid values are `1024` to `1048576` (1 MiB). The default is `262144` (256 KiB).<br>A topic with a `MaximumMessageSize` above 256 KiB must have 100 or fewer subscriptions, and each subscription must be an Amazon SQS, Amazon Data Firehose, or Lambda subscription.<br>- `Policy` – The policy that defines who can access your topic. By default, only the topic owner can publish or subscribe to the topic.<br>- `TracingConfig` – Tracing mode of an Amazon SNS topic. By default `TracingConfig` is set to `PassThrough`, and the topic passes through the tracing header it receives from an Amazon SNS publisher to its subscriptions. If set to `Active`, Amazon SNS will vend X-Ray segment data to topic owner account if the sampled flag in the tracing header is true. This is only supported on standard topics.<br>- HTTP<br>- `HTTPSuccessFeedbackRoleArn` – Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an HTTP endpoint.<br>- `HTTPSuccessFeedbackSampleRate` – Indicates percentage of successful messages to sample for an Amazon SNS topic that is subscribed to an HTTP endpoint.<br>- `HTTPFailureFeedbackRoleArn` – Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an HTTP endpoint.<br>- Amazon Data Firehose<br>- `FirehoseSuccessFeedbackRoleArn` – Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an Amazon Data Firehose endpoint.<br>- `FirehoseSuccessFeedbackSampleRate` – Indicates percentage of successful messages to sample for an Amazon SNS topic that is subscribed to an Amazon Data Firehose endpoint.<br>- `FirehoseFailureFeedbackRoleArn` – Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an Amazon Data Firehose endpoint.<br>- Lambda<br>- `LambdaSuccessFeedbackRoleArn` – Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an Lambda endpoint.<br>- `LambdaSuccessFeedbackSampleRate` – Indicates percentage of successful messages to sample for an Amazon SNS topic that is subscribed to an Lambda endpoint.<br>- `LambdaFailureFeedbackRoleArn` – Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an Lambda endpoint.<br>- Platform application endpoint<br>- `ApplicationSuccessFeedbackRoleArn` – Indicates successful message delivery status for an Amazon SNS topic that is subscribed to a platform application endpoint.<br>- `ApplicationSuccessFeedbackSampleRate` – Indicates percentage of successful messages to sample for an Amazon SNS topic that is subscribed to an platform application endpoint.<br>- `ApplicationFailureFeedbackRoleArn` – Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an platform application endpoint.<br>Note:<br>In addition to being able to configure topic attributes for message delivery status of notification messages sent to Amazon SNS application endpoints, you can also configure application attributes for the delivery status of push notification messages sent to push notification services.<br>For example, For more information, see [Using Amazon SNS Application Attributes for Message Delivery Status](https://docs.aws.amazon.com/sns/latest/dg/sns-msg-status.html).<br>- Amazon SQS<br>- `SQSSuccessFeedbackRoleArn` – Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an Amazon SQS endpoint.<br>- `SQSSuccessFeedbackSampleRate` – Indicates percentage of successful messages to sample for an Amazon SNS topic that is subscribed to an Amazon SQS endpoint.<br>- `SQSFailureFeedbackRoleArn` – Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an Amazon SQS endpoint.<br>Note:<br>The \<ENDPOINT>SuccessFeedbackRoleArn and \<ENDPOINT>FailureFeedbackRoleArn attributes are used to give Amazon SNS write access to use CloudWatch Logs on your behalf. The \<ENDPOINT>SuccessFeedbackSampleRate attribute is for specifying the sample rate percentage (0-100) of successfully delivered messages. After you configure the \<ENDPOINT>FailureFeedbackRoleArn attribute, then all failed message deliveries generate CloudWatch Logs.<br>The following attribute applies only to [server-side encryption](https://docs.aws.amazon.com/sns/latest/dg/sns-server-side-encryption.html):<br>- `KmsMasterKeyId` – The ID of an Amazon Web Services managed customer master key (CMK) for Amazon SNS or a custom CMK. For more information, see [Key Terms](https://docs.aws.amazon.com/sns/latest/dg/sns-server-side-encryption.html#sse-key-terms). For more examples, see [KeyId](https://docs.aws.amazon.com/kms/latest/APIReference/API_DescribeKey.html#API_DescribeKey_RequestParameters) in the Key Management Service API Reference.<br>The following attributes apply only to [FIFO topics](https://docs.aws.amazon.com/sns/latest/dg/sns-fifo-topics.html):<br>- `ArchivePolicy` – The policy that sets the retention period for messages stored in the message archive of an Amazon SNS FIFO topic.<br>- `ContentBasedDeduplication` – Enables content-based deduplication for FIFO topics.<br>- By default, `ContentBasedDeduplication` is set to `false`. If you create a FIFO topic and this attribute is `false`, you must specify a value for the `MessageDeduplicationId` parameter for the [Publish](https://docs.aws.amazon.com/sns/latest/api/API_Publish.html) action.<br>- When you set `ContentBasedDeduplication` to `true`, Amazon SNS uses a SHA-256 hash to generate the `MessageDeduplicationId` using the body of the message (but not the attributes of the message).<br>(Optional) To override the generated value, you can specify a value for the `MessageDeduplicationId` parameter for the `Publish` action.<br>- `FifoThroughputScope` – Enables higher throughput for your FIFO topic by adjusting the scope of deduplication. This attribute has two possible values:<br>- `Topic` – The scope of message deduplication is across the entire topic. This is the default value and maintains existing behavior, with a maximum throughput of 3000 messages per second or 20MB per second, whichever comes first.<br>- `MessageGroup` – The scope of deduplication is within each individual message group, which enables higher throughput per topic subject to regional quotas. For more information on quotas or to request an increase, see [Amazon SNS service quotas](https://docs.aws.amazon.com/general/latest/gr/sns.html) in the Amazon Web Services General Reference. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of tags to add to a new topic.<br>Note:<br>To be able to tag a topic on creation, you must have the `sns:CreateTopic` and `sns:TagResource` permissions. |
| `DataProtectionPolicy` | string | no |  | Important:<br>Amazon SNS message data protection is no longer available to new customers. For more information and guidance on alternatives, see [Amazon SNS message data protection availability change](https://docs.aws.amazon.com/sns/latest/dg/sns-message-data-protection-availability-change.html).<br>The body of the policy document you want to use for this topic.<br>You can only add one policy per topic.<br>The policy must be in JSON string format.<br>Length Constraints: Maximum length of 30,720. |

Response (`CreateTopicResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TopicArn` | string |  | The Amazon Resource Name (ARN) assigned to the created topic. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`ConcurrentAccessException`](shapes-1.md#concurrentaccessexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSecurityException`](shapes-1.md#invalidsecurityexception), [`StaleTagException`](shapes-1.md#staletagexception), [`TagLimitExceededException`](shapes-1.md#taglimitexceededexception), [`TagPolicyException`](shapes-1.md#tagpolicyexception), [`TopicLimitExceededException`](shapes-1.md#topiclimitexceededexception)

### `DeleteEndpoint`

- Deletes the endpoint for a device and mobile app from Amazon SNS. This action is idempotent. For more information, see [Using Amazon SNS Mobile Push Notifications](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePush.html).<br>When you delete an endpoint that is also subscribed to a topic, then you must also unsubscribe the endpoint from the topic.
- HTTP: `POST /` with `Action=DeleteEndpoint`
- CLI: `aws sns delete-endpoint`
- boto3: `delete_endpoint` (client `sns`)
- IAM actions: `sns:DeleteEndpoint`

Request (`DeleteEndpointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes |  | `EndpointArn` of endpoint to delete. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `DeletePlatformApplication`

- Deletes a platform application object for one of the supported push notification services, such as APNS and GCM (Firebase Cloud Messaging). For more information, see [Using Amazon SNS Mobile Push Notifications](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePush.html).
- HTTP: `POST /` with `Action=DeletePlatformApplication`
- CLI: `aws sns delete-platform-application`
- boto3: `delete_platform_application` (client `sns`)
- IAM actions: `sns:DeletePlatformApplication`

Request (`DeletePlatformApplicationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformApplicationArn` | string | yes |  | `PlatformApplicationArn` of platform application object to delete. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `DeleteSMSSandboxPhoneNumber`

- Deletes an Amazon Web Services account's verified or pending phone number from the SMS sandbox.<br>When you start using Amazon SNS to send SMS messages, your Amazon Web Services account is in the SMS sandbox. The SMS sandbox provides a safe environment for you to try Amazon SNS features without risking your reputation as an SMS sender. While your Amazon Web Services account is in the SMS sandbox, you can use all of the features of Amazon SNS. However, you can send SMS messages only to verified destination phone numbers. For more information, including how to move out of the sandbox to send messages without restrictions, see [SMS sandbox](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) in the Amazon SNS Developer Guide.
- HTTP: `POST /` with `Action=DeleteSMSSandboxPhoneNumber`
- CLI: `aws sns delete-sms-sandbox-phone-number`
- boto3: `delete_sms_sandbox_phone_number` (client `sns`)
- IAM actions: `sns:DeleteSMSSandboxPhoneNumber`

Request (`DeleteSMSSandboxPhoneNumberInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PhoneNumber` | string | yes | length 0..20; pattern `^(\+[0-9]{8,}\|[0-9]{0,9})$`; sensitive | The destination phone number to delete. |

Response (`DeleteSMSSandboxPhoneNumberResult`):

(no members)

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception), [`UserErrorException`](shapes-1.md#usererrorexception)

### `DeleteTopic`

- Deletes a topic and all its subscriptions. Deleting a topic might prevent some messages previously sent to the topic from being delivered to subscribers. This action is idempotent, so deleting a topic that does not exist does not result in an error.
- HTTP: `POST /` with `Action=DeleteTopic`
- CLI: `aws sns delete-topic`
- boto3: `delete_topic` (client `sns`)
- IAM actions: `sns:DeleteTopic`

Request (`DeleteTopicInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The ARN of the topic you want to delete. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`ConcurrentAccessException`](shapes-1.md#concurrentaccessexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`StaleTagException`](shapes-1.md#staletagexception), [`TagPolicyException`](shapes-1.md#tagpolicyexception)

### `GetDataProtectionPolicy`

- Important:<br>Amazon SNS message data protection is no longer available to new customers. For more information and guidance on alternatives, see [Amazon SNS message data protection availability change](https://docs.aws.amazon.com/sns/latest/dg/sns-message-data-protection-availability-change.html).<br>Retrieves the specified inline `DataProtectionPolicy` document that is stored in the specified Amazon SNS topic.
- HTTP: `POST /` with `Action=GetDataProtectionPolicy`
- CLI: `aws sns get-data-protection-policy`
- boto3: `get_data_protection_policy` (client `sns`)
- IAM actions: `sns:GetDataProtectionPolicy`

Request (`GetDataProtectionPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The ARN of the topic whose `DataProtectionPolicy` you want to get.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response (`GetDataProtectionPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataProtectionPolicy` | string |  | Retrieves the `DataProtectionPolicy` in JSON string format. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSecurityException`](shapes-1.md#invalidsecurityexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetEndpointAttributes`

- Retrieves the endpoint attributes for a device on one of the supported push notification services, such as GCM (Firebase Cloud Messaging) and APNS. For more information, see [Using Amazon SNS Mobile Push Notifications](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePush.html).
- HTTP: `POST /` with `Action=GetEndpointAttributes`
- CLI: `aws sns get-endpoint-attributes`
- boto3: `get_endpoint_attributes` (client `sns`)
- IAM actions: `sns:GetEndpointAttributes`

Request (`GetEndpointAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes |  | `EndpointArn` for `GetEndpointAttributes` input. |

Response (`GetEndpointAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | map<string, string> |  | Attributes include the following:<br>- `CustomUserData` – arbitrary user data to associate with the endpoint. Amazon SNS does not use this data. The data must be in UTF-8 format and less than 2KB.<br>- `Enabled` – flag that enables/disables delivery to the endpoint. Amazon SNS will set this to false when a notification service indicates to Amazon SNS that the endpoint is invalid. Users can set it back to true, typically after updating Token.<br>- `Token` – device token, also referred to as a registration id, for an app and mobile device. This is returned from the notification service when an app and mobile device are registered with the notification service.<br>Note:<br>The device token for the iOS platform is returned in lowercase. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetPlatformApplicationAttributes`

- Retrieves the attributes of the platform application object for the supported push notification services, such as APNS and GCM (Firebase Cloud Messaging). For more information, see [Using Amazon SNS Mobile Push Notifications](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePush.html).
- HTTP: `POST /` with `Action=GetPlatformApplicationAttributes`
- CLI: `aws sns get-platform-application-attributes`
- boto3: `get_platform_application_attributes` (client `sns`)
- IAM actions: `sns:GetPlatformApplicationAttributes`

Request (`GetPlatformApplicationAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformApplicationArn` | string | yes |  | `PlatformApplicationArn` for GetPlatformApplicationAttributesInput. |

Response (`GetPlatformApplicationAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | map<string, string> |  | Attributes include the following:<br>- `AppleCertificateExpiryDate` – The expiry date of the SSL certificate used to configure certificate-based authentication.<br>- `ApplePlatformTeamID` – The Apple developer account ID used to configure token-based authentication.<br>- `ApplePlatformBundleID` – The app identifier used to configure token-based authentication.<br>- `AuthenticationMethod` – Returns the credential type used when sending push notifications from application to APNS/APNS_Sandbox, or application to GCM.<br>- APNS – Returns the token or certificate.<br>- GCM – Returns the token or key.<br>- `EventEndpointCreated` – Topic ARN to which EndpointCreated event notifications should be sent.<br>- `EventEndpointDeleted` – Topic ARN to which EndpointDeleted event notifications should be sent.<br>- `EventEndpointUpdated` – Topic ARN to which EndpointUpdate event notifications should be sent.<br>- `EventDeliveryFailure` – Topic ARN to which DeliveryFailure event notifications should be sent upon Direct Publish delivery failure (permanent) to one of the application's endpoints. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetSMSAttributes`

- Returns the settings for sending SMS messages from your Amazon Web Services account.<br>These settings are set with the `SetSMSAttributes` action.
- HTTP: `POST /` with `Action=GetSMSAttributes`
- CLI: `aws sns get-sms-attributes`
- boto3: `get_sms_attributes` (client `sns`)
- IAM actions: `sns:GetSMSAttributes`

Request (`GetSMSAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributes` | list<string> | no |  | A list of the individual attribute names, such as `MonthlySpendLimit`, for which you want values.<br>For all attribute names, see [SetSMSAttributes](https://docs.aws.amazon.com/sns/latest/api/API_SetSMSAttributes.html).<br>If you don't use this parameter, Amazon SNS returns all SMS attributes. |

Response (`GetSMSAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `attributes` | map<string, string> |  | The SMS attribute names and their values. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetSMSSandboxAccountStatus`

- Retrieves the SMS sandbox status for the calling Amazon Web Services account in the target Amazon Web Services Region.<br>When you start using Amazon SNS to send SMS messages, your Amazon Web Services account is in the SMS sandbox. The SMS sandbox provides a safe environment for you to try Amazon SNS features without risking your reputation as an SMS sender. While your Amazon Web Services account is in the SMS sandbox, you can use all of the features of Amazon SNS. However, you can send SMS messages only to verified destination phone numbers. For more information, including how to move out of the sandbox to send messages without restrictions, see [SMS sandbox](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) in the Amazon SNS Developer Guide.
- HTTP: `POST /` with `Action=GetSMSSandboxAccountStatus`
- CLI: `aws sns get-sms-sandbox-account-status`
- boto3: `get_sms_sandbox_account_status` (client `sns`)
- IAM actions: `sns:GetSMSSandboxAccountStatus`

Request (`GetSMSSandboxAccountStatusInput`):

(no members)

Response (`GetSMSSandboxAccountStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IsInSandbox` | boolean | model default `false` | Indicates whether the calling Amazon Web Services account is in the SMS sandbox. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetSubscriptionAttributes`

- Returns all of the properties of a subscription.
- HTTP: `POST /` with `Action=GetSubscriptionAttributes`
- CLI: `aws sns get-subscription-attributes`
- boto3: `get_subscription_attributes` (client `sns`)
- IAM actions: `sns:GetSubscriptionAttributes`

Request (`GetSubscriptionAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionArn` | string | yes |  | The ARN of the subscription whose properties you want to get. |

Response (`GetSubscriptionAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | map<string, string> |  | A map of the subscription's attributes. Attributes in this map include the following:<br>- `ConfirmationWasAuthenticated` – `true` if the subscription confirmation request was authenticated.<br>- `DeliveryPolicy` – The JSON serialization of the subscription's delivery policy.<br>- `EffectiveDeliveryPolicy` – The JSON serialization of the effective delivery policy that takes into account the topic delivery policy and account system defaults.<br>- `FilterPolicy` – The filter policy JSON that is assigned to the subscription. For more information, see [Amazon SNS Message Filtering](https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html) in the Amazon SNS Developer Guide.<br>- `FilterPolicyScope` – This attribute lets you choose the filtering scope by using one of the following string value types:<br>- `MessageAttributes` (default) – The filter is applied on the message attributes.<br>- `MessageBody` – The filter is applied on the message body.<br>- `Owner` – The Amazon Web Services account ID of the subscription's owner.<br>- `PendingConfirmation` – `true` if the subscription hasn't been confirmed. To confirm a pending subscription, call the `ConfirmSubscription` action with a confirmation token.<br>- `RawMessageDelivery` – `true` if raw message delivery is enabled for the subscription. Raw messages are free of JSON formatting and can be sent to HTTP/S and Amazon SQS endpoints.<br>- `RedrivePolicy` – When specified, sends undeliverable messages to the specified Amazon SQS dead-letter queue. Messages that can't be delivered due to client errors (for example, when the subscribed endpoint is unreachable) or server errors (for example, when the service that powers the subscribed endpoint becomes unavailable) are held in the dead-letter queue for further analysis or reprocessing.<br>- `SubscriptionArn` – The subscription's ARN.<br>- `TopicArn` – The topic ARN that the subscription is associated with.<br>The following attribute applies only to Amazon Data Firehose delivery stream subscriptions:<br>- `SubscriptionRoleArn` – The ARN of the IAM role that has the following:<br>- Permission to write to the Firehose delivery stream<br>- Amazon SNS listed as a trusted entity<br>Specifying a valid ARN for this attribute is required for Firehose delivery stream subscriptions. For more information, see [Fanout to Firehose delivery streams](https://docs.aws.amazon.com/sns/latest/dg/sns-firehose-as-subscriber.html) in the Amazon SNS Developer Guide. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetTopicAttributes`

- Returns all of the properties of a topic. Topic properties returned might differ based on the authorization of the user.
- HTTP: `POST /` with `Action=GetTopicAttributes`
- CLI: `aws sns get-topic-attributes`
- boto3: `get_topic_attributes` (client `sns`)
- IAM actions: `sns:GetTopicAttributes`

Request (`GetTopicAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The ARN of the topic whose properties you want to get. |

Response (`GetTopicAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | map<string, string> |  | A map of the topic's attributes. Attributes in this map include the following:<br>- `DeliveryPolicy` – The JSON serialization of the topic's delivery policy.<br>- `DisplayName` – The human-readable name used in the `From` field for notifications to `email` and `email-json` endpoints. For subscription confirmation and unsubscribe confirmation emails, the sender name is always "Amazon Web Services Notifications" regardless of this attribute.<br>- `EffectiveDeliveryPolicy` – The JSON serialization of the effective delivery policy, taking system defaults into account.<br>- `MaximumMessageSize` – The maximum size, in bytes, of a message that can be published to the topic. Amazon SNS returns this attribute only if you explicitly set it. If Amazon SNS doesn't return it, the topic uses the default of `262144` (256 KiB).<br>- `Owner` – The Amazon Web Services account ID of the topic's owner.<br>- `Policy` – The JSON serialization of the topic's access control policy.<br>- `SignatureVersion` – The signature version corresponds to the hashing algorithm used while creating the signature of the notifications, subscription confirmations, or unsubscribe confirmation messages sent by Amazon SNS.<br>- By default, `SignatureVersion` is set to 1. The signature is a Base64-encoded SHA1withRSA signature.<br>- When you set `SignatureVersion` to 2. Amazon SNS uses a Base64-encoded SHA256withRSA signature.<br>Note:<br>If the API response does not include the `SignatureVersion` attribute, it means that the `SignatureVersion` for the topic has value 1.<br>- `SubscriptionsConfirmed` – The number of confirmed subscriptions for the topic.<br>- `SubscriptionsDeleted` – The number of deleted subscriptions for the topic.<br>- `SubscriptionsPending` – The number of subscriptions pending confirmation for the topic.<br>- `TopicArn` – The topic's ARN.<br>- `TracingConfig` – Tracing mode of an Amazon SNS topic. By default `TracingConfig` is set to `PassThrough`, and the topic passes through the tracing header it receives from an Amazon SNS publisher to its subscriptions. If set to `Active`, Amazon SNS will vend X-Ray segment data to topic owner account if the sampled flag in the tracing header is true. This is only supported on standard topics.<br>The following attribute applies only to [server-side-encryption](https://docs.aws.amazon.com/sns/latest/dg/sns-server-side-encryption.html):<br>- `KmsMasterKeyId` - The ID of an Amazon Web Services managed customer master key (CMK) for Amazon SNS or a custom CMK. For more information, see [Key Terms](https://docs.aws.amazon.com/sns/latest/dg/sns-server-side-encryption.html#sse-key-terms). For more examples, see [KeyId](https://docs.aws.amazon.com/kms/latest/APIReference/API_DescribeKey.html#API_DescribeKey_RequestParameters) in the Key Management Service API Reference.<br>The following attributes apply only to [FIFO topics](https://docs.aws.amazon.com/sns/latest/dg/sns-fifo-topics.html):<br>- `ArchivePolicy` – The policy that sets the retention period for messages stored in the message archive of an Amazon SNS FIFO topic.<br>- `BeginningArchiveTime` – The earliest starting point at which a message in the topic’s archive can be replayed from. This point in time is based on the configured message retention period set by the topic’s message archiving policy.<br>- `ContentBasedDeduplication` – Enables content-based deduplication for FIFO topics.<br>- By default, `ContentBasedDeduplication` is set to `false`. If you create a FIFO topic and this attribute is `false`, you must specify a value for the `MessageDeduplicationId` parameter for the [Publish](https://docs.aws.amazon.com/sns/latest/api/API_Publish.html) action.<br>- When you set `ContentBasedDeduplication` to `true`, Amazon SNS uses a SHA-256 hash to generate the `MessageDeduplicationId` using the body of the message (but not the attributes of the message).<br>(Optional) To override the generated value, you can specify a value for the `MessageDeduplicationId` parameter for the `Publish` action.<br>- `FifoTopic` – When this is set to `true`, a FIFO topic is created. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSecurityException`](shapes-1.md#invalidsecurityexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListEndpointsByPlatformApplication`

- Lists the endpoints and endpoint attributes for devices in a supported push notification service, such as GCM (Firebase Cloud Messaging) and APNS. The results for `ListEndpointsByPlatformApplication` are paginated and return a limited list of endpoints, up to 100. If additional records are available after the first page results, then a NextToken string will be returned. To receive the next page, you call `ListEndpointsByPlatformApplication` again using the NextToken string received from the previous call. When there are no more records to return, NextToken will be null. For more information, see [Using Amazon SNS Mobile Push Notifications](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePush.html).<br>This action is throttled at 30 transactions per second (TPS).
- HTTP: `POST /` with `Action=ListEndpointsByPlatformApplication`
- CLI: `aws sns list-endpoints-by-platform-application`
- boto3: `list_endpoints_by_platform_application` (client `sns`)
- IAM actions: `sns:ListEndpointsByPlatformApplication`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Endpoints`

Request (`ListEndpointsByPlatformApplicationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformApplicationArn` | string | yes |  | `PlatformApplicationArn` for `ListEndpointsByPlatformApplicationInput` action. |
| `NextToken` | string | no |  | `NextToken` string is used when calling `ListEndpointsByPlatformApplication` action to retrieve additional records that are available after the first page results. |

Response (`ListEndpointsByPlatformApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Endpoints` | list<[Endpoint](shapes-1.md#endpoint)> |  | Endpoints returned for `ListEndpointsByPlatformApplication` action. |
| `NextToken` | string |  | `NextToken` string is returned when calling `ListEndpointsByPlatformApplication` action if additional records are available after the first page results. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListOriginationNumbers`

- Lists the calling Amazon Web Services account's dedicated origination numbers and their metadata. For more information about origination numbers, see [Origination numbers](https://docs.aws.amazon.com/sns/latest/dg/channels-sms-originating-identities-origination-numbers.html) in the Amazon SNS Developer Guide.
- HTTP: `POST /` with `Action=ListOriginationNumbers`
- CLI: `aws sns list-origination-numbers`
- boto3: `list_origination_numbers` (client `sns`)
- IAM actions: `sns:ListOriginationNumbers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PhoneNumbers`, pageSize `MaxResults`

Request (`ListOriginationNumbersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | Token that the previous `ListOriginationNumbers` request returns. |
| `MaxResults` | integer | no | range 1..30 | The maximum number of origination numbers to return. |

Response (`ListOriginationNumbersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | A `NextToken` string is returned when you call the `ListOriginationNumbers` operation if additional pages of records are available. |
| `PhoneNumbers` | list<[PhoneNumberInformation](shapes-1.md#phonenumberinformation)> |  | A list of the calling account's verified and pending origination numbers. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPhoneNumbersOptedOut`

- Returns a list of phone numbers that are opted out, meaning you cannot send SMS messages to them.<br>The results for `ListPhoneNumbersOptedOut` are paginated, and each page returns up to 100 phone numbers. If additional phone numbers are available after the first page of results, then a `NextToken` string will be returned. To receive the next page, you call `ListPhoneNumbersOptedOut` again using the `NextToken` string received from the previous call. When there are no more records to return, `NextToken` will be null.
- HTTP: `POST /` with `Action=ListPhoneNumbersOptedOut`
- CLI: `aws sns list-phone-numbers-opted-out`
- boto3: `list_phone_numbers_opted_out` (client `sns`)
- IAM actions: `sns:ListPhoneNumbersOptedOut`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `phoneNumbers`

Request (`ListPhoneNumbersOptedOutInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | A `NextToken` string is used when you call the `ListPhoneNumbersOptedOut` action to retrieve additional records that are available after the first page of results. |

Response (`ListPhoneNumbersOptedOutResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `phoneNumbers` | list<string> |  | A list of phone numbers that are opted out of receiving SMS messages. The list is paginated, and each page can contain up to 100 phone numbers. |
| `nextToken` | string |  | A `NextToken` string is returned when you call the `ListPhoneNumbersOptedOut` action if additional records are available after the first page of results. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `ListPlatformApplications`

- Lists the platform application objects for the supported push notification services, such as APNS and GCM (Firebase Cloud Messaging). The results for `ListPlatformApplications` are paginated and return a limited list of applications, up to 100. If additional records are available after the first page results, then a NextToken string will be returned. To receive the next page, you call `ListPlatformApplications` using the NextToken string received from the previous call. When there are no more records to return, `NextToken` will be null. For more information, see [Using Amazon SNS Mobile Push Notifications](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePush.html).<br>This action is throttled at 15 transactions per second (TPS).
- HTTP: `POST /` with `Action=ListPlatformApplications`
- CLI: `aws sns list-platform-applications`
- boto3: `list_platform_applications` (client `sns`)
- IAM actions: `sns:ListPlatformApplications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PlatformApplications`

Request (`ListPlatformApplicationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | `NextToken` string is used when calling `ListPlatformApplications` action to retrieve additional records that are available after the first page results. |

Response (`ListPlatformApplicationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PlatformApplications` | list<[PlatformApplication](shapes-1.md#platformapplication)> |  | Platform applications returned when calling `ListPlatformApplications` action. |
| `NextToken` | string |  | `NextToken` string is returned when calling `ListPlatformApplications` action if additional records are available after the first page results. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `ListSMSSandboxPhoneNumbers`

- Lists the calling Amazon Web Services account's current verified and pending destination phone numbers in the SMS sandbox.<br>When you start using Amazon SNS to send SMS messages, your Amazon Web Services account is in the SMS sandbox. The SMS sandbox provides a safe environment for you to try Amazon SNS features without risking your reputation as an SMS sender. While your Amazon Web Services account is in the SMS sandbox, you can use all of the features of Amazon SNS. However, you can send SMS messages only to verified destination phone numbers. For more information, including how to move out of the sandbox to send messages without restrictions, see [SMS sandbox](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) in the Amazon SNS Developer Guide.
- HTTP: `POST /` with `Action=ListSMSSandboxPhoneNumbers`
- CLI: `aws sns list-sms-sandbox-phone-numbers`
- boto3: `list_sms_sandbox_phone_numbers` (client `sns`)
- IAM actions: `sns:ListSMSSandboxPhoneNumbers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PhoneNumbers`, pageSize `MaxResults`

Request (`ListSMSSandboxPhoneNumbersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | Token that the previous `ListSMSSandboxPhoneNumbersInput` request returns. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of phone numbers to return. |

Response (`ListSMSSandboxPhoneNumbersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PhoneNumbers` | list<[SMSSandboxPhoneNumber](shapes-1.md#smssandboxphonenumber)> |  | A list of the calling account's pending and verified phone numbers. |
| `NextToken` | string |  | A `NextToken` string is returned when you call the `ListSMSSandboxPhoneNumbersInput` operation if additional pages of records are available. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `ListSubscriptions`

- Returns a list of the requester's subscriptions. Each call returns a limited list of subscriptions, up to 100. If there are more subscriptions, a `NextToken` is also returned. Use the `NextToken` parameter in a new `ListSubscriptions` call to get further results.<br>This action is throttled at 30 transactions per second (TPS).
- HTTP: `POST /` with `Action=ListSubscriptions`
- CLI: `aws sns list-subscriptions`
- boto3: `list_subscriptions` (client `sns`)
- IAM actions: `sns:ListSubscriptions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Subscriptions`

Request (`ListSubscriptionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | Token returned by the previous `ListSubscriptions` request. |

Response (`ListSubscriptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Subscriptions` | list<[Subscription](shapes-1.md#subscription)> |  | A list of subscriptions. |
| `NextToken` | string |  | Token to pass along to the next `ListSubscriptions` request. This element is returned if there are more subscriptions to retrieve. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `ListSubscriptionsByTopic`

- Returns a list of the subscriptions to a specific topic. Each call returns a limited list of subscriptions, up to 100. If there are more subscriptions, a `NextToken` is also returned. Use the `NextToken` parameter in a new `ListSubscriptionsByTopic` call to get further results.<br>This action is throttled at 30 transactions per second (TPS).
- HTTP: `POST /` with `Action=ListSubscriptionsByTopic`
- CLI: `aws sns list-subscriptions-by-topic`
- boto3: `list_subscriptions_by_topic` (client `sns`)
- IAM actions: `sns:ListSubscriptionsByTopic`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Subscriptions`

Request (`ListSubscriptionsByTopicInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The ARN of the topic for which you wish to find subscriptions. |
| `NextToken` | string | no |  | Token returned by the previous `ListSubscriptionsByTopic` request. |

Response (`ListSubscriptionsByTopicResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Subscriptions` | list<[Subscription](shapes-1.md#subscription)> |  | A list of subscriptions. |
| `NextToken` | string |  | Token to pass along to the next `ListSubscriptionsByTopic` request. This element is returned if there are more subscriptions to retrieve. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListTagsForResource`

- List all tags added to the specified Amazon SNS topic. For an overview, see [Amazon SNS Tags](https://docs.aws.amazon.com/sns/latest/dg/sns-tags.html) in the Amazon Simple Notification Service Developer Guide.
- HTTP: `POST /` with `Action=ListTagsForResource`
- CLI: `aws sns list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `sns`)
- IAM actions: `sns:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The ARN of the topic for which to list tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | The tags associated with the specified topic. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`ConcurrentAccessException`](shapes-1.md#concurrentaccessexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagPolicyException`](shapes-1.md#tagpolicyexception)

### `ListTopics`

- Returns a list of the requester's topics. Each call returns a limited list of topics, up to 100. If there are more topics, a `NextToken` is also returned. Use the `NextToken` parameter in a new `ListTopics` call to get further results.<br>This action is throttled at 30 transactions per second (TPS).
- HTTP: `POST /` with `Action=ListTopics`
- CLI: `aws sns list-topics`
- boto3: `list_topics` (client `sns`)
- IAM actions: `sns:ListTopics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Topics`

Request (`ListTopicsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | Token returned by the previous `ListTopics` request. |

Response (`ListTopicsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Topics` | list<[Topic](shapes-1.md#topic)> |  | A list of topic ARNs. |
| `NextToken` | string |  | Token to pass along to the next `ListTopics` request. This element is returned if there are additional topics to retrieve. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `OptInPhoneNumber`

- Use this request to opt in a phone number that is opted out, which enables you to resume sending SMS messages to the number.<br>You can opt in a phone number only once every 30 days.
- HTTP: `POST /` with `Action=OptInPhoneNumber`
- CLI: `aws sns opt-in-phone-number`
- boto3: `opt_in_phone_number` (client `sns`)
- IAM actions: `sns:OptInPhoneNumber`

Request (`OptInPhoneNumberInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `phoneNumber` | string | yes | sensitive | The phone number to opt in. Use E.164 format. |

Response (`OptInPhoneNumberResponse`):

(no members)

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `Publish`

- Sends a message to an Amazon SNS topic, a text message (SMS message) directly to a phone number, or a message to a mobile platform endpoint (when you specify the `TargetArn`).<br>If you send a message to a topic, Amazon SNS delivers the message to each endpoint that is subscribed to the topic. The format of the message depends on the notification protocol for each subscribed endpoint.<br>When a `messageId` is returned, the message is saved and Amazon SNS immediately delivers it to subscribers.<br>To use the `Publish` action for publishing a message to a mobile endpoint, such as an app on a Kindle device or mobile phone, you must specify the EndpointArn for the TargetArn parameter. The EndpointArn is returned when making a call with the `CreatePlatformEndpoint` action.<br>For more information about formatting messages, see [Send Custom Platform-Specific Payloads in Messages to Mobile Devices](https://docs.aws.amazon.com/sns/latest/dg/mobile-push-send-custommessage.html).<br>Important:<br>You can publish messages only to topics and endpoints in the same Amazon Web Services Region.
- HTTP: `POST /` with `Action=Publish`
- CLI: `aws sns publish`
- boto3: `publish` (client `sns`)
- IAM actions: `sns:Publish`

Request (`PublishInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | no |  | The topic you want to publish to.<br>If you don't specify a value for the `TopicArn` parameter, you must specify a value for the `PhoneNumber` or `TargetArn` parameters. |
| `TargetArn` | string | no |  | If you don't specify a value for the `TargetArn` parameter, you must specify a value for the `PhoneNumber` or `TopicArn` parameters. |
| `PhoneNumber` | string | no | sensitive | The phone number to which you want to deliver an SMS message. Use E.164 format.<br>If you don't specify a value for the `PhoneNumber` parameter, you must specify a value for the `TargetArn` or `TopicArn` parameters. |
| `Message` | string | yes |  | The message you want to send.<br>If you are publishing to a topic and you want to send the same message to all transport protocols, include the text of the message as a String value. If you want to send different messages for each transport protocol, set the value of the `MessageStructure` parameter to `json` and use a JSON object for the `Message` parameter.<br>Constraints:<br>- With the exception of SMS, messages must be UTF-8 encoded strings. By default, a message can be at most 256 KiB in size (262,144 bytes, not 262,144 characters).<br>When you publish to a topic, the maximum size is determined by the topic's `MaximumMessageSize` attribute, which supports values up to 1 MiB (1,048,576 bytes). Amazon SNS validates the combined size of the message body and message attributes against this value and returns an `InvalidParameter` error if the limit is exceeded.<br>For more information, see [Large message payloads](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html) in the Amazon SNS Developer Guide.<br>- For SMS, each message can contain up to 140 characters. This character limit depends on the encoding schema. For example, an SMS message can contain 160 GSM characters, 140 ASCII characters, or 70 UCS-2 characters.<br>If you publish a message that exceeds this size limit, Amazon SNS sends the message as multiple messages, each fitting within the size limit. Messages aren't truncated mid-word but are cut off at whole-word boundaries.<br>The total size limit for a single SMS `Publish` action is 1,600 characters.<br>JSON-specific constraints:<br>- Keys in the JSON object that correspond to supported transport protocols must have simple JSON string values.<br>- The values will be parsed (unescaped) before they are used in outgoing messages.<br>- Outbound notifications are JSON encoded (meaning that the characters will be reescaped for sending).<br>- Values have a minimum length of 0 (the empty string, "", is allowed).<br>- Values have a maximum length bounded by the overall message size (so, including multiple protocols may limit message sizes).<br>- Non-string values will cause the key to be ignored.<br>- Keys that do not correspond to supported transport protocols are ignored.<br>- Duplicate keys are not allowed.<br>- Failure to parse or validate any key or value in the message will cause the `Publish` call to return an error (no partial delivery). |
| `Subject` | string | no |  | Optional parameter to be used as the "Subject" line when the message is delivered to email endpoints. This field will also be included, if present, in the standard JSON messages delivered to other endpoints.<br>Constraints: Subjects must be UTF-8 text with no line breaks or control characters, and less than 100 characters long. |
| `MessageStructure` | string | no |  | Set `MessageStructure` to `json` if you want to send a different message for each protocol. For example, using one publish action, you can send a short message to your SMS subscribers and a longer message to your email subscribers. If you set `MessageStructure` to `json`, the value of the `Message` parameter must:<br>- be a syntactically valid JSON object; and<br>- contain at least a top-level JSON key of "default" with a value that is a string.<br>You can define other top-level keys that define the message you want to send to a specific transport protocol (e.g., "http").<br>Valid value: `json` |
| `MessageAttributes` | map<string, [MessageAttributeValue](shapes-1.md#messageattributevalue)> | no |  | Message attributes for Publish action. |
| `MessageDeduplicationId` | string | no |  | - This parameter applies only to FIFO (first-in-first-out) topics. The `MessageDeduplicationId` can contain up to 128 alphanumeric characters `(a-z, A-Z, 0-9)` and punctuation `` (!"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~) ``.<br>- Every message must have a unique `MessageDeduplicationId`, which is a token used for deduplication of sent messages within the 5 minute minimum deduplication interval.<br>- The scope of deduplication depends on the `FifoThroughputScope` attribute, when set to `Topic` the message deduplication scope is across the entire topic, when set to `MessageGroup` the message deduplication scope is within each individual message group.<br>- If a message with a particular `MessageDeduplicationId` is sent successfully, subsequent messages within the deduplication scope and interval, with the same `MessageDeduplicationId`, are accepted successfully but aren't delivered.<br>- Every message must have a unique `MessageDeduplicationId`:<br>- You may provide a `MessageDeduplicationId` explicitly.<br>- If you aren't able to provide a `MessageDeduplicationId` and you enable `ContentBasedDeduplication` for your topic, Amazon SNS uses a SHA-256 hash to generate the `MessageDeduplicationId` using the body of the message (but not the attributes of the message).<br>- If you don't provide a `MessageDeduplicationId` and the topic doesn't have `ContentBasedDeduplication` set, the action fails with an error.<br>- If the topic has a `ContentBasedDeduplication` set, your `MessageDeduplicationId` overrides the generated one.<br>- When `ContentBasedDeduplication` is in effect, messages with identical content sent within the deduplication scope and interval are treated as duplicates and only one copy of the message is delivered.<br>- If you send one message with `ContentBasedDeduplication` enabled, and then another message with a `MessageDeduplicationId` that is the same as the one generated for the first `MessageDeduplicationId`, the two messages are treated as duplicates, within the deduplication scope and interval, and only one copy of the message is delivered. |
| `MessageGroupId` | string | no |  | The `MessageGroupId` can contain up to 128 alphanumeric characters `(a-z, A-Z, 0-9)` and punctuation `` (!"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~) ``.<br>For FIFO topics: The `MessageGroupId` is a tag that specifies that a message belongs to a specific message group. Messages that belong to the same message group are processed in a FIFO manner (however, messages in different message groups might be processed out of order). Every message must include a `MessageGroupId`.<br>For standard topics: The `MessageGroupId` is optional and is forwarded only to Amazon SQS standard subscriptions to activate [fair queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fair-queues.html). The `MessageGroupId` is not used for, or sent to, any other endpoint types. When provided, the same validation rules apply as for FIFO topics. |

Response (`PublishResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MessageId` | string |  | Unique identifier assigned to the published message.<br>Length Constraint: Maximum 100 characters |
| `SequenceNumber` | string |  | This response element applies only to FIFO (first-in-first-out) topics.<br>The sequence number is a large, non-consecutive number that Amazon SNS assigns to each message. The length of `SequenceNumber` is 128 bits. `SequenceNumber` continues to increase for each `MessageGroupId`. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`EndpointDisabledException`](shapes-1.md#endpointdisabledexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidSecurityException`](shapes-1.md#invalidsecurityexception), [`KMSAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-1.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-1.md#kmsnotfoundexception), [`KMSOptInRequired`](shapes-1.md#kmsoptinrequired), [`KMSThrottlingException`](shapes-1.md#kmsthrottlingexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`PlatformApplicationDisabledException`](shapes-1.md#platformapplicationdisabledexception), [`ValidationException`](shapes-1.md#validationexception)

### `PublishBatch`

- Publishes up to 10 messages to the specified topic in a single batch. This is a batch version of the `Publish` API. If you try to send more than 10 messages in a single batch request, you will receive a `TooManyEntriesInBatchRequest` exception.<br>For FIFO topics, multiple messages within a single batch are published in the order they are sent, and messages are deduplicated within the batch and across batches for five minutes.<br>The result of publishing each message is reported individually in the response. Because the batch request can result in a combination of successful and unsuccessful actions, you should check for batch errors even when the call returns an HTTP status code of 200.<br>By default, the maximum allowed individual message size and the maximum total payload size (the sum of the individual lengths of all of the batched messages) are both 256 KiB (262,144 bytes). To publish larger batches, set the topic's `MaximumMessageSize` attribute, which supports values up to 1 MiB (1,048,576 bytes). The combined size of all messages in the batch, including each message's body and attributes, must not exceed the topic's `MaximumMessageSize`.<br>For more information, see [Large message payloads](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html) in the Amazon SNS Developer Guide.<br>Important:<br>The `PublishBatch` API can send up to 10 messages at a time. If you attempt to send more than 10 messages in one request, you will encounter a `TooManyEntriesInBatchRequest` exception. In such cases, split your messages into multiple requests, each containing no more than 10 messages.<br>Some actions take lists of parameters. These lists are specified using the `param.n` notation. Values of `n` are integers starting from 1. For example, a parameter list with two elements looks like this:<br>`&AttributeName.1=first`<br>`&AttributeName.2=second`<br>If you send a batch message to a topic, Amazon SNS publishes the batch message to each endpoint that is subscribed to the topic. The format of the batch message depends on the notification protocol for each subscribed endpoint.<br>When a `messageId` is returned, the batch message is saved, and Amazon SNS immediately delivers the message to subscribers.
- HTTP: `POST /` with `Action=PublishBatch`
- CLI: `aws sns publish-batch`
- boto3: `publish_batch` (client `sns`)
- IAM actions: `sns:Publish`

Request (`PublishBatchInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The Amazon resource name (ARN) of the topic you want to batch publish to. |
| `PublishBatchRequestEntries` | list<[PublishBatchRequestEntry](shapes-1.md#publishbatchrequestentry)> | yes |  | A list of `PublishBatch` request entries to be sent to the SNS topic. |

Response (`PublishBatchResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[PublishBatchResultEntry](shapes-1.md#publishbatchresultentry)> |  | A list of successful `PublishBatch` responses. |
| `Failed` | list<[BatchResultErrorEntry](shapes-1.md#batchresulterrorentry)> |  | A list of failed `PublishBatch` responses. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`BatchEntryIdsNotDistinctException`](shapes-1.md#batchentryidsnotdistinctexception), [`BatchRequestTooLongException`](shapes-1.md#batchrequesttoolongexception), [`EmptyBatchRequestException`](shapes-1.md#emptybatchrequestexception), [`EndpointDisabledException`](shapes-1.md#endpointdisabledexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidBatchEntryIdException`](shapes-1.md#invalidbatchentryidexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidSecurityException`](shapes-1.md#invalidsecurityexception), [`KMSAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KMSDisabledException`](shapes-1.md#kmsdisabledexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KMSNotFoundException`](shapes-1.md#kmsnotfoundexception), [`KMSOptInRequired`](shapes-1.md#kmsoptinrequired), [`KMSThrottlingException`](shapes-1.md#kmsthrottlingexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`PlatformApplicationDisabledException`](shapes-1.md#platformapplicationdisabledexception), [`TooManyEntriesInBatchRequestException`](shapes-1.md#toomanyentriesinbatchrequestexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutDataProtectionPolicy`

- Important:<br>Amazon SNS message data protection is no longer available to new customers. For more information and guidance on alternatives, see [Amazon SNS message data protection availability change](https://docs.aws.amazon.com/sns/latest/dg/sns-message-data-protection-availability-change.html).<br>Adds or updates an inline policy document that is stored in the specified Amazon SNS topic.
- HTTP: `POST /` with `Action=PutDataProtectionPolicy`
- CLI: `aws sns put-data-protection-policy`
- boto3: `put_data_protection_policy` (client `sns`)
- IAM actions: `sns:PutDataProtectionPolicy`

Request (`PutDataProtectionPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The ARN of the topic whose `DataProtectionPolicy` you want to add or update.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `DataProtectionPolicy` | string | yes |  | The JSON serialization of the topic's `DataProtectionPolicy`.<br>The `DataProtectionPolicy` must be in JSON string format.<br>Length Constraints: Maximum length of 30,720. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSecurityException`](shapes-1.md#invalidsecurityexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `RemovePermission`

- Removes a statement from a topic's access control policy.<br>Note:<br>To remove the ability to change topic permissions, you must deny permissions to the `AddPermission`, `RemovePermission`, and `SetTopicAttributes` actions in your IAM policy.
- HTTP: `POST /` with `Action=RemovePermission`
- CLI: `aws sns remove-permission`
- boto3: `remove_permission` (client `sns`)
- IAM actions: `sns:RemovePermission`

Request (`RemovePermissionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The ARN of the topic whose access control policy you wish to modify. |
| `Label` | string | yes |  | The unique label of the statement you want to remove. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `SetEndpointAttributes`

- Sets the attributes for an endpoint for a device on one of the supported push notification services, such as GCM (Firebase Cloud Messaging) and APNS. For more information, see [Using Amazon SNS Mobile Push Notifications](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePush.html).
- HTTP: `POST /` with `Action=SetEndpointAttributes`
- CLI: `aws sns set-endpoint-attributes`
- boto3: `set_endpoint_attributes` (client `sns`)
- IAM actions: `sns:SetEndpointAttributes`

Request (`SetEndpointAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes |  | EndpointArn used for `SetEndpointAttributes` action. |
| `Attributes` | map<string, string> | yes |  | A map of the endpoint attributes. Attributes in this map include the following:<br>- `CustomUserData` – arbitrary user data to associate with the endpoint. Amazon SNS does not use this data. The data must be in UTF-8 format and less than 2KB.<br>- `Enabled` – flag that enables/disables delivery to the endpoint. Amazon SNS will set this to false when a notification service indicates to Amazon SNS that the endpoint is invalid. Users can set it back to true, typically after updating Token.<br>- `Token` – device token, also referred to as a registration id, for an app and mobile device. This is returned from the notification service when an app and mobile device are registered with the notification service. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `SetPlatformApplicationAttributes`

- Sets the attributes of the platform application object for the supported push notification services, such as APNS and GCM (Firebase Cloud Messaging). For more information, see [Using Amazon SNS Mobile Push Notifications](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePush.html). For information on configuring attributes for message delivery status, see [Using Amazon SNS Application Attributes for Message Delivery Status](https://docs.aws.amazon.com/sns/latest/dg/sns-msg-status.html).
- HTTP: `POST /` with `Action=SetPlatformApplicationAttributes`
- CLI: `aws sns set-platform-application-attributes`
- boto3: `set_platform_application_attributes` (client `sns`)
- IAM actions: `sns:SetPlatformApplicationAttributes`, `iam:PassRole`

Request (`SetPlatformApplicationAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformApplicationArn` | string | yes |  | `PlatformApplicationArn` for `SetPlatformApplicationAttributes` action. |
| `Attributes` | map<string, string> | yes |  | A map of the platform application attributes. Attributes in this map include the following:<br>- `PlatformCredential` – The credential received from the notification service.<br>- For ADM, `PlatformCredential`is client secret.<br>- For Apple Services using certificate credentials, `PlatformCredential` is private key.<br>- For Apple Services using token credentials, `PlatformCredential` is signing key.<br>- For GCM (Firebase Cloud Messaging) using key credentials, there is no `PlatformPrincipal`. The `PlatformCredential` is `API key`.<br>- For GCM (Firebase Cloud Messaging) using token credentials, there is no `PlatformPrincipal`. The `PlatformCredential` is a JSON formatted private key file. When using the Amazon Web Services CLI, the file must be in string format and special characters must be ignored. To format the file correctly, Amazon SNS recommends using the following command: `` SERVICE_JSON=`jq @json <<< cat service.json` ``.<br>- `PlatformPrincipal` – The principal received from the notification service.<br>- For ADM, `PlatformPrincipal`is client id.<br>- For Apple Services using certificate credentials, `PlatformPrincipal` is SSL certificate.<br>- For Apple Services using token credentials, `PlatformPrincipal` is signing key ID.<br>- For GCM (Firebase Cloud Messaging), there is no `PlatformPrincipal`.<br>- `EventEndpointCreated` – Topic ARN to which `EndpointCreated` event notifications are sent.<br>- `EventEndpointDeleted` – Topic ARN to which `EndpointDeleted` event notifications are sent.<br>- `EventEndpointUpdated` – Topic ARN to which `EndpointUpdate` event notifications are sent.<br>- `EventDeliveryFailure` – Topic ARN to which `DeliveryFailure` event notifications are sent upon Direct Publish delivery failure (permanent) to one of the application's endpoints.<br>- `SuccessFeedbackRoleArn` – IAM role ARN used to give Amazon SNS write access to use CloudWatch Logs on your behalf.<br>- `FailureFeedbackRoleArn` – IAM role ARN used to give Amazon SNS write access to use CloudWatch Logs on your behalf.<br>- `SuccessFeedbackSampleRate` – Sample rate percentage (0-100) of successfully delivered messages.<br>The following attributes only apply to `APNs` token-based authentication:<br>- `ApplePlatformTeamID` – The identifier that's assigned to your Apple developer account team.<br>- `ApplePlatformBundleID` – The bundle identifier that's assigned to your iOS app. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `SetSMSAttributes`

- Use this request to set the default settings for sending SMS messages and receiving daily SMS usage reports.<br>You can override some of these settings for a single message when you use the `Publish` action with the `MessageAttributes.entry.N` parameter. For more information, see [Publishing to a mobile phone](https://docs.aws.amazon.com/sns/latest/dg/sms_publish-to-phone.html) in the Amazon SNS Developer Guide.<br>Note:<br>To use this operation, you must grant the Amazon SNS service principal (`sns.amazonaws.com`) permission to perform the `s3:ListBucket` action.
- HTTP: `POST /` with `Action=SetSMSAttributes`
- CLI: `aws sns set-sms-attributes`
- boto3: `set_sms_attributes` (client `sns`)
- IAM actions: `sns:SetSMSAttributes`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:ListBucket`

Request (`SetSMSAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributes` | map<string, string> | yes |  | The default settings for sending SMS messages from your Amazon Web Services account. You can set values for the following attribute names:<br>`MonthlySpendLimit` – The maximum amount in USD that you are willing to spend each month to send SMS messages. When Amazon SNS determines that sending an SMS message would incur a cost that exceeds this limit, it stops sending SMS messages within minutes.<br>Important:<br>Amazon SNS stops sending SMS messages within minutes of the limit being crossed. During that interval, if you continue to send SMS messages, you will incur costs that exceed your limit.<br>By default, the spend limit is set to the maximum allowed by Amazon SNS. If you want to raise the limit, submit an [SNS Limit Increase case](https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase&limitType=service-code-sns). For New limit value, enter your desired monthly spend limit. In the Use Case Description field, explain that you are requesting an SMS monthly spend limit increase.<br>`DeliveryStatusIAMRole` – The ARN of the IAM role that allows Amazon SNS to write logs about SMS deliveries in CloudWatch Logs. For each SMS message that you send, Amazon SNS writes a log that includes the message price, the success or failure status, the reason for failure (if the message failed), the message dwell time, and other information.<br>`DeliveryStatusSuccessSamplingRate` – The percentage of successful SMS deliveries for which Amazon SNS will write logs in CloudWatch Logs. The value can be an integer from 0 - 100. For example, to write logs only for failed deliveries, set this value to `0`. To write logs for 10% of your successful deliveries, set it to `10`.<br>`DefaultSenderID` – A string, such as your business brand, that is displayed as the sender on the receiving device. Support for sender IDs varies by country. The sender ID can be 1 - 11 alphanumeric characters, and it must contain at least one letter.<br>`DefaultSMSType` – The type of SMS message that you will send by default. You can assign the following values:<br>- `Promotional` – (Default) Noncritical messages, such as marketing messages. Amazon SNS optimizes the message delivery to incur the lowest cost.<br>- `Transactional` – Critical messages that support customer transactions, such as one-time passcodes for multi-factor authentication. Amazon SNS optimizes the message delivery to achieve the highest reliability.<br>`UsageReportS3Bucket` – The name of the Amazon S3 bucket to receive daily SMS usage reports from Amazon SNS. Each day, Amazon SNS will deliver a usage report as a CSV file to the bucket. The report includes the following information for each SMS message that was successfully delivered by your Amazon Web Services account:<br>- Time that the message was published (in UTC)<br>- Message ID<br>- Destination phone number<br>- Message type<br>- Delivery status<br>- Message price (in USD)<br>- Part number (a message is split into multiple parts if it is too long for a single message)<br>- Total number of parts<br>To receive the report, the bucket must have a policy that allows the Amazon SNS service principal to perform the `s3:PutObject` and `s3:GetBucketLocation` actions.<br>For an example bucket policy and usage report, see [Monitoring SMS Activity](https://docs.aws.amazon.com/sns/latest/dg/sms_stats.html) in the Amazon SNS Developer Guide. |

Response (`SetSMSAttributesResponse`):

(no members)

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `SetSubscriptionAttributes`

- Allows a subscription owner to set an attribute of the subscription to a new value.
- HTTP: `POST /` with `Action=SetSubscriptionAttributes`
- CLI: `aws sns set-subscription-attributes`
- boto3: `set_subscription_attributes` (client `sns`)
- IAM actions: `sns:SetSubscriptionAttributes`, `iam:PassRole`

Request (`SetSubscriptionAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionArn` | string | yes |  | The ARN of the subscription to modify. |
| `AttributeName` | string | yes |  | A map of attributes with their corresponding values.<br>The following lists the names, descriptions, and values of the special request parameters that this action uses:<br>- `DeliveryPolicy` – The policy that defines how Amazon SNS retries failed deliveries to HTTP/S endpoints.<br>- `FilterPolicy` – The simple JSON object that lets your subscriber receive only a subset of messages, rather than receiving every message published to the topic.<br>- `FilterPolicyScope` – This attribute lets you choose the filtering scope by using one of the following string value types:<br>- `MessageAttributes` (default) – The filter is applied on the message attributes.<br>- `MessageBody` – The filter is applied on the message body.<br>- `RawMessageDelivery` – When set to `true`, enables raw message delivery to Amazon SQS or HTTP/S endpoints. This eliminates the need for the endpoints to process JSON formatting, which is otherwise created for Amazon SNS metadata.<br>- `RedrivePolicy` – When specified, sends undeliverable messages to the specified Amazon SQS dead-letter queue. Messages that can't be delivered due to client errors (for example, when the subscribed endpoint is unreachable) or server errors (for example, when the service that powers the subscribed endpoint becomes unavailable) are held in the dead-letter queue for further analysis or reprocessing.<br>The following attribute applies only to Amazon Data Firehose delivery stream subscriptions:<br>- `SubscriptionRoleArn` – The ARN of the IAM role that has the following:<br>- Permission to write to the Firehose delivery stream<br>- Amazon SNS listed as a trusted entity<br>Specifying a valid ARN for this attribute is required for Firehose delivery stream subscriptions. For more information, see [Fanout to Firehose delivery streams](https://docs.aws.amazon.com/sns/latest/dg/sns-firehose-as-subscriber.html) in the Amazon SNS Developer Guide. |
| `AttributeValue` | string | no |  | The new value for the attribute in JSON format. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`FilterPolicyLimitExceededException`](shapes-1.md#filterpolicylimitexceededexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ReplayLimitExceededException`](shapes-1.md#replaylimitexceededexception)

### `SetTopicAttributes`

- Allows a topic owner to set an attribute of the topic to a new value.<br>Note:<br>To remove the ability to change topic permissions, you must deny permissions to the `AddPermission`, `RemovePermission`, and `SetTopicAttributes` actions in your IAM policy.
- HTTP: `POST /` with `Action=SetTopicAttributes`
- CLI: `aws sns set-topic-attributes`
- boto3: `set_topic_attributes` (client `sns`)
- IAM actions: `sns:SetTopicAttributes`, `iam:PassRole`

Request (`SetTopicAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The ARN of the topic to modify. |
| `AttributeName` | string | yes |  | A map of attributes with their corresponding values.<br>The following lists the names, descriptions, and values of the special request parameters that the `SetTopicAttributes` action uses:<br>- `DeliveryPolicy` – The policy that defines how Amazon SNS retries failed deliveries to HTTP/S endpoints.<br>- `DisplayName` – The display name to use for a topic with SMS, `email`, and `email-json` subscriptions. For `email` and `email-json` subscriptions, the display name is used as the sender name for regular notification messages. Subscription confirmation and unsubscribe confirmation emails always use "Amazon Web Services Notifications" as the sender name.<br>- `MaximumMessageSize` – The maximum size, in bytes, of a message that can be published to the topic. Valid values are `1024` to `1048576` (1 MiB). The default is `262144` (256 KiB).<br>A topic with a `MaximumMessageSize` above 256 KiB must have 100 or fewer subscriptions, and each subscription must be an Amazon SQS, Amazon Data Firehose, or Lambda subscription.<br>You can increase or decrease this value at any time. If the topic doesn't meet these requirements when you set a value above 256 KiB, Amazon SNS returns an `InvalidParameter` error. For more information, see [Large message payloads](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html) in the Amazon SNS Developer Guide.<br>- `Policy` – The policy that defines who can access your topic. By default, only the topic owner can publish or subscribe to the topic.<br>- `TracingConfig` – Tracing mode of an Amazon SNS topic. By default `TracingConfig` is set to `PassThrough`, and the topic passes through the tracing header it receives from an Amazon SNS publisher to its subscriptions. If set to `Active`, Amazon SNS will vend X-Ray segment data to topic owner account if the sampled flag in the tracing header is true. This is only supported on standard topics.<br>- HTTP<br>- `HTTPSuccessFeedbackRoleArn` – Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an HTTP endpoint.<br>- `HTTPSuccessFeedbackSampleRate` – Indicates percentage of successful messages to sample for an Amazon SNS topic that is subscribed to an HTTP endpoint.<br>- `HTTPFailureFeedbackRoleArn` – Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an HTTP endpoint.<br>- Amazon Data Firehose<br>- `FirehoseSuccessFeedbackRoleArn` – Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an Amazon Data Firehose endpoint.<br>- `FirehoseSuccessFeedbackSampleRate` – Indicates percentage of successful messages to sample for an Amazon SNS topic that is subscribed to an Amazon Data Firehose endpoint.<br>- `FirehoseFailureFeedbackRoleArn` – Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an Amazon Data Firehose endpoint.<br>- Lambda<br>- `LambdaSuccessFeedbackRoleArn` – Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an Lambda endpoint.<br>- `LambdaSuccessFeedbackSampleRate` – Indicates percentage of successful messages to sample for an Amazon SNS topic that is subscribed to an Lambda endpoint.<br>- `LambdaFailureFeedbackRoleArn` – Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an Lambda endpoint.<br>- Platform application endpoint<br>- `ApplicationSuccessFeedbackRoleArn` – Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an platform application endpoint.<br>- `ApplicationSuccessFeedbackSampleRate` – Indicates percentage of successful messages to sample for an Amazon SNS topic that is subscribed to an platform application endpoint.<br>- `ApplicationFailureFeedbackRoleArn` – Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an platform application endpoint.<br>Note:<br>In addition to being able to configure topic attributes for message delivery status of notification messages sent to Amazon SNS application endpoints, you can also configure application attributes for the delivery status of push notification messages sent to push notification services.<br>For example, For more information, see [Using Amazon SNS Application Attributes for Message Delivery Status](https://docs.aws.amazon.com/sns/latest/dg/sns-msg-status.html).<br>- Amazon SQS<br>- `SQSSuccessFeedbackRoleArn` – Indicates successful message delivery status for an Amazon SNS topic that is subscribed to an Amazon SQS endpoint.<br>- `SQSSuccessFeedbackSampleRate` – Indicates percentage of successful messages to sample for an Amazon SNS topic that is subscribed to an Amazon SQS endpoint.<br>- `SQSFailureFeedbackRoleArn` – Indicates failed message delivery status for an Amazon SNS topic that is subscribed to an Amazon SQS endpoint.<br>Note:<br>The \<ENDPOINT>SuccessFeedbackRoleArn and \<ENDPOINT>FailureFeedbackRoleArn attributes are used to give Amazon SNS write access to use CloudWatch Logs on your behalf. The \<ENDPOINT>SuccessFeedbackSampleRate attribute is for specifying the sample rate percentage (0-100) of successfully delivered messages. After you configure the \<ENDPOINT>FailureFeedbackRoleArn attribute, then all failed message deliveries generate CloudWatch Logs.<br>The following attribute applies only to [server-side-encryption](https://docs.aws.amazon.com/sns/latest/dg/sns-server-side-encryption.html):<br>- `KmsMasterKeyId` – The ID of an Amazon Web Services managed customer master key (CMK) for Amazon SNS or a custom CMK. For more information, see [Key Terms](https://docs.aws.amazon.com/sns/latest/dg/sns-server-side-encryption.html#sse-key-terms). For more examples, see [KeyId](https://docs.aws.amazon.com/kms/latest/APIReference/API_DescribeKey.html#API_DescribeKey_RequestParameters) in the Key Management Service API Reference.<br>- `SignatureVersion` – The signature version corresponds to the hashing algorithm used while creating the signature of the notifications, subscription confirmations, or unsubscribe confirmation messages sent by Amazon SNS. By default, `SignatureVersion` is set to `1`.<br>The following attribute applies only to [FIFO topics](https://docs.aws.amazon.com/sns/latest/dg/sns-fifo-topics.html):<br>- `ArchivePolicy` – The policy that sets the retention period for messages stored in the message archive of an Amazon SNS FIFO topic.<br>- `ContentBasedDeduplication` – Enables content-based deduplication for FIFO topics.<br>- By default, `ContentBasedDeduplication` is set to `false`. If you create a FIFO topic and this attribute is `false`, you must specify a value for the `MessageDeduplicationId` parameter for the [Publish](https://docs.aws.amazon.com/sns/latest/api/API_Publish.html) action.<br>- When you set `ContentBasedDeduplication` to `true`, Amazon SNS uses a SHA-256 hash to generate the `MessageDeduplicationId` using the body of the message (but not the attributes of the message).<br>(Optional) To override the generated value, you can specify a value for the `MessageDeduplicationId` parameter for the `Publish` action.<br>- `FifoThroughputScope` – Enables higher throughput for your FIFO topic by adjusting the scope of deduplication. This attribute has two possible values:<br>- `Topic` – The scope of message deduplication is across the entire topic. This is the default value and maintains existing behavior, with a maximum throughput of 3000 messages per second or 20MB per second, whichever comes first.<br>- `MessageGroup` – The scope of deduplication is within each individual message group, which enables higher throughput per topic subject to regional quotas. For more information on quotas or to request an increase, see [Amazon SNS service quotas](https://docs.aws.amazon.com/general/latest/gr/sns.html) in the Amazon Web Services General Reference. |
| `AttributeValue` | string | no |  | The new value for the attribute. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSecurityException`](shapes-1.md#invalidsecurityexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `Subscribe`

- Subscribes an endpoint to an Amazon SNS topic. If the endpoint type is HTTP/S or email, or if the endpoint and the topic are not in the same Amazon Web Services account, the endpoint owner must run the `ConfirmSubscription` action to confirm the subscription.<br>You call the `ConfirmSubscription` action with the token from the subscription response. Confirmation tokens are valid for two days.<br>This action is throttled at 100 transactions per second (TPS).
- HTTP: `POST /` with `Action=Subscribe`
- CLI: `aws sns subscribe`
- boto3: `subscribe` (client `sns`)
- IAM actions: `sns:Subscribe`, `iam:PassRole`

Request (`SubscribeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The ARN of the topic you want to subscribe to. |
| `Protocol` | string | yes |  | The protocol that you want to use. Supported protocols include:<br>- `http` – delivery of JSON-encoded message via HTTP POST<br>- `https` – delivery of JSON-encoded message via HTTPS POST<br>- `email` – delivery of message via SMTP<br>- `email-json` – delivery of JSON-encoded message via SMTP<br>- `sms` – delivery of message via SMS<br>- `sqs` – delivery of JSON-encoded message to an Amazon SQS queue<br>- `application` – delivery of JSON-encoded message to an EndpointArn for a mobile app and device<br>- `lambda` – delivery of JSON-encoded message to an Lambda function<br>- `firehose` – delivery of JSON-encoded message to an Amazon Data Firehose delivery stream. |
| `Endpoint` | string | no |  | The endpoint that you want to receive notifications. Endpoints vary by protocol:<br>- For the `http` protocol, the (public) endpoint is a URL beginning with `http://`.<br>- For the `https` protocol, the (public) endpoint is a URL beginning with `https://`.<br>- For the `email` protocol, the endpoint is an email address.<br>- For the `email-json` protocol, the endpoint is an email address.<br>- For the `sms` protocol, the endpoint is a phone number of an SMS-enabled device.<br>- For the `sqs` protocol, the endpoint is the ARN of an Amazon SQS queue.<br>- For the `application` protocol, the endpoint is the EndpointArn of a mobile app and device.<br>- For the `lambda` protocol, the endpoint is the ARN of an Lambda function.<br>- For the `firehose` protocol, the endpoint is the ARN of an Amazon Data Firehose delivery stream. |
| `Attributes` | map<string, string> | no |  | A map of attributes with their corresponding values.<br>The following lists the names, descriptions, and values of the special request parameters that the `Subscribe` action uses:<br>- `DeliveryPolicy` – The policy that defines how Amazon SNS retries failed deliveries to HTTP/S endpoints.<br>- `FilterPolicy` – The simple JSON object that lets your subscriber receive only a subset of messages, rather than receiving every message published to the topic.<br>- `FilterPolicyScope` – This attribute lets you choose the filtering scope by using one of the following string value types:<br>- `MessageAttributes` (default) – The filter is applied on the message attributes.<br>- `MessageBody` – The filter is applied on the message body.<br>- `RawMessageDelivery` – When set to `true`, enables raw message delivery to Amazon SQS or HTTP/S endpoints. This eliminates the need for the endpoints to process JSON formatting, which is otherwise created for Amazon SNS metadata.<br>- `RedrivePolicy` – When specified, sends undeliverable messages to the specified Amazon SQS dead-letter queue. Messages that can't be delivered due to client errors (for example, when the subscribed endpoint is unreachable) or server errors (for example, when the service that powers the subscribed endpoint becomes unavailable) are held in the dead-letter queue for further analysis or reprocessing.<br>The following attribute applies only to Amazon Data Firehose delivery stream subscriptions:<br>- `SubscriptionRoleArn` – The ARN of the IAM role that has the following:<br>- Permission to write to the Firehose delivery stream<br>- Amazon SNS listed as a trusted entity<br>Specifying a valid ARN for this attribute is required for Firehose delivery stream subscriptions. For more information, see [Fanout to Firehose delivery streams](https://docs.aws.amazon.com/sns/latest/dg/sns-firehose-as-subscriber.html) in the Amazon SNS Developer Guide.<br>The following attributes apply only to [FIFO topics](https://docs.aws.amazon.com/sns/latest/dg/sns-fifo-topics.html):<br>- `ReplayPolicy` – Adds or updates an inline policy document for a subscription to replay messages stored in the specified Amazon SNS topic.<br>- `ReplayStatus` – Retrieves the status of the subscription message replay, which can be one of the following:<br>- `Completed` – The replay has successfully redelivered all messages, and is now delivering newly published messages. If an ending point was specified in the `ReplayPolicy` then the subscription will no longer receive newly published messages.<br>- `In progress` – The replay is currently replaying the selected messages.<br>- `Failed` – The replay was unable to complete.<br>- `Pending` – The default state while the replay initiates. |
| `ReturnSubscriptionArn` | boolean | no | model default `false` | Sets whether the response from the `Subscribe` request includes the subscription ARN, even if the subscription is not yet confirmed.<br>If you set this parameter to `true`, the response includes the ARN in all cases, even if the subscription is not yet confirmed. In addition to the ARN for confirmed subscriptions, the response also includes the `pending subscription` ARN value for subscriptions that aren't yet confirmed. A subscription becomes confirmed when the subscriber calls the `ConfirmSubscription` action with a confirmation token.<br>The default value is `false`. |

Response (`SubscribeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubscriptionArn` | string |  | The ARN of the subscription if it is confirmed, or the string "pending confirmation" if the subscription requires confirmation. However, if the API request parameter `ReturnSubscriptionArn` is true, then the value is always the subscription ARN, even if the subscription requires confirmation. |

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`FilterPolicyLimitExceededException`](shapes-1.md#filterpolicylimitexceededexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSecurityException`](shapes-1.md#invalidsecurityexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ReplayLimitExceededException`](shapes-1.md#replaylimitexceededexception), [`SubscriptionLimitExceededException`](shapes-1.md#subscriptionlimitexceededexception)

### `TagResource`

- Add tags to the specified Amazon SNS topic. For an overview, see [Amazon SNS Tags](https://docs.aws.amazon.com/sns/latest/dg/sns-tags.html) in the Amazon SNS Developer Guide.<br>When you use topic tags, keep the following guidelines in mind:<br>- Adding more than 50 tags to a topic isn't recommended.<br>- Tags don't have any semantic meaning. Amazon SNS interprets tags as character strings.<br>- Tags are case-sensitive.<br>- A new tag with a key identical to that of an existing tag overwrites the existing tag.<br>- Tagging actions are limited to 10 TPS per Amazon Web Services account, per Amazon Web Services Region. If your application requires a higher throughput, file a [technical support request](https://console.aws.amazon.com/support/home#/case/create?issueType=technical).
- HTTP: `POST /` with `Action=TagResource`
- CLI: `aws sns tag-resource`
- boto3: `tag_resource` (client `sns`)
- IAM actions: `sns:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The ARN of the topic to which to add tags. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The tags to be added to the specified topic. A tag consists of a required key and an optional value. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`ConcurrentAccessException`](shapes-1.md#concurrentaccessexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`StaleTagException`](shapes-1.md#staletagexception), [`TagLimitExceededException`](shapes-1.md#taglimitexceededexception), [`TagPolicyException`](shapes-1.md#tagpolicyexception)

### `Unsubscribe`

- Deletes a subscription. If the subscription requires authentication for deletion, only the owner of the subscription or the topic's owner can unsubscribe, and an Amazon Web Services signature is required. If the `Unsubscribe` call does not require authentication and the requester is not the subscription owner, a final cancellation message is delivered to the endpoint, so that the endpoint owner can easily resubscribe to the topic if the `Unsubscribe` request was unintended.<br>This action is throttled at 100 transactions per second (TPS).
- HTTP: `POST /` with `Action=Unsubscribe`
- CLI: `aws sns unsubscribe`
- boto3: `unsubscribe` (client `sns`)
- IAM actions: `sns:Unsubscribe`

Request (`UnsubscribeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionArn` | string | yes |  | The ARN of the subscription to be deleted. |

Response: none

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSecurityException`](shapes-1.md#invalidsecurityexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UntagResource`

- Remove tags from the specified Amazon SNS topic. For an overview, see [Amazon SNS Tags](https://docs.aws.amazon.com/sns/latest/dg/sns-tags.html) in the Amazon SNS Developer Guide.
- HTTP: `POST /` with `Action=UntagResource`
- CLI: `aws sns untag-resource`
- boto3: `untag_resource` (client `sns`)
- IAM actions: `sns:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The ARN of the topic from which to remove tags. |
| `TagKeys` | list<string> | yes |  | The list of tag keys to remove from the specified topic. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`ConcurrentAccessException`](shapes-1.md#concurrentaccessexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`StaleTagException`](shapes-1.md#staletagexception), [`TagLimitExceededException`](shapes-1.md#taglimitexceededexception), [`TagPolicyException`](shapes-1.md#tagpolicyexception)

### `VerifySMSSandboxPhoneNumber`

- Verifies a destination phone number with a one-time password (OTP) for the calling Amazon Web Services account.<br>When you start using Amazon SNS to send SMS messages, your Amazon Web Services account is in the SMS sandbox. The SMS sandbox provides a safe environment for you to try Amazon SNS features without risking your reputation as an SMS sender. While your Amazon Web Services account is in the SMS sandbox, you can use all of the features of Amazon SNS. However, you can send SMS messages only to verified destination phone numbers. For more information, including how to move out of the sandbox to send messages without restrictions, see [SMS sandbox](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) in the Amazon SNS Developer Guide.
- HTTP: `POST /` with `Action=VerifySMSSandboxPhoneNumber`
- CLI: `aws sns verify-sms-sandbox-phone-number`
- boto3: `verify_sms_sandbox_phone_number` (client `sns`)
- IAM actions: `sns:VerifySMSSandboxPhoneNumber`

Request (`VerifySMSSandboxPhoneNumberInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PhoneNumber` | string | yes | length 0..20; pattern `^(\+[0-9]{8,}\|[0-9]{0,9})$`; sensitive | The destination phone number to verify. |
| `OneTimePassword` | string | yes | length 5..8; pattern `^[0-9]+$` | The OTP sent to the destination number from the `CreateSMSSandBoxPhoneNumber` call. |

Response (`VerifySMSSandboxPhoneNumberResult`):

(no members)

Errors: [`AuthorizationErrorException`](shapes-1.md#authorizationerrorexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottledException`](shapes-1.md#throttledexception), [`VerificationException`](shapes-1.md#verificationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sns/service/2010-03-31/sns-2010-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sns.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sns/2010-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sns/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
