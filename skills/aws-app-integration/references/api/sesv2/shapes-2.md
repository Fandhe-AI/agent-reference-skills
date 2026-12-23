---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json
---

# Amazon Simple Email Service data types (sesv2) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sesv2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json#L5018-L5024 (shape `DnsSetupDkim`, lines 5018-5024 of the model file, verbatim):

```json
    "com.amazonaws.sesv2#DnsSetupDkim": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Requests the Easy DKIM CNAME records for the identity. To request these records,\n            include this empty structure in the request.</p>"
      }
    },
```

## Options / Props

### BulkEmailContent

- Kind: structure
- An object that contains the body of the message. You can specify a template message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Template` | [Template](shapes-2.md#template) | no |  | The template to use for the bulk email message. |

### ConfigurationOverrides

- Kind: structure
- An object that overrides settings for a single email sending request. An override applies only to the message or messages in the request that contains it. It doesn't change your account-level settings, and it doesn't change the configuration set that the request uses.<br>A setting that you don't override keeps the value that would otherwise apply to the message. Depending on the setting, that value comes from the configuration set that the message uses, from your account-level settings, or from the Amazon SES default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tracking` | [TrackingConfigurationOverrides](shapes-2.md#trackingconfigurationoverrides) | no |  | An object that overrides the open and click tracking settings that would otherwise apply to the message. |

### ConfigurationSetListManagementOptions

- Kind: structure
- An object that contains the contact list, and optionally the topic, that Amazon SES applies to emails that you send using a configuration set. It has the same members as the `ListManagementOptions` of a send request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactListName` | string | yes |  | The name of the contact list. |
| `TopicName` | string | no |  | The name of the topic. |

### Contact

- Kind: structure
- A contact is the end-user who is receiving the email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailAddress` | string | no |  | The contact's email address. |
| `TopicPreferences` | list<[TopicPreference](shapes-2.md#topicpreference)> | no |  | The contact's preference for being opted-in to or opted-out of a topic. This list doesn't include topics whose `SubscriptionManagement` is `DISABLED`. |
| `TopicDefaultPreferences` | list<[TopicPreference](shapes-2.md#topicpreference)> | no |  | The default topic preferences applied to the contact. This list doesn't include topics whose `SubscriptionManagement` is `DISABLED`. |
| `UnsubscribeAll` | boolean | no | model default `false` | A boolean value status noting if the contact is unsubscribed from all contact list topics. |
| `AttributesData` | string | no | length 0..1000; sensitive | The attribute data attached to the contact. In a `ListContacts` response, this value contains only the attributes that the request names in `AttributesToGet`. Without `AttributesToGet`, `ListContacts` doesn't return attribute data, even if the request contains an `AttributeFilter`. |
| `LastUpdatedTimestamp` | timestamp | no |  | A timestamp noting the last time the contact's information was updated. |
| `ContactExpiryTime` | timestamp | no |  | The time at or after which Amazon SES deletes the contact, unless the contact opts in to a topic or you set `DefaultSubscriptionStatus` to `INHERIT`. `ListContacts` can omit this value, so a missing value doesn't mean that Amazon SES keeps the contact. To check, call `GetContact`. |
| `DefaultSubscriptionStatus` | [DefaultContactSubscriptionStatus](shapes-2.md#defaultcontactsubscriptionstatus) | no |  | The default subscription status of the contact. `ListContacts` can omit this value. A missing value means that the value isn't known. It doesn't mean `INHERIT`. |

### ContactAttributeBooleanExpression

- Kind: structure
- An expression that tests the value of a boolean attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..64; pattern `^\A[^\p{C}\p{Z}$]+\z$` | The name of the attribute. |
| `Operator` | [ContactAttributeBooleanOperator](shapes-2.md#contactattributebooleanoperator) | yes |  | The operator to apply. `IS_TRUE` matches contacts whose attribute is true. `IS_FALSE` matches contacts that have the attribute and whose attribute is false. |

### ContactAttributeBooleanOperator

- Kind: enum
- The operator to apply to a boolean attribute: `IS_TRUE` or `IS_FALSE`.

| Value | Description |
|---|---|
| `IS_TRUE` |  |
| `IS_FALSE` |  |

### ContactAttributeDateExpression

- Kind: structure
- An expression that compares a date attribute with a timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..64; pattern `^\A[^\p{C}\p{Z}$]+\z$` | The name of the attribute. |
| `Operator` | [ContactAttributeDateOperator](shapes-2.md#contactattributedateoperator) | yes |  | The operator to apply. `BEFORE` matches contacts whose attribute is before `Value`. `AFTER` matches contacts whose attribute is after `Value`. |
| `Value` | timestamp | yes | sensitive | The timestamp to compare the attribute with. |

### ContactAttributeDateOperator

- Kind: enum
- The operator to apply to a date attribute: `BEFORE` or `AFTER`.

| Value | Description |
|---|---|
| `BEFORE` |  |
| `AFTER` |  |

### ContactAttributeExistenceExpression

- Kind: structure
- An expression that tests whether a contact has an attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..64; pattern `^\A[^\p{C}\p{Z}$]+\z$` | The name of the attribute. |
| `Operator` | [ContactAttributeExistenceOperator](shapes-2.md#contactattributeexistenceoperator) | yes |  | The operator to apply. `EXISTS` matches contacts that have the attribute. `NOT_EXISTS` matches contacts that don't have the attribute. |

### ContactAttributeExistenceOperator

- Kind: enum
- The operator that tests whether a contact has an attribute: `EXISTS` or `NOT_EXISTS`.

| Value | Description |
|---|---|
| `EXISTS` |  |
| `NOT_EXISTS` |  |

### ContactAttributeExpression

- Kind: union
- An expression on one contact attribute. This is a union type, so you specify exactly one of its members.<br>Every `Operator` value except `NOT_EXISTS` matches only contacts that have the attribute. This includes `NOT_EQUALS`, `NOT_CONTAINS`, and `IS_FALSE`. To also match contacts that don't have the attribute, add an `ExistenceExpression` whose `Operator` is `NOT_EXISTS` to the same filter group, and set the `LogicalOperator` of the filter group to `OR`.<br>Amazon SES API v2 rejects the request with a `BadRequestException`, and returns no contacts, if an expression names one of the following attributes:<br>- An attribute that isn't in the contact attributes schema of the contact list. If the contact list has no schema, this applies to every attribute.<br>- An attribute whose status is `PENDING`.<br>- An attribute whose type in the schema doesn't match the type of the expression. An `ExistenceExpression` accepts an attribute of any type.<br>An attribute name that starts with `ses:` is an Amazon SES attribute, and the preceding schema rules don't apply to it. The name must be a supported Amazon SES attribute, the expression must match the type of that attribute unless it is an `ExistenceExpression`, and the attribute must support the `Operator` value. Otherwise, Amazon SES API v2 rejects the request with a `BadRequestException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringExpression` | [ContactAttributeStringExpression](shapes-2.md#contactattributestringexpression) | no |  | An expression on an attribute of type `STRING`. |
| `NumberExpression` | [ContactAttributeNumberExpression](shapes-2.md#contactattributenumberexpression) | no |  | An expression on an attribute of type `NUMBER`. |
| `BooleanExpression` | [ContactAttributeBooleanExpression](shapes-2.md#contactattributebooleanexpression) | no |  | An expression on an attribute of type `BOOLEAN`. |
| `DateExpression` | [ContactAttributeDateExpression](shapes-2.md#contactattributedateexpression) | no |  | An expression on an attribute of type `DATE`. |
| `ExistenceExpression` | [ContactAttributeExistenceExpression](shapes-2.md#contactattributeexistenceexpression) | no |  | An expression that tests whether a contact has an attribute, for an attribute of any type. |

### ContactAttributeFilter

- Kind: structure
- A filter that selects contacts by the values of their contact attributes. The filter contains from 1 to 5 filter groups, and each filter group contains from 1 to 30 expressions. If the filter contains more than 30 expressions in total across all of its filter groups, or more than 30 `CONTAINS` values in total, Amazon SES API v2 rejects the request with a `BadRequestException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogicalOperator` | [ContactAttributeLogicalOperator](shapes-2.md#contactattributelogicaloperator) | yes |  | The operator that combines the filter groups. If the value is `AND`, a contact must match every filter group. If the value is `OR`, a contact must match at least one filter group. |
| `FilterGroups` | list<[ContactAttributeFilterGroup](shapes-2.md#contactattributefiltergroup)> | yes | length 1..5 | The filter groups of the filter. You can specify from 1 to 5 filter groups. |

### ContactAttributeFilterGroup

- Kind: structure
- A group of expressions on contact attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogicalOperator` | [ContactAttributeLogicalOperator](shapes-2.md#contactattributelogicaloperator) | yes |  | The operator that combines the expressions of the filter group. If the value is `AND`, a contact must match every expression. If the value is `OR`, a contact must match at least one expression. |
| `Expressions` | list<[ContactAttributeExpression](shapes-2.md#contactattributeexpression)> | yes | length 1..30 | The expressions of the filter group. You can specify from 1 to 30 expressions. The filter can have at most 30 expressions across all of its filter groups. |

### ContactAttributeLogicalOperator

- Kind: enum
- The operator that combines filter groups or expressions: `AND` or `OR`.

| Value | Description |
|---|---|
| `AND` |  |
| `OR` |  |

### ContactAttributeNumberExpression

- Kind: structure
- An expression that compares a number attribute with one or more values.<br>For the `EQUALS` and `NOT_EQUALS` operators, specify `Values` and not `Value`. For the other operators, specify `Value` and not `Values`. Amazon SES API v2 rejects any other combination with a `BadRequestException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..64; pattern `^\A[^\p{C}\p{Z}$]+\z$` | The name of the attribute. |
| `Operator` | [ContactAttributeNumberOperator](shapes-2.md#contactattributenumberoperator) | yes |  | The operator to apply. The following are the possible values:<br>- `EQUALS` – The attribute equals at least one of the `Values`.<br>- `NOT_EQUALS` – The contact has the attribute, and the attribute equals none of the `Values`.<br>- `GREATER_THAN`, `GREATER_THAN_OR_EQUAL`, `LESS_THAN`, and `LESS_THAN_OR_EQUAL` – The attribute is greater than, greater than or equal to, less than, or less than or equal to `Value`, respectively. |
| `Values` | list<double> | no | length 1..10 | The values to compare the attribute with, for the `EQUALS` and `NOT_EQUALS` operators. You can specify from 1 to 10 values. |
| `Value` | double | no | sensitive | The value to compare the attribute with, for the `GREATER_THAN`, `GREATER_THAN_OR_EQUAL`, `LESS_THAN`, and `LESS_THAN_OR_EQUAL` operators. |

### ContactAttributeNumberOperator

- Kind: enum
- The operator to apply to a number attribute: `EQUALS`, `NOT_EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL`, `LESS_THAN`, or `LESS_THAN_OR_EQUAL`.

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `GREATER_THAN` |  |
| `GREATER_THAN_OR_EQUAL` |  |
| `LESS_THAN` |  |
| `LESS_THAN_OR_EQUAL` |  |

### ContactAttributeStringExpression

- Kind: structure
- An expression that compares a string attribute with one or more values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..64; pattern `^\A[^\p{C}\p{Z}$]+\z$` | The name of the attribute. |
| `Operator` | [ContactAttributeStringOperator](shapes-2.md#contactattributestringoperator) | yes |  | The operator to apply. The following are the possible values:<br>- `EQUALS` – The attribute equals at least one of the values.<br>- `NOT_EQUALS` – The contact has the attribute, and the attribute equals none of the values.<br>- `CONTAINS` – The attribute contains at least one of the values. Each value must have at least 3 characters, or Amazon SES API v2 rejects the request with a `BadRequestException`.<br>- `NOT_CONTAINS` – The contact has the attribute, and the attribute contains none of the values. |
| `Values` | list<string> | yes | length 1..10 | The values to compare the attribute with. You can specify from 1 to 10 values, and each value can have from 1 to 256 characters. |

### ContactAttributeStringOperator

- Kind: enum
- The operator to apply to a string attribute: `EQUALS`, `NOT_EQUALS`, `CONTAINS`, or `NOT_CONTAINS`.

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `CONTAINS` |  |
| `NOT_CONTAINS` |  |

### ContactAttributeType

- Kind: enum
- The type of a contact attribute: `STRING`, `NUMBER`, `BOOLEAN`, or `DATE`.

| Value | Description |
|---|---|
| `STRING` |  |
| `NUMBER` |  |
| `BOOLEAN` |  |
| `DATE` |  |

### ContactAttributesSchemaDetail

- Kind: structure
- The details of an attribute in the contact attributes schema of a contact list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ContactAttributeType](shapes-2.md#contactattributetype) | yes |  | The type of the attribute: `STRING`, `NUMBER`, `BOOLEAN`, or `DATE`. |
| `Status` | [ContactAttributesSchemaStatus](shapes-2.md#contactattributesschemastatus) | yes |  | The status of the attribute. The following are the possible values:<br>- `PENDING` – Amazon SES API v2 is indexing the existing contacts of the contact list for this attribute. You can't filter contacts by the attribute yet.<br>- `ACTIVE` – You can filter contacts by the attribute. |

### ContactAttributesSchemaStatus

- Kind: enum
- The status of an attribute in the contact attributes schema of a contact list: `PENDING` or `ACTIVE`.

| Value | Description |
|---|---|
| `PENDING` |  |
| `ACTIVE` |  |

### ContactListOptions

- Kind: union
- Specifies the contact list, and optionally the topic, that Amazon SES applies to emails that you send using a configuration set. This is a union type, so you specify exactly one of its members.<br>For each email that you send, the `SubscriptionManagement` setting of the topic determines whether Amazon SES manages subscriptions for the email.<br>While a configuration set uses a contact list, a `DeleteContactList` request for that list fails with a `BadRequestException`. While a configuration set uses a topic, an `UpdateContactList` request that removes that topic fails with a `BadRequestException`. To release the list, set each configuration set that uses it to `NoContactListOptions`, or delete the configuration set. To release the topic, set each configuration set that uses it to `NoContactListOptions` or to a different topic, or delete the configuration set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NoContactListOptions` | [NoContactListOptions](shapes-2.md#nocontactlistoptions) | no |  | Specifies that Amazon SES applies no contact list or topic to emails that you send using the configuration set. |
| `ListManagementOptions` | [ConfigurationSetListManagementOptions](shapes-2.md#configurationsetlistmanagementoptions) | no |  | The contact list, and optionally the topic, to apply to emails that you send using the configuration set. |

### DailyVolume

- Kind: structure
- An object that contains information about the volume of email sent on each day of the analysis period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartDate` | timestamp | no |  | The date that the DailyVolume metrics apply to, in Unix time. |
| `VolumeStatistics` | [VolumeStatistics](shapes-2.md#volumestatistics) | no |  | An object that contains inbox placement metrics for a specific day in the analysis period. |
| `DomainIspPlacements` | list<[DomainIspPlacement](shapes-1.md#domainispplacement)> | no |  | An object that contains inbox placement metrics for a specified day in the analysis period, broken out by the recipient's email provider. |

### DedicatedIp

- Kind: structure
- Contains information about a dedicated IP address that is associated with your Amazon SES account.<br>To learn more about requesting dedicated IP addresses, see [Requesting and Relinquishing Dedicated IP Addresses](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/dedicated-ip-case.html) in the Amazon SES Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ip` | string | yes |  | An IPv4 address. |
| `WarmupStatus` | [WarmupStatus](shapes-2.md#warmupstatus) | yes |  | The warm-up status of a dedicated IP address. The status can have one of the following values:<br>- `IN_PROGRESS` – The IP address isn't ready to use because the dedicated IP warm-up process is ongoing.<br>- `DONE` – The dedicated IP warm-up process is complete, and the IP address is ready to use.<br>- `NOT_APPLICABLE` – The warm-up status doesn't apply to this IP address. This status is used for IP addresses in managed dedicated IP pools, where Amazon SES automatically handles the warm-up process. |
| `WarmupPercentage` | integer | yes |  | Indicates the progress of your dedicated IP warm-up:<br>- `0-100` – For standard dedicated IP addresses, this shows the warm-up completion percentage. A value of 100 means the IP address is fully warmed up and ready for use.<br>- `-1` – Appears for IP addresses in managed dedicated pools where Amazon SES automatically handles the warm-up process, making the percentage not applicable. |
| `PoolName` | string | no |  | The name of the dedicated IP pool that the IP address is associated with. |

### DedicatedIpPool

- Kind: structure
- Contains information about a dedicated IP pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolName` | string | yes |  | The name of the dedicated IP pool. |
| `ScalingMode` | [ScalingMode](shapes-2.md#scalingmode) | yes |  | The type of the dedicated IP pool.<br>- `STANDARD` – A dedicated IP pool where you can control which IPs are part of the pool.<br>- `MANAGED` – A dedicated IP pool where the reputation and number of IPs are automatically managed by Amazon SES. |

### DefaultContactSubscriptionStatus

- Kind: enum
- The default subscription status of a contact. It determines the subscription status of the contact for a topic whose `SubscriptionManagement` is `ENABLED` and for which the contact has no explicit preference. It also determines whether an email whose `ListManagementOptions` names the contact list and no topic reaches the contact.<br>- `INHERIT` – The `DefaultSubscriptionStatus` of the topic applies, and an email that names no topic reaches the contact.<br>- `OPT_OUT` – Only explicit opt-ins count. A topic for which the contact has no explicit preference is treated as `OPT_OUT`, an email that names no topic doesn't reach the contact, and `TopicDefaultPreferences` is empty.<br>`UnsubscribeAll` and explicit topic preferences apply with either value. For emails on a topic whose `SubscriptionManagement` is `DISABLED`, Amazon SES doesn't check this value. Sending an email never changes this value. The `TopicFilter` of `ListContacts` doesn't use this value.<br>A contact that Amazon SES adds to a contact list from an email on a topic whose `SubscriptionManagement` is `DISABLED` has the value `OPT_OUT`. Amazon SES deletes that contact at its `ContactExpiryTime`, unless you set the value to `INHERIT` or the contact opts in to a topic.

| Value | Description |
|---|---|
| `INHERIT` |  |
| `OPT_OUT` |  |

### DeliveryOptions

- Kind: structure
- The delivery options that apply to email that you send with a configuration set. They include the dedicated IP pool, the TLS policy, the maximum delivery time, and the shared pool delivery mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TlsPolicy` | [TlsPolicy](shapes-2.md#tlspolicy) | no |  | Specifies whether messages that use the configuration set are required to use Transport Layer Security (TLS). If the value is `REQUIRE`, messages are only delivered if a TLS connection can be established. If the value is `OPTIONAL`, messages can be delivered in plain text if a TLS connection can't be established. |
| `SendingPoolName` | string | no |  | The name of the dedicated IP pool to associate with the configuration set. |
| `MaxDeliverySeconds` | long | no | range 300..50400 | The maximum amount of time, in seconds, that Amazon SES API v2 will attempt delivery of email. If specified, the value must greater than or equal to 300 seconds (5 minutes) and less than or equal to 50400 seconds (840 minutes). |
| `SharedPoolDeliveryMode` | [SharedPoolDeliveryMode](shapes-2.md#sharedpooldeliverymode) | no |  | The shared pool delivery mode for email that you send with the configuration set from shared IP addresses. This setting overrides the shared pool delivery mode of your account. Can be one of the following:<br>- `GLOBAL` – Amazon SES delivers from your sending Region first and, when it improves your deliverability, also uses Amazon SES shared IP addresses with established sending history in other Amazon Web Services Regions within the same Amazon Web Services partition.<br>- `REGIONAL` – Amazon SES delivers your email only from shared IP addresses in your sending Region.<br>- `ACCOUNT` – The configuration set uses the shared pool delivery mode of your account.<br>If you don't specify a value, the configuration set uses the shared pool delivery mode of your account. |

### DnsSetupBimi

- Kind: structure
- Requests a BIMI record for the identity, that Amazon SES recommends at `default._bimi` below the domain identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogoUrl` | string | yes | length 1..512 | The HTTPS URL of the brand logo to reference in the BIMI record. This value is required when you request a BIMI record. |
| `CertificateUrl` | string | no | length 1..512 | The HTTPS URL of the Verified Mark Certificate (VMC) to reference in the BIMI record. This value is optional. |

### DnsSetupDkim

- Kind: structure
- Requests the Easy DKIM CNAME records for the identity. To request these records, include this empty structure in the request.

(no members)

### DnsSetupDmarc

- Kind: structure
- Requests a DMARC record for the identity. To request this record, include this empty structure in the request.

(no members)

### DnsSetupMailFrom

- Kind: structure
- Requests the MX and SPF records for the identity's custom MAIL FROM domain. To request these records, include this empty structure in the request.

(no members)

### DnsSetupNotSupportedException

- Kind: structure (error, client, HTTP 400)
- The DNS provider of the domain doesn't support automatic setup. This can happen because Amazon SES couldn't identify a provider that offers automatic setup for the domain, or the provider it found isn't one Amazon SES supports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DnsSetupRecords

- Kind: structure
- The outcome for each requested record set. There is one entry for each block supplied in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dkim` | [DnsSetupRecordsResult](shapes-2.md#dnssetuprecordsresult) | no |  | The outcome for the Easy DKIM record set. This entry is present only when you request DKIM. The value can be one of the following:<br>- `INCLUDED` – The identity uses Easy DKIM.<br>- `SKIPPED` with the reason `EXTERNAL_KEY` – The identity doesn't use Easy DKIM for signing.<br>- `SKIPPED` with the reason `NOT_CONFIGURED` – The identity has no DKIM configured. |
| `MailFrom` | [DnsSetupRecordsResult](shapes-2.md#dnssetuprecordsresult) | no |  | The outcome for the custom MAIL FROM record set. This entry is present only when you request MAIL FROM. The value can be one of the following:<br>- `INCLUDED` – The identity has a custom MAIL FROM domain below the identity.<br>- `SKIPPED` with the reason `NOT_CONFIGURED` – The identity has no custom MAIL FROM domain.<br>- `SKIPPED` with the reason `CONFLICT` – The custom MAIL FROM domain isn't below the identity. |
| `Dmarc` | [DnsSetupRecordsResult](shapes-2.md#dnssetuprecordsresult) | no |  | The outcome for the DMARC record set. This entry is present only when you request DMARC. The value can be one of the following:<br>- `INCLUDED` – No DMARC record exists at the identity, or at a parent domain whose DMARC policy a receiver would apply.<br>- `SKIPPED` with the reason `EXISTING_RECORD` – A DMARC record already exists there.<br>- `SKIPPED` with the reason `CONFLICT` – Amazon SES can't resolve the DNS name. |
| `Tracking` | [DnsSetupRecordsResult](shapes-2.md#dnssetuprecordsresult) | no |  | The outcome for the open and click tracking record set. This entry is present only when you request tracking. The value can be one of the following:<br>- `INCLUDED` – The tracking subdomain holds no record.<br>- `SKIPPED` with the reason `EXISTING_RECORD` – The tracking subdomain already holds a record.<br>- `SKIPPED` with the reason `CONFLICT` – The tracking subdomain is the same as the custom MAIL FROM domain, or Amazon SES can't resolve the DNS name. |
| `Bimi` | [DnsSetupRecordsResult](shapes-2.md#dnssetuprecordsresult) | no |  | The outcome for the BIMI record set. This entry is present only when you request BIMI. The value can be one of the following:<br>- `INCLUDED` – No BIMI record exists at `default._bimi` below the identity or inherited from its organizational domain.<br>- `SKIPPED` with the reason `EXISTING_RECORD` – A BIMI record already exists there.<br>- `SKIPPED` with the reason `CONFLICT` – Amazon SES can't resolve the DNS name. |

### DnsSetupRecordsOutcome

- Kind: enum
- Specifies whether the records for a requested set are included in the URL. The value can be one of the following:<br>- `INCLUDED` – The records for this set are included in the URL.<br>- `SKIPPED` – The records for this set aren't included in the URL. The `Reason` field explains why.

| Value | Description |
|---|---|
| `INCLUDED` |  |
| `SKIPPED` |  |

### DnsSetupRecordsResult

- Kind: structure
- The outcome for a single requested record set. The `Reason` field is present only when `Outcome` is `SKIPPED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Outcome` | [DnsSetupRecordsOutcome](shapes-2.md#dnssetuprecordsoutcome) | yes |  | Specifies whether the records for this set are included in the URL. |
| `Reason` | [DnsSetupSkipReason](shapes-2.md#dnssetupskipreason) | no |  | The reason the record set was skipped. This field is present only when `Outcome` is `SKIPPED`. |

### DnsSetupSkipReason

- Kind: enum
- The reason a requested record set was skipped. The value can be one of the following:<br>- `EXISTING_RECORD` – The name already holds a record, which Amazon SES keeps.<br>- `CONFLICT` – Amazon SES can't include this record set. Check the conditions documented for the requested record set. Correct the conflicting configuration or resolve the DNS lookup problem, then try again.<br>- `NOT_CONFIGURED` – The identity has nothing to publish for this set, for example when it has no custom MAIL FROM domain.<br>- `EXTERNAL_KEY` – The identity doesn't use Easy DKIM for signing, and you manage its DKIM records yourself.

| Value | Description |
|---|---|
| `EXISTING_RECORD` |  |
| `CONFLICT` |  |
| `NOT_CONFIGURED` |  |
| `EXTERNAL_KEY` |  |

### DnsSetupTracking

- Kind: structure
- Requests the open and click tracking CNAME record for the identity. Amazon SES recommends this record at `SubdomainPrefix` below the domain identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubdomainPrefix` | string | yes | length 1..253; pattern `^\A[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?(\.[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*\z$` | The subdomain where the open and click tracking record is published, below the domain identity. |

### EmailAddressValidation

- Kind: structure
- An object that defines the email address validation options for a contact list import job.<br>When validation is enabled, Amazon SES doesn't import a contact whose email address is on the account-level suppression list, or whose email address validation confidence is below `ConfidenceVerdictThreshold`. Each contact that isn't imported is counted in `FailedRecordsCount` and listed, with the reason, in the failed records file of the import job.<br>To create an import job with validation enabled, you need permission for `ses:GetEmailAddressInsights` and `ses:GetSuppressedDestination`, in addition to `ses:CreateImportJob`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | yes |  | Specifies whether Amazon SES validates the email addresses of the import job. If the value is `ENABLED`, Amazon SES validates each email address before it imports the contact. If the value is `DISABLED`, Amazon SES imports the contacts without validation and ignores `ConfidenceVerdictThreshold`. |
| `ConfidenceVerdictThreshold` | [EmailAddressValidationConfidenceVerdictThreshold](shapes-2.md#emailaddressvalidationconfidenceverdictthreshold) | no |  | The lowest email address validation confidence for which Amazon SES imports a contact. If you don't specify a value, Amazon SES uses `MANAGED`. |

### EmailAddressValidationConfidenceVerdictThreshold

- Kind: enum
- The lowest email address validation confidence for which Amazon SES imports a contact:<br>- `MEDIUM` – Imports contacts whose addresses have medium or high delivery likelihood.<br>- `HIGH` – Imports only contacts whose addresses have high delivery likelihood.<br>- `MANAGED` – Amazon SES manages the threshold. Amazon SES imports contacts whose addresses have medium or high delivery likelihood, the same as `MEDIUM`.

| Value | Description |
|---|---|
| `MEDIUM` |  |
| `HIGH` |  |
| `MANAGED` |  |

### EmailContent

- Kind: structure
- An object that defines the entire content of the email, including the message headers, body content, and attachments. For a simple email message, you specify the subject and provide both text and HTML versions of the message body. You can also add attachments to simple and templated messages. For a raw message, you provide a complete MIME-formatted message, which can include custom headers and attachments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Simple` | [Message](shapes-1.md#message) | no |  | The simple email message. The message consists of a subject, message body and attachments list. |
| `Raw` | [RawMessage](shapes-1.md#rawmessage) | no |  | The raw email message. The message has to meet the following criteria:<br>- The message has to contain a header and a body, separated by one blank line.<br>- All of the required header fields must be present in the message.<br>- Each part of a multipart MIME message must be formatted properly.<br>- If you include attachments, they must be in a file format that the Amazon SES API v2 supports.<br>- The raw data of the message needs to base64-encoded if you are accessing Amazon SES directly through the HTTPS interface. If you are accessing Amazon SES using an Amazon Web Services SDK, the SDK takes care of the base 64-encoding for you.<br>- If any of the MIME parts in your message contain content that is outside of the 7-bit ASCII character range, you should encode that content to ensure that recipients' email clients render the message properly.<br>- The length of any single line of text in the message can't exceed 1,000 characters. This restriction is defined in [RFC 5321](https://tools.ietf.org/html/rfc5321). |
| `Template` | [Template](shapes-2.md#template) | no |  | The template to use for the email message. |

### EventDestination

- Kind: structure
- In the Amazon SES API v2, events include message sends, deliveries, opens, clicks, bounces, complaints and delivery delays. Event destinations are places that you can send information about these events to. For example, you can send event data to Amazon SNS to receive notifications when you receive bounces or complaints, or you can use Amazon Kinesis Data Firehose to stream data to Amazon S3 for long-term storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | A name that identifies the event destination. |
| `Enabled` | boolean | no | model default `false` | If `true`, the event destination is enabled. When the event destination is enabled, the specified event types are sent to the destinations in this `EventDestinationDefinition`.<br>If `false`, the event destination is disabled. When the event destination is disabled, events aren't sent to the specified destinations. |
| `MatchingEventTypes` | list<[EventType](shapes-1.md#eventtype)> | yes |  | The types of events that Amazon SES sends to the specified event destinations.<br>- `SEND` - The send request was successful and SES will attempt to deliver the message to the recipient’s mail server. (If account-level or global suppression is being used, SES will still count it as a send, but delivery is suppressed.)<br>- `REJECT` - SES accepted the email, but determined that it contained a virus and didn’t attempt to deliver it to the recipient’s mail server.<br>- `BOUNCE` - (Hard bounce) The recipient's mail server permanently rejected the email. (Soft bounces are only included when SES fails to deliver the email after retrying for a period of time.)<br>- `COMPLAINT` - The email was successfully delivered to the recipient’s mail server, but the recipient marked it as spam.<br>- `DELIVERY` - SES successfully delivered the email to the recipient's mail server.<br>- `OPEN` - The recipient received the message and opened it in their email client.<br>- `CLICK` - The recipient clicked one or more links in the email.<br>- `RENDERING_FAILURE` - The email wasn't sent because of a template rendering issue. This event type can occur when template data is missing, or when there is a mismatch between template parameters and data. (This event type only occurs when you send email using the [`SendEmail`](https://docs.aws.amazon.com/ses/latest/APIReference-V2/API_SendEmail.html) or [`SendBulkEmail`](https://docs.aws.amazon.com/ses/latest/APIReference-V2/API_SendBulkEmail.html) API operations.)<br>- `DELIVERY_DELAY` - The email couldn't be delivered to the recipient’s mail server because a temporary issue occurred. Delivery delays can occur, for example, when the recipient's inbox is full, or when the receiving email server experiences a transient issue.<br>- `SUBSCRIPTION` - The email was successfully delivered, but the recipient updated their subscription preferences by clicking on an unsubscribe link as part of your [subscription management](https://docs.aws.amazon.com/ses/latest/dg/sending-email-subscription-management.html). |
| `KinesisFirehoseDestination` | [KinesisFirehoseDestination](shapes-1.md#kinesisfirehosedestination) | no |  | An object that defines an Amazon Kinesis Data Firehose destination for email events. You can use Amazon Kinesis Data Firehose to stream data to other services, such as Amazon S3 and Amazon Redshift. |
| `CloudWatchDestination` | [CloudWatchDestination](shapes-1.md#cloudwatchdestination) | no |  | An object that defines an Amazon CloudWatch destination for email events. You can use Amazon CloudWatch to monitor and gain insights on your email sending metrics. |
| `SnsDestination` | [SnsDestination](shapes-2.md#snsdestination) | no |  | An object that defines an Amazon SNS destination for email events. You can use Amazon SNS to send notifications when certain email events occur. |
| `EventBridgeDestination` | [EventBridgeDestination](shapes-1.md#eventbridgedestination) | no |  | An object that defines an Amazon EventBridge destination for email events. You can use Amazon EventBridge to send notifications when certain email events occur. |
| `PinpointDestination` | [PinpointDestination](shapes-1.md#pinpointdestination) | no |  | An object that defines an Amazon Pinpoint project destination for email events. You can send email event data to a Amazon Pinpoint project to view metrics using the Transactional Messaging dashboards that are built in to Amazon Pinpoint. For more information, see [Transactional Messaging Charts](https://docs.aws.amazon.com/pinpoint/latest/userguide/analytics-transactional-messages.html) in the Amazon Pinpoint User Guide. |

### EventDestinationDefinition

- Kind: structure
- An object that defines the event destination. Specifically, it defines which services receive events from emails sent using the configuration set that the event destination is associated with. Also defines the types of events that are sent to the event destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no | model default `false` | If `true`, the event destination is enabled. When the event destination is enabled, the specified event types are sent to the destinations in this `EventDestinationDefinition`.<br>If `false`, the event destination is disabled. When the event destination is disabled, events aren't sent to the specified destinations. |
| `MatchingEventTypes` | list<[EventType](shapes-1.md#eventtype)> | no |  | An array that specifies which events the Amazon SES API v2 should send to the destinations in this `EventDestinationDefinition`. |
| `KinesisFirehoseDestination` | [KinesisFirehoseDestination](shapes-1.md#kinesisfirehosedestination) | no |  | An object that defines an Amazon Kinesis Data Firehose destination for email events. You can use Amazon Kinesis Data Firehose to stream data to other services, such as Amazon S3 and Amazon Redshift. |
| `CloudWatchDestination` | [CloudWatchDestination](shapes-1.md#cloudwatchdestination) | no |  | An object that defines an Amazon CloudWatch destination for email events. You can use Amazon CloudWatch to monitor and gain insights on your email sending metrics. |
| `SnsDestination` | [SnsDestination](shapes-2.md#snsdestination) | no |  | An object that defines an Amazon SNS destination for email events. You can use Amazon SNS to send notifications when certain email events occur. |
| `EventBridgeDestination` | [EventBridgeDestination](shapes-1.md#eventbridgedestination) | no |  | An object that defines an Amazon EventBridge destination for email events. You can use Amazon EventBridge to send notifications when certain email events occur. |
| `PinpointDestination` | [PinpointDestination](shapes-1.md#pinpointdestination) | no |  | An object that defines an Amazon Pinpoint project destination for email events. You can send email event data to a Amazon Pinpoint project to view metrics using the Transactional Messaging dashboards that are built in to Amazon Pinpoint. For more information, see [Transactional Messaging Charts](https://docs.aws.amazon.com/pinpoint/latest/userguide/analytics-transactional-messages.html) in the Amazon Pinpoint User Guide. |

### HealthIssue

- Kind: structure
- One problem that lowers a vital.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Title` | string | yes | length 1..128 | The problem, in one line. |
| `Points` | integer | yes | range 0..100 | The number of points this issue deducts from the vital's score. |
| `RecommendationIds` | list<string> | yes | length 0..100 | Up to 100 IDs of the recommendations that address this problem, one for each affected resource. `ListRecommendations` with the `VITAL` and `STATUS` filters returns all matching recommendations for the vital, including recommendations for other issues. |

### HealthStatus

- Kind: enum
- The status of the account or of a vital. `HEALTHY` means that there is nothing to fix. `INFO` means that there are some opportunities to improve. `WARNING` means that the account needs attention. `INSUFFICIENT_DATA` means that Amazon SES has insufficient information to assess health. `DISABLED` is reserved.

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `INFO` |  |
| `WARNING` |  |
| `INSUFFICIENT_DATA` |  |
| `DISABLED` |  |

### HealthStatusReason

- Kind: enum
- Why a vital has the status `INSUFFICIENT_DATA`. `PENDING` means that Amazon SES has not evaluated the account yet. `STALE` means that Amazon SES has no current evaluation of the vital that it can report. `NOT_APPLICABLE` means that no recommendation type applies to the account for the vital. `PROBATION` and `SHUTDOWN` are reserved.

| Value | Description |
|---|---|
| `PENDING` |  |
| `STALE` |  |
| `NOT_APPLICABLE` |  |
| `PROBATION` |  |
| `SHUTDOWN` |  |

### HealthVital

- Kind: structure
- An assessment of one aspect of email deliverability. `READINESS` covers your sending setup, `DELIVERY` covers whether messages reach recipients' mail servers, and `ENGAGEMENT` covers how recipients respond to your messages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VitalName` | [HealthVitalName](shapes-2.md#healthvitalname) | yes |  | The name of the vital: `READINESS`, `DELIVERY`, or `ENGAGEMENT`. |
| `Status` | [HealthStatus](shapes-2.md#healthstatus) | yes |  | The status of the vital. Amazon SES returns `HEALTHY`, `WARNING`, or `INSUFFICIENT_DATA`. |
| `Reason` | [HealthStatusReason](shapes-2.md#healthstatusreason) | no |  | When present, explains why the vital has the status `INSUFFICIENT_DATA`. |
| `Score` | integer | no | range 0..100 | The current score for this vital. Absent when `Status` is `INSUFFICIENT_DATA`. |
| `MaxScore` | integer | no | range 0..100 | The maximum possible score for this vital. For a scored vital, the difference between `MaxScore` and `Score` is the total points deducted by its issues. |
| `Issues` | list<[HealthIssue](shapes-2.md#healthissue)> | yes | length 0..50 | The issues that lower the vital, one entry for each problem. |

### HealthVitalName

- Kind: enum

| Value | Description |
|---|---|
| `READINESS` |  |
| `DELIVERY` |  |
| `ENGAGEMENT` |  |

### IdentityInfo

- Kind: structure
- Information about an email identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | no |  | The email identity type. Note: the `MANAGED_DOMAIN` type is not supported for email identity types. |
| `IdentityName` | string | no | length 1.. | The address or domain of the identity. |
| `SendingEnabled` | boolean | no | model default `false` | Indicates whether or not you can send email from the identity.<br>An identity is an email address or domain that you send email from. Before you can send email from an identity, you have to demostrate that you own the identity, and that you authorize Amazon SES to send email from that identity. |
| `VerificationStatus` | [VerificationStatus](shapes-2.md#verificationstatus) | no |  | The verification status of the identity. The status can be one of the following:<br>- `PENDING` – The verification process was initiated, but Amazon SES hasn't yet been able to verify the identity.<br>- `SUCCESS` – The verification process completed successfully.<br>- `FAILED` – The verification process failed.<br>- `TEMPORARY_FAILURE` – A temporary issue is preventing Amazon SES from determining the verification status of the identity.<br>- `NOT_STARTED` – The verification process hasn't been initiated for the identity. |

### ImportDestination

- Kind: structure
- An object that contains details about the resource destination the import job is going to target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuppressionListDestination` | [SuppressionListDestination](shapes-2.md#suppressionlistdestination) | no |  | An object that contains the action of the import job towards suppression list. |
| `ContactListDestination` | [ContactListDestination](shapes-1.md#contactlistdestination) | no |  | An object that contains the action of the import job towards a contact list. |

### ImportJobSummary

- Kind: structure
- A summary of the import job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1.. |  |
| `ImportDestination` | [ImportDestination](shapes-2.md#importdestination) | no |  |  |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  |  |
| `CreatedTimestamp` | timestamp | no |  | The date and time when the import job was created. |
| `ProcessedRecordsCount` | integer | no |  | The current number of records processed. |
| `FailedRecordsCount` | integer | no |  | The number of records that failed processing because of invalid input or other reasons. |

### ListContactsFilter

- Kind: structure
- A filter that can be applied to a list of contacts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilteredStatus` | [SubscriptionStatus](shapes-2.md#subscriptionstatus) | no |  | The status by which you are filtering: `OPT_IN` or `OPT_OUT`. |
| `TopicFilter` | [TopicFilter](shapes-2.md#topicfilter) | no |  | Used for filtering by a specific topic preference. |
| `AttributeFilter` | [ContactAttributeFilter](shapes-2.md#contactattributefilter) | no |  | The filter that selects contacts by the values of their contact attributes. You can't use this filter together with `FilteredStatus` or `TopicFilter`. If you do, Amazon SES API v2 rejects the request with a `BadRequestException`.<br>This filter selects contacts by their attribute values, so the contacts that it returns reveal those values. A `ListContacts` request that contains this filter therefore also requires permission for `ses:GetContact` on the contact list, in addition to `ses:ListContacts`. Without that permission, the request fails with an `AccessDeniedException`.<br>This filter doesn't return attribute data. To return attributes, use `AttributesToGet`. |

### MessageSecurityOptions

- Kind: structure
- An object that defines the message-level security options that apply to messages that you send using the configuration set. Currently, these options determine whether Amazon SES API v2 adds an S/MIME signature to your messages and, if so, the format of that signature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SigningScheme` | [SigningScheme](shapes-2.md#signingscheme) | no |  | The signing scheme that Amazon SES API v2 applies to messages sent with the configuration set. |

### MessageThreading

- Kind: structure
- An object that defines the message threading options for a configuration set. When message threading is enabled, Amazon SES API v2 does the following for each email that you send with the configuration set:<br>- Replaces the `Reply-To` header of the email with a unique address. The local part of the address has the format `<prefix>-<token>`. The `<token>` is generated by Amazon SES API v2. If you do not specify a prefix, the local part is the token only. The domain of the address is the custom MAIL FROM domain of the email identity that sends the email.<br>- Adds an `X-SES-CONVERSATION-ID` header that identifies the conversation of the email. To add an email to an existing conversation, set this header to the conversation ID of that conversation.<br>Example: With `ReplyToLocalPartPrefix` set to `support` and the custom MAIL FROM domain `mail.example.com`, the `Reply-To` address is `support-kNq7z3xQ1FbTvY8m_cPqRs2LwXaHdEuJgVoTiZbK@mail.example.com`.<br>When a recipient replies to the email, Amazon SES API v2 processes the reply with the Mail Manager rule set that you specify in `ReplyRuleSetArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Specifies whether message threading is enabled for the configuration set. If the value is `ENABLED`, Amazon SES API v2 applies message threading to the emails that you send using the configuration set. If the value is `DISABLED`, Amazon SES API v2 does not apply message threading, and removes any `X-SES-CONVERSATION-ID` header from your emails. You must specify this value when you create a configuration set that uses message threading. |
| `ReplyToLocalPartPrefix` | string | no | length 0..16; pattern `^\A([A-Za-z0-9]([A-Za-z0-9_-]*[A-Za-z0-9])?)?\z$` | The prefix of the local part of the `Reply-To` address that Amazon SES API v2 adds to your emails. Amazon SES API v2 adds a hyphen and a unique token after the prefix. For example, the prefix `support` results in a local part such as `support-kNq7z3xQ1FbTvY8m_cPqRs2LwXaHdEuJgVoTiZbK`.<br>The prefix can have a maximum of 16 characters. It can contain letters (A-Z, a-z), digits (0-9), hyphens (-), and underscores (\_). It must start and end with a letter or a digit. An empty value, or no value, means that the local part has the token only. |
| `ReplyToDisplayName` | string | no | length 0..64; pattern `^\A[^\r\n"\\]*\z$` | The display name that Amazon SES API v2 adds to the `Reply-To` header of your emails. Email clients show this name next to the reply address. For example, the display name `Example Support` results in the header `Reply-To: Example Support <support-kNq7z3xQ1FbTvY8m_cPqRs2LwXaHdEuJgVoTiZbK@mail.example.com>`.<br>The display name can have a maximum of 64 characters. It cannot contain carriage returns, line feeds, double quotes ("), or backslashes (\). An empty value, or no value, means that Amazon SES API v2 does not add a display name. |
| `ReplyRuleSetArn` | string | no | length 20..1011; pattern `^arn:(aws\|aws-[a-z-]+):ses:[a-z]{2,4}-[a-z-]+-[0-9]:[0-9]{1,20}:mailmanager-rule-set/rs-[a-z0-9]{24,62}$` | The Amazon Resource Name (ARN) of the Mail Manager rule set that processes the replies to your emails. The rule set must exist in your account, in the same Amazon Web Services Region and partition as the configuration set. For example, `arn:aws:ses:us-east-1:123456789012:mailmanager-rule-set/rs-wpdy6onuostm2jc5eluoqv61`.<br>You must specify this value when you create a configuration set that uses message threading. |

### MultiRegionEndpoint

- Kind: structure
- An object that contains multi-region endpoint (global-endpoint) properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | no | length 1..64; pattern `^[\w\-_]+$` | The name of the multi-region endpoint (global-endpoint). |
| `Status` | [Status](shapes-2.md#status) | no |  | The status of the multi-region endpoint (global-endpoint).<br>- `CREATING` – The resource is being provisioned.<br>- `READY` – The resource is ready to use.<br>- `FAILED` – The resource failed to be provisioned.<br>- `DELETING` – The resource is being deleted as requested. |
| `EndpointId` | string | no |  | The ID of the multi-region endpoint (global-endpoint). |
| `Regions` | list<string> | no |  | Primary and secondary regions between which multi-region endpoint splits sending traffic. |
| `CreatedTimestamp` | timestamp | no |  | The time stamp of when the multi-region endpoint (global-endpoint) was created. |
| `LastUpdatedTimestamp` | timestamp | no |  | The time stamp of when the multi-region endpoint (global-endpoint) was last updated. |

### NoContactListOptions

- Kind: structure
- Specifies that Amazon SES applies no contact list or topic to emails that you send using a configuration set.

(no members)

### OverallVolume

- Kind: structure
- An object that contains information about email that was sent from the selected domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeStatistics` | [VolumeStatistics](shapes-2.md#volumestatistics) | no |  | An object that contains information about the numbers of messages that arrived in recipients' inboxes and junk mail folders. |
| `ReadRatePercent` | double | no |  | The percentage of emails that were sent from the domain that were read by their recipients. |
| `DomainIspPlacements` | list<[DomainIspPlacement](shapes-1.md#domainispplacement)> | no |  | An object that contains inbox and junk mail placement metrics for individual email providers. |

### RecommendationAction

- Kind: structure
- The change that Amazon SES proposes to fix a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | yes |  | A description of the proposed change. |
| `ActionType` | [RecommendationActionType](shapes-2.md#recommendationactiontype) | yes |  | Amazon SES returns `SES_MANAGED` for changes it can make. `CUSTOMER_MANAGED` is reserved. |
| `Status` | [RecommendationActionStatus](shapes-2.md#recommendationactionstatus) | yes |  | The execution status of the action. Amazon SES returns `PENDING`, `IN_PROGRESS`, or `SUCCESS`. `FAILED` is reserved. `SUCCESS` means the action completed. The recommendation becomes `FIXED` when its success condition is met. The recommendation's status reflects its lifecycle, including any decision you record. |
| `Reversibility` | [RecommendationActionReversibility](shapes-2.md#recommendationactionreversibility) | no |  | Whether the change itself is reversible. Undo through `UpdateRecommendation` is unavailable, including for actions marked `REVERSIBLE`. |

### RecommendationActionMode

- Kind: enum

| Value | Description |
|---|---|
| `MANUAL` |  |
| `AUTO` |  |

### RecommendationActionReversibility

- Kind: enum

| Value | Description |
|---|---|
| `REVERSIBLE` |  |
| `NOT_REVERSIBLE` |  |

### RecommendationActionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### RecommendationActionType

- Kind: enum

| Value | Description |
|---|---|
| `SES_MANAGED` |  |
| `CUSTOMER_MANAGED` |  |

### RecommendationDecision

- Kind: enum

| Value | Description |
|---|---|
| `ACCEPTED` |  |
| `REJECTED` |  |
| `REVERTED` |  |

### RecommendationDetails

- Kind: structure
- Details about a recommendation, including its deliverability category, success condition, and proposed action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationId` | string | yes | length 1..64 | The ID of the recommendation. |
| `Title` | string | no | length 1..128 | A one-line summary of the recommendation. |
| `ResourceArn` | string | no | length 1.. | The optional `ARN` of the resource affected by the recommendation. |
| `Type` | [RecommendationType](shapes-1.md#recommendationtype) | no |  | The recommendation type. |
| `Description` | string | no |  | A description of the problem and how to address it. |
| `Status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | yes |  | The status of the recommendation. |
| `Impact` | [RecommendationImpact](shapes-1.md#recommendationimpact) | no |  | How much the problem affects your sending: `NONE`, `LOW`, `MEDIUM`, `HIGH`, or `CRITICAL`. |
| `Vital` | [HealthVitalName](shapes-2.md#healthvitalname) | no |  | The aspect of email deliverability that the recommendation concerns: `READINESS`, `DELIVERY`, or `ENGAGEMENT`. |
| `SuccessCondition` | string | no |  | The condition that must be met for Amazon SES to mark the recommendation `FIXED`. |
| `CreatedTimestamp` | timestamp | no |  | The time when Amazon SES first found the problem. |
| `LastUpdatedTimestamp` | timestamp | no |  | The time when the recommendation last changed. |
| `Action` | [RecommendationAction](shapes-2.md#recommendationaction) | no |  | The optional change that Amazon SES proposes to fix the recommendation. |

### RecommendationEvent

- Kind: structure
- An event in the history of a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | yes |  | The ID of the event. |
| `Type` | [RecommendationEventType](shapes-2.md#recommendationeventtype) | yes |  | The type of the event: `EVIDENCE`, `ACTION`, or `OUTCOME`. |
| `Timestamp` | timestamp | yes |  | The time when the event occurred. |
| `Description` | string | yes |  | A sentence that describes the event. |
| `Metadata` | map<string, list<string>> | no | length 0..20 | Data about the event that depends on the recommendation type, such as the email addresses or message IDs in the evidence. Each name has one or more values. |

### RecommendationEventType

- Kind: enum
- The type of a recommendation event. `EVIDENCE` records what Amazon SES observed. `ACTION` records a decision or a change. `OUTCOME` records what Amazon SES observed after a change.

| Value | Description |
|---|---|
| `EVIDENCE` |  |
| `ACTION` |  |
| `OUTCOME` |  |

### ReputationEntity

- Kind: structure
- An object that contains information about a reputation entity, including its reference, type, policy, status records, and reputation impact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReputationEntityReference` | string | no | length 1.. | The unique identifier for the reputation entity. For resource-type entities, this is the Amazon Resource Name (ARN) of the resource. |
| `ReputationEntityType` | [ReputationEntityType](shapes-1.md#reputationentitytype) | no |  | The type of reputation entity. Currently, only `RESOURCE` type entities are supported. |
| `ReputationManagementPolicy` | string | no | length 1.. | The Amazon Resource Name (ARN) of the reputation management policy applied to this entity. This is an Amazon Web Services Amazon SES-managed policy. |
| `CustomerManagedStatus` | [StatusRecord](shapes-2.md#statusrecord) | no |  | The customer-managed status record for this reputation entity, including the current status, cause description, and last updated timestamp. |
| `AwsSesManagedStatus` | [StatusRecord](shapes-2.md#statusrecord) | no |  | The Amazon Web Services Amazon SES-managed status record for this reputation entity, including the current status, cause description, and last updated timestamp. |
| `SendingStatusAggregate` | [SendingStatus](shapes-2.md#sendingstatus) | no |  | The aggregate sending status that determines whether the entity is allowed to send emails. This status is derived from both the customer-managed and Amazon Web Services Amazon SES-managed statuses. If either the customer-managed status or the Amazon Web Services Amazon SES-managed status is `DISABLED`, the aggregate status will be `DISABLED` and the entity will not be allowed to send emails. When the customer-managed status is set to `REINSTATED`, the entity can continue sending even if there are active reputation findings, provided the Amazon Web Services Amazon SES-managed status also permits sending. The entity can only send emails when both statuses permit sending. |
| `ReputationImpact` | [RecommendationImpact](shapes-1.md#recommendationimpact) | no |  | The reputation impact level for this entity, representing the highest impact reputation finding currently active. Reputation findings can be retrieved using the `ListRecommendations` operation. |

### SOARecord

- Kind: structure
- An object that contains information about the start of authority (SOA) record associated with the identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryNameServer` | string | no |  | Primary name server specified in the SOA record. |
| `AdminEmail` | string | no |  | Administrative contact email from the SOA record. |
| `SerialNumber` | long | no | model default `0` | Serial number from the SOA record. |

### ScalingMode

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `MANAGED` |  |

### SendQuota

- Kind: structure
- An object that contains information about the per-day and per-second sending limits for your Amazon SES account in the current Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max24HourSend` | double | no | model default `0` | The maximum number of emails that you can send in the current Amazon Web Services Region over a 24-hour period. A value of -1 signifies an unlimited quota. (This value is also referred to as your sending quota.) |
| `MaxSendRate` | double | no | model default `0` | The maximum number of emails that you can send per second in the current Amazon Web Services Region. This value is also called your maximum sending rate or your maximum TPS (transactions per second) rate. |
| `SentLast24Hours` | double | no | model default `0` | The number of emails sent from your Amazon SES account in the current Amazon Web Services Region over the past 24 hours. |

### SendingOptions

- Kind: structure
- Used to enable or disable email sending for messages that use this configuration set in the current Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SendingEnabled` | boolean | no | model default `false` | If `true`, email sending is enabled for the configuration set. If `false`, email sending is disabled for the configuration set. |

### SendingPausedException

- Kind: structure (error, client, HTTP 400)
- The message can't be sent because the account's ability to send email is currently paused.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SendingStatus

- Kind: enum
- The sending status for a reputation entity. This can be one of the following:<br>- `ENABLED` – Sending is allowed for this entity.<br>- `DISABLED` – Sending is prevented for this entity.<br>- `REINSTATED` – Sending is allowed even if there are active reputation findings.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `REINSTATED` |  |
| `DISABLED` |  |

### SharedPoolDeliveryMode

- Kind: enum
- The shared pool delivery mode for a configuration set. See `DeliveryOptions$SharedPoolDeliveryMode` for the list of supported values and their meanings.

| Value | Description |
|---|---|
| `GLOBAL` |  |
| `REGIONAL` |  |
| `ACCOUNT` |  |

### SignatureFormat

- Kind: enum
- The format of the S/MIME signature that's applied to a message. The following value is supported:<br>- `DETACHED` – The signature is carried in a separate MIME part alongside the signed content.

| Value | Description |
|---|---|
| `DETACHED` |  |

### SigningScheme

- Kind: union
- Specifies the signing scheme to apply to messages sent with a configuration set. This is a union type, so you specify exactly one of its members.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultScheme` | [DefaultSigningScheme](shapes-1.md#defaultsigningscheme) | no |  | Use the default signing behavior. When you select this option, Amazon SES API v2 doesn't add an S/MIME signature to messages sent with the configuration set. |
| `SmimeScheme` | [SmimeSigningScheme](shapes-2.md#smimesigningscheme) | no |  | Sign messages sent with the configuration set using S/MIME. For signing to apply, the email identity used to send a message must have an active S/MIME certificate association. |

### SmimeSigningScheme

- Kind: structure
- Specifies that Amazon SES API v2 signs messages sent with the configuration set using S/MIME.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SignatureFormat` | [SignatureFormat](shapes-2.md#signatureformat) | no |  | The format of the S/MIME signature that Amazon SES API v2 applies to messages. |

### SnsDestination

- Kind: structure
- An object that defines an Amazon SNS destination for email events. You can use Amazon SNS to send notifications when certain email events occur.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | yes | length 1.. | The Amazon Resource Name (ARN) of the Amazon SNS topic to publish email events to. For more information about Amazon SNS topics, see the [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/CreateTopic.html). |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### Status

- Kind: enum
- The status of the multi-region endpoint (global-endpoint).<br>- `CREATING` – The resource is being provisioned.<br>- `READY` – The resource is ready to use.<br>- `FAILED` – The resource failed to be provisioned.<br>- `DELETING` – The resource is being deleted as requested.

| Value | Description |
|---|---|
| `CREATING` |  |
| `READY` |  |
| `FAILED` |  |
| `DELETING` |  |

### StatusRecord

- Kind: structure
- An object that contains status information for a reputation entity, including the current status, cause description, and timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SendingStatus](shapes-2.md#sendingstatus) | no |  | The current sending status. This can be one of the following:<br>- `ENABLED` – Sending is allowed.<br>- `DISABLED` – Sending is prevented.<br>- `REINSTATED` – Sending is allowed even with active reputation findings. |
| `Cause` | string | no | length 1..512 | A description of the reason for the current status, or null if no specific cause is available. |
| `LastUpdatedTimestamp` | timestamp | no |  | The timestamp when this status was last updated. |

### SubscriptionStatus

- Kind: enum

| Value | Description |
|---|---|
| `OPT_IN` |  |
| `OPT_OUT` |  |

### SuppressedDestination

- Kind: structure
- An object that contains information about an email address that is on the suppression list for your account or for a specific tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailAddress` | string | yes |  | The email address that is on the suppression list for your account or for a specific tenant. |
| `Reason` | [SuppressionListReason](shapes-2.md#suppressionlistreason) | yes |  | The reason that the address was added to the suppression list for your account or for a specific tenant. |
| `LastUpdateTime` | timestamp | yes |  | The date and time when the suppressed destination was last updated, shown in Unix time format. |
| `Attributes` | [SuppressedDestinationAttributes](shapes-2.md#suppresseddestinationattributes) | no |  | An optional value that can contain additional information about the reasons that the address was added to the suppression list for your account or for a specific tenant. |
| `TenantName` | string | no | length 1.. | The name of the tenant that the suppressed destination belongs to. This field is present only when the suppressed destination is on a tenant's suppression list. |

### SuppressedDestinationAttributes

- Kind: structure
- An object that contains additional attributes that are related an email address that is on the suppression list for your account or for a specific tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MessageId` | string | no |  | The unique identifier of the email message that caused the email address to be added to the suppression list for your account or for a specific tenant. |
| `FeedbackId` | string | no |  | A unique identifier that's generated when an email address is added to the suppression list for your account or for a specific tenant. |

### SuppressedDestinationSummary

- Kind: structure
- A summary that describes the suppressed email address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmailAddress` | string | yes |  | The email address that's on the suppression list for your account or for a specific tenant. |
| `Reason` | [SuppressionListReason](shapes-2.md#suppressionlistreason) | yes |  | The reason that the address was added to the suppression list for your account or for a specific tenant. |
| `LastUpdateTime` | timestamp | yes |  | The date and time when the suppressed destination was last updated, shown in Unix time format. |

### SuppressionAttributes

- Kind: structure
- An object that contains information about the email address suppression preferences for your account in the current Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuppressedReasons` | list<[SuppressionListReason](shapes-2.md#suppressionlistreason)> | no |  | A list that contains the reasons that email addresses will be automatically added to the suppression list for your account. This list can contain any or all of the following:<br>- `COMPLAINT` – Amazon SES adds an email address to the suppression list for your account when a message sent to that address results in a complaint.<br>- `BOUNCE` – Amazon SES adds an email address to the suppression list for your account when a message sent to that address results in a hard bounce. |
| `ValidationAttributes` | [SuppressionValidationAttributes](shapes-2.md#suppressionvalidationattributes) | no |  |  |

### SuppressionConditionThreshold

- Kind: structure
- Contains Auto Validation settings, allowing you to suppress sending to specific destination(s) if they do not meet required threshold. For details on Auto Validation, see [Auto Validation](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/email-validation.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionThresholdEnabled` | [FeatureStatus](shapes-1.md#featurestatus) | yes |  | Indicates whether Auto Validation is enabled for suppression. Set to `ENABLED` to enable the Auto Validation feature, or set to `DISABLED` to disable it. |
| `OverallConfidenceThreshold` | [SuppressionConfidenceThreshold](shapes-2.md#suppressionconfidencethreshold) | no |  | The overall confidence threshold used to determine suppression decisions. |

### SuppressionConfidenceThreshold

- Kind: structure
- Contains the confidence threshold settings for Auto Validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfidenceVerdictThreshold` | [SuppressionConfidenceVerdictThreshold](shapes-2.md#suppressionconfidenceverdictthreshold) | yes |  | The confidence level threshold for suppression decisions. |

### SuppressionConfidenceVerdictThreshold

- Kind: enum
- The confidence level threshold for suppression validation:<br>- `MEDIUM` – Allows emails to be sent to addresses with medium or high delivery likelihood.<br>- `HIGH` – Allows emails to be sent only to addresses with high delivery likelihood.<br>- `MANAGED` – Managed confidence threshold where Amazon SES automatically determines the appropriate level.

| Value | Description |
|---|---|
| `MEDIUM` |  |
| `HIGH` |  |
| `MANAGED` |  |

### SuppressionListDestination

- Kind: structure
- An object that contains details about the action of suppression list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuppressionListImportAction` | [SuppressionListImportAction](shapes-2.md#suppressionlistimportaction) | yes |  | The type of action to perform on the address. The following are possible values:<br>- PUT: add the addresses to the suppression list. If the record already exists, it will override it with the new value.<br>- DELETE: remove the addresses from the suppression list. |

### SuppressionListImportAction

- Kind: enum
- The type of action to perform on the address. The following are possible values:<br>- PUT: add the addresses to the suppression list.<br>- DELETE: remove the address from the suppression list.

| Value | Description |
|---|---|
| `DELETE` |  |
| `PUT` |  |

### SuppressionListReason

- Kind: enum
- The reason that the address was added to the suppression list for your account or for a specific tenant. The value can be one of the following:<br>- `COMPLAINT` – Amazon SES added an email address to the suppression list for your account or for a specific tenant because a message sent to that address results in a complaint.<br>- `BOUNCE` – Amazon SES added an email address to the suppression list for your account or for a specific tenant because a message sent to that address results in a hard bounce.

| Value | Description |
|---|---|
| `BOUNCE` |  |
| `COMPLAINT` |  |

### SuppressionListScope

- Kind: enum
- The suppression scope that determines which suppression list Amazon SES uses. Can be one of the following:<br>- `TENANT` – Use the tenant's own suppression list.<br>- `ACCOUNT` – Use the account-level suppression list.

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `TENANT` |  |

### SuppressionOptions

- Kind: structure
- An object that contains information about the suppression list preferences for your account or for a specific tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuppressedReasons` | list<[SuppressionListReason](shapes-2.md#suppressionlistreason)> | no |  | A list that contains the reasons that email addresses are automatically added to the suppression list for your account or for a specific tenant. This list can contain any or all of the following:<br>- `COMPLAINT` – Amazon SES adds an email address to the suppression list for your account or for a specific tenant when a message sent to that address results in a complaint.<br>- `BOUNCE` – Amazon SES adds an email address to the suppression list for your account or for a specific tenant when a message sent to that address results in a hard bounce. |
| `SuppressionScope` | [SuppressionListScope](shapes-2.md#suppressionlistscope) | no |  | The suppression scope for the configuration set. This overrides the tenant or account suppression scope for emails sent using this configuration set. Can be one of the following:<br>- `TENANT` – Use the tenant's suppression list.<br>- `ACCOUNT` – Use the account-level suppression list. |
| `ValidationOptions` | [SuppressionValidationOptions](shapes-2.md#suppressionvalidationoptions) | no |  |  |

### SuppressionValidationAttributes

- Kind: structure
- Structure containing validation attributes used for suppressing sending to specific destination on account level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionThreshold` | [SuppressionConditionThreshold](shapes-2.md#suppressionconditionthreshold) | yes |  | Specifies the condition threshold settings for account-level suppression. |

### SuppressionValidationOptions

- Kind: structure
- Contains validation options for email address suppression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionThreshold` | [SuppressionConditionThreshold](shapes-2.md#suppressionconditionthreshold) | yes |  | Specifies the condition threshold settings for suppression validation. |

### Tag

- Kind: structure
- An object that defines the tags that are associated with a resource. A tag is a label that you optionally define and associate with a resource. Tags can help you categorize and manage resources in different ways, such as by purpose, owner, environment, or other criteria. A resource can have as many as 50 tags.<br>Each tag consists of a required tag key and an associated tag value, both of which you define. A tag key is a general label that acts as a category for a more specific tag value. A tag value acts as a descriptor within a tag key. A tag key can contain as many as 128 characters. A tag value can contain as many as 256 characters. The characters can be Unicode letters, digits, white space, or one of the following symbols: \_ . : / = + -. The following additional restrictions apply to tags:<br>- Tag keys and values are case sensitive.<br>- For each associated resource, each tag key must be unique and it can have only one value.<br>- The `aws:` prefix is reserved for use by Amazon Web Services; you can’t use it in any tag keys or values that you define. In addition, you can't edit or remove tag keys or values that use this prefix. Tags that use this prefix don’t count against the limit of 50 tags per resource.<br>- You can associate tags with public or shared resources, but the tags are available only for your Amazon Web Services account, not any other accounts that share the resource. In addition, the tags are available only for resources that are located in the specified Amazon Web Services Region for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes |  | One part of a key-value pair that defines a tag. The maximum length of a tag key is 128 characters. The minimum length is 1 character. |
| `Value` | string | yes |  | The optional part of a key-value pair that defines a tag. The maximum length of a tag value is 256 characters. The minimum length is 0 characters. If you don't want a resource to have a specific tag value, don't specify a value for this parameter. If you don't specify a value, Amazon SES sets the value to an empty string. |

### Template

- Kind: structure
- An object that defines the email template to use for an email message, and the values to use for any message variables in that template. An email template is a type of message template that contains content that you want to reuse in email messages that you send. You can specifiy the email template by providing the name or ARN of an email template previously saved in your Amazon SES account or by providing the full template content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | no | length 1.. | The name of the template. You will refer to this name when you send email using the `SendEmail` or `SendBulkEmail` operations. |
| `TemplateArn` | string | no | length 1.. | The Amazon Resource Name (ARN) of the template. |
| `TemplateContent` | [EmailTemplateContent](shapes-1.md#emailtemplatecontent) | no |  | The content of the template.<br>Note:<br>Amazon SES supports only simple substitions when you send email using the `SendEmail` or `SendBulkEmail` operations and you provide the full template content in the request. |
| `TemplateData` | string | no | length 0..262144 | An object that defines the values to use for message variables in the template. This object is a set of key-value pairs. Each key defines a message variable in the template. The corresponding value defines the value to use for that variable. |
| `Headers` | list<[MessageHeader](shapes-1.md#messageheader)> | no | length 0..15 | The list of message headers that will be added to the email message. |
| `Attachments` | list<[Attachment](shapes-1.md#attachment)> | no |  | The List of attachments to include in your email. All recipients will receive the same attachments. |

### Tenant

- Kind: structure
- A structure that contains details about a tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantName` | string | no | length 1.. | The name of the tenant. |
| `TenantId` | string | no |  | A unique identifier for the tenant. |
| `TenantArn` | string | no | length 1.. | The Amazon Resource Name (ARN) of the tenant. |
| `CreatedTimestamp` | timestamp | no |  | The date and time when the tenant was created. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | An array of objects that define the tags (keys and values) associated with the tenant. |
| `SendingStatus` | [SendingStatus](shapes-2.md#sendingstatus) | no |  | The status of sending capability for the tenant:<br>- `ENABLED` – Sending is allowed for the tenant.<br>- `DISABLED` – Sending is prevented for the tenant.<br>- `REINSTATED` – Sending is allowed even if there are active reputation findings. |
| `SuppressionAttributes` | [TenantSuppressionAttributes](shapes-2.md#tenantsuppressionattributes) | no |  | An object that contains information about the suppression list preferences for the tenant. |

### TenantInfo

- Kind: structure
- A structure that contains basic information about a tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantName` | string | no | length 1.. | The name of the tenant. |
| `TenantId` | string | no |  | A unique identifier for the tenant. |
| `TenantArn` | string | no | length 1.. | The Amazon Resource Name (ARN) of the tenant. |
| `CreatedTimestamp` | timestamp | no |  | The date and time when the tenant was created. |
| `SendingStatus` | [SendingStatus](shapes-2.md#sendingstatus) | no |  | The status of sending capability for the tenant:<br>- `ENABLED` – Sending is allowed for the tenant.<br>- `DISABLED` – Sending is prevented for the tenant.<br>- `REINSTATED` – Sending is allowed even if there are active reputation findings. |

### TenantResource

- Kind: structure
- A structure that contains information about a resource associated with a tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of resource associated with the tenant. Valid values are `EMAIL_IDENTITY`, `CONFIGURATION_SET`, or `EMAIL_TEMPLATE`. |
| `ResourceArn` | string | no | length 1.. | The Amazon Resource Name (ARN) of the resource associated with the tenant. |

### TenantSuppressionAttributes

- Kind: structure
- An object that contains the suppression list preferences for a tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuppressedReasons` | list<[SuppressionListReason](shapes-2.md#suppressionlistreason)> | no |  | A list that contains the reasons that email addresses are automatically added to the suppression list for the tenant. This list can contain any or all of the following:<br>- `COMPLAINT` – Amazon SES adds an email address to the suppression list when a message sent to that address results in a complaint.<br>- `BOUNCE` – Amazon SES adds an email address to the suppression list when a message sent to that address results in a hard bounce. |
| `SuppressionScope` | [SuppressionListScope](shapes-2.md#suppressionlistscope) | no |  | The suppression scope for the tenant. Can be one of the following:<br>- `TENANT` – The tenant uses its own suppression list.<br>- `ACCOUNT` – The tenant uses the account-level suppression list.<br>Note:<br>If you don't specify a suppression scope, the tenant defaults to `ACCOUNT` scope and uses the account-level suppression list. |

### TlsPolicy

- Kind: enum
- Specifies whether messages that use the configuration set are required to use Transport Layer Security (TLS). If the value is `REQUIRE`, messages are only delivered if a TLS connection can be established. If the value is `OPTIONAL`, messages can be delivered in plain text if a TLS connection can't be established.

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

### Topic

- Kind: structure
- An interest group, theme, or label within a list. Lists can have multiple topics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicName` | string | yes |  | The name of the topic. |
| `DisplayName` | string | yes |  | The name of the topic the contact will see. |
| `Description` | string | no |  | A description of what the topic is about, which the contact will see. |
| `DefaultSubscriptionStatus` | [SubscriptionStatus](shapes-2.md#subscriptionstatus) | yes |  | The default subscription status to be applied to a contact if the contact has not noted their preference for subscribing to a topic. |
| `SubscriptionManagement` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Specifies whether Amazon SES manages subscriptions for the topic. If the value is `DISABLED`, Amazon SES doesn't add an unsubscribe link or unsubscribe headers for the topic to your emails, and doesn't check subscriptions to the topic before it sends. If you don't specify a value, the topic uses `ENABLED`.<br>You set this value when you create the topic. An `UpdateContactList` request that specifies a different value for an existing topic fails. If you don't specify a value, or you specify the stored value, the stored value doesn't change.<br>A topic whose value is `DISABLED` isn't in `TopicDefaultPreferences`, and isn't in the `TopicPreferences` of a `GetContact` or `ListContacts` response, even when the contact has an explicit preference for it. Amazon SES still stores that preference. |

### TopicFilter

- Kind: structure
- Used for filtering by a specific topic preference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicName` | string | no |  | The name of a topic on which you wish to apply the filter. |
| `UseDefaultIfPreferenceUnavailable` | boolean | no | model default `false` | Notes that the default subscription status should be applied to a contact because the contact has not noted their preference for subscribing to a topic. |

### TopicPreference

- Kind: structure
- The contact's preference for being opted-in to or opted-out of a topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicName` | string | yes |  | The name of the topic. |
| `SubscriptionStatus` | [SubscriptionStatus](shapes-2.md#subscriptionstatus) | yes |  | The contact's subscription status to a topic which is either `OPT_IN` or `OPT_OUT`. |

### TrackingConfigurationOverrides

- Kind: structure
- An object that overrides, for a single email sending request, the engagement tracking settings that would otherwise apply. Use these overrides to turn open tracking or click tracking on or off for an individual message, for example to suppress tracking in a transactional message that you send from an account or a configuration set that has tracking enabled.<br>Without an override, engagement tracking is determined by your account-level `EngagementMetrics` setting, which you configure using the `PutAccountVdmAttributes` operation, by the `EngagementMetrics` setting of the configuration set that the message uses, which you configure using the `PutConfigurationSetVdmOptions` operation, and by whether that configuration set has an event destination whose `MatchingEventTypes` include the `OPEN` or `CLICK` event types.<br>For more information about tracking open and click events, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/event-publishing.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenTrackingEnabled` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Specifies whether Amazon SES tracks when the recipient opens this message. Can be one of the following:<br>- `ENABLED` – Amazon SES tracks opens for this message, even when your account-level and configuration set settings don't enable open tracking.<br>- `DISABLED` – Amazon SES doesn't track opens for this message, even when your account-level or configuration set settings enable open tracking. Amazon SES doesn't add the tracking image to the message.<br>If you don't specify this value, Amazon SES uses the open tracking setting that would otherwise apply to the message. |
| `ClickTrackingEnabled` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Specifies whether Amazon SES tracks when the recipient clicks a link in this message. Can be one of the following:<br>- `ENABLED` – Amazon SES tracks clicks for this message, even when your account-level and configuration set settings don't enable click tracking.<br>- `DISABLED` – Amazon SES doesn't track clicks for this message, even when your account-level or configuration set settings enable click tracking. Amazon SES doesn't rewrite the links in the message.<br>If you don't specify this value, Amazon SES uses the click tracking setting that would otherwise apply to the message.<br>Note:<br>Enabling open or click tracking with an override doesn't create an event destination. Amazon SES records the resulting open and click events in VDM, where you can review them using VDM metrics and Message Insights. To also receive these events at a destination that you own, the configuration set that the message uses must have an event destination that publishes open and click events. |

### TrackingOptions

- Kind: structure
- An object that defines the tracking options for a configuration set. When you use the Amazon SES API v2 to send an email, it contains an invisible image that's used to track when recipients open your email. If your email contains links, those links are changed slightly in order to track when recipients click them.<br>These images and links include references to a domain operated by Amazon Web Services. You can optionally configure the Amazon SES to use a domain that you operate for these images and links.<br>This object also holds the message threading options of the configuration set. You must specify `CustomRedirectDomain`, `MessageThreading`, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomRedirectDomain` | string | no | model default `""` | The domain to use for tracking open and click events. This value is optional when you specify `MessageThreading`. |
| `HttpsPolicy` | [HttpsPolicy](shapes-1.md#httpspolicy) | no |  | The https policy to use for tracking open and click events. |
| `MessageThreading` | [MessageThreading](shapes-2.md#messagethreading) | no |  | An object that defines the message threading options for emails that you send using the configuration set. When you enable message threading, Amazon SES API v2 adds a `Reply-To` header and an `X-SES-CONVERSATION-ID` header to each email. Replies from your recipients go to the Mail Manager rule set that you specify. |

### VdmAttributes

- Kind: structure
- The VDM attributes that apply to your Amazon SES account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VdmEnabled` | [FeatureStatus](shapes-1.md#featurestatus) | yes |  | Specifies the status of your VDM configuration. Can be one of the following:<br>- `ENABLED` – Amazon SES enables VDM for your account.<br>- `DISABLED` – Amazon SES disables VDM for your account. |
| `DashboardAttributes` | [DashboardAttributes](shapes-1.md#dashboardattributes) | no |  | Specifies additional settings for your VDM configuration as applicable to the Dashboard. |
| `GuardianAttributes` | [GuardianAttributes](shapes-1.md#guardianattributes) | no |  | Specifies additional settings for your VDM configuration as applicable to the Guardian. |

### VdmOptions

- Kind: structure
- An object that defines the VDM settings that apply to emails that you send using the configuration set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardOptions` | [DashboardOptions](shapes-1.md#dashboardoptions) | no |  | Specifies additional settings for your VDM configuration as applicable to the Dashboard. |
| `GuardianOptions` | [GuardianOptions](shapes-1.md#guardianoptions) | no |  | Specifies additional settings for your VDM configuration as applicable to the Guardian. |

### VerificationError

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_ERROR` |  |
| `DNS_SERVER_ERROR` |  |
| `HOST_NOT_FOUND` |  |
| `TYPE_NOT_FOUND` |  |
| `INVALID_VALUE` |  |
| `REPLICATION_ACCESS_DENIED` |  |
| `REPLICATION_PRIMARY_NOT_FOUND` |  |
| `REPLICATION_PRIMARY_BYO_DKIM_NOT_SUPPORTED` |  |
| `REPLICATION_REPLICA_AS_PRIMARY_NOT_SUPPORTED` |  |
| `REPLICATION_PRIMARY_INVALID_REGION` |  |

### VerificationInfo

- Kind: structure
- An object that contains additional information about the verification status for the identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastCheckedTimestamp` | timestamp | no |  | The last time a verification attempt was made for this identity. |
| `LastSuccessTimestamp` | timestamp | no |  | The last time a successful verification was made for this identity. |
| `ErrorType` | [VerificationError](shapes-2.md#verificationerror) | no |  | Provides the reason for the failure describing why Amazon SES was not able to successfully verify the identity. Below are the possible values:<br>- `INVALID_VALUE` – Amazon SES was able to find the record, but the value contained within the record was invalid. Ensure you have published the correct values for the record.<br>- `TYPE_NOT_FOUND` – The queried hostname exists but does not have the requested type of DNS record. Ensure that you have published the correct type of DNS record.<br>- `HOST_NOT_FOUND` – The queried hostname does not exist or was not reachable at the time of the request. Ensure that you have published the required DNS record(s).<br>- `SERVICE_ERROR` – A temporary issue is preventing Amazon SES from determining the verification status of the domain.<br>- `DNS_SERVER_ERROR` – The DNS server encountered an issue and was unable to complete the request.<br>- `REPLICATION_ACCESS_DENIED` – The verification failed because the user does not have the required permissions to replicate the DKIM key from the primary region. Ensure you have the necessary permissions in both primary and replica regions.<br>- `REPLICATION_PRIMARY_NOT_FOUND` – The verification failed because no corresponding identity was found in the specified primary region. Ensure the identity exists in the primary region before attempting replication.<br>- `REPLICATION_PRIMARY_BYO_DKIM_NOT_SUPPORTED` – The verification failed because the identity in the primary region is configured with Bring Your Own DKIM (BYODKIM). DKIM key replication is only supported for identities using Easy DKIM.<br>- `REPLICATION_REPLICA_AS_PRIMARY_NOT_SUPPORTED` – The verification failed because the specified primary identity is a replica of another identity, and multi-level replication is not supported; the primary identity must be a non-replica identity.<br>- `REPLICATION_PRIMARY_INVALID_REGION` – The verification failed due to an invalid primary region specified. Ensure you provide a valid Amazon Web Services region where Amazon SES is available and different from the replica region. |
| `SOARecord` | [SOARecord](shapes-2.md#soarecord) | no |  | An object that contains information about the start of authority (SOA) record associated with the identity. |

### VerificationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `TEMPORARY_FAILURE` |  |
| `NOT_STARTED` |  |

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
| `NOT_APPLICABLE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
