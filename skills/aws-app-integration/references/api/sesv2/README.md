# Amazon Simple Email Service API (sesv2)

| Name | Description | Path |
|---|---|---|
| `AssociateEmailIdentityCertificate` | Associates an S/MIME certificate with an email identity. | [operations-1.md](operations-1.md#associateemailidentitycertificate) |
| `BatchGetMetricData` | Retrieves batches of metric data collected based on your sending activity. | [operations-1.md](operations-1.md#batchgetmetricdata) |
| `CancelExportJob` | Cancels an export job. | [operations-1.md](operations-1.md#cancelexportjob) |
| `CreateConfigurationSet` | Create a configuration set. | [operations-1.md](operations-1.md#createconfigurationset) |
| `CreateConfigurationSetEventDestination` | Create an event destination. | [operations-1.md](operations-1.md#createconfigurationseteventdestination) |
| `CreateContact` | Creates a contact, which is an end-user who is receiving the email, and adds them to a contact list. | [operations-1.md](operations-1.md#createcontact) |
| `CreateContactList` | Creates a contact list. | [operations-1.md](operations-1.md#createcontactlist) |
| `CreateCustomVerificationEmailTemplate` | Creates a new custom verification email template. | [operations-1.md](operations-1.md#createcustomverificationemailtemplate) |
| `CreateDedicatedIpPool` | Create a new pool of dedicated IP addresses. | [operations-1.md](operations-1.md#creatededicatedippool) |
| `CreateDeliverabilityTestReport` | Create a new predictive inbox placement test. | [operations-1.md](operations-1.md#createdeliverabilitytestreport) |
| `CreateEmailIdentity` | Starts the process of verifying an email identity. | [operations-1.md](operations-1.md#createemailidentity) |
| `CreateEmailIdentityPolicy` | Creates the specified sending authorization policy for the given identity (an email address or a domain). | [operations-1.md](operations-1.md#createemailidentitypolicy) |
| `CreateEmailTemplate` | Creates an email template. | [operations-1.md](operations-1.md#createemailtemplate) |
| `CreateExportJob` | Creates an export job for a data source and destination. | [operations-1.md](operations-1.md#createexportjob) |
| `CreateImportJob` | Creates an import job for a data destination. | [operations-1.md](operations-1.md#createimportjob) |
| `CreateMultiRegionEndpoint` | Creates a multi-region endpoint (global-endpoint). | [operations-1.md](operations-1.md#createmultiregionendpoint) |
| `CreateTenant` | Create a tenant. | [operations-1.md](operations-1.md#createtenant) |
| `CreateTenantResourceAssociation` | Associate a resource with a tenant. | [operations-1.md](operations-1.md#createtenantresourceassociation) |
| `DeleteConfigurationSet` | Delete an existing configuration set. | [operations-1.md](operations-1.md#deleteconfigurationset) |
| `DeleteConfigurationSetEventDestination` | Delete an event destination. | [operations-1.md](operations-1.md#deleteconfigurationseteventdestination) |
| `DeleteContact` | Removes a contact from a contact list. | [operations-1.md](operations-1.md#deletecontact) |
| `DeleteContactList` | Deletes a contact list and all of the contacts on that list. | [operations-1.md](operations-1.md#deletecontactlist) |
| `DeleteCustomVerificationEmailTemplate` | Deletes an existing custom verification email template. | [operations-1.md](operations-1.md#deletecustomverificationemailtemplate) |
| `DeleteDedicatedIpPool` | Delete a dedicated IP pool. | [operations-1.md](operations-1.md#deletededicatedippool) |
| `DeleteEmailIdentity` | Deletes an email identity. | [operations-1.md](operations-1.md#deleteemailidentity) |
| `DeleteEmailIdentityPolicy` | Deletes the specified sending authorization policy for the given identity (an email address or a domain). | [operations-1.md](operations-1.md#deleteemailidentitypolicy) |
| `DeleteEmailTemplate` | Deletes an email template. | [operations-1.md](operations-1.md#deleteemailtemplate) |
| `DeleteMultiRegionEndpoint` | Deletes a multi-region endpoint (global-endpoint). | [operations-1.md](operations-1.md#deletemultiregionendpoint) |
| `DeleteSuppressedDestination` | Removes an email address from the suppression list for your account or for a specific tenant. | [operations-1.md](operations-1.md#deletesuppresseddestination) |
| `DeleteTenant` | Delete an existing tenant. | [operations-1.md](operations-1.md#deletetenant) |
| `DeleteTenantResourceAssociation` | Delete an association between a tenant and a resource. | [operations-1.md](operations-1.md#deletetenantresourceassociation) |
| `DisassociateEmailIdentityCertificate` | Removes the association between an S/MIME certificate and an email identity. | [operations-1.md](operations-1.md#disassociateemailidentitycertificate) |
| `GetAccount` | Obtain information about the email-sending status and capabilities of your Amazon SES account in the current Amazon Web ... | [operations-1.md](operations-1.md#getaccount) |
| `GetBlacklistReports` | Retrieve a list of the blacklists that your dedicated IP addresses appear on. | [operations-1.md](operations-1.md#getblacklistreports) |
| `GetConfigurationSet` | Get information about an existing configuration set, including the dedicated IP pool that it's associated with, whether ... | [operations-1.md](operations-1.md#getconfigurationset) |
| `GetConfigurationSetEventDestinations` | Retrieve a list of event destinations that are associated with a configuration set. | [operations-1.md](operations-1.md#getconfigurationseteventdestinations) |
| `GetContact` | Returns a contact from a contact list. | [operations-1.md](operations-1.md#getcontact) |
| `GetContactList` | Returns contact list metadata. | [operations-1.md](operations-1.md#getcontactlist) |
| `GetCustomVerificationEmailTemplate` | Returns the custom email verification template for the template name you specify. | [operations-1.md](operations-1.md#getcustomverificationemailtemplate) |
| `GetDedicatedIp` | Get information about a dedicated IP address, including the name of the dedicated IP pool that it's associated with, as ... | [operations-1.md](operations-1.md#getdedicatedip) |
| `GetDedicatedIpPool` | Retrieve information about the dedicated pool. | [operations-1.md](operations-1.md#getdedicatedippool) |
| `GetDedicatedIps` | List the dedicated IP addresses that are associated with your Amazon Web Services account. | [operations-1.md](operations-1.md#getdedicatedips) |
| `GetDeliverabilityDashboardOptions` | Retrieve information about the status of the Deliverability dashboard for your account. | [operations-1.md](operations-1.md#getdeliverabilitydashboardoptions) |
| `GetDeliverabilityTestReport` | Retrieve the results of a predictive inbox placement test. | [operations-1.md](operations-1.md#getdeliverabilitytestreport) |
| `GetDomainDeliverabilityCampaign` | Retrieve all the deliverability data for a specific campaign. | [operations-1.md](operations-1.md#getdomaindeliverabilitycampaign) |
| `GetDomainStatisticsReport` | Retrieve inbox placement and engagement rates for the domains that you use to send email. | [operations-1.md](operations-1.md#getdomainstatisticsreport) |
| `GetEmailAddressInsights` | Provides validation insights about a specific email address, including syntax validation, DNS record checks, mailbox ... | [operations-1.md](operations-1.md#getemailaddressinsights) |
| `GetEmailIdentity` | Provides information about a specific identity, including the identity's verification status, sending authorization ... | [operations-1.md](operations-1.md#getemailidentity) |
| `GetEmailIdentityPolicies` | Returns the requested sending authorization policies for the given identity (an email address or a domain). | [operations-1.md](operations-1.md#getemailidentitypolicies) |
| `GetEmailTemplate` | Displays the template object (which includes the subject line, HTML part and text part) for the template you specify. | [operations-1.md](operations-1.md#getemailtemplate) |
| `GetExportJob` | Provides information about an export job. | [operations-1.md](operations-1.md#getexportjob) |
| `GetImportJob` | Provides information about an import job. | [operations-1.md](operations-1.md#getimportjob) |
| `GetMessageInsights` | Provides information about a specific message, including the from address, the subject, the recipient address, email ... | [operations-1.md](operations-1.md#getmessageinsights) |
| `GetMultiRegionEndpoint` | Displays the multi-region endpoint (global-endpoint) configuration. | [operations-1.md](operations-1.md#getmultiregionendpoint) |
| `GetReputationEntity` | Retrieve information about a specific reputation entity, including its reputation management policy, customer-managed ... | [operations-1.md](operations-1.md#getreputationentity) |
| `GetSuppressedDestination` | Retrieves information about a specific email address that's on the suppression list for your account or for a specific ... | [operations-1.md](operations-1.md#getsuppresseddestination) |
| `GetTenant` | Get information about a specific tenant, including the tenant's name, ID, ARN, creation timestamp, tags, sending ... | [operations-1.md](operations-1.md#gettenant) |
| `ListConfigurationSets` | List all of the configuration sets associated with your account in the current region. | [operations-1.md](operations-1.md#listconfigurationsets) |
| `ListContactLists` | Lists all of the contact lists available. | [operations-1.md](operations-1.md#listcontactlists) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `sesv2`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `sesv2`. | [shapes-2.md](shapes-2.md) |
