---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json
---

# Amazon Simple Email Service operations (sesv2) (part 3/3)

## Signature / Usage

Operations of `sesv2` (sdkId `SESv2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateDnsSetupUrl`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v2/email/identities/{EmailIdentity}/dns-setup-url HTTP/1.1
```

## Options / Props

### `CreateDnsSetupUrl`

- Returns a DNS setup URL that you open at the DNS provider of a domain identity to review and approve the DNS records that Amazon SES recommends. Amazon SES doesn't write any DNS records itself. Your DNS provider publishes them only after you approve them there.<br>To choose which record sets to request, supply the matching block in the request. You can request the following record sets:<br>- `Dkim` – Easy DKIM.<br>- `MailFrom` – A custom MAIL FROM domain.<br>- `Dmarc` – Domain-based Message Authentication, Reporting, and Conformance (DMARC).<br>- `Tracking` – Open and click tracking.<br>- `Bimi` – Brand Indicators for Message Identification (BIMI).<br>You must supply at least one of these blocks. If you don't, the request returns a `BadRequestException`.<br>For each record set that you request, the `SetupRecords` field in the response reports whether that set was `INCLUDED` in the URL or `SKIPPED`. When a set is skipped, the field also reports the reason.<br>Amazon SES skips a record set for one of the following reasons:<br>- The records already exist, and Amazon SES keeps them.<br>- The records would conflict with records that Amazon SES manages, or Amazon SES can't resolve the DNS name.<br>- The identity has nothing to publish for the set.<br>- The identity doesn't use Easy DKIM for signing.<br>The response includes `SetupUrl` only when at least one requested record set is `INCLUDED`. When no record set is included, the response omits `SetupUrl` and reports the outcome for each requested set. For manual setup, get the DKIM tokens and MAIL FROM domain from `GetEmailIdentity`.<br>The `EmailIdentity` that you specify must be a domain identity in your account. If you specify an email address identity, the request returns a `BadRequestException`. If the domain identity doesn't exist in your account, the request returns a `NotFoundException`.<br>If the domain's DNS provider doesn't support automatic setup, the request returns a `DnsSetupNotSupportedException`.
- HTTP: `POST /v2/email/identities/{EmailIdentity}/dns-setup-url` (success 200)
- CLI: `aws sesv2 create-dns-setup-url`
- boto3: `create_dns_setup_url` (client `sesv2`)
- IAM actions: `ses:CreateDnsSetupUrl`

Request (`CreateDnsSetupUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The domain identity that the DNS records apply to. This must be a domain identity in your account. |
| `Dkim` | [DnsSetupDkim](shapes-2.md#dnssetupdkim) | body | no |  | Include this block to request the Easy DKIM CNAME records for the identity. |
| `MailFrom` | [DnsSetupMailFrom](shapes-2.md#dnssetupmailfrom) | body | no |  | Include this block to request the MX and Sender Policy Framework (SPF) records for the identity's custom MAIL FROM domain. |
| `Dmarc` | [DnsSetupDmarc](shapes-2.md#dnssetupdmarc) | body | no |  | Include this block to request a Domain-based Message Authentication, Reporting, and Conformance (DMARC) record for the identity. Amazon SES leaves this record out when a DMARC record already exists at the identity, or at a parent domain whose DMARC policy a receiver would apply. |
| `Tracking` | [DnsSetupTracking](shapes-2.md#dnssetuptracking) | body | no |  | Include this block to request the open and click tracking CNAME record for the identity, at the subdomain that you specify. |
| `Bimi` | [DnsSetupBimi](shapes-2.md#dnssetupbimi) | body | no |  | Include this block to request a Brand Indicators for Message Identification (BIMI) record for the identity, at `default._bimi` below the domain identity. Amazon SES leaves this record out when a BIMI record already exists there, or is inherited from the identity's organizational domain. |

Response (`CreateDnsSetupUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SetupUrl` | string | body | length 1..8000; sensitive | The setup URL to open at the DNS provider to approve the record updates. This field is present only when at least one requested record set is `INCLUDED`. |
| `SetupRecords` | [DnsSetupRecords](shapes-2.md#dnssetuprecords) | body |  | The outcome for each requested record set. There is one entry for each block that you supplied in the request. |
| `DnsProvider` | string | body |  | This field contains the name of the DNS provider that Amazon SES identified for the domain. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DnsSetupNotSupportedException`](shapes-2.md#dnssetupnotsupportedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetHealth`

- Retrieves the health of your Amazon SES account in the current Amazon Web Services Region: a score out of 100, its status, and the state of each vital. For each vital, the response lists the issues that lower its score and the recommendations that fix them.
- HTTP: `GET /v2/email/vdm/health` (success 200)
- CLI: `aws sesv2 get-health`
- boto3: `get_health` (client `sesv2`)
- IAM actions: `ses:GetHealth`

Request (`GetHealthRequest`):

(no members)

Response (`GetHealthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Score` | integer | body | range 0..100 | The health score, out of 100. It is the sum of the vitals' scores, and the vitals' `MaxScore` values add up to 100 when fully scored. Absent when Amazon SES has no account health score to report. |
| `Status` | [HealthStatus](shapes-2.md#healthstatus) | body |  | The account health status. Amazon SES returns `HEALTHY`, `INFO`, `WARNING`, or `INSUFFICIENT_DATA`. |
| `LastUpdatedTimestamp` | timestamp | body |  | The time when Amazon SES last updated the health of the account. |
| `Vitals` | list<[HealthVital](shapes-2.md#healthvital)> | body | length 0..3 | The deliverability categories that make up your account health score. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetRecommendation`

- Retrieves details about a recommendation for your Amazon SES account in the current Amazon Web Services Region.
- HTTP: `GET /v2/email/vdm/recommendations/{RecommendationId}` (success 200)
- CLI: `aws sesv2 get-recommendation`
- boto3: `get_recommendation` (client `sesv2`)
- IAM actions: `ses:GetRecommendation`

Request (`GetRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RecommendationId` | string | uri | yes | length 1..64 | The ID of the recommendation to retrieve. |

Response (`GetRecommendationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Recommendation` | [RecommendationDetails](shapes-2.md#recommendationdetails) | body |  | The details of the requested recommendation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListConfigurationSets`

- List all of the configuration sets associated with your account in the current region.<br>Configuration sets are groups of rules that you can apply to the emails you send. You apply a configuration set to an email by including a reference to the configuration set in the headers of the email. When you apply a configuration set to an email, all of the rules in that configuration set are applied to the email.
- HTTP: `POST /v2/email/list-configuration-sets` (success 200)
- CLI: `aws sesv2 list-configuration-sets`
- boto3: `list_configuration_sets` (client `sesv2`)
- IAM actions: `ses:ListConfigurationSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListConfigurationSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filter` | map<[ConfigurationSetFilterKey](shapes-1.md#configurationsetfilterkey), string> | body | no |  | An object that contains filters to apply when listing configuration sets. You can filter by a substring of the configuration set name. |
| `NextToken` | string | body | no |  | A token returned from a previous call to `ListConfigurationSets` to indicate the position in the list of configuration sets. |
| `PageSize` | integer | body | no |  | The number of results to show in a single call to `ListConfigurationSets`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results. |

Response (`ListConfigurationSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSets` | list<string> | body |  | An array that contains all of the configuration sets in your Amazon SES account in the current Amazon Web Services Region. |
| `NextToken` | string | body |  | A token that indicates that there are additional configuration sets to list. To view additional configuration sets, issue another request to `ListConfigurationSets`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListContactLists`

- Lists all of the contact lists available.<br>If your output includes a "NextToken" field with a string value, this indicates there may be additional contacts on the filtered list - regardless of the number of contacts returned.
- HTTP: `GET /v2/email/contact-lists` (success 200)
- CLI: `aws sesv2 list-contact-lists`
- boto3: `list_contact_lists` (client `sesv2`)
- IAM actions: `ses:ListContactLists`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListContactListsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PageSize` | integer | query `PageSize` | no |  | Maximum number of contact lists to return at once. Use this parameter to paginate results. If additional contact lists exist beyond the specified limit, the `NextToken` element is sent in the response. Use the `NextToken` value in subsequent requests to retrieve additional lists. |
| `NextToken` | string | query `NextToken` | no |  | A string token indicating that there might be additional contact lists available to be listed. Use the token provided in the Response to use in the subsequent call to ListContactLists with the same parameters to retrieve the next page of contact lists. |

Response (`ListContactListsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContactLists` | list<[ContactList](shapes-1.md#contactlist)> | body |  | The available contact lists. |
| `NextToken` | string | body |  | A string token indicating that there might be additional contact lists available to be listed. Copy this token to a subsequent call to `ListContactLists` with the same parameters to retrieve the next page of contact lists. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListRecommendationEvents`

- Lists the history of a recommendation in your Amazon SES account in the current Amazon Web Services Region: what Amazon SES observed, each decision and change, and what Amazon SES observed after a change.
- HTTP: `POST /v2/email/vdm/recommendations/{RecommendationId}/events/list` (success 200)
- CLI: `aws sesv2 list-recommendation-events`
- boto3: `list_recommendation_events` (client `sesv2`)
- IAM actions: `ses:ListRecommendationEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Events`, pageSize `PageSize`

Request (`ListRecommendationEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RecommendationId` | string | uri | yes | length 1..64 | The ID of the recommendation whose history you want to list. |
| `Type` | [RecommendationEventType](shapes-2.md#recommendationeventtype) | body | no |  | Lists only the events of this type. Without it, the list has every type. |
| `SortOrder` | [SortOrder](shapes-2.md#sortorder) | body | no |  | The order of the events by `Timestamp`. The default is `DESCENDING`, which lists the newest event first. |
| `NextToken` | string | body | no |  | A token returned from a previous call to `ListRecommendationEvents` to indicate the position in the list of events. |
| `PageSize` | integer | body | no |  | The maximum number of events to return in one call. Specify a value between 1 and 100. If the response includes a `NextToken`, use it to continue listing events. |

Response (`ListRecommendationEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Events` | list<[RecommendationEvent](shapes-2.md#recommendationevent)> | body |  | The events on this page. An empty page can still include a `NextToken`. |
| `NextToken` | string | body |  | A token that indicates that there are additional events to list. To view additional events, issue another request to `ListRecommendationEvents`, and pass this token in the `NextToken` parameter. A page can contain fewer events than the page size, or none, and still include a token. The last page has no token. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateRecommendation`

- Records your decision on a recommendation in your Amazon SES account in the current Amazon Web Services Region. `ACCEPTED` lets Amazon SES make the change that the recommendation's action describes. `REJECTED` declines the change.<br>A successful response confirms that your decision is recorded. Action execution is asynchronous. Use `GetRecommendation` to check progress. An action status of `SUCCESS` means the action completed. A recommendation status of `FIXED` means the success condition has been met.<br>Retry a failed request with the same decision. Repeating a recorded decision preserves it. Retrying `ACCEPTED` can resume action execution.<br>`ConflictException` indicates that the decision conflicts with the recommendation's current state. `BadRequestException` indicates a request with no decision to record, because it omits the optional `Status`. `NotFoundException` indicates that the recommendation or action is unavailable.
- HTTP: `PUT /v2/email/vdm/recommendations/{RecommendationId}` (success 200)
- CLI: `aws sesv2 update-recommendation`
- boto3: `update_recommendation` (client `sesv2`)
- IAM actions: `ses:UpdateRecommendation`

Request (`UpdateRecommendationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RecommendationId` | string | uri | yes | length 1..64 | The ID of the recommendation that you decide on. |
| `Status` | [RecommendationDecision](shapes-2.md#recommendationdecision) | body | no |  | Your decision. Specify `ACCEPTED` or `REJECTED`. Omitting `Status` returns `BadRequestException`.<br>`REVERTED` is reserved. Sending it for an existing action returns `ConflictException`. |

Response (`UpdateRecommendationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/sesv2/2019-09-27/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sesv2/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
