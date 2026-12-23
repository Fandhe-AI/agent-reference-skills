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
| `CreateDnsSetupUrl` | Returns a DNS setup URL that you open at the DNS provider of a domain identity to review and approve the DNS records ... | [operations-3.md](operations-3.md#creatednssetupurl) |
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
| `GetHealth` | Retrieves the health of your Amazon SES account in the current Amazon Web Services Region: a score out of 100, its ... | [operations-3.md](operations-3.md#gethealth) |
| `GetImportJob` | Provides information about an import job. | [operations-1.md](operations-1.md#getimportjob) |
| `GetMessageInsights` | Provides information about a specific message, including the from address, the subject, the recipient address, email ... | [operations-1.md](operations-1.md#getmessageinsights) |
| `GetMultiRegionEndpoint` | Displays the multi-region endpoint (global-endpoint) configuration. | [operations-1.md](operations-1.md#getmultiregionendpoint) |
| `GetRecommendation` | Retrieves details about a recommendation for your Amazon SES account in the current Amazon Web Services Region. | [operations-3.md](operations-3.md#getrecommendation) |
| `GetReputationEntity` | Retrieve information about a specific reputation entity, including its reputation management policy, customer-managed ... | [operations-1.md](operations-1.md#getreputationentity) |
| `GetSuppressedDestination` | Retrieves information about a specific email address that's on the suppression list for your account or for a specific ... | [operations-2.md](operations-2.md#getsuppresseddestination) |
| `GetTenant` | Get information about a specific tenant, including the tenant's name, ID, ARN, creation timestamp, tags, sending ... | [operations-2.md](operations-2.md#gettenant) |
| `ListConfigurationSets` | List all of the configuration sets associated with your account in the current region. | [operations-3.md](operations-3.md#listconfigurationsets) |
| `ListContactLists` | Lists all of the contact lists available. | [operations-3.md](operations-3.md#listcontactlists) |
| `ListContacts` | Lists the contacts present in a specific contact list. | [operations-2.md](operations-2.md#listcontacts) |
| `ListCustomVerificationEmailTemplates` | Lists the existing custom verification email templates for your account in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#listcustomverificationemailtemplates) |
| `ListDedicatedIpPools` | List all of the dedicated IP pools that exist in your Amazon Web Services account in the current Region. | [operations-2.md](operations-2.md#listdedicatedippools) |
| `ListDeliverabilityTestReports` | Show a list of the predictive inbox placement tests that you've performed, regardless of their statuses. | [operations-2.md](operations-2.md#listdeliverabilitytestreports) |
| `ListDomainDeliverabilityCampaigns` | Retrieve deliverability data for all the campaigns that used a specific domain to send email during a specified time ... | [operations-2.md](operations-2.md#listdomaindeliverabilitycampaigns) |
| `ListEmailIdentities` | Returns a list of all of the email identities that are associated with your Amazon Web Services account. | [operations-2.md](operations-2.md#listemailidentities) |
| `ListEmailIdentityCertificates` | Lists the S/MIME certificates that are associated with the specified email identity. | [operations-2.md](operations-2.md#listemailidentitycertificates) |
| `ListEmailTemplates` | Lists the email templates present in your Amazon SES account in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#listemailtemplates) |
| `ListExportJobs` | Lists all of the export jobs. | [operations-2.md](operations-2.md#listexportjobs) |
| `ListImportJobs` | Lists all of the import jobs. | [operations-2.md](operations-2.md#listimportjobs) |
| `ListMultiRegionEndpoints` | List the multi-region endpoints (global-endpoints). | [operations-2.md](operations-2.md#listmultiregionendpoints) |
| `ListRecommendationEvents` | Lists the history of a recommendation in your Amazon SES account in the current Amazon Web Services Region: what Amazon ... | [operations-3.md](operations-3.md#listrecommendationevents) |
| `ListRecommendations` | Lists the recommendations present in your Amazon SES account in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#listrecommendations) |
| `ListReputationEntities` | List reputation entities in your Amazon SES account in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#listreputationentities) |
| `ListResourceTenants` | List all tenants associated with a specific resource. | [operations-2.md](operations-2.md#listresourcetenants) |
| `ListSuppressedDestinations` | Retrieves a list of email addresses that are on the suppression list for your account or for a specific tenant. | [operations-2.md](operations-2.md#listsuppresseddestinations) |
| `ListTagsForResource` | Retrieve a list of the tags (keys and values) that are associated with a specified resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTenantResources` | List all resources associated with a specific tenant. | [operations-2.md](operations-2.md#listtenantresources) |
| `ListTenants` | List all tenants associated with your account in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#listtenants) |
| `PutAccountDedicatedIpWarmupAttributes` | Enable or disable the automatic warm-up feature for dedicated IP addresses. | [operations-2.md](operations-2.md#putaccountdedicatedipwarmupattributes) |
| `PutAccountDeliveryAttributes` | Set the shared pool delivery mode for your Amazon SES account in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#putaccountdeliveryattributes) |
| `PutAccountDetails` | Update your Amazon SES account details. | [operations-2.md](operations-2.md#putaccountdetails) |
| `PutAccountPricingAttributes` | Set the pricing plan for your Amazon SES account. | [operations-2.md](operations-2.md#putaccountpricingattributes) |
| `PutAccountSendingAttributes` | Enable or disable the ability of your account to send email. | [operations-2.md](operations-2.md#putaccountsendingattributes) |
| `PutAccountSuppressionAttributes` | Change the settings for the account-level suppression list. | [operations-2.md](operations-2.md#putaccountsuppressionattributes) |
| `PutAccountVdmAttributes` | Update your Amazon SES account VDM attributes. | [operations-2.md](operations-2.md#putaccountvdmattributes) |
| `PutConfigurationSetArchivingOptions` | Associate the configuration set with a MailManager archive. | [operations-2.md](operations-2.md#putconfigurationsetarchivingoptions) |
| `PutConfigurationSetDeliveryOptions` | Specify the delivery options for a configuration set. | [operations-2.md](operations-2.md#putconfigurationsetdeliveryoptions) |
| `PutConfigurationSetReputationOptions` | Enable or disable collection of reputation metrics for emails that you send using a particular configuration set in a ... | [operations-2.md](operations-2.md#putconfigurationsetreputationoptions) |
| `PutConfigurationSetSendingOptions` | Enable or disable email sending for messages that use a particular configuration set in a specific Amazon Web Services ... | [operations-2.md](operations-2.md#putconfigurationsetsendingoptions) |
| `PutConfigurationSetSuppressionOptions` | Specify the suppression list preferences for a configuration set. | [operations-2.md](operations-2.md#putconfigurationsetsuppressionoptions) |
| `PutConfigurationSetTrackingOptions` | Specify a custom domain to use for open and click tracking elements in email that you send. | [operations-2.md](operations-2.md#putconfigurationsettrackingoptions) |
| `PutConfigurationSetVdmOptions` | Specify VDM preferences for email that you send using the configuration set. | [operations-2.md](operations-2.md#putconfigurationsetvdmoptions) |
| `PutDedicatedIpInPool` | Move a dedicated IP address to an existing dedicated IP pool. | [operations-2.md](operations-2.md#putdedicatedipinpool) |
| `PutDedicatedIpPoolScalingAttributes` | Used to convert a dedicated IP pool to a different scaling mode. | [operations-2.md](operations-2.md#putdedicatedippoolscalingattributes) |
| `PutDedicatedIpWarmupAttributes` |  | [operations-2.md](operations-2.md#putdedicatedipwarmupattributes) |
| `PutDeliverabilityDashboardOption` | Enable or disable the Deliverability dashboard. | [operations-2.md](operations-2.md#putdeliverabilitydashboardoption) |
| `PutEmailIdentityConfigurationSetAttributes` | Used to associate a configuration set with an email identity. | [operations-2.md](operations-2.md#putemailidentityconfigurationsetattributes) |
| `PutEmailIdentityDkimAttributes` | Used to enable or disable DKIM authentication for an email identity. | [operations-2.md](operations-2.md#putemailidentitydkimattributes) |
| `PutEmailIdentityDkimSigningAttributes` | Used to configure or change the DKIM authentication settings for an email domain identity. | [operations-2.md](operations-2.md#putemailidentitydkimsigningattributes) |
| `PutEmailIdentityFeedbackAttributes` | Used to enable or disable feedback forwarding for an identity. | [operations-2.md](operations-2.md#putemailidentityfeedbackattributes) |
| `PutEmailIdentityMailFromAttributes` | Used to enable or disable the custom Mail-From domain configuration for an email identity. | [operations-2.md](operations-2.md#putemailidentitymailfromattributes) |
| `PutSuppressedDestination` | Adds an email address to the suppression list for your account or for a specific tenant. | [operations-2.md](operations-2.md#putsuppresseddestination) |
| `PutTenantSuppressionAttributes` | Configure the suppression list preferences for a tenant. | [operations-2.md](operations-2.md#puttenantsuppressionattributes) |
| `SendBulkEmail` | Composes an email message to multiple destinations. | [operations-2.md](operations-2.md#sendbulkemail) |
| `SendCustomVerificationEmail` | Adds an email address to the list of identities for your Amazon SES account in the current Amazon Web Services Region ... | [operations-2.md](operations-2.md#sendcustomverificationemail) |
| `SendEmail` | Sends an email message. | [operations-2.md](operations-2.md#sendemail) |
| `TagResource` | Add one or more tags (keys and values) to a specified resource. | [operations-2.md](operations-2.md#tagresource) |
| `TestRenderEmailTemplate` | Creates a preview of the MIME content of an email when provided with a template and a set of replacement data. | [operations-2.md](operations-2.md#testrenderemailtemplate) |
| `UntagResource` | Remove one or more tags (keys and values) from a specified resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateConfigurationSet` | Updates an existing configuration set. | [operations-2.md](operations-2.md#updateconfigurationset) |
| `UpdateConfigurationSetEventDestination` | Update the configuration of an event destination for a configuration set. | [operations-2.md](operations-2.md#updateconfigurationseteventdestination) |
| `UpdateContact` | Updates a contact's preferences for a list. | [operations-2.md](operations-2.md#updatecontact) |
| `UpdateContactList` | Updates contact list metadata. | [operations-2.md](operations-2.md#updatecontactlist) |
| `UpdateCustomVerificationEmailTemplate` | Updates an existing custom verification email template. | [operations-2.md](operations-2.md#updatecustomverificationemailtemplate) |
| `UpdateEmailIdentityPolicy` | Updates the specified sending authorization policy for the given identity (an email address or a domain). | [operations-2.md](operations-2.md#updateemailidentitypolicy) |
| `UpdateEmailTemplate` | Updates an email template. | [operations-2.md](operations-2.md#updateemailtemplate) |
| `UpdateRecommendation` | Records your decision on a recommendation in your Amazon SES account in the current Amazon Web Services Region. | [operations-3.md](operations-3.md#updaterecommendation) |
| `UpdateReputationEntityCustomerManagedStatus` | Update the customer-managed sending status for a reputation entity. | [operations-2.md](operations-2.md#updatereputationentitycustomermanagedstatus) |
| `UpdateReputationEntityPolicy` | Update the reputation management policy for a reputation entity. | [operations-2.md](operations-2.md#updatereputationentitypolicy) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `sesv2`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `sesv2`. | [shapes-2.md](shapes-2.md) |
