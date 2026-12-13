# Amazon Pinpoint Email Service API (pinpoint-email)

| Name | Description | Path |
|---|---|---|
| `CreateConfigurationSet` | Create a configuration set. | [operations-1.md](operations-1.md#createconfigurationset) |
| `CreateConfigurationSetEventDestination` | Create an event destination. | [operations-1.md](operations-1.md#createconfigurationseteventdestination) |
| `CreateDedicatedIpPool` | Create a new pool of dedicated IP addresses. | [operations-1.md](operations-1.md#creatededicatedippool) |
| `CreateDeliverabilityTestReport` | Create a new predictive inbox placement test. | [operations-1.md](operations-1.md#createdeliverabilitytestreport) |
| `CreateEmailIdentity` | Verifies an email identity for use with Amazon Pinpoint. | [operations-1.md](operations-1.md#createemailidentity) |
| `DeleteConfigurationSet` | Delete an existing configuration set. | [operations-1.md](operations-1.md#deleteconfigurationset) |
| `DeleteConfigurationSetEventDestination` | Delete an event destination. | [operations-1.md](operations-1.md#deleteconfigurationseteventdestination) |
| `DeleteDedicatedIpPool` | Delete a dedicated IP pool. | [operations-1.md](operations-1.md#deletededicatedippool) |
| `DeleteEmailIdentity` | Deletes an email identity that you previously verified for use with Amazon Pinpoint. | [operations-1.md](operations-1.md#deleteemailidentity) |
| `GetAccount` | Obtain information about the email-sending status and capabilities of your Amazon Pinpoint account in the current AWS ... | [operations-1.md](operations-1.md#getaccount) |
| `GetBlacklistReports` | Retrieve a list of the blacklists that your dedicated IP addresses appear on. | [operations-1.md](operations-1.md#getblacklistreports) |
| `GetConfigurationSet` | Get information about an existing configuration set, including the dedicated IP pool that it's associated with, whether ... | [operations-1.md](operations-1.md#getconfigurationset) |
| `GetConfigurationSetEventDestinations` | Retrieve a list of event destinations that are associated with a configuration set. | [operations-1.md](operations-1.md#getconfigurationseteventdestinations) |
| `GetDedicatedIp` | Get information about a dedicated IP address, including the name of the dedicated IP pool that it's associated with, as ... | [operations-1.md](operations-1.md#getdedicatedip) |
| `GetDedicatedIps` | List the dedicated IP addresses that are associated with your Amazon Pinpoint account. | [operations-1.md](operations-1.md#getdedicatedips) |
| `GetDeliverabilityDashboardOptions` | Retrieve information about the status of the Deliverability dashboard for your Amazon Pinpoint account. | [operations-1.md](operations-1.md#getdeliverabilitydashboardoptions) |
| `GetDeliverabilityTestReport` | Retrieve the results of a predictive inbox placement test. | [operations-1.md](operations-1.md#getdeliverabilitytestreport) |
| `GetDomainDeliverabilityCampaign` | Retrieve all the deliverability data for a specific campaign. | [operations-1.md](operations-1.md#getdomaindeliverabilitycampaign) |
| `GetDomainStatisticsReport` | Retrieve inbox placement and engagement rates for the domains that you use to send email. | [operations-1.md](operations-1.md#getdomainstatisticsreport) |
| `GetEmailIdentity` | Provides information about a specific identity associated with your Amazon Pinpoint account, including the identity's ... | [operations-1.md](operations-1.md#getemailidentity) |
| `ListConfigurationSets` | List all of the configuration sets associated with your Amazon Pinpoint account in the current region. | [operations-1.md](operations-1.md#listconfigurationsets) |
| `ListDedicatedIpPools` | List all of the dedicated IP pools that exist in your Amazon Pinpoint account in the current AWS Region. | [operations-1.md](operations-1.md#listdedicatedippools) |
| `ListDeliverabilityTestReports` | Show a list of the predictive inbox placement tests that you've performed, regardless of their statuses. | [operations-1.md](operations-1.md#listdeliverabilitytestreports) |
| `ListDomainDeliverabilityCampaigns` | Retrieve deliverability data for all the campaigns that used a specific domain to send email during a specified time ... | [operations-1.md](operations-1.md#listdomaindeliverabilitycampaigns) |
| `ListEmailIdentities` | Returns a list of all of the email identities that are associated with your Amazon Pinpoint account. | [operations-1.md](operations-1.md#listemailidentities) |
| `ListTagsForResource` | Retrieve a list of the tags (keys and values) that are associated with a specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutAccountDedicatedIpWarmupAttributes` | Enable or disable the automatic warm-up feature for dedicated IP addresses. | [operations-1.md](operations-1.md#putaccountdedicatedipwarmupattributes) |
| `PutAccountSendingAttributes` | Enable or disable the ability of your account to send email. | [operations-1.md](operations-1.md#putaccountsendingattributes) |
| `PutConfigurationSetDeliveryOptions` | Associate a configuration set with a dedicated IP pool. | [operations-1.md](operations-1.md#putconfigurationsetdeliveryoptions) |
| `PutConfigurationSetReputationOptions` | Enable or disable collection of reputation metrics for emails that you send using a particular configuration set in a ... | [operations-1.md](operations-1.md#putconfigurationsetreputationoptions) |
| `PutConfigurationSetSendingOptions` | Enable or disable email sending for messages that use a particular configuration set in a specific AWS Region. | [operations-1.md](operations-1.md#putconfigurationsetsendingoptions) |
| `PutConfigurationSetTrackingOptions` | Specify a custom domain to use for open and click tracking elements in email that you send using Amazon Pinpoint. | [operations-1.md](operations-1.md#putconfigurationsettrackingoptions) |
| `PutDedicatedIpInPool` | Move a dedicated IP address to an existing dedicated IP pool. | [operations-1.md](operations-1.md#putdedicatedipinpool) |
| `PutDedicatedIpWarmupAttributes` |  | [operations-1.md](operations-1.md#putdedicatedipwarmupattributes) |
| `PutDeliverabilityDashboardOption` | Enable or disable the Deliverability dashboard for your Amazon Pinpoint account. | [operations-1.md](operations-1.md#putdeliverabilitydashboardoption) |
| `PutEmailIdentityDkimAttributes` | Used to enable or disable DKIM authentication for an email identity. | [operations-1.md](operations-1.md#putemailidentitydkimattributes) |
| `PutEmailIdentityFeedbackAttributes` | Used to enable or disable feedback forwarding for an identity. | [operations-1.md](operations-1.md#putemailidentityfeedbackattributes) |
| `PutEmailIdentityMailFromAttributes` | Used to enable or disable the custom Mail-From domain configuration for an email identity. | [operations-1.md](operations-1.md#putemailidentitymailfromattributes) |
| `SendEmail` | Sends an email message. | [operations-1.md](operations-1.md#sendemail) |
| `TagResource` | Add one or more tags (keys and values) to a specified resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Remove one or more tags (keys and values) from a specified resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateConfigurationSetEventDestination` | Update the configuration of an event destination for a configuration set. | [operations-1.md](operations-1.md#updateconfigurationseteventdestination) |
| Data types | Structures, unions, enums and errors referenced by the operations of `pinpoint-email`. | [shapes-1.md](shapes-1.md) |
