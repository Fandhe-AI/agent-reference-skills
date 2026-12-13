---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pinpoint-email/service/2018-07-26/pinpoint-email-2018-07-26.json
---

# Amazon Pinpoint Email Service data types (pinpoint-email)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `pinpoint-email`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pinpoint-email/service/2018-07-26/pinpoint-email-2018-07-26.json#L32-L44 (shape `AccountSuspendedException`, lines 32-44 of the model file, verbatim):

```json
    "com.amazonaws.pinpointemail#AccountSuspendedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.pinpointemail#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The message can't be sent because the account's ability to send email has been\n            permanently restricted.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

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

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The input you provided is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BehaviorOnMxFailure

- Kind: enum
- The action that you want Amazon Pinpoint to take if it can't read the required MX record for a custom MAIL FROM domain. When you set this value to `UseDefaultValue`, Amazon Pinpoint uses amazonses.com as the MAIL FROM domain. When you set this value to `RejectMessage`, Amazon Pinpoint returns a `MailFromDomainNotVerified` error, and doesn't attempt to deliver the email.<br>These behaviors are taken when the custom MAIL FROM domain configuration is in the `Pending`, `Failed`, and `TemporaryFailure` states.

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
| `ListingTime` | timestamp | no |  | The time when the blacklisting event occurred, shown in Unix time format. |
| `Description` | string | no |  | Additional information about the blacklisting event, as provided by the blacklist maintainer. |

### Body

- Kind: structure
- Represents the body of the email message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | [Content](shapes-1.md#content) | no |  | An object that represents the version of the message that is displayed in email clients that don't support HTML, or clients where the recipient has disabled HTML rendering. |
| `Html` | [Content](shapes-1.md#content) | no |  | An object that represents the version of the message that is displayed in email clients that support HTML. HTML messages can include formatted text, hyperlinks, images, and more. |

### CloudWatchDestination

- Kind: structure
- An object that defines an Amazon CloudWatch destination for email events. You can use Amazon CloudWatch to monitor and gain insights on your email sending metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DimensionConfigurations` | list<[CloudWatchDimensionConfiguration](shapes-1.md#cloudwatchdimensionconfiguration)> | yes |  | An array of objects that define the dimensions to use when you send email events to Amazon CloudWatch. |

### CloudWatchDimensionConfiguration

- Kind: structure
- An object that defines the dimension configuration to use when you send Amazon Pinpoint email events to Amazon CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DimensionName` | string | yes |  | The name of an Amazon CloudWatch dimension associated with an email sending metric. The name has to meet the following criteria:<br>- It can only contain ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), or dashes (-).<br>- It can contain no more than 256 characters. |
| `DimensionValueSource` | [DimensionValueSource](shapes-1.md#dimensionvaluesource) | yes |  | The location where Amazon Pinpoint finds the value of a dimension to publish to Amazon CloudWatch. If you want Amazon Pinpoint to use the message tags that you specify using an X-SES-MESSAGE-TAGS header or a parameter to the SendEmail/SendRawEmail API, choose `messageTag`. If you want Amazon Pinpoint to use your own email headers, choose `emailHeader`. If you want Amazon Pinpoint to use link tags, choose `linkTags`. |
| `DefaultDimensionValue` | string | yes |  | The default value of the dimension that is published to Amazon CloudWatch if you don't provide the value of the dimension when you send an email. This value has to meet the following criteria:<br>- It can only contain ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), or dashes (-).<br>- It can contain no more than 256 characters. |

### ConcurrentModificationException

- Kind: structure (error, server, HTTP 500)
- The resource is being modified by another operation or thread.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Content

- Kind: structure
- An object that represents the content of the email, and optionally a character set specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | string | yes |  | The content of the message itself. |
| `Charset` | string | no |  | The character set for the content. Because of the constraints of the SMTP protocol, Amazon Pinpoint uses 7-bit ASCII by default. If the text includes characters outside of the ASCII range, you have to specify a character set. For example, you could specify `UTF-8`, `ISO-8859-1`, or `Shift_JIS`. |

### DailyVolume

- Kind: structure
- An object that contains information about the volume of email sent on each day of the analysis period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartDate` | timestamp | no |  | The date that the DailyVolume metrics apply to, in Unix time. |
| `VolumeStatistics` | [VolumeStatistics](shapes-1.md#volumestatistics) | no |  | An object that contains inbox placement metrics for a specific day in the analysis period. |
| `DomainIspPlacements` | list<[DomainIspPlacement](shapes-1.md#domainispplacement)> | no |  | An object that contains inbox placement metrics for a specified day in the analysis period, broken out by the recipient's email provider. |

### DedicatedIp

- Kind: structure
- Contains information about a dedicated IP address that is associated with your Amazon Pinpoint account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ip` | string | yes |  | An IP address that is reserved for use by your Amazon Pinpoint account. |
| `WarmupStatus` | [WarmupStatus](shapes-1.md#warmupstatus) | yes |  | The warm-up status of a dedicated IP address. The status can have one of the following values:<br>- `IN_PROGRESS` – The IP address isn't ready to use because the dedicated IP warm-up process is ongoing.<br>- `DONE` – The dedicated IP warm-up process is complete, and the IP address is ready to use. |
| `WarmupPercentage` | integer | yes |  | Indicates how complete the dedicated IP warm-up process is. When this value equals 1, the address has completed the warm-up process and is ready for use. |
| `PoolName` | string | no |  | The name of the dedicated IP pool that the IP address is associated with. |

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
| `CreateDate` | timestamp | no |  | The date and time when the predictive inbox placement test was created, in Unix time format. |
| `DeliverabilityTestStatus` | [DeliverabilityTestStatus](shapes-1.md#deliverabilityteststatus) | no |  | The status of the predictive inbox placement test. If the status is `IN_PROGRESS`, then the predictive inbox placement test is currently running. Predictive inbox placement tests are usually complete within 24 hours of creating the test. If the status is `COMPLETE`, then the test is finished, and you can use the `GetDeliverabilityTestReport` to view the results of the test. |

### DeliverabilityTestStatus

- Kind: enum
- The status of a predictive inbox placement test. If the status is `IN_PROGRESS`, then the predictive inbox placement test is currently running. Predictive inbox placement tests are usually complete within 24 hours of creating the test. If the status is `COMPLETE`, then the test is finished, and you can use the `GetDeliverabilityTestReport` operation to view the results of the test.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |

### DeliveryOptions

- Kind: structure
- Used to associate a configuration set with a dedicated IP pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TlsPolicy` | [TlsPolicy](shapes-1.md#tlspolicy) | no |  | Specifies whether messages that use the configuration set are required to use Transport Layer Security (TLS). If the value is `Require`, messages are only delivered if a TLS connection can be established. If the value is `Optional`, messages can be delivered in plain text if a TLS connection can't be established. |
| `SendingPoolName` | string | no |  | The name of the dedicated IP pool that you want to associate with the configuration set. |

### Destination

- Kind: structure
- An object that describes the recipients for an email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ToAddresses` | list<string> | no |  | An array that contains the email addresses of the "To" recipients for the email. |
| `CcAddresses` | list<string> | no |  | An array that contains the email addresses of the "CC" (carbon copy) recipients for the email. |
| `BccAddresses` | list<string> | no |  | An array that contains the email addresses of the "BCC" (blind carbon copy) recipients for the email. |

### DimensionValueSource

- Kind: enum
- The location where Amazon Pinpoint finds the value of a dimension to publish to Amazon CloudWatch. If you want Amazon Pinpoint to use the message tags that you specify using an X-SES-MESSAGE-TAGS header or a parameter to the SendEmail/SendRawEmail API, choose `messageTag`. If you want Amazon Pinpoint to use your own email headers, choose `emailHeader`. If you want Amazon Pinpoint to use link tags, choose `linkTags`.

| Value | Description |
|---|---|
| `MESSAGE_TAG` |  |
| `EMAIL_HEADER` |  |
| `LINK_TAG` |  |

### DkimAttributes

- Kind: structure
- An object that contains information about the DKIM configuration for an email identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SigningEnabled` | boolean | no | model default `false` | If the value is `true`, then the messages that Amazon Pinpoint sends from the identity are DKIM-signed. If the value is `false`, then the messages that Amazon Pinpoint sends from the identity aren't DKIM-signed. |
| `Status` | [DkimStatus](shapes-1.md#dkimstatus) | no |  | Describes whether or not Amazon Pinpoint has successfully located the DKIM records in the DNS records for the domain. The status can be one of the following:<br>- `PENDING` – Amazon Pinpoint hasn't yet located the DKIM records in the DNS configuration for the domain, but will continue to attempt to locate them.<br>- `SUCCESS` – Amazon Pinpoint located the DKIM records in the DNS configuration for the domain and determined that they're correct. Amazon Pinpoint can now send DKIM-signed email from the identity.<br>- `FAILED` – Amazon Pinpoint was unable to locate the DKIM records in the DNS settings for the domain, and won't continue to search for them.<br>- `TEMPORARY_FAILURE` – A temporary issue occurred, which prevented Amazon Pinpoint from determining the DKIM status for the domain.<br>- `NOT_STARTED` – Amazon Pinpoint hasn't yet started searching for the DKIM records in the DKIM records for the domain. |
| `Tokens` | list<string> | no |  | A set of unique strings that you use to create a set of CNAME records that you add to the DNS configuration for your domain. When Amazon Pinpoint detects these records in the DNS configuration for your domain, the DKIM authentication process is complete. Amazon Pinpoint usually detects these records within about 72 hours of adding them to the DNS configuration for your domain. |

### DkimStatus

- Kind: enum
- The DKIM authentication status of the identity. The status can be one of the following:<br>- `PENDING` – The DKIM verification process was initiated, and Amazon Pinpoint is still waiting for the required CNAME records to appear in the DNS configuration for the domain.<br>- `SUCCESS` – The DKIM authentication process completed successfully.<br>- `FAILED` – The DKIM authentication process failed. This can happen when Amazon Pinpoint fails to find the required CNAME records in the DNS configuration of the domain.<br>- `TEMPORARY_FAILURE` – A temporary issue is preventing Amazon Pinpoint from determining the DKIM authentication status of the domain.<br>- `NOT_STARTED` – The DKIM verification process hasn't been initiated for the domain.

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
| `CampaignId` | string | no |  | The unique identifier for the campaign. Amazon Pinpoint automatically generates and assigns this identifier to a campaign. This value is not the same as the campaign identifier that Amazon Pinpoint assigns to campaigns that you create and manage by using the Amazon Pinpoint API or the Amazon Pinpoint console. |
| `ImageUrl` | string | no |  | The URL of an image that contains a snapshot of the email message that was sent. |
| `Subject` | string | no |  | The subject line, or title, of the email message. |
| `FromAddress` | string | no |  | The verified email address that the email message was sent from. |
| `SendingIps` | list<string> | no |  | The IP addresses that were used to send the email message. |
| `FirstSeenDateTime` | timestamp | no |  | The first time, in Unix time format, when the email message was delivered to any recipient's inbox. This value can help you determine how long it took for a campaign to deliver an email message. |
| `LastSeenDateTime` | timestamp | no |  | The last time, in Unix time format, when the email message was delivered to any recipient's inbox. This value can help you determine how long it took for a campaign to deliver an email message. |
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
| `Domain` | string | no |  | A verified domain that’s associated with your AWS account and currently has an active Deliverability dashboard subscription. |
| `SubscriptionStartDate` | timestamp | no |  | The date, in Unix time format, when you enabled the Deliverability dashboard for the domain. |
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

### EmailContent

- Kind: structure
- An object that defines the entire content of the email, including the message headers and the body content. You can create a simple email message, in which you specify the subject and the text and HTML versions of the message body. You can also create raw messages, in which you specify a complete MIME-formatted message. Raw messages can include attachments and custom headers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Simple` | [Message](shapes-1.md#message) | no |  | The simple email message. The message consists of a subject and a message body. |
| `Raw` | [RawMessage](shapes-1.md#rawmessage) | no |  | The raw email message. The message has to meet the following criteria:<br>- The message has to contain a header and a body, separated by one blank line.<br>- All of the required header fields must be present in the message.<br>- Each part of a multipart MIME message must be formatted properly.<br>- If you include attachments, they must be in a file format that Amazon Pinpoint supports.<br>- The entire message must be Base64 encoded.<br>- If any of the MIME parts in your message contain content that is outside of the 7-bit ASCII character range, you should encode that content to ensure that recipients' email clients render the message properly.<br>- The length of any single line of text in the message can't exceed 1,000 characters. This restriction is defined in [RFC 5321](https://tools.ietf.org/html/rfc5321). |
| `Template` | [Template](shapes-1.md#template) | no |  | The template to use for the email message. |

### EventDestination

- Kind: structure
- In Amazon Pinpoint, events include message sends, deliveries, opens, clicks, bounces, and complaints. Event destinations are places that you can send information about these events to. For example, you can send event data to Amazon SNS to receive notifications when you receive bounces or complaints, or you can use Amazon Kinesis Data Firehose to stream data to Amazon S3 for long-term storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | A name that identifies the event destination. |
| `Enabled` | boolean | no | model default `false` | If `true`, the event destination is enabled. When the event destination is enabled, the specified event types are sent to the destinations in this `EventDestinationDefinition`.<br>If `false`, the event destination is disabled. When the event destination is disabled, events aren't sent to the specified destinations. |
| `MatchingEventTypes` | list<[EventType](shapes-1.md#eventtype)> | yes |  | The types of events that Amazon Pinpoint sends to the specified event destinations. |
| `KinesisFirehoseDestination` | [KinesisFirehoseDestination](shapes-1.md#kinesisfirehosedestination) | no |  | An object that defines an Amazon Kinesis Data Firehose destination for email events. You can use Amazon Kinesis Data Firehose to stream data to other services, such as Amazon S3 and Amazon Redshift. |
| `CloudWatchDestination` | [CloudWatchDestination](shapes-1.md#cloudwatchdestination) | no |  | An object that defines an Amazon CloudWatch destination for email events. You can use Amazon CloudWatch to monitor and gain insights on your email sending metrics. |
| `SnsDestination` | [SnsDestination](shapes-1.md#snsdestination) | no |  | An object that defines an Amazon SNS destination for email events. You can use Amazon SNS to send notification when certain email events occur. |
| `PinpointDestination` | [PinpointDestination](shapes-1.md#pinpointdestination) | no |  | An object that defines a Amazon Pinpoint destination for email events. You can use Amazon Pinpoint events to create attributes in Amazon Pinpoint projects. You can use these attributes to create segments for your campaigns. |

### EventDestinationDefinition

- Kind: structure
- An object that defines the event destination. Specifically, it defines which services receive events from emails sent using the configuration set that the event destination is associated with. Also defines the types of events that are sent to the event destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no | model default `false` | If `true`, the event destination is enabled. When the event destination is enabled, the specified event types are sent to the destinations in this `EventDestinationDefinition`.<br>If `false`, the event destination is disabled. When the event destination is disabled, events aren't sent to the specified destinations. |
| `MatchingEventTypes` | list<[EventType](shapes-1.md#eventtype)> | no |  | An array that specifies which events Amazon Pinpoint should send to the destinations in this `EventDestinationDefinition`. |
| `KinesisFirehoseDestination` | [KinesisFirehoseDestination](shapes-1.md#kinesisfirehosedestination) | no |  | An object that defines an Amazon Kinesis Data Firehose destination for email events. You can use Amazon Kinesis Data Firehose to stream data to other services, such as Amazon S3 and Amazon Redshift. |
| `CloudWatchDestination` | [CloudWatchDestination](shapes-1.md#cloudwatchdestination) | no |  | An object that defines an Amazon CloudWatch destination for email events. You can use Amazon CloudWatch to monitor and gain insights on your email sending metrics. |
| `SnsDestination` | [SnsDestination](shapes-1.md#snsdestination) | no |  | An object that defines an Amazon SNS destination for email events. You can use Amazon SNS to send notification when certain email events occur. |
| `PinpointDestination` | [PinpointDestination](shapes-1.md#pinpointdestination) | no |  | An object that defines a Amazon Pinpoint destination for email events. You can use Amazon Pinpoint events to create attributes in Amazon Pinpoint projects. You can use these attributes to create segments for your campaigns. |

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

### IdentityInfo

- Kind: structure
- Information about an email identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | no |  | The email identity type. The identity type can be one of the following:<br>- `EMAIL_ADDRESS` – The identity is an email address.<br>- `DOMAIN` – The identity is a domain.<br>- `MANAGED_DOMAIN` – The identity is a domain that is managed by AWS. |
| `IdentityName` | string | no |  | The address or domain of the identity. |
| `SendingEnabled` | boolean | no | model default `false` | Indicates whether or not you can send email from the identity.<br>In Amazon Pinpoint, an identity is an email address or domain that you send email from. Before you can send email from an identity, you have to demostrate that you own the identity, and that you authorize Amazon Pinpoint to send email from that identity. |

### IdentityType

- Kind: enum
- The email identity type. The identity type can be one of the following:<br>- `EMAIL_ADDRESS` – The identity is an email address.<br>- `DOMAIN` – The identity is a domain.

| Value | Description |
|---|---|
| `EMAIL_ADDRESS` |  |
| `DOMAIN` |  |
| `MANAGED_DOMAIN` |  |

### InboxPlacementTrackingOption

- Kind: structure
- An object that contains information about the inbox placement data settings for a verified domain that’s associated with your AWS account. This data is available only if you enabled the Deliverability dashboard for the domain (`PutDeliverabilityDashboardOption` operation).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Global` | boolean | no | model default `false` | Specifies whether inbox placement data is being tracked for the domain. |
| `TrackedIsps` | list<string> | no |  | An array of strings, one for each major email provider that the inbox placement data applies to. |

### IspPlacement

- Kind: structure
- An object that describes how email sent during the predictive inbox placement test was handled by a certain email provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IspName` | string | no |  | The name of the email provider that the inbox placement data applies to. |
| `PlacementStatistics` | [PlacementStatistics](shapes-1.md#placementstatistics) | no |  | An object that contains inbox placement metrics for a specific email provider. |

### KinesisFirehoseDestination

- Kind: structure
- An object that defines an Amazon Kinesis Data Firehose destination for email events. You can use Amazon Kinesis Data Firehose to stream data to other services, such as Amazon S3 and Amazon Redshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role that Amazon Pinpoint uses when sending email events to the Amazon Kinesis Data Firehose stream. |
| `DeliveryStreamArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon Kinesis Data Firehose stream that Amazon Pinpoint sends email events to. |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- There are too many instances of the specified resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MailFromAttributes

- Kind: structure
- A list of attributes that are associated with a MAIL FROM domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MailFromDomain` | string | yes |  | The name of a domain that an email identity uses as a custom MAIL FROM domain. |
| `MailFromDomainStatus` | [MailFromDomainStatus](shapes-1.md#mailfromdomainstatus) | yes |  | The status of the MAIL FROM domain. This status can have the following values:<br>- `PENDING` – Amazon Pinpoint hasn't started searching for the MX record yet.<br>- `SUCCESS` – Amazon Pinpoint detected the required MX record for the MAIL FROM domain.<br>- `FAILED` – Amazon Pinpoint can't find the required MX record, or the record no longer exists.<br>- `TEMPORARY_FAILURE` – A temporary issue occurred, which prevented Amazon Pinpoint from determining the status of the MAIL FROM domain. |
| `BehaviorOnMxFailure` | [BehaviorOnMxFailure](shapes-1.md#behavioronmxfailure) | yes |  | The action that Amazon Pinpoint to takes if it can't read the required MX record for a custom MAIL FROM domain. When you set this value to `UseDefaultValue`, Amazon Pinpoint uses amazonses.com as the MAIL FROM domain. When you set this value to `RejectMessage`, Amazon Pinpoint returns a `MailFromDomainNotVerified` error, and doesn't attempt to deliver the email.<br>These behaviors are taken when the custom MAIL FROM domain configuration is in the `Pending`, `Failed`, and `TemporaryFailure` states. |

### MailFromDomainNotVerifiedException

- Kind: structure (error, client, HTTP 400)
- The message can't be sent because the sending domain isn't verified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MailFromDomainStatus

- Kind: enum
- The status of the MAIL FROM domain. This status can have the following values:<br>- `PENDING` – Amazon Pinpoint hasn't started searching for the MX record yet.<br>- `SUCCESS` – Amazon Pinpoint detected the required MX record for the MAIL FROM domain.<br>- `FAILED` – Amazon Pinpoint can't find the required MX record, or the record no longer exists.<br>- `TEMPORARY_FAILURE` – A temporary issue occurred, which prevented Amazon Pinpoint from determining the status of the MAIL FROM domain.

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `TEMPORARY_FAILURE` |  |

### Message

- Kind: structure
- Represents the email message that you're sending. The `Message` object consists of a subject line and a message body.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subject` | [Content](shapes-1.md#content) | yes |  | The subject line of the email. The subject line can only contain 7-bit ASCII characters. However, you can specify non-ASCII characters in the subject line by using encoded-word syntax, as described in [RFC 2047](https://tools.ietf.org/html/rfc2047). |
| `Body` | [Body](shapes-1.md#body) | yes |  | The body of the message. You can specify an HTML version of the message, a text-only version of the message, or both. |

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

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource you attempted to access doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OverallVolume

- Kind: structure
- An object that contains information about email that was sent from the selected domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeStatistics` | [VolumeStatistics](shapes-1.md#volumestatistics) | no |  | An object that contains information about the numbers of messages that arrived in recipients' inboxes and junk mail folders. |
| `ReadRatePercent` | double | no |  | The percentage of emails that were sent from the domain that were read by their recipients. |
| `DomainIspPlacements` | list<[DomainIspPlacement](shapes-1.md#domainispplacement)> | no |  | An object that contains inbox and junk mail placement metrics for individual email providers. |

### PinpointDestination

- Kind: structure
- An object that defines a Amazon Pinpoint destination for email events. You can use Amazon Pinpoint events to create attributes in Amazon Pinpoint projects. You can use these attributes to create segments for your campaigns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Pinpoint project that you want to send email events to. |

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

### RawMessage

- Kind: structure
- The raw email message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | blob | yes |  | The raw email message. The message has to meet the following criteria:<br>- The message has to contain a header and a body, separated by one blank line.<br>- All of the required header fields must be present in the message.<br>- Each part of a multipart MIME message must be formatted properly.<br>- Attachments must be in a file format that Amazon Pinpoint supports.<br>- The entire message must be Base64 encoded.<br>- If any of the MIME parts in your message contain content that is outside of the 7-bit ASCII character range, you should encode that content to ensure that recipients' email clients render the message properly.<br>- The length of any single line of text in the message can't exceed 1,000 characters. This restriction is defined in [RFC 5321](https://tools.ietf.org/html/rfc5321). |

### ReputationOptions

- Kind: structure
- Enable or disable collection of reputation metrics for emails that you send using this configuration set in the current AWS Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReputationMetricsEnabled` | boolean | no | model default `false` | If `true`, tracking of reputation metrics is enabled for the configuration set. If `false`, tracking of reputation metrics is disabled for the configuration set. |
| `LastFreshStart` | timestamp | no |  | The date and time (in Unix time) when the reputation metrics were last given a fresh start. When your account is given a fresh start, your reputation metrics are calculated starting from the date of the fresh start. |

### SendQuota

- Kind: structure
- An object that contains information about the per-day and per-second sending limits for your Amazon Pinpoint account in the current AWS Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max24HourSend` | double | no | model default `0` | The maximum number of emails that you can send in the current AWS Region over a 24-hour period. This value is also called your sending quota. |
| `MaxSendRate` | double | no | model default `0` | The maximum number of emails that you can send per second in the current AWS Region. This value is also called your maximum sending rate or your maximum TPS (transactions per second) rate. |
| `SentLast24Hours` | double | no | model default `0` | The number of emails sent from your Amazon Pinpoint account in the current AWS Region over the past 24 hours. |

### SendingOptions

- Kind: structure
- Used to enable or disable email sending for messages that use this configuration set in the current AWS Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SendingEnabled` | boolean | no | model default `false` | If `true`, email sending is enabled for the configuration set. If `false`, email sending is disabled for the configuration set. |

### SendingPausedException

- Kind: structure (error, client, HTTP 400)
- The message can't be sent because the account's ability to send email is currently paused.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SnsDestination

- Kind: structure
- An object that defines an Amazon SNS destination for email events. You can use Amazon SNS to send notification when certain email events occur.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon SNS topic that you want to publish email events to. For more information about Amazon SNS topics, see the [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/CreateTopic.html). |

### Tag

- Kind: structure
- An object that defines the tags that are associated with a resource. A tag is a label that you optionally define and associate with a resource in Amazon Pinpoint. Tags can help you categorize and manage resources in different ways, such as by purpose, owner, environment, or other criteria. A resource can have as many as 50 tags.<br>Each tag consists of a required tag key and an associated tag value, both of which you define. A tag key is a general label that acts as a category for a more specific tag value. A tag value acts as a descriptor within a tag key. A tag key can contain as many as 128 characters. A tag value can contain as many as 256 characters. The characters can be Unicode letters, digits, white space, or one of the following symbols: \_ . : / = + -. The following additional restrictions apply to tags:<br>- Tag keys and values are case sensitive.<br>- For each associated resource, each tag key must be unique and it can have only one value.<br>- The `aws:` prefix is reserved for use by AWS; you can’t use it in any tag keys or values that you define. In addition, you can't edit or remove tag keys or values that use this prefix. Tags that use this prefix don’t count against the limit of 50 tags per resource.<br>- You can associate tags with public or shared resources, but the tags are available only for your AWS account, not any other accounts that share the resource. In addition, the tags are available only for resources that are located in the specified AWS Region for your AWS account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes |  | One part of a key-value pair that defines a tag. The maximum length of a tag key is 128 characters. The minimum length is 1 character. |
| `Value` | string | yes |  | The optional part of a key-value pair that defines a tag. The maximum length of a tag value is 256 characters. The minimum length is 0 characters. If you don’t want a resource to have a specific tag value, don’t specify a value for this parameter. Amazon Pinpoint will set the value to an empty string. |

### Template

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | no |  | The Amazon Resource Name (ARN) of the template. |
| `TemplateData` | string | no | length 0..262144 | An object that defines the values to use for message variables in the template. This object is a set of key-value pairs. Each key defines a message variable in the template. The corresponding value defines the value to use for that variable. |

### TlsPolicy

- Kind: enum
- Specifies whether messages that use the configuration set are required to use Transport Layer Security (TLS). If the value is `Require`, messages are only delivered if a TLS connection can be established. If the value is `Optional`, messages can be delivered in plain text if a TLS connection can't be established.

| Value | Description |
|---|---|
| `REQUIRE` |  |
| `OPTIONAL` |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- Too many requests have been made to the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TrackingOptions

- Kind: structure
- An object that defines the tracking options for a configuration set. When you use Amazon Pinpoint to send an email, it contains an invisible image that's used to track when recipients open your email. If your email contains links, those links are changed slightly in order to track when recipients click them.<br>These images and links include references to a domain operated by AWS. You can optionally configure Amazon Pinpoint to use a domain that you operate for these images and links.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomRedirectDomain` | string | yes |  | The domain that you want to use for tracking open and click events. |

### VolumeStatistics

- Kind: structure
- An object that contains information about the amount of email that was delivered to recipients.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InboxRawCount` | long | no |  | The total number of emails that arrived in recipients' inboxes. |
| `SpamRawCount` | long | no |  | The total number of emails that arrived in recipients' spam or junk mail folders. |
| `ProjectedInbox` | long | no |  | An estimate of the percentage of emails sent from the current domain that will arrive in recipients' inboxes. |
| `ProjectedSpam` | long | no |  | An estimate of the percentage of emails sent from the current domain that will arrive in recipients' spam or junk mail folders. |

### WarmupStatus

- Kind: enum
- The warmup status of a dedicated IP.

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `DONE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pinpoint-email/service/2018-07-26/pinpoint-email-2018-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
