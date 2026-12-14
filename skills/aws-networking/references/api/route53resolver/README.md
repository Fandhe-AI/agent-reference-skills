# Amazon Route 53 Resolver API (route53resolver)

| Name | Description | Path |
|---|---|---|
| `AssociateFirewallRuleGroup` | Associates a FirewallRuleGroup with a VPC, to provide DNS filtering for the VPC. | [operations-1.md](operations-1.md#associatefirewallrulegroup) |
| `AssociateResolverEndpointIpAddress` | Adds IP addresses to an inbound or an outbound Resolver endpoint. | [operations-1.md](operations-1.md#associateresolverendpointipaddress) |
| `AssociateResolverQueryLogConfig` | Associates an Amazon VPC with a specified query logging configuration. | [operations-1.md](operations-1.md#associateresolverquerylogconfig) |
| `AssociateResolverRule` | Associates a Resolver rule with a VPC. | [operations-1.md](operations-1.md#associateresolverrule) |
| `BatchCreateFirewallRule` | Creates multiple DNS Firewall rules in the specified rule group. | [operations-1.md](operations-1.md#batchcreatefirewallrule) |
| `BatchDeleteFirewallRule` | Deletes multiple DNS Firewall rules from the specified rule group. | [operations-1.md](operations-1.md#batchdeletefirewallrule) |
| `BatchUpdateFirewallRule` | Updates multiple DNS Firewall rules in the specified rule group. | [operations-1.md](operations-1.md#batchupdatefirewallrule) |
| `CreateFirewallDomainList` | Creates an empty firewall domain list for use in DNS Firewall rules. | [operations-1.md](operations-1.md#createfirewalldomainlist) |
| `CreateFirewallRule` | Creates a single DNS Firewall rule in the specified rule group. | [operations-1.md](operations-1.md#createfirewallrule) |
| `CreateFirewallRuleGroup` | Creates an empty DNS Firewall rule group for filtering DNS network traffic in a VPC. | [operations-1.md](operations-1.md#createfirewallrulegroup) |
| `CreateOutpostResolver` | Creates a Route 53 Resolver on an Outpost. | [operations-1.md](operations-1.md#createoutpostresolver) |
| `CreateResolverEndpoint` | Creates a Resolver endpoint. | [operations-1.md](operations-1.md#createresolverendpoint) |
| `CreateResolverQueryLogConfig` | Creates a Resolver query logging configuration, which defines where you want Resolver to save DNS query logs that ... | [operations-1.md](operations-1.md#createresolverquerylogconfig) |
| `CreateResolverRule` | For DNS queries that originate in your VPCs, specifies which Resolver endpoint the queries pass through, one domain ... | [operations-1.md](operations-1.md#createresolverrule) |
| `DeleteFirewallDomainList` | Deletes the specified domain list. | [operations-1.md](operations-1.md#deletefirewalldomainlist) |
| `DeleteFirewallRule` | Deletes the specified firewall rule. | [operations-1.md](operations-1.md#deletefirewallrule) |
| `DeleteFirewallRuleGroup` | Deletes the specified firewall rule group. | [operations-1.md](operations-1.md#deletefirewallrulegroup) |
| `DeleteOutpostResolver` | Deletes a Resolver on the Outpost. | [operations-1.md](operations-1.md#deleteoutpostresolver) |
| `DeleteResolverEndpoint` | Deletes a Resolver endpoint. | [operations-1.md](operations-1.md#deleteresolverendpoint) |
| `DeleteResolverQueryLogConfig` | Deletes a query logging configuration. | [operations-1.md](operations-1.md#deleteresolverquerylogconfig) |
| `DeleteResolverRule` | Deletes a Resolver rule. | [operations-1.md](operations-1.md#deleteresolverrule) |
| `DisassociateFirewallRuleGroup` | Disassociates a FirewallRuleGroup from a VPC, to remove DNS filtering from the VPC. | [operations-1.md](operations-1.md#disassociatefirewallrulegroup) |
| `DisassociateResolverEndpointIpAddress` | Removes IP addresses from an inbound or an outbound Resolver endpoint. | [operations-1.md](operations-1.md#disassociateresolverendpointipaddress) |
| `DisassociateResolverQueryLogConfig` | Disassociates a VPC from a query logging configuration. | [operations-1.md](operations-1.md#disassociateresolverquerylogconfig) |
| `DisassociateResolverRule` | Removes the association between a specified Resolver rule and a specified VPC. | [operations-1.md](operations-1.md#disassociateresolverrule) |
| `GetFirewallConfig` | Retrieves the configuration of the firewall behavior provided by DNS Firewall for a single VPC from Amazon Virtual ... | [operations-1.md](operations-1.md#getfirewallconfig) |
| `GetFirewallDomainList` | Retrieves the specified firewall domain list. | [operations-1.md](operations-1.md#getfirewalldomainlist) |
| `GetFirewallRuleGroup` | Retrieves the specified firewall rule group. | [operations-1.md](operations-1.md#getfirewallrulegroup) |
| `GetFirewallRuleGroupAssociation` | Retrieves a firewall rule group association, which enables DNS filtering for a VPC with one rule group. | [operations-1.md](operations-1.md#getfirewallrulegroupassociation) |
| `GetFirewallRuleGroupPolicy` | Returns the Identity and Access Management (Amazon Web Services IAM) policy for sharing the specified rule group. | [operations-1.md](operations-1.md#getfirewallrulegrouppolicy) |
| `GetOutpostResolver` | Gets information about a specified Resolver on the Outpost, such as its instance count and type, name, and the current ... | [operations-1.md](operations-1.md#getoutpostresolver) |
| `GetResolverConfig` | Retrieves the behavior configuration of Route 53 Resolver behavior for a single VPC from Amazon Virtual Private Cloud. | [operations-1.md](operations-1.md#getresolverconfig) |
| `GetResolverDnssecConfig` | Gets DNSSEC validation information for a specified resource. | [operations-1.md](operations-1.md#getresolverdnssecconfig) |
| `GetResolverEndpoint` | Gets information about a specified Resolver endpoint, such as whether it's an inbound or an outbound Resolver endpoint, ... | [operations-1.md](operations-1.md#getresolverendpoint) |
| `GetResolverQueryLogConfig` | Gets information about a specified Resolver query logging configuration, such as the number of VPCs that the ... | [operations-1.md](operations-1.md#getresolverquerylogconfig) |
| `GetResolverQueryLogConfigAssociation` | Gets information about a specified association between a Resolver query logging configuration and an Amazon VPC. | [operations-1.md](operations-1.md#getresolverquerylogconfigassociation) |
| `GetResolverQueryLogConfigPolicy` | Gets information about a query logging policy. | [operations-1.md](operations-1.md#getresolverquerylogconfigpolicy) |
| `GetResolverRule` | Gets information about a specified Resolver rule, such as the domain name that the rule forwards DNS queries for and ... | [operations-1.md](operations-1.md#getresolverrule) |
| `GetResolverRuleAssociation` | Gets information about an association between a specified Resolver rule and a VPC. | [operations-1.md](operations-1.md#getresolverruleassociation) |
| `GetResolverRulePolicy` | Gets information about the Resolver rule policy for a specified rule. | [operations-1.md](operations-1.md#getresolverrulepolicy) |
| `ImportFirewallDomains` | Imports domain names from a file into a domain list, for use in a DNS firewall rule group. | [operations-1.md](operations-1.md#importfirewalldomains) |
| `ListFirewallConfigs` | Retrieves the firewall configurations that you have defined. | [operations-1.md](operations-1.md#listfirewallconfigs) |
| `ListFirewallDomainLists` | Retrieves the firewall domain lists that you have defined. | [operations-1.md](operations-1.md#listfirewalldomainlists) |
| `ListFirewallDomains` | Retrieves the domains that you have defined for the specified firewall domain list. | [operations-1.md](operations-1.md#listfirewalldomains) |
| `ListFirewallRuleDomains` | Retrieves the domains of an AutoAllowlist firewall rule. | [operations-1.md](operations-1.md#listfirewallruledomains) |
| `ListFirewallRuleGroupAssociations` | Retrieves the firewall rule group associations that you have defined. | [operations-1.md](operations-1.md#listfirewallrulegroupassociations) |
| `ListFirewallRuleGroups` | Retrieves the minimal high-level information for the rule groups that you have defined. | [operations-1.md](operations-1.md#listfirewallrulegroups) |
| `ListFirewallRuleTypes` | Retrieves the rule-type variants that can be used in the `FirewallRuleType` field of CreateFirewallRule and ... | [operations-1.md](operations-1.md#listfirewallruletypes) |
| `ListFirewallRules` | Retrieves the firewall rules that you have defined for the specified firewall rule group. | [operations-1.md](operations-1.md#listfirewallrules) |
| `ListOutpostResolvers` | Lists all the Resolvers on Outposts that were created using the current Amazon Web Services account. | [operations-1.md](operations-1.md#listoutpostresolvers) |
| `ListResolverConfigs` | Retrieves the Resolver configurations that you have defined. | [operations-1.md](operations-1.md#listresolverconfigs) |
| `ListResolverDnssecConfigs` | Lists the configurations for DNSSEC validation that are associated with the current Amazon Web Services account. | [operations-1.md](operations-1.md#listresolverdnssecconfigs) |
| `ListResolverEndpointIpAddresses` | Gets the IP addresses for a specified Resolver endpoint. | [operations-1.md](operations-1.md#listresolverendpointipaddresses) |
| `ListResolverEndpoints` | Lists all the Resolver endpoints that were created using the current Amazon Web Services account. | [operations-1.md](operations-1.md#listresolverendpoints) |
| `ListResolverQueryLogConfigAssociations` | Lists information about associations between Amazon VPCs and query logging configurations. | [operations-1.md](operations-1.md#listresolverquerylogconfigassociations) |
| `ListResolverQueryLogConfigs` | Lists information about the specified query logging configurations. | [operations-1.md](operations-1.md#listresolverquerylogconfigs) |
| `ListResolverRuleAssociations` | Lists the associations that were created between Resolver rules and VPCs using the current Amazon Web Services account. | [operations-1.md](operations-1.md#listresolverruleassociations) |
| `ListResolverRules` | Lists the Resolver rules that were created using the current Amazon Web Services account. | [operations-1.md](operations-1.md#listresolverrules) |
| `ListTagsForResource` | Lists the tags that you associated with the specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutFirewallRuleGroupPolicy` | Attaches an Identity and Access Management (Amazon Web Services IAM) policy for sharing the rule group. | [operations-2.md](operations-2.md#putfirewallrulegrouppolicy) |
| `PutResolverQueryLogConfigPolicy` | Specifies an Amazon Web Services account that you want to share a query logging configuration with, the query logging ... | [operations-2.md](operations-2.md#putresolverquerylogconfigpolicy) |
| `PutResolverRulePolicy` | Specifies an Amazon Web Services rule that you want to share with another account, the account that you want to share ... | [operations-2.md](operations-2.md#putresolverrulepolicy) |
| `TagResource` | Adds one or more tags to a specified resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes one or more tags from a specified resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateFirewallConfig` | Updates the configuration of the firewall behavior provided by DNS Firewall for a single VPC from Amazon Virtual ... | [operations-2.md](operations-2.md#updatefirewallconfig) |
| `UpdateFirewallDomains` | Updates the firewall domain list from an array of domain specifications. | [operations-2.md](operations-2.md#updatefirewalldomains) |
| `UpdateFirewallRule` | Updates the specified firewall rule. | [operations-2.md](operations-2.md#updatefirewallrule) |
| `UpdateFirewallRuleGroupAssociation` | Changes the association of a FirewallRuleGroup with a VPC. | [operations-2.md](operations-2.md#updatefirewallrulegroupassociation) |
| `UpdateOutpostResolver` | You can use `UpdateOutpostResolver` to update the instance count, type, or name of a Resolver on an Outpost. | [operations-2.md](operations-2.md#updateoutpostresolver) |
| `UpdateResolverConfig` | Updates the behavior configuration of Route 53 Resolver behavior for a single VPC from Amazon Virtual Private Cloud. | [operations-2.md](operations-2.md#updateresolverconfig) |
| `UpdateResolverDnssecConfig` | Updates an existing DNSSEC validation configuration. | [operations-2.md](operations-2.md#updateresolverdnssecconfig) |
| `UpdateResolverEndpoint` | Updates the name, or endpoint type for an inbound or an outbound Resolver endpoint. | [operations-2.md](operations-2.md#updateresolverendpoint) |
| `UpdateResolverRule` | Updates settings for a specified Resolver rule. | [operations-2.md](operations-2.md#updateresolverrule) |
| Data types | Structures, unions, enums and errors referenced by the operations of `route53resolver`. | [shapes-1.md](shapes-1.md) |
