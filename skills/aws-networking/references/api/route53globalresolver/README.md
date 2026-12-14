# Amazon Route 53 Global Resolver API (route53globalresolver)

| Name | Description | Path |
|---|---|---|
| `AssociateHostedZone` | Associates a Route 53 private hosted zone with a Route 53 Global Resolver resource. | [operations-1.md](operations-1.md#associatehostedzone) |
| `BatchCreateFirewallRule` | Creates multiple DNS firewall rules in a single operation. | [operations-1.md](operations-1.md#batchcreatefirewallrule) |
| `BatchDeleteFirewallRule` | Deletes multiple DNS firewall rules in a single operation. | [operations-1.md](operations-1.md#batchdeletefirewallrule) |
| `BatchUpdateFirewallRule` | Updates multiple DNS firewall rules in a single operation. | [operations-1.md](operations-1.md#batchupdatefirewallrule) |
| `CreateAccessSource` | Creates an access source for a DNS view. | [operations-1.md](operations-1.md#createaccesssource) |
| `CreateAccessToken` | Creates an access token for a DNS view. | [operations-1.md](operations-1.md#createaccesstoken) |
| `CreateCoreNetworkEndpoint` | Creates a core network endpoint, which enables DNS resolution for Amazon Web Services Cloud WAN core network segments. | [operations-1.md](operations-1.md#createcorenetworkendpoint) |
| `CreateDNSView` | Creates a DNS view within a Route 53 Global Resolver. | [operations-1.md](operations-1.md#creatednsview) |
| `CreateFirewallDomainList` | Creates a firewall domain list. | [operations-1.md](operations-1.md#createfirewalldomainlist) |
| `CreateFirewallRule` | Creates a DNS firewall rule. | [operations-1.md](operations-1.md#createfirewallrule) |
| `CreateGlobalResolver` | Creates a new Route 53 Global Resolver instance. | [operations-1.md](operations-1.md#createglobalresolver) |
| `DeleteAccessSource` | Deletes an access source. | [operations-1.md](operations-1.md#deleteaccesssource) |
| `DeleteAccessToken` | Deletes an access token. | [operations-1.md](operations-1.md#deleteaccesstoken) |
| `DeleteCoreNetworkEndpoint` | Deletes a core network endpoint. | [operations-1.md](operations-1.md#deletecorenetworkendpoint) |
| `DeleteDNSView` | Deletes a DNS view. | [operations-1.md](operations-1.md#deletednsview) |
| `DeleteFirewallDomainList` | Deletes a firewall domain list. | [operations-1.md](operations-1.md#deletefirewalldomainlist) |
| `DeleteFirewallRule` | Deletes a DNS firewall rule. | [operations-1.md](operations-1.md#deletefirewallrule) |
| `DeleteGlobalResolver` | Deletes a Route 53 Global Resolver instance. | [operations-1.md](operations-1.md#deleteglobalresolver) |
| `DisableDNSView` | Disables a DNS view, preventing it from serving DNS queries. | [operations-1.md](operations-1.md#disablednsview) |
| `DisassociateHostedZone` | Disassociates a Route 53 private hosted zone from a Route 53 Global Resolver resource. | [operations-1.md](operations-1.md#disassociatehostedzone) |
| `EnableDNSView` | Enables a disabled DNS view, allowing it to serve DNS queries again. | [operations-1.md](operations-1.md#enablednsview) |
| `GetAccessSource` | Retrieves information about an access source. | [operations-1.md](operations-1.md#getaccesssource) |
| `GetAccessToken` | Retrieves information about an access token. | [operations-1.md](operations-1.md#getaccesstoken) |
| `GetCoreNetworkEndpoint` | Retrieves information about a core network endpoint. | [operations-1.md](operations-1.md#getcorenetworkendpoint) |
| `GetDNSView` | Retrieves information about a DNS view. | [operations-1.md](operations-1.md#getdnsview) |
| `GetFirewallDomainList` | Retrieves information about a firewall domain list. | [operations-1.md](operations-1.md#getfirewalldomainlist) |
| `GetFirewallRule` | Retrieves information about a DNS firewall rule. | [operations-1.md](operations-1.md#getfirewallrule) |
| `GetGlobalResolver` | Retrieves information about a Route 53 Global Resolver instance. | [operations-1.md](operations-1.md#getglobalresolver) |
| `GetHostedZoneAssociation` | Retrieves information about a hosted zone association. | [operations-1.md](operations-1.md#gethostedzoneassociation) |
| `GetManagedFirewallDomainList` | Retrieves information about an Amazon Web Services-managed firewall domain list. | [operations-1.md](operations-1.md#getmanagedfirewalldomainlist) |
| `ImportFirewallDomains` | Imports a list of domains from an Amazon S3 file into a firewall domain list. | [operations-1.md](operations-1.md#importfirewalldomains) |
| `ListAccessSources` | Lists all access sources with pagination support. | [operations-1.md](operations-1.md#listaccesssources) |
| `ListAccessTokens` | Lists all access tokens for a DNS view with pagination support. | [operations-1.md](operations-1.md#listaccesstokens) |
| `ListCoreNetworkEndpoints` | Lists the core network endpoints in your Amazon Web Services account, with pagination support. | [operations-1.md](operations-1.md#listcorenetworkendpoints) |
| `ListDNSViews` | Lists all DNS views for a Route 53 Global Resolver with pagination support. | [operations-1.md](operations-1.md#listdnsviews) |
| `ListFirewallDomainLists` | Lists all firewall domain lists for a Route 53 Global Resolver with pagination support. | [operations-1.md](operations-1.md#listfirewalldomainlists) |
| `ListFirewallDomains` | Lists all the domains in DNS Firewall domain list you have created. | [operations-1.md](operations-1.md#listfirewalldomains) |
| `ListFirewallRules` | Lists all DNS firewall rules for a DNS view with pagination support. | [operations-1.md](operations-1.md#listfirewallrules) |
| `ListGlobalResolvers` | Lists all Route 53 Global Resolver instances in your account with pagination support. | [operations-1.md](operations-1.md#listglobalresolvers) |
| `ListHostedZoneAssociations` | Lists hosted zone associations with pagination support. | [operations-1.md](operations-1.md#listhostedzoneassociations) |
| `ListManagedFirewallDomainLists` | Returns a paginated list of the Amazon Web Services Managed DNS Lists and the categories for DNS Firewall. | [operations-1.md](operations-1.md#listmanagedfirewalldomainlists) |
| `ListSharedDNSViews` | Lists the DNS views that have been shared with your Amazon Web Services account through Amazon Web Services Resource ... | [operations-1.md](operations-1.md#listshareddnsviews) |
| `ListTagsForResource` | Lists the tags associated with a Route 53 Global Resolver resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `TagResource` | Adds or updates tags for a Route 53 Global Resolver resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from a Route 53 Global Resolver resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAccessSource` | Updates the configuration of an access source. | [operations-1.md](operations-1.md#updateaccesssource) |
| `UpdateAccessToken` | Updates the configuration of an access token. | [operations-2.md](operations-2.md#updateaccesstoken) |
| `UpdateCoreNetworkEndpoint` | Updates the configuration of a core network endpoint. | [operations-2.md](operations-2.md#updatecorenetworkendpoint) |
| `UpdateDNSView` | Updates the configuration of a DNS view. | [operations-2.md](operations-2.md#updatednsview) |
| `UpdateFirewallDomains` | Updates a DNS Firewall domain list from an array of specified domains. | [operations-2.md](operations-2.md#updatefirewalldomains) |
| `UpdateFirewallRule` | Updates the configuration of a DNS firewall rule. | [operations-2.md](operations-2.md#updatefirewallrule) |
| `UpdateGlobalResolver` | Updates the configuration of a Route 53 Global Resolver instance. | [operations-2.md](operations-2.md#updateglobalresolver) |
| `UpdateHostedZoneAssociation` | Updates the configuration of a hosted zone association. | [operations-2.md](operations-2.md#updatehostedzoneassociation) |
| Data types | Structures, unions, enums and errors referenced by the operations of `route53globalresolver`. | [shapes-1.md](shapes-1.md) |
