---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json
---

# Amazon Simple Email Service operations (sesv2) (part 2/3)

## Signature / Usage

Operations of `sesv2` (sdkId `SESv2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetSuppressedDestination`

- Retrieves information about a specific email address that's on the suppression list for your account or for a specific tenant. To target a tenant's suppression list, specify the `TenantName` parameter. If you omit `TenantName`, the operation targets the account-level suppression list.
- HTTP: `GET /v2/email/suppression/addresses/{EmailAddress}` (success 200)
- CLI: `aws sesv2 get-suppressed-destination`
- boto3: `get_suppressed_destination` (client `sesv2`)
- IAM actions: `ses:GetSuppressedDestination`

Request (`GetSuppressedDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailAddress` | string | uri | yes |  | The email address that's on the suppression list for your account or for the specified tenant. |
| `TenantName` | string | query `TenantName` | no | length 1.. | The name of the tenant whose suppression list you want to query. If you omit this parameter, the operation targets the account-level suppression list. |

Response (`GetSuppressedDestinationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SuppressedDestination` | [SuppressedDestination](shapes-2.md#suppresseddestination) | body |  | An object containing information about the suppressed email address. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetTenant`

- Get information about a specific tenant, including the tenant's name, ID, ARN, creation timestamp, tags, sending status, and suppression attributes.
- HTTP: `POST /v2/email/tenants/get` (success 200)
- CLI: `aws sesv2 get-tenant`
- boto3: `get_tenant` (client `sesv2`)
- IAM actions: `ses:GetTenant`

Request (`GetTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantName` | string | body | yes | length 1.. | The name of the tenant to retrieve information about. |

Response (`GetTenantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tenant` | [Tenant](shapes-2.md#tenant) | body |  | A structure that contains details about the tenant. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListContacts`

- Lists the contacts present in a specific contact list.
- HTTP: `POST /v2/email/contact-lists/{ContactListName}/contacts/list` (success 200)
- CLI: `aws sesv2 list-contacts`
- boto3: `list_contacts` (client `sesv2`)
- IAM actions: `ses:GetContact`, `ses:ListContacts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListContactsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContactListName` | string | uri | yes |  | The name of the contact list. |
| `Filter` | [ListContactsFilter](shapes-2.md#listcontactsfilter) | body | no |  | A filter that can be applied to a list of contacts. |
| `PageSize` | integer | body | no |  | The number of contacts that may be returned at once, which is dependent on if there are more or less contacts than the value of the PageSize. Use this parameter to paginate results. If additional contacts exist beyond the specified limit, the `NextToken` element is sent in the response. Use the `NextToken` value in subsequent requests to retrieve additional contacts. |
| `NextToken` | string | body | no |  | A string token indicating that there might be additional contacts available to be listed. Use the token provided in the Response to use in the subsequent call to ListContacts with the same parameters to retrieve the next page of contacts. |
| `AttributesToGet` | list<string> | body | no | length 0..20 | The names of the contact attributes to return in the `AttributesData` of each contact. You can specify up to 20 names. You can use this parameter with any filter, or with no filter. If you don't specify this parameter, or if you specify an empty list, `ListContacts` doesn't return attribute data.<br>To return every attribute in the contact attributes schema of the contact list, specify `*` as the only name in the list. If the list contains `*` and any other name, Amazon SES API v2 rejects the request with a `BadRequestException`.<br>If the contact list has a contact attributes schema, each name other than `*` must be an attribute in the schema. Otherwise, Amazon SES API v2 rejects the request with a `BadRequestException`.<br>If the contact list has no schema, each name other than `*` must still be a valid attribute path, or Amazon SES API v2 rejects the request with a `BadRequestException`. A period (.) separates nesting levels, so `address.city` names the `city` value inside `address`, never a key that contains a period. A name can have at most 5 levels, and a level can't be empty, contain `[`, `]`, or `\`, or have whitespace at its start or end. Amazon SES API v2 returns the value at each listed path, nested the same way in `AttributesData`, and `*` returns every top-level key of each contact. A stored key that itself contains a period can be returned only with `*`.<br>A request that specifies one or more names also requires permission for `ses:GetContact` on the contact list, in addition to `ses:ListContacts`. Without that permission, the request fails with an `AccessDeniedException`. |

Response (`ListContactsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Contacts` | list<[Contact](shapes-2.md#contact)> | body |  | The contacts present in a specific contact list. |
| `NextToken` | string | body |  | A string token indicating that there might be additional contacts available to be listed. Copy this token to a subsequent call to `ListContacts` with the same parameters to retrieve the next page of contacts. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListCustomVerificationEmailTemplates`

- Lists the existing custom verification email templates for your account in the current Amazon Web Services Region.<br>For more information about custom verification email templates, see [Using custom verification email templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `GET /v2/email/custom-verification-email-templates` (success 200)
- CLI: `aws sesv2 list-custom-verification-email-templates`
- boto3: `list_custom_verification_email_templates` (client `sesv2`)
- IAM actions: `ses:ListCustomVerificationEmailTemplates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListCustomVerificationEmailTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | A token returned from a previous call to `ListCustomVerificationEmailTemplates` to indicate the position in the list of custom verification email templates. |
| `PageSize` | integer | query `PageSize` | no |  | The number of results to show in a single call to `ListCustomVerificationEmailTemplates`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results.<br>The value you specify has to be at least 1, and can be no more than 50. |

Response (`ListCustomVerificationEmailTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomVerificationEmailTemplates` | list<[CustomVerificationEmailTemplateMetadata](shapes-1.md#customverificationemailtemplatemetadata)> | body |  | A list of the custom verification email templates that exist in your account. |
| `NextToken` | string | body |  | A token indicating that there are additional custom verification email templates available to be listed. Pass this token to a subsequent call to `ListCustomVerificationEmailTemplates` to retrieve the next 50 custom verification email templates. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListDedicatedIpPools`

- List all of the dedicated IP pools that exist in your Amazon Web Services account in the current Region.
- HTTP: `GET /v2/email/dedicated-ip-pools` (success 200)
- CLI: `aws sesv2 list-dedicated-ip-pools`
- boto3: `list_dedicated_ip_pools` (client `sesv2`)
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
| `DedicatedIpPools` | list<string> | body |  | A list of all of the dedicated IP pools that are associated with your Amazon Web Services account in the current Region. |
| `NextToken` | string | body |  | A token that indicates that there are additional IP pools to list. To view additional IP pools, issue another request to `ListDedicatedIpPools`, passing this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListDeliverabilityTestReports`

- Show a list of the predictive inbox placement tests that you've performed, regardless of their statuses. For predictive inbox placement tests that are complete, you can use the `GetDeliverabilityTestReport` operation to view the results.
- HTTP: `GET /v2/email/deliverability-dashboard/test-reports` (success 200)
- CLI: `aws sesv2 list-deliverability-test-reports`
- boto3: `list_deliverability_test_reports` (client `sesv2`)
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

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListDomainDeliverabilityCampaigns`

- Retrieve deliverability data for all the campaigns that used a specific domain to send email during a specified time range. This data is available for a domain only if you enabled the Deliverability dashboard for the domain.
- HTTP: `GET /v2/email/deliverability-dashboard/domains/{SubscribedDomain}/campaigns` (success 200)
- CLI: `aws sesv2 list-domain-deliverability-campaigns`
- boto3: `list_domain_deliverability_campaigns` (client `sesv2`)
- IAM actions: `ses:ListDomainDeliverabilityCampaigns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListDomainDeliverabilityCampaignsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartDate` | timestamp | query `StartDate` | yes |  | The first day that you want to obtain deliverability data for. |
| `EndDate` | timestamp | query `EndDate` | yes |  | The last day that you want to obtain deliverability data for. This value has to be less than or equal to 30 days after the value of the `StartDate` parameter. |
| `SubscribedDomain` | string | uri | yes |  | The domain to obtain deliverability data for. |
| `NextToken` | string | query `NextToken` | no |  | A token that’s returned from a previous call to the `ListDomainDeliverabilityCampaigns` operation. This token indicates the position of a campaign in the list of campaigns. |
| `PageSize` | integer | query `PageSize` | no |  | The maximum number of results to include in response to a single call to the `ListDomainDeliverabilityCampaigns` operation. If the number of results is larger than the number that you specify in this parameter, the response includes a `NextToken` element, which you can use to obtain additional results. |

Response (`ListDomainDeliverabilityCampaignsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainDeliverabilityCampaigns` | list<[DomainDeliverabilityCampaign](shapes-1.md#domaindeliverabilitycampaign)> | body |  | An array of responses, one for each campaign that used the domain to send email during the specified time range. |
| `NextToken` | string | body |  | A token that’s returned from a previous call to the `ListDomainDeliverabilityCampaigns` operation. This token indicates the position of the campaign in the list of campaigns. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListEmailIdentities`

- Returns a list of all of the email identities that are associated with your Amazon Web Services account. An identity can be either an email address or a domain. This operation returns identities that are verified as well as those that aren't. This operation returns identities that are associated with Amazon SES and Amazon Pinpoint.
- HTTP: `POST /v2/email/list-identities` (success 200)
- CLI: `aws sesv2 list-email-identities`
- boto3: `list_email_identities` (client `sesv2`)
- IAM actions: `ses:ListEmailIdentities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListEmailIdentitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filter` | map<[IdentityFilterKey](shapes-1.md#identityfilterkey), string> | body | no |  | An object that contains filters to apply when listing email identities. You can filter by a substring of the identity name, by identity type, or by verification status. |
| `NextToken` | string | body | no |  | A token returned from a previous call to `ListEmailIdentities` to indicate the position in the list of identities. |
| `PageSize` | integer | body | no |  | The number of results to show in a single call to `ListEmailIdentities`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results.<br>The value you specify has to be at least 0, and can be no more than 1000. |

Response (`ListEmailIdentitiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EmailIdentities` | list<[IdentityInfo](shapes-2.md#identityinfo)> | body |  | An array that includes all of the email identities associated with your Amazon Web Services account. |
| `NextToken` | string | body |  | A token that indicates that there are additional configuration sets to list. To view additional configuration sets, issue another request to `ListEmailIdentities`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListEmailIdentityCertificates`

- Lists the S/MIME certificates that are associated with the specified email identity. The results include certificates in all states, such as `PROVISIONING`, `ACTIVE`, `INACTIVE`, `DEPROVISIONING`, and `FAILED`.<br>If a certificate has passed its expiration time, it's returned with a status of `FAILED`.<br>We recommend using pagination to ensure that the operation returns quickly and successfully. When there are more results than fit in a single response, the response includes a `NextToken` value that you use in a subsequent call to retrieve the next set of results.
- HTTP: `POST /v2/email/identity/certificates/list` (success 200)
- CLI: `aws sesv2 list-email-identity-certificates`
- boto3: `list_email_identity_certificates` (client `sesv2`)
- IAM actions: `ses:ListEmailIdentityCertificates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Certificates`, pageSize `PageSize`

Request (`ListEmailIdentityCertificatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | body | yes | length 1.. | The email identity whose certificate associations you want to list. |
| `NextToken` | string | body | no |  | A token returned from a previous call to `ListEmailIdentityCertificates` to indicate the position in the list of certificates. |
| `PageSize` | integer | body | no |  | The number of results to show in a single call to `ListEmailIdentityCertificates`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results. |

Response (`ListEmailIdentityCertificatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Certificates` | list<[IdentityCertificate](shapes-1.md#identitycertificate)> | body |  | An array that contains the certificate associations for the email identity. Each entry includes the from address, the certificate's status, its Amazon Resource Name (ARN), and its expiry time. |
| `NextToken` | string | body |  | A token that indicates that there are additional certificates to list. To view additional certificates, issue another request to `ListEmailIdentityCertificates`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListEmailTemplates`

- Lists the email templates present in your Amazon SES account in the current Amazon Web Services Region.<br>You can execute this operation no more than once per second.
- HTTP: `GET /v2/email/templates` (success 200)
- CLI: `aws sesv2 list-email-templates`
- boto3: `list_email_templates` (client `sesv2`)
- IAM actions: `ses:ListEmailTemplates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListEmailTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | A token returned from a previous call to `ListEmailTemplates` to indicate the position in the list of email templates. |
| `PageSize` | integer | query `PageSize` | no |  | The number of results to show in a single call to `ListEmailTemplates`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results.<br>The value you specify has to be at least 1, and can be no more than 100. |

Response (`ListEmailTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplatesMetadata` | list<[EmailTemplateMetadata](shapes-1.md#emailtemplatemetadata)> | body |  | An array the contains the name and creation time stamp for each template in your Amazon SES account. |
| `NextToken` | string | body |  | A token indicating that there are additional email templates available to be listed. Pass this token to a subsequent `ListEmailTemplates` call to retrieve the next 10 email templates. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListExportJobs`

- Lists all of the export jobs.
- HTTP: `POST /v2/email/list-export-jobs` (success 200)
- CLI: `aws sesv2 list-export-jobs`
- boto3: `list_export_jobs` (client `sesv2`)
- IAM actions: `ses:ListExportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListExportJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | The pagination token returned from a previous call to `ListExportJobs` to indicate the position in the list of export jobs. |
| `PageSize` | integer | body | no |  | Maximum number of export jobs to return at once. Use this parameter to paginate results. If additional export jobs exist beyond the specified limit, the `NextToken` element is sent in the response. Use the `NextToken` value in subsequent calls to `ListExportJobs` to retrieve additional export jobs. |
| `ExportSourceType` | [ExportSourceType](shapes-1.md#exportsourcetype) | body | no |  | A value used to list export jobs that have a certain `ExportSourceType`. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | body | no |  | A value used to list export jobs that have a certain `JobStatus`. |

Response (`ListExportJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ExportJobs` | list<[ExportJobSummary](shapes-1.md#exportjobsummary)> | body |  | A list of the export job summaries. |
| `NextToken` | string | body |  | A string token indicating that there might be additional export jobs available to be listed. Use this token to a subsequent call to `ListExportJobs` with the same parameters to retrieve the next page of export jobs. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListImportJobs`

- Lists all of the import jobs.
- HTTP: `POST /v2/email/import-jobs/list` (success 200)
- CLI: `aws sesv2 list-import-jobs`
- boto3: `list_import_jobs` (client `sesv2`)
- IAM actions: `ses:ListImportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListImportJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ImportDestinationType` | [ImportDestinationType](shapes-1.md#importdestinationtype) | body | no |  | The destination of the import job, which can be used to list import jobs that have a certain `ImportDestinationType`. |
| `NextToken` | string | body | no |  | A string token indicating that there might be additional import jobs available to be listed. Copy this token to a subsequent call to `ListImportJobs` with the same parameters to retrieve the next page of import jobs. |
| `PageSize` | integer | body | no |  | Maximum number of import jobs to return at once. Use this parameter to paginate results. If additional import jobs exist beyond the specified limit, the `NextToken` element is sent in the response. Use the `NextToken` value in subsequent requests to retrieve additional addresses. |

Response (`ListImportJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ImportJobs` | list<[ImportJobSummary](shapes-2.md#importjobsummary)> | body |  | A list of the import job summaries. |
| `NextToken` | string | body |  | A string token indicating that there might be additional import jobs available to be listed. Copy this token to a subsequent call to `ListImportJobs` with the same parameters to retrieve the next page of import jobs. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListMultiRegionEndpoints`

- List the multi-region endpoints (global-endpoints).<br>Only multi-region endpoints (global-endpoints) whose primary region is the AWS-Region where operation is executed will be listed.
- HTTP: `GET /v2/email/multi-region-endpoints` (success 200)
- CLI: `aws sesv2 list-multi-region-endpoints`
- boto3: `list_multi_region_endpoints` (client `sesv2`)
- IAM actions: `ses:ListMultiRegionEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `MultiRegionEndpoints`, pageSize `PageSize`

Request (`ListMultiRegionEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..5000; pattern `^^([A-Za-z0-9+/]{4})*([A-Za-z0-9+/]{2}==\|[A-Za-z0-9+/]{3}=)?$` | A token returned from a previous call to `ListMultiRegionEndpoints` to indicate the position in the list of multi-region endpoints (global-endpoints). |
| `PageSize` | integer | query `PageSize` | no | range 1..1000 | The number of results to show in a single call to `ListMultiRegionEndpoints`. If the number of results is larger than the number you specified in this parameter, the response includes a `NextToken` element that you can use to retrieve the next page of results. |

Response (`ListMultiRegionEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionEndpoints` | list<[MultiRegionEndpoint](shapes-2.md#multiregionendpoint)> | body |  | An array that contains key multi-region endpoint (global-endpoint) properties. |
| `NextToken` | string | body | length 1..5000; pattern `^^([A-Za-z0-9+/]{4})*([A-Za-z0-9+/]{2}==\|[A-Za-z0-9+/]{3}=)?$` | A token indicating that there are additional multi-region endpoints (global-endpoints) available to be listed. Pass this token to a subsequent `ListMultiRegionEndpoints` call to retrieve the next page. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListRecommendations`

- Lists the recommendations present in your Amazon SES account in the current Amazon Web Services Region.<br>You can execute this operation no more than once per second.
- HTTP: `POST /v2/email/vdm/recommendations` (success 200)
- CLI: `aws sesv2 list-recommendations`
- boto3: `list_recommendations` (client `sesv2`)
- IAM actions: `ses:ListRecommendations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filter` | map<[ListRecommendationsFilterKey](shapes-1.md#listrecommendationsfilterkey), string> | body | no | length 1..2 | Use a single filter, or combine `STATUS` with `IMPACT` or `TYPE`. See `ListRecommendationsFilterKey` for the filter keys and their values.<br>Eligible accounts can combine the listed filter keys and use comma-separated `STATUS` values to match any of the specified statuses. The filter `{"VITAL":"DELIVERY","STATUS":"OPEN,PENDING_REVIEW"}` matches delivery recommendations with either status. |
| `NextToken` | string | body | no |  | A token returned from a previous call to `ListRecommendations` to indicate the position in the list of recommendations. |
| `PageSize` | integer | body | no |  | The number of results to show in a single call to `ListRecommendations`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results.<br>The value you specify has to be at least 1, and can be no more than 100. |

Response (`ListRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Recommendations` | list<[Recommendation](shapes-1.md#recommendation)> | body |  | The recommendations applicable to your account. |
| `NextToken` | string | body |  | A string token indicating that there might be additional recommendations available to be listed. Use the token provided in the `ListRecommendationsResponse` to use in the subsequent call to `ListRecommendations` with the same parameters to retrieve the next page of recommendations. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListReputationEntities`

- List reputation entities in your Amazon SES account in the current Amazon Web Services Region. You can filter the results by entity type, reputation impact, sending status, or entity reference prefix.<br>Reputation entities represent resources in your account that have reputation tracking and management capabilities. Use this operation to get an overview of all entities and their current reputation status.
- HTTP: `POST /v2/email/reputation/entities` (success 200)
- CLI: `aws sesv2 list-reputation-entities`
- boto3: `list_reputation_entities` (client `sesv2`)
- IAM actions: `ses:ListReputationEntities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ReputationEntities`, pageSize `PageSize`

Request (`ListReputationEntitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filter` | map<[ReputationEntityFilterKey](shapes-1.md#reputationentityfilterkey), string> | body | no |  | An object that contains filters to apply when listing reputation entities. You can filter by entity type, reputation impact, sending status, or entity reference prefix. |
| `NextToken` | string | body | no |  | A token returned from a previous call to `ListReputationEntities` to indicate the position in the list of reputation entities. |
| `PageSize` | integer | body | no |  | The number of results to show in a single call to `ListReputationEntities`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results. |

Response (`ListReputationEntitiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReputationEntities` | list<[ReputationEntity](shapes-2.md#reputationentity)> | body |  | An array that contains information about the reputation entities in your account. |
| `NextToken` | string | body |  | A token that indicates that there are additional reputation entities to list. To view additional reputation entities, issue another request to `ListReputationEntities`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListResourceTenants`

- List all tenants associated with a specific resource.<br>This operation returns a list of tenants that are associated with the specified resource. This is useful for understanding which tenants are currently using a particular resource such as an email identity, configuration set, or email template.
- HTTP: `POST /v2/email/resources/tenants/list` (success 200)
- CLI: `aws sesv2 list-resource-tenants`
- boto3: `list_resource_tenants` (client `sesv2`)
- IAM actions: `ses:ListResourceTenants`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceTenants`, pageSize `PageSize`

Request (`ListResourceTenantsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes | length 1.. | The Amazon Resource Name (ARN) of the resource to list associated tenants for. |
| `PageSize` | integer | body | no |  | The number of results to show in a single call to `ListResourceTenants`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results. |
| `NextToken` | string | body | no |  | A token returned from a previous call to `ListResourceTenants` to indicate the position in the list of resource tenants. |

Response (`ListResourceTenantsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceTenants` | list<[ResourceTenantMetadata](shapes-1.md#resourcetenantmetadata)> | body |  | An array that contains information about each tenant associated with the resource. |
| `NextToken` | string | body |  | A token that indicates that there are additional tenants to list. To view additional tenants, issue another request to `ListResourceTenants`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListSuppressedDestinations`

- Retrieves a list of email addresses that are on the suppression list for your account or for a specific tenant. To target a tenant's suppression list, specify the `TenantName` parameter. If you omit `TenantName`, the operation targets the account-level suppression list.
- HTTP: `GET /v2/email/suppression/addresses` (success 200)
- CLI: `aws sesv2 list-suppressed-destinations`
- boto3: `list_suppressed_destinations` (client `sesv2`)
- IAM actions: `ses:ListSuppressedDestinations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListSuppressedDestinationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantName` | string | query `TenantName` | no | length 1.. | The name of the tenant whose suppression list you want to retrieve. If you omit this parameter, the operation targets the account-level suppression list. |
| `Reasons` | list<[SuppressionListReason](shapes-2.md#suppressionlistreason)> | query `Reason` | no |  | The factors that caused the email address to be added to the suppression list for your account or for a specific tenant. |
| `StartDate` | timestamp | query `StartDate` | no |  | Used to filter the list of suppressed email destinations so that it only includes addresses that were added to the list after a specific date. |
| `EndDate` | timestamp | query `EndDate` | no |  | Used to filter the list of suppressed email destinations so that it only includes addresses that were added to the list before a specific date. |
| `NextToken` | string | query `NextToken` | no |  | A token returned from a previous call to `ListSuppressedDestinations` to indicate the position in the list of suppressed email addresses. |
| `PageSize` | integer | query `PageSize` | no |  | The number of results to show in a single call to `ListSuppressedDestinations`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results. |

Response (`ListSuppressedDestinationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SuppressedDestinationSummaries` | list<[SuppressedDestinationSummary](shapes-2.md#suppresseddestinationsummary)> | body |  | A list of summaries, each containing a summary for a suppressed email destination. |
| `NextToken` | string | body |  | A token that indicates that there are additional email addresses on the suppression list for your account or for the specified tenant. To view additional suppressed addresses, issue another request to `ListSuppressedDestinations`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListTagsForResource`

- Retrieve a list of the tags (keys and values) that are associated with a specified resource. A tag is a label that you optionally define and associate with a resource. Each tag consists of a required tag key and an optional associated tag value. A tag key is a general label that acts as a category for more specific tag values. A tag value acts as a descriptor within a tag key.
- HTTP: `GET /v2/email/tags` (success 200)
- CLI: `aws sesv2 list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `sesv2`)
- IAM actions: `ses:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | query `ResourceArn` | yes | length 1.. | The Amazon Resource Name (ARN) of the resource that you want to retrieve tag information for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> | body |  | An array that lists all the tags that are associated with the resource. Each tag consists of a required tag key (`Key`) and an associated tag value (`Value`) |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListTenantResources`

- List all resources associated with a specific tenant.<br>This operation returns a list of resources (email identities, configuration sets, or email templates) that are associated with the specified tenant. You can optionally filter the results by resource type.
- HTTP: `POST /v2/email/tenants/resources/list` (success 200)
- CLI: `aws sesv2 list-tenant-resources`
- boto3: `list_tenant_resources` (client `sesv2`)
- IAM actions: `ses:ListTenantResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TenantResources`, pageSize `PageSize`

Request (`ListTenantResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantName` | string | body | yes | length 1.. | The name of the tenant to list resources for. |
| `Filter` | map<[ListTenantResourcesFilterKey](shapes-1.md#listtenantresourcesfilterkey), string> | body | no |  | A map of filter keys and values for filtering the list of tenant resources. Currently, the only supported filter key is `RESOURCE_TYPE`. |
| `PageSize` | integer | body | no |  | The number of results to show in a single call to `ListTenantResources`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results. |
| `NextToken` | string | body | no |  | A token returned from a previous call to `ListTenantResources` to indicate the position in the list of tenant resources. |

Response (`ListTenantResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TenantResources` | list<[TenantResource](shapes-2.md#tenantresource)> | body |  | An array that contains information about each resource associated with the tenant. |
| `NextToken` | string | body |  | A token that indicates that there are additional resources to list. To view additional resources, issue another request to `ListTenantResources`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListTenants`

- List all tenants associated with your account in the current Amazon Web Services Region.<br>This operation returns basic information about each tenant, such as tenant name, ID, ARN, and creation timestamp.
- HTTP: `POST /v2/email/tenants/list` (success 200)
- CLI: `aws sesv2 list-tenants`
- boto3: `list_tenants` (client `sesv2`)
- IAM actions: `ses:ListTenants`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tenants`, pageSize `PageSize`

Request (`ListTenantsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filter` | map<[ListTenantsFilterKey](shapes-1.md#listtenantsfilterkey), string> | body | no |  | An object that contains filters to apply when listing tenants. You can filter by a substring of the tenant name or by sending status. |
| `NextToken` | string | body | no |  | A token returned from a previous call to `ListTenants` to indicate the position in the list of tenants. |
| `PageSize` | integer | body | no |  | The number of results to show in a single call to `ListTenants`. If the number of results is larger than the number you specified in this parameter, then the response includes a `NextToken` element, which you can use to obtain additional results. |

Response (`ListTenantsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tenants` | list<[TenantInfo](shapes-2.md#tenantinfo)> | body |  | An array that contains basic information about each tenant. |
| `NextToken` | string | body |  | A token that indicates that there are additional tenants to list. To view additional tenants, issue another request to `ListTenants`, and pass this token in the `NextToken` parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutAccountDedicatedIpWarmupAttributes`

- Enable or disable the automatic warm-up feature for dedicated IP addresses.
- HTTP: `PUT /v2/email/account/dedicated-ips/warmup` (success 200)
- CLI: `aws sesv2 put-account-dedicated-ip-warmup-attributes`
- boto3: `put_account_dedicated_ip_warmup_attributes` (client `sesv2`)
- IAM actions: `ses:PutAccountDedicatedIpWarmupAttributes`

Request (`PutAccountDedicatedIpWarmupAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AutoWarmupEnabled` | boolean | body | no | model default `false` | Enables or disables the automatic warm-up feature for dedicated IP addresses that are associated with your Amazon SES account in the current Amazon Web Services Region. Set to `true` to enable the automatic warm-up feature, or set to `false` to disable it. |

Response (`PutAccountDedicatedIpWarmupAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutAccountDeliveryAttributes`

- Set the shared pool delivery mode for your Amazon SES account in the current Amazon Web Services Region. The mode controls whether Amazon SES can deliver your email from shared IP addresses in other Amazon Web Services Regions within the same Amazon Web Services partition.<br>A change may take a few minutes to take effect. Messages that are already queued for delivery keep the mode that they were sent with.
- HTTP: `POST /v2/email/account/delivery` (success 200)
- CLI: `aws sesv2 put-account-delivery-attributes`
- boto3: `put_account_delivery_attributes` (client `sesv2`)
- IAM actions: `ses:PutAccountDeliveryAttributes`

Request (`PutAccountDeliveryAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SharedPoolDeliveryMode` | [AccountSharedPoolDeliveryMode](shapes-1.md#accountsharedpooldeliverymode) | body | yes |  | The shared pool delivery mode for your Amazon SES account in the current Amazon Web Services Region. This mode applies to email that you send from shared IP addresses. Can be one of the following:<br>- `GLOBAL` – Amazon SES delivers from your sending Region first and, when it improves your deliverability, also uses Amazon SES shared IP addresses with established sending history in other Amazon Web Services Regions within the same Amazon Web Services partition.<br>- `REGIONAL` – Amazon SES delivers your email only from shared IP addresses in your sending Region. |

Response (`PutAccountDeliveryAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutAccountDetails`

- Update your Amazon SES account details.
- HTTP: `POST /v2/email/account/details` (success 200)
- CLI: `aws sesv2 put-account-details`
- boto3: `put_account_details` (client `sesv2`)
- IAM actions: `ses:PutAccountDetails`

Request (`PutAccountDetailsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MailType` | [MailType](shapes-1.md#mailtype) | body | yes |  | The type of email your account will send. |
| `WebsiteURL` | string | body | yes | length 1..1000; pattern `^(([^:/?#]+):)?(//([^/?#]*))?([^?#]*)(\?([^#]*))?(#(.*))?$`; sensitive | The URL of your website. This information helps us better understand the type of content that you plan to send. |
| `ContactLanguage` | [ContactLanguage](shapes-1.md#contactlanguage) | body | no |  | The language you would prefer to be contacted with. The contact language can be one of `EN` or `JA`. |
| `UseCaseDescription` | string | body | no | length 0..5000; sensitive | A description of the types of email that you plan to send. |
| `AdditionalContactEmailAddresses` | list<string> | body | no | length 1..4; sensitive | Additional email addresses that you would like to be notified regarding Amazon SES matters. |
| `ProductionAccessEnabled` | boolean | body | no |  | Indicates whether or not your account should have production access in the current Amazon Web Services Region.<br>If the value is `false`, then your account is in the sandbox. When your account is in the sandbox, you can only send email to verified identities.<br>If the value is `true`, then your account has production access. When your account has production access, you can send email to any address. The sending quota and maximum sending rate for your account vary based on your specific use case. |

Response (`PutAccountDetailsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutAccountPricingAttributes`

- Set the pricing plan for your Amazon SES account.
- HTTP: `PUT /v2/email/account/pricing-attributes` (success 200)
- CLI: `aws sesv2 put-account-pricing-attributes`
- boto3: `put_account_pricing_attributes` (client `sesv2`)
- IAM actions: `ses:PutAccountPricingAttributes`

Request (`PutAccountPricingAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Plan` | [PricingPlan](shapes-1.md#pricingplan) | body | yes |  | The pricing plan to apply to your Amazon SES account. For details about each plan, see [Amazon SES Pricing](http://aws.amazon.com/ses/pricing/). Can be one of the following:<br>- `NONE`<br>- `ESSENTIALS`<br>- `PRO`<br>- `ENTERPRISE` |

Response (`PutAccountPricingAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutAccountSendingAttributes`

- Enable or disable the ability of your account to send email.
- HTTP: `PUT /v2/email/account/sending` (success 200)
- CLI: `aws sesv2 put-account-sending-attributes`
- boto3: `put_account_sending_attributes` (client `sesv2`)
- IAM actions: `ses:PutAccountSendingAttributes`

Request (`PutAccountSendingAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SendingEnabled` | boolean | body | no | model default `false` | Enables or disables your account's ability to send email. Set to `true` to enable email sending, or set to `false` to disable email sending.<br>Note:<br>If Amazon Web Services paused your account's ability to send email, you can't use this operation to resume your account's ability to send email. |

Response (`PutAccountSendingAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutAccountSuppressionAttributes`

- Change the settings for the account-level suppression list.
- HTTP: `PUT /v2/email/account/suppression` (success 200)
- CLI: `aws sesv2 put-account-suppression-attributes`
- boto3: `put_account_suppression_attributes` (client `sesv2`)
- IAM actions: `ses:PutAccountSuppressionAttributes`

Request (`PutAccountSuppressionAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SuppressedReasons` | list<[SuppressionListReason](shapes-2.md#suppressionlistreason)> | body | no |  | A list that contains the reasons that email addresses will be automatically added to the suppression list for your account. This list can contain any or all of the following:<br>- `COMPLAINT` – Amazon SES adds an email address to the suppression list for your account when a message sent to that address results in a complaint.<br>- `BOUNCE` – Amazon SES adds an email address to the suppression list for your account when a message sent to that address results in a hard bounce. |
| `ValidationAttributes` | [SuppressionValidationAttributes](shapes-2.md#suppressionvalidationattributes) | body | no |  | An object that contains additional suppression attributes for your account. |

Response (`PutAccountSuppressionAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutAccountVdmAttributes`

- Update your Amazon SES account VDM attributes.<br>You can execute this operation no more than once per second.
- HTTP: `PUT /v2/email/account/vdm` (success 200)
- CLI: `aws sesv2 put-account-vdm-attributes`
- boto3: `put_account_vdm_attributes` (client `sesv2`)
- IAM actions: `ses:PutAccountVdmAttributes`

Request (`PutAccountVdmAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VdmAttributes` | [VdmAttributes](shapes-2.md#vdmattributes) | body | yes |  | The VDM attributes that you wish to apply to your Amazon SES account. |

Response (`PutAccountVdmAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutConfigurationSetArchivingOptions`

- Associate the configuration set with a MailManager archive. When you send email using the `SendEmail` or `SendBulkEmail` operations the message as it will be given to the receiving SMTP server will be archived, along with the recipient information.
- HTTP: `PUT /v2/email/configuration-sets/{ConfigurationSetName}/archiving-options` (success 200)
- CLI: `aws sesv2 put-configuration-set-archiving-options`
- boto3: `put_configuration_set_archiving_options` (client `sesv2`)
- IAM actions: `ses:PutConfigurationSetArchivingOptions`
- Idempotent

Request (`PutConfigurationSetArchivingOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set to associate with a MailManager archive. |
| `ArchiveArn` | string | body | no | length 20..1011; pattern `^arn:(aws\|aws-[a-z-]+):ses:[a-z]{2,4}-[a-z-]+-[0-9]:[0-9]{1,20}:mailmanager-archive/a-[a-z0-9]{24,62}$` | The Amazon Resource Name (ARN) of the MailManager archive that the Amazon SES API v2 sends email to. |

Response (`PutConfigurationSetArchivingOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `PutConfigurationSetArchivingOptions`, lines 12641-12649 of the model file, verbatim): Used to associate an MailManager archive with a ConfigurationSet.

```json
          {
            "title": "Used to associate an MailManager archive with a ConfigurationSet.",
            "documentation": "This example associates an archive arn with a configuration set.",
            "input": {
              "ConfigurationSetName": "sample-configuration-name",
              "ArchiveArn": "arn:aws:ses:us-west-2:123456789012:mailmanager-archive/a-abcdefghijklmnopqrstuvwxyz"
            },
            "output": {}
          }
```

### `PutConfigurationSetDeliveryOptions`

- Specify the delivery options for a configuration set. You can associate the configuration set with a dedicated IP pool, and set its TLS policy, maximum delivery time, and shared pool delivery mode.
- HTTP: `PUT /v2/email/configuration-sets/{ConfigurationSetName}/delivery-options` (success 200)
- CLI: `aws sesv2 put-configuration-set-delivery-options`
- boto3: `put_configuration_set_delivery_options` (client `sesv2`)
- IAM actions: `ses:PutConfigurationSetDeliveryOptions`

Request (`PutConfigurationSetDeliveryOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set to change the delivery options for. |
| `TlsPolicy` | [TlsPolicy](shapes-2.md#tlspolicy) | body | no |  | Specifies whether messages that use the configuration set are required to use Transport Layer Security (TLS). If the value is `REQUIRE`, messages are only delivered if a TLS connection can be established. If the value is `OPTIONAL`, messages can be delivered in plain text if a TLS connection can't be established. |
| `SendingPoolName` | string | body | no |  | The name of the dedicated IP pool to associate with the configuration set. |
| `MaxDeliverySeconds` | long | body | no | range 300..50400 | The maximum amount of time, in seconds, that Amazon SES API v2 will attempt delivery of email. If specified, the value must greater than or equal to 300 seconds (5 minutes) and less than or equal to 50400 seconds (840 minutes). |
| `SharedPoolDeliveryMode` | [SharedPoolDeliveryMode](shapes-2.md#sharedpooldeliverymode) | body | no |  | The shared pool delivery mode for email that you send with the configuration set from shared IP addresses. This setting overrides the shared pool delivery mode of your account. Can be one of the following:<br>- `GLOBAL` – Amazon SES delivers from your sending Region first and, when it improves your deliverability, also uses Amazon SES shared IP addresses with established sending history in other Amazon Web Services Regions within the same Amazon Web Services partition.<br>- `REGIONAL` – Amazon SES delivers your email only from shared IP addresses in your sending Region.<br>- `ACCOUNT` – The configuration set uses the shared pool delivery mode of your account.<br>If you don't specify a value, the current value doesn't change. |

Response (`PutConfigurationSetDeliveryOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutConfigurationSetReputationOptions`

- Enable or disable collection of reputation metrics for emails that you send using a particular configuration set in a specific Amazon Web Services Region.
- HTTP: `PUT /v2/email/configuration-sets/{ConfigurationSetName}/reputation-options` (success 200)
- CLI: `aws sesv2 put-configuration-set-reputation-options`
- boto3: `put_configuration_set_reputation_options` (client `sesv2`)
- IAM actions: `ses:PutConfigurationSetReputationOptions`

Request (`PutConfigurationSetReputationOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set. |
| `ReputationMetricsEnabled` | boolean | body | no | model default `false` | If `true`, tracking of reputation metrics is enabled for the configuration set. If `false`, tracking of reputation metrics is disabled for the configuration set. |

Response (`PutConfigurationSetReputationOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutConfigurationSetSendingOptions`

- Enable or disable email sending for messages that use a particular configuration set in a specific Amazon Web Services Region.
- HTTP: `PUT /v2/email/configuration-sets/{ConfigurationSetName}/sending` (success 200)
- CLI: `aws sesv2 put-configuration-set-sending-options`
- boto3: `put_configuration_set_sending_options` (client `sesv2`)
- IAM actions: `ses:PutConfigurationSetSendingOptions`

Request (`PutConfigurationSetSendingOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set to enable or disable email sending for. |
| `SendingEnabled` | boolean | body | no | model default `false` | If `true`, email sending is enabled for the configuration set. If `false`, email sending is disabled for the configuration set. |

Response (`PutConfigurationSetSendingOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutConfigurationSetSuppressionOptions`

- Specify the suppression list preferences for a configuration set. You can also use this operation to specify a `SuppressionScope` to override the suppression scope of the tenant or account for emails sent using this configuration set.
- HTTP: `PUT /v2/email/configuration-sets/{ConfigurationSetName}/suppression-options` (success 200)
- CLI: `aws sesv2 put-configuration-set-suppression-options`
- boto3: `put_configuration_set_suppression_options` (client `sesv2`)
- IAM actions: `ses:PutConfigurationSetSuppressionOptions`

Request (`PutConfigurationSetSuppressionOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set to change the suppression list preferences for. |
| `SuppressionScope` | [SuppressionListScope](shapes-2.md#suppressionlistscope) | body | no |  | The suppression scope for the configuration set. This overrides the tenant or account suppression scope for emails sent using this configuration set. Can be one of the following:<br>- `TENANT` – Use the tenant's suppression list.<br>- `ACCOUNT` – Use the account-level suppression list. |
| `SuppressedReasons` | list<[SuppressionListReason](shapes-2.md#suppressionlistreason)> | body | no |  | A list that contains the reasons that email addresses are automatically added to the suppression list for your account or for a specific tenant. This list can contain any or all of the following:<br>- `COMPLAINT` – Amazon SES adds an email address to the suppression list for your account or for a specific tenant when a message sent to that address results in a complaint.<br>- `BOUNCE` – Amazon SES adds an email address to the suppression list for your account or for a specific tenant when a message sent to that address results in a hard bounce. |
| `ValidationOptions` | [SuppressionValidationOptions](shapes-2.md#suppressionvalidationoptions) | body | no |  | An object that contains information about the email address suppression preferences for the configuration set in the current Amazon Web Services Region. |

Response (`PutConfigurationSetSuppressionOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutConfigurationSetTrackingOptions`

- Specify a custom domain to use for open and click tracking elements in email that you send.
- HTTP: `PUT /v2/email/configuration-sets/{ConfigurationSetName}/tracking-options` (success 200)
- CLI: `aws sesv2 put-configuration-set-tracking-options`
- boto3: `put_configuration_set_tracking_options` (client `sesv2`)
- IAM actions: `ses:PutConfigurationSetTrackingOptions`

Request (`PutConfigurationSetTrackingOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set. |
| `CustomRedirectDomain` | string | body | no |  | The domain to use to track open and click events. |
| `HttpsPolicy` | [HttpsPolicy](shapes-1.md#httpspolicy) | body | no |  |  |

Response (`PutConfigurationSetTrackingOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutConfigurationSetVdmOptions`

- Specify VDM preferences for email that you send using the configuration set.<br>You can execute this operation no more than once per second.
- HTTP: `PUT /v2/email/configuration-sets/{ConfigurationSetName}/vdm-options` (success 200)
- CLI: `aws sesv2 put-configuration-set-vdm-options`
- boto3: `put_configuration_set_vdm_options` (client `sesv2`)
- IAM actions: `ses:PutConfigurationSetVdmOptions`

Request (`PutConfigurationSetVdmOptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set. |
| `VdmOptions` | [VdmOptions](shapes-2.md#vdmoptions) | body | no |  | The VDM options to apply to the configuration set. |

Response (`PutConfigurationSetVdmOptionsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutDedicatedIpInPool`

- Move a dedicated IP address to an existing dedicated IP pool.<br>Note:<br>The dedicated IP address that you specify must already exist, and must be associated with your Amazon Web Services account.<br>The dedicated IP pool you specify must already exist. You can create a new pool by using the `CreateDedicatedIpPool` operation.
- HTTP: `PUT /v2/email/dedicated-ips/{Ip}/pool` (success 200)
- CLI: `aws sesv2 put-dedicated-ip-in-pool`
- boto3: `put_dedicated_ip_in_pool` (client `sesv2`)
- IAM actions: `ses:PutDedicatedIpInPool`

Request (`PutDedicatedIpInPoolRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Ip` | string | uri | yes |  | The IP address that you want to move to the dedicated IP pool. The value you specify has to be a dedicated IP address that's associated with your Amazon Web Services account. |
| `DestinationPoolName` | string | body | yes |  | The name of the IP pool that you want to add the dedicated IP address to. You have to specify an IP pool that already exists. |

Response (`PutDedicatedIpInPoolResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutDedicatedIpPoolScalingAttributes`

- Used to convert a dedicated IP pool to a different scaling mode.<br>Note:<br>`MANAGED` pools cannot be converted to `STANDARD` scaling mode.
- HTTP: `PUT /v2/email/dedicated-ip-pools/{PoolName}/scaling` (success 200)
- CLI: `aws sesv2 put-dedicated-ip-pool-scaling-attributes`
- boto3: `put_dedicated_ip_pool_scaling_attributes` (client `sesv2`)
- IAM actions: `ses:PutDedicatedIpPoolScalingAttributes`
- Idempotent

Request (`PutDedicatedIpPoolScalingAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PoolName` | string | uri | yes |  | The name of the dedicated IP pool. |
| `ScalingMode` | [ScalingMode](shapes-2.md#scalingmode) | body | yes |  | The scaling mode to apply to the dedicated IP pool.<br>Note:<br>Changing the scaling mode from `MANAGED` to `STANDARD` is not supported. |

Response (`PutDedicatedIpPoolScalingAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `PutDedicatedIpPoolScalingAttributes`, lines 13164-13172 of the model file, verbatim): Used to convert a dedicated IP pool to a different scaling mode.

```json
          {
            "title": "Used to convert a dedicated IP pool to a different scaling mode.",
            "documentation": "This example converts a dedicated IP pool from STANDARD to MANAGED.",
            "input": {
              "PoolName": "sample-ses-pool",
              "ScalingMode": "MANAGED"
            },
            "output": {}
          }
```

### `PutDedicatedIpWarmupAttributes`

- (no description in the model)
- HTTP: `PUT /v2/email/dedicated-ips/{Ip}/warmup` (success 200)
- CLI: `aws sesv2 put-dedicated-ip-warmup-attributes`
- boto3: `put_dedicated_ip_warmup_attributes` (client `sesv2`)
- IAM actions: `ses:PutDedicatedIpWarmupAttributes`

Request (`PutDedicatedIpWarmupAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Ip` | string | uri | yes |  | The dedicated IP address that you want to update the warm-up attributes for. |
| `WarmupPercentage` | integer | body | yes |  | The warm-up percentage that you want to associate with the dedicated IP address. |

Response (`PutDedicatedIpWarmupAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutDeliverabilityDashboardOption`

- Enable or disable the Deliverability dashboard. When you enable the Deliverability dashboard, you gain access to reputation, deliverability, and other metrics for the domains that you use to send email. You also gain the ability to perform predictive inbox placement tests.<br>When you use the Deliverability dashboard, you pay a monthly subscription charge, in addition to any other fees that you accrue by using Amazon SES and other Amazon Web Services services. For more information about the features and cost of a Deliverability dashboard subscription, see [Amazon SES Pricing](http://aws.amazon.com/ses/pricing/).
- HTTP: `PUT /v2/email/deliverability-dashboard` (success 200)
- CLI: `aws sesv2 put-deliverability-dashboard-option`
- boto3: `put_deliverability_dashboard_option` (client `sesv2`)
- IAM actions: `ses:PutDeliverabilityDashboardOption`

Request (`PutDeliverabilityDashboardOptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DashboardEnabled` | boolean | body | yes | model default `false` | Specifies whether to enable the Deliverability dashboard. To enable the dashboard, set this value to `true`. |
| `SubscribedDomains` | list<[DomainDeliverabilityTrackingOption](shapes-1.md#domaindeliverabilitytrackingoption)> | body | no |  | An array of objects, one for each verified domain that you use to send email and enabled the Deliverability dashboard for. |

Response (`PutDeliverabilityDashboardOptionResponse`):

(no members)

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutEmailIdentityConfigurationSetAttributes`

- Used to associate a configuration set with an email identity.
- HTTP: `PUT /v2/email/identities/{EmailIdentity}/configuration-set` (success 200)
- CLI: `aws sesv2 put-email-identity-configuration-set-attributes`
- boto3: `put_email_identity_configuration_set_attributes` (client `sesv2`)
- IAM actions: `ses:PutEmailIdentityConfigurationSetAttributes`

Request (`PutEmailIdentityConfigurationSetAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The email address or domain to associate with a configuration set. |
| `ConfigurationSetName` | string | body | no |  | The configuration set to associate with an email identity. |

Response (`PutEmailIdentityConfigurationSetAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutEmailIdentityDkimAttributes`

- Used to enable or disable DKIM authentication for an email identity.
- HTTP: `PUT /v2/email/identities/{EmailIdentity}/dkim` (success 200)
- CLI: `aws sesv2 put-email-identity-dkim-attributes`
- boto3: `put_email_identity_dkim_attributes` (client `sesv2`)
- IAM actions: `ses:PutEmailIdentityDkimAttributes`

Request (`PutEmailIdentityDkimAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The email identity. |
| `SigningEnabled` | boolean | body | no | model default `false` | Sets the DKIM signing configuration for the identity.<br>When you set this value `true`, then the messages that are sent from the identity are signed using DKIM. If you set this value to `false`, your messages are sent without DKIM signing. |

Response (`PutEmailIdentityDkimAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutEmailIdentityDkimSigningAttributes`

- Used to configure or change the DKIM authentication settings for an email domain identity. You can use this operation to do any of the following:<br>- Update the signing attributes for an identity that uses Bring Your Own DKIM (BYODKIM).<br>- Update the key length that should be used for Easy DKIM.<br>- Change from using no DKIM authentication to using Easy DKIM.<br>- Change from using no DKIM authentication to using BYODKIM.<br>- Change from using Easy DKIM to using BYODKIM.<br>- Change from using BYODKIM to using Easy DKIM.
- HTTP: `PUT /v2/email/identities/{EmailIdentity}/dkim/signing` (success 200)
- CLI: `aws sesv2 put-email-identity-dkim-signing-attributes`
- boto3: `put_email_identity_dkim_signing_attributes` (client `sesv2`)
- IAM actions: `ses:PutEmailIdentityDkimSigningAttributes`

Request (`PutEmailIdentityDkimSigningAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The email identity. |
| `SigningAttributesOrigin` | [DkimSigningAttributesOrigin](shapes-1.md#dkimsigningattributesorigin) | body | yes |  | The method to use to configure DKIM for the identity. There are the following possible values:<br>- `AWS_SES` – Configure DKIM for the identity by using [Easy DKIM](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/easy-dkim.html).<br>- `EXTERNAL` – Configure DKIM for the identity by using Bring Your Own DKIM (BYODKIM). |
| `SigningAttributes` | [DkimSigningAttributes](shapes-1.md#dkimsigningattributes) | body | no |  | An object that contains information about the private key and selector that you want to use to configure DKIM for the identity for Bring Your Own DKIM (BYODKIM) for the identity, or, configures the key length to be used for [Easy DKIM](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/easy-dkim.html). |

Response (`PutEmailIdentityDkimSigningAttributesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DkimStatus` | [DkimStatus](shapes-1.md#dkimstatus) | body |  | The DKIM authentication status of the identity. Amazon SES determines the authentication status by searching for specific records in the DNS configuration for your domain. If you used [Easy DKIM](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/easy-dkim.html) to set up DKIM authentication, Amazon SES tries to find three unique CNAME records in the DNS configuration for your domain.<br>If you provided a public key to perform DKIM authentication, Amazon SES tries to find a TXT record that uses the selector that you specified. The value of the TXT record must be a public key that's paired with the private key that you specified in the process of creating the identity.<br>The status can be one of the following:<br>- `PENDING` – The verification process was initiated, but Amazon SES hasn't yet detected the DKIM records in the DNS configuration for the domain.<br>- `SUCCESS` – The verification process completed successfully.<br>- `FAILED` – The verification process failed. This typically occurs when Amazon SES fails to find the DKIM records in the DNS configuration of the domain.<br>- `TEMPORARY_FAILURE` – A temporary issue is preventing Amazon SES from determining the DKIM authentication status of the domain.<br>- `NOT_STARTED` – The DKIM verification process hasn't been initiated for the domain. |
| `DkimTokens` | list<string> | body |  | If you used [Easy DKIM](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/easy-dkim.html) to configure DKIM authentication for the domain, then this object contains a set of unique strings that you use to create a set of CNAME records that you add to the DNS configuration for your domain. When Amazon SES detects these records in the DNS configuration for your domain, the DKIM authentication process is complete.<br>If you configured DKIM authentication for the domain by providing your own public-private key pair, then this object contains the selector that's associated with your public key.<br>Regardless of the DKIM authentication method you use, Amazon SES searches for the appropriate records in the DNS configuration of the domain for up to 72 hours. |
| `SigningHostedZone` | string | body |  | The hosted zone where Amazon SES publishes the DKIM public key TXT records for this email identity. This value indicates the DNS zone that customers must reference when configuring their CNAME records for DKIM authentication.<br>When configuring DKIM for your domain, create CNAME records in your DNS that point to the selectors in this hosted zone. For example:<br>`selector1._domainkey.yourdomain.com CNAME selector1.<SigningHostedZone>`<br>`selector2._domainkey.yourdomain.com CNAME selector2.<SigningHostedZone>`<br>`selector3._domainkey.yourdomain.com CNAME selector3.<SigningHostedZone>` |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutEmailIdentityFeedbackAttributes`

- Used to enable or disable feedback forwarding for an identity. This setting determines what happens when an identity is used to send an email that results in a bounce or complaint event.<br>If the value is `true`, you receive email notifications when bounce or complaint events occur. These notifications are sent to the address that you specified in the `Return-Path` header of the original email.<br>You're required to have a method of tracking bounces and complaints. If you haven't set up another mechanism for receiving bounce or complaint notifications (for example, by setting up an event destination), you receive an email notification when these events occur (even if this setting is disabled).
- HTTP: `PUT /v2/email/identities/{EmailIdentity}/feedback` (success 200)
- CLI: `aws sesv2 put-email-identity-feedback-attributes`
- boto3: `put_email_identity_feedback_attributes` (client `sesv2`)
- IAM actions: `ses:PutEmailIdentityFeedbackAttributes`

Request (`PutEmailIdentityFeedbackAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The email identity. |
| `EmailForwardingEnabled` | boolean | body | no | model default `false` | Sets the feedback forwarding configuration for the identity.<br>If the value is `true`, you receive email notifications when bounce or complaint events occur. These notifications are sent to the address that you specified in the `Return-Path` header of the original email.<br>You're required to have a method of tracking bounces and complaints. If you haven't set up another mechanism for receiving bounce or complaint notifications (for example, by setting up an event destination), you receive an email notification when these events occur (even if this setting is disabled). |

Response (`PutEmailIdentityFeedbackAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutEmailIdentityMailFromAttributes`

- Used to enable or disable the custom Mail-From domain configuration for an email identity.
- HTTP: `PUT /v2/email/identities/{EmailIdentity}/mail-from` (success 200)
- CLI: `aws sesv2 put-email-identity-mail-from-attributes`
- boto3: `put_email_identity_mail_from_attributes` (client `sesv2`)
- IAM actions: `ses:PutEmailIdentityMailFromAttributes`

Request (`PutEmailIdentityMailFromAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The verified email identity. |
| `MailFromDomain` | string | body | no |  | The custom MAIL FROM domain that you want the verified identity to use. The MAIL FROM domain must meet the following criteria:<br>- It has to be a subdomain of the verified identity.<br>- It can't be used to receive email.<br>- It can't be used in a "From" address if the MAIL FROM domain is a destination for feedback forwarding emails. |
| `BehaviorOnMxFailure` | [BehaviorOnMxFailure](shapes-1.md#behavioronmxfailure) | body | no |  | The action to take if the required MX record isn't found when you send an email. When you set this value to `USE_DEFAULT_VALUE`, the mail is sent using amazonses.com as the MAIL FROM domain. When you set this value to `REJECT_MESSAGE`, the Amazon SES API v2 returns a `MailFromDomainNotVerifiedException` error, and doesn't attempt to deliver the email.<br>These behaviors are taken when the custom MAIL FROM domain configuration is in the `PENDING`, `FAILED`, and `TEMPORARY_FAILURE` states. |

Response (`PutEmailIdentityMailFromAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutSuppressedDestination`

- Adds an email address to the suppression list for your account or for a specific tenant. To target a tenant's suppression list, specify the `TenantName` parameter. If you omit `TenantName`, the address is added to the account-level suppression list.
- HTTP: `PUT /v2/email/suppression/addresses` (success 200)
- CLI: `aws sesv2 put-suppressed-destination`
- boto3: `put_suppressed_destination` (client `sesv2`)
- IAM actions: `ses:PutSuppressedDestination`

Request (`PutSuppressedDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailAddress` | string | body | yes |  | The email address that should be added to the suppression list for your account or for the specified tenant. |
| `Reason` | [SuppressionListReason](shapes-2.md#suppressionlistreason) | body | yes |  | The factors that should cause the email address to be added to the suppression list for your account or for the specified tenant. |
| `TenantName` | string | body | no | length 1.. | The name of the tenant whose suppression list you want to add the address to. If you omit this parameter, the address is added to the account-level suppression list. |

Response (`PutSuppressedDestinationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutTenantSuppressionAttributes`

- Configure the suppression list preferences for a tenant. Use this operation to enable or disable tenant-level suppression, or to change the suppressed reasons for a tenant.<br>When you set the suppression scope to `TENANT`, Amazon SES maintains a separate suppression list for the tenant. When you set the scope to `ACCOUNT`, the tenant uses the account-level suppression list.
- HTTP: `POST /v2/email/tenant/suppression` (success 200)
- CLI: `aws sesv2 put-tenant-suppression-attributes`
- boto3: `put_tenant_suppression_attributes` (client `sesv2`)
- IAM actions: `ses:PutTenantSuppressionAttributes`

Request (`PutTenantSuppressionAttributesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantName` | string | body | yes | length 1.. | The name of the tenant to configure suppression list preferences for. |
| `SuppressedReasons` | list<[SuppressionListReason](shapes-2.md#suppressionlistreason)> | body | no |  | A list that contains the reasons that email addresses are automatically added to the suppression list for the tenant. This list can contain any or all of the following:<br>- `COMPLAINT` – Amazon SES adds an email address to the suppression list when a message sent to that address results in a complaint.<br>- `BOUNCE` – Amazon SES adds an email address to the suppression list when a message sent to that address results in a hard bounce. |
| `SuppressionScope` | [SuppressionListScope](shapes-2.md#suppressionlistscope) | body | no |  | The suppression scope for the tenant. Specify `TENANT` to use the tenant's own suppression list, or `ACCOUNT` to use the account-level suppression list.<br>Note:<br>If you don't specify a suppression scope, the tenant defaults to `ACCOUNT` scope and uses the account-level suppression list. |

Response (`PutTenantSuppressionAttributesResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `SendBulkEmail`

- Composes an email message to multiple destinations.
- HTTP: `POST /v2/email/outbound-bulk-emails` (success 200)
- CLI: `aws sesv2 send-bulk-email`
- boto3: `send_bulk_email` (client `sesv2`)
- IAM actions: `ses:SendBulkEmail`, `ses:SendBulkTemplatedEmail`

Request (`SendBulkEmailRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FromEmailAddress` | string | body | no |  | The email address to use as the "From" address for the email. The address that you specify has to be verified. |
| `FromEmailAddressIdentityArn` | string | body | no | length 1.. | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to use the email address specified in the `FromEmailAddress` parameter.<br>For example, if the owner of example.com (which has ARN arn:aws:ses:us-east-1:123456789012:identity/example.com) attaches a policy to it that authorizes you to use sender@example.com, then you would specify the `FromEmailAddressIdentityArn` to be arn:aws:ses:us-east-1:123456789012:identity/example.com, and the `FromEmailAddress` to be sender@example.com.<br>For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/sending-authorization.html). |
| `ReplyToAddresses` | list<string> | body | no |  | The "Reply-to" email addresses for the message. When the recipient replies to the message, each Reply-to address receives the reply. |
| `FeedbackForwardingEmailAddress` | string | body | no |  | The address that you want bounce and complaint notifications to be sent to. |
| `FeedbackForwardingEmailAddressIdentityArn` | string | body | no | length 1.. | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to use the email address specified in the `FeedbackForwardingEmailAddress` parameter.<br>For example, if the owner of example.com (which has ARN arn:aws:ses:us-east-1:123456789012:identity/example.com) attaches a policy to it that authorizes you to use feedback@example.com, then you would specify the `FeedbackForwardingEmailAddressIdentityArn` to be arn:aws:ses:us-east-1:123456789012:identity/example.com, and the `FeedbackForwardingEmailAddress` to be feedback@example.com.<br>For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/sending-authorization.html). |
| `DefaultEmailTags` | list<[MessageTag](shapes-1.md#messagetag)> | body | no |  | A list of tags, in the form of name/value pairs, to apply to an email that you send using the `SendBulkEmail` operation. Tags correspond to characteristics of the email that you define, so that you can publish email sending events. |
| `DefaultContent` | [BulkEmailContent](shapes-2.md#bulkemailcontent) | body | yes |  | An object that contains the body of the message. You can specify a template message. |
| `BulkEmailEntries` | list<[BulkEmailEntry](shapes-1.md#bulkemailentry)> | body | yes |  | The list of bulk email entry objects. |
| `ConfigurationSetName` | string | body | no |  | The name of the configuration set to use when sending the email. |
| `EndpointId` | string | body | no |  | The ID of the multi-region endpoint (global-endpoint). |
| `TenantName` | string | body | no | length 1.. | The name of the tenant through which this bulk email will be sent.<br>Note:<br>The email sending operation will only succeed if all referenced resources (identities, configuration sets, and templates) are associated with this tenant. |
| `ConfigurationOverrides` | [ConfigurationOverrides](shapes-2.md#configurationoverrides) | body | no |  | An object that overrides, for the messages in this request only, settings that would otherwise apply to them. The overrides apply to every message in the request. Each setting that you don't override keeps the value that already applies. |

Response (`SendBulkEmailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BulkEmailEntryResults` | list<[BulkEmailEntryResult](shapes-1.md#bulkemailentryresult)> | body |  | One object per intended recipient. Check each response object and retry any messages with a failure status. |

Errors: [`AccountSuspendedException`](shapes-1.md#accountsuspendedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MailFromDomainNotVerifiedException`](shapes-1.md#mailfromdomainnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected), [`NotFoundException`](shapes-1.md#notfoundexception), [`SendingPausedException`](shapes-2.md#sendingpausedexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `SendCustomVerificationEmail`

- Adds an email address to the list of identities for your Amazon SES account in the current Amazon Web Services Region and attempts to verify it. As a result of executing this operation, a customized verification email is sent to the specified address.<br>To use this operation, you must first create a custom verification email template. For more information about creating and using custom verification email templates, see [Using custom verification email templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `POST /v2/email/outbound-custom-verification-emails` (success 200)
- CLI: `aws sesv2 send-custom-verification-email`
- boto3: `send_custom_verification_email` (client `sesv2`)
- IAM actions: `ses:SendCustomVerificationEmail`

Request (`SendCustomVerificationEmailRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailAddress` | string | body | yes |  | The email address to verify. |
| `TemplateName` | string | body | yes | length 1.. | The name of the custom verification email template to use when sending the verification email. |
| `ConfigurationSetName` | string | body | no |  | Name of a configuration set to use when sending the verification email. |

Response (`SendCustomVerificationEmailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MessageId` | string | body |  | The unique message identifier returned from the `SendCustomVerificationEmail` operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MailFromDomainNotVerifiedException`](shapes-1.md#mailfromdomainnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected), [`NotFoundException`](shapes-1.md#notfoundexception), [`SendingPausedException`](shapes-2.md#sendingpausedexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `SendEmail`

- Sends an email message. You can use the Amazon SES API v2 to send the following types of messages:<br>- Simple – A standard email message. When you create this type of message, you specify the sender, the recipient, and the message body, and Amazon SES assembles the message for you.<br>- Raw – A raw, MIME-formatted email message. When you send this type of email, you have to specify all of the message headers, as well as the message body. You can use this message type to send messages that contain attachments. The message that you specify has to be a valid MIME message.<br>- Templated – A message that contains personalization tags. When you send this type of email, Amazon SES API v2 automatically replaces the tags with values that you specify.
- HTTP: `POST /v2/email/outbound-emails` (success 200)
- CLI: `aws sesv2 send-email`
- boto3: `send_email` (client `sesv2`)
- IAM actions: `ses:SendEmail`

Request (`SendEmailRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FromEmailAddress` | string | body | no |  | The email address to use as the "From" address for the email. The address that you specify has to be verified. |
| `FromEmailAddressIdentityArn` | string | body | no | length 1.. | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to use the email address specified in the `FromEmailAddress` parameter.<br>For example, if the owner of example.com (which has ARN arn:aws:ses:us-east-1:123456789012:identity/example.com) attaches a policy to it that authorizes you to use sender@example.com, then you would specify the `FromEmailAddressIdentityArn` to be arn:aws:ses:us-east-1:123456789012:identity/example.com, and the `FromEmailAddress` to be sender@example.com.<br>For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/sending-authorization.html).<br>For Raw emails, the `FromEmailAddressIdentityArn` value overrides the X-SES-SOURCE-ARN and X-SES-FROM-ARN headers specified in raw email message content. |
| `Destination` | [Destination](shapes-1.md#destination) | body | no |  | An object that contains the recipients of the email message. |
| `ReplyToAddresses` | list<string> | body | no |  | The "Reply-to" email addresses for the message. When the recipient replies to the message, each Reply-to address receives the reply. |
| `FeedbackForwardingEmailAddress` | string | body | no |  | The address that you want bounce and complaint notifications to be sent to. |
| `FeedbackForwardingEmailAddressIdentityArn` | string | body | no | length 1.. | This parameter is used only for sending authorization. It is the ARN of the identity that is associated with the sending authorization policy that permits you to use the email address specified in the `FeedbackForwardingEmailAddress` parameter.<br>For example, if the owner of example.com (which has ARN arn:aws:ses:us-east-1:123456789012:identity/example.com) attaches a policy to it that authorizes you to use feedback@example.com, then you would specify the `FeedbackForwardingEmailAddressIdentityArn` to be arn:aws:ses:us-east-1:123456789012:identity/example.com, and the `FeedbackForwardingEmailAddress` to be feedback@example.com.<br>For more information about sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/sending-authorization.html). |
| `Content` | [EmailContent](shapes-2.md#emailcontent) | body | yes |  | An object that contains the body of the message. You can send either a Simple message, Raw message, or a Templated message. |
| `EmailTags` | list<[MessageTag](shapes-1.md#messagetag)> | body | no |  | A list of tags, in the form of name/value pairs, to apply to an email that you send using the `SendEmail` operation. Tags correspond to characteristics of the email that you define, so that you can publish email sending events. |
| `ConfigurationSetName` | string | body | no |  | The name of the configuration set to use when sending the email. |
| `EndpointId` | string | body | no |  | The ID of the multi-region endpoint (global-endpoint). |
| `TenantName` | string | body | no | length 1.. | The name of the tenant through which this email will be sent.<br>Note:<br>The email sending operation will only succeed if all referenced resources (identities, configuration sets, and templates) are associated with this tenant. |
| `ListManagementOptions` | [ListManagementOptions](shapes-1.md#listmanagementoptions) | body | no |  | An object used to specify a list or topic to which an email belongs, which will be used when a contact chooses to unsubscribe. If the configuration set that the email uses specifies `ContactListOptions`, this value overrides it for this email. |
| `ConfigurationOverrides` | [ConfigurationOverrides](shapes-2.md#configurationoverrides) | body | no |  | An object that overrides, for this message only, settings that would otherwise apply to it. Each setting that you don't override keeps the value that already applies. |

Response (`SendEmailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MessageId` | string | body |  | A unique identifier for the message that is generated when the message is accepted.<br>Note:<br>It's possible for Amazon SES to accept a message without sending it. For example, this can happen when the message that you're trying to send has an attachment that contains a virus, or when you send a templated email that contains invalid personalization content. |

Errors: [`AccountSuspendedException`](shapes-1.md#accountsuspendedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MailFromDomainNotVerifiedException`](shapes-1.md#mailfromdomainnotverifiedexception), [`MessageRejected`](shapes-1.md#messagerejected), [`NotFoundException`](shapes-1.md#notfoundexception), [`SendingPausedException`](shapes-2.md#sendingpausedexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `TagResource`

- Add one or more tags (keys and values) to a specified resource. A tag is a label that you optionally define and associate with a resource. Tags can help you categorize and manage resources in different ways, such as by purpose, owner, environment, or other criteria. A resource can have as many as 50 tags.<br>Each tag consists of a required tag key and an associated tag value, both of which you define. A tag key is a general label that acts as a category for more specific tag values. A tag value acts as a descriptor within a tag key.
- HTTP: `POST /v2/email/tags` (success 200)
- CLI: `aws sesv2 tag-resource`
- boto3: `tag_resource` (client `sesv2`)
- IAM actions: `ses:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes | length 1.. | The Amazon Resource Name (ARN) of the resource that you want to add one or more tags to. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | yes |  | A list of the tags that you want to add to the resource. A tag consists of a required tag key (`Key`) and an associated tag value (`Value`). The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `TestRenderEmailTemplate`

- Creates a preview of the MIME content of an email when provided with a template and a set of replacement data.<br>You can execute this operation no more than once per second.
- HTTP: `POST /v2/email/templates/{TemplateName}/render` (success 200)
- CLI: `aws sesv2 test-render-email-template`
- boto3: `test_render_email_template` (client `sesv2`)
- IAM actions: `ses:TestRenderEmailTemplate`

Request (`TestRenderEmailTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateName` | string | uri | yes | length 1.. | The name of the template. |
| `TemplateData` | string | body | yes | length 0..262144 | A list of replacement values to apply to the template. This parameter is a JSON object, typically consisting of key-value pairs in which the keys correspond to replacement tags in the email template. |

Response (`TestRenderEmailTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RenderedTemplate` | string | body |  | The complete MIME message rendered by applying the data in the `TemplateData` parameter to the template specified in the TemplateName parameter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UntagResource`

- Remove one or more tags (keys and values) from a specified resource.
- HTTP: `DELETE /v2/email/tags` (success 200)
- CLI: `aws sesv2 untag-resource`
- boto3: `untag_resource` (client `sesv2`)
- IAM actions: `ses:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | query `ResourceArn` | yes | length 1.. | The Amazon Resource Name (ARN) of the resource that you want to remove one or more tags from. |
| `TagKeys` | list<string> | query `TagKeys` | yes |  | The tags (tag keys) that you want to remove from the resource. When you specify a tag key, the action removes both that key and its associated tag value.<br>To remove more than one tag from the resource, append the `TagKeys` parameter and argument for each additional tag to remove, separated by an ampersand. For example: `/v2/email/tags?ResourceArn=ResourceArn&TagKeys=Key1&TagKeys=Key2` |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateConfigurationSet`

- Updates an existing configuration set.<br>This operation performs a partial update. Only the attributes that you include in the request are updated; any omitted attribute is left unchanged.
- HTTP: `POST /v2/email/update-configuration-sets` (success 200)
- CLI: `aws sesv2 update-configuration-set`
- boto3: `update_configuration_set` (client `sesv2`)
- IAM actions: `ses:UpdateConfigurationSet`

Request (`UpdateConfigurationSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | body | yes |  | The name of the configuration set to update. |
| `MessageSecurityOptions` | [MessageSecurityOptions](shapes-2.md#messagesecurityoptions) | body | no |  | The security options that apply to the MIME message itself for messages sent with the configuration set. |
| `TrackingOptions` | [TrackingOptions](shapes-2.md#trackingoptions) | body | no |  | The tracking options to update for the configuration set. Use the `MessageThreading` member to change the message threading options. You can specify only the message threading members that you want to change. Amazon SES API v2 does not change the members that you omit.<br>To change the custom tracking domain, use `PutConfigurationSetTrackingOptions`. |
| `ContactListOptions` | [ContactListOptions](shapes-2.md#contactlistoptions) | body | no |  | An object that contains the contact list, and optionally the topic, that Amazon SES applies to emails that you send using the configuration set. If you specify this value, it replaces the stored value. To stop applying a contact list or topic, specify `NoContactListOptions`.<br>If the contact list or the topic that you specify doesn't exist, the request fails with a `NotFoundException`.<br>When you specify a contact list, Amazon SES API v2 authorizes the request against both the configuration set and the contact list. Your IAM policy must allow `ses:UpdateConfigurationSet` on the contact list's ARN as well as on the configuration set's ARN. Otherwise, the request fails with an `AccessDeniedException`. |

Response (`UpdateConfigurationSetResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateConfigurationSetEventDestination`

- Update the configuration of an event destination for a configuration set.<br>Events include message sends, deliveries, opens, clicks, bounces, and complaints. Event destinations are places that you can send information about these events to. For example, you can send event data to Amazon EventBridge and associate a rule to send the event to the specified target.
- HTTP: `PUT /v2/email/configuration-sets/{ConfigurationSetName}/event-destinations/{EventDestinationName}` (success 200)
- CLI: `aws sesv2 update-configuration-set-event-destination`
- boto3: `update_configuration_set_event_destination` (client `sesv2`)
- IAM actions: `ses:UpdateConfigurationSetEventDestination`, `iam:PassRole`

Request (`UpdateConfigurationSetEventDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationSetName` | string | uri | yes |  | The name of the configuration set that contains the event destination to modify. |
| `EventDestinationName` | string | uri | yes |  | The name of the event destination. |
| `EventDestination` | [EventDestinationDefinition](shapes-2.md#eventdestinationdefinition) | body | yes |  | An object that defines the event destination. |

Response (`UpdateConfigurationSetEventDestinationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateContact`

- Updates a contact's preferences for a list.<br>Note:<br>You must specify all existing topic preferences in the `TopicPreferences` object, not just the ones that need updating; otherwise, all your existing preferences will be removed.
- HTTP: `PUT /v2/email/contact-lists/{ContactListName}/contacts/{EmailAddress}` (success 200)
- CLI: `aws sesv2 update-contact`
- boto3: `update_contact` (client `sesv2`)
- IAM actions: `ses:UpdateContact`

Request (`UpdateContactRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContactListName` | string | uri | yes |  | The name of the contact list. |
| `EmailAddress` | string | uri | yes |  | The contact's email address. |
| `TopicPreferences` | list<[TopicPreference](shapes-2.md#topicpreference)> | body | no |  | The contact's preference for being opted-in to or opted-out of a topic. |
| `UnsubscribeAll` | boolean | body | no | model default `false` | A boolean value status noting if the contact is unsubscribed from all contact list topics. |
| `AttributesData` | string | body | no | length 0..1000; sensitive | The attribute data attached to a contact. The value can have a maximum of 1,000 characters.<br>If the contact list has a non-empty contact attributes schema, Amazon SES API v2 rejects the request with a `BadRequestException` and doesn't change the contact in any of the following cases:<br>- The attribute data isn't a single JSON object. Amazon SES API v2 rejects duplicate keys.<br>- The attribute data has a key, at any nesting level, that isn't in the schema.<br>- A schema attribute's value isn't of its declared type. Attribute values can't be arrays. To store several values, use separate attributes.<br>- A nested schema attribute is sent as one dotted key, such as `{"address.city": "Seattle"}` instead of `{"address": {"city": "Seattle"}}`.<br>Schema attributes are optional, and a null value counts as an absent attribute. |
| `DefaultSubscriptionStatus` | [DefaultContactSubscriptionStatus](shapes-2.md#defaultcontactsubscriptionstatus) | body | no |  | The default subscription status of the contact. If you don't specify a value, the stored value doesn't change. |

Response (`UpdateContactResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateContactList`

- Updates contact list metadata. The request replaces the description and the topics of the contact list. If you don't specify `Description` or `Topics`, Amazon SES API v2 removes it from the contact list. The contact attributes schema changes only if you specify `AttributesSchema`.<br>The request fails if it removes a topic that a configuration set uses in its `ContactListOptions`, or if it specifies a different `SubscriptionManagement` value for an existing topic.
- HTTP: `PUT /v2/email/contact-lists/{ContactListName}` (success 200)
- CLI: `aws sesv2 update-contact-list`
- boto3: `update_contact_list` (client `sesv2`)
- IAM actions: `ses:UpdateContactList`

Request (`UpdateContactListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContactListName` | string | uri | yes |  | The name of the contact list. |
| `Topics` | list<[Topic](shapes-2.md#topic)> | body | no |  | An interest group, theme, or label within a list. A contact list can have multiple topics. |
| `Description` | string | body | no |  | A description of what the contact list is about. |
| `AttributesSchema` | map<string, [ContactAttributeType](shapes-2.md#contactattributetype)> | body | no | length 0..20 | The contact attributes schema of the contact list. The schema maps each attribute name to its type.<br>- If you don't specify this value, Amazon SES API v2 doesn't change the schema.<br>- If you specify a map, it replaces the schema of the contact list. A map with the same names and types as the current schema doesn't change the schema.<br>- If you specify an empty map, Amazon SES API v2 removes the schema from the contact list.<br>An attribute that you add, or whose type you change, is `PENDING` until Amazon SES API v2 indexes the existing contacts of the contact list. You can't use a `PENDING` attribute in a `ListContacts` filter. While any attribute is `PENDING`, a request that changes the schema fails with a `ConcurrentModificationException`.<br>Adding a schema to a contact list that already has contacts doesn't change those contacts.<br>The schema can have a maximum of 20 attributes. An attribute name can have from 1 to 64 characters. It can't contain spaces or other separator characters, control or format characters, private-use or unassigned characters, or a dollar sign ($). It can't start with `ses:`. An attribute can't be named `*`, because `ListContacts` reserves that name in `AttributesToGet`. Each type must be `STRING`, `NUMBER`, `BOOLEAN`, or `DATE`. Amazon SES API v2 rejects a schema that doesn't meet these requirements with a `BadRequestException`.<br>In an attribute name, a period (.) separates nesting levels. For example, `address.city` names the `city` value inside `address`, written as `{"address": {"city": ...}}`. A name can have at most 5 levels, a level can't be empty or contain `[`, `]`, or `\`, and a level can't have whitespace at its start or end. In a schema, a name can't also be the parent of another name, such as `address` together with `address.city`. |

Response (`UpdateContactListResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateCustomVerificationEmailTemplate`

- Updates an existing custom verification email template.<br>For more information about custom verification email templates, see [Using custom verification email templates](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom) in the Amazon SES Developer Guide.<br>You can execute this operation no more than once per second.
- HTTP: `PUT /v2/email/custom-verification-email-templates/{TemplateName}` (success 200)
- CLI: `aws sesv2 update-custom-verification-email-template`
- boto3: `update_custom_verification_email_template` (client `sesv2`)
- IAM actions: `ses:UpdateCustomVerificationEmailTemplate`

Request (`UpdateCustomVerificationEmailTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateName` | string | uri | yes | length 1.. | The name of the custom verification email template that you want to update. |
| `FromEmailAddress` | string | body | yes |  | The email address that the custom verification email is sent from. |
| `TemplateSubject` | string | body | yes |  | The subject line of the custom verification email. |
| `TemplateContent` | string | body | yes |  | The content of the custom verification email. The total size of the email must be less than 10 MB. The message body may contain HTML, with some limitations. For more information, see [Custom verification email frequently asked questions](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom-faq) in the Amazon SES Developer Guide. |
| `SuccessRedirectionURL` | string | body | yes |  | The URL that the recipient of the verification email is sent to if his or her address is successfully verified. |
| `FailureRedirectionURL` | string | body | yes |  | The URL that the recipient of the verification email is sent to if his or her address is not successfully verified. |

Response (`UpdateCustomVerificationEmailTemplateResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateEmailIdentityPolicy`

- Updates the specified sending authorization policy for the given identity (an email address or a domain). This API returns successfully even if a policy with the specified name does not exist.<br>Note:<br>This API is for the identity owner only. If you have not verified the identity, this API will return an error.<br>Sending authorization is a feature that enables an identity owner to authorize other senders to use its identities. For information about using sending authorization, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/sending-authorization.html).<br>You can execute this operation no more than once per second.
- HTTP: `PUT /v2/email/identities/{EmailIdentity}/policies/{PolicyName}` (success 200)
- CLI: `aws sesv2 update-email-identity-policy`
- boto3: `update_email_identity_policy` (client `sesv2`)
- IAM actions: `ses:UpdateEmailIdentityPolicy`

Request (`UpdateEmailIdentityPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EmailIdentity` | string | uri | yes | length 1.. | The email identity. |
| `PolicyName` | string | uri | yes | length 1..64 | The name of the policy.<br>The policy name cannot exceed 64 characters and can only include alphanumeric characters, dashes, and underscores. |
| `Policy` | string | body | yes | length 1.. | The text of the policy in JSON format. The policy cannot exceed 4 KB.<br>For information about the syntax of sending authorization policies, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/sending-authorization-policies.html). |

Response (`UpdateEmailIdentityPolicyResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateEmailTemplate`

- Updates an email template. Email templates enable you to send personalized email to one or more destinations in a single API operation. For more information, see the [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/DeveloperGuide/send-personalized-email-api.html).<br>You can execute this operation no more than once per second.
- HTTP: `PUT /v2/email/templates/{TemplateName}` (success 200)
- CLI: `aws sesv2 update-email-template`
- boto3: `update_email_template` (client `sesv2`)
- IAM actions: `ses:UpdateEmailTemplate`

Request (`UpdateEmailTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateName` | string | uri | yes | length 1.. | The name of the template. |
| `TemplateContent` | [EmailTemplateContent](shapes-1.md#emailtemplatecontent) | body | yes |  | The content of the email template, composed of a subject line, an HTML part, and a text-only part. |

Response (`UpdateEmailTemplateResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateReputationEntityCustomerManagedStatus`

- Update the customer-managed sending status for a reputation entity. This allows you to enable, disable, or reinstate sending for the entity.<br>The customer-managed status works in conjunction with the Amazon Web Services Amazon SES-managed status to determine the overall sending capability. When you update the customer-managed status, the Amazon Web Services Amazon SES-managed status remains unchanged. If Amazon Web Services Amazon SES has disabled the entity, it will not be allowed to send regardless of the customer-managed status setting. When you reinstate an entity through the customer-managed status, it can continue sending only if the Amazon Web Services Amazon SES-managed status also permits sending, even if there are active reputation findings, until the findings are resolved or new violations occur.
- HTTP: `PUT /v2/email/reputation/entities/{ReputationEntityType}/{ReputationEntityReference}/customer-managed-status` (success 200)
- CLI: `aws sesv2 update-reputation-entity-customer-managed-status`
- boto3: `update_reputation_entity_customer_managed_status` (client `sesv2`)
- IAM actions: `ses:UpdateReputationEntityCustomerManagedStatus`

Request (`UpdateReputationEntityCustomerManagedStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReputationEntityType` | [ReputationEntityType](shapes-1.md#reputationentitytype) | uri | yes |  | The type of reputation entity. Currently, only `RESOURCE` type entities are supported. |
| `ReputationEntityReference` | string | uri | yes | length 1.. | The unique identifier for the reputation entity. For resource-type entities, this is the Amazon Resource Name (ARN) of the resource. |
| `SendingStatus` | [SendingStatus](shapes-2.md#sendingstatus) | body | yes |  | The new customer-managed sending status for the reputation entity. This can be one of the following:<br>- `ENABLED` – Allow sending for this entity.<br>- `DISABLED` – Prevent sending for this entity.<br>- `REINSTATED` – Allow sending even if there are active reputation findings. |

Response (`UpdateReputationEntityCustomerManagedStatusResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateReputationEntityPolicy`

- Update the reputation management policy for a reputation entity. The policy determines how the entity responds to reputation findings, such as automatically pausing sending when certain thresholds are exceeded.<br>Reputation management policies are Amazon Web Services Amazon SES-managed (predefined policies). You can select from none, standard, and strict policies.
- HTTP: `PUT /v2/email/reputation/entities/{ReputationEntityType}/{ReputationEntityReference}/policy` (success 200)
- CLI: `aws sesv2 update-reputation-entity-policy`
- boto3: `update_reputation_entity_policy` (client `sesv2`)
- IAM actions: `ses:UpdateReputationEntityPolicy`

Request (`UpdateReputationEntityPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReputationEntityType` | [ReputationEntityType](shapes-1.md#reputationentitytype) | uri | yes |  | The type of reputation entity. Currently, only `RESOURCE` type entities are supported. |
| `ReputationEntityReference` | string | uri | yes | length 1.. | The unique identifier for the reputation entity. For resource-type entities, this is the Amazon Resource Name (ARN) of the resource. |
| `ReputationEntityPolicy` | string | body | yes | length 1.. | The Amazon Resource Name (ARN) of the reputation management policy to apply to this entity. This is an Amazon Web Services Amazon SES-managed policy. |

Response (`UpdateReputationEntityPolicyResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sesv2/service/2019-09-27/sesv2-2019-09-27.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `SendEmail`: the entry lists `ses:SendEmail`, `ses:SendRawEmail`, `ses:SendTemplatedEmail`; the actions table links `ses:SendRawEmail` to https://docs.aws.amazon.com/ses/latest/APIReference/API_SendRawEmail.html; `ses:SendTemplatedEmail` to https://docs.aws.amazon.com/ses/latest/APIReference/API_SendTemplatedEmail.html, so those actions are not shown; kept: `ses:SendEmail`.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/sesv2/2019-09-27/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sesv2/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
