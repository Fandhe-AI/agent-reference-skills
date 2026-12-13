# AWS Network Firewall API (network-firewall)

| Name | Description | Path |
|---|---|---|
| `AcceptNetworkFirewallTransitGatewayAttachment` | Accepts a transit gateway attachment request for Network Firewall. | [operations-1.md](operations-1.md#acceptnetworkfirewalltransitgatewayattachment) |
| `AssociateAvailabilityZones` | Associates the specified Availability Zones with a transit gateway-attached firewall. | [operations-1.md](operations-1.md#associateavailabilityzones) |
| `AssociateFirewallPolicy` | Associates a FirewallPolicy to a Firewall. | [operations-1.md](operations-1.md#associatefirewallpolicy) |
| `AssociateSubnets` | Associates the specified subnets in the Amazon VPC to the firewall. | [operations-1.md](operations-1.md#associatesubnets) |
| `CreateContainerAssociation` | Creates a Network Firewall container association. | [operations-1.md](operations-1.md#createcontainerassociation) |
| `CreateFirewall` | Creates an Network Firewall Firewall and accompanying FirewallStatus for a VPC. | [operations-1.md](operations-1.md#createfirewall) |
| `CreateFirewallPolicy` | Creates the firewall policy for the firewall according to the specifications. | [operations-1.md](operations-1.md#createfirewallpolicy) |
| `CreateFirewallPolicyV2` | Creates a Next Generation policy according to the specifications. | [operations-1.md](operations-1.md#createfirewallpolicyv2) |
| `CreateRuleGroup` | Creates the specified stateless or stateful rule group, which includes the rules for network traffic inspection, a ... | [operations-1.md](operations-1.md#createrulegroup) |
| `CreateTLSInspectionConfiguration` | Creates an Network Firewall TLS inspection configuration. | [operations-1.md](operations-1.md#createtlsinspectionconfiguration) |
| `CreateVpcEndpointAssociation` | Creates a firewall endpoint for an Network Firewall firewall. | [operations-1.md](operations-1.md#createvpcendpointassociation) |
| `DeleteContainerAssociation` | Deletes a container association. | [operations-1.md](operations-1.md#deletecontainerassociation) |
| `DeleteFirewall` | Deletes the specified Firewall and its FirewallStatus. | [operations-1.md](operations-1.md#deletefirewall) |
| `DeleteFirewallPolicy` | Deletes the specified FirewallPolicy. | [operations-1.md](operations-1.md#deletefirewallpolicy) |
| `DeleteFirewallPolicyV2` | Deletes the specified FirewallPolicyV2. | [operations-1.md](operations-1.md#deletefirewallpolicyv2) |
| `DeleteNetworkFirewallTransitGatewayAttachment` | Deletes a transit gateway attachment from a Network Firewall. | [operations-1.md](operations-1.md#deletenetworkfirewalltransitgatewayattachment) |
| `DeleteProxy` | Deletes the specified proxy. | [operations-1.md](operations-1.md#deleteproxy) |
| `DeleteResourcePolicy` | Deletes a resource policy that you created in a PutResourcePolicy request. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteRuleGroup` | Deletes the specified RuleGroup. | [operations-1.md](operations-1.md#deleterulegroup) |
| `DeleteTLSInspectionConfiguration` | Deletes the specified TLSInspectionConfiguration. | [operations-1.md](operations-1.md#deletetlsinspectionconfiguration) |
| `DeleteVpcEndpointAssociation` | Deletes the specified VpcEndpointAssociation. | [operations-1.md](operations-1.md#deletevpcendpointassociation) |
| `DescribeContainerAssociation` | Retrieves the configuration and status of a container association. | [operations-1.md](operations-1.md#describecontainerassociation) |
| `DescribeFirewall` | Returns the data objects for the specified firewall. | [operations-1.md](operations-1.md#describefirewall) |
| `DescribeFirewallMetadata` | Returns the high-level information about a firewall, including the Availability Zones where the Firewall is currently ... | [operations-1.md](operations-1.md#describefirewallmetadata) |
| `DescribeFirewallPolicy` | Returns the data objects for the specified firewall policy. | [operations-1.md](operations-1.md#describefirewallpolicy) |
| `DescribeFirewallPolicyV2` | Returns the data objects for the specified Next Generation policy. | [operations-1.md](operations-1.md#describefirewallpolicyv2) |
| `DescribeFlowOperation` | Returns key information about a specific flow operation. | [operations-1.md](operations-1.md#describeflowoperation) |
| `DescribeLoggingConfiguration` | Returns the logging configuration for the specified firewall. | [operations-1.md](operations-1.md#describeloggingconfiguration) |
| `DescribeProxy` | Returns the data objects for the specified proxy. | [operations-1.md](operations-1.md#describeproxy) |
| `DescribeResourcePolicy` | Retrieves a resource policy that you created in a PutResourcePolicy request. | [operations-1.md](operations-1.md#describeresourcepolicy) |
| `DescribeRuleGroup` | Returns the data objects for the specified rule group. | [operations-1.md](operations-1.md#describerulegroup) |
| `DescribeRuleGroupMetadata` | High-level information about a rule group, returned by operations like create and describe. | [operations-1.md](operations-1.md#describerulegroupmetadata) |
| `DescribeRuleGroupSummary` | Returns detailed information for a stateful rule group. | [operations-1.md](operations-1.md#describerulegroupsummary) |
| `DescribeTLSInspectionConfiguration` | Returns the data objects for the specified TLS inspection configuration. | [operations-1.md](operations-1.md#describetlsinspectionconfiguration) |
| `DescribeVpcEndpointAssociation` | Returns the data object for the specified VPC endpoint association. | [operations-1.md](operations-1.md#describevpcendpointassociation) |
| `DisassociateAvailabilityZones` | Removes the specified Availability Zone associations from a transit gateway-attached firewall. | [operations-1.md](operations-1.md#disassociateavailabilityzones) |
| `DisassociateSubnets` | Removes the specified subnet associations from the firewall. | [operations-1.md](operations-1.md#disassociatesubnets) |
| `GetAnalysisReportResults` | The results of a `COMPLETED` analysis report generated with StartAnalysisReport. | [operations-1.md](operations-1.md#getanalysisreportresults) |
| `ListAnalysisReports` | Returns a list of all traffic analysis reports generated within the last 30 days. | [operations-1.md](operations-1.md#listanalysisreports) |
| `ListContainerAssociations` | Lists the container associations in your account and Region. | [operations-1.md](operations-1.md#listcontainerassociations) |
| `ListContextStores` | Lists the active context stores that are associated with your firewalls. | [operations-1.md](operations-1.md#listcontextstores) |
| `ListFirewallPolicies` | Retrieves the metadata for the firewall policies that you have defined. | [operations-1.md](operations-1.md#listfirewallpolicies) |
| `ListFirewallPoliciesV2` | Retrieves the metadata for the Next Generation policies that you have defined. | [operations-1.md](operations-1.md#listfirewallpoliciesv2) |
| `ListFirewalls` | Retrieves the metadata for the firewalls that you have defined. | [operations-1.md](operations-1.md#listfirewalls) |
| `ListFlowOperationResults` | Returns the results of a specific flow operation. | [operations-1.md](operations-1.md#listflowoperationresults) |
| `ListFlowOperations` | Returns a list of all flow operations ran in a specific firewall. | [operations-1.md](operations-1.md#listflowoperations) |
| `ListResourcesInContextStore` | Lists the resources that a context store records. | [operations-1.md](operations-1.md#listresourcesincontextstore) |
| `ListRuleGroups` | Retrieves the metadata for the rule groups that you have defined. | [operations-1.md](operations-1.md#listrulegroups) |
| `ListTLSInspectionConfigurations` | Retrieves the metadata for the TLS inspection configurations that you have defined. | [operations-1.md](operations-1.md#listtlsinspectionconfigurations) |
| `ListTagsForResource` | Retrieves the tags associated with the specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListVpcEndpointAssociations` | Retrieves the metadata for the VPC endpoint associations that you have defined. | [operations-1.md](operations-1.md#listvpcendpointassociations) |
| `PutResourcePolicy` | Creates or updates an IAM policy for your rule group, firewall policy, or firewall. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `RejectNetworkFirewallTransitGatewayAttachment` | Rejects a transit gateway attachment request for Network Firewall. | [operations-1.md](operations-1.md#rejectnetworkfirewalltransitgatewayattachment) |
| `StartAnalysisReport` | Generates a traffic analysis report for the timeframe and traffic type you specify. | [operations-2.md](operations-2.md#startanalysisreport) |
| `StartFlowCapture` | Begins capturing the flows in a firewall, according to the filters you define. | [operations-2.md](operations-2.md#startflowcapture) |
| `StartFlowFlush` | Begins the flushing of traffic from the firewall, according to the filters you define. | [operations-2.md](operations-2.md#startflowflush) |
| `TagResource` | Adds the specified tags to the specified resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes the tags with the specified keys from the specified resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAvailabilityZoneChangeProtection` | Modifies the `AvailabilityZoneChangeProtection` setting for a transit gateway-attached firewall. | [operations-2.md](operations-2.md#updateavailabilityzonechangeprotection) |
| `UpdateContainerAssociation` | Updates the monitoring configurations and description of a container association. | [operations-2.md](operations-2.md#updatecontainerassociation) |
| `UpdateFirewallAnalysisSettings` | Enables specific types of firewall analysis on a specific firewall you define. | [operations-2.md](operations-2.md#updatefirewallanalysissettings) |
| `UpdateFirewallDeleteProtection` | Modifies the flag, `DeleteProtection`, which indicates whether it is possible to delete the firewall. | [operations-2.md](operations-2.md#updatefirewalldeleteprotection) |
| `UpdateFirewallDescription` | Modifies the description for the specified firewall. | [operations-2.md](operations-2.md#updatefirewalldescription) |
| `UpdateFirewallEncryptionConfiguration` | A complex type that contains settings for encryption of your firewall resources. | [operations-2.md](operations-2.md#updatefirewallencryptionconfiguration) |
| `UpdateFirewallPolicy` | Updates the properties of the specified firewall policy. | [operations-2.md](operations-2.md#updatefirewallpolicy) |
| `UpdateFirewallPolicyChangeProtection` | Modifies the flag, `ChangeProtection`, which indicates whether it is possible to change the firewall. | [operations-2.md](operations-2.md#updatefirewallpolicychangeprotection) |
| `UpdateFirewallPolicyV2` | Updates the properties of the specified Next Generation policy. | [operations-2.md](operations-2.md#updatefirewallpolicyv2) |
| `UpdateLoggingConfiguration` | Sets the logging configuration for the specified firewall. | [operations-2.md](operations-2.md#updateloggingconfiguration) |
| `UpdateProxySettings` | Modifies the proxy settings of a proxy mode firewall. | [operations-2.md](operations-2.md#updateproxysettings) |
| `UpdateRuleGroup` | Updates the rule settings for the specified rule group. | [operations-2.md](operations-2.md#updaterulegroup) |
| `UpdateSubnetChangeProtection` |  | [operations-2.md](operations-2.md#updatesubnetchangeprotection) |
| `UpdateTLSInspectionConfiguration` | Updates the TLS inspection configuration settings for the specified TLS inspection configuration. | [operations-2.md](operations-2.md#updatetlsinspectionconfiguration) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `network-firewall`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `network-firewall`. | [shapes-2.md](shapes-2.md) |
