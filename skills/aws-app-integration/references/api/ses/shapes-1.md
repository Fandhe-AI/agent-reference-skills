---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ses/service/2010-12-01/ses-2010-12-01.json
---

# Amazon Simple Email Service data types (ses)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ses`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ses/service/2010-12-01/ses-2010-12-01.json#L7584-L7594 (shape `StopScope`, lines 7584-7594 of the model file, verbatim):

```json
    "com.amazonaws.ses#StopScope": {
      "type": "enum",
      "members": {
        "RULE_SET": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "RuleSet"
          }
        }
      }
    },
```

## Options / Props

### AccountSendingPausedException

- Kind: structure (error, client, HTTP 400)
- Indicates that email sending is disabled for your entire Amazon SES account.<br>You can enable or disable email sending for your Amazon SES account using UpdateAccountSendingEnabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AddHeaderAction

- Kind: structure
- When included in a receipt rule, this action adds a header to the received email.<br>For information about adding a header using a receipt rule, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-action-add-header.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeaderName` | string | yes |  | The name of the header to add to the incoming message. The name must contain at least one character, and can contain up to 50 characters. It consists of alphanumeric (a–z, A–Z, 0–9) characters and dashes. |
| `HeaderValue` | string | yes |  | The content to include in the header. This value can contain up to 2048 characters. It can't contain newline (`\n`) or carriage return (`\r`) characters. |

### AlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- Indicates that a resource could not be created because of a naming conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Indicates that a resource could not be created because the resource name already exists. |
| `message` | string | no |  |  |

### BehaviorOnMXFailure

- Kind: enum

| Value | Description |
|---|---|
| `UseDefaultValue` |  |
| `RejectMessage` |  |

### Body

- Kind: structure
- Represents the body of the message. You can specify text, HTML, or both. If you use both, then the message should display correctly in the widest variety of email clients.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | [Content](shapes-1.md#content) | no |  | The content of the message, in text format. Use this for text-based email clients, or clients on high-latency networks (such as mobile devices). |
| `Html` | [Content](shapes-1.md#content) | no |  | The content of the message, in HTML format. Use this for email clients that can process HTML. You can include clickable links, formatted text, and much more in an HTML message. |

### BounceAction

- Kind: structure
- When included in a receipt rule, this action rejects the received email by returning a bounce response to the sender and, optionally, publishes a notification to Amazon Simple Notification Service (Amazon SNS).<br>For information about sending a bounce message in response to a received email, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-action-bounce.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon SNS topic to notify when the bounce action is taken. You can find the ARN of a topic by using the [ListTopics](https://docs.aws.amazon.com/sns/latest/api/API_ListTopics.html) operation in Amazon SNS.<br>For more information about Amazon SNS topics, see the [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/CreateTopic.html). |
| `SmtpReplyCode` | string | yes |  | The SMTP reply code, as defined by [RFC 5321](https://tools.ietf.org/html/rfc5321). |
| `StatusCode` | string | no |  | The SMTP enhanced status code, as defined by [RFC 3463](https://tools.ietf.org/html/rfc3463). |
| `Message` | string | yes |  | Human-readable text to include in the bounce message. |
| `Sender` | string | yes |  | The email address of the sender of the bounced email. This is the address from which the bounce message is sent. |

### BounceType

- Kind: enum

| Value | Description |
|---|---|
| `DoesNotExist` |  |
| `MessageTooLarge` |  |
| `ExceededQuota` |  |
| `ContentRejected` |  |
| `Undefined` |  |
| `TemporaryFailure` |  |

### BouncedRecipientInfo

- Kind: structure
- Recipient-related information to include in the Delivery Status Notification (DSN) when an email that Amazon SES receives on your behalf bounces.<br>For information about receiving email through Amazon SES, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Recipient` | string | yes |  | The email address of the recipient of the bounced email. |
| `RecipientArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to receive email for the recipient of the bounced email. For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html). |
| `BounceType` | [BounceType](shapes-1.md#bouncetype) | no |  | The reason for the bounce. You must provide either this parameter or `RecipientDsnFields`. |
| `RecipientDsnFields` | [RecipientDsnFields](shapes-1.md#recipientdsnfields) | no |  | Recipient-related DSN fields, most of which would normally be filled in automatically when provided with a `BounceType`. You must provide either this parameter or `BounceType`. |

### BulkEmailDestination

- Kind: structure
- An array that contains one or more Destinations, as well as the tags and replacement data associated with each of those Destinations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | [Destination](shapes-1.md#destination) | yes |  |  |
| `ReplacementTags` | list<[MessageTag](shapes-1.md#messagetag)> | no |  | A list of tags, in the form of name/value pairs, to apply to an email that you send using `SendBulkTemplatedEmail`. Tags correspond to characteristics of the email that you define, so that you can publish email sending events. |
| `ReplacementTemplateData` | string | no | length 0..262144 | A list of replacement values to apply to the template. This parameter is a JSON object, typically consisting of key-value pairs in which the keys correspond to replacement tags in the email template. |

### BulkEmailDestinationStatus

- Kind: structure
- An object that contains the response from the `SendBulkTemplatedEmail` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [BulkEmailStatus](shapes-1.md#bulkemailstatus) | no |  | The status of a message sent using the `SendBulkTemplatedEmail` operation.<br>Possible values for this parameter include:<br>- `Success`: Amazon SES accepted the message, and attempts to deliver it to the recipients.<br>- `MessageRejected`: The message was rejected because it contained a virus.<br>- `MailFromDomainNotVerified`: The sender's email address or domain was not verified.<br>- `ConfigurationSetDoesNotExist`: The configuration set you specified does not exist.<br>- `TemplateDoesNotExist`: The template you specified does not exist.<br>- `AccountSuspended`: Your account has been shut down because of issues related to your email sending practices.<br>- `AccountThrottled`: The number of emails you can send has been reduced because your account has exceeded its allocated sending limit.<br>- `AccountDailyQuotaExceeded`: You have reached or exceeded the maximum number of emails you can send from your account in a 24-hour period.<br>- `InvalidSendingPoolName`: The configuration set you specified refers to an IP pool that does not exist.<br>- `AccountSendingPaused`: Email sending for the Amazon SES account was disabled using the UpdateAccountSendingEnabled operation.<br>- `ConfigurationSetSendingPaused`: Email sending for this configuration set was disabled using the UpdateConfigurationSetSendingEnabled operation.<br>- `InvalidParameterValue`: One or more of the parameters you specified when calling this operation was invalid. See the error message for additional information.<br>- `TransientFailure`: Amazon SES was unable to process your request because of a temporary issue.<br>- `Failed`: Amazon SES was unable to process your request. See the error message for additional information. |
| `Error` | string | no |  | A description of an error that prevented a message being sent using the `SendBulkTemplatedEmail` operation. |
| `MessageId` | string | no |  | The unique message identifier returned from the `SendBulkTemplatedEmail` operation. |

### BulkEmailStatus

- Kind: enum

| Value | Description |
|---|---|
| `Success` |  |
| `MessageRejected` |  |
| `MailFromDomainNotVerified` |  |
| `ConfigurationSetDoesNotExist` |  |
| `TemplateDoesNotExist` |  |
| `AccountSuspended` |  |
| `AccountThrottled` |  |
| `AccountDailyQuotaExceeded` |  |
| `InvalidSendingPoolName` |  |
| `AccountSendingPaused` |  |
| `ConfigurationSetSendingPaused` |  |
| `InvalidParameterValue` |  |
| `TransientFailure` |  |
| `Failed` |  |

### CannotDeleteException

- Kind: structure (error, client, HTTP 400)
- Indicates that the delete operation could not be completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Indicates that a resource could not be deleted because no resource with the specified name exists. |
| `message` | string | no |  |  |

### CloudWatchDestination

- Kind: structure
- Contains information associated with an Amazon CloudWatch event destination to which email sending events are published.<br>Event destinations, such as Amazon CloudWatch, are associated with configuration sets, which enable you to publish email sending events. For information about using configuration sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DimensionConfigurations` | list<[CloudWatchDimensionConfiguration](shapes-1.md#cloudwatchdimensionconfiguration)> | yes |  | A list of dimensions upon which to categorize your emails when you publish email sending events to Amazon CloudWatch. |

### CloudWatchDimensionConfiguration

- Kind: structure
- Contains the dimension configuration to use when you publish email sending events to Amazon CloudWatch.<br>For information about publishing email sending events to Amazon CloudWatch, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DimensionName` | string | yes |  | The name of an Amazon CloudWatch dimension associated with an email sending metric. The name must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), dashes (-), or colons (:).<br>- Contain 256 characters or fewer. |
| `DimensionValueSource` | [DimensionValueSource](shapes-1.md#dimensionvaluesource) | yes |  | The place where Amazon SES finds the value of a dimension to publish to Amazon CloudWatch. To use the message tags that you specify using an `X-SES-MESSAGE-TAGS` header or a parameter to the `SendEmail`/`SendRawEmail` API, specify `messageTag`. To use your own email headers, specify `emailHeader`. To put a custom tag on any link included in your email, specify `linkTag`. |
| `DefaultDimensionValue` | string | yes |  | The default value of the dimension that is published to Amazon CloudWatch if you do not provide the value of the dimension when you send an email. The default value must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), dashes (-), at signs (@), or periods (.).<br>- Contain 256 characters or fewer. |

### ConfigurationSet

- Kind: structure
- The name of the configuration set.<br>Configuration sets let you create groups of rules that you can apply to the emails you send using Amazon SES. For more information about using configuration sets, see [Using Amazon SES Configuration Sets](https://docs.aws.amazon.com/ses/latest/dg/using-configuration-sets.html) in the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the configuration set. The name must meet the following requirements:<br>- Contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), or dashes (-).<br>- Contain 64 characters or fewer. |

### ConfigurationSetAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- Indicates that the configuration set could not be created because of a naming conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | no |  | Indicates that the configuration set does not exist. |
| `message` | string | no |  |  |

### ConfigurationSetAttribute

- Kind: enum

| Value | Description |
|---|---|
| `eventDestinations` |  |
| `trackingOptions` |  |
| `deliveryOptions` |  |
| `reputationOptions` |  |

### ConfigurationSetDoesNotExistException

- Kind: structure (error, client, HTTP 400)
- Indicates that the configuration set does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | no |  | Indicates that the configuration set does not exist. |
| `message` | string | no |  |  |

### ConfigurationSetSendingPausedException

- Kind: structure (error, client, HTTP 400)
- Indicates that email sending is disabled for the configuration set.<br>You can enable or disable email sending for a configuration set using UpdateConfigurationSetSendingEnabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | no |  | The name of the configuration set for which email sending is disabled. |
| `message` | string | no |  |  |

### ConnectAction

- Kind: structure
- When included in a receipt rule, this action parses the received message and starts an email contact in Amazon Connect on your behalf.<br>Note:<br>When you receive emails, the maximum email size (including headers) is 40 MB. Additionally, emails may only have up to 10 attachments. Emails larger than 40 MB or with more than 10 attachments will be bounced.<br>We recommend that you configure this action via Amazon Connect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceARN` | string | yes | pattern `^arn:(aws\|aws-us-gov):connect:[a-z]{2}-[a-z]+-[0-9-]{1}:[0-9]{1,20}:instance/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) for the Amazon Connect instance that Amazon SES integrates with for starting email contacts.<br>For more information about Amazon Connect instances, see the [Amazon Connect Administrator Guide](https://docs.aws.amazon.com/connect/latest/adminguide/amazon-connect-instances.html) |
| `IAMRoleARN` | string | yes | length 20..2048; pattern `^arn:[\w-]+:iam::[0-9]+:role(\u002F)([\u0021-\u007E]+\u002F)?([\w+=,.@-]+)$` | The Amazon Resource Name (ARN) of the IAM role to be used by Amazon Simple Email Service while starting email contacts to the Amazon Connect instance. This role should have permission to invoke `connect:StartEmailContact` for the given Amazon Connect instance. |

### Content

- Kind: structure
- Represents textual data, plus an optional character set specification.<br>By default, the text must be 7-bit ASCII, due to the constraints of the SMTP protocol. If the text must contain any other characters, then you must also specify a character set. Examples include UTF-8, ISO-8859-1, and Shift_JIS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | string | yes |  | The textual data of the content. |
| `Charset` | string | no |  | The character set of the content. |

### CustomMailFromStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Success` |  |
| `Failed` |  |
| `TemporaryFailure` |  |

### CustomVerificationEmailInvalidContentException

- Kind: structure (error, client, HTTP 400)
- Indicates that custom verification email template provided content is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomVerificationEmailTemplate

- Kind: structure
- Contains information about a custom verification email template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | no |  | The name of the custom verification email template. |
| `FromEmailAddress` | string | no |  | The email address that the custom verification email is sent from. |
| `TemplateSubject` | string | no |  | The subject line of the custom verification email. |
| `SuccessRedirectionURL` | string | no |  | The URL that the recipient of the verification email is sent to if his or her address is successfully verified. |
| `FailureRedirectionURL` | string | no |  | The URL that the recipient of the verification email is sent to if his or her address is not successfully verified. |

### CustomVerificationEmailTemplateAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- Indicates that a custom verification email template with the name you specified already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomVerificationEmailTemplateName` | string | no |  | Indicates that the provided custom verification email template with the specified template name already exists. |
| `message` | string | no |  |  |

### CustomVerificationEmailTemplateDoesNotExistException

- Kind: structure (error, client, HTTP 400)
- Indicates that a custom verification email template with the name you specified does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomVerificationEmailTemplateName` | string | no |  | Indicates that the provided custom verification email template does not exist. |
| `message` | string | no |  |  |

### DeliveryOptions

- Kind: structure
- Specifies whether messages that use the configuration set are required to use Transport Layer Security (TLS).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TlsPolicy` | [TlsPolicy](shapes-1.md#tlspolicy) | no |  | Specifies whether messages that use the configuration set are required to use Transport Layer Security (TLS). If the value is `Require`, messages are only delivered if a TLS connection can be established. If the value is `Optional`, messages can be delivered in plain text if a TLS connection can't be established. |

### Destination

- Kind: structure
- Represents the destination of the message, consisting of To:, CC:, and BCC: fields.<br>Note:<br>Amazon SES does not support the SMTPUTF8 extension, as described in [RFC6531](https://tools.ietf.org/html/rfc6531). For this reason, the email address string must be 7-bit ASCII. If you want to send to or from email addresses that contain Unicode characters in the domain part of an address, you must encode the domain using Punycode. Punycode is not permitted in the local part of the email address (the part before the @ sign) nor in the "friendly from" name. If you want to use Unicode characters in the "friendly from" name, you must encode the "friendly from" name using MIME encoded-word syntax, as described in [Sending raw email using the Amazon SES API](https://docs.aws.amazon.com/ses/latest/dg/send-email-raw.html). For more information about Punycode, see [RFC 3492](http://tools.ietf.org/html/rfc3492).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ToAddresses` | list<string> | no |  | The recipients to place on the To: line of the message. |
| `CcAddresses` | list<string> | no |  | The recipients to place on the CC: line of the message. |
| `BccAddresses` | list<string> | no |  | The recipients to place on the BCC: line of the message. |

### DimensionValueSource

- Kind: enum

| Value | Description |
|---|---|
| `messageTag` |  |
| `emailHeader` |  |
| `linkTag` |  |

### DsnAction

- Kind: enum

| Value | Description |
|---|---|
| `failed` |  |
| `delayed` |  |
| `delivered` |  |
| `relayed` |  |
| `expanded` |  |

### EventDestination

- Kind: structure
- Contains information about an event destination.<br>Note:<br>When you create or update an event destination, you must provide one, and only one, destination. The destination can be Amazon CloudWatch, Amazon Kinesis Firehose or Amazon Simple Notification Service (Amazon SNS).<br>Event destinations are associated with configuration sets, which enable you to publish email sending events to Amazon CloudWatch, Amazon Kinesis Firehose, or Amazon Simple Notification Service (Amazon SNS). For information about using configuration sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the event destination. The name must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), or dashes (-).<br>- Contain 64 characters or fewer. |
| `Enabled` | boolean | no | model default `false` | Sets whether Amazon SES publishes events to this destination when you send an email with the associated configuration set. Set to `true` to enable publishing to this destination; set to `false` to prevent publishing to this destination. The default value is `false`. |
| `MatchingEventTypes` | list<[EventType](shapes-1.md#eventtype)> | yes |  | The type of email sending events to publish to the event destination.<br>- `send` - The call was successful and Amazon SES is attempting to deliver the email.<br>- `reject` - Amazon SES determined that the email contained a virus and rejected it.<br>- `bounce` - The recipient's mail server permanently rejected the email. This corresponds to a hard bounce.<br>- `complaint` - The recipient marked the email as spam.<br>- `delivery` - Amazon SES successfully delivered the email to the recipient's mail server.<br>- `open` - The recipient received the email and opened it in their email client.<br>- `click` - The recipient clicked one or more links in the email.<br>- `renderingFailure` - Amazon SES did not send the email because of a template rendering issue. |
| `KinesisFirehoseDestination` | [KinesisFirehoseDestination](shapes-1.md#kinesisfirehosedestination) | no |  | An object that contains the delivery stream ARN and the IAM role ARN associated with an Amazon Kinesis Firehose event destination. |
| `CloudWatchDestination` | [CloudWatchDestination](shapes-1.md#cloudwatchdestination) | no |  | An object that contains the names, default values, and sources of the dimensions associated with an Amazon CloudWatch event destination. |
| `SNSDestination` | [SNSDestination](shapes-1.md#snsdestination) | no |  | An object that contains the topic ARN associated with an Amazon Simple Notification Service (Amazon SNS) event destination. |

### EventDestinationAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- Indicates that the event destination could not be created because of a naming conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | no |  | Indicates that the configuration set does not exist. |
| `EventDestinationName` | string | no |  | Indicates that the event destination does not exist. |
| `message` | string | no |  |  |

### EventDestinationDoesNotExistException

- Kind: structure (error, client, HTTP 400)
- Indicates that the event destination does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | no |  | Indicates that the configuration set does not exist. |
| `EventDestinationName` | string | no |  | Indicates that the event destination does not exist. |
| `message` | string | no |  |  |

### EventType

- Kind: enum

| Value | Description |
|---|---|
| `send` |  |
| `reject` |  |
| `bounce` |  |
| `complaint` |  |
| `delivery` |  |
| `open` |  |
| `click` |  |
| `renderingFailure` |  |

### ExtensionField

- Kind: structure
- Additional X-headers to include in the Delivery Status Notification (DSN) when an email that Amazon SES receives on your behalf bounces.<br>For information about receiving email through Amazon SES, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the header to add. Must be between 1 and 50 characters, inclusive, and consist of alphanumeric (a-z, A-Z, 0-9) characters and dashes only. |
| `Value` | string | yes |  | The value of the header to add. Must contain 2048 characters or fewer, and must not contain newline characters ("\r" or "\n"). |

### FromEmailAddressNotVerifiedException

- Kind: structure (error, client, HTTP 400)
- Indicates that the sender address specified for a custom verification email is not verified, and is therefore not eligible to send the custom verification email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromEmailAddress` | string | no |  | Indicates that the from email address associated with the custom verification email template is not verified. |
| `message` | string | no |  |  |

### IdentityDkimAttributes

- Kind: structure
- Represents the DKIM attributes of a verified email address or a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DkimEnabled` | boolean | yes | model default `false` | Is true if DKIM signing is enabled for email sent from the identity. It's false otherwise. The default value is true. |
| `DkimVerificationStatus` | [VerificationStatus](shapes-1.md#verificationstatus) | yes |  | Describes whether Amazon SES has successfully verified the DKIM DNS records (tokens) published in the domain name's DNS. (This only applies to domain identities, not email address identities.) |
| `DkimTokens` | list<string> | no |  | A set of character strings that represent the domain's identity. Using these tokens, you need to create DNS CNAME records that point to DKIM public keys that are hosted by Amazon SES. Amazon Web Services eventually detects that you've updated your DNS records. This detection process might take up to 72 hours. After successful detection, Amazon SES is able to DKIM-sign email originating from that domain. (This only applies to domain identities, not email address identities.)<br>For more information about creating DNS records using DKIM tokens, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-easy.html). |

### IdentityMailFromDomainAttributes

- Kind: structure
- Represents the custom MAIL FROM domain attributes of a verified identity (email address or domain).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MailFromDomain` | string | yes |  | The custom MAIL FROM domain that the identity is configured to use. |
| `MailFromDomainStatus` | [CustomMailFromStatus](shapes-1.md#custommailfromstatus) | yes |  | The state that indicates whether Amazon SES has successfully read the MX record required for custom MAIL FROM domain setup. If the state is `Success`, Amazon SES uses the specified custom MAIL FROM domain when the verified identity sends an email. All other states indicate that Amazon SES takes the action described by `BehaviorOnMXFailure`. |
| `BehaviorOnMXFailure` | [BehaviorOnMXFailure](shapes-1.md#behavioronmxfailure) | yes |  | The action that Amazon SES takes if it cannot successfully read the required MX record when you send an email. A value of `UseDefaultValue` indicates that if Amazon SES cannot read the required MX record, it uses amazonses.com (or a subdomain of that) as the MAIL FROM domain. A value of `RejectMessage` indicates that if Amazon SES cannot read the required MX record, Amazon SES returns a `MailFromDomainNotVerified` error and does not send the email.<br>The custom MAIL FROM setup states that result in this behavior are `Pending`, `Failed`, and `TemporaryFailure`. |

### IdentityNotificationAttributes

- Kind: structure
- Represents the notification attributes of an identity, including whether an identity has Amazon Simple Notification Service (Amazon SNS) topics set for bounce, complaint, and/or delivery notifications, and whether feedback forwarding is enabled for bounce and complaint notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BounceTopic` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon SNS topic where Amazon SES publishes bounce notifications. |
| `ComplaintTopic` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon SNS topic where Amazon SES publishes complaint notifications. |
| `DeliveryTopic` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon SNS topic where Amazon SES publishes delivery notifications. |
| `ForwardingEnabled` | boolean | yes | model default `false` | Describes whether Amazon SES forwards bounce and complaint notifications as email. `true` indicates that Amazon SES forwards bounce and complaint notifications as email, while `false` indicates that bounce and complaint notifications are published only to the specified bounce and complaint Amazon SNS topics. |
| `HeadersInBounceNotificationsEnabled` | boolean | no | model default `false` | Describes whether Amazon SES includes the original email headers in Amazon SNS notifications of type `Bounce`. A value of `true` specifies that Amazon SES includes headers in bounce notifications, and a value of `false` specifies that Amazon SES does not include headers in bounce notifications. |
| `HeadersInComplaintNotificationsEnabled` | boolean | no | model default `false` | Describes whether Amazon SES includes the original email headers in Amazon SNS notifications of type `Complaint`. A value of `true` specifies that Amazon SES includes headers in complaint notifications, and a value of `false` specifies that Amazon SES does not include headers in complaint notifications. |
| `HeadersInDeliveryNotificationsEnabled` | boolean | no | model default `false` | Describes whether Amazon SES includes the original email headers in Amazon SNS notifications of type `Delivery`. A value of `true` specifies that Amazon SES includes headers in delivery notifications, and a value of `false` specifies that Amazon SES does not include headers in delivery notifications. |

### IdentityType

- Kind: enum

| Value | Description |
|---|---|
| `EmailAddress` |  |
| `Domain` |  |

### IdentityVerificationAttributes

- Kind: structure
- Represents the verification attributes of a single identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerificationStatus` | [VerificationStatus](shapes-1.md#verificationstatus) | yes |  | The verification status of the identity: "Pending", "Success", "Failed", or "TemporaryFailure". |
| `VerificationToken` | string | no |  | The verification token for a domain identity. Null for email address identities. |

### InvalidCloudWatchDestinationException

- Kind: structure (error, client, HTTP 400)
- Indicates that the Amazon CloudWatch destination is invalid. See the error message for details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | no |  | Indicates that the configuration set does not exist. |
| `EventDestinationName` | string | no |  | Indicates that the event destination does not exist. |
| `message` | string | no |  |  |

### InvalidConfigurationSetException

- Kind: structure (error, client, HTTP 400)
- Indicates that the configuration set is invalid. See the error message for details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDeliveryOptionsException

- Kind: structure (error, client, HTTP 400)
- Indicates that provided delivery option is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidFirehoseDestinationException

- Kind: structure (error, client, HTTP 400)
- Indicates that the Amazon Kinesis Firehose destination is invalid. See the error message for details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | no |  | Indicates that the configuration set does not exist. |
| `EventDestinationName` | string | no |  | Indicates that the event destination does not exist. |
| `message` | string | no |  |  |

### InvalidLambdaFunctionException

- Kind: structure (error, client, HTTP 400)
- Indicates that the provided Amazon Web Services Lambda function is invalid, or that Amazon SES could not execute the provided function, possibly due to permissions issues. For information about giving permissions, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/receiving-email-permissions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionArn` | string | no |  | Indicates that the ARN of the function was not found. |
| `message` | string | no |  |  |

### InvalidPolicyException

- Kind: structure (error, client, HTTP 400)
- Indicates that the provided policy is invalid. Check the error stack for more information about what caused the error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidRenderingParameterException

- Kind: structure (error, client, HTTP 400)
- Indicates that one or more of the replacement values you provided is invalid. This error may occur when the TemplateData object contains invalid JSON.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | no |  |  |
| `message` | string | no |  |  |

### InvalidS3ConfigurationException

- Kind: structure (error, client, HTTP 400)
- Indicates that the provided Amazon S3 bucket or Amazon Web Services KMS encryption key is invalid, or that Amazon SES could not publish to the bucket, possibly due to permissions issues. For information about giving permissions, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/receiving-email-permissions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no |  | Indicated that the S3 Bucket was not found. |
| `message` | string | no |  |  |

### InvalidSNSDestinationException

- Kind: structure (error, client, HTTP 400)
- Indicates that the Amazon Simple Notification Service (Amazon SNS) destination is invalid. See the error message for details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | no |  | Indicates that the configuration set does not exist. |
| `EventDestinationName` | string | no |  | Indicates that the event destination does not exist. |
| `message` | string | no |  |  |

### InvalidSnsTopicException

- Kind: structure (error, client, HTTP 400)
- Indicates that the provided Amazon SNS topic is invalid, or that Amazon SES could not publish to the topic, possibly due to permissions issues. For information about giving permissions, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/receiving-email-permissions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Topic` | string | no |  | Indicates that the topic does not exist. |
| `message` | string | no |  |  |

### InvalidTemplateException

- Kind: structure (error, client, HTTP 400)
- Indicates that the template that you specified could not be rendered. This issue may occur when a template refers to a partial that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | no |  |  |
| `message` | string | no |  |  |

### InvalidTrackingOptionsException

- Kind: structure (error, client, HTTP 400)
- Indicates that the custom domain to be used for open and click tracking redirects is invalid. This error appears most often in the following situations:<br>- When the tracking domain you specified is not verified in Amazon SES.<br>- When the tracking domain you specified is not a valid domain or subdomain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvocationType

- Kind: enum

| Value | Description |
|---|---|
| `Event` |  |
| `RequestResponse` |  |

### KinesisFirehoseDestination

- Kind: structure
- Contains the delivery stream ARN and the IAM role ARN associated with an Amazon Kinesis Firehose event destination.<br>Event destinations, such as Amazon Kinesis Firehose, are associated with configuration sets, which enable you to publish email sending events. For information about using configuration sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IAMRoleARN` | string | yes |  | The ARN of the IAM role under which Amazon SES publishes email sending events to the Amazon Kinesis Firehose stream. |
| `DeliveryStreamARN` | string | yes |  | The ARN of the Amazon Kinesis Firehose stream that email sending events should be published to. |

### LambdaAction

- Kind: structure
- When included in a receipt rule, this action calls an Amazon Web Services Lambda function and, optionally, publishes a notification to Amazon Simple Notification Service (Amazon SNS).<br>To enable Amazon SES to call your Amazon Web Services Lambda function or to publish to an Amazon SNS topic of another account, Amazon SES must have permission to access those resources. For information about giving permissions, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-permissions.html).<br>For information about using Amazon Web Services Lambda actions in receipt rules, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-action-lambda.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon SNS topic to notify when the Lambda action is executed. You can find the ARN of a topic by using the [ListTopics](https://docs.aws.amazon.com/sns/latest/api/API_ListTopics.html) operation in Amazon SNS.<br>For more information about Amazon SNS topics, see the [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/CreateTopic.html). |
| `FunctionArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon Web Services Lambda function. An example of an Amazon Web Services Lambda function ARN is `arn:aws:lambda:us-west-2:account-id:function:MyFunction`. For more information about Amazon Web Services Lambda, see the [Amazon Web Services Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html). |
| `InvocationType` | [InvocationType](shapes-1.md#invocationtype) | no |  | The invocation type of the Amazon Web Services Lambda function. An invocation type of `RequestResponse` means that the execution of the function immediately results in a response, and a value of `Event` means that the function is invoked asynchronously. The default value is `Event`. For information about Amazon Web Services Lambda invocation types, see the [Amazon Web Services Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/API_Invoke.html).<br>Important:<br>There is a 30-second timeout on `RequestResponse` invocations. You should use `Event` invocation in most cases. Use `RequestResponse` only to make a mail flow decision, such as whether to stop the receipt rule or the receipt rule set. |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- Indicates that a resource could not be created because of service limits. For a list of Amazon SES limits, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MailFromDomainNotVerifiedException

- Kind: structure (error, client, HTTP 400)
- Indicates that the message could not be sent because Amazon SES could not read the MX record required to use the specified MAIL FROM domain. For information about editing the custom MAIL FROM domain settings for an identity, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/mail-from-edit.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Message

- Kind: structure
- Represents the message to be sent, composed of a subject and a body.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subject` | [Content](shapes-1.md#content) | yes |  | The subject of the message: A short summary of the content, which appears in the recipient's inbox. |
| `Body` | [Body](shapes-1.md#body) | yes |  | The message body. |

### MessageDsn

- Kind: structure
- Message-related information to include in the Delivery Status Notification (DSN) when an email that Amazon SES receives on your behalf bounces.<br>For information about receiving email through Amazon SES, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportingMta` | string | yes |  | The reporting MTA that attempted to deliver the message, formatted as specified in [RFC 3464](https://tools.ietf.org/html/rfc3464) (`mta-name-type; mta-name`). The default value is `dns; inbound-smtp.[region].amazonaws.com`. |
| `ArrivalDate` | timestamp | no |  | When the message was received by the reporting mail transfer agent (MTA), in [RFC 822](https://www.ietf.org/rfc/rfc0822.txt) date-time format. |
| `ExtensionFields` | list<[ExtensionField](shapes-1.md#extensionfield)> | no |  | Additional X-headers to include in the DSN. |

### MessageRejected

- Kind: structure (error, client, HTTP 400)
- Indicates that the action failed, and the message could not be sent. Check the error stack for more information about what caused the error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MessageTag

- Kind: structure
- Contains the name and value of a tag that you can provide to `SendEmail` or `SendRawEmail` to apply to an email.<br>Message tags, which you use with configuration sets, enable you to publish email sending events. For information about using configuration sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the tag. The name must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), or dashes (-).<br>- Contain 256 characters or fewer. |
| `Value` | string | yes |  | The value of the tag. The value must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), or dashes (-).<br>- Contain 256 characters or fewer. |

### MissingRenderingAttributeException

- Kind: structure (error, client, HTTP 400)
- Indicates that one or more of the replacement values for the specified template was not specified. Ensure that the TemplateData object contains references to all of the replacement tags in the specified template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | no |  |  |
| `message` | string | no |  |  |

### NotificationType

- Kind: enum

| Value | Description |
|---|---|
| `Bounce` |  |
| `Complaint` |  |
| `Delivery` |  |

### ProductionAccessNotGrantedException

- Kind: structure (error, client, HTTP 400)
- Indicates that the account has not been granted production access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RawMessage

- Kind: structure
- Represents the raw data of the message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | blob | yes |  | The raw data of the message. This data needs to base64-encoded if you are accessing Amazon SES directly through the HTTPS interface. If you are accessing Amazon SES using an Amazon Web Services SDK, the SDK takes care of the base 64-encoding for you. In all cases, the client must ensure that the message format complies with Internet email standards regarding email header fields, MIME types, and MIME encoding.<br>The To:, CC:, and BCC: headers in the raw message can contain a group list.<br>If you are using `SendRawEmail` with sending authorization, you can include X-headers in the raw message to specify the "Source," "From," and "Return-Path" addresses. For more information, see the documentation for `SendRawEmail`.<br>Important:<br>Do not include these X-headers in the DKIM signature, because they are removed by Amazon SES before sending the email.<br>For more information, go to the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/send-email-raw.html). |

### ReceiptAction

- Kind: structure
- An action that Amazon SES can take when it receives an email on behalf of one or more email addresses or domains that you own. An instance of this data type can represent only one action.<br>For information about setting up receipt rules, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Action` | [S3Action](shapes-1.md#s3action) | no |  | Saves the received message to an Amazon Simple Storage Service (Amazon S3) bucket and, optionally, publishes a notification to Amazon SNS. |
| `BounceAction` | [BounceAction](shapes-1.md#bounceaction) | no |  | Rejects the received email by returning a bounce response to the sender and, optionally, publishes a notification to Amazon Simple Notification Service (Amazon SNS). |
| `WorkmailAction` | [WorkmailAction](shapes-1.md#workmailaction) | no |  | Calls Amazon WorkMail and, optionally, publishes a notification to Amazon Amazon SNS. |
| `LambdaAction` | [LambdaAction](shapes-1.md#lambdaaction) | no |  | Calls an Amazon Web Services Lambda function, and optionally, publishes a notification to Amazon SNS. |
| `StopAction` | [StopAction](shapes-1.md#stopaction) | no |  | Terminates the evaluation of the receipt rule set and optionally publishes a notification to Amazon SNS. |
| `AddHeaderAction` | [AddHeaderAction](shapes-1.md#addheaderaction) | no |  | Adds a header to the received email. |
| `SNSAction` | [SNSAction](shapes-1.md#snsaction) | no |  | Publishes the email content within a notification to Amazon SNS. |
| `ConnectAction` | [ConnectAction](shapes-1.md#connectaction) | no |  | Parses the received message and starts an email contact in Amazon Connect on your behalf. |

### ReceiptFilter

- Kind: structure
- A receipt IP address filter enables you to specify whether to accept or reject mail originating from an IP address or range of IP addresses.<br>For information about setting up IP address filters, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-ip-filtering-console-walkthrough.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the IP address filter. The name must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), or dashes (-).<br>- Start and end with a letter or number.<br>- Contain 64 characters or fewer. |
| `IpFilter` | [ReceiptIpFilter](shapes-1.md#receiptipfilter) | yes |  | A structure that provides the IP addresses to block or allow, and whether to block or allow incoming mail from them. |

### ReceiptFilterPolicy

- Kind: enum

| Value | Description |
|---|---|
| `Block` |  |
| `Allow` |  |

### ReceiptIpFilter

- Kind: structure
- A receipt IP address filter enables you to specify whether to accept or reject mail originating from an IP address or range of IP addresses.<br>For information about setting up IP address filters, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-ip-filtering-console-walkthrough.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Policy` | [ReceiptFilterPolicy](shapes-1.md#receiptfilterpolicy) | yes |  | Indicates whether to block or allow incoming mail from the specified IP addresses. |
| `Cidr` | string | yes |  | A single IP address or a range of IP addresses to block or allow, specified in Classless Inter-Domain Routing (CIDR) notation. An example of a single email address is 10.0.0.1. An example of a range of IP addresses is 10.0.0.1/24. For more information about CIDR notation, see [RFC 2317](https://tools.ietf.org/html/rfc2317). |

### ReceiptRule

- Kind: structure
- Receipt rules enable you to specify which actions Amazon SES should take when it receives mail on behalf of one or more email addresses or domains that you own.<br>Each receipt rule defines a set of email addresses or domains that it applies to. If the email addresses or domains match at least one recipient address of the message, Amazon SES executes all of the receipt rule's actions on the message.<br>For information about setting up receipt rules, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the receipt rule. The name must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), dashes (-), or periods (.).<br>- Start and end with a letter or number.<br>- Contain 64 characters or fewer. |
| `Enabled` | boolean | no | model default `false` | If `true`, the receipt rule is active. The default value is `false`. |
| `TlsPolicy` | [TlsPolicy](shapes-1.md#tlspolicy) | no |  | Specifies whether Amazon SES should require that incoming email is delivered over a connection encrypted with Transport Layer Security (TLS). If this parameter is set to `Require`, Amazon SES bounces emails that are not received over TLS. The default is `Optional`. |
| `Recipients` | list<string> | no |  | The recipient domains and email addresses that the receipt rule applies to. If this field is not specified, this rule matches all recipients on all verified domains. |
| `Actions` | list<[ReceiptAction](shapes-1.md#receiptaction)> | no |  | An ordered list of actions to perform on messages that match at least one of the recipient email addresses or domains specified in the receipt rule. |
| `ScanEnabled` | boolean | no | model default `false` | If `true`, then messages that this receipt rule applies to are scanned for spam and viruses. The default value is `false`. |

### ReceiptRuleSetMetadata

- Kind: structure
- Information about a receipt rule set.<br>A receipt rule set is a collection of rules that specify what Amazon SES should do with mail it receives on behalf of your account's verified domains.<br>For information about setting up receipt rule sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-concepts.html#receiving-email-concepts-rules).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the receipt rule set. The name must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), or dashes (-).<br>- Start and end with a letter or number.<br>- Contain 64 characters or fewer. |
| `CreatedTimestamp` | timestamp | no |  | The date and time the receipt rule set was created. |

### RecipientDsnFields

- Kind: structure
- Recipient-related information to include in the Delivery Status Notification (DSN) when an email that Amazon SES receives on your behalf bounces.<br>For information about receiving email through Amazon SES, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FinalRecipient` | string | no |  | The email address that the message was ultimately delivered to. This corresponds to the `Final-Recipient` in the DSN. If not specified, `FinalRecipient` is set to the `Recipient` specified in the `BouncedRecipientInfo` structure. Either `FinalRecipient` or the recipient in `BouncedRecipientInfo` must be a recipient of the original bounced message.<br>Note:<br>Do not prepend the `FinalRecipient` email address with `rfc 822;`, as described in [RFC 3798](https://tools.ietf.org/html/rfc3798). |
| `Action` | [DsnAction](shapes-1.md#dsnaction) | yes |  | The action performed by the reporting mail transfer agent (MTA) as a result of its attempt to deliver the message to the recipient address. This is required by [RFC 3464](https://tools.ietf.org/html/rfc3464). |
| `RemoteMta` | string | no |  | The MTA to which the remote MTA attempted to deliver the message, formatted as specified in [RFC 3464](https://tools.ietf.org/html/rfc3464) (`mta-name-type; mta-name`). This parameter typically applies only to propagating synchronous bounces. |
| `Status` | string | yes |  | The status code that indicates what went wrong. This is required by [RFC 3464](https://tools.ietf.org/html/rfc3464). |
| `DiagnosticCode` | string | no |  | An extended explanation of what went wrong; this is usually an SMTP response. See [RFC 3463](https://tools.ietf.org/html/rfc3463) for the correct formatting of this parameter. |
| `LastAttemptDate` | timestamp | no |  | The time the final delivery attempt was made, in [RFC 822](https://www.ietf.org/rfc/rfc0822.txt) date-time format. |
| `ExtensionFields` | list<[ExtensionField](shapes-1.md#extensionfield)> | no |  | Additional X-headers to include in the DSN. |

### ReputationOptions

- Kind: structure
- Contains information about the reputation settings for a configuration set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SendingEnabled` | boolean | no | model default `false` | Describes whether email sending is enabled or disabled for the configuration set. If the value is `true`, then Amazon SES sends emails that use the configuration set. If the value is `false`, Amazon SES does not send emails that use the configuration set. The default value is `true`. You can change this setting using UpdateConfigurationSetSendingEnabled. |
| `ReputationMetricsEnabled` | boolean | no | model default `false` | Describes whether or not Amazon SES publishes reputation metrics for the configuration set, such as bounce and complaint rates, to Amazon CloudWatch.<br>If the value is `true`, reputation metrics are published. If the value is `false`, reputation metrics are not published. The default value is `false`. |
| `LastFreshStart` | timestamp | no |  | The date and time at which the reputation metrics for the configuration set were last reset. Resetting these metrics is known as a fresh start.<br>When you disable email sending for a configuration set using UpdateConfigurationSetSendingEnabled and later re-enable it, the reputation metrics for the configuration set (but not for the entire Amazon SES account) are reset.<br>If email sending for the configuration set has never been disabled and later re-enabled, the value of this attribute is `null`. |

### RuleDoesNotExistException

- Kind: structure (error, client, HTTP 400)
- Indicates that the provided receipt rule does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Indicates that the named receipt rule does not exist. |
| `message` | string | no |  |  |

### RuleSetDoesNotExistException

- Kind: structure (error, client, HTTP 400)
- Indicates that the provided receipt rule set does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Indicates that the named receipt rule set does not exist. |
| `message` | string | no |  |  |

### S3Action

- Kind: structure
- When included in a receipt rule, this action saves the received message to an Amazon Simple Storage Service (Amazon S3) bucket and, optionally, publishes a notification to Amazon Simple Notification Service (Amazon SNS).<br>To enable Amazon SES to write emails to your Amazon S3 bucket, use an Amazon Web Services KMS key to encrypt your emails, or publish to an Amazon SNS topic of another account, Amazon SES must have permission to access those resources. For information about granting permissions, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-permissions.html).<br>Note:<br>When you save your emails to an Amazon S3 bucket, the maximum email size (including headers) is 40 MB. Emails larger than that bounces.<br>For information about specifying Amazon S3 actions in receipt rules, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-action-s3.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | no |  | The ARN of the Amazon SNS topic to notify when the message is saved to the Amazon S3 bucket. You can find the ARN of a topic by using the [ListTopics](https://docs.aws.amazon.com/sns/latest/api/API_ListTopics.html) operation in Amazon SNS.<br>For more information about Amazon SNS topics, see the [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/CreateTopic.html). |
| `BucketName` | string | yes |  | The name of the Amazon S3 bucket for incoming email. |
| `ObjectKeyPrefix` | string | no |  | The key prefix of the Amazon S3 bucket. The key prefix is similar to a directory name that enables you to store similar data under the same directory in a bucket. |
| `KmsKeyArn` | string | no |  | The customer managed key that Amazon SES should use to encrypt your emails before saving them to the Amazon S3 bucket. You can use the Amazon Web Services managed key or a customer managed key that you created in Amazon Web Services KMS as follows:<br>- To use the Amazon Web Services managed key, provide an ARN in the form of `arn:aws:kms:REGION:ACCOUNT-ID-WITHOUT-HYPHENS:alias/aws/ses`. For example, if your Amazon Web Services account ID is 123456789012 and you want to use the Amazon Web Services managed key in the US West (Oregon) Region, the ARN of the Amazon Web Services managed key would be `arn:aws:kms:us-west-2:123456789012:alias/aws/ses`. If you use the Amazon Web Services managed key, you don't need to perform any extra steps to give Amazon SES permission to use the key.<br>- To use a customer managed key that you created in Amazon Web Services KMS, provide the ARN of the customer managed key and ensure that you add a statement to your key's policy to give Amazon SES permission to use it. For more information about giving permissions, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-permissions.html).<br>For more information about key policies, see the [Amazon Web Services KMS Developer Guide](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html). If you do not specify an Amazon Web Services KMS key, Amazon SES does not encrypt your emails.<br>Important:<br>Your mail is encrypted by Amazon SES using the Amazon S3 encryption client before the mail is submitted to Amazon S3 for storage. It is not encrypted using Amazon S3 server-side encryption. This means that you must use the Amazon S3 encryption client to decrypt the email after retrieving it from Amazon S3, as the service has no access to use your Amazon Web Services KMS keys for decryption. This encryption client is currently available with the [Amazon Web Services SDK for Java](http://aws.amazon.com/sdk-for-java/) and [Amazon Web Services SDK for Ruby](http://aws.amazon.com/sdk-for-ruby/) only. For more information about client-side encryption using Amazon Web Services KMS managed keys, see the [Amazon S3 Developer Guide](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingClientSideEncryption.html). |
| `IamRoleArn` | string | no | length 20..2048; pattern `^arn:[\w-]+:iam::[0-9]+:role(\u002F)([\u0021-\u007E]+\u002F)?([\w+=,.@-]+)$` | The ARN of the IAM role to be used by Amazon Simple Email Service while writing to the Amazon S3 bucket, optionally encrypting your mail via the provided customer managed key, and publishing to the Amazon SNS topic. This role should have access to the following APIs:<br>- `s3:PutObject`, `kms:Encrypt` and `kms:GenerateDataKey` for the given Amazon S3 bucket.<br>- `kms:GenerateDataKey` for the given Amazon Web Services KMS customer managed key.<br>- `sns:Publish` for the given Amazon SNS topic.<br>Note:<br>If an IAM role ARN is provided, the role (and only the role) is used to access all the given resources (Amazon S3 bucket, Amazon Web Services KMS customer managed key and Amazon SNS topic). Therefore, setting up individual resource access permissions is not required. |

### SNSAction

- Kind: structure
- When included in a receipt rule, this action publishes a notification to Amazon Simple Notification Service (Amazon SNS). This action includes a complete copy of the email content in the Amazon SNS notifications. Amazon SNS notifications for all other actions simply provide information about the email. They do not include the email content itself.<br>If you own the Amazon SNS topic, you don't need to do anything to give Amazon SES permission to publish emails to it. However, if you don't own the Amazon SNS topic, you need to attach a policy to the topic to give Amazon SES permissions to access it. For information about giving permissions, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-permissions.html).<br>Important:<br>You can only publish emails that are 150 KB or less (including the header) to Amazon SNS. Larger emails bounce. If you anticipate emails larger than 150 KB, use the S3 action instead.<br>For information about using a receipt rule to publish an Amazon SNS notification, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-action-sns.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon SNS topic to notify. You can find the ARN of a topic by using the [ListTopics](https://docs.aws.amazon.com/sns/latest/api/API_ListTopics.html) operation in Amazon SNS.<br>For more information about Amazon SNS topics, see the [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/CreateTopic.html). |
| `Encoding` | [SNSActionEncoding](shapes-1.md#snsactionencoding) | no |  | The encoding to use for the email within the Amazon SNS notification. UTF-8 is easier to use, but may not preserve all special characters when a message was encoded with a different encoding format. Base64 preserves all special characters. The default value is UTF-8. |

### SNSActionEncoding

- Kind: enum

| Value | Description |
|---|---|
| `UTF-8` |  |
| `Base64` |  |

### SNSDestination

- Kind: structure
- Contains the topic ARN associated with an Amazon Simple Notification Service (Amazon SNS) event destination.<br>Event destinations, such as Amazon SNS, are associated with configuration sets, which enable you to publish email sending events. For information about using configuration sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicARN` | string | yes |  | The ARN of the Amazon SNS topic for email sending events. You can find the ARN of a topic by using the [ListTopics](https://docs.aws.amazon.com/sns/latest/api/API_ListTopics.html) Amazon SNS operation.<br>For more information about Amazon SNS topics, see the [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/CreateTopic.html). |

### SendDataPoint

- Kind: structure
- Represents sending statistics data. Each `SendDataPoint` contains statistics for a 15-minute period of sending activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | no |  | Time of the data point. |
| `DeliveryAttempts` | long | no | model default `0` | Number of emails that have been sent. |
| `Bounces` | long | no | model default `0` | Number of emails that have bounced. |
| `Complaints` | long | no | model default `0` | Number of unwanted emails that were rejected by recipients. |
| `Rejects` | long | no | model default `0` | Number of emails rejected by Amazon SES. |

### StopAction

- Kind: structure
- When included in a receipt rule, this action terminates the evaluation of the receipt rule set and, optionally, publishes a notification to Amazon Simple Notification Service (Amazon SNS).<br>For information about setting a stop action in a receipt rule, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-action-stop.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [StopScope](shapes-1.md#stopscope) | yes |  | The scope of the StopAction. The only acceptable value is `RuleSet`. |
| `TopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon SNS topic to notify when the stop action is taken. You can find the ARN of a topic by using the [ListTopics](https://docs.aws.amazon.com/sns/latest/api/API_ListTopics.html) Amazon SNS operation.<br>For more information about Amazon SNS topics, see the [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/CreateTopic.html). |

### StopScope

- Kind: enum

| Value | Description |
|---|---|
| `RuleSet` |  |

### Template

- Kind: structure
- The content of the email, composed of a subject line and either an HTML part or a text-only part.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes |  | The name of the template. You use this name when you send email using the `SendTemplatedEmail` or `SendBulkTemplatedEmail` operations. |
| `SubjectPart` | string | no |  | The subject line of the email. |
| `TextPart` | string | no |  | The email body that is visible to recipients whose email clients do not display HTML content. |
| `HtmlPart` | string | no |  | The HTML body of the email. |

### TemplateDoesNotExistException

- Kind: structure (error, client, HTTP 400)
- Indicates that the Template object you specified does not exist in your Amazon SES account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | no |  |  |
| `message` | string | no |  |  |

### TemplateMetadata

- Kind: structure
- Contains information about an email template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the template. |
| `CreatedTimestamp` | timestamp | no |  | The time and date the template was created. |

### TlsPolicy

- Kind: enum

| Value | Description |
|---|---|
| `Require` |  |
| `Optional` |  |

### TrackingOptions

- Kind: structure
- A domain that is used to redirect email recipients to an Amazon SES-operated domain. This domain captures open and click events generated by Amazon SES emails.<br>For more information, see [Configuring Custom Domains to Handle Open and Click Tracking](https://docs.aws.amazon.com/ses/latest/dg/configure-custom-open-click-domains.html) in the Amazon SES Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomRedirectDomain` | string | no |  | The custom subdomain that is used to redirect email recipients to the Amazon SES event tracking domain. |

### TrackingOptionsAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- Indicates that the configuration set you specified already contains a TrackingOptions object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | no |  | Indicates that a TrackingOptions object already exists in the specified configuration set. |
| `message` | string | no |  |  |

### TrackingOptionsDoesNotExistException

- Kind: structure (error, client, HTTP 400)
- Indicates that the TrackingOptions object you specified does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | no |  | Indicates that a TrackingOptions object does not exist in the specified configuration set. |
| `message` | string | no |  |  |

### VerificationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Success` |  |
| `Failed` |  |
| `TemporaryFailure` |  |
| `NotStarted` |  |

### WorkmailAction

- Kind: structure
- When included in a receipt rule, this action calls Amazon WorkMail and, optionally, publishes a notification to Amazon Simple Notification Service (Amazon SNS). It usually isn't necessary to set this up manually, because Amazon WorkMail adds the rule automatically during its setup procedure.<br>For information using a receipt rule to call Amazon WorkMail, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-action-workmail.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon SNS topic to notify when the WorkMail action is called. You can find the ARN of a topic by using the [ListTopics](https://docs.aws.amazon.com/sns/latest/api/API_ListTopics.html) operation in Amazon SNS.<br>For more information about Amazon SNS topics, see the [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/CreateTopic.html). |
| `OrganizationArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon WorkMail organization. Amazon WorkMail ARNs use the following format:<br>`arn:aws:workmail:<region>:<awsAccountId>:organization/<workmailOrganizationId>`<br>You can find the ID of your organization by using the [ListOrganizations](https://docs.aws.amazon.com/workmail/latest/APIReference/API_ListOrganizations.html) operation in Amazon WorkMail. Amazon WorkMail organization IDs begin with "`m-`", followed by a string of alphanumeric characters.<br>For information about Amazon WorkMail organizations, see the [Amazon WorkMail Administrator Guide](https://docs.aws.amazon.com/workmail/latest/adminguide/organizations_overview.html). |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ses/service/2010-12-01/ses-2010-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
