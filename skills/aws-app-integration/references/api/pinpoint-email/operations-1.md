---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pinpoint-email/service/2018-07-26/pinpoint-email-2018-07-26.json
---

# Amazon Pinpoint Email Service operations (pinpoint-email)

## Signature / Usage

Operations of `pinpoint-email` (sdkId `Pinpoint Email`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateConfigurationSet`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v1/email/configuration-sets HTTP/1.1
```

## Options / Props

### `CreateConfigurationSet`

- Create a configuration set. Configuration sets are groups of rules that you can apply to the emails you send using Amazon Pinpoint. You apply a configuration set to an email by including a reference to the configuration set in the headers of the email. When you apply a configuration set to an email, all of the rules in that configuration set are applied to the email.
- HTTP: `POST /v1/email/configuration-sets` (success 200)
- CLI: `aws pinpoint-email create-configuration-set`
- boto3: `create_configuration_set` (client `pinpoint-email`)
- IAM actions: `ses:CreateConfigurationSet`, `ses:TagResource`

Request (`CreateConfigurationSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | body | yes |  | The name of the configuration set. |
| `TrackingOptions` | [TrackingOptions](shapes-1.md#trackingoptions) | body | no |  | An object that defines the open and click tracking options for emails that you send using the configuration set. |
| `DeliveryOptions` | [DeliveryOptions](shapes-1.md#deliveryoptions) | body | no |  | An object that defines the dedicated IP pool that is used to send emails that you send using the configuration set. |
| `ReputationOptions` | [ReputationOptions](shapes-1.md#reputationoptions) | body | no |  | An object that defines whether or not Amazon Pinpoint collects reputation metrics for the emails that you send that use the configuration set. |
| `SendingOptions` | [SendingOptions](shapes-1.md#sendingoptions) | body | no |  | An object that defines whether or not Amazon Pinpoint can send email that you send using the configuration set. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | An array of objects that define the tags (keys and values) that you want to associate with the configuration set. |

Response (`CreateConfigurationSetResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateConfigurationSetEventDestination`

- Create an event destination. In Amazon Pinpoint, events include message sends, deliveries, opens, clicks, bounces, and complaints. Event destinations are places that you can send information about these events to. For example, you can send event data to Amazon SNS to receive notifications when you receive bounces or complaints, or you can use Amazon Kinesis Data Firehose to stream data to Amazon S3 for long-term storage.<br>A single configuration set can include more than one event destination.
- HTTP: `POST /v1/email/configuration-sets/{ConfigurationSetName}/event-destinations` (success 200)
- CLI: `aws pinpoint-email create-configuration-set-event-destination`
- boto3: `create_configuration_set_event_destination` (client `pinpoint-email`)
- IAM actions: `ses:CreateConfigurationSetEventDestination`, `iam:PassRole`

Request (`CreateConfigurationSetEventDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that you want to add an event destination to. |
| `EventDestinationName` | string | body | yes |  | A name that identifies the event destination within the configuration set. |
| `EventDestination` | [EventDestinationDefinition](shapes-1.md#eventdestinationdefinition) | body | yes |  | An object that defines the event destination. |

Response (`CreateConfigurationSetEventDestinationResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateDedicatedIpPool`

- Create a new pool of dedicated IP addresses. A pool can include one or more dedicated IP addresses that are associated with your Amazon Pinpoint account. You can associate a pool with a configuration set. When you send an email that uses that configuration set, Amazon Pinpoint sends it using only the IP addresses in the associated pool.
- HTTP: `POST /v1/email/dedicated-ip-pools` (success 200)
- CLI: `aws pinpoint-email create-dedicated-ip-pool`
- boto3: `create_dedicated_ip_pool` (client `pinpoint-email`)
- IAM actions: `ses:CreateDedicatedIpPool`, `ses:TagResource`

Request (`CreateDedicatedIpPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PoolName` | string | body | yes |  | The name of the dedicated IP pool. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | An object that defines the tags (keys and values) that you want to associate with the pool. |

Response (`CreateDedicatedIpPoolResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateDeliverabilityTestReport`

- Create a new predictive inbox placement test. Predictive inbox placement tests can help you predict how your messages will be handled by various email providers around the world. When you perform a predictive inbox placement test, you provide a sample message that contains the content that you plan to send to your customers. Amazon Pinpoint then sends that message to special email addresses spread across several major email providers. After about 24 hours, the test is complete, and you can use the `GetDeliverabilityTestReport` operation to view the results of the test.
- HTTP: `POST /v1/email/deliverability-dashboard/test` (success 200)
- CLI: `aws pinpoint-email create-deliverability-test-report`
- boto3: `create_deliverability_test_report` (client `pinpoint-email`)
- IAM actions: `ses:CreateDeliverabilityTestReport`, `ses:TagResource`

Request (`CreateDeliverabilityTestReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReportName` | string | body | no |  | A unique name that helps you to identify the predictive inbox placement test when you retrieve the results. |
| `FromEmailAddress` | string | body | yes |  | The email address that the predictive inbox placement test email was sent from. |
| `Content` | [EmailContent](shapes-1.md#emailcontent) | body | yes |  | The HTML body of the message that you sent when you performed the predictive inbox placement test. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | An array of objects that define the tags (keys and values) that you want to associate with the predictive inbox placement test. |

Response (`CreateDeliverabilityTestReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReportId` | string | body |  | A unique string that identifies the predictive inbox placement test. |
| `DeliverabilityTestStatus` | [DeliverabilityTestStatus](shapes-1.md#deliverabilityteststatus) | body |  | The status of the predictive inbox placement test. If the status is `IN_PROGRESS`, then the predictive inbox placement test is currently running. Predictive inbox placement tests are usually complete within 24 hours of creating the test. If the status is `COMPLETE`, then the test is finished, and you can use the `GetDeliverabilityTestReport` to view the results of the test. |

Errors: [`AccountSuspendedException`](shapes-1.md#accountsuspendedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MailFromDomainNotVerifiedException`](shapes-1.md#mailfromdomainnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected), [`NotFoundException`](shapes-1.md#notfoundexception), [`SendingPausedException`](shapes-1.md#sendingpausedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateEmailIdentity`

- Verifies an email identity for use with Amazon Pinpoint. In Amazon Pinpoint, an identity is an email address or domain that you use when you send email. Before you can use an identity to send email with Amazon Pinpoint, you first have to verify it. By verifying an address, you demonstrate that you're the owner of the address, and that you've given Amazon Pinpoint permission to send email from the address.<br>When you verify an email address, Amazon Pinpoint sends an email to the address. Your email address is verified as soon as you follow the link in the verification email.<br>When you verify a domain, this operation provides a set of DKIM tokens, which you can convert into CNAME tokens. You add these CNAME tokens to the DNS configuration for your domain. Your domain is verified when Amazon Pinpoint detects these records in the DNS configuration for your domain. It usually takes around 72 hours to complete the domain verification process.
- HTTP: `POST /v1/email/identities` (success 200)
- CLI: `aws pinpoint-email create-email-identity`
- boto3: `create_email_identity` (client `pinpoint-email`)
- IAM actions: `ses:CreateEmailIdentity`, `ses:TagResource`

Request (`CreateEmailIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | body | yes |  | The email address or domain that you want to verify. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | An array of objects that define the tags (keys and values) that you want to associate with the email identity. |

Response (`CreateEmailIdentityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | body |  | The email identity type. |
| `VerifiedForSendingStatus` | boolean | body | model default `false` | Specifies whether or not the identity is verified. In Amazon Pinpoint, you can only send email from verified email addresses or domains. For more information about verifying identities, see the [Amazon Pinpoint User Guide](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-email-manage-verify.html). |
| `DkimAttributes` | [DkimAttributes](shapes-1.md#dkimattributes) | body |  | An object that contains information about the DKIM attributes for the identity. This object includes the tokens that you use to create the CNAME records that are required to complete the DKIM verification process. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteConfigurationSet`

- Delete an existing configuration set.<br>In Amazon Pinpoint, configuration sets are groups of rules that you can apply to the emails you send. You apply a configuration set to an email by including a reference to the configuration set in the headers of the email. When you apply a configuration set to an email, all of the rules in that configuration set are applied to the email.
- HTTP: `DELETE /v1/email/configuration-sets/{ConfigurationSetName}` (success 200)
- CLI: `aws pinpoint-email delete-configuration-set`
- boto3: `delete_configuration_set` (client `pinpoint-email`)
- IAM actions: `ses:DeleteConfigurationSet`

Request (`DeleteConfigurationSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that you want to delete. |

Response (`DeleteConfigurationSetResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteConfigurationSetEventDestination`

- Delete an event destination.<br>In Amazon Pinpoint, events include message sends, deliveries, opens, clicks, bounces, and complaints. Event destinations are places that you can send information about these events to. For example, you can send event data to Amazon SNS to receive notifications when you receive bounces or complaints, or you can use Amazon Kinesis Data Firehose to stream data to Amazon S3 for long-term storage.
- HTTP: `DELETE /v1/email/configuration-sets/{ConfigurationSetName}/event-destinations/{EventDestinationName}` (success 200)
- CLI: `aws pinpoint-email delete-configuration-set-event-destination`
- boto3: `delete_configuration_set_event_destination` (client `pinpoint-email`)
- IAM actions: `ses:DeleteConfigurationSetEventDestination`

Request (`DeleteConfigurationSetEventDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that contains the event destination that you want to delete. |
| `EventDestinationName` | string | uri | yes |  | The name of the event destination that you want to delete. |

Response (`DeleteConfigurationSetEventDestinationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteDedicatedIpPool`

- Delete a dedicated IP pool.
- HTTP: `DELETE /v1/email/dedicated-ip-pools/{PoolName}` (success 200)
- CLI: `aws pinpoint-email delete-dedicated-ip-pool`
- boto3: `delete_dedicated_ip_pool` (client `pinpoint-email`)
- IAM actions: `ses:DeleteDedicatedIpPool`

Request (`DeleteDedicatedIpPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PoolName` | string | uri | yes |  | The name of the dedicated IP pool that you want to delete. |

Response (`DeleteDedicatedIpPoolResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteEmailIdentity`

- Deletes an email identity that you previously verified for use with Amazon Pinpoint. An identity can be either an email address or a domain name.
- HTTP: `DELETE /v1/email/identities/{EmailIdentity}` (success 200)
- CLI: `aws pinpoint-email delete-email-identity`
- boto3: `delete_email_identity` (client `pinpoint-email`)
- IAM actions: `ses:DeleteEmailIdentity`

Request (`DeleteEmailIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes |  | The identity (that is, the email address or domain) that you want to delete from your Amazon Pinpoint account. |

Response (`DeleteEmailIdentityResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetAccount`

- Obtain information about the email-sending status and capabilities of your Amazon Pinpoint account in the current AWS Region.
- HTTP: `GET /v1/email/account` (success 200)
- CLI: `aws pinpoint-email get-account`
- boto3: `get_account` (client `pinpoint-email`)
- IAM actions: `ses:GetAccount`

Request (`GetAccountRequest`):

(no members)

Response (`GetAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SendQuota` | [SendQuota](shapes-1.md#sendquota) | body |  | An object that contains information about the per-day and per-second sending limits for your Amazon Pinpoint account in the current AWS Region. |
| `SendingEnabled` | boolean | body | model default `false` | Indicates whether or not email sending is enabled for your Amazon Pinpoint account in the current AWS Region. |
| `DedicatedIpAutoWarmupEnabled` | boolean | body | model default `false` | Indicates whether or not the automatic warm-up feature is enabled for dedicated IP addresses that are associated with your account. |
| `EnforcementStatus` | string | body |  | The reputation status of your Amazon Pinpoint account. The status can be one of the following:<br>- `HEALTHY` – There are no reputation-related issues that currently impact your account.<br>- `PROBATION` – We've identified some issues with your Amazon Pinpoint account. We're placing your account under review while you work on correcting these issues.<br>- `SHUTDOWN` – Your account's ability to send email is currently paused because of an issue with the email sent from your account. When you correct the issue, you can contact us and request that your account's ability to send email is resumed. |
| `ProductionAccessEnabled` | boolean | body | model default `false` | Indicates whether or not your account has production access in the current AWS Region.<br>If the value is `false`, then your account is in the sandbox. When your account is in the sandbox, you can only send email to verified identities. Additionally, the maximum number of emails you can send in a 24-hour period (your sending quota) is 200, and the maximum number of emails you can send per second (your maximum sending rate) is 1.<br>If the value is `true`, then your account has production access. When your account has production access, you can send email to any address. The sending quota and maximum sending rate for your account vary based on your specific use case. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetBlacklistReports`

- Retrieve a list of the blacklists that your dedicated IP addresses appear on.
- HTTP: `GET /v1/email/deliverability-dashboard/blacklist-report` (success 200)
- CLI: `aws pinpoint-email get-blacklist-reports`
- boto3: `get_blacklist_reports` (client `pinpoint-email`)
- IAM actions: `ses:GetBlacklistReports`

Request (`GetBlacklistReportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BlacklistItemNames` | list<string> | query `BlacklistItemNames` | yes |  | A list of IP addresses that you want to retrieve blacklist information about. You can only specify the dedicated IP addresses that you use to send email using Amazon Pinpoint or Amazon SES. |

Response (`GetBlacklistReportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BlacklistReport` | map<string, list<[BlacklistEntry](shapes-1.md#blacklistentry)>> | body |  | An object that contains information about a blacklist that one of your dedicated IP addresses appears on. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetConfigurationSet`

- Get information about an existing configuration set, including the dedicated IP pool that it's associated with, whether or not it's enabled for sending email, and more.<br>In Amazon Pinpoint, configuration sets are groups of rules that you can apply to the emails you send. You apply a configuration set to an email by including a reference to the configuration set in the headers of the email. When you apply a configuration set to an email, all of the rules in that configuration set are applied to the email.
- HTTP: `GET /v1/email/configuration-sets/{ConfigurationSetName}` (success 200)
- CLI: `aws pinpoint-email get-configuration-set`
- boto3: `get_configuration_set` (client `pinpoint-email`)
- IAM actions: `ses:GetConfigurationSet`

Request (`GetConfigurationSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that you want to obtain more information about. |

Response (`GetConfigurationSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSetName` | string | body |  | The name of the configuration set. |
| `TrackingOptions` | [TrackingOptions](shapes-1.md#trackingoptions) | body |  | An object that defines the open and click tracking options for emails that you send using the configuration set. |
| `DeliveryOptions` | [DeliveryOptions](shapes-1.md#deliveryoptions) | body |  | An object that defines the dedicated IP pool that is used to send emails that you send using the configuration set. |
| `ReputationOptions` | [ReputationOptions](shapes-1.md#reputationoptions) | body |  | An object that defines whether or not Amazon Pinpoint collects reputation metrics for the emails that you send that use the configuration set. |
| `SendingOptions` | [SendingOptions](shapes-1.md#sendingoptions) | body |  | An object that defines whether or not Amazon Pinpoint can send email that you send using the configuration set. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | An array of objects that define the tags (keys and values) that are associated with the configuration set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetConfigurationSetEventDestinations`

- Retrieve a list of event destinations that are associated with a configuration set.<br>In Amazon Pinpoint, events include message sends, deliveries, opens, clicks, bounces, and complaints. Event destinations are places that you can send information about these events to. For example, you can send event data to Amazon SNS to receive notifications when you receive bounces or complaints, or you can use Amazon Kinesis Data Firehose to stream data to Amazon S3 for long-term storage.
- HTTP: `GET /v1/email/configuration-sets/{ConfigurationSetName}/event-destinations` (success 200)
- CLI: `aws pinpoint-email get-configuration-set-event-destinations`
- boto3: `get_configuration_set_event_destinations` (client `pinpoint-email`)
- IAM actions: `ses:GetConfigurationSetEventDestinations`

Request (`GetConfigurationSetEventDestinationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that contains the event destination. |

Response (`GetConfigurationSetEventDestinationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventDestinations` | list<[EventDestination](shapes-1.md#eventdestination)> | body |  | An array that includes all of the events destinations that have been configured for the configuration set. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetDedicatedIp`

- Get information about a dedicated IP address, including the name of the dedicated IP pool that it's associated with, as well information about the automatic warm-up process for the address.
- HTTP: `GET /v1/email/dedicated-ips/{Ip}` (success 200)
- CLI: `aws pinpoint-email get-dedicated-ip`
- boto3: `get_dedicated_ip` (client `pinpoint-email`)
- IAM actions: `ses:GetDedicatedIp`

Request (`GetDedicatedIpRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Ip` | string | uri | yes |  | The IP address that you want to obtain more information about. The value you specify has to be a dedicated IP address that's assocaited with your Amazon Pinpoint account. |

Response (`GetDedicatedIpResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DedicatedIp` | [DedicatedIp](shapes-1.md#dedicatedip) | body |  | An object that contains information about a dedicated IP address. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetDedicatedIps`

- List the dedicated IP addresses that are associated with your Amazon Pinpoint account.
- HTTP: `GET /v1/email/dedicated-ips` (success 200)
- CLI: `aws pinpoint-email get-dedicated-ips`
- boto3: `get_dedicated_ips` (client `pinpoint-email`)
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
| `DedicatedIps` | list<[DedicatedIp](shapes-1.md#dedicatedip)> | body |  | A list of dedicated IP addresses that are reserved for use by your Amazon Pinpoint account. |
| `NextToken` | string | body |  | A token that indicates that there are additional dedicated IP addresses to list. To view additional addresses, issue another request to `GetDedicatedIps`, passing this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetDeliverabilityDashboardOptions`

- Retrieve information about the status of the Deliverability dashboard for your Amazon Pinpoint account. When the Deliverability dashboard is enabled, you gain access to reputation, deliverability, and other metrics for the domains that you use to send email using Amazon Pinpoint. You also gain the ability to perform predictive inbox placement tests.<br>When you use the Deliverability dashboard, you pay a monthly subscription charge, in addition to any other fees that you accrue by using Amazon Pinpoint. For more information about the features and cost of a Deliverability dashboard subscription, see [Amazon Pinpoint Pricing](http://aws.amazon.com/pinpoint/pricing/).
- HTTP: `GET /v1/email/deliverability-dashboard` (success 200)
- CLI: `aws pinpoint-email get-deliverability-dashboard-options`
- boto3: `get_deliverability_dashboard_options` (client `pinpoint-email`)
- IAM actions: `ses:GetDeliverabilityDashboardOptions`

Request (`GetDeliverabilityDashboardOptionsRequest`):

(no members)

Response (`GetDeliverabilityDashboardOptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DashboardEnabled` | boolean | body | model default `false` | Specifies whether the Deliverability dashboard is enabled for your Amazon Pinpoint account. If this value is `true`, the dashboard is enabled. |
| `SubscriptionExpiryDate` | timestamp | body |  | The date, in Unix time format, when your current subscription to the Deliverability dashboard is scheduled to expire, if your subscription is scheduled to expire at the end of the current calendar month. This value is null if you have an active subscription that isn’t due to expire at the end of the month. |
| `AccountStatus` | [DeliverabilityDashboardAccountStatus](shapes-1.md#deliverabilitydashboardaccountstatus) | body |  | The current status of your Deliverability dashboard subscription. If this value is `PENDING_EXPIRATION`, your subscription is scheduled to expire at the end of the current calendar month. |
| `ActiveSubscribedDomains` | list<[DomainDeliverabilityTrackingOption](shapes-1.md#domaindeliverabilitytrackingoption)> | body |  | An array of objects, one for each verified domain that you use to send email and currently has an active Deliverability dashboard subscription that isn’t scheduled to expire at the end of the current calendar month. |
| `PendingExpirationSubscribedDomains` | list<[DomainDeliverabilityTrackingOption](shapes-1.md#domaindeliverabilitytrackingoption)> | body |  | An array of objects, one for each verified domain that you use to send email and currently has an active Deliverability dashboard subscription that's scheduled to expire at the end of the current calendar month. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetDeliverabilityTestReport`

- Retrieve the results of a predictive inbox placement test.
- HTTP: `GET /v1/email/deliverability-dashboard/test-reports/{ReportId}` (success 200)
- CLI: `aws pinpoint-email get-deliverability-test-report`
- boto3: `get_deliverability_test_report` (client `pinpoint-email`)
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
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | An array of objects that define the tags (keys and values) that are associated with the predictive inbox placement test. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetDomainDeliverabilityCampaign`

- Retrieve all the deliverability data for a specific campaign. This data is available for a campaign only if the campaign sent email by using a domain that the Deliverability dashboard is enabled for (`PutDeliverabilityDashboardOption` operation).
- HTTP: `GET /v1/email/deliverability-dashboard/campaigns/{CampaignId}` (success 200)
- CLI: `aws pinpoint-email get-domain-deliverability-campaign`
- boto3: `get_domain_deliverability_campaign` (client `pinpoint-email`)
- IAM actions: `ses:GetDomainDeliverabilityCampaign`

Request (`GetDomainDeliverabilityCampaignRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CampaignId` | string | uri | yes |  | The unique identifier for the campaign. Amazon Pinpoint automatically generates and assigns this identifier to a campaign. This value is not the same as the campaign identifier that Amazon Pinpoint assigns to campaigns that you create and manage by using the Amazon Pinpoint API or the Amazon Pinpoint console. |

Response (`GetDomainDeliverabilityCampaignResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainDeliverabilityCampaign` | [DomainDeliverabilityCampaign](shapes-1.md#domaindeliverabilitycampaign) | body |  | An object that contains the deliverability data for the campaign. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetDomainStatisticsReport`

- Retrieve inbox placement and engagement rates for the domains that you use to send email.
- HTTP: `GET /v1/email/deliverability-dashboard/statistics-report/{Domain}` (success 200)
- CLI: `aws pinpoint-email get-domain-statistics-report`
- boto3: `get_domain_statistics_report` (client `pinpoint-email`)
- IAM actions: `ses:GetDomainStatisticsReport`

Request (`GetDomainStatisticsReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Domain` | string | uri | yes |  | The domain that you want to obtain deliverability metrics for. |
| `StartDate` | timestamp | query `StartDate` | yes |  | The first day (in Unix time) that you want to obtain domain deliverability metrics for. |
| `EndDate` | timestamp | query `EndDate` | yes |  | The last day (in Unix time) that you want to obtain domain deliverability metrics for. The `EndDate` that you specify has to be less than or equal to 30 days after the `StartDate`. |

Response (`GetDomainStatisticsReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OverallVolume` | [OverallVolume](shapes-1.md#overallvolume) | body |  | An object that contains deliverability metrics for the domain that you specified. The data in this object is a summary of all of the data that was collected from the `StartDate` to the `EndDate`. |
| `DailyVolumes` | list<[DailyVolume](shapes-1.md#dailyvolume)> | body |  | An object that contains deliverability metrics for the domain that you specified. This object contains data for each day, starting on the `StartDate` and ending on the `EndDate`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetEmailIdentity`

- Provides information about a specific identity associated with your Amazon Pinpoint account, including the identity's verification status, its DKIM authentication status, and its custom Mail-From settings.
- HTTP: `GET /v1/email/identities/{EmailIdentity}` (success 200)
- CLI: `aws pinpoint-email get-email-identity`
- boto3: `get_email_identity` (client `pinpoint-email`)
- IAM actions: `ses:GetEmailIdentity`

Request (`GetEmailIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes |  | The email identity that you want to retrieve details for. |

Response (`GetEmailIdentityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | body |  | The email identity type. |
| `FeedbackForwardingStatus` | boolean | body | model default `false` | The feedback forwarding configuration for the identity.<br>If the value is `true`, Amazon Pinpoint sends you email notifications when bounce or complaint events occur. Amazon Pinpoint sends this notification to the address that you specified in the Return-Path header of the original email.<br>When you set this value to `false`, Amazon Pinpoint sends notifications through other mechanisms, such as by notifying an Amazon SNS topic or another event destination. You're required to have a method of tracking bounces and complaints. If you haven't set up another mechanism for receiving bounce or complaint notifications, Amazon Pinpoint sends an email notification when these events occur (even if this setting is disabled). |
| `VerifiedForSendingStatus` | boolean | body | model default `false` | Specifies whether or not the identity is verified. In Amazon Pinpoint, you can only send email from verified email addresses or domains. For more information about verifying identities, see the [Amazon Pinpoint User Guide](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-email-manage-verify.html). |
| `DkimAttributes` | [DkimAttributes](shapes-1.md#dkimattributes) | body |  | An object that contains information about the DKIM attributes for the identity. This object includes the tokens that you use to create the CNAME records that are required to complete the DKIM verification process. |
| `MailFromAttributes` | [MailFromAttributes](shapes-1.md#mailfromattributes) | body |  | An object that contains information about the Mail-From attributes for the email identity. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | An array of objects that define the tags (keys and values) that are associated with the email identity. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListConfigurationSets`

- List all of the configuration sets associated with your Amazon Pinpoint account in the current region.<br>In Amazon Pinpoint, configuration sets are groups of rules that you can apply to the emails you send. You apply a configuration set to an email by including a reference to the configuration set in the headers of the email. When you apply a configuration set to an email, all of the rules in that configuration set are applied to the email.
- HTTP: `GET /v1/email/configuration-sets` (success 200)
- CLI: `aws pinpoint-email list-configuration-sets`
- boto3: `list_configuration_sets` (client `pinpoint-email`)
- IAM actions: `ses:ListConfigurationSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListConfigurationSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | A token returned from a previous call to `ListConfigurationSets` to indicate the position in the list of configuration sets. |
| `PageSize` | integer | query `PageSize` | no |  | The number of results to show in a single call to `ListConfigurationSets`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results. |

Response (`ListConfigurationSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSets` | list<string> | body |  | An array that contains all of the configuration sets in your Amazon Pinpoint account in the current AWS Region. |
| `NextToken` | string | body |  | A token that indicates that there are additional configuration sets to list. To view additional configuration sets, issue another request to `ListConfigurationSets`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListDedicatedIpPools`

- List all of the dedicated IP pools that exist in your Amazon Pinpoint account in the current AWS Region.
- HTTP: `GET /v1/email/dedicated-ip-pools` (success 200)
- CLI: `aws pinpoint-email list-dedicated-ip-pools`
- boto3: `list_dedicated_ip_pools` (client `pinpoint-email`)
- IAM actions: `ses:ListDedicatedIpPools`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListDedicatedIpPoolsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | A token returned from a previous call to `ListDedicatedIpPools` to indicate the position in the list of dedicated IP pools. |
| `PageSize` | integer | query `PageSize` | no |  | The number of results to show in a single call to `ListDedicatedIpPools`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results. |

Response (`ListDedicatedIpPoolsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DedicatedIpPools` | list<string> | body |  | A list of all of the dedicated IP pools that are associated with your Amazon Pinpoint account. |
| `NextToken` | string | body |  | A token that indicates that there are additional IP pools to list. To view additional IP pools, issue another request to `ListDedicatedIpPools`, passing this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListDeliverabilityTestReports`

- Show a list of the predictive inbox placement tests that you've performed, regardless of their statuses. For predictive inbox placement tests that are complete, you can use the `GetDeliverabilityTestReport` operation to view the results.
- HTTP: `GET /v1/email/deliverability-dashboard/test-reports` (success 200)
- CLI: `aws pinpoint-email list-deliverability-test-reports`
- boto3: `list_deliverability_test_reports` (client `pinpoint-email`)
- IAM actions: `ses:ListDeliverabilityTestReports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListDeliverabilityTestReportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | A token returned from a previous call to `ListDeliverabilityTestReports` to indicate the position in the list of predictive inbox placement tests. |
| `PageSize` | integer | query `PageSize` | no |  | The number of results to show in a single call to `ListDeliverabilityTestReports`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results.<br>The value you specify has to be at least 0, and can be no more than 1000. |

Response (`ListDeliverabilityTestReportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeliverabilityTestReports` | list<[DeliverabilityTestReport](shapes-1.md#deliverabilitytestreport)> | body |  | An object that contains a lists of predictive inbox placement tests that you've performed. |
| `NextToken` | string | body |  | A token that indicates that there are additional predictive inbox placement tests to list. To view additional predictive inbox placement tests, issue another request to `ListDeliverabilityTestReports`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListDomainDeliverabilityCampaigns`

- Retrieve deliverability data for all the campaigns that used a specific domain to send email during a specified time range. This data is available for a domain only if you enabled the Deliverability dashboard (`PutDeliverabilityDashboardOption` operation) for the domain.
- HTTP: `GET /v1/email/deliverability-dashboard/domains/{SubscribedDomain}/campaigns` (success 200)
- CLI: `aws pinpoint-email list-domain-deliverability-campaigns`
- boto3: `list_domain_deliverability_campaigns` (client `pinpoint-email`)
- IAM actions: `ses:ListDomainDeliverabilityCampaigns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListDomainDeliverabilityCampaignsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartDate` | timestamp | query `StartDate` | yes |  | The first day, in Unix time format, that you want to obtain deliverability data for. |
| `EndDate` | timestamp | query `EndDate` | yes |  | The last day, in Unix time format, that you want to obtain deliverability data for. This value has to be less than or equal to 30 days after the value of the `StartDate` parameter. |
| `SubscribedDomain` | string | uri | yes |  | The domain to obtain deliverability data for. |
| `NextToken` | string | query `NextToken` | no |  | A token that’s returned from a previous call to the `ListDomainDeliverabilityCampaigns` operation. This token indicates the position of a campaign in the list of campaigns. |
| `PageSize` | integer | query `PageSize` | no |  | The maximum number of results to include in response to a single call to the `ListDomainDeliverabilityCampaigns` operation. If the number of results is larger than the number that you specify in this parameter, the response includes a `NextToken` element, which you can use to obtain additional results. |

Response (`ListDomainDeliverabilityCampaignsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainDeliverabilityCampaigns` | list<[DomainDeliverabilityCampaign](shapes-1.md#domaindeliverabilitycampaign)> | body |  | An array of responses, one for each campaign that used the domain to send email during the specified time range. |
| `NextToken` | string | body |  | A token that’s returned from a previous call to the `ListDomainDeliverabilityCampaigns` operation. This token indicates the position of the campaign in the list of campaigns. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListEmailIdentities`

- Returns a list of all of the email identities that are associated with your Amazon Pinpoint account. An identity can be either an email address or a domain. This operation returns identities that are verified as well as those that aren't.
- HTTP: `GET /v1/email/identities` (success 200)
- CLI: `aws pinpoint-email list-email-identities`
- boto3: `list_email_identities` (client `pinpoint-email`)
- IAM actions: `ses:ListEmailIdentities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListEmailIdentitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | A token returned from a previous call to `ListEmailIdentities` to indicate the position in the list of identities. |
| `PageSize` | integer | query `PageSize` | no |  | The number of results to show in a single call to `ListEmailIdentities`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results.<br>The value you specify has to be at least 0, and can be no more than 1000. |

Response (`ListEmailIdentitiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EmailIdentities` | list<[IdentityInfo](shapes-1.md#identityinfo)> | body |  | An array that includes all of the identities associated with your Amazon Pinpoint account. |
| `NextToken` | string | body |  | A token that indicates that there are additional configuration sets to list. To view additional configuration sets, issue another request to `ListEmailIdentities`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTagsForResource`

- Retrieve a list of the tags (keys and values) that are associated with a specified resource. A tag is a label that you optionally define and associate with a resource in Amazon Pinpoint. Each tag consists of a required tag key and an optional associated tag value. A tag key is a general label that acts as a category for more specific tag values. A tag value acts as a descriptor within a tag key.
- HTTP: `GET /v1/email/tags` (success 200)
- CLI: `aws pinpoint-email list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `pinpoint-email`)
- IAM actions: `ses:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | query `ResourceArn` | yes |  | The Amazon Resource Name (ARN) of the resource that you want to retrieve tag information for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | An array that lists all the tags that are associated with the resource. Each tag consists of a required tag key (`Key`) and an associated tag value (`Value`) |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutAccountDedicatedIpWarmupAttributes`

- Enable or disable the automatic warm-up feature for dedicated IP addresses.
- HTTP: `PUT /v1/email/account/dedicated-ips/warmup` (success 200)
- CLI: `aws pinpoint-email put-account-dedicated-ip-warmup-attributes`
- boto3: `put_account_dedicated_ip_warmup_attributes` (client `pinpoint-email`)
- IAM actions: `ses:PutAccountDedicatedIpWarmupAttributes`

Request (`PutAccountDedicatedIpWarmupAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AutoWarmupEnabled` | boolean | body | no | model default `false` | Enables or disables the automatic warm-up feature for dedicated IP addresses that are associated with your Amazon Pinpoint account in the current AWS Region. Set to `true` to enable the automatic warm-up feature, or set to `false` to disable it. |

Response (`PutAccountDedicatedIpWarmupAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutAccountSendingAttributes`

- Enable or disable the ability of your account to send email.
- HTTP: `PUT /v1/email/account/sending` (success 200)
- CLI: `aws pinpoint-email put-account-sending-attributes`
- boto3: `put_account_sending_attributes` (client `pinpoint-email`)
- IAM actions: `ses:PutAccountSendingAttributes`

Request (`PutAccountSendingAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SendingEnabled` | boolean | body | no | model default `false` | Enables or disables your account's ability to send email. Set to `true` to enable email sending, or set to `false` to disable email sending.<br>Note:<br>If AWS paused your account's ability to send email, you can't use this operation to resume your account's ability to send email. |

Response (`PutAccountSendingAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutConfigurationSetDeliveryOptions`

- Associate a configuration set with a dedicated IP pool. You can use dedicated IP pools to create groups of dedicated IP addresses for sending specific types of email.
- HTTP: `PUT /v1/email/configuration-sets/{ConfigurationSetName}/delivery-options` (success 200)
- CLI: `aws pinpoint-email put-configuration-set-delivery-options`
- boto3: `put_configuration_set_delivery_options` (client `pinpoint-email`)
- IAM actions: `ses:PutConfigurationSetDeliveryOptions`

Request (`PutConfigurationSetDeliveryOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that you want to associate with a dedicated IP pool. |
| `TlsPolicy` | [TlsPolicy](shapes-1.md#tlspolicy) | body | no |  | Specifies whether messages that use the configuration set are required to use Transport Layer Security (TLS). If the value is `Require`, messages are only delivered if a TLS connection can be established. If the value is `Optional`, messages can be delivered in plain text if a TLS connection can't be established. |
| `SendingPoolName` | string | body | no |  | The name of the dedicated IP pool that you want to associate with the configuration set. |

Response (`PutConfigurationSetDeliveryOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutConfigurationSetReputationOptions`

- Enable or disable collection of reputation metrics for emails that you send using a particular configuration set in a specific AWS Region.
- HTTP: `PUT /v1/email/configuration-sets/{ConfigurationSetName}/reputation-options` (success 200)
- CLI: `aws pinpoint-email put-configuration-set-reputation-options`
- boto3: `put_configuration_set_reputation_options` (client `pinpoint-email`)
- IAM actions: `ses:PutConfigurationSetReputationOptions`

Request (`PutConfigurationSetReputationOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that you want to enable or disable reputation metric tracking for. |
| `ReputationMetricsEnabled` | boolean | body | no | model default `false` | If `true`, tracking of reputation metrics is enabled for the configuration set. If `false`, tracking of reputation metrics is disabled for the configuration set. |

Response (`PutConfigurationSetReputationOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutConfigurationSetSendingOptions`

- Enable or disable email sending for messages that use a particular configuration set in a specific AWS Region.
- HTTP: `PUT /v1/email/configuration-sets/{ConfigurationSetName}/sending` (success 200)
- CLI: `aws pinpoint-email put-configuration-set-sending-options`
- boto3: `put_configuration_set_sending_options` (client `pinpoint-email`)
- IAM actions: `ses:PutConfigurationSetSendingOptions`

Request (`PutConfigurationSetSendingOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that you want to enable or disable email sending for. |
| `SendingEnabled` | boolean | body | no | model default `false` | If `true`, email sending is enabled for the configuration set. If `false`, email sending is disabled for the configuration set. |

Response (`PutConfigurationSetSendingOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutConfigurationSetTrackingOptions`

- Specify a custom domain to use for open and click tracking elements in email that you send using Amazon Pinpoint.
- HTTP: `PUT /v1/email/configuration-sets/{ConfigurationSetName}/tracking-options` (success 200)
- CLI: `aws pinpoint-email put-configuration-set-tracking-options`
- boto3: `put_configuration_set_tracking_options` (client `pinpoint-email`)
- IAM actions: `ses:PutConfigurationSetTrackingOptions`

Request (`PutConfigurationSetTrackingOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that you want to add a custom tracking domain to. |
| `CustomRedirectDomain` | string | body | no |  | The domain that you want to use to track open and click events. |

Response (`PutConfigurationSetTrackingOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutDedicatedIpInPool`

- Move a dedicated IP address to an existing dedicated IP pool.<br>Note:<br>The dedicated IP address that you specify must already exist, and must be associated with your Amazon Pinpoint account.<br>The dedicated IP pool you specify must already exist. You can create a new pool by using the `CreateDedicatedIpPool` operation.
- HTTP: `PUT /v1/email/dedicated-ips/{Ip}/pool` (success 200)
- CLI: `aws pinpoint-email put-dedicated-ip-in-pool`
- boto3: `put_dedicated_ip_in_pool` (client `pinpoint-email`)
- IAM actions: `ses:PutDedicatedIpInPool`

Request (`PutDedicatedIpInPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Ip` | string | uri | yes |  | The IP address that you want to move to the dedicated IP pool. The value you specify has to be a dedicated IP address that's associated with your Amazon Pinpoint account. |
| `DestinationPoolName` | string | body | yes |  | The name of the IP pool that you want to add the dedicated IP address to. You have to specify an IP pool that already exists. |

Response (`PutDedicatedIpInPoolResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutDedicatedIpWarmupAttributes`

- (no description in the model)
- HTTP: `PUT /v1/email/dedicated-ips/{Ip}/warmup` (success 200)
- CLI: `aws pinpoint-email put-dedicated-ip-warmup-attributes`
- boto3: `put_dedicated_ip_warmup_attributes` (client `pinpoint-email`)
- IAM actions: `ses:PutDedicatedIpWarmupAttributes`

Request (`PutDedicatedIpWarmupAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Ip` | string | uri | yes |  | The dedicated IP address that you want to update the warm-up attributes for. |
| `WarmupPercentage` | integer | body | yes |  | The warm-up percentage that you want to associate with the dedicated IP address. |

Response (`PutDedicatedIpWarmupAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutDeliverabilityDashboardOption`

- Enable or disable the Deliverability dashboard for your Amazon Pinpoint account. When you enable the Deliverability dashboard, you gain access to reputation, deliverability, and other metrics for the domains that you use to send email using Amazon Pinpoint. You also gain the ability to perform predictive inbox placement tests.<br>When you use the Deliverability dashboard, you pay a monthly subscription charge, in addition to any other fees that you accrue by using Amazon Pinpoint. For more information about the features and cost of a Deliverability dashboard subscription, see [Amazon Pinpoint Pricing](http://aws.amazon.com/pinpoint/pricing/).
- HTTP: `PUT /v1/email/deliverability-dashboard` (success 200)
- CLI: `aws pinpoint-email put-deliverability-dashboard-option`
- boto3: `put_deliverability_dashboard_option` (client `pinpoint-email`)
- IAM actions: `ses:PutDeliverabilityDashboardOption`

Request (`PutDeliverabilityDashboardOptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DashboardEnabled` | boolean | body | yes | model default `false` | Specifies whether to enable the Deliverability dashboard for your Amazon Pinpoint account. To enable the dashboard, set this value to `true`. |
| `SubscribedDomains` | list<[DomainDeliverabilityTrackingOption](shapes-1.md#domaindeliverabilitytrackingoption)> | body | no |  | An array of objects, one for each verified domain that you use to send email and enabled the Deliverability dashboard for. |

Response (`PutDeliverabilityDashboardOptionResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutEmailIdentityDkimAttributes`

- Used to enable or disable DKIM authentication for an email identity.
- HTTP: `PUT /v1/email/identities/{EmailIdentity}/dkim` (success 200)
- CLI: `aws pinpoint-email put-email-identity-dkim-attributes`
- boto3: `put_email_identity_dkim_attributes` (client `pinpoint-email`)
- IAM actions: `ses:PutEmailIdentityDkimAttributes`

Request (`PutEmailIdentityDkimAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes |  | The email identity that you want to change the DKIM settings for. |
| `SigningEnabled` | boolean | body | no | model default `false` | Sets the DKIM signing configuration for the identity.<br>When you set this value `true`, then the messages that Amazon Pinpoint sends from the identity are DKIM-signed. When you set this value to `false`, then the messages that Amazon Pinpoint sends from the identity aren't DKIM-signed. |

Response (`PutEmailIdentityDkimAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutEmailIdentityFeedbackAttributes`

- Used to enable or disable feedback forwarding for an identity. This setting determines what happens when an identity is used to send an email that results in a bounce or complaint event.<br>When you enable feedback forwarding, Amazon Pinpoint sends you email notifications when bounce or complaint events occur. Amazon Pinpoint sends this notification to the address that you specified in the Return-Path header of the original email.<br>When you disable feedback forwarding, Amazon Pinpoint sends notifications through other mechanisms, such as by notifying an Amazon SNS topic. You're required to have a method of tracking bounces and complaints. If you haven't set up another mechanism for receiving bounce or complaint notifications, Amazon Pinpoint sends an email notification when these events occur (even if this setting is disabled).
- HTTP: `PUT /v1/email/identities/{EmailIdentity}/feedback` (success 200)
- CLI: `aws pinpoint-email put-email-identity-feedback-attributes`
- boto3: `put_email_identity_feedback_attributes` (client `pinpoint-email`)
- IAM actions: `ses:PutEmailIdentityFeedbackAttributes`

Request (`PutEmailIdentityFeedbackAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes |  | The email identity that you want to configure bounce and complaint feedback forwarding for. |
| `EmailForwardingEnabled` | boolean | body | no | model default `false` | Sets the feedback forwarding configuration for the identity.<br>If the value is `true`, Amazon Pinpoint sends you email notifications when bounce or complaint events occur. Amazon Pinpoint sends this notification to the address that you specified in the Return-Path header of the original email.<br>When you set this value to `false`, Amazon Pinpoint sends notifications through other mechanisms, such as by notifying an Amazon SNS topic or another event destination. You're required to have a method of tracking bounces and complaints. If you haven't set up another mechanism for receiving bounce or complaint notifications, Amazon Pinpoint sends an email notification when these events occur (even if this setting is disabled). |

Response (`PutEmailIdentityFeedbackAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutEmailIdentityMailFromAttributes`

- Used to enable or disable the custom Mail-From domain configuration for an email identity.
- HTTP: `PUT /v1/email/identities/{EmailIdentity}/mail-from` (success 200)
- CLI: `aws pinpoint-email put-email-identity-mail-from-attributes`
- boto3: `put_email_identity_mail_from_attributes` (client `pinpoint-email`)
- IAM actions: `ses:PutEmailIdentityMailFromAttributes`

Request (`PutEmailIdentityMailFromAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes |  | The verified email identity that you want to set up the custom MAIL FROM domain for. |
| `MailFromDomain` | string | body | no |  | The custom MAIL FROM domain that you want the verified identity to use. The MAIL FROM domain must meet the following criteria:<br>- It has to be a subdomain of the verified identity.<br>- It can't be used to receive email.<br>- It can't be used in a "From" address if the MAIL FROM domain is a destination for feedback forwarding emails. |
| `BehaviorOnMxFailure` | [BehaviorOnMxFailure](shapes-1.md#behavioronmxfailure) | body | no |  | The action that you want Amazon Pinpoint to take if it can't read the required MX record when you send an email. When you set this value to `UseDefaultValue`, Amazon Pinpoint uses amazonses.com as the MAIL FROM domain. When you set this value to `RejectMessage`, Amazon Pinpoint returns a `MailFromDomainNotVerified` error, and doesn't attempt to deliver the email.<br>These behaviors are taken when the custom MAIL FROM domain configuration is in the `Pending`, `Failed`, and `TemporaryFailure` states. |

Response (`PutEmailIdentityMailFromAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `SendEmail`

- Sends an email message. You can use the Amazon Pinpoint Email API to send two types of messages:<br>- Simple – A standard email message. When you create this type of message, you specify the sender, the recipient, and the message body, and Amazon Pinpoint assembles the message for you.<br>- Raw – A raw, MIME-formatted email message. When you send this type of email, you have to specify all of the message headers, as well as the message body. You can use this message type to send messages that contain attachments. The message that you specify has to be a valid MIME message.
- HTTP: `POST /v1/email/outbound-emails` (success 200)
- CLI: `aws pinpoint-email send-email`
- boto3: `send_email` (client `pinpoint-email`)
- IAM actions: `ses:SendEmail`, `ses:SendRawEmail`, `ses:SendTemplatedEmail`

Request (`SendEmailRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FromEmailAddress` | string | body | no |  | The email address that you want to use as the "From" address for the email. The address that you specify has to be verified. |
| `Destination` | [Destination](shapes-1.md#destination) | body | yes |  | An object that contains the recipients of the email message. |
| `ReplyToAddresses` | list<string> | body | no |  | The "Reply-to" email addresses for the message. When the recipient replies to the message, each Reply-to address receives the reply. |
| `FeedbackForwardingEmailAddress` | string | body | no |  | The address that Amazon Pinpoint should send bounce and complaint notifications to. |
| `Content` | [EmailContent](shapes-1.md#emailcontent) | body | yes |  | An object that contains the body of the message. You can send either a Simple message or a Raw message. |
| `EmailTags` | list<[MessageTag](shapes-1.md#messagetag)> | body | no |  | A list of tags, in the form of name/value pairs, to apply to an email that you send using the `SendEmail` operation. Tags correspond to characteristics of the email that you define, so that you can publish email sending events. |
| `ConfigurationSetName` | string | body | no |  | The name of the configuration set that you want to use when sending the email. |

Response (`SendEmailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MessageId` | string | body |  | A unique identifier for the message that is generated when Amazon Pinpoint accepts the message.<br>Note:<br>It is possible for Amazon Pinpoint to accept a message without sending it. This can happen when the message you're trying to send has an attachment doesn't pass a virus check, or when you send a templated email that contains invalid personalization content, for example. |

Errors: [`AccountSuspendedException`](shapes-1.md#accountsuspendedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MailFromDomainNotVerifiedException`](shapes-1.md#mailfromdomainnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected), [`NotFoundException`](shapes-1.md#notfoundexception), [`SendingPausedException`](shapes-1.md#sendingpausedexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `TagResource`

- Add one or more tags (keys and values) to a specified resource. A tag is a label that you optionally define and associate with a resource in Amazon Pinpoint. Tags can help you categorize and manage resources in different ways, such as by purpose, owner, environment, or other criteria. A resource can have as many as 50 tags.<br>Each tag consists of a required tag key and an associated tag value, both of which you define. A tag key is a general label that acts as a category for more specific tag values. A tag value acts as a descriptor within a tag key.
- HTTP: `POST /v1/email/tags` (success 200)
- CLI: `aws pinpoint-email tag-resource`
- boto3: `tag_resource` (client `pinpoint-email`)
- IAM actions: `ses:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the resource that you want to add one or more tags to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes |  | A list of the tags that you want to add to the resource. A tag consists of a required tag key (`Key`) and an associated tag value (`Value`). The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UntagResource`

- Remove one or more tags (keys and values) from a specified resource.
- HTTP: `DELETE /v1/email/tags` (success 200)
- CLI: `aws pinpoint-email untag-resource`
- boto3: `untag_resource` (client `pinpoint-email`)
- IAM actions: `ses:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | query `ResourceArn` | yes |  | The Amazon Resource Name (ARN) of the resource that you want to remove one or more tags from. |
| `TagKeys` | list<string> | query `TagKeys` | yes |  | The tags (tag keys) that you want to remove from the resource. When you specify a tag key, the action removes both that key and its associated tag value.<br>To remove more than one tag from the resource, append the `TagKeys` parameter and argument for each additional tag to remove, separated by an ampersand. For example: `/v1/email/tags?ResourceArn=ResourceArn&TagKeys=Key1&TagKeys=Key2` |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateConfigurationSetEventDestination`

- Update the configuration of an event destination for a configuration set.<br>In Amazon Pinpoint, events include message sends, deliveries, opens, clicks, bounces, and complaints. Event destinations are places that you can send information about these events to. For example, you can send event data to Amazon SNS to receive notifications when you receive bounces or complaints, or you can use Amazon Kinesis Data Firehose to stream data to Amazon S3 for long-term storage.
- HTTP: `PUT /v1/email/configuration-sets/{ConfigurationSetName}/event-destinations/{EventDestinationName}` (success 200)
- CLI: `aws pinpoint-email update-configuration-set-event-destination`
- boto3: `update_configuration_set_event_destination` (client `pinpoint-email`)
- IAM actions: `ses:UpdateConfigurationSetEventDestination`, `iam:PassRole`

Request (`UpdateConfigurationSetEventDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that contains the event destination that you want to modify. |
| `EventDestinationName` | string | uri | yes |  | The name of the event destination that you want to modify. |
| `EventDestination` | [EventDestinationDefinition](shapes-1.md#eventdestinationdefinition) | body | yes |  | An object that defines the event destination. |

Response (`UpdateConfigurationSetEventDestinationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pinpoint-email/service/2018-07-26/pinpoint-email-2018-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/pinpoint-email/2018-07-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pinpoint-email/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
