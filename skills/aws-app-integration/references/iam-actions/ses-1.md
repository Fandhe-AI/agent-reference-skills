---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html
---

# Amazon Pinpoint Email Service / Amazon SES / Amazon Simple Email Service - Mail Manager / Amazon Simple Email Service v2 IAM actions, resources and condition keys (`ses`) (part 1/2)

## Signature / Usage

Use `ses:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ses` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/ses/latest/dg/control-user-access.html (lines 172-184 of its Markdown twin https://docs.aws.amazon.com/ses/latest/dg/control-user-access.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement":[
    {
      "Effect":"Allow",
      "Action":[
        "ses:SendEmail",
        "ses:SendRawEmail"
      ],
      "Resource":"*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ses:CreateConfigurationSet` | Grants permission to create a configuration set<br>Grants permission to create a new configuration set | Write | configuration-set, dedicated-ip-pool, configuration-set\*, mailmanager-archive | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion` |
| `ses:CreateConfigurationSetEventDestination` | Grants permission to create a configuration set event destination | Write | configuration-set\*, configuration-set | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:CreateDedicatedIpPool` | Grants permission to create a new pool of dedicated IP addresses | Write | dedicated-ip-pool, dedicated-ip-pool\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion` |
| `ses:CreateDeliverabilityTestReport` | Grants permission to create a new predictive inbox placement test | Write | identity\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion` |
| `ses:CreateEmailIdentity` | Grants permission to start the process of verifying an email identity | Write | identity, identity\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion` |
| `ses:DeleteConfigurationSet` | Grants permission to delete an existing configuration set | Write | configuration-set\*, configuration-set | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DeleteConfigurationSetEventDestination` | Grants permission to delete an event destination | Write | configuration-set\*, configuration-set | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DeleteDedicatedIpPool` | Grants permission to delete a dedicated IP pool | Write | dedicated-ip-pool\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DeleteEmailIdentity` | Grants permission to delete an email identity that you previously verified<br>Grants permission to delete an email identity | Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetAccount` | Grants permission to get information about the email-sending status and capabilities<br>Grants permission to get information about the email-sending status and capabilities for your account | Read | not listed | `ses:ApiVersion` |
| `ses:GetBlacklistReports` | Grants permission to retrieve a list of the deny lists on which your dedicated IP addresses appear<br>Grants permission to retrieve a list of the deny lists on which your dedicated IP addresses or tracked domains appear | Read | not listed | `ses:ApiVersion` |
| `ses:GetConfigurationSet` | Grants permission to get information about an existing configuration set | Read | configuration-set\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetConfigurationSetEventDestinations` | Grants permission to retrieve a list of event destinations that are associated with a configuration set | Read | configuration-set\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetDedicatedIp` | Grants permission to get information about a dedicated IP address | Read | not listed | `ses:ApiVersion` |
| `ses:GetDedicatedIps` | Grants permission to list the dedicated IP addresses that are associated with your account<br>Grants permission to list the dedicated IP addresses a dedicated IP pool | Read | dedicated-ip-pool\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetDeliverabilityDashboardOptions` | Grants permission to get the status of the Deliverability dashboard | Read | not listed | `ses:ApiVersion` |
| `ses:GetDeliverabilityTestReport` | Grants permission to retrieve the results of a predictive inbox placement test | Read | deliverability-test-report\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetDomainDeliverabilityCampaign` | Grants permission to retrieve all the deliverability data for a specific campaign | Read | not listed | `ses:ApiVersion` |
| `ses:GetDomainStatisticsReport` | Grants permission to retrieve inbox placement and engagement rates for the domains that you use to send email | Read | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetEmailIdentity` | Grants permission to get information about a specific identity associated with your account<br>Grants permission to get information about a specific identity | Read | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ListConfigurationSets` | Grants permission to list all of the configuration sets associated with your account<br>Grants permission to list all of the configuration sets for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListDedicatedIpPools` | Grants permission to list all of the dedicated IP pools that exist in your account<br>Grants permission to list all of the dedicated IP pools for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListDeliverabilityTestReports` | Grants permission to retrieve a list of the predictive inbox placement tests that you've performed, regardless of their statuses<br>Grants permission to retrieve the list of the predictive inbox placement tests that you've performed, regardless of their statuses, for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListDomainDeliverabilityCampaigns` | Grants permission to retrieve deliverability data for all the campaigns that used a specific domain to send email during a specified time range<br>Grants permission to list deliverability data for campaigns that used a specific domain to send email during a specified time range | Read | not listed | `ses:ApiVersion` |
| `ses:ListEmailIdentities` | Grants permission to list all of the email identities that are associated with your account<br>Grants permission to list the email identities for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListTagsForResource` | Grants permission to retrieve a list of the tags (keys and values) that are associated with a specific resource<br>Grants permission to list all of the tags associated with the resource<br>Grants permission to retrieve a list of the tags (keys and values) that are associated with a specific resource for your account | Read | configuration-set, dedicated-ip-pool, deliverability-test-report, identity, addon-instance, addon-subscription, mailmanager-archive, mailmanager-ingress-point, mailmanager-rule-set, mailmanager-smtp-relay, mailmanager-traffic-policy, contact-list, custom-verification-email-template, template, tenant | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion`, `ses:MailManagerIngressPointType` |
| `ses:PutAccountDedicatedIpWarmupAttributes` | Grants permission to enable or disable the automatic warm-up feature for dedicated IP addresses | Write | not listed | `ses:ApiVersion` |
| `ses:PutAccountSendingAttributes` | Grants permission to enable or disable the ability of your account to send email<br>Grants permission to enable or disable the ability to send email for your account | Write | not listed | `ses:ApiVersion` |
| `ses:PutConfigurationSetDeliveryOptions` | Grants permission to associate a configuration set with a dedicated IP pool<br>Grants permission to add or update the delivery options for a configuration set | Write | configuration-set\*, dedicated-ip-pool, configuration-set | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutConfigurationSetReputationOptions` | Grants permission to enable or disable collection of reputation metrics for emails that you send using a particular configuration set | Write | configuration-set\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutConfigurationSetSendingOptions` | Grants permission to enable or disable email sending for messages that use a particular configuration set | Write | configuration-set\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutConfigurationSetTrackingOptions` | Grants permission to specify a custom domain to use for open and click tracking elements in email that you send using a particular configuration set<br>Grants permission to specify a custom domain to use for open and click tracking elements in email that you send for a particular configuration set | Write | configuration-set\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutDedicatedIpInPool` | Grants permission to move a dedicated IP address to an existing dedicated IP pool | Write | dedicated-ip-pool\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutDedicatedIpWarmupAttributes` | Grants permission to enable dedicated IP warm up attributes<br>Grants permission to put Dedicated IP warm up attributes | Write | not listed | `ses:ApiVersion` |
| `ses:PutDeliverabilityDashboardOption` | Grants permission to enable or disable the Deliverability dashboard | Write | not listed | `ses:ApiVersion` |
| `ses:PutEmailIdentityDkimAttributes` | Grants permission to enable or disable DKIM authentication for an email identity | Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutEmailIdentityFeedbackAttributes` | Grants permission to enable or disable feedback forwarding for an identity<br>Grants permission to enable or disable feedback forwarding for an email identity | Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutEmailIdentityMailFromAttributes` | Grants permission to enable or disable the custom MAIL FROM domain configuration for an email identity | Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:SendEmail` | Grants permission to send an email message | Write | configuration-set, identity\*, template | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion`, `ses:FeedbackAddress`, `ses:FromAddress`, `ses:FromDisplayName`, `ses:Recipients`, `ses:MultiRegionEndpointId`, `ses:TenantName` |
| `ses:TagResource` | Grants permission to add one or more tags (keys and values) to a specified resource | Tagging, Write | configuration-set, dedicated-ip-pool, deliverability-test-report, identity, addon-instance, addon-subscription, mailmanager-address-list, mailmanager-archive, mailmanager-ingress-point, mailmanager-rule-set, mailmanager-smtp-relay, mailmanager-traffic-policy, contact-list, custom-verification-email-template, template, tenant | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion`, `ses:MailManagerIngressPointType` |
| `ses:UntagResource` | Grants permission to remove one or more tags (keys and values) from a specified resource | Tagging, Write | configuration-set, dedicated-ip-pool, deliverability-test-report, identity, addon-instance, addon-subscription, mailmanager-address-list, mailmanager-archive, mailmanager-ingress-point, mailmanager-rule-set, mailmanager-smtp-relay, mailmanager-traffic-policy, contact-list, custom-verification-email-template, template, tenant | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion`, `ses:MailManagerIngressPointType` |
| `ses:UpdateConfigurationSetEventDestination` | Grants permission to update the configuration of an event destination for a configuration set<br>Grants permission to update the event destination of a configuration set | Write | configuration-set\*, configuration-set | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:CloneReceiptRuleSet` | Grants permission to create a receipt rule set by cloning an existing one | Write | not listed | `ses:ApiVersion` |
| `ses:CreateConfigurationSetTrackingOptions` | Grants permission to creates an association between a configuration set and a custom domain for open and click event tracking | Write | not listed | `ses:ApiVersion` |
| `ses:CreateCustomVerificationEmailTemplate` | Grants permission to create a new custom verification email template | Write | custom-verification-email-template, custom-verification-email-template\* | `ses:ApiVersion`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ses:CreateReceiptFilter` | Grants permission to create a new IP address filter | Write | not listed | `ses:ApiVersion` |
| `ses:CreateReceiptRule` | Grants permission to create a receipt rule | Write | not listed | `ses:ApiVersion` |
| `ses:CreateReceiptRuleSet` | Grants permission to create an empty receipt rule set | Write | not listed | `ses:ApiVersion` |
| `ses:CreateTemplate` | Grants permission to creates an email template | Write | not listed | `ses:ApiVersion` |
| `ses:DeleteConfigurationSetTrackingOptions` | Grants permission to delete an association between a configuration set and a custom domain for open and click event tracking | Write | not listed | `ses:ApiVersion` |
| `ses:DeleteCustomVerificationEmailTemplate` | Grants permission to delete an existing custom verification email template | Write | custom-verification-email-template, custom-verification-email-template\* | `ses:ApiVersion`, `aws:ResourceTag/${TagKey}` |
| `ses:DeleteIdentity` | Grants permission to delete the specified identity | Write | not listed | `ses:ApiVersion` |
| `ses:DeleteIdentityPolicy` | Grants permission to delete the specified sending authorization policy for the given identity (an email address or a domain) | Permissions management, Write | not listed | `ses:ApiVersion` |
| `ses:DeleteReceiptFilter` | Grants permission to delete the specified IP address filter | Write | not listed | `ses:ApiVersion` |
| `ses:DeleteReceiptRule` | Grants permission to delete the specified receipt rule | Write | not listed | `ses:ApiVersion` |
| `ses:DeleteReceiptRuleSet` | Grants permission to delete the specified receipt rule set and all of the receipt rules it contains | Write | not listed | `ses:ApiVersion` |
| `ses:DeleteTemplate` | Grants permission to delete an email template | Write | not listed | `ses:ApiVersion` |
| `ses:DeleteVerifiedEmailAddress` | Grants permission to delete the specified email address from the list of verified addresses | Write | not listed | `ses:ApiVersion` |
| `ses:DescribeActiveReceiptRuleSet` | Grants permission to return the metadata and receipt rules for the receipt rule set that is currently active | Read | not listed | `ses:ApiVersion` |
| `ses:DescribeConfigurationSet` | Grants permission to return the details of the specified configuration set | Read | not listed | `ses:ApiVersion` |
| `ses:DescribeReceiptRule` | Grants permission to return the details of the specified receipt rule | Read | not listed | `ses:ApiVersion` |
| `ses:DescribeReceiptRuleSet` | Grants permission to return the details of the specified receipt rule set | Read | not listed | `ses:ApiVersion` |
| `ses:GetAccountSendingEnabled` | Grants permission to return the email sending status of your account | Read | not listed | `ses:ApiVersion` |
| `ses:GetCustomVerificationEmailTemplate` | Grants permission to return the custom email verification template for the template name you specify | Read | custom-verification-email-template, custom-verification-email-template\* | `ses:ApiVersion`, `aws:ResourceTag/${TagKey}` |
| `ses:GetIdentityDkimAttributes` | Grants permission to return the current status of Easy DKIM signing for an entity | Read | not listed | `ses:ApiVersion` |
| `ses:GetIdentityMailFromDomainAttributes` | Grants permission to return the custom MAIL FROM attributes for a list of identities (email addresses and/or domains) | Read | not listed | `ses:ApiVersion` |
| `ses:GetIdentityNotificationAttributes` | Grants permission to return a structure describing identity notification attributes for a list of verified identities (email addresses and/or domains), | Read | not listed | `ses:ApiVersion` |
| `ses:GetIdentityPolicies` | Grants permission to return the requested sending authorization policies for the given identity (an email address or a domain) | Read | not listed | `ses:ApiVersion` |
| `ses:GetIdentityVerificationAttributes` | Grants permission to return the verification status and (for domain identities) the verification token for a list of identities | Read | not listed | `ses:ApiVersion` |
| `ses:GetSendQuota` | Grants permission to return the user's current sending limits | Read | not listed | `ses:ApiVersion` |
| `ses:GetSendStatistics` | Grants permission to returns the user's sending statistics | Read | not listed | `ses:ApiVersion` |
| `ses:GetTemplate` | Grants permission to return the template object, which includes the subject line, HTML par, and text part for the template you specify | Read | not listed | `ses:ApiVersion` |
| `ses:ListCustomVerificationEmailTemplates` | Grants permission to list all of the existing custom verification email templates for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListIdentities` | Grants permission to list the email identities for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListIdentityPolicies` | Grants permission to list all of the email templates for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListReceiptFilters` | Grants permission to list the IP address filters associated with your account | Read | not listed | `ses:ApiVersion` |
| `ses:ListReceiptRuleSets` | Grants permission to list the receipt rule sets that exist under your account | Read | not listed | `ses:ApiVersion` |
| `ses:ListTemplates` | Grants permission to list the email templates present in your account | List | not listed | `ses:ApiVersion` |
| `ses:ListVerifiedEmailAddresses` | Grants permission to list all of the email addresses that have been verified in your account | Read | not listed | `ses:ApiVersion` |
| `ses:PutIdentityPolicy` | Grants permission to add or update a sending authorization policy for the specified identity (an email address or a domain) | Permissions management, Write | not listed | `ses:ApiVersion` |
| `ses:ReorderReceiptRuleSet` | Grants permission to reorder the receipt rules within a receipt rule set | Write | not listed | `ses:ApiVersion` |
| `ses:SendBounce` | Grants permission to generate and send a bounce message to the sender of an email you received through Amazon SES | Write | identity\* | `ses:ApiVersion`, `ses:FromAddress` |
| `ses:SendBulkTemplatedEmail` | Grants permission to compose an email message to multiple destinations | Write | configuration-set, identity\*, template\* | `ses:ApiVersion`, `ses:FeedbackAddress`, `ses:FromAddress`, `ses:FromDisplayName`, `ses:Recipients` |
| `ses:SendCustomVerificationEmail` | Grants permission to add an email address to the list of identities and attempts to verify it for your account<br>Grants permission to add an email address to the list of identities and attempts to verify it | Write | custom-verification-email-template, identity\*, custom-verification-email-template\*, identity | `ses:ApiVersion`, `ses:FeedbackAddress`, `ses:FromAddress`, `ses:FromDisplayName`, `ses:Recipients`, `aws:ResourceTag/${TagKey}` |
| `ses:SendRawEmail` | Grants permission to send an email message, with header and content specified by the client | Write | configuration-set, identity\* | `ses:ApiVersion`, `ses:FeedbackAddress`, `ses:FromAddress`, `ses:FromDisplayName`, `ses:Recipients` |
| `ses:SendTemplatedEmail` | Grants permission to compose an email message using an email template | Write | configuration-set, identity\*, template\* | `ses:ApiVersion`, `ses:FeedbackAddress`, `ses:FromAddress`, `ses:FromDisplayName`, `ses:Recipients` |
| `ses:SetActiveReceiptRuleSet` | Grants permission to set the specified receipt rule set as the active receipt rule set | Write | not listed | `ses:ApiVersion` |
| `ses:SetIdentityDkimEnabled` | Grants permission to enable or disable Easy DKIM signing of email sent from an identity | Write | not listed | `ses:ApiVersion` |
| `ses:SetIdentityFeedbackForwardingEnabled` | Grants permission to enable or disable whether Amazon SES forwards bounce and complaint notifications for an identity (an email address or a domain) | Write | not listed | `ses:ApiVersion` |
| `ses:SetIdentityHeadersInNotificationsEnabled` | Grants permission to set whether Amazon SES includes the original email headers in the Amazon Simple Notification Service (Amazon SNS) notifications of a specified type for a given identity (an email address or a domain) | Write | not listed | `ses:ApiVersion` |
| `ses:SetIdentityMailFromDomain` | Grants permission to enable or disable the custom MAIL FROM domain setup for a verified identity | Write | not listed | `ses:ApiVersion` |
| `ses:SetIdentityNotificationTopic` | Grants permission to set an Amazon Simple Notification Service (Amazon SNS) topic to use when delivering notifications for a verified identity | Write | not listed | `ses:ApiVersion` |
| `ses:SetReceiptRulePosition` | Grants permission to set the position of the specified receipt rule in the receipt rule set | Write | not listed | `ses:ApiVersion` |
| `ses:TestRenderTemplate` | Grants permission to create a preview of the MIME content of an email when provided with a template and a set of replacement data | Write | not listed | `ses:ApiVersion` |
| `ses:UpdateAccountSendingEnabled` | Grants permission to enable or disable email sending for your account | Write | not listed | `ses:ApiVersion` |
| `ses:UpdateConfigurationSetReputationMetricsEnabled` | Grants permission to enable or disable the publishing of reputation metrics for emails sent using a specific configuration set | Write | not listed | `ses:ApiVersion` |
| `ses:UpdateConfigurationSetSendingEnabled` | Grants permission to enable or disable email sending for messages sent using a specific configuration set | Write | not listed | `ses:ApiVersion` |
| `ses:UpdateConfigurationSetTrackingOptions` | Grants permission to modify an association between a configuration set and a custom domain for open and click event tracking | Write | not listed | `ses:ApiVersion` |
| `ses:UpdateCustomVerificationEmailTemplate` | Grants permission to update an existing custom verification email template | Write | custom-verification-email-template, custom-verification-email-template\* | `ses:ApiVersion`, `aws:ResourceTag/${TagKey}` |
| `ses:UpdateReceiptRule` | Grants permission to update a receipt rule | Write | not listed | `ses:ApiVersion` |
| `ses:UpdateTemplate` | Grants permission to update an email template | Write | not listed | `ses:ApiVersion` |
| `ses:VerifyDomainDkim` | Grants permission to return a set of DKIM tokens for a domain | Write | not listed | `ses:ApiVersion` |
| `ses:VerifyDomainIdentity` | Grants permission to verify a domain | Write | not listed | `ses:ApiVersion` |
| `ses:VerifyEmailAddress` | Grants permission to verify an email address | Write | not listed | `ses:ApiVersion` |
| `ses:VerifyEmailIdentity` | Grants permission to verify an email identity | Write | not listed | `ses:ApiVersion` |
| `ses:CreateAddonInstance` | Grants permission to create an addon instance | Write | addon-instance\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:AddonSubscriptionArn` |
| `ses:CreateAddonSubscription` | Grants permission to create an addon subscription | Write | addon-subscription\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ses:CreateAddressList` | Grants permission to create an address list | Write | mailmanager-address-list\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ses:CreateAddressListImportJob` | Grants permission to create an import job on an address list | Write | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:CreateArchive` | Grants permission to create an archive | Write | mailmanager-archive\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ses:CreateIngressPoint` | Grants permission to create an ingress point | Write | mailmanager-ingress-point\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:MailManagerIngressPointType`, `ses:MailManagerRuleSetArn`, `ses:MailManagerTrafficPolicyArn` |
| `ses:CreateRelay` | Grants permission to create a SMTP relay | Write | mailmanager-smtp-relay\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ses:CreateRuleSet` | Grants permission to create a rule set | Write | mailmanager-rule-set\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ses:CreateTrafficPolicy` | Grants permission to create a traffic policy | Write | mailmanager-traffic-policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ses:DeleteAddonInstance` | Grants permission to delete an addon instance | Write | addon-instance\* | `aws:ResourceTag/${TagKey}` |
| `ses:DeleteAddonSubscription` | Grants permission to delete an addon subscription | Write | addon-subscription\* | `aws:ResourceTag/${TagKey}` |
| `ses:DeleteAddressList` | Grants permission to delete an address list | Write | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:DeleteArchive` | Grants permission to delete an archive | Write | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:DeleteIngressPoint` | Grants permission to delete an ingress point | Write | mailmanager-ingress-point\* | `aws:ResourceTag/${TagKey}`, `ses:MailManagerIngressPointType` |
| `ses:DeleteRelay` | Grants permission to delete a SMTP relay | Write | mailmanager-smtp-relay\* | `aws:ResourceTag/${TagKey}` |
| `ses:DeleteRuleSet` | Grants permission to delete a rule set | Write | mailmanager-rule-set\* | `aws:ResourceTag/${TagKey}` |
| `ses:DeleteTrafficPolicy` | Grants permission to delete a traffic point | Write | mailmanager-traffic-policy\* | `aws:ResourceTag/${TagKey}` |
| `ses:DeregisterMemberFromAddressList` | Grants permission to remove a member from an address list | Write | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetAddonInstance` | Grants permission to get information about an addon instance | Read | addon-instance\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetAddonSubscription` | Grants permission to get information about an addon subscription | Read | addon-subscription\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetAddressList` | Grants permission to get information about an address list | Read | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetAddressListImportJob` | Grants permission to get information about an import job on an address list | Read | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetArchive` | Grants permission to get information about an archive | Read | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetArchiveExport` | Grants permission to get information about an archive export | Read | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetArchiveMessage` | Grants permission to retrieve archived message | Read | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetArchiveMessageContent` | Grants permission to retrieve archived message content | Read | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetArchiveSearch` | Grants permission to get information about a search | Read | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetArchiveSearchResults` | Grants permission to get information about search results | Read | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetIngressPoint` | Grants permission to get information about an ingress point | Read | mailmanager-ingress-point\* | `aws:ResourceTag/${TagKey}`, `ses:MailManagerIngressPointType` |
| `ses:GetMemberOfAddressList` | Grants permission to get information about a member in an address list | Read | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetRelay` | Grants permission to get information about a SMTP relay | Read | mailmanager-smtp-relay\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetRuleSet` | Grants permission to get information about a rule set | Read | mailmanager-rule-set\* | `aws:ResourceTag/${TagKey}` |
| `ses:GetTrafficPolicy` | Grants permission to get information about a traffic policy | Read | mailmanager-traffic-policy\* | `aws:ResourceTag/${TagKey}` |
| `ses:ListAddonInstances` | Grants permission to list all of the addon instances associated with your account | List | not listed | not listed |
| `ses:ListAddonSubscriptions` | Grants permission to list all of the addon subscriptions associated with your account | List | not listed | not listed |
| `ses:ListAddressListImportJobs` | Grants permission to list all of the import jobs associated with an address list | List | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:ListAddressLists` | Grants permission to list all of the address lists associated with your account | List | not listed | not listed |
| `ses:ListArchiveExports` | Grants permission to list all of the archive exports associated with your account | List | not listed | not listed |
| `ses:ListArchiveSearches` | Grants permission to list all of the archive searches associated with your account | List | not listed | not listed |
| `ses:ListArchives` | Grants permission to list all of the archives associated with your account | List | not listed | not listed |
| `ses:ListIngressPoints` | Grants permission to list all of the ingress points associated with your account | List | not listed | not listed |
| `ses:ListMembersOfAddressList` | Grants permission to list all of the members associated with an address list | List | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:ListRelays` | Grants permission to list all of the SMTP relays associated with your account | List | not listed | not listed |
| `ses:ListRuleSets` | Grants permission to list all of the rule sets associated with your account | List | not listed | not listed |
| `ses:ListTrafficPolicies` | Grants permission to list all of the traffic policies associated with your account | List | not listed | not listed |
| `ses:RegisterMemberToAddressList` | Grants permission to add a member to an address list | Write | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:StartAddressListImportJob` | Grants permission to start an import job on an address list | Write | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:StartArchiveExport` | Grants permission to start an archive export | Write | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:StartArchiveSearch` | Grants permission to start an archive search | Write | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:StopAddressListImportJob` | Grants permission to stop an ongoing import job on an address list | Write | mailmanager-address-list\* | `aws:ResourceTag/${TagKey}` |
| `ses:StopArchiveExport` | Grants permission to stop archive export | Write | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:StopArchiveSearch` | Grants permission to stop archive search | Write | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:UpdateArchive` | Grants permission to update an archive | Write | mailmanager-archive\* | `aws:ResourceTag/${TagKey}` |
| `ses:UpdateIngressPoint` | Grants permission to update an ingress point | Write | mailmanager-ingress-point\* | `aws:ResourceTag/${TagKey}`, `ses:MailManagerIngressPointType`, `ses:MailManagerRuleSetArn`, `ses:MailManagerTrafficPolicyArn` |
| `ses:UpdateRelay` | Grants permission to update a SMTP relay | Write | mailmanager-smtp-relay\* | `aws:ResourceTag/${TagKey}` |
| `ses:UpdateRuleSet` | Grants permission to update a rule set | Write | mailmanager-rule-set\* | `aws:ResourceTag/${TagKey}` |
| `ses:UpdateTrafficPolicy` | Grants permission to update a traffic policy | Write | mailmanager-traffic-policy\* | `aws:ResourceTag/${TagKey}` |
| `ses:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for Mail Manager resources | Permissions management, Write | mailmanager-ingress-point, mailmanager-rule-set | `aws:ResourceTag/${TagKey}`, `ses:MailManagerIngressPointType` |
| `ses:AssociateEmailIdentityCertificate` | Grants permission to associate a certificate with an email identity | Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion`, `ses:FromAddress` |
| `ses:BatchGetMetricData` | Grants permission to get metric data on your activity | Read | configuration-set, identity | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:CancelExportJob` | Grants permission to cancel an export job | Write | export-job\* | `ses:ApiVersion`, `ses:ExportSourceType` |
| `ses:CreateContact` | Grants permission to create a contact | Write | contact-list\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:CreateContactList` | Grants permission to create a contact list | Write | contact-list\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion` |
| `ses:CreateEmailIdentityPolicy` | Grants permission to create the specified sending authorization policy for the given identity | Permissions management, Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:CreateEmailTemplate` | Grants permission to create an email template | Write | template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion` |
| `ses:CreateExportJob` | Grants permission to create an export job | Write | not listed | `ses:ApiVersion`, `ses:ExportSourceType` |
| `ses:CreateImportJob` | Grants permission to creates an import job for a data destination | Write | not listed | `ses:ApiVersion` |
| `ses:CreateMultiRegionEndpoint` | Grants permission to create a new multi-region endpoint | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion` |
| `ses:CreateTenant` | Grants permission to create a new tenant | Write | tenant\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion` |
| `ses:CreateTenantResourceAssociation` | Grants permission to associate a SES resource to a tenant | Write | configuration-set\*, identity\*, template\*, tenant\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ses:ApiVersion` |
| `ses:DeleteContact` | Grants permission to delete a contact from a contact list | Write | contact-list\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DeleteContactList` | Grants permission to delete a contact list with all of its contacts | Write | contact-list\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DeleteEmailIdentityPolicy` | Grants permission to delete the specified sending authorization policy for the given identity (an email address or a domain) | Permissions management, Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DeleteEmailTemplate` | Grants permission to delete an email template | Write | template\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DeleteMultiRegionEndpoint` | Grants permission to delete a multi-region endpoint | Write | multi-region-endpoint\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DeleteSuppressedDestination` | Grants permission to remove an email address from the suppression list for your account or tenant | Write | tenant | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DeleteTenant` | Grants permission to delete a tenant | Write | tenant\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DeleteTenantResourceAssociation` | Grants permission to remove an associated SES resource from a tenant | Write | configuration-set\*, identity\*, template\*, tenant\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:DisassociateEmailIdentityCertificate` | Grants permission to disassociate a certificate from an email identity | Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion`, `ses:FromAddress` |
| `ses:GetContact` | Grants permission to return a contact from a contact list | Read | contact-list\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetContactList` | Grants permission to return contact list metadata | Read | contact-list\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetDedicatedIpPool` | Grants permission to get information about a dedicated IP pool | Read | dedicated-ip-pool\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetEmailAddressInsights` | Grants permission to get insights about email address | Read | not listed | `ses:ApiVersion` |
| `ses:GetEmailIdentityPolicies` | Grants permission to return the requested sending authorization policies for the given identity (an email address or a domain) | Read | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetEmailTemplate` | Grants permission to return the template object, which includes the subject line, HTML part, and text part for the template you specify | Read | template\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetExportJob` | Grants permission to get information about an export job | Read | export-job\* | `ses:ApiVersion`, `ses:ExportSourceType` |
| `ses:GetImportJob` | Grants permission to provide information about an import job | Read | import-job\* | `ses:ApiVersion` |
| `ses:GetMessageInsights` | Grants permission to provide insights about a message | Read | not listed | `ses:ApiVersion` |
| `ses:GetMultiRegionEndpoint` | Grants permission to get information about a multi-region endpoint | Read | multi-region-endpoint\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetReputationEntity` | Grants permission to retrieve information about a reputation entity's status | Read | tenant\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetSuppressedDestination` | Grants permission to retrieve information about a specific email address that's on the suppression list for your account or tenant | Read | tenant | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:GetTenant` | Grants permission to get information about a tenant | Read | tenant\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ListContactLists` | Grants permission to list all of the contact lists available for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListContacts` | Grants permission to list the contacts present in a specific contact list | List | contact-list\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ListEmailIdentityCertificates` | Grants permission to list the certificates associated with an email identity | List | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ListEmailTemplates` | Grants permission to list all of the email templates for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListExportJobs` | Grants permission to list all the exports jobs for your account | List | not listed | `ses:ApiVersion`, `ses:ExportSourceType` |
| `ses:ListImportJobs` | Grants permission to list all of the import jobs for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListMultiRegionEndpoints` | Grants permission to list all of the multi-region endpoints for your account | List | not listed | `ses:ApiVersion` |
| `ses:ListRecommendations` | Grants permission to list recommendations for your account | Read | identity | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ListReputationEntities` | Grants permission to retrieve a list of reputation entities | List | tenant\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ListResourceTenants` | Grants permission to list all the tenants associated to a SES resource | List | configuration-set\*, identity\*, template\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ListSuppressedDestinations` | Grants permission to list email addresses that are on the suppression list for your account or tenant | Read | tenant | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ListTenantResources` | Grants permission to list all the resources associated to a tenant | List | tenant\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ListTenants` | Grants permission to list all the tenants for your account | List | not listed | `ses:ApiVersion` |
| `ses:PutAccountDeliveryAttributes` | Grants permission to change the delivery attributes for your account | Write | not listed | `ses:ApiVersion` |
| `ses:PutAccountDetails` | Grants permission to update your account details | Write | not listed | `ses:ApiVersion` |
| `ses:PutAccountPricingAttributes` | Grants permission to set the pricing plan for your account | Write | not listed | `ses:ApiVersion` |
| `ses:PutAccountSuppressionAttributes` | Grants permission to change the settings for the account-level suppression list | Write | not listed | `ses:ApiVersion` |
| `ses:PutAccountVdmAttributes` | Grants permission to change the settings for VDM for your account | Write | not listed | `ses:ApiVersion` |
| `ses:PutConfigurationSetArchivingOptions` | Grants permission to associate a configuration set with a Mail Manager archive | Write | configuration-set\*, mailmanager-archive | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutConfigurationSetSuppressionOptions` | Grants permission to specify the account suppression list preferences for a particular configuration set | Write | configuration-set\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutConfigurationSetVdmOptions` | Grants permission to override account-level VDM settings for a particular configuration set | Write | configuration-set\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutDedicatedIpPoolScalingAttributes` | Grants permission to transition a dedicated IP pool from Standard to Managed | Write | dedicated-ip-pool\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutEmailIdentityConfigurationSetAttributes` | Grants permission to associate a configuration set with an email identity | Write | configuration-set, identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutEmailIdentityDkimSigningAttributes` | Grants permission to configure or change the DKIM authentication settings for an email domain identity | Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutSuppressedDestination` | Grants permission to add an email address to the suppression list for your account or tenant | Write | tenant | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:PutTenantSuppressionAttributes` | Grants permission to change the settings for the tenant-level suppression list | Write | tenant\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:SendBulkEmail` | Grants permission to compose an email message to multiple destinations | Write | configuration-set, identity\*, template\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion`, `ses:MultiRegionEndpointId`, `ses:TenantName` |
| `ses:TestRenderEmailTemplate` | Grants permission to create a preview of the MIME content of an email when provided with a template and a set of replacement data | Write | template\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:UpdateConfigurationSet` | Grants permission to update a configuration set | Write | configuration-set\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion`, `ses:ConfigurationSetOptions` |
| `ses:UpdateContact` | Grants permission to update a contact's preferences for a list | Write | contact-list\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:UpdateContactList` | Grants permission to update contact list metadata | Write | contact-list\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:UpdateEmailIdentityPolicy` | Grants permission to update the specified sending authorization policy for the given identity (an email address or a domain) | Permissions management, Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:UpdateEmailTemplate` | Grants permission to update an email template | Write | template\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:UpdateReputationEntityCustomerManagedStatus` | Grants permission to update the customer-managed sending status | Write | tenant\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:UpdateReputationEntityPolicy` | Grants permission to assign a reputation policy | Write | reputation-policy\*, tenant\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ApplyTrackingConfigurationOverrides` | Grants permission to apply tracking configuration overrides when sending email | Permissions management, Write | not listed | `ses:ClickTrackingEnabled`, `ses:OpenTrackingEnabled` |
| `ses:ReplicateEmailIdentityDkimSigningKey` | Grants permission to replicate email identity DKIM signing key | Permissions management, Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ReplicaRegion` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `configuration-set` | `arn:${Partition}:ses:${Region}:${Account}:configuration-set/${ConfigurationSetName}` | `aws:ResourceTag/${TagKey}` |
| `dedicated-ip-pool` | `arn:${Partition}:ses:${Region}:${Account}:dedicated-ip-pool/${DedicatedIPPool}` | `aws:ResourceTag/${TagKey}` |
| `deliverability-test-report` | `arn:${Partition}:ses:${Region}:${Account}:deliverability-test-report/${ReportId}` | `aws:ResourceTag/${TagKey}` |
| `identity` | `arn:${Partition}:ses:${Region}:${Account}:identity/${IdentityName}` | `aws:ResourceTag/${TagKey}` |
| `custom-verification-email-template` | `arn:${Partition}:ses:${Region}:${Account}:custom-verification-email-template/${TemplateName}` | not listed |
| `template` | `arn:${Partition}:ses:${Region}:${Account}:template/${TemplateName}` | not listed |
| `addon-instance` | `arn:${Partition}:ses:${Region}:${Account}:addon-instance/${AddonInstanceId}` | `aws:ResourceTag/${TagKey}` |
| `addon-subscription` | `arn:${Partition}:ses:${Region}:${Account}:addon-subscription/${AddonSubscriptionId}` | `aws:ResourceTag/${TagKey}` |
| `mailmanager-address-list` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-address-list/${AddressListId}` | `aws:ResourceTag/${TagKey}` |
| `mailmanager-archive` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-archive/${ArchiveId}` | `aws:ResourceTag/${TagKey}` |
| `mailmanager-ingress-point` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-ingress-point/${IngressPointId}` | `aws:ResourceTag/${TagKey}`, `ses:MailManagerIngressPointType` |
| `mailmanager-rule-set` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-rule-set/${RuleSetId}` | `aws:ResourceTag/${TagKey}` |
| `mailmanager-smtp-relay` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-smtp-relay/${RelayId}` | `aws:ResourceTag/${TagKey}` |
| `mailmanager-traffic-policy` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-traffic-policy/${TrafficPolicyId}` | `aws:ResourceTag/${TagKey}` |
| `contact-list` | `arn:${Partition}:ses:${Region}:${Account}:contact-list/${ContactListName}` | `aws:ResourceTag/${TagKey}` |
| `export-job` | `arn:${Partition}:ses:${Region}:${Account}:export-job/${ExportJobId}` | not listed |
| `import-job` | `arn:${Partition}:ses:${Region}:${Account}:import-job/${ImportJobId}` | not listed |
| `multi-region-endpoint` | `arn:${Partition}:ses:${Region}:${Account}:multi-region-endpoint/${EndpointName}` | not listed |
| `reputation-policy` | `arn:${Partition}:ses:${Region}:aws:reputation-policy/${ReputationPolicyName}` | not listed |
| `tenant` | `arn:${Partition}:ses:${Region}:${Account}:tenant/${TenantName}/${TenantId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of tag keys in the request | ArrayOfString |
| `ses:ApiVersion` | Filters actions based on the SES API version | String |
| `ses:FeedbackAddress` | Filters actions based on the "Return-Path" address, which specifies where bounces and complaints are sent by email feedback forwarding | String |
| `ses:FromAddress` | Filters actions based on the "From" address of a message | String |
| `ses:FromDisplayName` | Filters actions based on the "From" address that is used as the display name of a message | String |
| `ses:Recipients` | Filters actions based on the recipient addresses of a message, which include the "To", "CC", and "BCC" addresses | ArrayOfString |
| `ses:AddonSubscriptionArn` | Filters access by SES Addon Subscription ARN | ARN |
| `ses:MailManagerIngressPointType` | Filters access by SES Mail Manager ingress point type, for example OPEN or AUTH | String |
| `ses:MailManagerRuleSetArn` | Filters access by SES Mail Manager rule set ARN | ARN |
| `ses:MailManagerTrafficPolicyArn` | Filters access by SES Mail Manager traffic policy ARN | ARN |
| `ses:ClickTrackingEnabled` | Filters access by the click tracking override value specified in configuration overrides | String |
| `ses:ConfigurationSetOptions` | Filters access by the configuration set options included in the request | ArrayOfString |
| `ses:ExportSourceType` | Filters access by the export source type | String |
| `ses:MultiRegionEndpointId` | Filters access by the multi-region endpoint ID that is used to send email | String |
| `ses:OpenTrackingEnabled` | Filters access by the open tracking override value specified in configuration overrides | String |
| `ses:ReplicaRegion` | Filters access by the replica regions for Replicating domain DKIM signing key | ArrayOfString |
| `ses:TenantName` | Filters access by the tenant name that is used to send email | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateConfigurationSet` | not listed | `ses:CreateConfigurationSet`, `ses:TagResource` (differs by API; see Notes) |
| `CreateConfigurationSetEventDestination` | not listed | `ses:CreateConfigurationSetEventDestination`, `iam:PassRole` |
| `CreateDedicatedIpPool` | not listed | `ses:CreateDedicatedIpPool`, `ses:TagResource` |
| `CreateDeliverabilityTestReport` | not listed | `ses:CreateDeliverabilityTestReport`, `ses:TagResource` |
| `CreateEmailIdentity` | not listed | `ses:CreateEmailIdentity`, `ses:TagResource` |
| `DeleteConfigurationSet` | not listed | `ses:DeleteConfigurationSet` |
| `DeleteConfigurationSetEventDestination` | not listed | `ses:DeleteConfigurationSetEventDestination` |
| `DeleteDedicatedIpPool` | not listed | `ses:DeleteDedicatedIpPool` |
| `DeleteEmailIdentity` | not listed | `ses:DeleteEmailIdentity` |
| `GetAccount` | not listed | `ses:GetAccount` |
| `GetBlacklistReports` | not listed | `ses:GetBlacklistReports` |
| `GetConfigurationSet` | not listed | `ses:GetConfigurationSet` |
| `GetConfigurationSetEventDestinations` | not listed | `ses:GetConfigurationSetEventDestinations` |
| `GetDedicatedIp` | not listed | `ses:GetDedicatedIp` |
| `GetDedicatedIps` | not listed | `ses:GetDedicatedIps` |
| `GetDeliverabilityDashboardOptions` | not listed | `ses:GetDeliverabilityDashboardOptions` |
| `GetDeliverabilityTestReport` | not listed | `ses:GetDeliverabilityTestReport` |
| `GetDomainDeliverabilityCampaign` | not listed | `ses:GetDomainDeliverabilityCampaign` |
| `GetDomainStatisticsReport` | not listed | `ses:GetDomainStatisticsReport` |
| `GetEmailIdentity` | not listed | `ses:GetEmailIdentity` |
| `ListConfigurationSets` | not listed | `ses:ListConfigurationSets` |
| `ListDedicatedIpPools` | not listed | `ses:ListDedicatedIpPools` |
| `ListDeliverabilityTestReports` | not listed | `ses:ListDeliverabilityTestReports` |
| `ListDomainDeliverabilityCampaigns` | not listed | `ses:ListDomainDeliverabilityCampaigns` |
| `ListEmailIdentities` | not listed | `ses:ListEmailIdentities` |
| `ListTagsForResource` | not listed | `ses:ListTagsForResource` |
| `PutAccountDedicatedIpWarmupAttributes` | not listed | `ses:PutAccountDedicatedIpWarmupAttributes` |
| `PutAccountSendingAttributes` | not listed | `ses:PutAccountSendingAttributes` |
| `PutConfigurationSetDeliveryOptions` | not listed | `ses:PutConfigurationSetDeliveryOptions` |
| `PutConfigurationSetReputationOptions` | not listed | `ses:PutConfigurationSetReputationOptions` |
| `PutConfigurationSetSendingOptions` | not listed | `ses:PutConfigurationSetSendingOptions` |
| `PutConfigurationSetTrackingOptions` | not listed | `ses:PutConfigurationSetTrackingOptions` |
| `PutDedicatedIpInPool` | not listed | `ses:PutDedicatedIpInPool` |
| `PutDedicatedIpWarmupAttributes` | not listed | `ses:PutDedicatedIpWarmupAttributes` |
| `PutDeliverabilityDashboardOption` | not listed | `ses:PutDeliverabilityDashboardOption` |
| `PutEmailIdentityDkimAttributes` | not listed | `ses:PutEmailIdentityDkimAttributes` |
| `PutEmailIdentityFeedbackAttributes` | not listed | `ses:PutEmailIdentityFeedbackAttributes` |
| `PutEmailIdentityMailFromAttributes` | not listed | `ses:PutEmailIdentityMailFromAttributes` |
| `SendEmail` | not listed | `ses:SendEmail`, `ses:SendRawEmail`, `ses:SendTemplatedEmail` (differs by API; see Notes) |
| `TagResource` | not listed | `ses:TagResource` |
| `UntagResource` | not listed | `ses:UntagResource` |
| `UpdateConfigurationSetEventDestination` | not listed | `ses:UpdateConfigurationSetEventDestination`, `iam:PassRole` |
| `CloneReceiptRuleSet` | not listed | `ses:CloneReceiptRuleSet` |
| `CreateConfigurationSet` | not listed | `ses:CreateConfigurationSet`, `ses:TagResource` (differs by API; see Notes) |
| `CreateConfigurationSetEventDestination` | not listed | `ses:CreateConfigurationSetEventDestination`, `iam:PassRole` |
| `CreateConfigurationSetTrackingOptions` | not listed | `ses:CreateConfigurationSetTrackingOptions` |
| `CreateCustomVerificationEmailTemplate` | not listed | `ses:CreateCustomVerificationEmailTemplate`, `ses:TagResource` (differs by API; see Notes) |
| `CreateReceiptFilter` | not listed | `ses:CreateReceiptFilter` |
| `CreateReceiptRule` | not listed | `ses:CreateReceiptRule`, `iam:PassRole` |
| `CreateReceiptRuleSet` | not listed | `ses:CreateReceiptRuleSet` |
| `CreateTemplate` | not listed | `ses:CreateTemplate` |
| `DeleteConfigurationSet` | not listed | `ses:DeleteConfigurationSet` |
| `DeleteConfigurationSetEventDestination` | not listed | `ses:DeleteConfigurationSetEventDestination` |
| `DeleteConfigurationSetTrackingOptions` | not listed | `ses:DeleteConfigurationSetTrackingOptions` |
| `DeleteCustomVerificationEmailTemplate` | not listed | `ses:DeleteCustomVerificationEmailTemplate` |
| `DeleteIdentity` | not listed | `ses:DeleteIdentity` |
| `DeleteIdentityPolicy` | not listed | `ses:DeleteIdentityPolicy` |
| `DeleteReceiptFilter` | not listed | `ses:DeleteReceiptFilter` |
| `DeleteReceiptRule` | not listed | `ses:DeleteReceiptRule` |
| `DeleteReceiptRuleSet` | not listed | `ses:DeleteReceiptRuleSet` |
| `DeleteTemplate` | not listed | `ses:DeleteTemplate` |
| `DeleteVerifiedEmailAddress` | not listed | `ses:DeleteVerifiedEmailAddress` |
| `DescribeActiveReceiptRuleSet` | not listed | `ses:DescribeActiveReceiptRuleSet` |
| `DescribeConfigurationSet` | not listed | `ses:DescribeConfigurationSet` |
| `DescribeReceiptRule` | not listed | `ses:DescribeReceiptRule` |
| `DescribeReceiptRuleSet` | not listed | `ses:DescribeReceiptRuleSet` |
| `GetAccountSendingEnabled` | not listed | `ses:GetAccountSendingEnabled` |
| `GetCustomVerificationEmailTemplate` | not listed | `ses:GetCustomVerificationEmailTemplate` |
| `GetIdentityDkimAttributes` | not listed | `ses:GetIdentityDkimAttributes` |
| `GetIdentityMailFromDomainAttributes` | not listed | `ses:GetIdentityMailFromDomainAttributes` |
| `GetIdentityNotificationAttributes` | not listed | `ses:GetIdentityNotificationAttributes` |
| `GetIdentityPolicies` | not listed | `ses:GetIdentityPolicies` |
| `GetIdentityVerificationAttributes` | not listed | `ses:GetIdentityVerificationAttributes` |
| `GetSendQuota` | not listed | `ses:GetSendQuota` |
| `GetSendStatistics` | not listed | `ses:GetSendStatistics` |
| `GetTemplate` | not listed | `ses:GetTemplate` |
| `ListConfigurationSets` | not listed | `ses:ListConfigurationSets` |
| `ListCustomVerificationEmailTemplates` | not listed | `ses:ListCustomVerificationEmailTemplates` |
| `ListIdentities` | not listed | `ses:ListIdentities` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/ses/latest/dg/control-user-access.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/ses/latest/dg/control-user-access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- The documentation lists this prefix in 4 sections; this page merges them (union of resource types and condition keys per action).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the rows marked "differs by API" are copied as written because the entry applies to several APIs whose actions differ; the actions table links some of the listed actions to an operation of another API. `CreateConfigurationSet` (SDK client not listed) applies to the APIs `pinpoint-email`, `ses`, `sesv2`; checked mapping: `ses`: `ses:CreateConfigurationSet`; `pinpoint-email`, `sesv2`: as written | `CreateCustomVerificationEmailTemplate` (SDK client not listed) applies to the APIs `ses`, `sesv2`; checked mapping: `ses`: `ses:CreateCustomVerificationEmailTemplate`; `sesv2`: as written | `SendEmail` (SDK client not listed) applies to the APIs `pinpoint-email`, `ses`, `sesv2`; checked mapping: `ses`: `ses:SendEmail`; `sesv2`: `ses:SendEmail`; `pinpoint-email`: as written. The API reference pages generated from the service models show the checked mapping for each API.
- Other parts of this prefix: [ses-2.md](ses-2.md).

## Related

- [README](README.md)
