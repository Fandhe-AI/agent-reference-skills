# AWS WAFV2 API (wafv2)

| Name | Description | Path |
|---|---|---|
| `AssociateWebACL` | Associates a web ACL with a resource, to protect the resource. | [operations-1.md](operations-1.md#associatewebacl) |
| `CheckCapacity` | Returns the web ACL capacity unit (WCU) requirements for a specified scope and set of rules. | [operations-1.md](operations-1.md#checkcapacity) |
| `CreateAPIKey` | Creates an API key that contains a set of token domains. | [operations-1.md](operations-1.md#createapikey) |
| `CreateIPSet` | Creates an IPSet, which you use to identify web requests that originate from specific IP addresses or ranges of IP ... | [operations-1.md](operations-1.md#createipset) |
| `CreateRegexPatternSet` | Creates a RegexPatternSet, which you reference in a RegexPatternSetReferenceStatement, to have WAF inspect a web ... | [operations-1.md](operations-1.md#createregexpatternset) |
| `CreateRuleGroup` | Creates a RuleGroup per the specifications provided. | [operations-1.md](operations-1.md#createrulegroup) |
| `CreateWebACL` | Creates a WebACL per the specifications provided. | [operations-1.md](operations-1.md#createwebacl) |
| `DeleteAPIKey` | Deletes the specified API key. | [operations-1.md](operations-1.md#deleteapikey) |
| `DeleteFirewallManagerRuleGroups` | Deletes all rule groups that are managed by Firewall Manager from the specified WebACL. | [operations-1.md](operations-1.md#deletefirewallmanagerrulegroups) |
| `DeleteIPSet` | Deletes the specified IPSet. | [operations-1.md](operations-1.md#deleteipset) |
| `DeleteLoggingConfiguration` | Deletes the LoggingConfiguration from the specified web ACL. | [operations-1.md](operations-1.md#deleteloggingconfiguration) |
| `DeletePermissionPolicy` | Permanently deletes an IAM policy from the specified rule group. | [operations-1.md](operations-1.md#deletepermissionpolicy) |
| `DeleteRegexPatternSet` | Deletes the specified RegexPatternSet. | [operations-1.md](operations-1.md#deleteregexpatternset) |
| `DeleteRuleGroup` | Deletes the specified RuleGroup. | [operations-1.md](operations-1.md#deleterulegroup) |
| `DeleteWebACL` | Deletes the specified WebACL. | [operations-1.md](operations-1.md#deletewebacl) |
| `DescribeAllManagedProducts` | Provides high-level information for the Amazon Web Services Managed Rules rule groups and Amazon Web Services ... | [operations-1.md](operations-1.md#describeallmanagedproducts) |
| `DescribeManagedProductsByVendor` | Provides high-level information for the managed rule groups owned by a specific vendor. | [operations-1.md](operations-1.md#describemanagedproductsbyvendor) |
| `DescribeManagedRuleGroup` | Provides high-level information for a managed rule group, including descriptions of the rules. | [operations-1.md](operations-1.md#describemanagedrulegroup) |
| `DisassociateWebACL` | Disassociates the specified resource from its web ACL association, if it has one. | [operations-1.md](operations-1.md#disassociatewebacl) |
| `GenerateMobileSdkReleaseUrl` | Generates a presigned download URL for the specified release of the mobile SDK. | [operations-1.md](operations-1.md#generatemobilesdkreleaseurl) |
| `GetDecryptedAPIKey` | Returns your API key in decrypted form. | [operations-1.md](operations-1.md#getdecryptedapikey) |
| `GetEvent` | Retrieves the details of the specified event for the specified web ACL, including the event actors that are associated ... | [operations-1.md](operations-1.md#getevent) |
| `GetEventActor` | Retrieves the details of the specified event actor. | [operations-1.md](operations-1.md#geteventactor) |
| `GetIPSet` | Retrieves the specified IPSet. | [operations-1.md](operations-1.md#getipset) |
| `GetLoggingConfiguration` | Returns the LoggingConfiguration for the specified web ACL. | [operations-1.md](operations-1.md#getloggingconfiguration) |
| `GetManagedRuleSet` | Retrieves the specified managed rule set. | [operations-1.md](operations-1.md#getmanagedruleset) |
| `GetMobileSdkRelease` | Retrieves information for the specified mobile SDK release, including release notes and tags. | [operations-1.md](operations-1.md#getmobilesdkrelease) |
| `GetPermissionPolicy` | Returns the IAM policy that is attached to the specified rule group. | [operations-1.md](operations-1.md#getpermissionpolicy) |
| `GetRateBasedStatementManagedKeys` | Retrieves the IP addresses that are currently blocked by a rate-based rule instance. | [operations-1.md](operations-1.md#getratebasedstatementmanagedkeys) |
| `GetRegexPatternSet` | Retrieves the specified RegexPatternSet. | [operations-1.md](operations-1.md#getregexpatternset) |
| `GetRevenueStatistics` | Retrieves ranked monetization statistics. | [operations-1.md](operations-1.md#getrevenuestatistics) |
| `GetRevenueStatisticsSummary` | Retrieves a summary of monetization revenue for the specified time window. | [operations-1.md](operations-1.md#getrevenuestatisticssummary) |
| `GetRevenueStatisticsTimeSeries` | Retrieves time series data for monetization revenue. | [operations-1.md](operations-1.md#getrevenuestatisticstimeseries) |
| `GetRuleGroup` | Retrieves the specified RuleGroup. | [operations-1.md](operations-1.md#getrulegroup) |
| `GetSampledRequests` | Gets detailed information about a specified number of requests--a sample--that WAF randomly selects from among the ... | [operations-1.md](operations-1.md#getsampledrequests) |
| `GetTopPathStatisticsByTraffic` | Retrieves aggregated statistics about the top URI paths accessed by bot traffic for a specified web ACL and time window. | [operations-1.md](operations-1.md#gettoppathstatisticsbytraffic) |
| `GetWebACL` | Retrieves the specified WebACL. | [operations-1.md](operations-1.md#getwebacl) |
| `GetWebACLForResource` | Retrieves the WebACL for the specified resource. | [operations-1.md](operations-1.md#getwebaclforresource) |
| `ListAPIKeys` | Retrieves a list of the API keys that you've defined for the specified scope. | [operations-1.md](operations-1.md#listapikeys) |
| `ListAvailableManagedRuleGroupVersions` | Returns a list of the available versions for the specified managed rule group. | [operations-1.md](operations-1.md#listavailablemanagedrulegroupversions) |
| `ListAvailableManagedRuleGroups` | Retrieves an array of managed rule groups that are available for you to use. | [operations-1.md](operations-1.md#listavailablemanagedrulegroups) |
| `ListEventActors` | Retrieves a paginated list of the event actors in your account that are associated with events in the specified time ... | [operations-1.md](operations-1.md#listeventactors) |
| `ListEvents` | Retrieves a paginated list of event summaries for your account. | [operations-1.md](operations-1.md#listevents) |
| `ListEventsByWebACL` | Retrieves a paginated list of event summaries for the specified web ACL. | [operations-1.md](operations-1.md#listeventsbywebacl) |
| `ListIPSets` | Retrieves an array of IPSetSummary objects for the IP sets that you manage. | [operations-1.md](operations-1.md#listipsets) |
| `ListLoggingConfigurations` | Retrieves an array of your LoggingConfiguration objects. | [operations-1.md](operations-1.md#listloggingconfigurations) |
| `ListManagedRuleSets` | Retrieves the managed rule sets that you own. | [operations-1.md](operations-1.md#listmanagedrulesets) |
| `ListMobileSdkReleases` | Retrieves a list of the available releases for the mobile SDK and the specified device platform. | [operations-1.md](operations-1.md#listmobilesdkreleases) |
| `ListRegexPatternSets` | Retrieves an array of RegexPatternSetSummary objects for the regex pattern sets that you manage. | [operations-1.md](operations-1.md#listregexpatternsets) |
| `ListResourcesForWebACL` | Retrieves an array of the Amazon Resource Names (ARNs) for the resources that are associated with the specified web ACL. | [operations-1.md](operations-1.md#listresourcesforwebacl) |
| `ListRuleGroups` | Retrieves an array of RuleGroupSummary objects for the rule groups that you manage. | [operations-1.md](operations-1.md#listrulegroups) |
| `ListSettlementRecords` | Retrieves individual settlement transaction records for monetization. | [operations-1.md](operations-1.md#listsettlementrecords) |
| `ListTagsForResource` | Retrieves the TagInfoForResource for the specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListWebACLs` | Retrieves an array of WebACLSummary objects for the web ACLs that you manage. | [operations-1.md](operations-1.md#listwebacls) |
| `PutLoggingConfiguration` | Enables the specified LoggingConfiguration, to start logging from a web ACL, according to the configuration provided. | [operations-1.md](operations-1.md#putloggingconfiguration) |
| `PutManagedRuleSetVersions` | Defines the versions of your managed rule set that you are offering to the customers. | [operations-1.md](operations-1.md#putmanagedrulesetversions) |
| `PutPermissionPolicy` | Use this to share a rule group with other accounts. | [operations-1.md](operations-1.md#putpermissionpolicy) |
| `TagResource` | Associates tags with the specified Amazon Web Services resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Disassociates tags from an Amazon Web Services resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateIPSet` | Updates the specified IPSet. | [operations-2.md](operations-2.md#updateipset) |
| `UpdateManagedRuleSetVersionExpiryDate` | Updates the expiration information for your managed rule set. | [operations-2.md](operations-2.md#updatemanagedrulesetversionexpirydate) |
| `UpdateRegexPatternSet` | Updates the specified RegexPatternSet. | [operations-2.md](operations-2.md#updateregexpatternset) |
| `UpdateRuleGroup` | Updates the specified RuleGroup. | [operations-2.md](operations-2.md#updaterulegroup) |
| `UpdateWebACL` | Updates the specified WebACL. | [operations-2.md](operations-2.md#updatewebacl) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `wafv2`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `wafv2`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `wafv2`. | [shapes-3.md](shapes-3.md) |
