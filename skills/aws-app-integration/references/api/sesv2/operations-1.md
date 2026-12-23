---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json
---

# Amazon Simple Email Service operations (sesv2) (part 1/3)

## Signature / Usage

Operations of `sesv2` (sdkId `SESv2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateEmailIdentityCertificate`

- Associates an S/MIME certificate with an email identity. After the certificate is active, Amazon SES API v2 can add an S/MIME signature to messages that you send from the associated address when signing is enabled on the configuration set used to send the message.<br>The certificate is an X.509 certificate that you manage in Certificate Manager (ACM). You identify it by its Amazon Resource Name (ARN).<br>- If the email identity is a domain, you must specify a `FromAddress` that belongs to that domain or one of its subdomains. The certificate applies to messages sent from that address.<br>- If the email identity is an email address, `FromAddress` is optional. If you specify it, it must exactly match the email identity.<br>When the association is created, the certificate begins provisioning and its status is `PROVISIONING`. The status changes to `ACTIVE` when the certificate is ready to use for signing. Each email address can have only one certificate association. If an association already exists for the address, this operation returns an error, unless the existing association is in the `DEPROVISIONING` state.
- HTTP: `POST /v2/email/identity/certificates` (success 200)
- CLI: `aws sesv2 associate-email-identity-certificate`
- boto3: `associate_email_identity_certificate` (client `sesv2`)
- IAM actions: `ses:AssociateEmailIdentityCertificate`

Request (`AssociateEmailIdentityCertificateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | body | yes | length 1.. | The email identity, either an email address or a domain, to associate the certificate with. |
| `FromAddress` | string | body | no |  | The email address that the certificate applies to. This value is required when the email identity is a domain, and the address must belong to that domain or one of its subdomains. When the email identity is an email address, this value is optional. If you specify it, it must exactly match the email identity. |
| `CertificateArn` | string | body | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:[\w+=/,.@-]*:[0-9]+:certificate/[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the Certificate Manager (ACM) certificate to associate with the email identity. |

Response (`AssociateEmailIdentityCertificateResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `BatchGetMetricData`

- Retrieves batches of metric data collected based on your sending activity.<br>You can execute this operation no more than 16 times per second, and with at most 160 queries from the batches per second (cumulative).
- HTTP: `POST /v2/email/metrics/batch` (success 200)
- CLI: `aws sesv2 batch-get-metric-data`
- boto3: `batch_get_metric_data` (client `sesv2`)
- IAM actions: `ses:BatchGetMetricData`

Request (`BatchGetMetricDataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Queries` | list<[BatchGetMetricDataQuery](shapes-1.md#batchgetmetricdataquery)> | body | yes | length 1..10 | A list of queries for metrics to be retrieved. |

Response (`BatchGetMetricDataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[MetricDataResult](shapes-1.md#metricdataresult)> | body |  | A list of successfully retrieved `MetricDataResult`. |
| `Errors` | list<[MetricDataError](shapes-1.md#metricdataerror)> | body |  | A list of `MetricDataError` encountered while processing your metric data batch request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CancelExportJob`

- Cancels an export job.
- HTTP: `PUT /v2/email/export-jobs/{JobId}/cancel` (success 200)
- CLI: `aws sesv2 cancel-export-job`
- boto3: `cancel_export_job` (client `sesv2`)
- IAM actions: `ses:CancelExportJob`

Request (`CancelExportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobId` | string | uri | yes | length 1.. | The export job ID. |

Response (`CancelExportJobResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CancelExportJob`, lines 888-894 of the model file, verbatim): Cancel export job

```json
          {
            "title": "Cancel export job",
            "documentation": "Cancels the export job with ID ef28cf62-9d8e-4b60-9283-b09816c99a99",
            "input": {
              "JobId": "ef28cf62-9d8e-4b60-9283-b09816c99a99"
            }
          }
```

### `CreateConfigurationSet`

- Create a configuration set. Configuration sets are groups of rules that you can apply to the emails that you send. You apply a configuration set to an email by specifying the name of the configuration set when you call the Amazon SES API v2. When you apply a configuration set to an email, all of the rules in that configuration set are applied to the email.
- HTTP: `POST /v2/email/configuration-sets` (success 200)
- CLI: `aws sesv2 create-configuration-set`
- boto3: `create_configuration_set` (client `sesv2`)
- IAM actions: `ses:CreateConfigurationSet`, `ses:TagResource`

Request (`CreateConfigurationSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | body | yes |  | The name of the configuration set. The name can contain up to 64 alphanumeric characters, including letters, numbers, hyphens (-) and underscores (\_) only. |
| `TrackingOptions` | [TrackingOptions](shapes-2.md#trackingoptions) | body | no |  | An object that defines the open and click tracking options for emails that you send using the configuration set. |
| `DeliveryOptions` | [DeliveryOptions](shapes-2.md#deliveryoptions) | body | no |  | An object that defines the dedicated IP pool that is used to send emails that you send using the configuration set. |
| `ReputationOptions` | [ReputationOptions](shapes-1.md#reputationoptions) | body | no |  | An object that defines whether or not Amazon SES collects reputation metrics for the emails that you send that use the configuration set. |
| `SendingOptions` | [SendingOptions](shapes-2.md#sendingoptions) | body | no |  | An object that defines whether or not Amazon SES can send email that you send using the configuration set. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | An array of objects that define the tags (keys and values) to associate with the configuration set. |
| `SuppressionOptions` | [SuppressionOptions](shapes-2.md#suppressionoptions) | body | no |  | An object that contains information about the suppression list preferences for the configuration set. You can optionally include a `SuppressionScope` to override the tenant or account suppression scope for emails sent using this configuration set. |
| `VdmOptions` | [VdmOptions](shapes-2.md#vdmoptions) | body | no |  | An object that defines the VDM options for emails that you send using the configuration set. |
| `ArchivingOptions` | [ArchivingOptions](shapes-1.md#archivingoptions) | body | no |  | An object that defines the MailManager archiving options for emails that you send using the configuration set. |
| `MessageSecurityOptions` | [MessageSecurityOptions](shapes-2.md#messagesecurityoptions) | body | no |  | The message security options to apply to the configuration set, such as the signing scheme used for messages that you send with the configuration set. |
| `ContactListOptions` | [ContactListOptions](shapes-2.md#contactlistoptions) | body | no |  | An object that contains the contact list, and optionally the topic, that Amazon SES applies to emails that you send using the configuration set.<br>If the contact list or the topic that you specify doesn't exist, the request fails with a `NotFoundException`.<br>When you specify a contact list, Amazon SES API v2 authorizes the request against both the configuration set and the contact list. Your IAM policy must allow `ses:CreateConfigurationSet` on the contact list's ARN as well as on the configuration set's ARN. Otherwise, the request fails with an `AccessDeniedException`. |

Response (`CreateConfigurationSetResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateConfigurationSetEventDestination`

- Create an event destination. Events include message sends, deliveries, opens, clicks, bounces, and complaints. Event destinations are places that you can send information about these events to. For example, you can send event data to Amazon EventBridge and associate a rule to send the event to the specified target.<br>A single configuration set can include more than one event destination.
- HTTP: `POST /v2/email/configuration-sets/{ConfigurationSetName}/event-destinations` (success 200)
- CLI: `aws sesv2 create-configuration-set-event-destination`
- boto3: `create_configuration_set_event_destination` (client `sesv2`)
- IAM actions: `ses:CreateConfigurationSetEventDestination`, `iam:PassRole`

Request (`CreateConfigurationSetEventDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set . |
| `EventDestinationName` | string | body | yes |  | A name that identifies the event destination within the configuration set. |
| `EventDestination` | [EventDestinationDefinition](shapes-2.md#eventdestinationdefinition) | body | yes |  | An object that defines the event destination. |

Response (`CreateConfigurationSetEventDestinationResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateContact`

- Creates a contact, which is an end-user who is receiving the email, and adds them to a contact list.
- HTTP: `POST /v2/email/contact-lists/{ContactListName}/contacts` (success 200)
- CLI: `aws sesv2 create-contact`
- boto3: `create_contact` (client `sesv2`)
- IAM actions: `ses:CreateContact`

Request (`CreateContactRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContactListName` | string | uri | yes |  | The name of the contact list to which the contact should be added. |
| `EmailAddress` | string | body | yes |  | The contact's email address. |
| `TopicPreferences` | list<[TopicPreference](shapes-2.md#topicpreference)> | body | no |  | The contact's preferences for being opted-in to or opted-out of topics. |
| `UnsubscribeAll` | boolean | body | no | model default `false` | A boolean value status noting if the contact is unsubscribed from all contact list topics. |
| `AttributesData` | string | body | no | length 0..1000; sensitive | The attribute data attached to a contact. The value can have a maximum of 1,000 characters.<br>If the contact list has a non-empty contact attributes schema, Amazon SES API v2 rejects the request with a `BadRequestException` and doesn't create the contact in any of the following cases:<br>- The attribute data isn't a single JSON object. Amazon SES API v2 rejects duplicate keys.<br>- The attribute data has a key, at any nesting level, that isn't in the schema.<br>- A schema attribute's value isn't of its declared type. Attribute values can't be arrays. To store several values, use separate attributes.<br>- A nested schema attribute is sent as one dotted key, such as `{"address.city": "Seattle"}` instead of `{"address": {"city": "Seattle"}}`.<br>Schema attributes are optional, and a null value counts as an absent attribute. |
| `DefaultSubscriptionStatus` | [DefaultContactSubscriptionStatus](shapes-2.md#defaultcontactsubscriptionstatus) | body | no |  | The default subscription status of the contact. If you don't specify a value, the contact uses `INHERIT`. |

Response (`CreateContactResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateContactList`

- Creates a contact list.
- HTTP: `POST /v2/email/contact-lists` (success 200)
- CLI: `aws sesv2 create-contact-list`
- boto3: `create_contact_list` (client `sesv2`)
- IAM actions: `ses:CreateContactList`, `ses:TagResource`

Request (`CreateContactListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContactListName` | string | body | yes |  | The name of the contact list. |
| `Topics` | list<[Topic](shapes-2.md#topic)> | body | no |  | An interest group, theme, or label within a list. A contact list can have multiple topics. |
| `Description` | string | body | no |  | A description of what the contact list is about. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | The tags associated with a contact list. |
| `AttributesSchema` | map<string, [ContactAttributeType](shapes-2.md#contactattributetype)> | body | no | length 0..20 | The contact attributes schema of the contact list. The schema maps each attribute name to its type. If you don't specify a schema, or you specify an empty map, the contact list has no schema. Each attribute that you declare is `ACTIVE` as soon as the contact list is created.<br>The schema can have a maximum of 20 attributes. An attribute name can have from 1 to 64 characters. It can't contain spaces or other separator characters, control or format characters, private-use or unassigned characters, or a dollar sign ($). It can't start with `ses:`. An attribute can't be named `*`, because `ListContacts` reserves that name in `AttributesToGet`. Each type must be `STRING`, `NUMBER`, `BOOLEAN`, or `DATE`. Amazon SES API v2 rejects a schema that doesn't meet these requirements with a `BadRequestException`.<br>In an attribute name, a period (.) separates nesting levels. For example, `address.city` names the `city` value inside `address`, written as `{"address": {"city": ...}}`. A name can have at most 5 levels, a level can't be empty or contain `[`, `]`, or `\`, and a level can't have whitespace at its start or end. In a schema, a name can't also be the parent of another name, such as `address` together with `address.city`. |

Response (`CreateContactListResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateCustomVerificationEmailTemplate`

- Creates a new custom verification email template.<br>For more information about custom verification email templates, see [Using custom verification email templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `POST /v2/email/custom-verification-email-templates` (success 200)
- CLI: `aws sesv2 create-custom-verification-email-template`
- boto3: `create_custom_verification_email_template` (client `sesv2`)
- IAM actions: `ses:CreateCustomVerificationEmailTemplate`, `ses:TagResource`

Request (`CreateCustomVerificationEmailTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateName` | string | body | yes | length 1.. | The name of the custom verification email template. |
| `FromEmailAddress` | string | body | yes |  | The email address that the custom verification email is sent from. |
| `TemplateSubject` | string | body | yes |  | The subject line of the custom verification email. |
| `TemplateContent` | string | body | yes |  | The content of the custom verification email. The total size of the email must be less than 10 MB. The message body may contain HTML, with some limitations. For more information, see [Custom verification email frequently asked questions](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom-faq) in the Amazon SES Developer Guide. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | An array of objects that define the tags (keys and values) to associate with the custom verification email template. |
| `SuccessRedirectionURL` | string | body | yes |  | The URL that the recipient of the verification email is sent to if his or her address is successfully verified. |
| `FailureRedirectionURL` | string | body | yes |  | The URL that the recipient of the verification email is sent to if his or her address is not successfully verified. |

Response (`CreateCustomVerificationEmailTemplateResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateDedicatedIpPool`

- Create a new pool of dedicated IP addresses. A pool can include one or more dedicated IP addresses that are associated with your Amazon Web Services account. You can associate a pool with a configuration set. When you send an email that uses that configuration set, the message is sent from one of the addresses in the associated pool.
- HTTP: `POST /v2/email/dedicated-ip-pools` (success 200)
- CLI: `aws sesv2 create-dedicated-ip-pool`
- boto3: `create_dedicated_ip_pool` (client `sesv2`)
- IAM actions: `ses:CreateDedicatedIpPool`, `ses:TagResource`

Request (`CreateDedicatedIpPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PoolName` | string | body | yes |  | The name of the dedicated IP pool. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | An object that defines the tags (keys and values) that you want to associate with the pool. |
| `ScalingMode` | [ScalingMode](shapes-2.md#scalingmode) | body | no |  | The type of scaling mode. |

Response (`CreateDedicatedIpPoolResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateDeliverabilityTestReport`

- Create a new predictive inbox placement test. Predictive inbox placement tests can help you predict how your messages will be handled by various email providers around the world. When you perform a predictive inbox placement test, you provide a sample message that contains the content that you plan to send to your customers. Amazon SES then sends that message to special email addresses spread across several major email providers. After about 24 hours, the test is complete, and you can use the `GetDeliverabilityTestReport` operation to view the results of the test.
- HTTP: `POST /v2/email/deliverability-dashboard/test` (success 200)
- CLI: `aws sesv2 create-deliverability-test-report`
- boto3: `create_deliverability_test_report` (client `sesv2`)
- IAM actions: `ses:CreateDeliverabilityTestReport`, `ses:TagResource`

Request (`CreateDeliverabilityTestReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReportName` | string | body | no |  | A unique name that helps you to identify the predictive inbox placement test when you retrieve the results. |
| `FromEmailAddress` | string | body | yes |  | The email address that the predictive inbox placement test email was sent from. |
| `Content` | [EmailContent](shapes-2.md#emailcontent) | body | yes |  | The HTML body of the message that you sent when you performed the predictive inbox placement test. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | An array of objects that define the tags (keys and values) that you want to associate with the predictive inbox placement test. |

Response (`CreateDeliverabilityTestReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReportId` | string | body |  | A unique string that identifies the predictive inbox placement test. |
| `DeliverabilityTestStatus` | [DeliverabilityTestStatus](shapes-1.md#deliverabilityteststatus) | body |  | The status of the predictive inbox placement test. If the status is `IN_PROGRESS`, then the predictive inbox placement test is currently running. Predictive inbox placement tests are usually complete within 24 hours of creating the test. If the status is `COMPLETED`, then the test is finished, and you can use the `GetDeliverabilityTestReport` operation to view the results of the test. |

Errors: [`AccountSuspendedException`](shapes-1.md#accountsuspendedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MailFromDomainNotVerifiedException`](shapes-1.md#mailfromdomainnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected), [`NotFoundException`](shapes-1.md#notfoundexception), [`SendingPausedException`](shapes-2.md#sendingpausedexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateEmailIdentity`

- Starts the process of verifying an email identity. An identity is an email address or domain that you use when you send email. Before you can use an identity to send email, you first have to verify it. By verifying an identity, you demonstrate that you're the owner of the identity, and that you've given Amazon SES API v2 permission to send email from the identity.<br>When you verify an email address, Amazon SES sends an email to the address. Your email address is verified as soon as you follow the link in the verification email.<br>When you verify a domain without specifying the `DkimSigningAttributes` object, this operation provides a set of DKIM tokens. You can convert these tokens into CNAME records, which you then add to the DNS configuration for your domain. Your domain is verified when Amazon SES detects these records in the DNS configuration for your domain. This verification method is known as [Easy DKIM](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/easy-dkim.html).<br>Alternatively, you can perform the verification process by providing your own public-private key pair. This verification method is known as Bring Your Own DKIM (BYODKIM). To use BYODKIM, your call to the `CreateEmailIdentity` operation has to include the `DkimSigningAttributes` object. When you specify this object, you provide a selector (a component of the DNS record name that identifies the public key to use for DKIM authentication) and a private key.<br>When you verify a domain, this operation provides a set of DKIM tokens, which you can convert into CNAME tokens. You add these CNAME tokens to the DNS configuration for your domain. Your domain is verified when Amazon SES detects these records in the DNS configuration for your domain. For some DNS providers, it can take 72 hours or more to complete the domain verification process.<br>Additionally, you can associate an existing configuration set with the email identity that you're verifying.
- HTTP: `POST /v2/email/identities` (success 200)
- CLI: `aws sesv2 create-email-identity`
- boto3: `create_email_identity` (client `sesv2`)
- IAM actions: `ses:CreateEmailIdentity`, `ses:TagResource`

Request (`CreateEmailIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | body | yes | length 1.. | The email address or domain to verify. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | An array of objects that define the tags (keys and values) to associate with the email identity. |
| `DkimSigningAttributes` | [DkimSigningAttributes](shapes-1.md#dkimsigningattributes) | body | no |  | If your request includes this object, Amazon SES configures the identity to use Bring Your Own DKIM (BYODKIM) for DKIM authentication purposes, or, configures the key length to be used for [Easy DKIM](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/easy-dkim.html).<br>You can only specify this object if the email identity is a domain, as opposed to an address. |
| `ConfigurationSetName` | string | body | no |  | The configuration set to use by default when sending from this identity. Note that any configuration set defined in the email sending request takes precedence. |

Response (`CreateEmailIdentityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | body |  | The email identity type. Note: the `MANAGED_DOMAIN` identity type is not supported. |
| `VerifiedForSendingStatus` | boolean | body | model default `false` | Specifies whether or not the identity is verified. You can only send email from verified email addresses or domains. For more information about verifying identities, see the [Amazon Pinpoint User Guide](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-email-manage-verify.html). |
| `DkimAttributes` | [DkimAttributes](shapes-1.md#dkimattributes) | body |  | An object that contains information about the DKIM attributes for the identity. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateEmailIdentityPolicy`

- Creates the specified sending authorization policy for the given identity (an email address or a domain).<br>Note:<br>This API is for the identity owner only. If you have not verified the identity, this API will return an error.<br>Sending authorization is a feature that enables an identity owner to authorize other senders to use its identities. For information about using sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/sending-authorization.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /v2/email/identities/{EmailIdentity}/policies/{PolicyName}` (success 200)
- CLI: `aws sesv2 create-email-identity-policy`
- boto3: `create_email_identity_policy` (client `sesv2`)
- IAM actions: `ses:CreateEmailIdentityPolicy`

Request (`CreateEmailIdentityPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The email identity. |
| `PolicyName` | string | uri | yes | length 1..64 | The name of the policy.<br>The policy name cannot exceed 64 characters and can only include alphanumeric characters, dashes, and underscores. |
| `Policy` | string | body | yes | length 1.. | The text of the policy in JSON format. The policy cannot exceed 4 KB.<br>For information about the syntax of sending authorization policies, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/sending-authorization-policies.html). |

Response (`CreateEmailIdentityPolicyResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateEmailTemplate`

- Creates an email template. Email templates enable you to send personalized email to one or more destinations in a single API operation. For more information, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/send-personalized-email-api.html).<br>You can execute this operation no more than once per second.
- HTTP: `POST /v2/email/templates` (success 200)
- CLI: `aws sesv2 create-email-template`
- boto3: `create_email_template` (client `sesv2`)
- IAM actions: `ses:CreateEmailTemplate`, `ses:TagResource`

Request (`CreateEmailTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateName` | string | body | yes | length 1.. | The name of the template. |
| `TemplateContent` | [EmailTemplateContent](shapes-1.md#emailtemplatecontent) | body | yes |  | The content of the email template, composed of a subject line, an HTML part, and a text-only part. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | An array of objects that define the tags (keys and values) to associate with the email template. |

Response (`CreateEmailTemplateResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateExportJob`

- Creates an export job for a data source and destination.<br>Export jobs run asynchronously. This operation returns a `JobId`. Call `GetExportJob` with that ID until `JobStatus` is `COMPLETED`, `FAILED`, or `CANCELLED`. When the status is `COMPLETED`, download the export file from the pre-signed URL in `ExportDestination.S3Url`. When the status is `FAILED`, see `FailureInfo`. To store a copy in your own bucket, upload the downloaded file to your bucket. Do not include `S3Url` in the request.<br>You can execute this operation no more than once per second.
- HTTP: `POST /v2/email/export-jobs` (success 200)
- CLI: `aws sesv2 create-export-job`
- boto3: `create_export_job` (client `sesv2`)
- IAM actions: `ses:CreateExportJob`

Request (`CreateExportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExportDataSource` | [ExportDataSource](shapes-1.md#exportdatasource) | body | yes |  | The data source for the export job. |
| `ExportDestination` | [ExportDestination](shapes-1.md#exportdestination) | body | yes |  | The destination for the export job. Specify only `DataFormat`. Do not include `S3Url` in this request. SES writes the export file to a location that it manages and returns the download URL in `GetExportJob`. |

Response (`CreateExportJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body | length 1.. | A string that represents the export job ID. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `CreateExportJob`, lines 2902-2939 of the model file, verbatim): Create Metrics export job

```json
          {
            "title": "Create Metrics export job",
            "documentation": "Creates a new export job for Metrics data",
            "input": {
              "ExportDestination": {
                "DataFormat": "CSV"
              },
              "ExportDataSource": {
                "MetricsDataSource": {
                  "Dimensions": {
                    "ISP": [
                      "*"
                    ]
                  },
                  "StartDate": "2023-07-01T00:00:00Z",
                  "EndDate": "2023-07-02T00:00:00Z",
                  "Metrics": [
                    {
                      "Name": "SEND",
                      "Aggregation": "VOLUME"
                    },
                    {
                      "Name": "COMPLAINT",
                      "Aggregation": "VOLUME"
                    },
                    {
                      "Name": "COMPLAINT",
                      "Aggregation": "RATE"
                    }
                  ],
                  "Namespace": "VDM"
                }
              }
            },
            "output": {
              "JobId": "ef28cf62-9d8e-4b60-9283-b09816c99a99"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateExportJob`, lines 2940-2967 of the model file, verbatim): Create Message Insights export job

```json
          {
            "title": "Create Message Insights export job",
            "documentation": "Creates a new export job for Message Insights data",
            "input": {
              "ExportDataSource": {
                "MessageInsightsDataSource": {
                  "StartDate": "2023-07-01T00:00:00Z",
                  "EndDate": "2023-07-02T00:00:00Z",
                  "Include": {
                    "Subject": [
                      "Hello"
                    ]
                  },
                  "Exclude": {
                    "FromEmailAddress": [
                      "hello@example.com"
                    ]
                  }
                }
              },
              "ExportDestination": {
                "DataFormat": "CSV"
              }
            },
            "output": {
              "JobId": "ef28cf62-9d8e-4b60-9283-b09816c99a99"
            }
          }
```

### `CreateImportJob`

- Creates an import job for a data destination.
- HTTP: `POST /v2/email/import-jobs` (success 200)
- CLI: `aws sesv2 create-import-job`
- boto3: `create_import_job` (client `sesv2`)
- IAM actions: `ses:CreateImportJob`, `ses:GetEmailAddressInsights`, `ses:GetSuppressedDestination`

Request (`CreateImportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ImportDestination` | [ImportDestination](shapes-2.md#importdestination) | body | yes |  | The destination for the import job. |
| `ImportDataSource` | [ImportDataSource](shapes-1.md#importdatasource) | body | yes |  | The data source for the import job. |

Response (`CreateImportJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body | length 1.. | A string that represents the import job ID. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateMultiRegionEndpoint`

- Creates a multi-region endpoint (global-endpoint).<br>The primary region is going to be the AWS-Region where the operation is executed. The secondary region has to be provided in request's parameters. From the data flow standpoint there is no difference between primary and secondary regions - sending traffic is divided between the two. The primary region is the region where the resource has been created and where it can be managed.
- HTTP: `POST /v2/email/multi-region-endpoints` (success 200)
- CLI: `aws sesv2 create-multi-region-endpoint`
- boto3: `create_multi_region_endpoint` (client `sesv2`)
- IAM actions: `ses:CreateMultiRegionEndpoint`, `ses:TagResource`

Request (`CreateMultiRegionEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EndpointName` | string | body | yes | length 1..64; pattern `^[\w\-_]+$` | The name of the multi-region endpoint (global-endpoint). |
| `Details` | [Details](shapes-1.md#details) | body | yes |  | Contains details of a multi-region endpoint (global-endpoint) being created. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | An array of objects that define the tags (keys and values) to associate with the multi-region endpoint (global-endpoint). |

Response (`CreateMultiRegionEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [Status](shapes-2.md#status) | body |  | A status of the multi-region endpoint (global-endpoint) right after the create request.<br>- `CREATING` – The resource is being provisioned.<br>- `READY` – The resource is ready to use.<br>- `FAILED` – The resource failed to be provisioned.<br>- `DELETING` – The resource is being deleted as requested. |
| `EndpointId` | string | body |  | The ID of the multi-region endpoint (global-endpoint). |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateTenant`

- Create a tenant.<br>Tenants are logical containers that group related SES resources together. Each tenant can have its own set of resources like email identities, configuration sets, and templates, along with reputation metrics and sending status. This helps isolate and manage email sending for different customers or business units within your Amazon SES API v2 account.<br>You can optionally specify `SuppressionAttributes` to configure tenant-level suppression at creation time. When tenant-level suppression is enabled, Amazon SES maintains a separate suppression list for the tenant instead of using the account-level suppression list.
- HTTP: `POST /v2/email/tenants` (success 200)
- CLI: `aws sesv2 create-tenant`
- boto3: `create_tenant` (client `sesv2`)
- IAM actions: `ses:CreateTenant`, `ses:TagResource`

Request (`CreateTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantName` | string | body | yes | length 1.. | The name of the tenant to create. The name can contain up to 64 alphanumeric characters, including letters, numbers, hyphens (-) and underscores (\_) only. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no |  | An array of objects that define the tags (keys and values) to associate with the tenant |
| `SuppressionAttributes` | [TenantSuppressionAttributes](shapes-2.md#tenantsuppressionattributes) | body | no |  | An object that contains information about the suppression list preferences for the tenant. Use this to configure tenant-level suppression at creation time. |

Response (`CreateTenantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TenantName` | string | body | length 1.. | The name of the tenant. |
| `TenantId` | string | body |  | A unique identifier for the tenant. |
| `TenantArn` | string | body | length 1.. | The Amazon Resource Name (ARN) of the tenant. |
| `CreatedTimestamp` | timestamp | body |  | The date and time when the tenant was created. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body |  | An array of objects that define the tags (keys and values) associated with the tenant. |
| `SendingStatus` | [SendingStatus](shapes-2.md#sendingstatus) | body |  | The status of email sending capability for the tenant. |
| `SuppressionAttributes` | [TenantSuppressionAttributes](shapes-2.md#tenantsuppressionattributes) | body |  |  |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateTenantResourceAssociation`

- Associate a resource with a tenant.<br>Resources can be email identities, configuration sets, or email templates. When you associate a resource with a tenant, you can use that resource when sending emails on behalf of that tenant.<br>A single resource can be associated with multiple tenants, allowing for resource sharing across different tenants while maintaining isolation in email sending operations.
- HTTP: `POST /v2/email/tenants/resources` (success 200)
- CLI: `aws sesv2 create-tenant-resource-association`
- boto3: `create_tenant_resource_association` (client `sesv2`)
- IAM actions: `ses:CreateTenantResourceAssociation`

Request (`CreateTenantResourceAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantName` | string | body | yes | length 1.. | The name of the tenant to associate the resource with. |
| `ResourceArn` | string | body | yes | length 1.. | The Amazon Resource Name (ARN) of the resource to associate with the tenant. |

Response (`CreateTenantResourceAssociationResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteConfigurationSet`

- Delete an existing configuration set.<br>Configuration sets are groups of rules that you can apply to the emails you send. You apply a configuration set to an email by including a reference to the configuration set in the headers of the email. When you apply a configuration set to an email, all of the rules in that configuration set are applied to the email.
- HTTP: `DELETE /v2/email/configuration-sets/{ConfigurationSetName}` (success 200)
- CLI: `aws sesv2 delete-configuration-set`
- boto3: `delete_configuration_set` (client `sesv2`)
- IAM actions: `ses:DeleteConfigurationSet`

Request (`DeleteConfigurationSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set. |

Response (`DeleteConfigurationSetResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteConfigurationSetEventDestination`

- Delete an event destination.<br>Events include message sends, deliveries, opens, clicks, bounces, and complaints. Event destinations are places that you can send information about these events to. For example, you can send event data to Amazon EventBridge and associate a rule to send the event to the specified target.
- HTTP: `DELETE /v2/email/configuration-sets/{ConfigurationSetName}/event-destinations/{EventDestinationName}` (success 200)
- CLI: `aws sesv2 delete-configuration-set-event-destination`
- boto3: `delete_configuration_set_event_destination` (client `sesv2`)
- IAM actions: `ses:DeleteConfigurationSetEventDestination`

Request (`DeleteConfigurationSetEventDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that contains the event destination to delete. |
| `EventDestinationName` | string | uri | yes |  | The name of the event destination to delete. |

Response (`DeleteConfigurationSetEventDestinationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteContact`

- Removes a contact from a contact list.
- HTTP: `DELETE /v2/email/contact-lists/{ContactListName}/contacts/{EmailAddress}` (success 200)
- CLI: `aws sesv2 delete-contact`
- boto3: `delete_contact` (client `sesv2`)
- IAM actions: `ses:DeleteContact`

Request (`DeleteContactRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContactListName` | string | uri | yes |  | The name of the contact list from which the contact should be removed. |
| `EmailAddress` | string | uri | yes |  | The contact's email address. |

Response (`DeleteContactResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteContactList`

- Deletes a contact list and all of the contacts on that list.<br>While a configuration set uses the contact list in its `ContactListOptions`, the request fails.
- HTTP: `DELETE /v2/email/contact-lists/{ContactListName}` (success 200)
- CLI: `aws sesv2 delete-contact-list`
- boto3: `delete_contact_list` (client `sesv2`)
- IAM actions: `ses:DeleteContactList`

Request (`DeleteContactListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContactListName` | string | uri | yes |  | The name of the contact list. |

Response (`DeleteContactListResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteCustomVerificationEmailTemplate`

- Deletes an existing custom verification email template.<br>For more information about custom verification email templates, see [Using custom verification email templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `DELETE /v2/email/custom-verification-email-templates/{TemplateName}` (success 200)
- CLI: `aws sesv2 delete-custom-verification-email-template`
- boto3: `delete_custom_verification_email_template` (client `sesv2`)
- IAM actions: `ses:DeleteCustomVerificationEmailTemplate`

Request (`DeleteCustomVerificationEmailTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateName` | string | uri | yes | length 1.. | The name of the custom verification email template that you want to delete. |

Response (`DeleteCustomVerificationEmailTemplateResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteDedicatedIpPool`

- Delete a dedicated IP pool.
- HTTP: `DELETE /v2/email/dedicated-ip-pools/{PoolName}` (success 200)
- CLI: `aws sesv2 delete-dedicated-ip-pool`
- boto3: `delete_dedicated_ip_pool` (client `sesv2`)
- IAM actions: `ses:DeleteDedicatedIpPool`

Request (`DeleteDedicatedIpPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PoolName` | string | uri | yes |  | The name of the dedicated IP pool that you want to delete. |

Response (`DeleteDedicatedIpPoolResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteEmailIdentity`

- Deletes an email identity. An identity can be either an email address or a domain name.
- HTTP: `DELETE /v2/email/identities/{EmailIdentity}` (success 200)
- CLI: `aws sesv2 delete-email-identity`
- boto3: `delete_email_identity` (client `sesv2`)
- IAM actions: `ses:DeleteEmailIdentity`

Request (`DeleteEmailIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The identity (that is, the email address or domain) to delete. |

Response (`DeleteEmailIdentityResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteEmailIdentityPolicy`

- Deletes the specified sending authorization policy for the given identity (an email address or a domain). This API returns successfully even if a policy with the specified name does not exist.<br>Note:<br>This API is for the identity owner only. If you have not verified the identity, this API will return an error.<br>Sending authorization is a feature that enables an identity owner to authorize other senders to use its identities. For information about using sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/sending-authorization.html).<br>You can execute this operation no more than once per second.
- HTTP: `DELETE /v2/email/identities/{EmailIdentity}/policies/{PolicyName}` (success 200)
- CLI: `aws sesv2 delete-email-identity-policy`
- boto3: `delete_email_identity_policy` (client `sesv2`)
- IAM actions: `ses:DeleteEmailIdentityPolicy`

Request (`DeleteEmailIdentityPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The email identity. |
| `PolicyName` | string | uri | yes | length 1..64 | The name of the policy.<br>The policy name cannot exceed 64 characters and can only include alphanumeric characters, dashes, and underscores. |

Response (`DeleteEmailIdentityPolicyResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteEmailTemplate`

- Deletes an email template.<br>You can execute this operation no more than once per second.
- HTTP: `DELETE /v2/email/templates/{TemplateName}` (success 200)
- CLI: `aws sesv2 delete-email-template`
- boto3: `delete_email_template` (client `sesv2`)
- IAM actions: `ses:DeleteEmailTemplate`

Request (`DeleteEmailTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateName` | string | uri | yes | length 1.. | The name of the template to be deleted. |

Response (`DeleteEmailTemplateResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteMultiRegionEndpoint`

- Deletes a multi-region endpoint (global-endpoint).<br>Only multi-region endpoints (global-endpoints) whose primary region is the AWS-Region where operation is executed can be deleted.
- HTTP: `DELETE /v2/email/multi-region-endpoints/{EndpointName}` (success 200)
- CLI: `aws sesv2 delete-multi-region-endpoint`
- boto3: `delete_multi_region_endpoint` (client `sesv2`)
- IAM actions: `ses:DeleteMultiRegionEndpoint`

Request (`DeleteMultiRegionEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EndpointName` | string | uri | yes | length 1..64; pattern `^[\w\-_]+$` | The name of the multi-region endpoint (global-endpoint) to be deleted. |

Response (`DeleteMultiRegionEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [Status](shapes-2.md#status) | body |  | A status of the multi-region endpoint (global-endpoint) right after the delete request.<br>- `CREATING` – The resource is being provisioned.<br>- `READY` – The resource is ready to use.<br>- `FAILED` – The resource failed to be provisioned.<br>- `DELETING` – The resource is being deleted as requested. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteSuppressedDestination`

- Removes an email address from the suppression list for your account or for a specific tenant. To target a tenant's suppression list, specify the `TenantName` parameter. If you omit `TenantName`, the address is removed from the account-level suppression list.
- HTTP: `DELETE /v2/email/suppression/addresses/{EmailAddress}` (success 200)
- CLI: `aws sesv2 delete-suppressed-destination`
- boto3: `delete_suppressed_destination` (client `sesv2`)
- IAM actions: `ses:DeleteSuppressedDestination`

Request (`DeleteSuppressedDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailAddress` | string | uri | yes |  | The suppressed email destination to remove from the suppression list for your account or for the specified tenant. |
| `TenantName` | string | query `TenantName` | no | length 1.. | The name of the tenant whose suppression list you want to remove the address from. If you omit this parameter, the address is removed from the account-level suppression list. |

Response (`DeleteSuppressedDestinationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteTenant`

- Delete an existing tenant.<br>When you delete a tenant, its associations with resources are removed, but the resources themselves are not deleted.
- HTTP: `POST /v2/email/tenants/delete` (success 200)
- CLI: `aws sesv2 delete-tenant`
- boto3: `delete_tenant` (client `sesv2`)
- IAM actions: `ses:DeleteTenant`

Request (`DeleteTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantName` | string | body | yes | length 1.. | The name of the tenant to delete. |

Response (`DeleteTenantResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteTenantResourceAssociation`

- Delete an association between a tenant and a resource.<br>When you delete a tenant-resource association, the resource itself is not deleted, only its association with the specific tenant is removed. After removal, the resource will no longer be available for use with that tenant's email sending operations.
- HTTP: `POST /v2/email/tenants/resources/delete` (success 200)
- CLI: `aws sesv2 delete-tenant-resource-association`
- boto3: `delete_tenant_resource_association` (client `sesv2`)
- IAM actions: `ses:DeleteTenantResourceAssociation`

Request (`DeleteTenantResourceAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantName` | string | body | yes | length 1.. | The name of the tenant to remove the resource association from. |
| `ResourceArn` | string | body | yes | length 1.. | The Amazon Resource Name (ARN) of the resource to remove from the tenant association. |

Response (`DeleteTenantResourceAssociationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DisassociateEmailIdentityCertificate`

- Removes the association between an S/MIME certificate and an email identity. After the association is removed, Amazon SES API v2 stops adding an S/MIME signature to messages sent from that address.<br>If the email identity is a domain, specify the `FromAddress` whose certificate association you want to remove.<br>This operation is idempotent. If the specified email identity exists but there's no matching certificate association, the operation succeeds without making any changes. Amazon SES API v2 returns a `NotFoundException` only when the specified email identity doesn't exist.
- HTTP: `POST /v2/email/identity/certificates/delete` (success 200)
- CLI: `aws sesv2 disassociate-email-identity-certificate`
- boto3: `disassociate_email_identity_certificate` (client `sesv2`)
- IAM actions: `ses:DisassociateEmailIdentityCertificate`

Request (`DisassociateEmailIdentityCertificateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | body | yes | length 1.. | The email identity whose certificate association you want to remove. |
| `FromAddress` | string | body | no |  | The email address whose certificate association you want to remove. This value is required when the email identity is a domain. When the email identity is an email address, this value is optional. |

Response (`DisassociateEmailIdentityCertificateResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetAccount`

- Obtain information about the email-sending status and capabilities of your Amazon SES account in the current Amazon Web Services Region.
- HTTP: `GET /v2/email/account` (success 200)
- CLI: `aws sesv2 get-account`
- boto3: `get_account` (client `sesv2`)
- IAM actions: `ses:GetAccount`

Request (`GetAccountRequest`):

(no members)

Response (`GetAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DedicatedIpAutoWarmupEnabled` | boolean | body | model default `false` | Indicates whether or not the automatic warm-up feature is enabled for dedicated IP addresses that are associated with your account. |
| `EnforcementStatus` | string | body |  | The reputation status of your Amazon SES account. The status can be one of the following:<br>- `HEALTHY` – There are no reputation-related issues that currently impact your account.<br>- `PROBATION` – We've identified potential issues with your Amazon SES account. We're placing your account under review while you work on correcting these issues.<br>- `SHUTDOWN` – Your account's ability to send email is currently paused because of an issue with the email sent from your account. When you correct the issue, you can contact us and request that your account's ability to send email is resumed. |
| `ProductionAccessEnabled` | boolean | body | model default `false` | Indicates whether or not your account has production access in the current Amazon Web Services Region.<br>If the value is `false`, then your account is in the sandbox. When your account is in the sandbox, you can only send email to verified identities.<br>If the value is `true`, then your account has production access. When your account has production access, you can send email to any address. The sending quota and maximum sending rate for your account vary based on your specific use case. |
| `SendQuota` | [SendQuota](shapes-2.md#sendquota) | body |  | An object that contains information about the per-day and per-second sending limits for your Amazon SES account in the current Amazon Web Services Region. |
| `SendingEnabled` | boolean | body | model default `false` | Indicates whether or not email sending is enabled for your Amazon SES account in the current Amazon Web Services Region. |
| `SuppressionAttributes` | [SuppressionAttributes](shapes-2.md#suppressionattributes) | body |  | An object that contains information about the email address suppression preferences for your account in the current Amazon Web Services Region. |
| `Details` | [AccountDetails](shapes-1.md#accountdetails) | body |  | An object that defines your account details. |
| `VdmAttributes` | [VdmAttributes](shapes-2.md#vdmattributes) | body |  | The VDM attributes that apply to your Amazon SES account. |
| `PricingAttributes` | [PricingAttributes](shapes-1.md#pricingattributes) | body |  | The pricing attributes that apply to your Amazon SES account, including the currently active pricing plan and any scheduled change. |
| `DeliveryAttributes` | [DeliveryAttributes](shapes-1.md#deliveryattributes) | body |  | The delivery attributes that apply to your Amazon SES account in the current Amazon Web Services Region. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetBlacklistReports`

- Retrieve a list of the blacklists that your dedicated IP addresses appear on.
- HTTP: `GET /v2/email/deliverability-dashboard/blacklist-report` (success 200)
- CLI: `aws sesv2 get-blacklist-reports`
- boto3: `get_blacklist_reports` (client `sesv2`)
- IAM actions: `ses:GetBlacklistReports`

Request (`GetBlacklistReportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BlacklistItemNames` | list<string> | query `BlacklistItemNames` | yes |  | A list of IP addresses that you want to retrieve blacklist information about. You can only specify the dedicated IP addresses that you use to send email using Amazon SES or Amazon Pinpoint. |

Response (`GetBlacklistReportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BlacklistReport` | map<string, list<[BlacklistEntry](shapes-1.md#blacklistentry)>> | body |  | An object that contains information about a blacklist that one of your dedicated IP addresses appears on. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetConfigurationSet`

- Get information about an existing configuration set, including the dedicated IP pool that it's associated with, whether or not it's enabled for sending email, and more.<br>Configuration sets are groups of rules that you can apply to the emails you send. You apply a configuration set to an email by including a reference to the configuration set in the headers of the email. When you apply a configuration set to an email, all of the rules in that configuration set are applied to the email.
- HTTP: `GET /v2/email/configuration-sets/{ConfigurationSetName}` (success 200)
- CLI: `aws sesv2 get-configuration-set`
- boto3: `get_configuration_set` (client `sesv2`)
- IAM actions: `ses:GetConfigurationSet`

Request (`GetConfigurationSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set. |

Response (`GetConfigurationSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | body |  | The name of the configuration set. |
| `TrackingOptions` | [TrackingOptions](shapes-2.md#trackingoptions) | body |  | An object that defines the open and click tracking options for emails that you send using the configuration set. |
| `DeliveryOptions` | [DeliveryOptions](shapes-2.md#deliveryoptions) | body |  | An object that defines the dedicated IP pool that is used to send emails that you send using the configuration set. |
| `ReputationOptions` | [ReputationOptions](shapes-1.md#reputationoptions) | body |  | An object that defines whether or not Amazon SES collects reputation metrics for the emails that you send that use the configuration set. |
| `SendingOptions` | [SendingOptions](shapes-2.md#sendingoptions) | body |  | An object that defines whether or not Amazon SES can send email that you send using the configuration set. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body |  | An array of objects that define the tags (keys and values) that are associated with the configuration set. |
| `SuppressionOptions` | [SuppressionOptions](shapes-2.md#suppressionoptions) | body |  | An object that contains information about the suppression list preferences for your account or for a specific tenant. |
| `VdmOptions` | [VdmOptions](shapes-2.md#vdmoptions) | body |  | An object that contains information about the VDM preferences for your configuration set. |
| `ArchivingOptions` | [ArchivingOptions](shapes-1.md#archivingoptions) | body |  | An object that defines the MailManager archive where sent emails are archived that you send using the configuration set. |
| `MessageSecurityOptions` | [MessageSecurityOptions](shapes-2.md#messagesecurityoptions) | body |  | The message security options that are applied to the configuration set, such as the signing scheme used for messages that you send with the configuration set. |
| `ContactListOptions` | [ContactListOptions](shapes-2.md#contactlistoptions) | body |  | An object that contains the contact list, and optionally the topic, that Amazon SES applies to emails that you send using the configuration set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetConfigurationSetEventDestinations`

- Retrieve a list of event destinations that are associated with a configuration set.<br>Events include message sends, deliveries, opens, clicks, bounces, and complaints. Event destinations are places that you can send information about these events to. For example, you can send event data to Amazon EventBridge and associate a rule to send the event to the specified target.
- HTTP: `GET /v2/email/configuration-sets/{ConfigurationSetName}/event-destinations` (success 200)
- CLI: `aws sesv2 get-configuration-set-event-destinations`
- boto3: `get_configuration_set_event_destinations` (client `sesv2`)
- IAM actions: `ses:GetConfigurationSetEventDestinations`

Request (`GetConfigurationSetEventDestinationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that contains the event destination. |

Response (`GetConfigurationSetEventDestinationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventDestinations` | list<[EventDestination](shapes-2.md#eventdestination)> | body |  | An array that includes all of the events destinations that have been configured for the configuration set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetContact`

- Returns a contact from a contact list.
- HTTP: `GET /v2/email/contact-lists/{ContactListName}/contacts/{EmailAddress}` (success 200)
- CLI: `aws sesv2 get-contact`
- boto3: `get_contact` (client `sesv2`)
- IAM actions: `ses:GetContact`

Request (`GetContactRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContactListName` | string | uri | yes |  | The name of the contact list to which the contact belongs. |
| `EmailAddress` | string | uri | yes |  | The contact's email address. |

Response (`GetContactResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContactListName` | string | body |  | The name of the contact list to which the contact belongs. |
| `EmailAddress` | string | body |  | The contact's email address. |
| `TopicPreferences` | list<[TopicPreference](shapes-2.md#topicpreference)> | body |  | The contact's preference for being opted-in to or opted-out of a topic. This list doesn't include topics whose `SubscriptionManagement` is `DISABLED`. |
| `TopicDefaultPreferences` | list<[TopicPreference](shapes-2.md#topicpreference)> | body |  | The default topic preferences applied to the contact. This list doesn't include topics whose `SubscriptionManagement` is `DISABLED`. |
| `UnsubscribeAll` | boolean | body | model default `false` | A boolean value status noting if the contact is unsubscribed from all contact list topics. |
| `AttributesData` | string | body | length 0..1000; sensitive | The attribute data attached to a contact. |
| `CreatedTimestamp` | timestamp | body |  | A timestamp noting when the contact was created. |
| `LastUpdatedTimestamp` | timestamp | body |  | A timestamp noting the last time the contact's information was updated. |
| `ContactExpiryTime` | timestamp | body |  | The time at or after which Amazon SES deletes the contact, unless the contact opts in to a topic or you set `DefaultSubscriptionStatus` to `INHERIT`. If this value is absent, Amazon SES doesn't delete the contact. |
| `DefaultSubscriptionStatus` | [DefaultContactSubscriptionStatus](shapes-2.md#defaultcontactsubscriptionstatus) | body |  | The default subscription status of the contact. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetContactList`

- Returns contact list metadata. It does not return any information about the contacts present in the list.
- HTTP: `GET /v2/email/contact-lists/{ContactListName}` (success 200)
- CLI: `aws sesv2 get-contact-list`
- boto3: `get_contact_list` (client `sesv2`)
- IAM actions: `ses:GetContactList`

Request (`GetContactListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContactListName` | string | uri | yes |  | The name of the contact list. |

Response (`GetContactListResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContactListName` | string | body |  | The name of the contact list. |
| `Topics` | list<[Topic](shapes-2.md#topic)> | body |  | An interest group, theme, or label within a list. A contact list can have multiple topics. |
| `Description` | string | body |  | A description of what the contact list is about. |
| `CreatedTimestamp` | timestamp | body |  | A timestamp noting when the contact list was created. |
| `LastUpdatedTimestamp` | timestamp | body |  | A timestamp noting the last time the contact list was updated. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body |  | The tags associated with a contact list. |
| `AttributesSchemaDetails` | map<string, [ContactAttributesSchemaDetail](shapes-2.md#contactattributesschemadetail)> | body | length 0..20 | The contact attributes schema of the contact list. The map contains the type and the status of each attribute, keyed by attribute name. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetCustomVerificationEmailTemplate`

- Returns the custom email verification template for the template name you specify.<br>For more information about custom verification email templates, see [Using custom verification email templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `GET /v2/email/custom-verification-email-templates/{TemplateName}` (success 200)
- CLI: `aws sesv2 get-custom-verification-email-template`
- boto3: `get_custom_verification_email_template` (client `sesv2`)
- IAM actions: `ses:GetCustomVerificationEmailTemplate`

Request (`GetCustomVerificationEmailTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateName` | string | uri | yes | length 1.. | The name of the custom verification email template that you want to retrieve. |

Response (`GetCustomVerificationEmailTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | body | length 1.. | The name of the custom verification email template. |
| `FromEmailAddress` | string | body |  | The email address that the custom verification email is sent from. |
| `TemplateSubject` | string | body |  | The subject line of the custom verification email. |
| `TemplateContent` | string | body |  | The content of the custom verification email. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body |  | An array of objects that define the tags (keys and values) that are associated with the custom verification email template. |
| `SuccessRedirectionURL` | string | body |  | The URL that the recipient of the verification email is sent to if his or her address is successfully verified. |
| `FailureRedirectionURL` | string | body |  | The URL that the recipient of the verification email is sent to if his or her address is not successfully verified. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetDedicatedIp`

- Get information about a dedicated IP address, including the name of the dedicated IP pool that it's associated with, as well information about the automatic warm-up process for the address.
- HTTP: `GET /v2/email/dedicated-ips/{Ip}` (success 200)
- CLI: `aws sesv2 get-dedicated-ip`
- boto3: `get_dedicated_ip` (client `sesv2`)
- IAM actions: `ses:GetDedicatedIp`

Request (`GetDedicatedIpRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Ip` | string | uri | yes |  | The IP address that you want to obtain more information about. The value you specify has to be a dedicated IP address that's assocaited with your Amazon Web Services account. |

Response (`GetDedicatedIpResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DedicatedIp` | [DedicatedIp](shapes-2.md#dedicatedip) | body |  | An object that contains information about a dedicated IP address. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetDedicatedIpPool`

- Retrieve information about the dedicated pool.
- HTTP: `GET /v2/email/dedicated-ip-pools/{PoolName}` (success 200)
- CLI: `aws sesv2 get-dedicated-ip-pool`
- boto3: `get_dedicated_ip_pool` (client `sesv2`)
- IAM actions: `ses:GetDedicatedIpPool`

Request (`GetDedicatedIpPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PoolName` | string | uri | yes |  | The name of the dedicated IP pool to retrieve. |

Response (`GetDedicatedIpPoolResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DedicatedIpPool` | [DedicatedIpPool](shapes-2.md#dedicatedippool) | body |  | An object that contains information about a dedicated IP pool. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetDedicatedIps`

- List the dedicated IP addresses that are associated with your Amazon Web Services account.
- HTTP: `GET /v2/email/dedicated-ips` (success 200)
- CLI: `aws sesv2 get-dedicated-ips`
- boto3: `get_dedicated_ips` (client `sesv2`)
- IAM actions: `ses:GetDedicatedIps`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`GetDedicatedIpsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PoolName` | string | query `PoolName` | no |  | The name of the IP pool that the dedicated IP address is associated with. |
| `NextToken` | string | query `NextToken` | no |  | A token returned from a previous call to `GetDedicatedIps` to indicate the position of the dedicated IP pool in the list of IP pools. |
| `PageSize` | integer | query `PageSize` | no |  | The number of results to show in a single call to `GetDedicatedIpsRequest`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results. |

Response (`GetDedicatedIpsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DedicatedIps` | list<[DedicatedIp](shapes-2.md#dedicatedip)> | body |  | A list of dedicated IP addresses that are associated with your Amazon Web Services account. |
| `NextToken` | string | body |  | A token that indicates that there are additional dedicated IP addresses to list. To view additional addresses, issue another request to `GetDedicatedIps`, passing this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetDeliverabilityDashboardOptions`

- Retrieve information about the status of the Deliverability dashboard for your account. When the Deliverability dashboard is enabled, you gain access to reputation, deliverability, and other metrics for the domains that you use to send email. You also gain the ability to perform predictive inbox placement tests.<br>When you use the Deliverability dashboard, you pay a monthly subscription charge, in addition to any other fees that you accrue by using Amazon SES and other Amazon Web Services services. For more information about the features and cost of a Deliverability dashboard subscription, see [Amazon SES Pricing](http://aws.amazon.com/ses/pricing/).
- HTTP: `GET /v2/email/deliverability-dashboard` (success 200)
- CLI: `aws sesv2 get-deliverability-dashboard-options`
- boto3: `get_deliverability_dashboard_options` (client `sesv2`)
- IAM actions: `ses:GetDeliverabilityDashboardOptions`

Request (`GetDeliverabilityDashboardOptionsRequest`):

(no members)

Response (`GetDeliverabilityDashboardOptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardEnabled` | boolean | body | model default `false` | Specifies whether the Deliverability dashboard is enabled. If this value is `true`, the dashboard is enabled. |
| `SubscriptionExpiryDate` | timestamp | body |  | The date when your current subscription to the Deliverability dashboard is scheduled to expire, if your subscription is scheduled to expire at the end of the current calendar month. This value is null if you have an active subscription that isn’t due to expire at the end of the month. |
| `AccountStatus` | [DeliverabilityDashboardAccountStatus](shapes-1.md#deliverabilitydashboardaccountstatus) | body |  | The current status of your Deliverability dashboard subscription. If this value is `PENDING_EXPIRATION`, your subscription is scheduled to expire at the end of the current calendar month. |
| `ActiveSubscribedDomains` | list<[DomainDeliverabilityTrackingOption](shapes-1.md#domaindeliverabilitytrackingoption)> | body |  | An array of objects, one for each verified domain that you use to send email and currently has an active Deliverability dashboard subscription that isn’t scheduled to expire at the end of the current calendar month. |
| `PendingExpirationSubscribedDomains` | list<[DomainDeliverabilityTrackingOption](shapes-1.md#domaindeliverabilitytrackingoption)> | body |  | An array of objects, one for each verified domain that you use to send email and currently has an active Deliverability dashboard subscription that's scheduled to expire at the end of the current calendar month. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetDeliverabilityTestReport`

- Retrieve the results of a predictive inbox placement test.
- HTTP: `GET /v2/email/deliverability-dashboard/test-reports/{ReportId}` (success 200)
- CLI: `aws sesv2 get-deliverability-test-report`
- boto3: `get_deliverability_test_report` (client `sesv2`)
- IAM actions: `ses:GetDeliverabilityTestReport`

Request (`GetDeliverabilityTestReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReportId` | string | uri | yes |  | A unique string that identifies the predictive inbox placement test. |

Response (`GetDeliverabilityTestReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeliverabilityTestReport` | [DeliverabilityTestReport](shapes-1.md#deliverabilitytestreport) | body |  | An object that contains the results of the predictive inbox placement test. |
| `OverallPlacement` | [PlacementStatistics](shapes-1.md#placementstatistics) | body |  | An object that specifies how many test messages that were sent during the predictive inbox placement test were delivered to recipients' inboxes, how many were sent to recipients' spam folders, and how many weren't delivered. |
| `IspPlacements` | list<[IspPlacement](shapes-1.md#ispplacement)> | body |  | An object that describes how the test email was handled by several email providers, including Gmail, Hotmail, Yahoo, AOL, and others. |
| `Message` | string | body |  | An object that contains the message that you sent when you performed this predictive inbox placement test. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body |  | An array of objects that define the tags (keys and values) that are associated with the predictive inbox placement test. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetDomainDeliverabilityCampaign`

- Retrieve all the deliverability data for a specific campaign. This data is available for a campaign only if the campaign sent email by using a domain that the Deliverability dashboard is enabled for.
- HTTP: `GET /v2/email/deliverability-dashboard/campaigns/{CampaignId}` (success 200)
- CLI: `aws sesv2 get-domain-deliverability-campaign`
- boto3: `get_domain_deliverability_campaign` (client `sesv2`)
- IAM actions: `ses:GetDomainDeliverabilityCampaign`

Request (`GetDomainDeliverabilityCampaignRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CampaignId` | string | uri | yes |  | The unique identifier for the campaign. The Deliverability dashboard automatically generates and assigns this identifier to a campaign. |

Response (`GetDomainDeliverabilityCampaignResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainDeliverabilityCampaign` | [DomainDeliverabilityCampaign](shapes-1.md#domaindeliverabilitycampaign) | body |  | An object that contains the deliverability data for the campaign. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetDomainStatisticsReport`

- Retrieve inbox placement and engagement rates for the domains that you use to send email.
- HTTP: `GET /v2/email/deliverability-dashboard/statistics-report/{Domain}` (success 200)
- CLI: `aws sesv2 get-domain-statistics-report`
- boto3: `get_domain_statistics_report` (client `sesv2`)
- IAM actions: `ses:GetDomainStatisticsReport`

Request (`GetDomainStatisticsReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Domain` | string | uri | yes | length 1.. | The domain that you want to obtain deliverability metrics for. |
| `StartDate` | timestamp | query `StartDate` | yes |  | The first day (in Unix time) that you want to obtain domain deliverability metrics for. |
| `EndDate` | timestamp | query `EndDate` | yes |  | The last day (in Unix time) that you want to obtain domain deliverability metrics for. The `EndDate` that you specify has to be less than or equal to 30 days after the `StartDate`. |

Response (`GetDomainStatisticsReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OverallVolume` | [OverallVolume](shapes-2.md#overallvolume) | body |  | An object that contains deliverability metrics for the domain that you specified. The data in this object is a summary of all of the data that was collected from the `StartDate` to the `EndDate`. |
| `DailyVolumes` | list<[DailyVolume](shapes-2.md#dailyvolume)> | body |  | An object that contains deliverability metrics for the domain that you specified. This object contains data for each day, starting on the `StartDate` and ending on the `EndDate`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetEmailAddressInsights`

- Provides validation insights about a specific email address, including syntax validation, DNS record checks, mailbox existence, and other deliverability factors.
- HTTP: `POST /v2/email/email-address-insights` (success 200)
- CLI: `aws sesv2 get-email-address-insights`
- boto3: `get_email_address_insights` (client `sesv2`)
- IAM actions: `ses:GetEmailAddressInsights`

Request (`GetEmailAddressInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailAddress` | string | body | yes |  | The email address to analyze for validation insights. |

Response (`GetEmailAddressInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MailboxValidation` | [MailboxValidation](shapes-1.md#mailboxvalidation) | body |  | Detailed validation results for the email address. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetEmailAddressInsights`, lines 7433-7466 of the model file, verbatim): Get Email Address Insights

```json
          {
            "title": "Get Email Address Insights",
            "documentation": "Performs email validation against an email address.",
            "input": {
              "EmailAddress": "hello@example.com"
            },
            "output": {
              "MailboxValidation": {
                "IsValid": {
                  "ConfidenceVerdict": "HIGH"
                },
                "Evaluations": {
                  "HasValidSyntax": {
                    "ConfidenceVerdict": "HIGH"
                  },
                  "HasValidDnsRecords": {
                    "ConfidenceVerdict": "MEDIUM"
                  },
                  "MailboxExists": {
                    "ConfidenceVerdict": "MEDIUM"
                  },
                  "IsRoleAddress": {
                    "ConfidenceVerdict": "LOW"
                  },
                  "IsDisposable": {
                    "ConfidenceVerdict": "LOW"
                  },
                  "IsRandomInput": {
                    "ConfidenceVerdict": "LOW"
                  }
                }
              }
            }
          }
```

### `GetEmailIdentity`

- Provides information about a specific identity, including the identity's verification status, sending authorization policies, its DKIM authentication status, and its custom Mail-From settings.
- HTTP: `GET /v2/email/identities/{EmailIdentity}` (success 200)
- CLI: `aws sesv2 get-email-identity`
- boto3: `get_email_identity` (client `sesv2`)
- IAM actions: `ses:GetEmailIdentity`

Request (`GetEmailIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The email identity. |

Response (`GetEmailIdentityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | body |  | The email identity type. Note: the `MANAGED_DOMAIN` identity type is not supported. |
| `FeedbackForwardingStatus` | boolean | body | model default `false` | The feedback forwarding configuration for the identity.<br>If the value is `true`, you receive email notifications when bounce or complaint events occur. These notifications are sent to the address that you specified in the `Return-Path` header of the original email.<br>You're required to have a method of tracking bounces and complaints. If you haven't set up another mechanism for receiving bounce or complaint notifications (for example, by setting up an event destination), you receive an email notification when these events occur (even if this setting is disabled). |
| `VerifiedForSendingStatus` | boolean | body | model default `false` | Specifies whether or not the identity is verified. You can only send email from verified email addresses or domains. For more information about verifying identities, see the [Amazon Pinpoint User Guide](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-email-manage-verify.html). |
| `DkimAttributes` | [DkimAttributes](shapes-1.md#dkimattributes) | body |  | An object that contains information about the DKIM attributes for the identity. |
| `MailFromAttributes` | [MailFromAttributes](shapes-1.md#mailfromattributes) | body |  | An object that contains information about the Mail-From attributes for the email identity. |
| `Policies` | map<string, string> | body |  | A map of policy names to policies. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body |  | An array of objects that define the tags (keys and values) that are associated with the email identity. |
| `ConfigurationSetName` | string | body |  | The configuration set used by default when sending from this identity. |
| `VerificationStatus` | [VerificationStatus](shapes-2.md#verificationstatus) | body |  | The verification status of the identity. The status can be one of the following:<br>- `PENDING` – The verification process was initiated, but Amazon SES hasn't yet been able to verify the identity.<br>- `SUCCESS` – The verification process completed successfully.<br>- `FAILED` – The verification process failed.<br>- `TEMPORARY_FAILURE` – A temporary issue is preventing Amazon SES from determining the verification status of the identity.<br>- `NOT_STARTED` – The verification process hasn't been initiated for the identity. |
| `VerificationInfo` | [VerificationInfo](shapes-2.md#verificationinfo) | body |  | An object that contains additional information about the verification status for the identity. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetEmailIdentityPolicies`

- Returns the requested sending authorization policies for the given identity (an email address or a domain). The policies are returned as a map of policy names to policy contents. You can retrieve a maximum of 20 policies at a time.<br>Note:<br>This API is for the identity owner only. If you have not verified the identity, this API will return an error.<br>Sending authorization is a feature that enables an identity owner to authorize other senders to use its identities. For information about using sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/sending-authorization.html).<br>You can execute this operation no more than once per second.
- HTTP: `GET /v2/email/identities/{EmailIdentity}/policies` (success 200)
- CLI: `aws sesv2 get-email-identity-policies`
- boto3: `get_email_identity_policies` (client `sesv2`)
- IAM actions: `ses:GetEmailIdentityPolicies`

Request (`GetEmailIdentityPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The email identity. |

Response (`GetEmailIdentityPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policies` | map<string, string> | body |  | A map of policy names to policies. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetEmailTemplate`

- Displays the template object (which includes the subject line, HTML part and text part) for the template you specify.<br>You can execute this operation no more than 50 times per second.
- HTTP: `GET /v2/email/templates/{TemplateName}` (success 200)
- CLI: `aws sesv2 get-email-template`
- boto3: `get_email_template` (client `sesv2`)
- IAM actions: `ses:GetEmailTemplate`

Request (`GetEmailTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateName` | string | uri | yes | length 1.. | The name of the template. |

Response (`GetEmailTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | body | length 1.. | The name of the template. |
| `TemplateContent` | [EmailTemplateContent](shapes-1.md#emailtemplatecontent) | body |  | The content of the email template, composed of a subject line, an HTML part, and a text-only part. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body |  | An array of objects that define the tags (keys and values) that are associated with the email template. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetExportJob`

- Provides information about an export job.<br>When the job status is `COMPLETED`, the response includes a pre-signed URL in `ExportDestination.S3Url` that you use to download the export file.
- HTTP: `GET /v2/email/export-jobs/{JobId}` (success 200)
- CLI: `aws sesv2 get-export-job`
- boto3: `get_export_job` (client `sesv2`)
- IAM actions: `ses:GetExportJob`

Request (`GetExportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobId` | string | uri | yes | length 1.. | The export job ID. |

Response (`GetExportJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body | length 1.. | The export job ID. |
| `ExportSourceType` | [ExportSourceType](shapes-1.md#exportsourcetype) | body |  | The type of source of the export job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | body |  | The status of the export job. |
| `ExportDestination` | [ExportDestination](shapes-1.md#exportdestination) | body |  | The destination of the export job. When `JobStatus` is `COMPLETED`, this object includes `S3Url`, a pre-signed URL that you use to download the export file. |
| `ExportDataSource` | [ExportDataSource](shapes-1.md#exportdatasource) | body |  | The data source of the export job. |
| `CreatedTimestamp` | timestamp | body |  | The timestamp of when the export job was created. |
| `CompletedTimestamp` | timestamp | body |  | The timestamp of when the export job was completed. |
| `FailureInfo` | [FailureInfo](shapes-1.md#failureinfo) | body |  | The failure details about an export job. |
| `Statistics` | [ExportStatistics](shapes-1.md#exportstatistics) | body |  | The statistics about the export job. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetImportJob`

- Provides information about an import job.
- HTTP: `GET /v2/email/import-jobs/{JobId}` (success 200)
- CLI: `aws sesv2 get-import-job`
- boto3: `get_import_job` (client `sesv2`)
- IAM actions: `ses:GetImportJob`

Request (`GetImportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobId` | string | uri | yes | length 1.. | The ID of the import job. |

Response (`GetImportJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body | length 1.. | A string that represents the import job ID. |
| `ImportDestination` | [ImportDestination](shapes-2.md#importdestination) | body |  | The destination of the import job. |
| `ImportDataSource` | [ImportDataSource](shapes-1.md#importdatasource) | body |  | The data source of the import job. |
| `FailureInfo` | [FailureInfo](shapes-1.md#failureinfo) | body |  | The failure details about an import job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | body |  | The status of the import job. |
| `CreatedTimestamp` | timestamp | body |  | The time stamp of when the import job was created. |
| `CompletedTimestamp` | timestamp | body |  | The time stamp of when the import job was completed. |
| `ProcessedRecordsCount` | integer | body |  | The current number of records processed. |
| `FailedRecordsCount` | integer | body |  | The number of records that failed processing because of invalid input or other reasons. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetMessageInsights`

- Provides information about a specific message, including the from address, the subject, the recipient address, email tags, as well as events associated with the message.<br>You can execute this operation no more than once per second.
- HTTP: `GET /v2/email/insights/{MessageId}` (success 200)
- CLI: `aws sesv2 get-message-insights`
- boto3: `get_message_insights` (client `sesv2`)
- IAM actions: `ses:GetMessageInsights`

Request (`GetMessageInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MessageId` | string | uri | yes |  | A `MessageId` is a unique identifier for a message, and is returned when sending emails through Amazon SES. |

Response (`GetMessageInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MessageId` | string | body |  | A unique identifier for the message. |
| `FromEmailAddress` | string | body | length 1..320; sensitive | The from address used to send the message. |
| `Subject` | string | body | length 1..998; sensitive | The subject line of the message. |
| `EmailTags` | list<[MessageTag](shapes-1.md#messagetag)> | body |  | A list of tags, in the form of name/value pairs, that were applied to the email you sent, along with Amazon SES [Auto-Tags](https://docs.aws.amazon.com/ses/latest/dg/monitor-using-event-publishing.html). |
| `Insights` | list<[EmailInsights](shapes-1.md#emailinsights)> | body |  | A set of insights associated with the message. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetMultiRegionEndpoint`

- Displays the multi-region endpoint (global-endpoint) configuration.<br>Only multi-region endpoints (global-endpoints) whose primary region is the AWS-Region where operation is executed can be displayed.
- HTTP: `GET /v2/email/multi-region-endpoints/{EndpointName}` (success 200)
- CLI: `aws sesv2 get-multi-region-endpoint`
- boto3: `get_multi_region_endpoint` (client `sesv2`)
- IAM actions: `ses:GetMultiRegionEndpoint`

Request (`GetMultiRegionEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EndpointName` | string | uri | yes | length 1..64; pattern `^[\w\-_]+$` | The name of the multi-region endpoint (global-endpoint). |

Response (`GetMultiRegionEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | body | length 1..64; pattern `^[\w\-_]+$` | The name of the multi-region endpoint (global-endpoint). |
| `EndpointId` | string | body |  | The ID of the multi-region endpoint (global-endpoint). |
| `Routes` | list<[Route](shapes-1.md#route)> | body |  | Contains routes information for the multi-region endpoint (global-endpoint). |
| `Status` | [Status](shapes-2.md#status) | body |  | The status of the multi-region endpoint (global-endpoint).<br>- `CREATING` – The resource is being provisioned.<br>- `READY` – The resource is ready to use.<br>- `FAILED` – The resource failed to be provisioned.<br>- `DELETING` – The resource is being deleted as requested. |
| `CreatedTimestamp` | timestamp | body |  | The time stamp of when the multi-region endpoint (global-endpoint) was created. |
| `LastUpdatedTimestamp` | timestamp | body |  | The time stamp of when the multi-region endpoint (global-endpoint) was last updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetReputationEntity`

- Retrieve information about a specific reputation entity, including its reputation management policy, customer-managed status, Amazon Web Services Amazon SES-managed status, and aggregate sending status.<br>Reputation entities represent resources in your Amazon SES account that have reputation tracking and management capabilities. The reputation impact reflects the highest impact reputation finding for the entity. Reputation findings can be retrieved using the `ListRecommendations` operation.
- HTTP: `GET /v2/email/reputation/entities/{ReputationEntityType}/{ReputationEntityReference}` (success 200)
- CLI: `aws sesv2 get-reputation-entity`
- boto3: `get_reputation_entity` (client `sesv2`)
- IAM actions: `ses:GetReputationEntity`

Request (`GetReputationEntityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReputationEntityReference` | string | uri | yes | length 1.. | The unique identifier for the reputation entity. For resource-type entities, this is the Amazon Resource Name (ARN) of the resource. |
| `ReputationEntityType` | [ReputationEntityType](shapes-1.md#reputationentitytype) | uri | yes |  | The type of reputation entity. Currently, only `RESOURCE` type entities are supported. |

Response (`GetReputationEntityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReputationEntity` | [ReputationEntity](shapes-2.md#reputationentity) | body |  | The reputation entity information, including status records, policy configuration, and reputation impact. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/sesv2/2019-09-27/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sesv2/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
