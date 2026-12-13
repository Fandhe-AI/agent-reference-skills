# Amazon Simple Email Service API (ses)

| Name | Description | Path |
|---|---|---|
| `CloneReceiptRuleSet` | Creates a receipt rule set by cloning an existing one. | [operations-1.md](operations-1.md#clonereceiptruleset) |
| `CreateConfigurationSet` | Creates a configuration set. | [operations-1.md](operations-1.md#createconfigurationset) |
| `CreateConfigurationSetEventDestination` | Creates a configuration set event destination. | [operations-1.md](operations-1.md#createconfigurationseteventdestination) |
| `CreateConfigurationSetTrackingOptions` | Creates an association between a configuration set and a custom domain for open and click event tracking. | [operations-1.md](operations-1.md#createconfigurationsettrackingoptions) |
| `CreateCustomVerificationEmailTemplate` | Creates a new custom verification email template. | [operations-1.md](operations-1.md#createcustomverificationemailtemplate) |
| `CreateReceiptFilter` | Creates a new IP address filter. | [operations-1.md](operations-1.md#createreceiptfilter) |
| `CreateReceiptRule` | Creates a receipt rule. | [operations-1.md](operations-1.md#createreceiptrule) |
| `CreateReceiptRuleSet` | Creates an empty receipt rule set. | [operations-1.md](operations-1.md#createreceiptruleset) |
| `CreateTemplate` | Creates an email template. | [operations-1.md](operations-1.md#createtemplate) |
| `DeleteConfigurationSet` | Deletes a configuration set. | [operations-1.md](operations-1.md#deleteconfigurationset) |
| `DeleteConfigurationSetEventDestination` | Deletes a configuration set event destination. | [operations-1.md](operations-1.md#deleteconfigurationseteventdestination) |
| `DeleteConfigurationSetTrackingOptions` | Deletes an association between a configuration set and a custom domain for open and click event tracking. | [operations-1.md](operations-1.md#deleteconfigurationsettrackingoptions) |
| `DeleteCustomVerificationEmailTemplate` | Deletes an existing custom verification email template. | [operations-1.md](operations-1.md#deletecustomverificationemailtemplate) |
| `DeleteIdentity` | Deletes the specified identity (an email address or a domain) from the list of verified identities. | [operations-1.md](operations-1.md#deleteidentity) |
| `DeleteIdentityPolicy` | Deletes the specified sending authorization policy for the given identity (an email address or a domain). | [operations-1.md](operations-1.md#deleteidentitypolicy) |
| `DeleteReceiptFilter` | Deletes the specified IP address filter. | [operations-1.md](operations-1.md#deletereceiptfilter) |
| `DeleteReceiptRule` | Deletes the specified receipt rule. | [operations-1.md](operations-1.md#deletereceiptrule) |
| `DeleteReceiptRuleSet` | Deletes the specified receipt rule set and all of the receipt rules it contains. | [operations-1.md](operations-1.md#deletereceiptruleset) |
| `DeleteTemplate` | Deletes an email template. | [operations-1.md](operations-1.md#deletetemplate) |
| `DeleteVerifiedEmailAddress` | Deprecated. | [operations-1.md](operations-1.md#deleteverifiedemailaddress) |
| `DescribeActiveReceiptRuleSet` | Returns the metadata and receipt rules for the receipt rule set that is currently active. | [operations-1.md](operations-1.md#describeactivereceiptruleset) |
| `DescribeConfigurationSet` | Returns the details of the specified configuration set. | [operations-1.md](operations-1.md#describeconfigurationset) |
| `DescribeReceiptRule` | Returns the details of the specified receipt rule. | [operations-1.md](operations-1.md#describereceiptrule) |
| `DescribeReceiptRuleSet` | Returns the details of the specified receipt rule set. | [operations-1.md](operations-1.md#describereceiptruleset) |
| `GetAccountSendingEnabled` | Returns the email sending status of the Amazon SES account for the current Region. | [operations-1.md](operations-1.md#getaccountsendingenabled) |
| `GetCustomVerificationEmailTemplate` | Returns the custom email verification template for the template name you specify. | [operations-1.md](operations-1.md#getcustomverificationemailtemplate) |
| `GetIdentityDkimAttributes` | Returns the current status of Easy DKIM signing for an entity. | [operations-1.md](operations-1.md#getidentitydkimattributes) |
| `GetIdentityMailFromDomainAttributes` | Returns the custom MAIL FROM attributes for a list of identities (email addresses : domains). | [operations-1.md](operations-1.md#getidentitymailfromdomainattributes) |
| `GetIdentityNotificationAttributes` | Given a list of verified identities (email addresses and/or domains), returns a structure describing identity ... | [operations-1.md](operations-1.md#getidentitynotificationattributes) |
| `GetIdentityPolicies` | Returns the requested sending authorization policies for the given identity (an email address or a domain). | [operations-1.md](operations-1.md#getidentitypolicies) |
| `GetIdentityVerificationAttributes` | Given a list of identities (email addresses and/or domains), returns the verification status and (for domain ... | [operations-1.md](operations-1.md#getidentityverificationattributes) |
| `GetSendQuota` | Provides the sending limits for the Amazon SES account. | [operations-1.md](operations-1.md#getsendquota) |
| `GetSendStatistics` | Provides sending statistics for the current Amazon Web Services Region. | [operations-1.md](operations-1.md#getsendstatistics) |
| `GetTemplate` | Displays the template object (which includes the Subject line, HTML part and text part) for the template you specify. | [operations-1.md](operations-1.md#gettemplate) |
| `ListConfigurationSets` | Provides a list of the configuration sets associated with your Amazon SES account in the current Amazon Web Services ... | [operations-1.md](operations-1.md#listconfigurationsets) |
| `ListCustomVerificationEmailTemplates` | Lists the existing custom verification email templates for your account in the current Amazon Web Services Region. | [operations-1.md](operations-1.md#listcustomverificationemailtemplates) |
| `ListIdentities` | Returns a list containing all of the identities (email addresses and domains) for your Amazon Web Services account in ... | [operations-1.md](operations-1.md#listidentities) |
| `ListIdentityPolicies` | Returns a list of sending authorization policies that are attached to the given identity (an email address or a domain). | [operations-1.md](operations-1.md#listidentitypolicies) |
| `ListReceiptFilters` | Lists the IP address filters associated with your Amazon Web Services account in the current Amazon Web Services Region. | [operations-1.md](operations-1.md#listreceiptfilters) |
| `ListReceiptRuleSets` | Lists the receipt rule sets that exist under your Amazon Web Services account in the current Amazon Web Services Region. | [operations-1.md](operations-1.md#listreceiptrulesets) |
| `ListTemplates` | Lists the email templates present in your Amazon SES account in the current Amazon Web Services Region. | [operations-1.md](operations-1.md#listtemplates) |
| `ListVerifiedEmailAddresses` | Deprecated. | [operations-1.md](operations-1.md#listverifiedemailaddresses) |
| `PutConfigurationSetDeliveryOptions` | Adds or updates the delivery options for a configuration set. | [operations-1.md](operations-1.md#putconfigurationsetdeliveryoptions) |
| `PutIdentityPolicy` | Adds or updates a sending authorization policy for the specified identity (an email address or a domain). | [operations-1.md](operations-1.md#putidentitypolicy) |
| `ReorderReceiptRuleSet` | Reorders the receipt rules within a receipt rule set. | [operations-2.md](operations-2.md#reorderreceiptruleset) |
| `SendBounce` | Generates and sends a bounce message to the sender of an email you received through Amazon SES. | [operations-2.md](operations-2.md#sendbounce) |
| `SendBulkTemplatedEmail` | Composes an email message to multiple destinations. | [operations-2.md](operations-2.md#sendbulktemplatedemail) |
| `SendCustomVerificationEmail` | Adds an email address to the list of identities for your Amazon SES account in the current Amazon Web Services Region ... | [operations-2.md](operations-2.md#sendcustomverificationemail) |
| `SendEmail` | Composes an email message and immediately queues it for sending. | [operations-2.md](operations-2.md#sendemail) |
| `SendRawEmail` | Composes an email message and immediately queues it for sending. | [operations-2.md](operations-2.md#sendrawemail) |
| `SendTemplatedEmail` | Composes an email message using an email template and immediately queues it for sending. | [operations-2.md](operations-2.md#sendtemplatedemail) |
| `SetActiveReceiptRuleSet` | Sets the specified receipt rule set as the active receipt rule set. | [operations-2.md](operations-2.md#setactivereceiptruleset) |
| `SetIdentityDkimEnabled` | Enables or disables Easy DKIM signing of email sent from an identity. | [operations-2.md](operations-2.md#setidentitydkimenabled) |
| `SetIdentityFeedbackForwardingEnabled` | Given an identity (an email address or a domain), enables or disables whether Amazon SES forwards bounce and complaint ... | [operations-2.md](operations-2.md#setidentityfeedbackforwardingenabled) |
| `SetIdentityHeadersInNotificationsEnabled` | Given an identity (an email address or a domain), sets whether Amazon SES includes the original email headers in the ... | [operations-2.md](operations-2.md#setidentityheadersinnotificationsenabled) |
| `SetIdentityMailFromDomain` | Enables or disables the custom MAIL FROM domain setup for a verified identity (an email address or a domain). | [operations-2.md](operations-2.md#setidentitymailfromdomain) |
| `SetIdentityNotificationTopic` | Sets an Amazon Simple Notification Service (Amazon SNS) topic to use when delivering notifications. | [operations-2.md](operations-2.md#setidentitynotificationtopic) |
| `SetReceiptRulePosition` | Sets the position of the specified receipt rule in the receipt rule set. | [operations-2.md](operations-2.md#setreceiptruleposition) |
| `TestRenderTemplate` | Creates a preview of the MIME content of an email when provided with a template and a set of replacement data. | [operations-2.md](operations-2.md#testrendertemplate) |
| `UpdateAccountSendingEnabled` | Enables or disables email sending across your entire Amazon SES account in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#updateaccountsendingenabled) |
| `UpdateConfigurationSetEventDestination` | Updates the event destination of a configuration set. | [operations-2.md](operations-2.md#updateconfigurationseteventdestination) |
| `UpdateConfigurationSetReputationMetricsEnabled` | Enables or disables the publishing of reputation metrics for emails sent using a specific configuration set in a given ... | [operations-2.md](operations-2.md#updateconfigurationsetreputationmetricsenabled) |
| `UpdateConfigurationSetSendingEnabled` | Enables or disables email sending for messages sent using a specific configuration set in a given Amazon Web Services ... | [operations-2.md](operations-2.md#updateconfigurationsetsendingenabled) |
| `UpdateConfigurationSetTrackingOptions` | Modifies an association between a configuration set and a custom domain for open and click event tracking. | [operations-2.md](operations-2.md#updateconfigurationsettrackingoptions) |
| `UpdateCustomVerificationEmailTemplate` | Updates an existing custom verification email template. | [operations-2.md](operations-2.md#updatecustomverificationemailtemplate) |
| `UpdateReceiptRule` | Updates a receipt rule. | [operations-2.md](operations-2.md#updatereceiptrule) |
| `UpdateTemplate` | Updates an email template. | [operations-2.md](operations-2.md#updatetemplate) |
| `VerifyDomainDkim` | Returns a set of DKIM tokens for a domain identity. | [operations-2.md](operations-2.md#verifydomaindkim) |
| `VerifyDomainIdentity` | Adds a domain to the list of identities for your Amazon SES account in the current Amazon Web Services Region and ... | [operations-2.md](operations-2.md#verifydomainidentity) |
| `VerifyEmailAddress` | Deprecated. | [operations-2.md](operations-2.md#verifyemailaddress) |
| `VerifyEmailIdentity` | Adds an email address to the list of identities for your Amazon SES account in the current Amazon Web Services Region ... | [operations-2.md](operations-2.md#verifyemailidentity) |
| Data types | Structures, unions, enums and errors referenced by the operations of `ses`. | [shapes-1.md](shapes-1.md) |
