---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ses/service/2010-12-01/ses-2010-12-01.json
---

# Amazon Simple Email Service operations (ses) (part 1/2)

## Signature / Usage

Operations of `ses` (sdkId `SES`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CloneReceiptRuleSet`

- Creates a receipt rule set by cloning an existing one. All receipt rules and configurations are copied to the new receipt rule set and are completely independent of the source rule set.<br>For information about setting up rule sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-concepts.html#receiving-email-concepts-rules).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=CloneReceiptRuleSet`
- CLI: `aws ses clone-receipt-rule-set`
- boto3: `clone_receipt_rule_set` (client `ses`)
- IAM actions: `ses:CloneReceiptRuleSet`

Request (`CloneReceiptRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | yes |  | The name of the rule set to create. The name must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), or dashes (-).<br>- Start and end with a letter or number.<br>- Contain 64 characters or fewer. |
| `OriginalRuleSetName` | string | yes |  | The name of the rule set to clone. |

Response (`CloneReceiptRuleSetResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RuleSetDoesNotExistException`](shapes-1.md#rulesetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `CloneReceiptRuleSet`, lines 480-487 of the model file, verbatim): CloneReceiptRuleSet

```json
          {
            "title": "CloneReceiptRuleSet",
            "documentation": "The following example creates a receipt rule set by cloning an existing one:",
            "input": {
              "RuleSetName": "RuleSetToCreate",
              "OriginalRuleSetName": "RuleSetToClone"
            }
          }
```

### `CreateConfigurationSet`

- Creates a configuration set.<br>Configuration sets enable you to publish email sending events. For information about using configuration sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=CreateConfigurationSet`
- CLI: `aws ses create-configuration-set`
- boto3: `create_configuration_set` (client `ses`)
- IAM actions: `ses:CreateConfigurationSet`

Request (`CreateConfigurationSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSet` | [ConfigurationSet](shapes-1.md#configurationset) | yes |  | A data structure that contains the name of the configuration set. |

Response (`CreateConfigurationSetResponse`):

(no members)

Errors: [`ConfigurationSetAlreadyExistsException`](shapes-1.md#configurationsetalreadyexistsexception), [`InvalidConfigurationSetException`](shapes-1.md#invalidconfigurationsetexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateConfigurationSetEventDestination`

- Creates a configuration set event destination.<br>Note:<br>When you create or update an event destination, you must provide one, and only one, destination. The destination can be CloudWatch, Amazon Kinesis Firehose, or Amazon Simple Notification Service (Amazon SNS).<br>An event destination is the Amazon Web Services service to which Amazon SES publishes the email sending events associated with a configuration set. For information about using configuration sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=CreateConfigurationSetEventDestination`
- CLI: `aws ses create-configuration-set-event-destination`
- boto3: `create_configuration_set_event_destination` (client `ses`)
- IAM actions: `ses:CreateConfigurationSetEventDestination`, `iam:PassRole`

Request (`CreateConfigurationSetEventDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set that the event destination should be associated with. |
| `EventDestination` | [EventDestination](shapes-1.md#eventdestination) | yes |  | An object that describes the Amazon Web Services service that email sending event where information is published. |

Response (`CreateConfigurationSetEventDestinationResponse`):

(no members)

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`EventDestinationAlreadyExistsException`](shapes-1.md#eventdestinationalreadyexistsexception), [`InvalidCloudWatchDestinationException`](shapes-1.md#invalidcloudwatchdestinationexception), [`InvalidFirehoseDestinationException`](shapes-1.md#invalidfirehosedestinationexception), [`InvalidSNSDestinationException`](shapes-1.md#invalidsnsdestinationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateConfigurationSetTrackingOptions`

- Creates an association between a configuration set and a custom domain for open and click event tracking.<br>By default, images and links used for tracking open and click events are hosted on domains operated by Amazon SES. You can configure a subdomain of your own to handle these events. For information about using custom domains, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/configure-custom-open-click-domains.html).
- HTTP: `POST /` with `Action=CreateConfigurationSetTrackingOptions`
- CLI: `aws ses create-configuration-set-tracking-options`
- boto3: `create_configuration_set_tracking_options` (client `ses`)
- IAM actions: `ses:CreateConfigurationSetTrackingOptions`

Request (`CreateConfigurationSetTrackingOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set that the tracking options should be associated with. |
| `TrackingOptions` | [TrackingOptions](shapes-1.md#trackingoptions) | yes |  |  |

Response (`CreateConfigurationSetTrackingOptionsResponse`):

(no members)

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`InvalidTrackingOptionsException`](shapes-1.md#invalidtrackingoptionsexception), [`TrackingOptionsAlreadyExistsException`](shapes-1.md#trackingoptionsalreadyexistsexception)

### `CreateCustomVerificationEmailTemplate`

- Creates a new custom verification email template.<br>For more information about custom verification email templates, see [Using Custom Verification Email Templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=CreateCustomVerificationEmailTemplate`
- CLI: `aws ses create-custom-verification-email-template`
- boto3: `create_custom_verification_email_template` (client `ses`)
- IAM actions: `ses:CreateCustomVerificationEmailTemplate`

Request (`CreateCustomVerificationEmailTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes |  | The name of the custom verification email template. |
| `FromEmailAddress` | string | yes |  | The email address that the custom verification email is sent from. |
| `TemplateSubject` | string | yes |  | The subject line of the custom verification email. |
| `TemplateContent` | string | yes |  | The content of the custom verification email. The total size of the email must be less than 10 MB. The message body may contain HTML, with some limitations. For more information, see [Custom Verification Email Frequently Asked Questions](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide. |
| `SuccessRedirectionURL` | string | yes |  | The URL that the recipient of the verification email is sent to if his or her address is successfully verified. |
| `FailureRedirectionURL` | string | yes |  | The URL that the recipient of the verification email is sent to if his or her address is not successfully verified. |

Response: none

Errors: [`CustomVerificationEmailInvalidContentException`](shapes-1.md#customverificationemailinvalidcontentexception), [`CustomVerificationEmailTemplateAlreadyExistsException`](shapes-1.md#customverificationemailtemplatealreadyexistsexception), [`FromEmailAddressNotVerifiedException`](shapes-1.md#fromemailaddressnotverifiedexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateReceiptFilter`

- Creates a new IP address filter.<br>For information about setting up IP address filters, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-ip-filtering-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=CreateReceiptFilter`
- CLI: `aws ses create-receipt-filter`
- boto3: `create_receipt_filter` (client `ses`)
- IAM actions: `ses:CreateReceiptFilter`

Request (`CreateReceiptFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [ReceiptFilter](shapes-1.md#receiptfilter) | yes |  | A data structure that describes the IP address filter to create, which consists of a name, an IP address range, and whether to allow or block mail from it. |

Response (`CreateReceiptFilterResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `CreateReceiptFilter`, lines 1014-1026 of the model file, verbatim): CreateReceiptFilter

```json
          {
            "title": "CreateReceiptFilter",
            "documentation": "The following example creates a new IP address filter:",
            "input": {
              "Filter": {
                "Name": "MyFilter",
                "IpFilter": {
                  "Policy": "Allow",
                  "Cidr": "1.2.3.4/24"
                }
              }
            }
          }
```

### `CreateReceiptRule`

- Creates a receipt rule.<br>For information about setting up receipt rules, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=CreateReceiptRule`
- CLI: `aws ses create-receipt-rule`
- boto3: `create_receipt_rule` (client `ses`)
- IAM actions: `ses:CreateReceiptRule`, `iam:PassRole`

Request (`CreateReceiptRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | yes |  | The name of the rule set where the receipt rule is added. |
| `After` | string | no |  | The name of an existing rule after which the new rule is placed. If this parameter is null, the new rule is inserted at the beginning of the rule list. |
| `Rule` | [ReceiptRule](shapes-1.md#receiptrule) | yes |  | A data structure that contains the specified rule's name, actions, recipients, domains, enabled status, scan status, and TLS policy. |

Response (`CreateReceiptRuleResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidLambdaFunctionException`](shapes-1.md#invalidlambdafunctionexception), [`InvalidS3ConfigurationException`](shapes-1.md#invalids3configurationexception), [`InvalidSnsTopicException`](shapes-1.md#invalidsnstopicexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`RuleDoesNotExistException`](shapes-1.md#ruledoesnotexistexception), [`RuleSetDoesNotExistException`](shapes-1.md#rulesetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `CreateReceiptRule`, lines 1088-1109 of the model file, verbatim): CreateReceiptRule

```json
          {
            "title": "CreateReceiptRule",
            "documentation": "The following example creates a new receipt rule:",
            "input": {
              "RuleSetName": "MyRuleSet",
              "After": "",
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

### `CreateReceiptRuleSet`

- Creates an empty receipt rule set.<br>For information about setting up receipt rule sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-concepts.html#receiving-email-concepts-rules).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=CreateReceiptRuleSet`
- CLI: `aws ses create-receipt-rule-set`
- boto3: `create_receipt_rule_set` (client `ses`)
- IAM actions: `ses:CreateReceiptRuleSet`

Request (`CreateReceiptRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | yes |  | The name of the rule set to create. The name must meet the following requirements:<br>- Contain only ASCII letters (a-z, A-Z), numbers (0-9), underscores (\_), or dashes (-).<br>- Start and end with a letter or number.<br>- Contain 64 characters or fewer. |

Response (`CreateReceiptRuleSetResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `CreateReceiptRuleSet`, lines 1169-1175 of the model file, verbatim): CreateReceiptRuleSet

```json
          {
            "title": "CreateReceiptRuleSet",
            "documentation": "The following example creates an empty receipt rule set:",
            "input": {
              "RuleSetName": "MyRuleSet"
            }
          }
```

### `CreateTemplate`

- Creates an email template. Email templates enable you to send personalized email to one or more destinations in a single operation. For more information, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/send-personalized-email-api.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=CreateTemplate`
- CLI: `aws ses create-template`
- boto3: `create_template` (client `ses`)
- IAM actions: `ses:CreateTemplate`

Request (`CreateTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Template` | [Template](shapes-1.md#template) | yes |  | The content of the email, composed of a subject line and either an HTML part or a text-only part. |

Response (`CreateTemplateResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`InvalidTemplateException`](shapes-1.md#invalidtemplateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteConfigurationSet`

- Deletes a configuration set. Configuration sets enable you to publish email sending events. For information about using configuration sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DeleteConfigurationSet`
- CLI: `aws ses delete-configuration-set`
- boto3: `delete_configuration_set` (client `ses`)
- IAM actions: `ses:DeleteConfigurationSet`

Request (`DeleteConfigurationSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set to delete. |

Response (`DeleteConfigurationSetResponse`):

(no members)

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception)

### `DeleteConfigurationSetEventDestination`

- Deletes a configuration set event destination. Configuration set event destinations are associated with configuration sets, which enable you to publish email sending events. For information about using configuration sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DeleteConfigurationSetEventDestination`
- CLI: `aws ses delete-configuration-set-event-destination`
- boto3: `delete_configuration_set_event_destination` (client `ses`)
- IAM actions: `ses:DeleteConfigurationSetEventDestination`

Request (`DeleteConfigurationSetEventDestinationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set from which to delete the event destination. |
| `EventDestinationName` | string | yes |  | The name of the event destination to delete. |

Response (`DeleteConfigurationSetEventDestinationResponse`):

(no members)

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`EventDestinationDoesNotExistException`](shapes-1.md#eventdestinationdoesnotexistexception)

### `DeleteConfigurationSetTrackingOptions`

- Deletes an association between a configuration set and a custom domain for open and click event tracking.<br>By default, images and links used for tracking open and click events are hosted on domains operated by Amazon SES. You can configure a subdomain of your own to handle these events. For information about using custom domains, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/configure-custom-open-click-domains.html).<br>Note:<br>Deleting this kind of association results in emails sent using the specified configuration set to capture open and click events using the standard, Amazon SES-operated domains.
- HTTP: `POST /` with `Action=DeleteConfigurationSetTrackingOptions`
- CLI: `aws ses delete-configuration-set-tracking-options`
- boto3: `delete_configuration_set_tracking_options` (client `ses`)
- IAM actions: `ses:DeleteConfigurationSetTrackingOptions`

Request (`DeleteConfigurationSetTrackingOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set. |

Response (`DeleteConfigurationSetTrackingOptionsResponse`):

(no members)

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`TrackingOptionsDoesNotExistException`](shapes-1.md#trackingoptionsdoesnotexistexception)

### `DeleteCustomVerificationEmailTemplate`

- Deletes an existing custom verification email template.<br>For more information about custom verification email templates, see [Using Custom Verification Email Templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DeleteCustomVerificationEmailTemplate`
- CLI: `aws ses delete-custom-verification-email-template`
- boto3: `delete_custom_verification_email_template` (client `ses`)
- IAM actions: `ses:DeleteCustomVerificationEmailTemplate`

Request (`DeleteCustomVerificationEmailTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes |  | The name of the custom verification email template to delete. |

Response: none

### `DeleteIdentity`

- Deletes the specified identity (an email address or a domain) from the list of verified identities.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DeleteIdentity`
- CLI: `aws ses delete-identity`
- boto3: `delete_identity` (client `ses`)
- IAM actions: `ses:DeleteIdentity`

Request (`DeleteIdentityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes |  | The identity to be removed from the list of identities for the Amazon Web Services account. |

Response (`DeleteIdentityResponse`):

(no members)

Example from the model (`smithy.api#examples` of `DeleteIdentity`, lines 1566-1572 of the model file, verbatim): DeleteIdentity

```json
          {
            "title": "DeleteIdentity",
            "documentation": "The following example deletes an identity from the list of identities that have been submitted for verification with Amazon SES:",
            "input": {
              "Identity": "user@example.com"
            }
          }
```

### `DeleteIdentityPolicy`

- Deletes the specified sending authorization policy for the given identity (an email address or a domain). This operation returns successfully even if a policy with the specified name does not exist.<br>Note:<br>This operation is for the identity owner only. If you have not verified the identity, it returns an error.<br>Sending authorization is a feature that enables an identity owner to authorize other senders to use its identities. For information about using sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DeleteIdentityPolicy`
- CLI: `aws ses delete-identity-policy`
- boto3: `delete_identity_policy` (client `ses`)
- IAM actions: `ses:DeleteIdentityPolicy`

Request (`DeleteIdentityPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes |  | The identity that is associated with the policy to delete. You can specify the identity by using its name or by using its Amazon Resource Name (ARN). Examples: `user@example.com`, `example.com`, `arn:aws:ses:us-east-1:123456789012:identity/example.com`.<br>To successfully call this operation, you must own the identity. |
| `PolicyName` | string | yes | length 1..64 | The name of the policy to be deleted. |

Response (`DeleteIdentityPolicyResponse`):

(no members)

Example from the model (`smithy.api#examples` of `DeleteIdentityPolicy`, lines 1587-1594 of the model file, verbatim): DeleteIdentityPolicy

```json
          {
            "title": "DeleteIdentityPolicy",
            "documentation": "The following example deletes a sending authorization policy for an identity:",
            "input": {
              "Identity": "user@example.com",
              "PolicyName": "MyPolicy"
            }
          }
```

### `DeleteReceiptFilter`

- Deletes the specified IP address filter.<br>For information about managing IP address filters, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-ip-filtering-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DeleteReceiptFilter`
- CLI: `aws ses delete-receipt-filter`
- boto3: `delete_receipt_filter` (client `ses`)
- IAM actions: `ses:DeleteReceiptFilter`

Request (`DeleteReceiptFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterName` | string | yes |  | The name of the IP address filter to delete. |

Response (`DeleteReceiptFilterResponse`):

(no members)

Example from the model (`smithy.api#examples` of `DeleteReceiptFilter`, lines 1664-1670 of the model file, verbatim): DeleteReceiptFilter

```json
          {
            "title": "DeleteReceiptFilter",
            "documentation": "The following example deletes an IP address filter:",
            "input": {
              "FilterName": "MyFilter"
            }
          }
```

### `DeleteReceiptRule`

- Deletes the specified receipt rule.<br>For information about managing receipt rules, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DeleteReceiptRule`
- CLI: `aws ses delete-receipt-rule`
- boto3: `delete_receipt_rule` (client `ses`)
- IAM actions: `ses:DeleteReceiptRule`

Request (`DeleteReceiptRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | yes |  | The name of the receipt rule set that contains the receipt rule to delete. |
| `RuleName` | string | yes |  | The name of the receipt rule to delete. |

Response (`DeleteReceiptRuleResponse`):

(no members)

Errors: [`RuleSetDoesNotExistException`](shapes-1.md#rulesetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `DeleteReceiptRule`, lines 1714-1721 of the model file, verbatim): DeleteReceiptRule

```json
          {
            "title": "DeleteReceiptRule",
            "documentation": "The following example deletes a receipt rule:",
            "input": {
              "RuleSetName": "MyRuleSet",
              "RuleName": "MyRule"
            }
          }
```

### `DeleteReceiptRuleSet`

- Deletes the specified receipt rule set and all of the receipt rules it contains.<br>Note:<br>The currently active rule set cannot be deleted.<br>For information about managing receipt rule sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DeleteReceiptRuleSet`
- CLI: `aws ses delete-receipt-rule-set`
- boto3: `delete_receipt_rule_set` (client `ses`)
- IAM actions: `ses:DeleteReceiptRuleSet`

Request (`DeleteReceiptRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | yes |  | The name of the receipt rule set to delete. |

Response (`DeleteReceiptRuleSetResponse`):

(no members)

Errors: [`CannotDeleteException`](shapes-1.md#cannotdeleteexception)

Example from the model (`smithy.api#examples` of `DeleteReceiptRuleSet`, lines 1772-1778 of the model file, verbatim): DeleteReceiptRuleSet

```json
          {
            "title": "DeleteReceiptRuleSet",
            "documentation": "The following example deletes a receipt rule set:",
            "input": {
              "RuleSetName": "MyRuleSet"
            }
          }
```

### `DeleteTemplate`

- Deletes an email template.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DeleteTemplate`
- CLI: `aws ses delete-template`
- boto3: `delete_template` (client `ses`)
- IAM actions: `ses:DeleteTemplate`

Request (`DeleteTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes |  | The name of the template to be deleted. |

Response (`DeleteTemplateResponse`):

(no members)

### `DeleteVerifiedEmailAddress`

- Deprecated. Use the `DeleteIdentity` operation to delete email addresses and domains.
- HTTP: `POST /` with `Action=DeleteVerifiedEmailAddress`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_verified_email_address` (client `ses`)
- IAM actions: `ses:DeleteVerifiedEmailAddress`

Request (`DeleteVerifiedEmailAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailAddress` | string | yes |  | An email address to be removed from the list of verified addresses. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteVerifiedEmailAddress`, lines 1852-1858 of the model file, verbatim): DeleteVerifiedEmailAddress

```json
          {
            "title": "DeleteVerifiedEmailAddress",
            "documentation": "The following example deletes an email address from the list of identities that have been submitted for verification with Amazon SES:",
            "input": {
              "EmailAddress": "user@example.com"
            }
          }
```

### `DescribeActiveReceiptRuleSet`

- Returns the metadata and receipt rules for the receipt rule set that is currently active.<br>For information about setting up receipt rule sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-concepts.html#receiving-email-concepts-rules).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DescribeActiveReceiptRuleSet`
- CLI: `aws ses describe-active-receipt-rule-set`
- boto3: `describe_active_receipt_rule_set` (client `ses`)
- IAM actions: `ses:DescribeActiveReceiptRuleSet`

Request (`DescribeActiveReceiptRuleSetRequest`):

(no members)

Response (`DescribeActiveReceiptRuleSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Metadata` | [ReceiptRuleSetMetadata](shapes-1.md#receiptrulesetmetadata) |  | The metadata for the currently active receipt rule set. The metadata consists of the rule set name and a timestamp of when the rule set was created. |
| `Rules` | list<[ReceiptRule](shapes-1.md#receiptrule)> |  | The receipt rules that belong to the active rule set. |

Example from the model (`smithy.api#examples` of `DescribeActiveReceiptRuleSet`, lines 1903-1928 of the model file, verbatim): DescribeActiveReceiptRuleSet

```json
          {
            "title": "DescribeActiveReceiptRuleSet",
            "documentation": "The following example returns the metadata and receipt rules for the receipt rule set that is currently active:",
            "output": {
              "Metadata": {
                "CreatedTimestamp": "2016-07-15T16:25:59.607Z",
                "Name": "default-rule-set"
              },
              "Rules": [
                {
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
              ]
            }
          }
```

### `DescribeConfigurationSet`

- Returns the details of the specified configuration set. For information about using configuration sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DescribeConfigurationSet`
- CLI: `aws ses describe-configuration-set`
- boto3: `describe_configuration_set` (client `ses`)
- IAM actions: `ses:DescribeConfigurationSet`

Request (`DescribeConfigurationSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set to describe. |
| `ConfigurationSetAttributeNames` | list<[ConfigurationSetAttribute](shapes-1.md#configurationsetattribute)> | no |  | A list of configuration set attributes to return. |

Response (`DescribeConfigurationSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationSet` | [ConfigurationSet](shapes-1.md#configurationset) |  | The configuration set object associated with the specified configuration set. |
| `EventDestinations` | list<[EventDestination](shapes-1.md#eventdestination)> |  | A list of event destinations associated with the configuration set. |
| `TrackingOptions` | [TrackingOptions](shapes-1.md#trackingoptions) |  | The name of the custom open and click tracking domain associated with the configuration set. |
| `DeliveryOptions` | [DeliveryOptions](shapes-1.md#deliveryoptions) |  |  |
| `ReputationOptions` | [ReputationOptions](shapes-1.md#reputationoptions) |  | An object that represents the reputation settings for the configuration set. |

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception)

### `DescribeReceiptRule`

- Returns the details of the specified receipt rule.<br>For information about setting up receipt rules, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DescribeReceiptRule`
- CLI: `aws ses describe-receipt-rule`
- boto3: `describe_receipt_rule` (client `ses`)
- IAM actions: `ses:DescribeReceiptRule`

Request (`DescribeReceiptRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | yes |  | The name of the receipt rule set that the receipt rule belongs to. |
| `RuleName` | string | yes |  | The name of the receipt rule. |

Response (`DescribeReceiptRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rule` | [ReceiptRule](shapes-1.md#receiptrule) |  | A data structure that contains the specified receipt rule's name, actions, recipients, domains, enabled status, scan status, and Transport Layer Security (TLS) policy. |

Errors: [`RuleDoesNotExistException`](shapes-1.md#ruledoesnotexistexception), [`RuleSetDoesNotExistException`](shapes-1.md#rulesetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `DescribeReceiptRule`, lines 2055-2078 of the model file, verbatim): DescribeReceiptRule

```json
          {
            "title": "DescribeReceiptRule",
            "documentation": "The following example returns the details of a receipt rule:",
            "input": {
              "RuleSetName": "MyRuleSet",
              "RuleName": "MyRule"
            },
            "output": {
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

### `DescribeReceiptRuleSet`

- Returns the details of the specified receipt rule set.<br>For information about managing receipt rule sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=DescribeReceiptRuleSet`
- CLI: `aws ses describe-receipt-rule-set`
- boto3: `describe_receipt_rule_set` (client `ses`)
- IAM actions: `ses:DescribeReceiptRuleSet`

Request (`DescribeReceiptRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetName` | string | yes |  | The name of the receipt rule set to describe. |

Response (`DescribeReceiptRuleSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Metadata` | [ReceiptRuleSetMetadata](shapes-1.md#receiptrulesetmetadata) |  | The metadata for the receipt rule set, which consists of the rule set name and the timestamp of when the rule set was created. |
| `Rules` | list<[ReceiptRule](shapes-1.md#receiptrule)> |  | A list of the receipt rules that belong to the specified receipt rule set. |

Errors: [`RuleSetDoesNotExistException`](shapes-1.md#rulesetdoesnotexistexception)

Example from the model (`smithy.api#examples` of `DescribeReceiptRuleSet`, lines 2136-2164 of the model file, verbatim): DescribeReceiptRuleSet

```json
          {
            "title": "DescribeReceiptRuleSet",
            "documentation": "The following example returns the metadata and receipt rules of a receipt rule set:",
            "input": {
              "RuleSetName": "MyRuleSet"
            },
            "output": {
              "Metadata": {
                "CreatedTimestamp": "2016-07-15T16:25:59.607Z",
                "Name": "MyRuleSet"
              },
              "Rules": [
                {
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
              ]
            }
          }
```

### `GetAccountSendingEnabled`

- Returns the email sending status of the Amazon SES account for the current Region.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=GetAccountSendingEnabled`
- CLI: `aws ses get-account-sending-enabled`
- boto3: `get_account_sending_enabled` (client `ses`)
- IAM actions: `ses:GetAccountSendingEnabled`

Request: none

Response (`GetAccountSendingEnabledResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Enabled` | boolean | model default `false` | Describes whether email sending is enabled or disabled for your Amazon SES account in the current Amazon Web Services Region. |

Example from the model (`smithy.api#examples` of `GetAccountSendingEnabled`, lines 2572-2578 of the model file, verbatim): GetAccountSendingEnabled

```json
          {
            "title": "GetAccountSendingEnabled",
            "documentation": "The following example returns if sending status for an account is enabled. (true / false):",
            "output": {
              "Enabled": true
            }
          }
```

### `GetCustomVerificationEmailTemplate`

- Returns the custom email verification template for the template name you specify.<br>For more information about custom verification email templates, see [Using Custom Verification Email Templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=GetCustomVerificationEmailTemplate`
- CLI: `aws ses get-custom-verification-email-template`
- boto3: `get_custom_verification_email_template` (client `ses`)
- IAM actions: `ses:GetCustomVerificationEmailTemplate`

Request (`GetCustomVerificationEmailTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes |  | The name of the custom verification email template to retrieve. |

Response (`GetCustomVerificationEmailTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TemplateName` | string |  | The name of the custom verification email template. |
| `FromEmailAddress` | string |  | The email address that the custom verification email is sent from. |
| `TemplateSubject` | string |  | The subject line of the custom verification email. |
| `TemplateContent` | string |  | The content of the custom verification email. |
| `SuccessRedirectionURL` | string |  | The URL that the recipient of the verification email is sent to if his or her address is successfully verified. |
| `FailureRedirectionURL` | string |  | The URL that the recipient of the verification email is sent to if his or her address is not successfully verified. |

Errors: [`CustomVerificationEmailTemplateDoesNotExistException`](shapes-1.md#customverificationemailtemplatedoesnotexistexception)

### `GetIdentityDkimAttributes`

- Returns the current status of Easy DKIM signing for an entity. For domain name identities, this operation also returns the DKIM tokens that are required for Easy DKIM signing, and whether Amazon SES has successfully verified that these tokens have been published.<br>This operation takes a list of identities as input and returns the following information for each:<br>- Whether Easy DKIM signing is enabled or disabled.<br>- A set of DKIM tokens that represent the identity. If the identity is an email address, the tokens represent the domain of that address.<br>- Whether Amazon SES has successfully verified the DKIM tokens published in the domain's DNS. This information is only returned for domain name identities, not for email addresses.<br>This operation is throttled at one request per second and can only get DKIM attributes for up to 100 identities at a time.<br>For more information about creating DNS records using DKIM tokens, go to the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-easy-managing.html).
- HTTP: `POST /` with `Action=GetIdentityDkimAttributes`
- CLI: `aws ses get-identity-dkim-attributes`
- boto3: `get_identity_dkim_attributes` (client `ses`)
- IAM actions: `ses:GetIdentityDkimAttributes`

Request (`GetIdentityDkimAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identities` | list<string> | yes |  | A list of one or more verified identities - email addresses, domains, or both. |

Response (`GetIdentityDkimAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DkimAttributes` | map<string, [IdentityDkimAttributes](shapes-1.md#identitydkimattributes)> |  | The DKIM attributes for an email address or a domain. |

Example from the model (`smithy.api#examples` of `GetIdentityDkimAttributes`, lines 2687-2713 of the model file, verbatim): GetIdentityDkimAttributes

```json
          {
            "title": "GetIdentityDkimAttributes",
            "documentation": "The following example retrieves the Amazon SES Easy DKIM attributes for a list of identities:",
            "input": {
              "Identities": [
                "example.com",
                "user@example.com"
              ]
            },
            "output": {
              "DkimAttributes": {
                "example.com": {
                  "DkimTokens": [
                    "EXAMPLEjcs5xoyqytjsotsijas7236gr",
                    "EXAMPLEjr76cvoc6mysspnioorxsn6ep",
                    "EXAMPLEkbmkqkhlm2lyz77ppkulerm4k"
                  ],
                  "DkimEnabled": true,
                  "DkimVerificationStatus": "Success"
                },
                "user@example.com": {
                  "DkimEnabled": false,
                  "DkimVerificationStatus": "NotStarted"
                }
              }
            }
          }
```

### `GetIdentityMailFromDomainAttributes`

- Returns the custom MAIL FROM attributes for a list of identities (email addresses : domains).<br>This operation is throttled at one request per second and can only get custom MAIL FROM attributes for up to 100 identities at a time.
- HTTP: `POST /` with `Action=GetIdentityMailFromDomainAttributes`
- CLI: `aws ses get-identity-mail-from-domain-attributes`
- boto3: `get_identity_mail_from_domain_attributes` (client `ses`)
- IAM actions: `ses:GetIdentityMailFromDomainAttributes`

Request (`GetIdentityMailFromDomainAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identities` | list<string> | yes |  | A list of one or more identities. |

Response (`GetIdentityMailFromDomainAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MailFromDomainAttributes` | map<string, [IdentityMailFromDomainAttributes](shapes-1.md#identitymailfromdomainattributes)> |  | A map of identities to custom MAIL FROM attributes. |

Example from the model (`smithy.api#examples` of `GetIdentityMailFromDomainAttributes`, lines 2760-2777 of the model file, verbatim): GetIdentityMailFromDomainAttributes

```json
          {
            "title": "GetIdentityMailFromDomainAttributes",
            "documentation": "The following example returns the custom MAIL FROM attributes for an identity:",
            "input": {
              "Identities": [
                "example.com"
              ]
            },
            "output": {
              "MailFromDomainAttributes": {
                "example.com": {
                  "MailFromDomain": "bounces.example.com",
                  "BehaviorOnMXFailure": "UseDefaultValue",
                  "MailFromDomainStatus": "Success"
                }
              }
            }
          }
```

### `GetIdentityNotificationAttributes`

- Given a list of verified identities (email addresses and/or domains), returns a structure describing identity notification attributes.<br>This operation is throttled at one request per second and can only get notification attributes for up to 100 identities at a time.<br>For more information about using notifications with Amazon SES, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity-using-notifications.html).
- HTTP: `POST /` with `Action=GetIdentityNotificationAttributes`
- CLI: `aws ses get-identity-notification-attributes`
- boto3: `get_identity_notification_attributes` (client `ses`)
- IAM actions: `ses:GetIdentityNotificationAttributes`

Request (`GetIdentityNotificationAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identities` | list<string> | yes |  | A list of one or more identities. You can specify an identity by using its name or by using its Amazon Resource Name (ARN). Examples: `user@example.com`, `example.com`, `arn:aws:ses:us-east-1:123456789012:identity/example.com`. |

Response (`GetIdentityNotificationAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NotificationAttributes` | map<string, [IdentityNotificationAttributes](shapes-1.md#identitynotificationattributes)> |  | A map of Identity to IdentityNotificationAttributes. |

Example from the model (`smithy.api#examples` of `GetIdentityNotificationAttributes`, lines 2824-2845 of the model file, verbatim): GetIdentityNotificationAttributes

```json
          {
            "title": "GetIdentityNotificationAttributes",
            "documentation": "The following example returns the notification attributes for an identity:",
            "input": {
              "Identities": [
                "example.com"
              ]
            },
            "output": {
              "NotificationAttributes": {
                "example.com": {
                  "ForwardingEnabled": true,
                  "HeadersInDeliveryNotificationsEnabled": false,
                  "HeadersInComplaintNotificationsEnabled": false,
                  "BounceTopic": "arn:aws:sns:us-east-1:EXAMPLE65304:ExampleTopic",
                  "ComplaintTopic": "arn:aws:sns:us-east-1:EXAMPLE65304:ExampleTopic",
                  "DeliveryTopic": "arn:aws:sns:us-east-1:EXAMPLE65304:ExampleTopic",
                  "HeadersInBounceNotificationsEnabled": false
                }
              }
            }
          }
```

### `GetIdentityPolicies`

- Returns the requested sending authorization policies for the given identity (an email address or a domain). The policies are returned as a map of policy names to policy contents. You can retrieve a maximum of 20 policies at a time.<br>Note:<br>This operation is for the identity owner only. If you have not verified the identity, it returns an error.<br>Sending authorization is a feature that enables an identity owner to authorize other senders to use its identities. For information about using sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=GetIdentityPolicies`
- CLI: `aws ses get-identity-policies`
- boto3: `get_identity_policies` (client `ses`)
- IAM actions: `ses:GetIdentityPolicies`

Request (`GetIdentityPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes |  | The identity for which the policies are retrieved. You can specify an identity by using its name or by using its Amazon Resource Name (ARN). Examples: `user@example.com`, `example.com`, `arn:aws:ses:us-east-1:123456789012:identity/example.com`.<br>To successfully call this operation, you must own the identity. |
| `PolicyNames` | list<string> | yes |  | A list of the names of policies to be retrieved. You can retrieve a maximum of 20 policies at a time. If you do not know the names of the policies that are attached to the identity, you can use `ListIdentityPolicies`. |

Response (`GetIdentityPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policies` | map<string, string> |  | A map of policy names to policies. |

Example from the model (`smithy.api#examples` of `GetIdentityPolicies`, lines 2892-2906 of the model file, verbatim): GetIdentityPolicies

```json
          {
            "title": "GetIdentityPolicies",
            "documentation": "The following example returns a sending authorization policy for an identity:",
            "input": {
              "Identity": "example.com",
              "PolicyNames": [
                "MyPolicy"
              ]
            },
            "output": {
              "Policies": {
                "MyPolicy": "{\"Version\":\"2008-10-17\",\"Statement\":[{\"Sid\":\"stmt1469123904194\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:root\"},\"Action\":[\"ses:SendEmail\",\"ses:SendRawEmail\"],\"Resource\":\"arn:aws:ses:us-east-1:EXAMPLE65304:identity/example.com\"}]}"
              }
            }
          }
```

### `GetIdentityVerificationAttributes`

- Given a list of identities (email addresses and/or domains), returns the verification status and (for domain identities) the verification token for each identity.<br>The verification status of an email address is "Pending" until the email address owner clicks the link within the verification email that Amazon SES sent to that address. If the email address owner clicks the link within 24 hours, the verification status of the email address changes to "Success". If the link is not clicked within 24 hours, the verification status changes to "Failed." In that case, to verify the email address, you must restart the verification process from the beginning.<br>For domain identities, the domain's verification status is "Pending" as Amazon SES searches for the required TXT record in the DNS settings of the domain. When Amazon SES detects the record, the domain's verification status changes to "Success". If Amazon SES is unable to detect the record within 72 hours, the domain's verification status changes to "Failed." In that case, to verify the domain, you must restart the verification process from the beginning.<br>This operation is throttled at one request per second and can only get verification attributes for up to 100 identities at a time.
- HTTP: `POST /` with `Action=GetIdentityVerificationAttributes`
- CLI: `aws ses get-identity-verification-attributes`
- boto3: `get_identity_verification_attributes` (client `ses`)
- IAM actions: `ses:GetIdentityVerificationAttributes`

Request (`GetIdentityVerificationAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identities` | list<string> | yes |  | A list of identities. |

Response (`GetIdentityVerificationAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerificationAttributes` | map<string, [IdentityVerificationAttributes](shapes-1.md#identityverificationattributes)> |  | A map of Identities to IdentityVerificationAttributes objects. |

Example from the model (`smithy.api#examples` of `GetIdentityVerificationAttributes`, lines 2960-2976 of the model file, verbatim): GetIdentityVerificationAttributes

```json
          {
            "title": "GetIdentityVerificationAttributes",
            "documentation": "The following example returns the verification status and the verification token for a domain identity:",
            "input": {
              "Identities": [
                "example.com"
              ]
            },
            "output": {
              "VerificationAttributes": {
                "example.com": {
                  "VerificationToken": "EXAMPLE3VYb9EDI2nTOQRi/Tf6MI/6bD6THIGiP1MVY=",
                  "VerificationStatus": "Success"
                }
              }
            }
          }
```

### `GetSendQuota`

- Provides the sending limits for the Amazon SES account.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=GetSendQuota`
- CLI: `aws ses get-send-quota`
- boto3: `get_send_quota` (client `ses`)
- IAM actions: `ses:GetSendQuota`

Request: none

Response (`GetSendQuotaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Max24HourSend` | double | model default `0` | The maximum number of emails the user is allowed to send in a 24-hour interval. A value of -1 signifies an unlimited quota. |
| `MaxSendRate` | double | model default `0` | The maximum number of emails that Amazon SES can accept from the user's account per second.<br>Note:<br>The rate at which Amazon SES accepts the user's messages might be less than the maximum send rate. |
| `SentLast24Hours` | double | model default `0` | The number of emails sent during the previous 24 hours. |

Example from the model (`smithy.api#examples` of `GetSendQuota`, lines 3040-3048 of the model file, verbatim): GetSendQuota

```json
          {
            "title": "GetSendQuota",
            "documentation": "The following example returns the Amazon SES sending limits for an AWS account:",
            "output": {
              "Max24HourSend": 200,
              "MaxSendRate": 1,
              "SentLast24Hours": 1
            }
          }
```

### `GetSendStatistics`

- Provides sending statistics for the current Amazon Web Services Region. The result is a list of data points, representing the last two weeks of sending activity. Each data point in the list contains statistics for a 15-minute period of time.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=GetSendStatistics`
- CLI: `aws ses get-send-statistics`
- boto3: `get_send_statistics` (client `ses`)
- IAM actions: `ses:GetSendStatistics`

Request: none

Response (`GetSendStatisticsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SendDataPoints` | list<[SendDataPoint](shapes-1.md#senddatapoint)> |  | A list of data points, each of which represents 15 minutes of activity. |

Example from the model (`smithy.api#examples` of `GetSendStatistics`, lines 3093-3121 of the model file, verbatim): GetSendStatistics

```json
          {
            "title": "GetSendStatistics",
            "documentation": "The following example returns Amazon SES sending statistics:",
            "output": {
              "SendDataPoints": [
                {
                  "Complaints": 0,
                  "Timestamp": "2016-07-13T22:43:00Z",
                  "DeliveryAttempts": 5,
                  "Bounces": 0,
                  "Rejects": 0
                },
                {
                  "Complaints": 0,
                  "Timestamp": "2016-07-13T23:13:00Z",
                  "DeliveryAttempts": 3,
                  "Bounces": 0,
                  "Rejects": 0
                },
                {
                  "Complaints": 0,
                  "Timestamp": "2016-07-13T21:13:00Z",
                  "DeliveryAttempts": 1,
                  "Bounces": 0,
                  "Rejects": 0
                }
              ]
            }
          }
```

### `GetTemplate`

- Displays the template object (which includes the Subject line, HTML part and text part) for the template you specify.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=GetTemplate`
- CLI: `aws ses get-template`
- boto3: `get_template` (client `ses`)
- IAM actions: `ses:GetTemplate`

Request (`GetTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes |  | The name of the template to retrieve. |

Response (`GetTemplateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Template` | [Template](shapes-1.md#template) |  |  |

Errors: [`TemplateDoesNotExistException`](shapes-1.md#templatedoesnotexistexception)

### `ListConfigurationSets`

- Provides a list of the configuration sets associated with your Amazon SES account in the current Amazon Web Services Region. For information about using configuration sets, see [Monitoring Your Amazon SES Sending Activity](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second. This operation returns up to 1,000 configuration sets each time it is run. If your Amazon SES account has more than 1,000 configuration sets, this operation also returns `NextToken`. You can then execute the `ListConfigurationSets` operation again, passing the `NextToken` parameter and the value of the NextToken element to retrieve additional results.
- HTTP: `POST /` with `Action=ListConfigurationSets`
- CLI: `aws ses list-configuration-sets`
- boto3: `list_configuration_sets` (client `ses`)
- IAM actions: `ses:ListConfigurationSets`

Request (`ListConfigurationSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A token returned from a previous call to `ListConfigurationSets` to indicate the position of the configuration set in the configuration set list. |
| `MaxItems` | integer | no |  | The number of configuration sets to return. |

Response (`ListConfigurationSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationSets` | list<[ConfigurationSet](shapes-1.md#configurationset)> |  | A list of configuration sets. |
| `NextToken` | string |  | A token indicating that there are additional configuration sets available to be listed. Pass this token to successive calls of `ListConfigurationSets`. |

### `ListCustomVerificationEmailTemplates`

- Lists the existing custom verification email templates for your account in the current Amazon Web Services Region.<br>For more information about custom verification email templates, see [Using Custom Verification Email Templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=ListCustomVerificationEmailTemplates`
- CLI: `aws ses list-custom-verification-email-templates`
- boto3: `list_custom_verification_email_templates` (client `ses`)
- IAM actions: `ses:ListCustomVerificationEmailTemplates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListCustomVerificationEmailTemplatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | An array the contains the name and creation time stamp for each template in your Amazon SES account. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of custom verification email templates to return. This value must be at least 1 and less than or equal to 50. If you do not specify a value, or if you specify a value less than 1 or greater than 50, the operation returns up to 50 results. |

Response (`ListCustomVerificationEmailTemplatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomVerificationEmailTemplates` | list<[CustomVerificationEmailTemplate](shapes-1.md#customverificationemailtemplate)> |  | A list of the custom verification email templates that exist in your account. |
| `NextToken` | string |  | A token indicating that there are additional custom verification email templates available to be listed. Pass this token to a subsequent call to `ListTemplates` to retrieve the next 50 custom verification email templates. |

### `ListIdentities`

- Returns a list containing all of the identities (email addresses and domains) for your Amazon Web Services account in the current Amazon Web Services Region, regardless of verification status.<br>You can execute this operation no more than once per second.<br>Note:<br>It's recommended that for successive pagination calls of this API, you continue to the use the same parameter/value pairs as used in the original call, e.g., if you used `IdentityType=Domain` in the the original call and received a `NextToken` in the response, you should continue providing the `IdentityType=Domain` parameter for further `NextToken` calls; however, if you didn't provide the `IdentityType` parameter in the original call, then continue to not provide it for successive pagination calls. Using this protocol will ensure consistent results.
- HTTP: `POST /` with `Action=ListIdentities`
- CLI: `aws ses list-identities`
- boto3: `list_identities` (client `ses`)
- IAM actions: `ses:ListIdentities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Identities`, pageSize `MaxItems`

Request (`ListIdentitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | no |  | The type of the identities to list. Possible values are "EmailAddress" and "Domain". If this parameter is omitted, then all identities are listed. |
| `NextToken` | string | no |  | The token to use for pagination. |
| `MaxItems` | integer | no |  | The maximum number of identities per page. Possible values are 1-1000 inclusive. |

Response (`ListIdentitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Identities` | list<string> |  | A list of identities. |
| `NextToken` | string |  | The token used for pagination. |

Example from the model (`smithy.api#examples` of `ListIdentities`, lines 3842-3856 of the model file, verbatim): ListIdentities

```json
          {
            "title": "ListIdentities",
            "documentation": "The following example lists the email address identities that have been submitted for verification with Amazon SES:",
            "input": {
              "IdentityType": "EmailAddress",
              "NextToken": "",
              "MaxItems": 123
            },
            "output": {
              "Identities": [
                "user@example.com"
              ],
              "NextToken": ""
            }
          }
```

### `ListIdentityPolicies`

- Returns a list of sending authorization policies that are attached to the given identity (an email address or a domain). This operation returns only a list. To get the actual policy content, use `GetIdentityPolicies`.<br>Note:<br>This operation is for the identity owner only. If you have not verified the identity, it returns an error.<br>Sending authorization is a feature that enables an identity owner to authorize other senders to use its identities. For information about using sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=ListIdentityPolicies`
- CLI: `aws ses list-identity-policies`
- boto3: `list_identity_policies` (client `ses`)
- IAM actions: `ses:ListIdentityPolicies`

Request (`ListIdentityPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes |  | The identity that is associated with the policy for which the policies are listed. You can specify an identity by using its name or by using its Amazon Resource Name (ARN). Examples: `user@example.com`, `example.com`, `arn:aws:ses:us-east-1:123456789012:identity/example.com`.<br>To successfully call this operation, you must own the identity. |

Response (`ListIdentityPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyNames` | list<string> |  | A list of names of policies that apply to the specified identity. |

Example from the model (`smithy.api#examples` of `ListIdentityPolicies`, lines 3939-3950 of the model file, verbatim): ListIdentityPolicies

```json
          {
            "title": "ListIdentityPolicies",
            "documentation": "The following example returns a list of sending authorization policies that are attached to an identity:",
            "input": {
              "Identity": "example.com"
            },
            "output": {
              "PolicyNames": [
                "MyPolicy"
              ]
            }
          }
```

### `ListReceiptFilters`

- Lists the IP address filters associated with your Amazon Web Services account in the current Amazon Web Services Region.<br>For information about managing IP address filters, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-ip-filtering-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=ListReceiptFilters`
- CLI: `aws ses list-receipt-filters`
- boto3: `list_receipt_filters` (client `ses`)
- IAM actions: `ses:ListReceiptFilters`

Request (`ListReceiptFiltersRequest`):

(no members)

Response (`ListReceiptFiltersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Filters` | list<[ReceiptFilter](shapes-1.md#receiptfilter)> |  | A list of IP address filter data structures, which each consist of a name, an IP address range, and whether to allow or block mail from it. |

Example from the model (`smithy.api#examples` of `ListReceiptFilters`, lines 3997-4011 of the model file, verbatim): ListReceiptFilters

```json
          {
            "title": "ListReceiptFilters",
            "documentation": "The following example lists the IP address filters that are associated with an AWS account:",
            "output": {
              "Filters": [
                {
                  "IpFilter": {
                    "Policy": "Block",
                    "Cidr": "1.2.3.4/24"
                  },
                  "Name": "MyFilter"
                }
              ]
            }
          }
```

### `ListReceiptRuleSets`

- Lists the receipt rule sets that exist under your Amazon Web Services account in the current Amazon Web Services Region. If there are additional receipt rule sets to be retrieved, you receive a `NextToken` that you can provide to the next call to `ListReceiptRuleSets` to retrieve the additional entries.<br>For information about managing receipt rule sets, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-receipt-rules-console-walkthrough.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=ListReceiptRuleSets`
- CLI: `aws ses list-receipt-rule-sets`
- boto3: `list_receipt_rule_sets` (client `ses`)
- IAM actions: `ses:ListReceiptRuleSets`

Request (`ListReceiptRuleSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A token returned from a previous call to `ListReceiptRuleSets` to indicate the position in the receipt rule set list. |

Response (`ListReceiptRuleSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleSets` | list<[ReceiptRuleSetMetadata](shapes-1.md#receiptrulesetmetadata)> |  | The metadata for the currently active receipt rule set. The metadata consists of the rule set name and the timestamp of when the rule set was created. |
| `NextToken` | string |  | A token indicating that there are additional receipt rule sets available to be listed. Pass this token to successive calls of `ListReceiptRuleSets` to retrieve up to 100 receipt rule sets at a time. |

Example from the model (`smithy.api#examples` of `ListReceiptRuleSets`, lines 4049-4064 of the model file, verbatim): ListReceiptRuleSets

```json
          {
            "title": "ListReceiptRuleSets",
            "documentation": "The following example lists the receipt rule sets that exist under an AWS account:",
            "input": {
              "NextToken": ""
            },
            "output": {
              "RuleSets": [
                {
                  "CreatedTimestamp": "2016-07-15T16:25:59.607Z",
                  "Name": "MyRuleSet"
                }
              ],
              "NextToken": ""
            }
          }
```

### `ListTemplates`

- Lists the email templates present in your Amazon SES account in the current Amazon Web Services Region.<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=ListTemplates`
- CLI: `aws ses list-templates`
- boto3: `list_templates` (client `ses`)
- IAM actions: `ses:ListTemplates`

Request (`ListTemplatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A token returned from a previous call to `ListTemplates` to indicate the position in the list of email templates. |
| `MaxItems` | integer | no |  | The maximum number of templates to return. This value must be at least 1 and less than or equal to 100. If more than 100 items are requested, the page size will automatically set to 100. If you do not specify a value, 10 is the default page size. |

Response (`ListTemplatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TemplatesMetadata` | list<[TemplateMetadata](shapes-1.md#templatemetadata)> |  | An array the contains the name and creation time stamp for each template in your Amazon SES account. |
| `NextToken` | string |  | A token indicating that there are additional email templates available to be listed. Pass this token to a subsequent call to `ListTemplates` to retrieve the next set of email templates within your page size. |

### `ListVerifiedEmailAddresses`

- Deprecated. Use the `ListIdentities` operation to list the email addresses and domains associated with your account.
- HTTP: `POST /` with `Action=ListVerifiedEmailAddresses`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_verified_email_addresses` (client `ses`)
- IAM actions: `ses:ListVerifiedEmailAddresses`

Request: none

Response (`ListVerifiedEmailAddressesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedEmailAddresses` | list<string> |  | A list of email addresses that have been verified. |

Example from the model (`smithy.api#examples` of `ListVerifiedEmailAddresses`, lines 4167-4176 of the model file, verbatim): ListVerifiedEmailAddresses

```json
          {
            "title": "ListVerifiedEmailAddresses",
            "documentation": "The following example lists all email addresses that have been submitted for verification with Amazon SES:",
            "output": {
              "VerifiedEmailAddresses": [
                "user1@example.com",
                "user2@example.com"
              ]
            }
          }
```

### `PutConfigurationSetDeliveryOptions`

- Adds or updates the delivery options for a configuration set.
- HTTP: `POST /` with `Action=PutConfigurationSetDeliveryOptions`
- CLI: `aws ses put-configuration-set-delivery-options`
- boto3: `put_configuration_set_delivery_options` (client `ses`)
- IAM actions: `ses:PutConfigurationSetDeliveryOptions`

Request (`PutConfigurationSetDeliveryOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | yes |  | The name of the configuration set. |
| `DeliveryOptions` | [DeliveryOptions](shapes-1.md#deliveryoptions) | no |  | Specifies whether messages that use the configuration set are required to use Transport Layer Security (TLS). |

Response (`PutConfigurationSetDeliveryOptionsResponse`):

(no members)

Errors: [`ConfigurationSetDoesNotExistException`](shapes-1.md#configurationsetdoesnotexistexception), [`InvalidDeliveryOptionsException`](shapes-1.md#invaliddeliveryoptionsexception)

### `PutIdentityPolicy`

- Adds or updates a sending authorization policy for the specified identity (an email address or a domain).<br>Note:<br>This operation is for the identity owner only. If you have not verified the identity, it returns an error.<br>Sending authorization is a feature that enables an identity owner to authorize other senders to use its identities. For information about using sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /` with `Action=PutIdentityPolicy`
- CLI: `aws ses put-identity-policy`
- boto3: `put_identity_policy` (client `ses`)
- IAM actions: `ses:PutIdentityPolicy`

Request (`PutIdentityPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | yes |  | The identity to which that the policy applies. You can specify an identity by using its name or by using its Amazon Resource Name (ARN). Examples: `user@example.com`, `example.com`, `arn:aws:ses:us-east-1:123456789012:identity/example.com`.<br>To successfully call this operation, you must own the identity. |
| `PolicyName` | string | yes | length 1..64 | The name of the policy.<br>The policy name cannot exceed 64 characters and can only include alphanumeric characters, dashes, and underscores. |
| `Policy` | string | yes | length 1.. | The text of the policy in JSON format. The policy cannot exceed 4 KB.<br>For information about the syntax of sending authorization policies, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/sending-authorization-policies.html). |

Response (`PutIdentityPolicyResponse`):

(no members)

Errors: [`InvalidPolicyException`](shapes-1.md#invalidpolicyexception)

Example from the model (`smithy.api#examples` of `PutIdentityPolicy`, lines 4527-4535 of the model file, verbatim): PutIdentityPolicy

```json
          {
            "title": "PutIdentityPolicy",
            "documentation": "The following example adds a sending authorization policy to an identity:",
            "input": {
              "Identity": "example.com",
              "PolicyName": "MyPolicy",
              "Policy": "{\"Version\":\"2008-10-17\",\"Statement\":[{\"Sid\":\"stmt1469123904194\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:root\"},\"Action\":[\"ses:SendEmail\",\"ses:SendRawEmail\"],\"Resource\":\"arn:aws:ses:us-east-1:EXAMPLE65304:identity/example.com\"}]}"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ses/service/2010-12-01/ses-2010-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `DeleteVerifiedEmailAddress` says "Deprecated. Use the DeleteIdentity operation to delete email addresses and domains.".
- Deprecated: the model description of the operation `ListVerifiedEmailAddresses` says "Deprecated. Use the ListIdentities operation to list the email addresses and domains associated with your account.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `CreateConfigurationSet`: the entry lists `ses:CreateConfigurationSet`, `ses:TagResource`; the actions table links `ses:TagResource` to https://docs.aws.amazon.com/pinpoint-email/latest/APIReference/API_TagResource.html and https://docs.aws.amazon.com/sesmailmanager/latest/APIReference/API_TagResource.html and https://docs.aws.amazon.com/ses/latest/APIReference-V2/API_TagResource.html, so that action is not shown; kept: `ses:CreateConfigurationSet` | `CreateCustomVerificationEmailTemplate`: the entry lists `ses:CreateCustomVerificationEmailTemplate`, `ses:TagResource`; the actions table links `ses:TagResource` to https://docs.aws.amazon.com/pinpoint-email/latest/APIReference/API_TagResource.html and https://docs.aws.amazon.com/sesmailmanager/latest/APIReference/API_TagResource.html and https://docs.aws.amazon.com/ses/latest/APIReference-V2/API_TagResource.html, so that action is not shown; kept: `ses:CreateCustomVerificationEmailTemplate`.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ses/2010-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ses/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
