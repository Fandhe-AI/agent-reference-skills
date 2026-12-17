---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ses/service/2010-12-01/ses-2010-12-01.json
---

# Amazon Simple Email Service operations (ses) (part 2/2)

## Signature / Usage

Operations of `ses` (sdkId `SES`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ReorderReceiptRuleSet`

- Reorders the receipt rules within a receipt rule set.<br>Note:<br>All of the rules in the rule set must be represented in this request. That is, it is error if the reorder request doesn't explicitly position all of the rules.<br>For information about managing receipt rule sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=ReorderReceiptRuleSet`
- CLI: `aws ses reorder-receipt-rule-set`
- boto3: `reorder_receipt_rule_set` (client `ses`)
- IAM actions: `ses:ReorderReceiptRuleSet`

Request (`ReorderReceiptRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | yes |  | The name of the receipt rule set to reorder. |
| `RuleNames` | list<string> | yes |  | The specified receipt rule set's receipt rules, in order. |

Response (`ReorderReceiptRuleSetResponse`):

(no members)

Errors: [`RuleDoesNotExistException`](shapes-1.md#ruledoesnotexistexception), [`RuleSetDoesNotExistException`](shapes-1.md#rulesetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `ReorderReceiptRuleSet`, lines 4904-4914 of the model file, verbatim): ReorderReceiptRuleSet

```json
          {
            "title": "ReorderReceiptRuleSet",
            "documentation": "The following example reorders the receipt rules within a receipt rule set:",
            "input": {
              "RuleSetName": "MyRuleSet",
              "RuleNames": [
                "MyRule",
                "MyOtherRule"
              ]
            }
          }
```

### `SendBounce`

- Generates and sends a bounce message to the sender of an email you received through Amazon SES. You can only use this operation on an email up to 24 hours after you receive it.<br>Note:<br>You cannot use this operation to send generic bounces for mail that was not received by Amazon SES.<br>For information about receiving email through Amazon SES, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=SendBounce`
- CLI: `aws ses send-bounce`
- boto3: `send_bounce` (client `ses`)
- IAM actions: `ses:SendBounce`

Request (`SendBounceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OriginalMessageId` | string | yes |  | The message ID of the message to be bounced. |
| `BounceSender` | string | yes |  | The address to use in the "From" header of the bounce message. This must be an identity that you have verified with Amazon SES. |
| `Explanation` | string | no |  | Human-readable text for the bounce message to explain the failure. If not specified, the text is auto-generated based on the bounced recipient information. |
| `MessageDsn` | [MessageDsn](shapes-1.md#messagedsn) | no |  | Message-related DSN fields. If not specified, Amazon SES chooses the values. |
| `BouncedRecipientInfoList` | list<[BouncedRecipientInfo](shapes-1.md#bouncedrecipientinfo)> | yes |  | A list of recipients of the bounced message, including the information required to create the Delivery Status Notifications (DSNs) for the recipients. You must specify at least one `BouncedRecipientInfo` in the list. |
| `BounceSenderArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to use the address in the "From" header of the bounce. For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html). |

Response (`SendBounceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MessageId` | string |  | The message ID of the bounce message. |

Errors: [`MessageRejected`](shapes-1.md#messagerejected)

### `SendBulkTemplatedEmail`

- Composes an email message to multiple destinations. The message body is created using an email template.<br>To send email using this operation, your call must meet the following requirements:<br>- The call must refer to an existing email template. You can create email templates using CreateTemplate.<br>- The message must be sent from a verified email address or domain.<br>- If your account is still in the Amazon SES sandbox, you may send only to verified addresses or domains, or to email addresses associated with the Amazon SES Mailbox Simulator. For more information, see [Verifying Email Addresses and Domains](https://docs.aws.amazon.com/ses/latest/dg/verify-addresses-and-domains.html) in the Amazon SES Developer Guide.<br>- The maximum message size is 10 MB.<br>- Each `Destination` parameter must include at least one recipient email address. The recipient address can be a To: address, a CC: address, or a BCC: address. If a recipient email address is invalid (that is, it is not in the format UserName@[SubDomain.]Domain.TopLevelDomain), the entire message is rejected, even if the message contains other recipients that are valid.<br>- The message may not include more than 50 recipients, across the To:, CC: and BCC: fields. If you need to send an email message to a larger audience, you can divide your recipient list into groups of 50 or fewer, and then call the `SendBulkTemplatedEmail` operation several times to send the message to each group.<br>- The number of destinations you can contact in a single call can be limited by your account's maximum sending rate.
- HTTP: `POST /` with `Action=SendBulkTemplatedEmail`
- CLI: `aws ses send-bulk-templated-email`
- boto3: `send_bulk_templated_email` (client `ses`)
- IAM actions: `ses:SendBulkTemplatedEmail`

Request (`SendBulkTemplatedEmailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | yes |  | The email address that is sending the email. This email address must be either individually verified with Amazon SES, or from a domain that has been verified with Amazon SES. For information about verifying identities, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html).<br>If you are sending on behalf of another user and have been permitted to do so by a sending authorization policy, then you must also specify the `SourceArn` parameter. For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html).<br>Note:<br>Amazon SES does not support the SMTPUTF8 extension, as described in [RFC6531](https://tools.ietf.org/html/rfc6531). For this reason, the email address string must be 7-bit ASCII. If you want to send to or from email addresses that contain Unicode characters in the domain part of an address, you must encode the domain using Punycode. Punycode is not permitted in the local part of the email address (the part before the @ sign) nor in the "friendly from" name. If you want to use Unicode characters in the "friendly from" name, you must encode the "friendly from" name using MIME encoded-word syntax, as described in [Sending raw email using the Amazon SES API](https://docs.aws.amazon.com/ses/latest/dg/send-email-raw.html). For more information about Punycode, see [RFC 3492](http://tools.ietf.org/html/rfc3492). |
| `SourceArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to send for the email address specified in the `Source` parameter.<br>For example, if the owner of `example.com` (which has ARN `arn:aws:ses:us-east-1:123456789012:identity/example.com`) attaches a policy to it that authorizes you to send from `user@example.com`, then you would specify the `SourceArn` to be `arn:aws:ses:us-east-1:123456789012:identity/example.com`, and the `Source` to be `user@example.com`.<br>For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html). |
| `ReplyToAddresses` | list<string> | no |  | The reply-to email address(es) for the message. If the recipient replies to the message, each reply-to address receives the reply. |
| `ReturnPath` | string | no |  | The email address that bounces and complaints are forwarded to when feedback forwarding is enabled. If the message cannot be delivered to the recipient, then an error message is returned from the recipient's ISP; this message is forwarded to the email address specified by the `ReturnPath` parameter. The `ReturnPath` parameter is never overwritten. This email address must be either individually verified with Amazon SES, or from a domain that has been verified with Amazon SES. |
| `ReturnPathArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to use the email address specified in the `ReturnPath` parameter.<br>For example, if the owner of `example.com` (which has ARN `arn:aws:ses:us-east-1:123456789012:identity/example.com`) attaches a policy to it that authorizes you to use `feedback@example.com`, then you would specify the `ReturnPathArn` to be `arn:aws:ses:us-east-1:123456789012:identity/example.com`, and the `ReturnPath` to be `feedback@example.com`.<br>For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html). |
| `ConfigurationSetName` | string | no |  | The name of the configuration set to use when you send an email using `SendBulkTemplatedEmail`. |
| `DefaultTags` | list<[MessageTag](shapes-1.md#messagetag)> | no |  | A list of tags, in the form of name/value pairs, to apply to an email that you send to a destination using `SendBulkTemplatedEmail`. |
| `Template` | string | yes |  | The template to use when sending this email. |
| `TemplateArn` | string | no |  | The ARN of the template to use when sending this email. |
| `DefaultTemplateData` | string | yes | length 0..262144 | A list of replacement values to apply to the template when replacement data is not specified in a Destination object. These values act as a default or fallback option when no other data is available.<br>The template data is a JSON object, typically consisting of key-value pairs in which the keys correspond to replacement tags in the email template. |
| `Destinations` | list<[BulkEmailDestination](shapes-1.md#bulkemaildestination)> | yes |  | One or more `Destination` objects. All of the recipients in a `Destination` receive the same version of the email. You can specify up to 50 `Destination` objects within a `Destinations` array. |

Response (`SendBulkTemplatedEmailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | list<[BulkEmailDestinationStatus](shapes-1.md#bulkemaildestinationstatus)> |  | One object per intended recipient. Check each response object and retry any messages with a failure status. (Note that order of responses will be respective to order of destinations in the request.)Receipt rules enable you to specify which actions |

Errors: [`AccountSendingPausedException`](shapes-1.md#accountsendingpausedexception), [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`ConfigurationSetSendingPausedException`](shapes-1.md#configurationsetsendingpausedexception), [`MailFromDomainNotVerifiedException`](shapes-1.md#mailfromdomainnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected), [`TemplateDoesNotExistException`](shapes-1.md#templatedoesnotexistexception)

### `SendCustomVerificationEmail`

- Adds an email address to the list of identities for your Amazon SES account in the current Amazon Web Services Region and attempts to verify it. As a result of executing this operation, a customized verification email is sent to the specified address.<br>To use this operation, you must first create a custom verification email template. For more information about creating and using custom verification email templates, see [Using Custom Verification Email Templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=SendCustomVerificationEmail`
- CLI: `aws ses send-custom-verification-email`
- boto3: `send_custom_verification_email` (client `ses`)
- IAM actions: `ses:SendCustomVerificationEmail`

Request (`SendCustomVerificationEmailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailAddress` | string | yes |  | The email address to verify. |
| `TemplateName` | string | yes |  | The name of the custom verification email template to use when sending the verification email. |
| `ConfigurationSetName` | string | no |  | Name of a configuration set to use when sending the verification email. |

Response (`SendCustomVerificationEmailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MessageId` | string |  | The unique message identifier returned from the `SendCustomVerificationEmail` operation. |

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`CustomVerificationEmailTemplateDoesNotExistException`](shapes-1.md#customverificationemailtemplatedoesnotexistexception), [`FromEmailAddressNotVerifiedException`](shapes-1.md#fromemailaddressnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected), [`ProductionAccessNotGrantedException`](shapes-1.md#productionaccessnotgrantedexception)

### `SendEmail`

- Composes an email message and immediately queues it for sending. To send email using this operation, your message must meet the following requirements:<br>- The message must be sent from a verified email address or domain. If you attempt to send email using a non-verified address or domain, the operation results in an "Email address not verified" error.<br>- If your account is still in the Amazon SES sandbox, you may only send to verified addresses or domains, or to email addresses associated with the Amazon SES Mailbox Simulator. For more information, see [Verifying Email Addresses and Domains](https://docs.aws.amazon.com/ses/latest/dg/verify-addresses-and-domains.html) in the Amazon SES Developer Guide.<br>- The maximum message size is 10 MB.<br>- The message must include at least one recipient email address. The recipient address can be a To: address, a CC: address, or a BCC: address. If a recipient email address is invalid (that is, it is not in the format UserName@[SubDomain.]Domain.TopLevelDomain), the entire message is rejected, even if the message contains other recipients that are valid.<br>- The message may not include more than 50 recipients, across the To:, CC: and BCC: fields. If you need to send an email message to a larger audience, you can divide your recipient list into groups of 50 or fewer, and then call the `SendEmail` operation several times to send the message to each group.<br>Important:<br>For every message that you send, the total number of recipients (including each recipient in the To:, CC: and BCC: fields) is counted against the maximum number of emails you can send in a 24-hour period (your sending quota). For more information about sending quotas in Amazon SES, see [Managing Your Amazon SES Sending Limits](https://docs.aws.amazon.com/ses/latest/dg/manage-sending-quotas.html) in the Amazon SES Developer Guide.
- HTTP: `POST /` with `Action=SendEmail`
- CLI: `aws ses send-email`
- boto3: `send_email` (client `ses`)
- IAM actions: `ses:SendEmail`

Request (`SendEmailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | yes |  | The email address that is sending the email. This email address must be either individually verified with Amazon SES, or from a domain that has been verified with Amazon SES. For information about verifying identities, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html).<br>If you are sending on behalf of another user and have been permitted to do so by a sending authorization policy, then you must also specify the `SourceArn` parameter. For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html).<br>Note:<br>Amazon SES does not support the SMTPUTF8 extension, as described in [RFC6531](https://tools.ietf.org/html/rfc6531). For this reason, the email address string must be 7-bit ASCII. If you want to send to or from email addresses that contain Unicode characters in the domain part of an address, you must encode the domain using Punycode. Punycode is not permitted in the local part of the email address (the part before the @ sign) nor in the "friendly from" name. If you want to use Unicode characters in the "friendly from" name, you must encode the "friendly from" name using MIME encoded-word syntax, as described in [Sending raw email using the Amazon SES API](https://docs.aws.amazon.com/ses/latest/dg/send-email-raw.html). For more information about Punycode, see [RFC 3492](http://tools.ietf.org/html/rfc3492). |
| `Destination` | [Destination](shapes-1.md#destination) | yes |  | The destination for this email, composed of To:, CC:, and BCC: fields. |
| `Message` | [Message](shapes-1.md#message) | yes |  | The message to be sent. |
| `ReplyToAddresses` | list<string> | no |  | The reply-to email address(es) for the message. If the recipient replies to the message, each reply-to address receives the reply. |
| `ReturnPath` | string | no |  | The email address that bounces and complaints are forwarded to when feedback forwarding is enabled. If the message cannot be delivered to the recipient, then an error message is returned from the recipient's ISP; this message is forwarded to the email address specified by the `ReturnPath` parameter. The `ReturnPath` parameter is never overwritten. This email address must be either individually verified with Amazon SES, or from a domain that has been verified with Amazon SES. |
| `SourceArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to send for the email address specified in the `Source` parameter.<br>For example, if the owner of `example.com` (which has ARN `arn:aws:ses:us-east-1:123456789012:identity/example.com`) attaches a policy to it that authorizes you to send from `user@example.com`, then you would specify the `SourceArn` to be `arn:aws:ses:us-east-1:123456789012:identity/example.com`, and the `Source` to be `user@example.com`.<br>For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html). |
| `ReturnPathArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to use the email address specified in the `ReturnPath` parameter.<br>For example, if the owner of `example.com` (which has ARN `arn:aws:ses:us-east-1:123456789012:identity/example.com`) attaches a policy to it that authorizes you to use `feedback@example.com`, then you would specify the `ReturnPathArn` to be `arn:aws:ses:us-east-1:123456789012:identity/example.com`, and the `ReturnPath` to be `feedback@example.com`.<br>For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html). |
| `Tags` | list<[MessageTag](shapes-1.md#messagetag)> | no |  | A list of tags, in the form of name/value pairs, to apply to an email that you send using `SendEmail`. Tags correspond to characteristics of the email that you define, so that you can publish email sending events. |
| `ConfigurationSetName` | string | no |  | The name of the configuration set to use when you send an email using `SendEmail`. |

Response (`SendEmailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MessageId` | string |  | The unique message identifier returned from the `SendEmail` action. |

Errors: [`AccountSendingPausedException`](shapes-1.md#accountsendingpausedexception), [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`ConfigurationSetSendingPausedException`](shapes-1.md#configurationsetsendingpausedexception), [`MailFromDomainNotVerifiedException`](shapes-1.md#mailfromdomainnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected)

Example from the model (`smithy.api#examples` of `SendEmail`, lines 5482-5521 of the model file, verbatim): SendEmail

```json
          {
            "title": "SendEmail",
            "documentation": "The following example sends a formatted email:",
            "input": {
              "Source": "sender@example.com",
              "Destination": {
                "ToAddresses": [
                  "recipient1@example.com",
                  "recipient2@example.com"
                ],
                "CcAddresses": [
                  "recipient3@example.com"
                ],
                "BccAddresses": []
              },
              "Message": {
                "Subject": {
                  "Data": "Test email",
                  "Charset": "UTF-8"
                },
                "Body": {
                  "Text": {
                    "Data": "This is the message body in text format.",
                    "Charset": "UTF-8"
                  },
                  "Html": {
                    "Data": "This message body contains HTML formatting. It can, for example, contain links like this one: <a class=\"ulink\" href=\"http://docs.aws.amazon.com/ses/latest/DeveloperGuide\" target=\"_blank\">Amazon SES Developer Guide</a>.",
                    "Charset": "UTF-8"
                  }
                }
              },
              "ReplyToAddresses": [],
              "ReturnPath": "",
              "SourceArn": "",
              "ReturnPathArn": ""
            },
            "output": {
              "MessageId": "EXAMPLE78603177f-7a5433e7-8edb-42ae-af10-f0181f34d6ee-000000"
            }
          }
```

### `SendRawEmail`

- Composes an email message and immediately queues it for sending.<br>This operation is more flexible than the `SendEmail` operation. When you use the `SendRawEmail` operation, you can specify the headers of the message as well as its content. This flexibility is useful, for example, when you need to send a multipart MIME email (such a message that contains both a text and an HTML version). You can also use this operation to send messages that include attachments.<br>The `SendRawEmail` operation has the following requirements:<br>- You can only send email from [verified email addresses or domains](https://docs.aws.amazon.com/ses/latest/dg/verify-addresses-and-domains.html). If you try to send email from an address that isn't verified, the operation results in an "Email address not verified" error.<br>- If your account is still in the [Amazon SES sandbox](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html), you can only send email to other verified addresses in your account, or to addresses that are associated with the [Amazon SES mailbox simulator](https://docs.aws.amazon.com/ses/latest/dg/send-an-email-from-console.html).<br>- The maximum message size, including attachments, is 10 MB.<br>- Each message has to include at least one recipient address. A recipient address includes any address on the To:, CC:, or BCC: lines.<br>- If you send a single message to more than one recipient address, and one of the recipient addresses isn't in a valid format (that is, it's not in the format UserName@[SubDomain.]Domain.TopLevelDomain), Amazon SES rejects the entire message, even if the other addresses are valid.<br>- Each message can include up to 50 recipient addresses across the To:, CC:, or BCC: lines. If you need to send a single message to more than 50 recipients, you have to split the list of recipient addresses into groups of less than 50 recipients, and send separate messages to each group.<br>- Amazon SES allows you to specify 8-bit Content-Transfer-Encoding for MIME message parts. However, if Amazon SES has to modify the contents of your message (for example, if you use open and click tracking), 8-bit content isn't preserved. For this reason, we highly recommend that you encode all content that isn't 7-bit ASCII. For more information, see [MIME Encoding](https://docs.aws.amazon.com/ses/latest/dg/send-email-raw.html#send-email-mime-encoding) in the Amazon SES Developer Guide.<br>Additionally, keep the following considerations in mind when using the `SendRawEmail` operation:<br>- Although you can customize the message headers when using the `SendRawEmail` operation, Amazon SES automatically applies its own `Message-ID` and `Date` headers; if you passed these headers when creating the message, they are overwritten by the values that Amazon SES provides.<br>- If you are using sending authorization to send on behalf of another user, `SendRawEmail` enables you to specify the cross-account identity for the email's Source, From, and Return-Path parameters in one of two ways: you can pass optional parameters `SourceArn`, `FromArn`, and/or `ReturnPathArn`, or you can include the following X-headers in the header of your raw email:<br>- `X-SES-SOURCE-ARN`<br>- `X-SES-FROM-ARN`<br>- `X-SES-RETURN-PATH-ARN`<br>Important:<br>Don't include these X-headers in the DKIM signature. Amazon SES removes these before it sends the email.<br>If you only specify the `SourceIdentityArn` parameter, Amazon SES sets the From and Return-Path addresses to the same identity that you specified.<br>For more information about sending authorization, see the [Using Sending Authorization with Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html) in the Amazon SES Developer Guide.<br>- For every message that you send, the total number of recipients (including each recipient in the To:, CC: and BCC: fields) is counted against the maximum number of emails you can send in a 24-hour period (your sending quota). For more information about sending quotas in Amazon SES, see [Managing Your Amazon SES Sending Limits](https://docs.aws.amazon.com/ses/latest/dg/manage-sending-quotas.html) in the Amazon SES Developer Guide.
- HTTP: `POST /` with `Action=SendRawEmail`
- CLI: `aws ses send-raw-email`
- boto3: `send_raw_email` (client `ses`)
- IAM actions: `ses:SendRawEmail`

Request (`SendRawEmailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | no |  | The identity's email address. If you do not provide a value for this parameter, you must specify a "From" address in the raw text of the message. (You can also specify both.)<br>Note:<br>Amazon SES does not support the SMTPUTF8 extension, as described in[RFC6531](https://tools.ietf.org/html/rfc6531). For this reason, the email address string must be 7-bit ASCII. If you want to send to or from email addresses that contain Unicode characters in the domain part of an address, you must encode the domain using Punycode. Punycode is not permitted in the local part of the email address (the part before the @ sign) nor in the "friendly from" name. If you want to use Unicode characters in the "friendly from" name, you must encode the "friendly from" name using MIME encoded-word syntax, as described in [Sending raw email using the Amazon SES API](https://docs.aws.amazon.com/ses/latest/dg/send-email-raw.html). For more information about Punycode, see [RFC 3492](http://tools.ietf.org/html/rfc3492).<br>If you specify the `Source` parameter and have feedback forwarding enabled, then bounces and complaints are sent to this email address. This takes precedence over any Return-Path header that you might include in the raw text of the message. |
| `Destinations` | list<string> | no |  | A list of destinations for the message, consisting of To:, CC:, and BCC: addresses. |
| `RawMessage` | [RawMessage](shapes-1.md#rawmessage) | yes |  | The raw email message itself. The message has to meet the following criteria:<br>- The message has to contain a header and a body, separated by a blank line.<br>- All of the required header fields must be present in the message.<br>- Each part of a multipart MIME message must be formatted properly.<br>- Attachments must be of a content type that Amazon SES supports. For a list on unsupported content types, see [Unsupported Attachment Types](https://docs.aws.amazon.com/ses/latest/dg/mime-types.html) in the Amazon SES Developer Guide.<br>- The entire message must be base64-encoded.<br>- If any of the MIME parts in your message contain content that is outside of the 7-bit ASCII character range, we highly recommend that you encode that content. For more information, see [Sending Raw Email](https://docs.aws.amazon.com/ses/latest/dg/send-email-raw.html) in the Amazon SES Developer Guide.<br>- Per [RFC 5321](https://tools.ietf.org/html/rfc5321#section-4.5.3.1.6), the maximum length of each line of text, including the \<CRLF>, must not exceed 1,000 characters. |
| `FromArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to specify a particular "From" address in the header of the raw email.<br>Instead of using this parameter, you can use the X-header `X-SES-FROM-ARN` in the raw message of the email. If you use both the `FromArn` parameter and the corresponding X-header, Amazon SES uses the value of the `FromArn` parameter.<br>Note:<br>For information about when to use this parameter, see the description of `SendRawEmail` in this guide, or see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization-delegate-sender-tasks-email.html). |
| `SourceArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to send for the email address specified in the `Source` parameter.<br>For example, if the owner of `example.com` (which has ARN `arn:aws:ses:us-east-1:123456789012:identity/example.com`) attaches a policy to it that authorizes you to send from `user@example.com`, then you would specify the `SourceArn` to be `arn:aws:ses:us-east-1:123456789012:identity/example.com`, and the `Source` to be `user@example.com`.<br>Instead of using this parameter, you can use the X-header `X-SES-SOURCE-ARN` in the raw message of the email. If you use both the `SourceArn` parameter and the corresponding X-header, Amazon SES uses the value of the `SourceArn` parameter.<br>Note:<br>For information about when to use this parameter, see the description of `SendRawEmail` in this guide, or see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization-delegate-sender-tasks-email.html). |
| `ReturnPathArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to use the email address specified in the `ReturnPath` parameter.<br>For example, if the owner of `example.com` (which has ARN `arn:aws:ses:us-east-1:123456789012:identity/example.com`) attaches a policy to it that authorizes you to use `feedback@example.com`, then you would specify the `ReturnPathArn` to be `arn:aws:ses:us-east-1:123456789012:identity/example.com`, and the `ReturnPath` to be `feedback@example.com`.<br>Instead of using this parameter, you can use the X-header `X-SES-RETURN-PATH-ARN` in the raw message of the email. If you use both the `ReturnPathArn` parameter and the corresponding X-header, Amazon SES uses the value of the `ReturnPathArn` parameter.<br>Note:<br>For information about when to use this parameter, see the description of `SendRawEmail` in this guide, or see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization-delegate-sender-tasks-email.html). |
| `Tags` | list<[MessageTag](shapes-1.md#messagetag)> | no |  | A list of tags, in the form of name/value pairs, to apply to an email that you send using `SendRawEmail`. Tags correspond to characteristics of the email that you define, so that you can publish email sending events. |
| `ConfigurationSetName` | string | no |  | The name of the configuration set to use when you send an email using `SendRawEmail`. |

Response (`SendRawEmailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MessageId` | string |  | The unique message identifier returned from the `SendRawEmail` action. |

Errors: [`AccountSendingPausedException`](shapes-1.md#accountsendingpausedexception), [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`ConfigurationSetSendingPausedException`](shapes-1.md#configurationsetsendingpausedexception), [`MailFromDomainNotVerifiedException`](shapes-1.md#mailfromdomainnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected)

Example from the model (`smithy.api#examples` of `SendRawEmail`, lines 5635-5651 of the model file, verbatim): SendRawEmail

```json
          {
            "title": "SendRawEmail",
            "documentation": "The following example sends an email with an attachment:",
            "input": {
              "Source": "",
              "Destinations": [],
              "RawMessage": {
                "Data": "From: sender@example.com\\nTo: recipient@example.com\\nSubject: Test email (contains an attachment)\\nMIME-Version: 1.0\\nContent-type: Multipart/Mixed; boundary=\"NextPart\"\\n\\n--NextPart\\nContent-Type: text/plain\\n\\nThis is the message body.\\n\\n--NextPart\\nContent-Type: text/plain;\\nContent-Disposition: attachment; filename=\"attachment.txt\"\\n\\nThis is the text in the attachment.\\n\\n--NextPart--"
              },
              "FromArn": "",
              "SourceArn": "",
              "ReturnPathArn": ""
            },
            "output": {
              "MessageId": "EXAMPLEf3f73d99b-c63fb06f-d263-41f8-a0fb-d0dc67d56c07-000000"
            }
          }
```

### `SendTemplatedEmail`

- Composes an email message using an email template and immediately queues it for sending.<br>To send email using this operation, your call must meet the following requirements:<br>- The call must refer to an existing email template. You can create email templates using the CreateTemplate operation.<br>- The message must be sent from a verified email address or domain.<br>- If your account is still in the Amazon SES sandbox, you may only send to verified addresses or domains, or to email addresses associated with the Amazon SES Mailbox Simulator. For more information, see [Verifying Email Addresses and Domains](https://docs.aws.amazon.com/ses/latest/dg/verify-addresses-and-domains.html) in the Amazon SES Developer Guide.<br>- The maximum message size is 10 MB.<br>- Calls to the `SendTemplatedEmail` operation may only include one `Destination` parameter. A destination is a set of recipients that receives the same version of the email. The `Destination` parameter can include up to 50 recipients, across the To:, CC: and BCC: fields.<br>- The `Destination` parameter must include at least one recipient email address. The recipient address can be a To: address, a CC: address, or a BCC: address. If a recipient email address is invalid (that is, it is not in the format UserName@[SubDomain.]Domain.TopLevelDomain), the entire message is rejected, even if the message contains other recipients that are valid.<br>Important:<br>If your call to the `SendTemplatedEmail` operation includes all of the required parameters, Amazon SES accepts it and returns a Message ID. However, if Amazon SES can't render the email because the template contains errors, it doesn't send the email. Additionally, because it already accepted the message, Amazon SES doesn't return a message stating that it was unable to send the email.<br>For these reasons, we highly recommend that you set up Amazon SES to send you notifications when Rendering Failure events occur. For more information, see [Sending Personalized Email Using the Amazon SES API](https://docs.aws.amazon.com/ses/latest/dg/send-personalized-email-api.html) in the Amazon Simple Email Service Developer Guide.
- HTTP: `POST /` with `Action=SendTemplatedEmail`
- CLI: `aws ses send-templated-email`
- boto3: `send_templated_email` (client `ses`)
- IAM actions: `ses:SendTemplatedEmail`

Request (`SendTemplatedEmailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | yes |  | The email address that is sending the email. This email address must be either individually verified with Amazon SES, or from a domain that has been verified with Amazon SES. For information about verifying identities, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html).<br>If you are sending on behalf of another user and have been permitted to do so by a sending authorization policy, then you must also specify the `SourceArn` parameter. For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html).<br>Note:<br>Amazon SES does not support the SMTPUTF8 extension, as described in [RFC6531](https://tools.ietf.org/html/rfc6531). for this reason, The email address string must be 7-bit ASCII. If you want to send to or from email addresses that contain Unicode characters in the domain part of an address, you must encode the domain using Punycode. Punycode is not permitted in the local part of the email address (the part before the @ sign) nor in the "friendly from" name. If you want to use Unicode characters in the "friendly from" name, you must encode the "friendly from" name using MIME encoded-word syntax, as described in [Sending raw email using the Amazon SES API](https://docs.aws.amazon.com/ses/latest/dg/send-email-raw.html). For more information about Punycode, see [RFC 3492](http://tools.ietf.org/html/rfc3492). |
| `Destination` | [Destination](shapes-1.md#destination) | yes |  | The destination for this email, composed of To:, CC:, and BCC: fields. A Destination can include up to 50 recipients across these three fields. |
| `ReplyToAddresses` | list<string> | no |  | The reply-to email address(es) for the message. If the recipient replies to the message, each reply-to address receives the reply. |
| `ReturnPath` | string | no |  | The email address that bounces and complaints are forwarded to when feedback forwarding is enabled. If the message cannot be delivered to the recipient, then an error message is returned from the recipient's ISP; this message is forwarded to the email address specified by the `ReturnPath` parameter. The `ReturnPath` parameter is never overwritten. This email address must be either individually verified with Amazon SES, or from a domain that has been verified with Amazon SES. |
| `SourceArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to send for the email address specified in the `Source` parameter.<br>For example, if the owner of `example.com` (which has ARN `arn:aws:ses:us-east-1:123456789012:identity/example.com`) attaches a policy to it that authorizes you to send from `user@example.com`, then you would specify the `SourceArn` to be `arn:aws:ses:us-east-1:123456789012:identity/example.com`, and the `Source` to be `user@example.com`.<br>For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html). |
| `ReturnPathArn` | string | no |  | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to use the email address specified in the `ReturnPath` parameter.<br>For example, if the owner of `example.com` (which has ARN `arn:aws:ses:us-east-1:123456789012:identity/example.com`) attaches a policy to it that authorizes you to use `feedback@example.com`, then you would specify the `ReturnPathArn` to be `arn:aws:ses:us-east-1:123456789012:identity/example.com`, and the `ReturnPath` to be `feedback@example.com`.<br>For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html). |
| `Tags` | list<[MessageTag](shapes-1.md#messagetag)> | no |  | A list of tags, in the form of name/value pairs, to apply to an email that you send using `SendTemplatedEmail`. Tags correspond to characteristics of the email that you define, so that you can publish email sending events. |
| `ConfigurationSetName` | string | no |  | The name of the configuration set to use when you send an email using `SendTemplatedEmail`. |
| `Template` | string | yes |  | The template to use when sending this email. |
| `TemplateArn` | string | no |  | The ARN of the template to use when sending this email. |
| `TemplateData` | string | yes | length 0..262144 | A list of replacement values to apply to the template. This parameter is a JSON object, typically consisting of key-value pairs in which the keys correspond to replacement tags in the email template. |

Response (`SendTemplatedEmailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MessageId` | string |  | The unique message identifier returned from the `SendTemplatedEmail` action. |

Errors: [`AccountSendingPausedException`](shapes-1.md#accountsendingpausedexception), [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`ConfigurationSetSendingPausedException`](shapes-1.md#configurationsetsendingpausedexception), [`MailFromDomainNotVerifiedException`](shapes-1.md#mailfromdomainnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected), [`TemplateDoesNotExistException`](shapes-1.md#templatedoesnotexistexception)

### `SetActiveReceiptRuleSet`

- Sets the specified receipt rule set as the active receipt rule set.<br>Note:<br>To disable your email-receiving through Amazon SES completely, you can call this operation with `RuleSetName` set to null.<br>For information about managing receipt rule sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=SetActiveReceiptRuleSet`
- CLI: `aws ses set-active-receipt-rule-set`
- boto3: `set_active_receipt_rule_set` (client `ses`)
- IAM actions: `ses:SetActiveReceiptRuleSet`

Request (`SetActiveReceiptRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | no |  | The name of the receipt rule set to make active. Setting this value to null disables all email receiving. |

Response (`SetActiveReceiptRuleSetResponse`):

(no members)

Errors: [`RuleSetDoesNotExistException`](shapes-1.md#rulesetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `SetActiveReceiptRuleSet`, lines 5877-5883 of the model file, verbatim): SetActiveReceiptRuleSet

```json
          {
            "title": "SetActiveReceiptRuleSet",
            "documentation": "The following example sets the active receipt rule set:",
            "input": {
              "RuleSetName": "RuleSetToActivate"
            }
          }
```

### `SetIdentityDkimEnabled`

- Enables or disables Easy DKIM signing of email sent from an identity. If Easy DKIM signing is enabled for a domain, then Amazon SES uses DKIM to sign all email that it sends from addresses on that domain. If Easy DKIM signing is enabled for an email address, then Amazon SES uses DKIM to sign all email it sends from that address.<br>Note:<br>For email addresses (for example, `user@example.com`), you can only enable DKIM signing if the corresponding domain (in this case, `example.com`) has been set up to use Easy DKIM.<br>You can enable DKIM signing for an identity at any time after you start the verification process for the identity, even if the verification process isn't complete.<br>You can execute this operation no more than once per second.<br>For more information about Easy DKIM signing, go to the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-easy.html).
- HTTP: `POST /` with `Action=SetIdentityDkimEnabled`
- CLI: `aws ses set-identity-dkim-enabled`
- boto3: `set_identity_dkim_enabled` (client `ses`)
- IAM actions: `ses:SetIdentityDkimEnabled`

Request (`SetIdentityDkimEnabledRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes |  | The identity for which DKIM signing should be enabled or disabled. |
| `DkimEnabled` | boolean | yes | model default `false` | Sets whether DKIM signing is enabled for an identity. Set to `true` to enable DKIM signing for this identity; `false` to disable it. |

Response (`SetIdentityDkimEnabledResponse`):

(no members)

Example from the model (`smithy.api#examples` of `SetIdentityDkimEnabled`, lines 5921-5928 of the model file, verbatim): SetIdentityDkimEnabled

```json
          {
            "title": "SetIdentityDkimEnabled",
            "documentation": "The following example configures Amazon SES to Easy DKIM-sign the email sent from an identity:",
            "input": {
              "Identity": "user@example.com",
              "DkimEnabled": true
            }
          }
```

### `SetIdentityFeedbackForwardingEnabled`

- Given an identity (an email address or a domain), enables or disables whether Amazon SES forwards bounce and complaint notifications as email. Feedback forwarding can only be disabled when Amazon Simple Notification Service (Amazon SNS) topics are specified for both bounces and complaints.<br>Note:<br>Feedback forwarding does not apply to delivery notifications. Delivery notifications are only available through Amazon SNS.<br>You can execute this operation no more than once per second.<br>For more information about using notifications with Amazon SES, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity-using-notifications.html).
- HTTP: `POST /` with `Action=SetIdentityFeedbackForwardingEnabled`
- CLI: `aws ses set-identity-feedback-forwarding-enabled`
- boto3: `set_identity_feedback_forwarding_enabled` (client `ses`)
- IAM actions: `ses:SetIdentityFeedbackForwardingEnabled`

Request (`SetIdentityFeedbackForwardingEnabledRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes |  | The identity for which to set bounce and complaint notification forwarding. Examples: `user@example.com`, `example.com`. |
| `ForwardingEnabled` | boolean | yes | model default `false` | Sets whether Amazon SES forwards bounce and complaint notifications as email. `true` specifies that Amazon SES forwards bounce and complaint notifications as email, in addition to any Amazon SNS topic publishing otherwise specified. `false` specifies that Amazon SES publishes bounce and complaint notifications only through Amazon SNS. This value can only be set to `false` when Amazon SNS topics are set for both `Bounce` and `Complaint` notification types. |

Response (`SetIdentityFeedbackForwardingEnabledResponse`):

(no members)

Example from the model (`smithy.api#examples` of `SetIdentityFeedbackForwardingEnabled`, lines 5975-5982 of the model file, verbatim): SetIdentityFeedbackForwardingEnabled

```json
          {
            "title": "SetIdentityFeedbackForwardingEnabled",
            "documentation": "The following example configures Amazon SES to forward an identity's bounces and complaints via email:",
            "input": {
              "Identity": "user@example.com",
              "ForwardingEnabled": true
            }
          }
```

### `SetIdentityHeadersInNotificationsEnabled`

- Given an identity (an email address or a domain), sets whether Amazon SES includes the original email headers in the Amazon Simple Notification Service (Amazon SNS) notifications of a specified type.<br>You can execute this operation no more than once per second.<br>For more information about using notifications with Amazon SES, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity-using-notifications.html).
- HTTP: `POST /` with `Action=SetIdentityHeadersInNotificationsEnabled`
- CLI: `aws ses set-identity-headers-in-notifications-enabled`
- boto3: `set_identity_headers_in_notifications_enabled` (client `ses`)
- IAM actions: `ses:SetIdentityHeadersInNotificationsEnabled`

Request (`SetIdentityHeadersInNotificationsEnabledRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes |  | The identity for which to enable or disable headers in notifications. Examples: `user@example.com`, `example.com`. |
| `NotificationType` | [NotificationType](shapes-1.md#notificationtype) | yes |  | The notification type for which to enable or disable headers in notifications. |
| `Enabled` | boolean | yes | model default `false` | Sets whether Amazon SES includes the original email headers in Amazon SNS notifications of the specified notification type. A value of `true` specifies that Amazon SES includes headers in notifications, and a value of `false` specifies that Amazon SES does not include headers in notifications.<br>This value can only be set when `NotificationType` is already set to use a particular Amazon SNS topic. |

Response (`SetIdentityHeadersInNotificationsEnabledResponse`):

(no members)

Example from the model (`smithy.api#examples` of `SetIdentityHeadersInNotificationsEnabled`, lines 6029-6037 of the model file, verbatim): SetIdentityHeadersInNotificationsEnabled

```json
          {
            "title": "SetIdentityHeadersInNotificationsEnabled",
            "documentation": "The following example configures Amazon SES to include the original email headers in the Amazon SNS bounce notifications for an identity:",
            "input": {
              "Identity": "user@example.com",
              "NotificationType": "Bounce",
              "Enabled": true
            }
          }
```

### `SetIdentityMailFromDomain`

- Enables or disables the custom MAIL FROM domain setup for a verified identity (an email address or a domain).<br>Important:<br>To send emails using the specified MAIL FROM domain, you must add an MX record to your MAIL FROM domain's DNS settings. To ensure that your emails pass Sender Policy Framework (SPF) checks, you must also add or update an SPF record. For more information, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/mail-from.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=SetIdentityMailFromDomain`
- CLI: `aws ses set-identity-mail-from-domain`
- boto3: `set_identity_mail_from_domain` (client `ses`)
- IAM actions: `ses:SetIdentityMailFromDomain`

Request (`SetIdentityMailFromDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes |  | The verified identity. |
| `MailFromDomain` | string | no |  | The custom MAIL FROM domain for the verified identity to use. The MAIL FROM domain must 1) be a subdomain of the verified identity, 2) not be used in a "From" address if the MAIL FROM domain is the destination of email feedback forwarding (for more information, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/mail-from.html)), and 3) not be used to receive emails. A value of `null` disables the custom MAIL FROM setting for the identity. |
| `BehaviorOnMXFailure` | [BehaviorOnMXFailure](shapes-1.md#behavioronmxfailure) | no |  | The action for Amazon SES to take if it cannot successfully read the required MX record when you send an email. If you choose `UseDefaultValue`, Amazon SES uses amazonses.com (or a subdomain of that) as the MAIL FROM domain. If you choose `RejectMessage`, Amazon SES returns a `MailFromDomainNotVerified` error and not send the email.<br>The action specified in `BehaviorOnMXFailure` is taken when the custom MAIL FROM domain setup is in the `Pending`, `Failed`, and `TemporaryFailure` states. |

Response (`SetIdentityMailFromDomainResponse`):

(no members)

Example from the model (`smithy.api#examples` of `SetIdentityMailFromDomain`, lines 6091-6099 of the model file, verbatim): SetIdentityMailFromDomain

```json
          {
            "title": "SetIdentityMailFromDomain",
            "documentation": "The following example configures Amazon SES to use a custom MAIL FROM domain for an identity:",
            "input": {
              "Identity": "user@example.com",
              "MailFromDomain": "bounces.example.com",
              "BehaviorOnMXFailure": "UseDefaultValue"
            }
          }
```

### `SetIdentityNotificationTopic`

- Sets an Amazon Simple Notification Service (Amazon SNS) topic to use when delivering notifications. When you use this operation, you specify a verified identity, such as an email address or domain. When you send an email that uses the chosen identity in the Source field, Amazon SES sends notifications to the topic you specified. You can send bounce, complaint, or delivery notifications (or any combination of the three) to the Amazon SNS topic that you specify.<br>You can execute this operation no more than once per second.<br>For more information about feedback notification, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity-using-notifications.html).
- HTTP: `POST /` with `Action=SetIdentityNotificationTopic`
- CLI: `aws ses set-identity-notification-topic`
- boto3: `set_identity_notification_topic` (client `ses`)
- IAM actions: `ses:SetIdentityNotificationTopic`

Request (`SetIdentityNotificationTopicRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes |  | The identity (email address or domain) for the Amazon SNS topic.<br>Important:<br>You can only specify a verified identity for this parameter.<br>You can specify an identity by using its name or by using its Amazon Resource Name (ARN). The following examples are all valid identities: `sender@example.com`, `example.com`, `arn:aws:ses:us-east-1:123456789012:identity/example.com`. |
| `NotificationType` | [NotificationType](shapes-1.md#notificationtype) | yes |  | The type of notifications that are published to the specified Amazon SNS topic. |
| `SnsTopic` | string | no |  | The Amazon Resource Name (ARN) of the Amazon SNS topic. If the parameter is omitted from the request or a null value is passed, `SnsTopic` is cleared and publishing is disabled. |

Response (`SetIdentityNotificationTopicResponse`):

(no members)

Example from the model (`smithy.api#examples` of `SetIdentityNotificationTopic`, lines 6150-6158 of the model file, verbatim): SetIdentityNotificationTopic

```json
          {
            "title": "SetIdentityNotificationTopic",
            "documentation": "The following example sets the Amazon SNS topic to which Amazon SES will publish bounce, complaint, and/or delivery notifications for emails sent with the specified identity as the Source:",
            "input": {
              "Identity": "user@example.com",
              "NotificationType": "Bounce",
              "SnsTopic": "arn:aws:sns:us-west-2:111122223333:MyTopic"
            }
          }
```

### `SetReceiptRulePosition`

- Sets the position of the specified receipt rule in the receipt rule set.<br>For information about managing receipt rules, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=SetReceiptRulePosition`
- CLI: `aws ses set-receipt-rule-position`
- boto3: `set_receipt_rule_position` (client `ses`)
- IAM actions: `ses:SetReceiptRulePosition`

Request (`SetReceiptRulePositionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | yes |  | The name of the receipt rule set that contains the receipt rule to reposition. |
| `RuleName` | string | yes |  | The name of the receipt rule to reposition. |
| `After` | string | no |  | The name of the receipt rule after which to place the specified receipt rule. |

Response (`SetReceiptRulePositionResponse`):

(no members)

Errors: [`RuleDoesNotExistException`](shapes-1.md#ruledoesnotexistexception), [`RuleSetDoesNotExistException`](shapes-1.md#rulesetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `SetReceiptRulePosition`, lines 6218-6226 of the model file, verbatim): SetReceiptRulePosition

```json
          {
            "title": "SetReceiptRulePosition",
            "documentation": "The following example sets the position of a receipt rule in a receipt rule set:",
            "input": {
              "RuleSetName": "MyRuleSet",
              "RuleName": "RuleToReposition",
              "After": "PutRuleAfterThisRule"
            }
          }
```

### `TestRenderTemplate`

- Creates a preview of the MIME content of an email when provided with a template and a set of replacement data.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=TestRenderTemplate`
- CLI: `aws ses test-render-template`
- boto3: `test_render_template` (client `ses`)
- IAM actions: `ses:TestRenderTemplate`

Request (`TestRenderTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes |  | The name of the template to render. |
| `TemplateData` | string | yes | length 0..262144 | A list of replacement values to apply to the template. This parameter is a JSON object, typically consisting of key-value pairs in which the keys correspond to replacement tags in the email template. |

Response (`TestRenderTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RenderedTemplate` | string |  | The complete MIME message rendered by applying the data in the TemplateData parameter to the template specified in the TemplateName parameter. |

Errors: [`InvalidRenderingParameterException`](shapes-1.md#invalidrenderingparameterexception), [`MissingRenderingAttributeException`](shapes-1.md#missingrenderingattributeexception), [`TemplateDoesNotExistException`](shapes-1.md#templatedoesnotexistexception)

### `UpdateAccountSendingEnabled`

- Enables or disables email sending across your entire Amazon SES account in the current Amazon Web Services Region. You can use this operation in conjunction with Amazon CloudWatch alarms to temporarily pause email sending across your Amazon SES account in a given Amazon Web Services Region when reputation metrics (such as your bounce or complaint rates) reach certain thresholds.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=UpdateAccountSendingEnabled`
- CLI: `aws ses update-account-sending-enabled`
- boto3: `update_account_sending_enabled` (client `ses`)
- IAM actions: `ses:UpdateAccountSendingEnabled`

Request (`UpdateAccountSendingEnabledRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no | model default `false` | Describes whether email sending is enabled or disabled for your Amazon SES account in the current Amazon Web Services Region. |

Response: none

Example from the model (`smithy.api#examples` of `UpdateAccountSendingEnabled`, lines 7851-7857 of the model file, verbatim): UpdateAccountSendingEnabled

```json
          {
            "title": "UpdateAccountSendingEnabled",
            "documentation": "The following example updated the sending status for this account.",
            "input": {
              "Enabled": true
            }
          }
```

### `UpdateConfigurationSetEventDestination`

- Updates the event destination of a configuration set. Event destinations are associated with configuration sets, which enable you to publish email sending events to Amazon CloudWatch, Amazon Kinesis Firehose, or Amazon Simple Notification Service (Amazon SNS). For information about using configuration sets, see [Monitoring Your Amazon SES Sending Activity](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html) in the Amazon SES Developer Guide.<br>Note:<br>When you create or update an event destination, you must provide one, and only one, destination. The destination can be Amazon CloudWatch, Amazon Kinesis Firehose, or Amazon Simple Notification Service (Amazon SNS).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=UpdateConfigurationSetEventDestination`
- CLI: `aws ses update-configuration-set-event-destination`
- boto3: `update_configuration_set_event_destination` (client `ses`)
- IAM actions: `ses:UpdateConfigurationSetEventDestination`, `iam:PassRole`

Request (`UpdateConfigurationSetEventDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set that contains the event destination. |
| `EventDestination` | [EventDestination](shapes-1.md#eventdestination) | yes |  | The event destination object. |

Response (`UpdateConfigurationSetEventDestinationResponse`):

(no members)

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`EventDestinationDoesNotExistException`](shapes-1.md#eventdestinationdoesnotexistexception), [`InvalidCloudWatchDestinationException`](shapes-1.md#invalidcloudwatchdestinationexception), [`InvalidFirehoseDestinationException`](shapes-1.md#invalidfirehosedestinationexception), [`InvalidSNSDestinationException`](shapes-1.md#invalidsnsdestinationexception)

### `UpdateConfigurationSetReputationMetricsEnabled`

- Enables or disables the publishing of reputation metrics for emails sent using a specific configuration set in a given Amazon Web Services Region. Reputation metrics include bounce and complaint rates. These metrics are published to Amazon CloudWatch. By using CloudWatch, you can create alarms when bounce or complaint rates exceed certain thresholds.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=UpdateConfigurationSetReputationMetricsEnabled`
- CLI: `aws ses update-configuration-set-reputation-metrics-enabled`
- boto3: `update_configuration_set_reputation_metrics_enabled` (client `ses`)
- IAM actions: `ses:UpdateConfigurationSetReputationMetricsEnabled`

Request (`UpdateConfigurationSetReputationMetricsEnabledRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set to update. |
| `Enabled` | boolean | yes | model default `false` | Describes whether or not Amazon SES publishes reputation metrics for the configuration set, such as bounce and complaint rates, to Amazon CloudWatch. |

Response: none

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `UpdateConfigurationSetReputationMetricsEnabled`, lines 7953-7960 of the model file, verbatim): UpdateConfigurationSetReputationMetricsEnabled

```json
          {
            "title": "UpdateConfigurationSetReputationMetricsEnabled",
            "documentation": "Set the reputationMetricsEnabled flag for a specific configuration set.",
            "input": {
              "ConfigurationSetName": "foo",
              "Enabled": true
            }
          }
```

### `UpdateConfigurationSetSendingEnabled`

- Enables or disables email sending for messages sent using a specific configuration set in a given Amazon Web Services Region. You can use this operation in conjunction with Amazon CloudWatch alarms to temporarily pause email sending for a configuration set when the reputation metrics for that configuration set (such as your bounce on complaint rate) exceed certain thresholds.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=UpdateConfigurationSetSendingEnabled`
- CLI: `aws ses update-configuration-set-sending-enabled`
- boto3: `update_configuration_set_sending_enabled` (client `ses`)
- IAM actions: `ses:UpdateConfigurationSetSendingEnabled`

Request (`UpdateConfigurationSetSendingEnabledRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set to update. |
| `Enabled` | boolean | yes | model default `false` | Describes whether email sending is enabled or disabled for the configuration set. |

Response: none

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `UpdateConfigurationSetSendingEnabled`, lines 8004-8011 of the model file, verbatim): UpdateConfigurationSetReputationMetricsEnabled

```json
          {
            "title": "UpdateConfigurationSetReputationMetricsEnabled",
            "documentation": "Set the sending enabled flag for a specific configuration set.",
            "input": {
              "ConfigurationSetName": "foo",
              "Enabled": true
            }
          }
```

### `UpdateConfigurationSetTrackingOptions`

- Modifies an association between a configuration set and a custom domain for open and click event tracking.<br>By default, images and links used for tracking open and click events are hosted on domains operated by Amazon SES. You can configure a subdomain of your own to handle these events. For information about using custom domains, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/configure-custom-open-click-domains.html).
- HTTP: `POST /` with `Action=UpdateConfigurationSetTrackingOptions`
- CLI: `aws ses update-configuration-set-tracking-options`
- boto3: `update_configuration_set_tracking_options` (client `ses`)
- IAM actions: `ses:UpdateConfigurationSetTrackingOptions`

Request (`UpdateConfigurationSetTrackingOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set. |
| `TrackingOptions` | [TrackingOptions](shapes-1.md#trackingoptions) | yes |  |  |

Response (`UpdateConfigurationSetTrackingOptionsResponse`):

(no members)

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`InvalidTrackingOptionsException`](shapes-1.md#invalidtrackingoptionsexception), [`TrackingOptionsDoesNotExistException`](shapes-1.md#trackingoptionsdoesnotexistexception)

### `UpdateCustomVerificationEmailTemplate`

- Updates an existing custom verification email template.<br>For more information about custom verification email templates, see [Using Custom Verification Email Templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=UpdateCustomVerificationEmailTemplate`
- CLI: `aws ses update-custom-verification-email-template`
- boto3: `update_custom_verification_email_template` (client `ses`)
- IAM actions: `ses:UpdateCustomVerificationEmailTemplate`

Request (`UpdateCustomVerificationEmailTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes |  | The name of the custom verification email template to update. |
| `FromEmailAddress` | string | no |  | The email address that the custom verification email is sent from. |
| `TemplateSubject` | string | no |  | The subject line of the custom verification email. |
| `TemplateContent` | string | no |  | The content of the custom verification email. The total size of the email must be less than 10 MB. The message body may contain HTML, with some limitations. For more information, see [Custom Verification Email Frequently Asked Questions](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide. |
| `SuccessRedirectionURL` | string | no |  | The URL that the recipient of the verification email is sent to if his or her address is successfully verified. |
| `FailureRedirectionURL` | string | no |  | The URL that the recipient of the verification email is sent to if his or her address is not successfully verified. |

Response: none

Errors: [`CustomVerificationEmailInvalidContentException`](shapes-1.md#customverificationemailinvalidcontentexception), [`CustomVerificationEmailTemplateDoesNotExistException`](shapes-1.md#customverificationemailtemplatedoesnotexistexception), [`FromEmailAddressNotVerifiedException`](shapes-1.md#fromemailaddressnotverifiedexception)

### `UpdateReceiptRule`

- Updates a receipt rule.<br>For information about managing receipt rules, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=UpdateReceiptRule`
- CLI: `aws ses update-receipt-rule`
- boto3: `update_receipt_rule` (client `ses`)
- IAM actions: `ses:UpdateReceiptRule`, `iam:PassRole`

Request (`UpdateReceiptRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | yes |  | The name of the receipt rule set that the receipt rule belongs to. |
| `Rule` | [ReceiptRule](shapes-1.md#receiptrule) | yes |  | A data structure that contains the updated receipt rule information. |

Response (`UpdateReceiptRuleResponse`):

(no members)

Errors: [`InvalidLambdaFunctionException`](shapes-1.md#invalidlambdafunctionexception), [`InvalidS3ConfigurationException`](shapes-1.md#invalids3configurationexception), [`InvalidSnsTopicException`](shapes-1.md#invalidsnstopicexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RuleDoesNotExistException`](shapes-1.md#ruledoesnotexistexception), [`RuleSetDoesNotExistException`](shapes-1.md#rulesetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `UpdateReceiptRule`, lines 8192-8212 of the model file, verbatim): UpdateReceiptRule

```json
          {
            "title": "UpdateReceiptRule",
            "documentation": "The following example updates a receipt rule to use an Amazon S3 action:",
            "input": {
              "RuleSetName": "MyRuleSet",
              "Rule": {
                "TlsPolicy": "Optional",
                "Enabled": true,
                "Name": "MyRule",
                "Actions": [
                  {
                    "S3Action": {
                      "ObjectKeyPrefix": "email",
                      "BucketName": "MyBucket"
                    }
                  }
                ],
                "ScanEnabled": true
              }
            }
          }
```

### `UpdateTemplate`

- Updates an email template. Email templates enable you to send personalized email to one or more destinations in a single operation. For more information, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/send-personalized-email-api.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=UpdateTemplate`
- CLI: `aws ses update-template`
- boto3: `update_template` (client `ses`)
- IAM actions: `ses:UpdateTemplate`

Request (`UpdateTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Template` | [Template](shapes-1.md#template) | yes |  |  |

Response (`UpdateTemplateResponse`):

(no members)

Errors: [`InvalidTemplateException`](shapes-1.md#invalidtemplateexception), [`TemplateDoesNotExistException`](shapes-1.md#templatedoesnotexistexception)

### `VerifyDomainDkim`

- Returns a set of DKIM tokens for a domain identity.<br>Important:<br>When you execute the `VerifyDomainDkim` operation, the domain that you specify is added to the list of identities that are associated with your account. This is true even if you haven't already associated the domain with your account by using the `VerifyDomainIdentity` operation. However, you can't send email from the domain until you either successfully [verify it](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#verify-domain-procedure) or you successfully [set up DKIM for it](https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-easy.html).<br>You use the tokens that are generated by this operation to create CNAME records. When Amazon SES detects that you've added these records to the DNS configuration for a domain, you can start sending email from that domain. You can start sending email even if you haven't added the TXT record provided by the VerifyDomainIdentity operation to the DNS configuration for your domain. All email that you send from the domain is authenticated using DKIM.<br>To create the CNAME records for DKIM authentication, use the following values:<br>- Name: token.\_domainkey.example.com<br>- Type: CNAME<br>- Value: token.dkim.amazonses.com<br>In the preceding example, replace token with one of the tokens that are generated when you execute this operation. Replace example.com with your domain. Repeat this process for each token that's generated by this operation.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=VerifyDomainDkim`
- CLI: `aws ses verify-domain-dkim`
- boto3: `verify_domain_dkim` (client `ses`)
- IAM actions: `ses:VerifyDomainDkim`

Request (`VerifyDomainDkimRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes |  | The name of the domain to be verified for Easy DKIM signing. |

Response (`VerifyDomainDkimResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DkimTokens` | list<string> |  | A set of character strings that represent the domain's identity. If the identity is an email address, the tokens represent the domain of that address.<br>Using these tokens, you need to create DNS CNAME records that point to DKIM public keys that are hosted by Amazon SES. Amazon Web Services eventually detects that you've updated your DNS records. This detection process might take up to 72 hours. After successful detection, Amazon SES is able to DKIM-sign email originating from that domain. (This only applies to domain identities, not email address identities.)<br>For more information about creating DNS records using DKIM tokens, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-easy.html). |

Example from the model (`smithy.api#examples` of `VerifyDomainDkim`, lines 8352-8365 of the model file, verbatim): VerifyDomainDkim

```json
          {
            "title": "VerifyDomainDkim",
            "documentation": "The following example generates DKIM tokens for a domain that has been verified with Amazon SES:",
            "input": {
              "Domain": "example.com"
            },
            "output": {
              "DkimTokens": [
                "EXAMPLEq76owjnks3lnluwg65scbemvw",
                "EXAMPLEi3dnsj67hstzaj673klariwx2",
                "EXAMPLEwfbtcukvimehexktmdtaz6naj"
              ]
            }
          }
```

### `VerifyDomainIdentity`

- Adds a domain to the list of identities for your Amazon SES account in the current Amazon Web Services Region and attempts to verify it. For more information about verifying domains, see [Verifying Email Addresses and Domains](https://docs.aws.amazon.com/ses/latest/dg/verify-addresses-and-domains.html) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=VerifyDomainIdentity`
- CLI: `aws ses verify-domain-identity`
- boto3: `verify_domain_identity` (client `ses`)
- IAM actions: `ses:VerifyDomainIdentity`

Request (`VerifyDomainIdentityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes |  | The domain to be verified. |

Response (`VerifyDomainIdentityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerificationToken` | string |  | A TXT record that you must place in the DNS settings of the domain to complete domain verification with Amazon SES.<br>As Amazon SES searches for the TXT record, the domain's verification status is "Pending". When Amazon SES detects the record, the domain's verification status changes to "Success". If Amazon SES is unable to detect the record within 72 hours, the domain's verification status changes to "Failed." In that case, to verify the domain, you must restart the verification process from the beginning. The domain's verification status also changes to "Success" when it is DKIM verified. |

Example from the model (`smithy.api#examples` of `VerifyDomainIdentity`, lines 8412-8421 of the model file, verbatim): VerifyDomainIdentity

```json
          {
            "title": "VerifyDomainIdentity",
            "documentation": "The following example starts the domain verification process with Amazon SES:",
            "input": {
              "Domain": "example.com"
            },
            "output": {
              "VerificationToken": "eoEmxw+YaYhb3h3iVJHuXMJXqeu1q1/wwmvjuEXAMPLE"
            }
          }
```

### `VerifyEmailAddress`

- Deprecated. Use the `VerifyEmailIdentity` operation to verify a new email address.
- HTTP: `POST /` with `Action=VerifyEmailAddress`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `verify_email_address` (client `ses`)
- IAM actions: `ses:VerifyEmailAddress`

Request (`VerifyEmailAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailAddress` | string | yes |  | The email address to be verified. |

Response: none

Example from the model (`smithy.api#examples` of `VerifyEmailAddress`, lines 8468-8474 of the model file, verbatim): VerifyEmailAddress

```json
          {
            "title": "VerifyEmailAddress",
            "documentation": "The following example starts the email address verification process with Amazon SES:",
            "input": {
              "EmailAddress": "user@example.com"
            }
          }
```

### `VerifyEmailIdentity`

- Adds an email address to the list of identities for your Amazon SES account in the current Amazon Web Services Region and attempts to verify it. As a result of executing this operation, a verification email is sent to the specified address.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=VerifyEmailIdentity`
- CLI: `aws ses verify-email-identity`
- boto3: `verify_email_identity` (client `ses`)
- IAM actions: `ses:VerifyEmailIdentity`

Request (`VerifyEmailIdentityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailAddress` | string | yes |  | The email address to be verified. |

Response (`VerifyEmailIdentityResponse`):

(no members)

Example from the model (`smithy.api#examples` of `VerifyEmailIdentity`, lines 8505-8511 of the model file, verbatim): VerifyEmailIdentity

```json
          {
            "title": "VerifyEmailIdentity",
            "documentation": "The following example starts the email address verification process with Amazon SES:",
            "input": {
              "EmailAddress": "user@example.com"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ses/service/2010-12-01/ses-2010-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `VerifyEmailAddress` says "Deprecated. Use the VerifyEmailIdentity operation to verify a new email address.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `SendEmail`: the entry lists `ses:SendEmail`, `ses:SendRawEmail`, `ses:SendTemplatedEmail`; the actions table links `ses:SendRawEmail` to https://docs.aws.amazon.com/ses/latest/APIReference/API_SendRawEmail.html; `ses:SendTemplatedEmail` to https://docs.aws.amazon.com/ses/latest/APIReference/API_SendTemplatedEmail.html, so those actions are not shown; kept: `ses:SendEmail`; the pages linked for these actions are the same API's own operations of those names, so they are permissions of those operations.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `SendBounce`: `ses:SendBounce` (linked to https://docs.aws.amazon.com/ses/latest/APIReference/API_SendBounce.html) | `SendBulkTemplatedEmail`: `ses:SendBulkTemplatedEmail` (linked to https://docs.aws.amazon.com/ses/latest/APIReference/API_SendBulkTemplatedEmail.html) | `SendRawEmail`: `ses:SendRawEmail` (linked to https://docs.aws.amazon.com/ses/latest/APIReference/API_SendRawEmail.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ses/2010-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ses/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
