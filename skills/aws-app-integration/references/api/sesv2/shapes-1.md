---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json
---

# Amazon Simple Email Service data types (sesv2) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sesv2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json#L3555-L3561 (shape `DefaultSigningScheme`, lines 3555-3561 of the model file, verbatim):

```json
    "com.amazonaws.sesv2#DefaultSigningScheme": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Specifies the default signing scheme, in which Amazon SES API v2 doesn't apply S/MIME signing to\n            messages sent with the configuration set.</p>"
      }
    },
```

## Options / Props

### AccountDetails

- Kind: structure
- An object that contains information about your account details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MailType` | [MailType](shapes-1.md#mailtype) | no |  | The type of email your account is sending. The mail type can be one of the following:<br>- `MARKETING` – Most of your sending traffic is to keep your customers informed of your latest offering.<br>- `TRANSACTIONAL` – Most of your sending traffic is to communicate during a transaction with a customer. |
| `WebsiteURL` | string | no | length 1..1000; pattern `^(([^:/?#]+):)?(//([^/?#]*))?([^?#]*)(\?([^#]*))?(#(.*))?$`; sensitive | The URL of your website. This information helps us better understand the type of content that you plan to send. |
| `ContactLanguage` | [ContactLanguage](shapes-1.md#contactlanguage) | no |  | The language you would prefer for the case. The contact language can be one of `EN` or `JA`. |
| `UseCaseDescription` | string | no | length 0..5000; sensitive | A description of the types of email that you plan to send. |
| `AdditionalContactEmailAddresses` | list<string> | no | length 1..4; sensitive | Additional email addresses where updates are sent about your account review process. |
| `ReviewDetails` | [ReviewDetails](shapes-1.md#reviewdetails) | no |  | Information about the review of the latest details you submitted. |

### AccountSharedPoolDeliveryMode

- Kind: enum
- The shared pool delivery mode for an Amazon SES account. See `PutAccountDeliveryAttributesRequest$SharedPoolDeliveryMode` for the list of supported values and their meanings.

| Value | Description |
|---|---|
| `GLOBAL` |  |
| `REGIONAL` |  |

### AccountSuspendedException

- Kind: structure (error, client, HTTP 400)
- The message can't be sent because the account's ability to send email has been permanently restricted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- The resource specified in your request already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ArchivingOptions

- Kind: structure
- Used to associate a configuration set with a MailManager archive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveArn` | string | no | length 20..1011; pattern `^arn:(aws\|aws-[a-z-]+):ses:[a-z]{2,4}-[a-z-]+-[0-9]:[0-9]{1,20}:mailmanager-archive/a-[a-z0-9]{24,62}$` | The Amazon Resource Name (ARN) of the MailManager archive where the Amazon SES API v2 will archive sent emails. |

### Attachment

- Kind: structure
- Contains metadata and attachment raw content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RawContent` | blob | yes |  | The raw data of the attachment. It needs to be base64-encoded if you are accessing Amazon SES directly through the HTTPS interface. If you are accessing Amazon SES using an Amazon Web Services SDK, the SDK takes care of the base 64-encoding for you. |
| `ContentDisposition` | [AttachmentContentDisposition](shapes-1.md#attachmentcontentdisposition) | no |  | A standard descriptor indicating how the attachment should be rendered in the email. Supported values: `ATTACHMENT` or `INLINE`. |
| `FileName` | string | yes | length 0..255 | The file name for the attachment as it will appear in the email. Amazon SES restricts certain file extensions. To ensure attachments are accepted, check the [Unsupported attachment types](https://docs.aws.amazon.com/ses/latest/dg/mime-types.html) in the Amazon SES Developer Guide. |
| `ContentDescription` | string | no | length 0..1000 | A brief description of the attachment content. |
| `ContentId` | string | no | length 1..78 | Unique identifier for the attachment, used for referencing attachments with INLINE disposition in HTML content. |
| `ContentTransferEncoding` | [AttachmentContentTransferEncoding](shapes-1.md#attachmentcontenttransferencoding) | no |  | Specifies how the attachment is encoded. Supported values: `BASE64`, `QUOTED_PRINTABLE`, `SEVEN_BIT`. |
| `ContentType` | string | no | length 1..78 | The MIME type of the attachment.<br>Note:<br>Example: `application/pdf`, `image/jpeg` |

### AttachmentContentDisposition

- Kind: enum

| Value | Description |
|---|---|
| `ATTACHMENT` |  |
| `INLINE` |  |

### AttachmentContentTransferEncoding

- Kind: enum

| Value | Description |
|---|---|
| `BASE64` |  |
| `QUOTED_PRINTABLE` |  |
| `SEVEN_BIT` |  |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The input you provided is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BatchGetMetricDataQuery

- Kind: structure
- Represents a single metric data query to include in a batch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255 | The query identifier. |
| `Namespace` | [MetricNamespace](shapes-1.md#metricnamespace) | yes |  | The query namespace - e.g. `VDM` |
| `Metric` | [Metric](shapes-1.md#metric) | yes |  | The queried metric. This can be one of the following:<br>- `SEND` – Emails sent eligible for tracking in the VDM dashboard. This excludes emails sent to the mailbox simulator and emails addressed to more than one recipient.<br>- `COMPLAINT` – Complaints received for your account. This excludes complaints from the mailbox simulator, those originating from your account-level suppression list (if enabled), and those for emails addressed to more than one recipient<br>- `PERMANENT_BOUNCE` – Permanent bounces - i.e. feedback received for emails sent to non-existent mailboxes. Excludes bounces from the mailbox simulator, those originating from your account-level suppression list (if enabled), and those for emails addressed to more than one recipient.<br>- `TRANSIENT_BOUNCE` – Transient bounces - i.e. feedback received for delivery failures excluding issues with non-existent mailboxes. Excludes bounces from the mailbox simulator, and those for emails addressed to more than one recipient.<br>- `OPEN` – Unique open events for emails including open trackers. Excludes opens for emails addressed to more than one recipient.<br>- `CLICK` – Unique click events for emails including wrapped links. Excludes clicks for emails addressed to more than one recipient.<br>- `DELIVERY` – Successful deliveries for email sending attempts. Excludes deliveries to the mailbox simulator and for emails addressed to more than one recipient.<br>- `DELIVERY_OPEN` – Successful deliveries for email sending attempts. Excludes deliveries to the mailbox simulator, for emails addressed to more than one recipient, and emails without open trackers.<br>- `DELIVERY_CLICK` – Successful deliveries for email sending attempts. Excludes deliveries to the mailbox simulator, for emails addressed to more than one recipient, and emails without click trackers.<br>- `DELIVERY_COMPLAINT` – Successful deliveries for email sending attempts. Excludes deliveries to the mailbox simulator, for emails addressed to more than one recipient, and emails addressed to recipients hosted by ISPs with which Amazon SES does not have a feedback loop agreement. |
| `Dimensions` | map<[MetricDimensionName](shapes-1.md#metricdimensionname), string> | no | length 1..3 | An object that contains mapping between `MetricDimensionName` and `MetricDimensionValue` to filter metrics by. |
| `StartDate` | timestamp | yes |  | Represents the start date for the query interval. |
| `EndDate` | timestamp | yes |  | Represents the end date for the query interval. |

### BehaviorOnMxFailure

- Kind: enum
- The action to take if the required MX record can't be found when you send an email. When you set this value to `USE_DEFAULT_VALUE`, the mail is sent using amazonses.com as the MAIL FROM domain. When you set this value to `REJECT_MESSAGE`, the Amazon SES API v2 returns a `MailFromDomainNotVerifiedException` error, and doesn't attempt to deliver the email.<br>These behaviors are taken when the custom MAIL FROM domain configuration is in the `PENDING`, `FAILED`, and `TEMPORARY_FAILURE` states.

| Value | Description |
|---|---|
| `USE_DEFAULT_VALUE` |  |
| `REJECT_MESSAGE` |  |

### BlacklistEntry

- Kind: structure
- An object that contains information about a blacklisting event that impacts one of the dedicated IP addresses that is associated with your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RblName` | string | no |  | The name of the blacklist that the IP address appears on. |
| `ListingTime` | timestamp | no |  | The time when the blacklisting event occurred. |
| `Description` | string | no |  | Additional information about the blacklisting event, as provided by the blacklist maintainer. |

### Body

- Kind: structure
- Represents the body of the email message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | [Content](shapes-1.md#content) | no |  | An object that represents the version of the message that is displayed in email clients that don't support HTML, or clients where the recipient has disabled HTML rendering. |
| `Html` | [Content](shapes-1.md#content) | no |  | An object that represents the version of the message that is displayed in email clients that support HTML. HTML messages can include formatted text, hyperlinks, images, and more. |

### Bounce

- Kind: structure
- Information about a `Bounce` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BounceType` | [BounceType](shapes-1.md#bouncetype) | no |  | The type of the bounce, as determined by SES. Can be one of `UNDETERMINED`, `TRANSIENT`, or `PERMANENT` |
| `BounceSubType` | string | no |  | The subtype of the bounce, as determined by SES. |
| `DiagnosticCode` | string | no |  | The status code issued by the reporting Message Transfer Authority (MTA). This field only appears if a delivery status notification (DSN) was attached to the bounce and the `Diagnostic-Code` was provided in the DSN. |

### BounceType

- Kind: enum

| Value | Description |
|---|---|
| `UNDETERMINED` |  |
| `TRANSIENT` |  |
| `PERMANENT` |  |

### BulkEmailEntry

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | [Destination](shapes-1.md#destination) | yes |  | Represents the destination of the message, consisting of To:, CC:, and BCC: fields.<br>Note:<br>Amazon SES does not support the SMTPUTF8 extension, as described in [RFC6531](https://tools.ietf.org/html/rfc6531). For this reason, the local part of a destination email address (the part of the email address that precedes the @ sign) may only contain [7-bit ASCII characters](https://en.wikipedia.org/wiki/Email_address#Local-part). If the domain part of an address (the part after the @ sign) contains non-ASCII characters, they must be encoded using Punycode, as described in [RFC3492](https://tools.ietf.org/html/rfc3492.html). |
| `ReplacementTags` | list<[MessageTag](shapes-1.md#messagetag)> | no |  | A list of tags, in the form of name/value pairs, to apply to an email that you send using the `SendBulkEmail` operation. Tags correspond to characteristics of the email that you define, so that you can publish email sending events. |
| `ReplacementEmailContent` | [ReplacementEmailContent](shapes-1.md#replacementemailcontent) | no |  | The `ReplacementEmailContent` associated with a `BulkEmailEntry`. |
| `ReplacementHeaders` | list<[MessageHeader](shapes-1.md#messageheader)> | no | length 0..15 | The list of message headers associated with the `BulkEmailEntry` data type.<br>- Headers Not Present in `BulkEmailEntry`: If a header is specified in [`Template`](https://docs.aws.amazon.com/ses/latest/APIReference-V2/API_Template.html) but not in `BulkEmailEntry`, the header from `Template` will be added to the outgoing email.<br>- Headers Present in `BulkEmailEntry`: If a header is specified in `BulkEmailEntry`, it takes precedence over any header of the same name specified in [`Template`](https://docs.aws.amazon.com/ses/latest/APIReference-V2/API_Template.html):<br>- If the header is also defined within `Template`, the value from `BulkEmailEntry` will replace the header's value in the email.<br>- If the header is not defined within `Template`, it will simply be added to the email as specified in `BulkEmailEntry`. |

### BulkEmailEntryResult

- Kind: structure
- The result of the `SendBulkEmail` operation of each specified `BulkEmailEntry`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [BulkEmailStatus](shapes-1.md#bulkemailstatus) | no |  | The status of a message sent using the `SendBulkEmail` operation.<br>Possible values for this parameter include:<br>- `SUCCESS` – Amazon SES accepted the message, and will attempt to deliver it to the recipients.<br>- `MESSAGE_REJECTED` – The message was rejected because it contained a virus.<br>- `MAIL_FROM_DOMAIN_NOT_VERIFIED` – The sender's email address or domain was not verified.<br>- `CONFIGURATION_SET_NOT_FOUND` – The configuration set you specified does not exist.<br>- `TEMPLATE_NOT_FOUND` – The template you specified does not exist.<br>- `ACCOUNT_SUSPENDED` – Your account has been shut down because of issues related to your email sending practices.<br>- `ACCOUNT_THROTTLED` – The number of emails you can send has been reduced because your account has exceeded its allocated sending limit.<br>- `ACCOUNT_DAILY_QUOTA_EXCEEDED` – You have reached or exceeded the maximum number of emails you can send from your account in a 24-hour period.<br>- `INVALID_SENDING_POOL_NAME` – The configuration set you specified refers to an IP pool that does not exist.<br>- `ACCOUNT_SENDING_PAUSED` – Email sending for the Amazon SES account was disabled using the [PutAccountSendingAttributes](https://docs.aws.amazon.com/ses/latest/APIReference-V2/API_PutAccountSendingAttributes.html) operation.<br>- `CONFIGURATION_SET_SENDING_PAUSED` – Email sending for this configuration set was disabled using the [PutConfigurationSetSendingOptions](https://docs.aws.amazon.com/ses/latest/APIReference-V2/API_PutConfigurationSetSendingOptions.html) operation.<br>- `INVALID_PARAMETER` – One or more of the parameters you specified when calling this operation was invalid. See the error message for additional information.<br>- `TRANSIENT_FAILURE` – Amazon SES was unable to process your request because of a temporary issue.<br>- `FAILED` – Amazon SES was unable to process your request. See the error message for additional information. |
| `Error` | string | no |  | A description of an error that prevented a message being sent using the `SendBulkEmail` operation. |
| `MessageId` | string | no |  | The unique message identifier returned from the `SendBulkEmail` operation. |

### BulkEmailStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `MESSAGE_REJECTED` |  |
| `MAIL_FROM_DOMAIN_NOT_VERIFIED` |  |
| `CONFIGURATION_SET_NOT_FOUND` |  |
| `TEMPLATE_NOT_FOUND` |  |
| `ACCOUNT_SUSPENDED` |  |
| `ACCOUNT_THROTTLED` |  |
| `ACCOUNT_DAILY_QUOTA_EXCEEDED` |  |
| `INVALID_SENDING_POOL_NAME` |  |
| `ACCOUNT_SENDING_PAUSED` |  |
| `CONFIGURATION_SET_SENDING_PAUSED` |  |
| `INVALID_PARAMETER` |  |
| `TRANSIENT_FAILURE` |  |
| `FAILED` |  |

### CloudWatchDestination

- Kind: structure
- An object that defines an Amazon CloudWatch destination for email events. You can use Amazon CloudWatch to monitor and gain insights on your email sending metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DimensionConfigurations` | list<[CloudWatchDimensionConfiguration](shapes-1.md#cloudwatchdimensionconfiguration)> | yes |  | An array of objects that define the dimensions to use when you send email events to Amazon CloudWatch. |

### CloudWatchDimensionConfiguration

- Kind: structure
- An object that defines the dimension configuration to use when you send email events to Amazon CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DimensionName` | string | yes |  | The name of an Amazon CloudWatch dimension associated with an email sending metric. The name has to meet the following criteria:<br>- It can only contain ASCII letters (a–z, A–Z), numbers (0–9), underscores (\_), or dashes (-).<br>- It can contain no more than 255 characters. |
| `DimensionValueSource` | [DimensionValueSource](shapes-1.md#dimensionvaluesource) | yes |  | The location where the Amazon SES API v2 finds the value of a dimension to publish to Amazon CloudWatch. To use the message tags that you specify using an `X-SES-MESSAGE-TAGS` header or a parameter to the `SendEmail` or `SendBulkEmail` operation, choose `MESSAGE_TAG`. To use your own email headers, choose `EMAIL_HEADER`. To use link tags, choose `LINK_TAG`. |
| `DefaultDimensionValue` | string | yes |  | The default value of the dimension that is published to Amazon CloudWatch if you don't provide the value of the dimension when you send an email. This value has to meet the following criteria:<br>- Can only contain ASCII letters (a–z, A–Z), numbers (0–9), underscores (\_), or dashes (-), at signs (@), and periods (.).<br>- It can contain no more than 255 characters. |

### Complaint

- Kind: structure
- Information about a `Complaint` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplaintSubType` | string | no |  | Can either be `null` or `OnAccountSuppressionList`. If the value is `OnAccountSuppressionList`, SES accepted the message, but didn't attempt to send it because it was on the account-level suppression list. |
| `ComplaintFeedbackType` | string | no |  | The value of the `Feedback-Type` field from the feedback report received from the ISP. |

### ConcurrentModificationException

- Kind: structure (error, server, HTTP 500)
- The resource is being modified by another operation or thread.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConfigurationSetFilterKey

- Kind: enum
- The filter key to use when listing configuration sets. This can be one of the following:<br>- `CONFIGURATION_SET_NAME_CONTAINS` – Filter by a substring of the configuration set name.

| Value | Description |
|---|---|
| `CONFIGURATION_SET_NAME_CONTAINS` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- If there is already an ongoing account details update under review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ContactLanguage

- Kind: enum

| Value | Description |
|---|---|
| `EN` |  |
| `JA` |  |

### ContactList

- Kind: structure
- A list that contains contacts that have subscribed to a particular topic or topics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactListName` | string | no |  | The name of the contact list. |
| `LastUpdatedTimestamp` | timestamp | no |  | A timestamp noting the last time the contact list was updated. |

### ContactListDestination

- Kind: structure
- An object that contains details about the action of a contact list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactListName` | string | yes |  | The name of the contact list. |
| `ContactListImportAction` | [ContactListImportAction](shapes-1.md#contactlistimportaction) | yes |  | >The type of action to perform on the addresses. The following are the possible values:<br>- PUT: add the addresses to the contact list. If the record already exists, it will override it with the new value.<br>- DELETE: remove the addresses from the contact list. |
| `EmailAddressValidation` | [EmailAddressValidation](shapes-2.md#emailaddressvalidation) | no |  | The email address validation options for the import job. Use these options to import only the contacts whose email addresses meet a confidence threshold. You can specify these options only when `ContactListImportAction` is `PUT`. Otherwise, Amazon SES API v2 rejects the request with a `BadRequestException`. |

### ContactListImportAction

- Kind: enum

| Value | Description |
|---|---|
| `DELETE` |  |
| `PUT` |  |

### Content

- Kind: structure
- An object that represents the content of the email, and optionally a character set specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | string | yes |  | The content of the message itself. |
| `Charset` | string | no |  | The character set for the content. Because of the constraints of the SMTP protocol, Amazon SES uses 7-bit ASCII by default. If the text includes characters outside of the ASCII range, you have to specify a character set. For example, you could specify `UTF-8`, `ISO-8859-1`, or `Shift_JIS`. |

### CustomVerificationEmailTemplateMetadata

- Kind: structure
- Contains information about a custom verification email template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | no | length 1.. | The name of the custom verification email template. |
| `FromEmailAddress` | string | no |  | The email address that the custom verification email is sent from. |
| `TemplateSubject` | string | no |  | The subject line of the custom verification email. |
| `SuccessRedirectionURL` | string | no |  | The URL that the recipient of the verification email is sent to if his or her address is successfully verified. |
| `FailureRedirectionURL` | string | no |  | The URL that the recipient of the verification email is sent to if his or her address is not successfully verified. |

### DashboardAttributes

- Kind: structure
- An object containing additional settings for your VDM configuration as applicable to the Dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngagementMetrics` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Specifies the status of your VDM engagement metrics collection. Can be one of the following:<br>- `ENABLED` – Amazon SES enables engagement metrics for your account.<br>- `DISABLED` – Amazon SES disables engagement metrics for your account. |

### DashboardOptions

- Kind: structure
- An object containing additional settings for your VDM configuration as applicable to the Dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngagementMetrics` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Specifies the status of your VDM engagement metrics collection. Can be one of the following:<br>- `ENABLED` – Amazon SES enables engagement metrics for the configuration set.<br>- `DISABLED` – Amazon SES disables engagement metrics for the configuration set. |

### DataFormat

- Kind: enum
- The data format of a file, can be one of the following:<br>- `CSV` – A comma-separated values file.<br>- `JSON` – A JSON file.

| Value | Description |
|---|---|
| `CSV` |  |
| `JSON` |  |

### DefaultSigningScheme

- Kind: structure
- Specifies the default signing scheme, in which Amazon SES API v2 doesn't apply S/MIME signing to messages sent with the configuration set.

(no members)

### DeliverabilityDashboardAccountStatus

- Kind: enum
- The current status of your Deliverability dashboard subscription. If this value is `PENDING_EXPIRATION`, your subscription is scheduled to expire at the end of the current calendar month.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PENDING_EXPIRATION` |  |
| `DISABLED` |  |

### DeliverabilityTestReport

- Kind: structure
- An object that contains metadata related to a predictive inbox placement test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportId` | string | no |  | A unique string that identifies the predictive inbox placement test. |
| `ReportName` | string | no |  | A name that helps you identify a predictive inbox placement test report. |
| `Subject` | string | no |  | The subject line for an email that you submitted in a predictive inbox placement test. |
| `FromEmailAddress` | string | no |  | The sender address that you specified for the predictive inbox placement test. |
| `CreateDate` | timestamp | no |  | The date and time when the predictive inbox placement test was created. |
| `DeliverabilityTestStatus` | [DeliverabilityTestStatus](shapes-1.md#deliverabilityteststatus) | no |  | The status of the predictive inbox placement test. If the status is `IN_PROGRESS`, then the predictive inbox placement test is currently running. Predictive inbox placement tests are usually complete within 24 hours of creating the test. If the status is `COMPLETED`, then the test is finished, and you can use the `GetDeliverabilityTestReport` operation to view the results of the test. |

### DeliverabilityTestStatus

- Kind: enum
- The status of a predictive inbox placement test. If the status is `IN_PROGRESS`, then the predictive inbox placement test is currently running. Predictive inbox placement tests are usually complete within 24 hours of creating the test. If the status is `COMPLETED`, then the test is finished, and you can use the `GetDeliverabilityTestReport` operation to view the results of the test.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |

### DeliveryAttributes

- Kind: structure
- The delivery attributes that apply to your Amazon SES account in the current Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharedPoolDeliveryMode` | [AccountSharedPoolDeliveryMode](shapes-1.md#accountsharedpooldeliverymode) | no |  | The shared pool delivery mode for your Amazon SES account in the current Amazon Web Services Region. This mode applies to email that you send from shared IP addresses. Can be one of the following:<br>- `GLOBAL` – Amazon SES delivers from your sending Region first and, when it improves your deliverability, also uses Amazon SES shared IP addresses with established sending history in other Amazon Web Services Regions within the same Amazon Web Services partition.<br>- `REGIONAL` – Amazon SES delivers your email only from shared IP addresses in your sending Region.<br>Accounts that start sending in a Region on or after the launch of Global Shared Delivery use `GLOBAL` in that Region. |

### DeliveryEventType

- Kind: enum
- The type of delivery events:<br>- `SEND` - The send request was successful and SES will attempt to deliver the message to the recipient’s mail server. (If account-level or global suppression is being used, SES will still count it as a send, but delivery is suppressed.)<br>- `DELIVERY` - SES successfully delivered the email to the recipient's mail server. Excludes deliveries to the mailbox simulator and emails addressed to more than one recipient.<br>- `TRANSIENT_BOUNCE` - Feedback received for delivery failures excluding issues with non-existent mailboxes. Excludes bounces from the mailbox simulator, and those from emails addressed to more than one recipient.<br>- `PERMANENT_BOUNCE` - Feedback received for emails sent to non-existent mailboxes. Excludes bounces from the mailbox simulator, those originating from your account-level suppression list (if enabled), and those from emails addressed to more than one recipient.<br>- `UNDETERMINED_BOUNCE` - SES was unable to determine the bounce reason.<br>- `COMPLAINT` - Complaint received for the email. This excludes complaints from the mailbox simulator, those originating from your account-level suppression list (if enabled), and those from emails addressed to more than one recipient.

| Value | Description |
|---|---|
| `SEND` |  |
| `DELIVERY` |  |
| `TRANSIENT_BOUNCE` |  |
| `PERMANENT_BOUNCE` |  |
| `UNDETERMINED_BOUNCE` |  |
| `COMPLAINT` |  |

### Destination

- Kind: structure
- An object that describes the recipients for an email.<br>Note:<br>Amazon SES does not support the SMTPUTF8 extension, as described in [RFC6531](https://tools.ietf.org/html/rfc6531). For this reason, the local part of a destination email address (the part of the email address that precedes the @ sign) may only contain [7-bit ASCII characters](https://en.wikipedia.org/wiki/Email_address#Local-part). If the domain part of an address (the part after the @ sign) contains non-ASCII characters, they must be encoded using Punycode, as described in [RFC3492](https://tools.ietf.org/html/rfc3492.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ToAddresses` | list<string> | no |  | An array that contains the email addresses of the "To" recipients for the email. |
| `CcAddresses` | list<string> | no |  | An array that contains the email addresses of the "CC" (carbon copy) recipients for the email. |
| `BccAddresses` | list<string> | no |  | An array that contains the email addresses of the "BCC" (blind carbon copy) recipients for the email. |

### Details

- Kind: structure
- An object that contains configuration details of multi-region endpoint (global-endpoint).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoutesDetails` | list<[RouteDetails](shapes-1.md#routedetails)> | yes |  | A list of route configuration details. Must contain exactly one route configuration. |

### DimensionValueSource

- Kind: enum
- The location where the Amazon SES API v2 finds the value of a dimension to publish to Amazon CloudWatch. To use the message tags that you specify using an `X-SES-MESSAGE-TAGS` header or a parameter to the `SendEmail` or `SendBulkEmail` operation, choose `MESSAGE_TAG`. To use your own email headers, choose `EMAIL_HEADER`. To use link tags, choose `LINK_TAG`.

| Value | Description |
|---|---|
| `MESSAGE_TAG` |  |
| `EMAIL_HEADER` |  |
| `LINK_TAG` |  |

### DkimAttributes

- Kind: structure
- An object that contains information about the DKIM authentication status for an email identity.<br>Amazon SES determines the authentication status by searching for specific records in the DNS configuration for the domain. If you used [Easy DKIM](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/easy-dkim.html) to set up DKIM authentication, Amazon SES tries to find three unique CNAME records in the DNS configuration for your domain. If you provided a public key to perform DKIM authentication, Amazon SES tries to find a TXT record that uses the selector that you specified. The value of the TXT record must be a public key that's paired with the private key that you specified in the process of creating the identity

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SigningEnabled` | boolean | no | model default `false` | If the value is `true`, then the messages that you send from the identity are signed using DKIM. If the value is `false`, then the messages that you send from the identity aren't DKIM-signed. |
| `Status` | [DkimStatus](shapes-1.md#dkimstatus) | no |  | Describes whether or not Amazon SES has successfully located the DKIM records in the DNS records for the domain. The status can be one of the following:<br>- `PENDING` – The verification process was initiated, but Amazon SES hasn't yet detected the DKIM records in the DNS configuration for the domain.<br>- `SUCCESS` – The verification process completed successfully.<br>- `FAILED` – The verification process failed. This typically occurs when Amazon SES fails to find the DKIM records in the DNS configuration of the domain.<br>- `TEMPORARY_FAILURE` – A temporary issue is preventing Amazon SES from determining the DKIM authentication status of the domain.<br>- `NOT_STARTED` – The DKIM verification process hasn't been initiated for the domain. |
| `Tokens` | list<string> | no |  | If you used [Easy DKIM](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/easy-dkim.html) to configure DKIM authentication for the domain, then this object contains a set of unique strings that you use to create a set of CNAME records that you add to the DNS configuration for your domain. When Amazon SES detects these records in the DNS configuration for your domain, the DKIM authentication process is complete.<br>If you configured DKIM authentication for the domain by providing your own public-private key pair, then this object contains the selector for the public key.<br>Regardless of the DKIM authentication method you use, Amazon SES searches for the appropriate records in the DNS configuration of the domain for up to 72 hours. |
| `SigningHostedZone` | string | no |  | The hosted zone where Amazon SES publishes the DKIM public key TXT records for this email identity. This value indicates the DNS zone that customers must reference when configuring their CNAME records for DKIM authentication.<br>When configuring DKIM for your domain, create CNAME records in your DNS that point to the selectors in this hosted zone. For example:<br>`selector1._domainkey.yourdomain.com CNAME selector1.<SigningHostedZone>`<br>`selector2._domainkey.yourdomain.com CNAME selector2.<SigningHostedZone>`<br>`selector3._domainkey.yourdomain.com CNAME selector3.<SigningHostedZone>` |
| `SigningAttributesOrigin` | [DkimSigningAttributesOrigin](shapes-1.md#dkimsigningattributesorigin) | no |  | A string that indicates how DKIM was configured for the identity. These are the possible values:<br>- `AWS_SES` – Indicates that DKIM was configured for the identity by using [Easy DKIM](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/easy-dkim.html).<br>- `EXTERNAL` – Indicates that DKIM was configured for the identity by using Bring Your Own DKIM (BYODKIM).<br>- `AWS_SES_<REGION>` – Indicates that DKIM was configured for the identity by replicating the signing attributes of a parent identity in another Amazon Web Services Region, using [Deterministic Easy-DKIM (DEED)](https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-deed.html). `<REGION>` is the Amazon Web Services Region of the parent identity, in uppercase with each hyphen replaced by an underscore. Amazon SES uses this format for every Amazon Web Services Region in which it supports DEED. For example, a parent identity in `us-east-1` is reported as `AWS_SES_US_EAST_1`. |
| `NextSigningKeyLength` | [DkimSigningKeyLength](shapes-1.md#dkimsigningkeylength) | no |  | [Easy DKIM] The key length of the future DKIM key pair to be generated. This can be changed at most once per day. |
| `CurrentSigningKeyLength` | [DkimSigningKeyLength](shapes-1.md#dkimsigningkeylength) | no |  | [Easy DKIM] The key length of the DKIM key pair in use. |
| `LastKeyGenerationTimestamp` | timestamp | no |  | [Easy DKIM] The last time a key pair was generated for this identity. |

### DkimSigningAttributes

- Kind: structure
- An object that contains configuration for Bring Your Own DKIM (BYODKIM), or, for Easy DKIM

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainSigningSelector` | string | no | length 1..63; pattern `^(([a-zA-Z0-9]\|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9]))$` | [Bring Your Own DKIM] A string that's used to identify a public key in the DNS configuration for a domain. |
| `DomainSigningPrivateKey` | string | no | length 1..20480; pattern `^[a-zA-Z0-9+\/]+={0,2}$`; sensitive | [Bring Your Own DKIM] A private key that's used to generate a DKIM signature.<br>The private key must use 1024 or 2048-bit RSA encryption, and must be encoded using base64 encoding. |
| `NextSigningKeyLength` | [DkimSigningKeyLength](shapes-1.md#dkimsigningkeylength) | no |  | [Easy DKIM] The key length of the future DKIM key pair to be generated. This can be changed at most once per day. |
| `DomainSigningAttributesOrigin` | [DkimSigningAttributesOrigin](shapes-1.md#dkimsigningattributesorigin) | no |  | The attribute to use for configuring DKIM for the identity depends on the operation:<br>- For `PutEmailIdentityDkimSigningAttributes`:<br>- None of the values are allowed - use the [`SigningAttributesOrigin`](https://docs.aws.amazon.com/ses/latest/APIReference-V2/API_PutEmailIdentityDkimSigningAttributes.html#SES-PutEmailIdentityDkimSigningAttributes-request-SigningAttributesOrigin) parameter instead<br>- For `CreateEmailIdentity` when replicating a parent identity's DKIM configuration:<br>- Allowed values: All values except `AWS_SES` and `EXTERNAL`<br>- `AWS_SES` – Configure DKIM for the identity by using Easy DKIM.<br>- `EXTERNAL` – Configure DKIM for the identity by using Bring Your Own DKIM (BYODKIM).<br>- `AWS_SES_<REGION>` – Configure DKIM for the identity by replicating the signing attributes of a parent identity in another Amazon Web Services Region, using [Deterministic Easy-DKIM (DEED)](https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-deed.html). Replace `<REGION>` with the Amazon Web Services Region of the parent identity, in uppercase with each hyphen replaced by an underscore. You can specify any Amazon Web Services Region in which Amazon SES supports DEED. For example, to replicate from a parent identity in `us-east-1`, specify `AWS_SES_US_EAST_1`.<br>Note:<br>The parent identity must already exist in the specified Amazon Web Services Region and have Easy DKIM configured. |

### DkimSigningAttributesOrigin

- Kind: enum

| Value | Description |
|---|---|
| `AWS_SES` |  |
| `EXTERNAL` |  |
| `AWS_SES_AF_SOUTH_1` |  |
| `AWS_SES_EU_NORTH_1` |  |
| `AWS_SES_AP_SOUTH_1` |  |
| `AWS_SES_EU_WEST_3` |  |
| `AWS_SES_EU_WEST_2` |  |
| `AWS_SES_EU_SOUTH_1` |  |
| `AWS_SES_EU_WEST_1` |  |
| `AWS_SES_AP_NORTHEAST_3` |  |
| `AWS_SES_AP_NORTHEAST_2` |  |
| `AWS_SES_ME_SOUTH_1` |  |
| `AWS_SES_AP_NORTHEAST_1` |  |
| `AWS_SES_IL_CENTRAL_1` |  |
| `AWS_SES_SA_EAST_1` |  |
| `AWS_SES_CA_CENTRAL_1` |  |
| `AWS_SES_AP_SOUTHEAST_1` |  |
| `AWS_SES_AP_SOUTHEAST_2` |  |
| `AWS_SES_AP_SOUTHEAST_3` |  |
| `AWS_SES_EU_CENTRAL_1` |  |
| `AWS_SES_US_EAST_1` |  |
| `AWS_SES_US_EAST_2` |  |
| `AWS_SES_US_WEST_1` |  |
| `AWS_SES_US_WEST_2` |  |
| `AWS_SES_ME_CENTRAL_1` |  |
| `AWS_SES_AP_SOUTH_2` |  |
| `AWS_SES_EU_CENTRAL_2` |  |
| `AWS_SES_AP_SOUTHEAST_5` |  |
| `AWS_SES_CA_WEST_1` |  |
| `AWS_SES_US_GOV_EAST_1` |  |
| `AWS_SES_US_GOV_WEST_1` |  |

### DkimSigningKeyLength

- Kind: enum

| Value | Description |
|---|---|
| `RSA_1024_BIT` |  |
| `RSA_2048_BIT` |  |

### DkimStatus

- Kind: enum
- The DKIM authentication status of the identity. The status can be one of the following:<br>- `PENDING` – The verification process was initiated, but Amazon SES hasn't yet detected the DKIM records in the DNS configuration for the domain.<br>- `SUCCESS` – The verification process completed successfully.<br>- `FAILED` – The verification process failed. This typically occurs when Amazon SES fails to find the DKIM records in the DNS configuration of the domain.<br>- `TEMPORARY_FAILURE` – A temporary issue is preventing Amazon SES from determining the DKIM authentication status of the domain.<br>- `NOT_STARTED` – The DKIM verification process hasn't been initiated for the domain.

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `TEMPORARY_FAILURE` |  |
| `NOT_STARTED` |  |

### DomainDeliverabilityCampaign

- Kind: structure
- An object that contains the deliverability data for a specific campaign. This data is available for a campaign only if the campaign sent email by using a domain that the Deliverability dashboard is enabled for (`PutDeliverabilityDashboardOption` operation).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CampaignId` | string | no |  | The unique identifier for the campaign. The Deliverability dashboard automatically generates and assigns this identifier to a campaign. |
| `ImageUrl` | string | no |  | The URL of an image that contains a snapshot of the email message that was sent. |
| `Subject` | string | no |  | The subject line, or title, of the email message. |
| `FromAddress` | string | no | length 1.. | The verified email address that the email message was sent from. |
| `SendingIps` | list<string> | no |  | The IP addresses that were used to send the email message. |
| `FirstSeenDateTime` | timestamp | no |  | The first time when the email message was delivered to any recipient's inbox. This value can help you determine how long it took for a campaign to deliver an email message. |
| `LastSeenDateTime` | timestamp | no |  | The last time when the email message was delivered to any recipient's inbox. This value can help you determine how long it took for a campaign to deliver an email message. |
| `InboxCount` | long | no |  | The number of email messages that were delivered to recipients’ inboxes. |
| `SpamCount` | long | no |  | The number of email messages that were delivered to recipients' spam or junk mail folders. |
| `ReadRate` | double | no |  | The percentage of email messages that were opened by recipients. Due to technical limitations, this value only includes recipients who opened the message by using an email client that supports images. |
| `DeleteRate` | double | no |  | The percentage of email messages that were deleted by recipients, without being opened first. Due to technical limitations, this value only includes recipients who opened the message by using an email client that supports images. |
| `ReadDeleteRate` | double | no |  | The percentage of email messages that were opened and then deleted by recipients. Due to technical limitations, this value only includes recipients who opened the message by using an email client that supports images. |
| `ProjectedVolume` | long | no |  | The projected number of recipients that the email message was sent to. |
| `Esps` | list<string> | no |  | The major email providers who handled the email message. |

### DomainDeliverabilityTrackingOption

- Kind: structure
- An object that contains information about the Deliverability dashboard subscription for a verified domain that you use to send email and currently has an active Deliverability dashboard subscription. If a Deliverability dashboard subscription is active for a domain, you gain access to reputation, inbox placement, and other metrics for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no |  | A verified domain that’s associated with your Amazon Web Services account and currently has an active Deliverability dashboard subscription. |
| `SubscriptionStartDate` | timestamp | no |  | The date when you enabled the Deliverability dashboard for the domain. |
| `InboxPlacementTrackingOption` | [InboxPlacementTrackingOption](shapes-1.md#inboxplacementtrackingoption) | no |  | An object that contains information about the inbox placement data settings for the domain. |

### DomainIspPlacement

- Kind: structure
- An object that contains inbox placement data for email sent from one of your email domains to a specific email provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IspName` | string | no |  | The name of the email provider that the inbox placement data applies to. |
| `InboxRawCount` | long | no |  | The total number of messages that were sent from the selected domain to the specified email provider that arrived in recipients' inboxes. |
| `SpamRawCount` | long | no |  | The total number of messages that were sent from the selected domain to the specified email provider that arrived in recipients' spam or junk mail folders. |
| `InboxPercentage` | double | no |  | The percentage of messages that were sent from the selected domain to the specified email provider that arrived in recipients' inboxes. |
| `SpamPercentage` | double | no |  | The percentage of messages that were sent from the selected domain to the specified email provider that arrived in recipients' spam or junk mail folders. |

### EmailAddressInsightsConfidenceVerdict

- Kind: enum
- The confidence level of SES that the email address meets the validation criteria:<br>- `LOW` - Weak or no indication of the speciﬁc check (e.g., LOW for IsRoleAddress means the email is less likely to be a role-based address).<br>- `MEDIUM` - Moderate indication of the speciﬁc check (e.g., MEDIUM for IsDisposable means the email might be a disposable address).<br>- `HIGH` - Strong indication of the speciﬁc check (e.g., HIGH for IsRandomInput means the email is very likely randomly generated).

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### EmailAddressInsightsMailboxEvaluations

- Kind: structure
- Contains individual validation checks performed on an email address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HasValidSyntax` | [EmailAddressInsightsVerdict](shapes-1.md#emailaddressinsightsverdict) | no |  | Checks that the email address follows proper RFC standards and contains valid characters in the correct format. |
| `HasValidDnsRecords` | [EmailAddressInsightsVerdict](shapes-1.md#emailaddressinsightsverdict) | no |  | Checks that the domain exists, has valid DNS records, and is conﬁgured to receive email. |
| `MailboxExists` | [EmailAddressInsightsVerdict](shapes-1.md#emailaddressinsightsverdict) | no |  | Checks that the mailbox exists and can receive messages without actually sending an email. |
| `IsRoleAddress` | [EmailAddressInsightsVerdict](shapes-1.md#emailaddressinsightsverdict) | no |  | Identiﬁes role-based addresses (such as admin@, support@, or info@) that may have lower engagement rates. |
| `IsDisposable` | [EmailAddressInsightsVerdict](shapes-1.md#emailaddressinsightsverdict) | no |  | Checks disposable or temporary email addresses that could negatively impact your sender reputation. |
| `IsRandomInput` | [EmailAddressInsightsVerdict](shapes-1.md#emailaddressinsightsverdict) | no |  | Checks if the input appears to be random text. |

### EmailAddressInsightsVerdict

- Kind: structure
- Contains the overall validation verdict for an email address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfidenceVerdict` | [EmailAddressInsightsConfidenceVerdict](shapes-1.md#emailaddressinsightsconfidenceverdict) | no |  | The confidence level of the validation verdict. |

### EmailInsights

- Kind: structure
- An email's insights contain metadata and delivery information about a specific email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | string | no | length 1..320; sensitive | The recipient of the email. |
| `Isp` | string | no |  | The recipient's ISP (e.g., `Gmail`, `Yahoo`, etc.). |
| `Events` | list<[InsightsEvent](shapes-1.md#insightsevent)> | no |  | A list of events associated with the sent email. |

### EmailTemplateContent

- Kind: structure
- The content of the email, composed of a subject line, an HTML part, and a text-only part.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subject` | string | no |  | The subject line of the email. |
| `Text` | string | no |  | The email body that will be visible to recipients whose email clients do not display HTML. |
| `Html` | string | no |  | The HTML body of the email. |

### EmailTemplateMetadata

- Kind: structure
- Contains information about an email template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | no | length 1.. | The name of the template. |
| `CreatedTimestamp` | timestamp | no |  | The time and date the template was created. |

### EngagementEventType

- Kind: enum
- The type of delivery events:<br>- `OPEN` - Open event for emails including open trackers. Excludes opens for emails addressed to more than one recipient.<br>- `CLICK` - Click event for emails including wrapped links. Excludes clicks for emails addressed to more than one recipient.

| Value | Description |
|---|---|
| `OPEN` |  |
| `CLICK` |  |

### EventBridgeDestination

- Kind: structure
- An object that defines an Amazon EventBridge destination for email events. You can use Amazon EventBridge to send notifications when certain email events occur.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBusArn` | string | yes | length 1.. | The Amazon Resource Name (ARN) of the Amazon EventBridge bus to publish email events to. Only the default bus is supported. |

### EventDetails

- Kind: structure
- Contains a `Bounce` object if the event type is `BOUNCE`. Contains a `Complaint` object if the event type is `COMPLAINT`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bounce` | [Bounce](shapes-1.md#bounce) | no |  | Information about a `Bounce` event. |
| `Complaint` | [Complaint](shapes-1.md#complaint) | no |  | Information about a `Complaint` event. |

### EventType

- Kind: enum
- An email sending event type. For example, email sends, opens, and bounces are all email events.

| Value | Description |
|---|---|
| `SEND` |  |
| `REJECT` |  |
| `BOUNCE` |  |
| `COMPLAINT` |  |
| `DELIVERY` |  |
| `OPEN` |  |
| `CLICK` |  |
| `RENDERING_FAILURE` |  |
| `DELIVERY_DELAY` |  |
| `SUBSCRIPTION` |  |

### ExportDataSource

- Kind: structure
- An object that contains details about the data source of the export job. It can only contain one of `MetricsDataSource` or `MessageInsightsDataSource` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricsDataSource` | [MetricsDataSource](shapes-1.md#metricsdatasource) | no |  |  |
| `MessageInsightsDataSource` | [MessageInsightsDataSource](shapes-1.md#messageinsightsdatasource) | no |  |  |

### ExportDestination

- Kind: structure
- An object that contains details about the destination of the export job.<br>When you create an export job, specify only `DataFormat`. SES writes the export file to a location that it manages. After the job completes, call `GetExportJob` and use the `S3Url` that's returned to download the file. To store a copy in your own Amazon S3 bucket, upload the downloaded file to your bucket. Do not include `S3Url` in the `CreateExportJob` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFormat` | [DataFormat](shapes-1.md#dataformat) | yes |  | The data format of the final export job file, can be one of the following:<br>- `CSV` - A comma-separated values file.<br>- `JSON` - A Json file. |
| `S3Url` | string | no | pattern `^s3:\/\/([^\/]+)\/(.*?([^\/]+)\/?)$` | An Amazon S3 pre-signed URL that points to the generated export file.<br>SES sets this value. It's returned only in the `GetExportJob` response, after the export job status is `COMPLETED`. The URL expires five minutes after `GetExportJob` returns it. Call `GetExportJob` again to get a new URL. If you include this field in a `CreateExportJob` request, the request fails with a `BadRequestException`. |

### ExportJobSummary

- Kind: structure
- A summary of the export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1.. | The export job ID. |
| `ExportSourceType` | [ExportSourceType](shapes-1.md#exportsourcetype) | no |  | The source type of the export job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The status of the export job. |
| `CreatedTimestamp` | timestamp | no |  | The timestamp of when the export job was created. |
| `CompletedTimestamp` | timestamp | no |  | The timestamp of when the export job was completed. |

### ExportMetric

- Kind: structure
- An object that contains a mapping between a `Metric` and `MetricAggregation`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [Metric](shapes-1.md#metric) | no |  |  |
| `Aggregation` | [MetricAggregation](shapes-1.md#metricaggregation) | no |  |  |

### ExportSourceType

- Kind: enum
- The type of data source of an export, can be one of the following:<br>- `METRICS_DATA` - The metrics export.<br>- `MESSAGE_INSIGHTS` - The Message Insights export.

| Value | Description |
|---|---|
| `METRICS_DATA` |  |
| `MESSAGE_INSIGHTS` |  |

### ExportStatistics

- Kind: structure
- Statistics about the execution of an export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcessedRecordsCount` | integer | no |  | The number of records that were processed to generate the final export file. |
| `ExportedRecordsCount` | integer | no |  | The number of records that were exported to the final export file.<br>This value might not be available for all export source types |

### FailureInfo

- Kind: structure
- An object that contains the failure details about a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailedRecordsS3Url` | string | no |  | An Amazon S3 pre-signed URL that contains all the failed records and related information. |
| `ErrorMessage` | string | no |  | A message about why the job failed. |

### FeatureStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### GuardianAttributes

- Kind: structure
- An object containing additional settings for your VDM configuration as applicable to the Guardian.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptimizedSharedDelivery` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Specifies the status of your VDM optimized shared delivery. Can be one of the following:<br>- `ENABLED` – Amazon SES enables optimized shared delivery for your account.<br>- `DISABLED` – Amazon SES disables optimized shared delivery for your account. |
| `ActionMode` | [RecommendationActionMode](shapes-2.md#recommendationactionmode) | no |  | Eligible accounts can set the action mode for recommendations.<br>- `MANUAL` – Every change waits for you to accept it.<br>- `AUTO` – Amazon SES applies eligible changes itself.<br>The default for eligible accounts is `MANUAL`. |

### GuardianOptions

- Kind: structure
- An object containing additional settings for your VDM configuration as applicable to the Guardian.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptimizedSharedDelivery` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Specifies the status of your VDM optimized shared delivery. Can be one of the following:<br>- `ENABLED` – Amazon SES enables optimized shared delivery for the configuration set.<br>- `DISABLED` – Amazon SES disables optimized shared delivery for the configuration set. |

### HttpsPolicy

- Kind: enum
- The https policy to use for tracking open and click events. If the value is OPTIONAL or HttpsPolicy is not specified, the open trackers use HTTP and click tracker use the original protocol of the link. If the value is REQUIRE, both open and click tracker uses HTTPS and if the value is REQUIRE_OPEN_ONLY open tracker uses HTTPS and link tracker is same as original protocol of the link.

| Value | Description |
|---|---|
| `REQUIRE` |  |
| `REQUIRE_OPEN_ONLY` |  |
| `OPTIONAL` |  |

### IdentityCertificate

- Kind: structure
- An object that contains information about an S/MIME certificate that's associated with an email identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromAddress` | string | no |  | The email address that the certificate applies to. |
| `Status` | [IdentityCertificateStatus](shapes-1.md#identitycertificatestatus) | no |  | The status of the certificate association. A status of `ACTIVE` indicates that the certificate is ready to use for signing. |
| `CertificateArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:[\w+=/,.@-]*:[0-9]+:certificate/[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the Certificate Manager (ACM) certificate that's associated with the email identity. |
| `CertificateExpiryTime` | timestamp | no |  | The timestamp after which the certificate is no longer valid. |

### IdentityCertificateStatus

- Kind: enum
- The status of an S/MIME certificate that's associated with an email identity. The status can be one of the following values:<br>- `PROVISIONING` – The certificate association was created and the certificate is being prepared for use.<br>- `ACTIVE` – The certificate is ready to use for signing.<br>- `INACTIVE` – The certificate is no longer used for signing.<br>- `DEPROVISIONING` – The certificate association is being cleaned up.<br>- `FAILED` – The certificate couldn't be prepared for use, or the certificate has expired.

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `INACTIVE` |  |
| `DEPROVISIONING` |  |
| `ACTIVE` |  |
| `FAILED` |  |

### IdentityFilterKey

- Kind: enum
- The filter key to use when listing email identities. This can be one of the following:<br>- `IDENTITY_NAME_CONTAINS` – Filter by a substring of the identity name.<br>- `IDENTITY_TYPE` – Filter by identity type.<br>- `VERIFICATION_STATUS` – Filter by verification status.

| Value | Description |
|---|---|
| `IDENTITY_NAME_CONTAINS` |  |
| `IDENTITY_TYPE` |  |
| `VERIFICATION_STATUS` |  |

### IdentityType

- Kind: enum

| Value | Description |
|---|---|
| `EMAIL_ADDRESS` |  |
| `DOMAIN` |  |
| `MANAGED_DOMAIN` |  |

### ImportDataSource

- Kind: structure
- An object that contains details about the data source of the import job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Url` | string | yes | pattern `^s3:\/\/([^\/]+)\/(.*?([^\/]+)\/?)$` | An Amazon S3 URL in the format s3://\<bucket_name>/\<object>. |
| `DataFormat` | [DataFormat](shapes-1.md#dataformat) | yes |  | The data format of the import job's data source. |

### ImportDestinationType

- Kind: enum
- The destination of the import job, which can be used to list import jobs that have a certain `ImportDestinationType`.

| Value | Description |
|---|---|
| `SUPPRESSION_LIST` |  |
| `CONTACT_LIST` |  |

### InboxPlacementTrackingOption

- Kind: structure
- An object that contains information about the inbox placement data settings for a verified domain that’s associated with your Amazon Web Services account. This data is available only if you enabled the Deliverability dashboard for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Global` | boolean | no | model default `false` | Specifies whether inbox placement data is being tracked for the domain. |
| `TrackedIsps` | list<string> | no |  | An array of strings, one for each major email provider that the inbox placement data applies to. |

### InsightsEvent

- Kind: structure
- An object containing details about a specific event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | no |  | The timestamp of the event. |
| `Type` | [EventType](shapes-1.md#eventtype) | no |  | The type of event:<br>- `SEND` - The send request was successful and SES will attempt to deliver the message to the recipient’s mail server. (If account-level or global suppression is being used, SES will still count it as a send, but delivery is suppressed.)<br>- `DELIVERY` - SES successfully delivered the email to the recipient's mail server. Excludes deliveries to the mailbox simulator, and those from emails addressed to more than one recipient.<br>- `BOUNCE` - Feedback received for delivery failures. Additional details about the bounce are provided in the `Details` object. Excludes bounces from the mailbox simulator, and those from emails addressed to more than one recipient.<br>- `COMPLAINT` - Complaint received for the email. Additional details about the complaint are provided in the `Details` object. This excludes complaints from the mailbox simulator, those originating from your account-level suppression list (if enabled), and those from emails addressed to more than one recipient.<br>- `OPEN` - Open event for emails including open trackers. Excludes opens for emails addressed to more than one recipient.<br>- `CLICK` - Click event for emails including wrapped links. Excludes clicks for emails addressed to more than one recipient. |
| `Details` | [EventDetails](shapes-1.md#eventdetails) | no |  | Details about bounce or complaint events. |

### InternalServiceErrorException

- Kind: structure (error, server, HTTP 500)
- The request couldn't be processed because an error occurred with the Amazon SES API v2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The specified request includes an invalid or expired token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IspPlacement

- Kind: structure
- An object that describes how email sent during the predictive inbox placement test was handled by a certain email provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IspName` | string | no |  | The name of the email provider that the inbox placement data applies to. |
| `PlacementStatistics` | [PlacementStatistics](shapes-1.md#placementstatistics) | no |  | An object that contains inbox placement metrics for a specific email provider. |

### JobStatus

- Kind: enum
- The status of a job.<br>- `CREATED` – Job has just been created.<br>- `PROCESSING` – Job is processing.<br>- `COMPLETED` – Job has completed processing successfully.<br>- `FAILED` – An error occurred during processing.<br>- `CANCELLED` – Job has been canceled.

| Value | Description |
|---|---|
| `CREATED` |  |
| `PROCESSING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `CANCELLED` |  |

### KinesisFirehoseDestination

- Kind: structure
- An object that defines an Amazon Kinesis Data Firehose destination for email events. You can use Amazon Kinesis Data Firehose to stream data to other services, such as Amazon S3 and Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamRoleArn` | string | yes | length 1.. | The Amazon Resource Name (ARN) of the IAM role that the Amazon SES API v2 uses to send email events to the Amazon Kinesis Data Firehose stream. |
| `DeliveryStreamArn` | string | yes | length 1.. | The Amazon Resource Name (ARN) of the Amazon Kinesis Data Firehose stream that the Amazon SES API v2 sends email events to. |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- There are too many instances of the specified resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ListManagementOptions

- Kind: structure
- An object used to specify a list or topic to which an email belongs, which will be used when a contact chooses to unsubscribe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactListName` | string | yes |  | The name of the contact list. |
| `TopicName` | string | no |  | The name of the topic. |

### ListRecommendationsFilterKey

- Kind: enum
- The `ListRecommendations` filter type. This can be one of the following:<br>- `TYPE` – The recommendation type, with values like `DKIM`, `SPF`, `DMARC`, `BIMI`, or `COMPLAINT`.<br>- `IMPACT` – The impact of the recommendation on your sending, such as `HIGH` or `LOW`.<br>- `STATUS` – The status of the recommendation, such as `OPEN` or `FIXED`.<br>- `RESOURCE_ARN` – The resource affected by the recommendation, with values like `arn:aws:ses:us-east-1:123456789012:identity/example.com`.<br>- `VITAL` – The deliverability category that the recommendation concerns. The categories are `READINESS`, `DELIVERY`, and `ENGAGEMENT`.

| Value | Description |
|---|---|
| `TYPE` |  |
| `IMPACT` |  |
| `STATUS` |  |
| `RESOURCE_ARN` |  |
| `VITAL` |  |

### ListTenantResourcesFilterKey

- Kind: enum
- The key used to filter tenant resources. Currently, the only supported filter key is `RESOURCE_TYPE`.

| Value | Description |
|---|---|
| `RESOURCE_TYPE` |  |

### ListTenantsFilterKey

- Kind: enum
- The filter key to use when listing tenants. This can be one of the following:<br>- `TENANT_NAME_CONTAINS` – Filter by a substring of the tenant name.<br>- `SENDING_STATUS` – Filter by sending status.

| Value | Description |
|---|---|
| `TENANT_NAME_CONTAINS` |  |
| `SENDING_STATUS` |  |

### MailFromAttributes

- Kind: structure
- A list of attributes that are associated with a MAIL FROM domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MailFromDomain` | string | yes |  | The name of a domain that an email identity uses as a custom MAIL FROM domain. |
| `MailFromDomainStatus` | [MailFromDomainStatus](shapes-1.md#mailfromdomainstatus) | yes |  | The status of the MAIL FROM domain. This status can have the following values:<br>- `PENDING` – Amazon SES hasn't started searching for the MX record yet.<br>- `SUCCESS` – Amazon SES detected the required MX record for the MAIL FROM domain.<br>- `FAILED` – Amazon SES can't find the required MX record, or the record no longer exists.<br>- `TEMPORARY_FAILURE` – A temporary issue occurred, which prevented Amazon SES from determining the status of the MAIL FROM domain. |
| `BehaviorOnMxFailure` | [BehaviorOnMxFailure](shapes-1.md#behavioronmxfailure) | yes |  | The action to take if the required MX record can't be found when you send an email. When you set this value to `USE_DEFAULT_VALUE`, the mail is sent using amazonses.com as the MAIL FROM domain. When you set this value to `REJECT_MESSAGE`, the Amazon SES API v2 returns a `MailFromDomainNotVerifiedException` error, and doesn't attempt to deliver the email.<br>These behaviors are taken when the custom MAIL FROM domain configuration is in the `PENDING`, `FAILED`, and `TEMPORARY_FAILURE` states. |

### MailFromDomainNotVerifiedException

- Kind: structure (error, client, HTTP 400)
- The message can't be sent because the sending domain isn't verified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MailFromDomainStatus

- Kind: enum
- The status of the MAIL FROM domain. This status can have the following values:<br>- `PENDING` – Amazon SES hasn't started searching for the MX record yet.<br>- `SUCCESS` – Amazon SES detected the required MX record for the MAIL FROM domain.<br>- `FAILED` – Amazon SES can't find the required MX record, or the record no longer exists.<br>- `TEMPORARY_FAILURE` – A temporary issue occurred, which prevented Amazon SES from determining the status of the MAIL FROM domain.

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `TEMPORARY_FAILURE` |  |

### MailType

- Kind: enum

| Value | Description |
|---|---|
| `MARKETING` |  |
| `TRANSACTIONAL` |  |

### MailboxValidation

- Kind: structure
- Contains detailed validation information about an email address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsValid` | [EmailAddressInsightsVerdict](shapes-1.md#emailaddressinsightsverdict) | no |  | Overall validity assessment with a conﬁdence verdict. |
| `Evaluations` | [EmailAddressInsightsMailboxEvaluations](shapes-1.md#emailaddressinsightsmailboxevaluations) | no |  | Specific validation checks performed on the email address. |

### Message

- Kind: structure
- Represents the email message that you're sending. The `Message` object consists of a subject line and a message body.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subject` | [Content](shapes-1.md#content) | yes |  | The subject line of the email. The subject line can only contain 7-bit ASCII characters. However, you can specify non-ASCII characters in the subject line by using encoded-word syntax, as described in [RFC 2047](https://tools.ietf.org/html/rfc2047). |
| `Body` | [Body](shapes-1.md#body) | yes |  | The body of the message. You can specify an HTML version of the message, a text-only version of the message, or both. |
| `Headers` | list<[MessageHeader](shapes-1.md#messageheader)> | no | length 0..15 | The list of message headers that will be added to the email message. |
| `Attachments` | list<[Attachment](shapes-1.md#attachment)> | no |  | The List of attachments to include in your email. All recipients will receive the same attachments. |

### MessageHeader

- Kind: structure
- Contains the name and value of a message header that you add to an email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..126; pattern `^[!-9;-@A-~]+$` | The name of the message header. The message header name has to meet the following criteria:<br>- Can contain any printable ASCII character (33 - 126) except for colon (:).<br>- Can contain no more than 126 characters. |
| `Value` | string | yes | length 1..995; pattern `^[ -~]*$` | The value of the message header. The message header value has to meet the following criteria:<br>- Can contain any printable ASCII character.<br>- Can contain no more than 995 characters.<br>- The combined length of the header name and value must not exceed 996 characters. |

### MessageInsightsDataSource

- Kind: structure
- An object that contains filters applied when performing the Message Insights export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartDate` | timestamp | yes |  | Represents the start date for the export interval as a timestamp. The start date is inclusive. |
| `EndDate` | timestamp | yes |  | Represents the end date for the export interval as a timestamp. The end date is inclusive. |
| `Include` | [MessageInsightsFilters](shapes-1.md#messageinsightsfilters) | no |  | Filters for results to be included in the export file. |
| `Exclude` | [MessageInsightsFilters](shapes-1.md#messageinsightsfilters) | no |  | Filters for results to be excluded from the export file. |
| `MaxResults` | integer | no | range 1..10000 | The maximum number of results.<br>Note:<br>If you don't specify `MaxResults`, the export returns a maximum of 1,000 results. |

### MessageInsightsFilters

- Kind: structure
- An object containing Message Insights filters.<br>If you specify multiple filters, the filters are joined by AND.<br>If you specify multiple values for a filter, the values are joined by OR. Filter values are case-sensitive.<br>`FromEmailAddress`, `Destination`, and `Subject` filters support partial match. A partial match is performed by using the `*` wildcard character placed at the beginning (suffix match), the end (prefix match) or both ends of the string (contains match). In order to match the literal characters `*` or `\`, they must be escaped using the `\` character. If no wildcard character is present, an exact match is performed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromEmailAddress` | list<string> | no | length 0..5 | The from address used to send the message. |
| `Destination` | list<string> | no | length 0..5 | The recipient's email address. |
| `Subject` | list<string> | no | length 0..1 | The subject line of the message. |
| `Isp` | list<string> | no | length 0..5 | The recipient's ISP (e.g., `Gmail`, `Yahoo`, etc.). |
| `TenantName` | list<string> | no | length 0..5 | The name of the tenant used when sending the message. |
| `LastDeliveryEvent` | list<[DeliveryEventType](shapes-1.md#deliveryeventtype)> | no | length 0..5 | The last delivery-related event for the email, where the ordering is as follows: `SEND` \< `BOUNCE` \< `DELIVERY` \< `COMPLAINT`. |
| `LastEngagementEvent` | list<[EngagementEventType](shapes-1.md#engagementeventtype)> | no | length 0..2 | The last engagement-related event for the email, where the ordering is as follows: `OPEN` \< `CLICK`.<br>Engagement events are only available if [Engagement tracking](https://docs.aws.amazon.com/ses/latest/dg/vdm-settings.html) is enabled. |

### MessageRejected

- Kind: structure (error, client, HTTP 400)
- The message can't be sent because it contains invalid content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MessageTag

- Kind: structure
- Contains the name and value of a tag that you apply to an email. You can use message tags when you publish email sending events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the message tag. The message tag name has to meet the following criteria:<br>- It can only contain ASCII letters (a–z, A–Z), numbers (0–9), underscores (\_), or dashes (-).<br>- It can contain no more than 256 characters. |
| `Value` | string | yes |  | The value of the message tag. The message tag value has to meet the following criteria:<br>- It can only contain ASCII letters (a–z, A–Z), numbers (0–9), underscores (\_), or dashes (-).<br>- It can contain no more than 256 characters. |

### Metric

- Kind: enum
- The metric to export, can be one of the following:<br>- `SEND` - Emails sent eligible for tracking in the VDM dashboard. This excludes emails sent to the mailbox simulator and emails addressed to more than one recipient.<br>- `COMPLAINT` - Complaints received for your account. This excludes complaints from the mailbox simulator, those originating from your account-level suppression list (if enabled), and those for emails addressed to more than one recipient<br>- `PERMANENT_BOUNCE` - Permanent bounces - i.e., feedback received for emails sent to non-existent mailboxes. Excludes bounces from the mailbox simulator, those originating from your account-level suppression list (if enabled), and those for emails addressed to more than one recipient.<br>- `TRANSIENT_BOUNCE` - Transient bounces - i.e., feedback received for delivery failures excluding issues with non-existent mailboxes. Excludes bounces from the mailbox simulator, and those for emails addressed to more than one recipient.<br>- `OPEN` - Unique open events for emails including open trackers. Excludes opens for emails addressed to more than one recipient.<br>- `CLICK` - Unique click events for emails including wrapped links. Excludes clicks for emails addressed to more than one recipient.<br>- `DELIVERY` - Successful deliveries for email sending attempts. Excludes deliveries to the mailbox simulator and for emails addressed to more than one recipient.<br>- `DELIVERY_OPEN` - Successful deliveries for email sending attempts. Excludes deliveries to the mailbox simulator, for emails addressed to more than one recipient, and emails without open trackers.<br>- `DELIVERY_CLICK` - Successful deliveries for email sending attempts. Excludes deliveries to the mailbox simulator, for emails addressed to more than one recipient, and emails without click trackers.<br>- `DELIVERY_COMPLAINT` - Successful deliveries for email sending attempts. Excludes deliveries to the mailbox simulator, for emails addressed to more than one recipient, and emails addressed to recipients hosted by ISPs with which Amazon SES does not have a feedback loop agreement.

| Value | Description |
|---|---|
| `SEND` |  |
| `COMPLAINT` |  |
| `PERMANENT_BOUNCE` |  |
| `TRANSIENT_BOUNCE` |  |
| `OPEN` |  |
| `CLICK` |  |
| `DELIVERY` |  |
| `DELIVERY_OPEN` |  |
| `DELIVERY_CLICK` |  |
| `DELIVERY_COMPLAINT` |  |

### MetricAggregation

- Kind: enum
- The aggregation to apply to a metric, can be one of the following:<br>- `VOLUME` - The volume of events for this metric.<br>- `RATE` - The rate for this metric relative to the `SEND` metric volume.

| Value | Description |
|---|---|
| `RATE` |  |
| `VOLUME` |  |

### MetricDataError

- Kind: structure
- An error corresponding to the unsuccessful processing of a single metric data query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..255 | The query identifier. |
| `Code` | [QueryErrorCode](shapes-1.md#queryerrorcode) | no |  | The query error code. Can be one of:<br>- `INTERNAL_FAILURE` – Amazon SES has failed to process one of the queries.<br>- `ACCESS_DENIED` – You have insufficient access to retrieve metrics based on the given query. |
| `Message` | string | no |  | The error message associated with the current query error. |

### MetricDataResult

- Kind: structure
- The result of a single metric data query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..255 | The query identifier. |
| `Timestamps` | list<timestamp> | no |  | A list of timestamps for the metric data results. |
| `Values` | list<long> | no |  | A list of values (cumulative / sum) for the metric data results. |

### MetricDimensionName

- Kind: enum
- The `BatchGetMetricDataQuery` dimension name. This can be one of the following:<br>- `EMAIL_IDENTITY` – The email identity used when sending messages.<br>- `CONFIGURATION_SET` – The configuration set used when sending messages (if one was used).<br>- `ISP` – The recipient ISP (e.g. `Gmail`, `Yahoo`, etc.).<br>- `TENANT_NAME` – The name of the tenant used when sending messages (if one was used).

| Value | Description |
|---|---|
| `EMAIL_IDENTITY` |  |
| `CONFIGURATION_SET` |  |
| `ISP` |  |
| `TENANT_NAME` |  |

### MetricNamespace

- Kind: enum

| Value | Description |
|---|---|
| `VDM` |  |

### MetricsDataSource

- Kind: structure
- An object that contains details about the data source for the metrics export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimensions` | map<[MetricDimensionName](shapes-1.md#metricdimensionname), list<string>> | yes | length 1..3 | An object that contains a mapping between a `MetricDimensionName` and `MetricDimensionValue` to filter metrics by. Must contain a least 1 dimension but no more than 3 unique ones. |
| `Namespace` | [MetricNamespace](shapes-1.md#metricnamespace) | yes |  | The metrics namespace - e.g., `VDM`. |
| `Metrics` | list<[ExportMetric](shapes-1.md#exportmetric)> | yes | length 1..10 | A list of `ExportMetric` objects to export. |
| `StartDate` | timestamp | yes |  | Represents the start date for the export interval as a timestamp. |
| `EndDate` | timestamp | yes |  | Represents the end date for the export interval as a timestamp. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource you attempted to access doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PinpointDestination

- Kind: structure
- An object that defines an Amazon Pinpoint project destination for email events. You can send email event data to a Amazon Pinpoint project to view metrics using the Transactional Messaging dashboards that are built in to Amazon Pinpoint. For more information, see [Transactional Messaging Charts](https://docs.aws.amazon.com/pinpoint/latest/userguide/analytics-transactional-messages.html) in the Amazon Pinpoint User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | no | length 1.. | The Amazon Resource Name (ARN) of the Amazon Pinpoint project to send email events to. |

### PlacementStatistics

- Kind: structure
- An object that contains inbox placement data for an email provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InboxPercentage` | double | no |  | The percentage of emails that arrived in recipients' inboxes during the predictive inbox placement test. |
| `SpamPercentage` | double | no |  | The percentage of emails that arrived in recipients' spam or junk mail folders during the predictive inbox placement test. |
| `MissingPercentage` | double | no |  | The percentage of emails that didn't arrive in recipients' inboxes at all during the predictive inbox placement test. |
| `SpfPercentage` | double | no |  | The percentage of emails that were authenticated by using Sender Policy Framework (SPF) during the predictive inbox placement test. |
| `DkimPercentage` | double | no |  | The percentage of emails that were authenticated by using DomainKeys Identified Mail (DKIM) during the predictive inbox placement test. |

### PricingAttributes

- Kind: structure
- The pricing attributes that apply to your Amazon SES account, including the currently active pricing plan and any scheduled change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentPlan` | [PricingPlan](shapes-1.md#pricingplan) | no |  | The pricing plan that is currently active on your Amazon SES account. |
| `NextPlan` | [PricingPlan](shapes-1.md#pricingplan) | no |  | The pricing plan that will become active at the start of the next monthly cycle, if a scheduled change has been requested. This field is empty when no scheduled change is pending. |

### PricingPlan

- Kind: enum
- Identifies an Amazon SES pricing plan. See `PutAccountPricingAttributesRequest$Plan` for the list of supported values and their meanings.

| Value | Description |
|---|---|
| `NONE` |  |
| `ESSENTIALS` |  |
| `PRO` |  |
| `ENTERPRISE` |  |

### QueryErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_FAILURE` |  |
| `ACCESS_DENIED` |  |

### RawMessage

- Kind: structure
- Represents the raw content of an email message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | blob | yes |  | The raw email message. The message has to meet the following criteria:<br>- The message has to contain a header and a body, separated by one blank line.<br>- All of the required header fields must be present in the message.<br>- Each part of a multipart MIME message must be formatted properly.<br>- Attachments must be in a file format that the Amazon SES supports.<br>- The raw data of the message needs to base64-encoded if you are accessing Amazon SES directly through the HTTPS interface. If you are accessing Amazon SES using an Amazon Web Services SDK, the SDK takes care of the base 64-encoding for you.<br>- If any of the MIME parts in your message contain content that is outside of the 7-bit ASCII character range, you should encode that content to ensure that recipients' email clients render the message properly.<br>- The length of any single line of text in the message can't exceed 1,000 characters. This restriction is defined in [RFC 5321](https://tools.ietf.org/html/rfc5321). |

### Recommendation

- Kind: structure
- A recommendation generated for your account.<br>`RecommendationId`, `Title`, and `Vital` are optional fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | length 1.. | The optional `ARN` of the resource affected by the recommendation, for example `arn:aws:ses:us-east-1:123456789012:identity/example.com`. |
| `Type` | [RecommendationType](shapes-1.md#recommendationtype) | no |  | The recommendation type, with values like `DKIM`, `SPF`, `DMARC`, `BIMI`, or `COMPLAINT`. |
| `Description` | string | no |  | A description of the problem or a code identifying the specific issue, such as `DKIM1` or `DKIM2`. |
| `Status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | no |  | The status of the recommendation. See `RecommendationStatus` for possible values. |
| `CreatedTimestamp` | timestamp | no |  | The first time this issue was encountered and the recommendation was generated. |
| `LastUpdatedTimestamp` | timestamp | no |  | The last time the recommendation was updated. |
| `Impact` | [RecommendationImpact](shapes-1.md#recommendationimpact) | no |  | How much the recommendation affects your sending. Possible values are `NONE`, `LOW`, `MEDIUM`, `HIGH`, and `CRITICAL`. |
| `RecommendationId` | string | no | length 1..64 | The ID of the recommendation, when available. Use an ID returned by Amazon SES to call `GetRecommendation`, `UpdateRecommendation`, and `ListRecommendationEvents`. `GetHealth` also returns IDs for recommendations associated with a health issue. The recommendation ID is the only identifier these operations accept. |
| `Title` | string | no | length 1..128 | A one-line summary of the recommendation. |
| `Vital` | [HealthVitalName](shapes-2.md#healthvitalname) | no |  | The aspect of email deliverability that the recommendation concerns: `READINESS`, `DELIVERY`, or `ENGAGEMENT`. |

### RecommendationImpact

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `HIGH` |  |
| `NONE` |  |
| `MEDIUM` |  |
| `CRITICAL` |  |

### RecommendationStatus

- Kind: enum
- The status of a recommendation. `OPEN` means the issue is outstanding. `PENDING_REVIEW` means a proposed action awaits your decision. `ACCEPTED` and `REJECTED` record your decision. `MONITORING` means that Amazon SES is checking whether the change resolves the issue. `FIXED` means the issue is resolved. `REVERTED` is reserved.

| Value | Description |
|---|---|
| `OPEN` |  |
| `FIXED` |  |
| `PENDING_REVIEW` |  |
| `ACCEPTED` |  |
| `REJECTED` |  |
| `MONITORING` |  |
| `REVERTED` |  |

### RecommendationType

- Kind: enum

| Value | Description |
|---|---|
| `DKIM` |  |
| `DMARC` |  |
| `SPF` |  |
| `BIMI` |  |
| `COMPLAINT` |  |
| `BOUNCE` |  |
| `FEEDBACK_3P` |  |
| `IP_LISTING` |  |

### ReplacementEmailContent

- Kind: structure
- The `ReplacementEmailContent` object to be used for a specific `BulkEmailEntry`. The `ReplacementTemplate` can be specified within this object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplacementTemplate` | [ReplacementTemplate](shapes-1.md#replacementtemplate) | no |  | The `ReplacementTemplate` associated with `ReplacementEmailContent`. |

### ReplacementTemplate

- Kind: structure
- An object which contains `ReplacementTemplateData` to be used for a specific `BulkEmailEntry`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplacementTemplateData` | string | no | length 0..262144 | A list of replacement values to apply to the template. This parameter is a JSON object, typically consisting of key-value pairs in which the keys correspond to replacement tags in the email template. |

### ReputationEntityFilterKey

- Kind: enum
- The filter key to use when listing reputation entities. This can be one of the following:<br>- `ENTITY_TYPE` – Filter by entity type.<br>- `REPUTATION_IMPACT` – Filter by reputation impact level.<br>- `SENDING_STATUS` – Filter by aggregate sending status.<br>- `ENTITY_REFERENCE_PREFIX` – Filter by entity reference prefix.

| Value | Description |
|---|---|
| `ENTITY_TYPE` |  |
| `REPUTATION_IMPACT` |  |
| `SENDING_STATUS` |  |
| `ENTITY_REFERENCE_PREFIX` |  |

### ReputationEntityType

- Kind: enum
- The type of reputation entity. Currently, only `RESOURCE` type entities are supported, which represent resources in your Amazon SES account that have reputation tracking capabilities.

| Value | Description |
|---|---|
| `RESOURCE` |  |

### ReputationOptions

- Kind: structure
- Enable or disable collection of reputation metrics for emails that you send using this configuration set in the current Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReputationMetricsEnabled` | boolean | no | model default `false` | If `true`, tracking of reputation metrics is enabled for the configuration set. If `false`, tracking of reputation metrics is disabled for the configuration set. |
| `LastFreshStart` | timestamp | no |  | The date and time (in Unix time) when the reputation metrics were last given a fresh start. When your account is given a fresh start, your reputation metrics are calculated starting from the date of the fresh start. |

### ResourceTenantMetadata

- Kind: structure
- A structure that contains information about a tenant associated with a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantName` | string | no | length 1.. | The name of the tenant associated with the resource. |
| `TenantId` | string | no |  | A unique identifier for the tenant associated with the resource. |
| `ResourceArn` | string | no | length 1.. | The Amazon Resource Name (ARN) of the resource. |
| `AssociatedTimestamp` | timestamp | no |  | The date and time when the resource was associated with the tenant. |

### ResourceType

- Kind: enum
- The type of resource that can be associated with a tenant. Can be one of the following:<br>- `EMAIL_IDENTITY` - An email address or domain that you use to send email.<br>- `CONFIGURATION_SET` - A set of rules that you can apply to emails you send.<br>- `EMAIL_TEMPLATE` - A template that defines the content of an email message.

| Value | Description |
|---|---|
| `EMAIL_IDENTITY` |  |
| `CONFIGURATION_SET` |  |
| `EMAIL_TEMPLATE` |  |

### ReviewDetails

- Kind: structure
- An object that contains information about your account details review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ReviewStatus](shapes-1.md#reviewstatus) | no |  | The status of the latest review of your account. The status can be one of the following:<br>- `PENDING` – We have received your appeal and are in the process of reviewing it.<br>- `GRANTED` – Your appeal has been reviewed and your production access has been granted.<br>- `DENIED` – Your appeal has been reviewed and your production access has been denied.<br>- `FAILED` – An internal error occurred and we didn't receive your appeal. You can submit your appeal again. |
| `CaseId` | string | no |  | The associated support center case ID (if any). |

### ReviewStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `FAILED` |  |
| `GRANTED` |  |
| `DENIED` |  |

### Route

- Kind: structure
- An object which contains an AWS-Region and routing status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | yes |  | The name of an AWS-Region. |

### RouteDetails

- Kind: structure
- An object that contains route configuration. Includes secondary region name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | yes |  | The name of an AWS-Region to be a secondary region for the multi-region endpoint (global-endpoint). |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
