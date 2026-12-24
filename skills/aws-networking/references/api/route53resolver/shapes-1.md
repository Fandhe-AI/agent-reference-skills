---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route53resolver/service/2018-04-01/route53resolver-2018-04-01.json
---

# Amazon Route 53 Resolver data types (route53resolver)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `route53resolver`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route53resolver/service/2018-04-01/route53resolver-2018-04-01.json#L759-L769 (shape `BlockOverrideDnsType`, lines 759-769 of the model file, verbatim):

```json
    "com.amazonaws.route53resolver#BlockOverrideDnsType": {
      "type": "enum",
      "members": {
        "CNAME": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "CNAME"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- The current account doesn't have the IAM permissions required to perform the specified Resolver operation.<br>This error can also be thrown when a customer has reached the 5120 character limit for a resource policy for CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Action

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `BLOCK` |  |
| `ALERT` |  |

### AutoAllowlistConfig

- Kind: structure
- The configuration for an AutoAllowlist firewall rule, which observes the DNS traffic of the VPCs that use the rule group, through a rule group association or a Route 53 Profile. The rule allows the domains on its managed domain list. When you create the rule, DNS Firewall seeds the observed domains from the look-back window of each VPC. After that, a domain can be listed as observed when any DNS Firewall rule blocks a query for it from a VPC that uses the rule group, including rules in other rule groups, so place a rule that blocks the domains you haven't approved after the AutoAllowlist rule. Place rules that block known threats before the AutoAllowlist rule, because an observed domain can be one that a threat protection rule blocked. DNS Firewall keeps up to 10,000 domains in each status for a rule, so while a status is full, a newly blocked domain might not be listed. For more information, see [Considerations for Automated Allowlists](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/firewall-advanced-automated-allowlists.html#firewall-advanced-automated-allowlists-considerations) in the Amazon Route 53 Developer Guide. To review the observed domains, call ListFirewallRuleDomains. To approve or deny them, call UpdateFirewallDomains on the rule's managed domain list.<br>An AutoAllowlist rule uses the `ALLOW` action, applies to all query types, and always inspects redirection domains. You can't set `Qtype`, `FirewallDomainRedirectionAction`, `BlockResponse`, or the DNS Firewall Advanced settings on it. A rule group can contain one AutoAllowlist rule. For an AutoAllowlist rule, set `Action` to `ALLOW`. DNS Firewall rejects `BLOCK` and `ALERT`, both when you create the rule and when you update it.<br>A new AutoAllowlist rule has status `CREATING` while DNS Firewall reads the look-back window of each VPC that uses the rule group, which can take days for a rule group that thousands of VPCs use. Until the status is `COMPLETE`, the observed domains and request counts are partial and UpdateFirewallRule rejects the rule. You can approve, remove, and deny domains while the rule is `CREATING`, except while its managed domain list has status `IMPORTING`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialDataTimeframeHours` | integer | yes | range 1..168 | The look-back window, in hours, of historical DNS traffic that DNS Firewall uses to seed the initial set of observed domains when you create the rule. Valid values are from `1` to `168` (7 days). You can't change this value after you create the rule. |
| `ImportFromFirewallDomainListId` | string | no | length 1..64 | The ID of a domain list whose domains DNS Firewall copies into the AutoAllowlist rule's managed domain list after you create the rule. You must own the source list, and it must be in `COMPLETE` status, in the same Region, and not a managed or AutoAllowlist list. DNS Firewall reads the source list while the copy runs, so don't change or delete it until the managed list's status is no longer `IMPORTING`. A change made to the source list during the copy can be reflected in the managed list, and deleting the source list fails the copy. The managed list then has status `COMPLETE`, or `COMPLETE_IMPORT_FAILED` if the copy failed. DNS Firewall uses this value only when you create the rule. |
| `AutoAllowlistFirewallDomainListId` | string | no | length 1..64 | The ID of the managed domain list that DNS Firewall creates and maintains for this AutoAllowlist rule. The list is named `AutoAllowlist -` followed by the rule name, cut to 64 characters, and is renamed when you rename the rule. DNS Firewall returns this value in responses. You can't set it. |

### AutodefinedReverseFlag

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE` |  |
| `DISABLE` |  |
| `USE_LOCAL_RESOURCE_SETTING` |  |

### BatchCreateFirewallRuleError

- Kind: structure
- An error that occurred while creating a firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRule` | [CreateFirewallRuleEntry](shapes-1.md#createfirewallruleentry) | no |  | The firewall rule entry that caused the error. |
| `Code` | string | no |  | The error code for the failure. |
| `Message` | string | no |  | A message that provides details about the error. |

### BatchDeleteFirewallRuleError

- Kind: structure
- An error that occurred while deleting a firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRule` | [DeleteFirewallRuleEntry](shapes-1.md#deletefirewallruleentry) | no |  | The firewall rule entry that caused the error. |
| `Code` | string | no |  | The error code for the failure. |
| `Message` | string | no |  | A message that provides details about the error. |

### BatchUpdateFirewallRuleError

- Kind: structure
- An error that occurred while updating a firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRule` | [UpdateFirewallRuleEntry](shapes-1.md#updatefirewallruleentry) | no |  | The firewall rule entry that caused the error. |
| `Code` | string | no |  | The error code for the failure. |
| `Message` | string | no |  | A message that provides details about the error. |

### BlockOverrideDnsType

- Kind: enum

| Value | Description |
|---|---|
| `CNAME` |  |

### BlockResponse

- Kind: enum

| Value | Description |
|---|---|
| `NODATA` |  |
| `NXDOMAIN` |  |
| `OVERRIDE` |  |

### ConfidenceThreshold

- Kind: enum
- The confidence threshold for a DNS Firewall Advanced rule. One of:<br>- `LOW` — Provides the highest detection rate for threats, but also increases false positives.<br>- `MEDIUM` — Provides a balance between detecting threats and false positives.<br>- `HIGH` — Detects only the most well-corroborated threats with a low rate of false positives.

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### ConflictException

- Kind: structure (error, client)
- The requested state transition isn't valid. For example, you can't delete a firewall domain list if it is in the process of being deleted, or you can't import domains into a domain list that is in the process of being deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CreateFirewallRuleEntry

- Kind: structure
- The details for creating a single firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatorRequestId` | string | yes | length 1..255 | A unique string that identifies the request and that allows you to retry failed requests without the risk of running the operation twice. `CreatorRequestId` can be any unique string, for example, a date/time stamp. |
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group where you want to create the rule. |
| `FirewallDomainListId` | string | no | length 1..64 | The ID of the domain list that you want to use in the rule. This setting is mutually exclusive with `DnsThreatProtection` and `FirewallRuleType`. |
| `Priority` | integer | yes |  | The setting that determines the processing order of the rule in the rule group. DNS Firewall processes the rules in a rule group by order of priority, starting from the lowest setting. |
| `Action` | [Action](shapes-1.md#action) | yes |  | The action that DNS Firewall should take on a DNS query when it matches one of the domains in the rule's domain list, or a threat in a DNS Firewall Advanced rule:<br>- `ALLOW` - Permit the request to go through. Not available for DNS Firewall Advanced rules.<br>- `ALERT` - Permit the request and send metrics and logs to CloudWatch.<br>- `BLOCK` - Disallow the request. This option requires additional details in the rule's `BlockResponse`. |
| `BlockResponse` | [BlockResponse](shapes-1.md#blockresponse) | no |  | The way that you want DNS Firewall to block the request, used with the rule action setting `BLOCK`.<br>- `NODATA` - Respond indicating that the query was successful, but no response is available for it.<br>- `NXDOMAIN` - Respond indicating that the domain name that's in the query doesn't exist.<br>- `OVERRIDE` - Provide a custom override in the response. This option requires custom handling details in the rule's `BlockOverride*` settings. |
| `BlockOverrideDomain` | string | no | length 1..255 | The custom DNS record to send back in response to the query. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `BlockOverrideDnsType` | [BlockOverrideDnsType](shapes-1.md#blockoverridednstype) | no |  | The DNS record's type. This determines the format of the record value that you provided in `BlockOverrideDomain`. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `BlockOverrideTtl` | integer | no | range 0..604800 | The recommended amount of time, in seconds, for the DNS resolver or web browser to cache the provided override record. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`.<br>This setting is required if the `BlockResponse` setting is `OVERRIDE`. |
| `Name` | string | yes | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | A name that lets you identify the rule in the rule group. |
| `FirewallDomainRedirectionAction` | [FirewallDomainRedirectionAction](shapes-1.md#firewalldomainredirectionaction) | no |  | How you want the rule to evaluate DNS redirection in the DNS redirection chain, such as CNAME or DNAME.<br>`INSPECT_REDIRECTION_DOMAIN`: (Default) inspects all domains in the redirection chain. The individual domains in the redirection chain must be added to the domain list.<br>`TRUST_REDIRECTION_DOMAIN`: Inspects only the first domain in the redirection chain. You don't need to add the subsequent domains in the redirection list to the domain list.<br>You can't set this value on an AutoAllowlist rule, which always inspects the redirection chain. |
| `Qtype` | string | no | length 1..16 | The DNS query type you want the rule to evaluate. Allowed values are:<br>- A: Returns an IPv4 address.<br>- AAAA: Returns an IPv6 address.<br>- CAA: Restricts CAs that can create SSL/TLS certifications for the domain.<br>- CNAME: Returns another domain name.<br>- DS: Record that identifies the DNSSEC signing key of a delegated zone.<br>- MX: Specifies mail servers.<br>- NAPTR: Regular-expression-based rewriting of domain names.<br>- NS: Authoritative name servers.<br>- PTR: Maps an IP address to a domain name.<br>- SOA: Start of authority record for the zone.<br>- SPF: Lists the servers authorized to send emails from a domain.<br>- SRV: Application specific values that identify servers.<br>- TXT: Verifies email senders and application-specific values.<br>- A query type you define by using the DNS type ID, for example 28 for AAAA. The values must be defined as TYPENUMBER, where the NUMBER can be 1-65534, for example, TYPE28. For more information, see [List of DNS record types](https://en.wikipedia.org/wiki/List_of_DNS_record_types).<br>You can't set `Qtype` on an AutoAllowlist rule, because the rule applies to all query types. |
| `DnsThreatProtection` | [DnsThreatProtection](shapes-1.md#dnsthreatprotection) | no |  | The type of the DNS Firewall Advanced rule. This setting is mutually exclusive with `FirewallDomainListId` and `FirewallRuleType`. Valid values are:<br>- `DGA`: Domain generation algorithms detection. DGAs are used by attackers to generate a large number of domains to launch malware attacks.<br>- `DNS_TUNNELING`: DNS tunneling detection. DNS tunneling is used by attackers to exfiltrate data from the client by using the DNS tunnel without making a network connection to the client.<br>- `DICTIONARY_DGA`: Dictionary-based domain generation algorithms detection. Dictionary DGAs use wordlists to generate domains that appear more legitimate, making them harder to detect than traditional DGAs. |
| `ConfidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | no |  | The confidence threshold for DNS Firewall Advanced. You must provide this value when you create or update a DNS Firewall Advanced rule. The confidence level values mean:<br>- `LOW`: Provides the highest detection rate for threats, but also increases false positives.<br>- `MEDIUM`: Provides a balance between detecting threats and false positives.<br>- `HIGH`: Detects only the most well corroborated threats with a low rate of false positives. |
| `FirewallRuleType` | [FirewallRuleType](shapes-1.md#firewallruletype) | no |  | The rule type configuration for the firewall rule. This is a tagged union — set exactly one of its members. This setting is mutually exclusive with the top-level `FirewallDomainListId` and `DnsThreatProtection` fields. Use one of:<br>- `FirewallAdvancedContentCategory` — match an Amazon Web Services-managed content category (for example, `VIOLENCE_AND_HATE_SPEECH`).<br>- `FirewallAdvancedThreatCategory` — match an Amazon Web Services-managed advanced threat category (for example, `PHISHING`).<br>- `DnsThreatProtection` — match a built-in DNS Firewall Advanced threat detector (`DGA`, `DNS_TUNNELING`, or `DICTIONARY_DGA`).<br>- `PartnerThreatProtection` — match a third-party threat feed delivered through Amazon Web Services Marketplace. The selected partner must be an active subscription on the calling account.<br>- `AutoAllowlist` — observe the DNS traffic of the VPCs that use the rule group, through a rule group association or a Route 53 Profile, and allow the domains that you approve. See AutoAllowlistConfig.<br>To enumerate the values supported in your account, call ListFirewallRuleTypes. |

### DeleteFirewallRuleEntry

- Kind: structure
- The details for deleting a single firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group for the rule. |
| `FirewallDomainListId` | string | no | length 1..64 | The ID of the domain list that's used in the rule. |
| `FirewallThreatProtectionId` | string | no | length 1..64 | The ID of the DNS Firewall Advanced rule. |
| `Qtype` | string | no | length 1..16 | The DNS query type that the rule evaluates. |

### DnsThreatProtection

- Kind: enum

| Value | Description |
|---|---|
| `DGA` |  |
| `DNS_TUNNELING` |  |
| `DICTIONARY_DGA` |  |

### DnsThreatProtectionRuleTypeConfig

- Kind: structure
- The configuration for a DNS threat protection rule type within the rule type framework.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | length 1..128 | The type of DNS threat protection. Valid values are:<br>- `DGA`: Domain generation algorithms detection. DGAs are used by attackers to generate a large number of domains to launch malware attacks.<br>- `DNS_TUNNELING`: DNS tunneling detection. DNS tunneling is used by attackers to exfiltrate data from the client by using the DNS tunnel without making a network connection to the client.<br>- `DICTIONARY_DGA`: Dictionary-based domain generation algorithms detection. Dictionary DGAs use wordlists to generate domains that appear more legitimate, making them harder to detect than traditional DGAs. |
| `ConfidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | yes |  | The confidence threshold for DNS Firewall Advanced. You must provide this value when you create or update a DNS Firewall Advanced rule. The confidence level values mean:<br>- `LOW`: Provides the highest detection rate for threats, but also increases false positives.<br>- `MEDIUM`: Provides a balance between detecting threats and false positives.<br>- `HIGH`: Detects only the most well corroborated threats with a low rate of false positives. |

### DomainListType

- Kind: enum

| Value | Description |
|---|---|
| `THREAT` |  |
| `CONTENT` |  |
| `AUTOALLOWLIST` |  |

### Filter

- Kind: structure
- For Resolver list operations ([ListResolverEndpoints](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverEndpoints.html), [ListResolverRules](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRules.html), [ListResolverRuleAssociations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRuleAssociations.html), [ListResolverQueryLogConfigs](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverQueryLogConfigs.html), [ListResolverQueryLogConfigAssociations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverQueryLogConfigAssociations.html)), and [ListResolverDnssecConfigs](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverDnssecConfigs.html)), an optional specification to return a subset of objects.<br>To filter objects, such as Resolver endpoints or Resolver rules, you specify `Name` and `Values`. For example, to list only inbound Resolver endpoints, specify `Direction` for `Name` and specify `INBOUND` for `Values`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64 | The name of the parameter that you want to use to filter objects.<br>The valid values for `Name` depend on the action that you're including the filter in, [ListResolverEndpoints](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverEndpoints.html), [ListResolverRules](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRules.html), [ListResolverRuleAssociations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRuleAssociations.html), [ListResolverQueryLogConfigs](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverQueryLogConfigs.html), or [ListResolverQueryLogConfigAssociations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverQueryLogConfigAssociations.html).<br>Note:<br>In early versions of Resolver, values for `Name` were listed as uppercase, with underscore (\_) delimiters. For example, `CreatorRequestId` was originally listed as `CREATOR_REQUEST_ID`. Uppercase values for `Name` are still supported.<br>ListResolverEndpoints<br>Valid values for `Name` include the following:<br>- `CreatorRequestId`: The value that you specified when you created the Resolver endpoint.<br>- `Direction`: Whether you want to return inbound or outbound Resolver endpoints. If you specify `DIRECTION` for `Name`, specify `INBOUND` or `OUTBOUND` for `Values`.<br>- `HostVPCId`: The ID of the VPC that inbound DNS queries pass through on the way from your network to your VPCs in a region, or the VPC that outbound queries pass through on the way from your VPCs to your network. In a [CreateResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_CreateResolverEndpoint.html) request, `SubnetId` indirectly identifies the VPC. In a [GetResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverEndpoint.html) request, the VPC ID for a Resolver endpoint is returned in the `HostVPCId` element.<br>- `IpAddressCount`: The number of IP addresses that you have associated with the Resolver endpoint.<br>- `Name`: The name of the Resolver endpoint.<br>- `SecurityGroupIds`: The IDs of the VPC security groups that you specified when you created the Resolver endpoint.<br>- `Status`: The status of the Resolver endpoint. If you specify `Status` for `Name`, specify one of the following status codes for `Values`: `CREATING`, `OPERATIONAL`, `UPDATING`, `AUTO_RECOVERING`, `ACTION_NEEDED`, or `DELETING`. For more information, see `Status` in [ResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ResolverEndpoint.html).<br>ListResolverRules<br>Valid values for `Name` include the following:<br>- `CreatorRequestId`: The value that you specified when you created the Resolver rule.<br>- `DomainName`: The domain name for which Resolver is forwarding DNS queries to your network. In the value that you specify for `Values`, include a trailing dot (.) after the domain name. For example, if the domain name is example.com, specify the following value. Note the "." after `com`:<br>`example.com.`<br>- `Name`: The name of the Resolver rule.<br>- `ResolverEndpointId`: The ID of the Resolver endpoint that the Resolver rule is associated with.<br>Note:<br>You can filter on the Resolver endpoint only for rules that have a value of `FORWARD` for `RuleType`.<br>- `Status`: The status of the Resolver rule. If you specify `Status` for `Name`, specify one of the following status codes for `Values`: `COMPLETE`, `DELETING`, `UPDATING`, or `FAILED`.<br>- `Type`: The type of the Resolver rule. If you specify `TYPE` for `Name`, specify `FORWARD` or `SYSTEM` for `Values`.<br>ListResolverRuleAssociations<br>Valid values for `Name` include the following:<br>- `Name`: The name of the Resolver rule association.<br>- `ResolverRuleId`: The ID of the Resolver rule that is associated with one or more VPCs.<br>- `Status`: The status of the Resolver rule association. If you specify `Status` for `Name`, specify one of the following status codes for `Values`: `CREATING`, `COMPLETE`, `DELETING`, or `FAILED`.<br>- `VPCId`: The ID of the VPC that the Resolver rule is associated with.<br>ListResolverQueryLogConfigs<br>Valid values for `Name` include the following:<br>- `Arn`: The ARN for the query logging configuration.<br>- `AssociationCount`: The number of VPCs that are associated with the query logging configuration.<br>- `CreationTime`: The date and time that the query logging configuration was created, in Unix time format and Coordinated Universal Time (UTC).<br>- `CreatorRequestId`: A unique string that identifies the request that created the query logging configuration.<br>- `Destination`: The Amazon Web Services service that you want to forward query logs to. Valid values include the following:<br>- `S3`<br>- `CloudWatchLogs`<br>- `KinesisFirehose`<br>- `DestinationArn`: The ARN of the location that Resolver is sending query logs to. This value can be the ARN for an S3 bucket, a CloudWatch Logs log group, or a Kinesis Data Firehose delivery stream.<br>- `Id`: The ID of the query logging configuration<br>- `Name`: The name of the query logging configuration<br>- `OwnerId`: The Amazon Web Services account ID for the account that created the query logging configuration.<br>- `ShareStatus`: An indication of whether the query logging configuration is shared with other Amazon Web Services accounts, or was shared with the current account by another Amazon Web Services account. Valid values include: `NOT_SHARED`, `SHARED_WITH_ME`, or `SHARED_BY_ME`.<br>- `Status`: The status of the query logging configuration. If you specify `Status` for `Name`, specify the applicable status code for `Values`: `CREATING`, `CREATED`, `DELETING`, or `FAILED`. For more information, see [Status](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ResolverQueryLogConfig.html#Route53Resolver-Type-route53resolver_ResolverQueryLogConfig-Status).<br>ListResolverQueryLogConfigAssociations<br>Valid values for `Name` include the following:<br>- `CreationTime`: The date and time that the VPC was associated with the query logging configuration, in Unix time format and Coordinated Universal Time (UTC).<br>- `Error`: If the value of `Status` is `FAILED`, specify the cause: `DESTINATION_NOT_FOUND` or `ACCESS_DENIED`.<br>- `Id`: The ID of the query logging association.<br>- `ResolverQueryLogConfigId`: The ID of the query logging configuration that a VPC is associated with.<br>- `ResourceId`: The ID of the Amazon VPC that is associated with the query logging configuration.<br>- `Status`: The status of the query logging association. If you specify `Status` for `Name`, specify the applicable status code for `Values`: `CREATING`, `CREATED`, `DELETING`, or `FAILED`. For more information, see [Status](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ResolverQueryLogConfigAssociation.html#Route53Resolver-Type-route53resolver_ResolverQueryLogConfigAssociation-Status). |
| `Values` | list<string> | no |  | When you're using a `List` operation and you want the operation to return a subset of objects, such as Resolver endpoints or Resolver rules, the value of the parameter that you want to use to filter objects. For example, to list only inbound Resolver endpoints, specify `Direction` for `Name` and specify `INBOUND` for `Values`. |

### FirewallAdvancedContentCategoryConfig

- Kind: structure
- The configuration for a content category-based filtering rule. This specifies which content category to use for DNS query evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | string | yes | length 1..128 | The content category identifier. To retrieve the list of available content categories, call ListFirewallRuleTypes with `RuleType` set to `FirewallAdvancedContentCategory`. |

### FirewallAdvancedThreatCategoryConfig

- Kind: structure
- The configuration for a threat category-based filtering rule. This specifies which threat category to use for DNS query evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | string | yes | length 1..128 | The threat category identifier. To retrieve the list of available threat categories, call ListFirewallRuleTypes with `RuleType` set to `FirewallAdvancedThreatCategory`. |

### FirewallConfig

- Kind: structure
- Configuration of the firewall behavior provided by DNS Firewall for a single VPC from Amazon Virtual Private Cloud (Amazon VPC).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID of the firewall configuration. |
| `ResourceId` | string | no | length 1..64 | The ID of the VPC that this firewall configuration applies to. |
| `OwnerId` | string | no | length 12..32 | The Amazon Web Services account ID of the owner of the VPC that this firewall configuration applies to. |
| `FirewallFailOpen` | [FirewallFailOpenStatus](shapes-1.md#firewallfailopenstatus) | no |  | Determines how DNS Firewall operates during failures, for example when all traffic that is sent to DNS Firewall fails to receive a reply.<br>- By default, fail open is disabled, which means the failure mode is closed. This approach favors security over availability. DNS Firewall returns a failure error when it is unable to properly evaluate a query.<br>- If you enable this option, the failure mode is open. This approach favors availability over security. DNS Firewall allows queries to proceed if it is unable to properly evaluate them.<br>This behavior is only enforced for VPCs that have at least one DNS Firewall rule group association. |

### FirewallDomainImportOperation

- Kind: enum

| Value | Description |
|---|---|
| `REPLACE` |  |

### FirewallDomainList

- Kind: structure
- High-level information about a list of firewall domains for use in a FirewallRule. This is returned by GetFirewallDomainList.<br>To retrieve the domains that are defined for this domain list, call ListFirewallDomains.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID of the domain list. |
| `Arn` | string | no | length 1..255 | The Amazon Resource Name (ARN) of the firewall domain list. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the domain list. |
| `DomainCount` | integer | no |  | The number of domain names that are specified in the domain list. |
| `Status` | [FirewallDomainListStatus](shapes-1.md#firewalldomainliststatus) | no |  | The status of the domain list. For the status values of an AutoAllowlist rule's managed domain list, see FirewallDomainListMetadata. |
| `StatusMessage` | string | no | length 0..255 | Additional information about the status of the list, if available. |
| `ManagedOwnerName` | string | no | length 1..512 | The owner of the list, used only for lists that are not managed by you. For example, the managed domain list `AWSManagedDomainsMalwareDomainList` has the managed owner name `Route 53 Resolver DNS Firewall`. |
| `CreatorRequestId` | string | no | length 1..255 | A unique string defined by you to identify the request. This allows you to retry failed requests without the risk of running the operation twice. This can be any unique string, for example, a timestamp. |
| `CreationTime` | string | no | length 20..40 | The date and time that the domain list was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | string | no | length 20..40 | The date and time that the domain list was last modified, in Unix time format and Coordinated Universal Time (UTC). |
| `Category` | string | no | length 0..256 | The category of the domain list. |
| `ManagedListType` | [DomainListType](shapes-1.md#domainlisttype) | no |  | The type of the managed domain list, for example `THREAT`. |

### FirewallDomainListMetadata

- Kind: structure
- Minimal high-level information for a firewall domain list. The action ListFirewallDomainLists returns an array of these objects.<br>To retrieve full information for a firewall domain list, call GetFirewallDomainList and ListFirewallDomains.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID of the domain list. |
| `Arn` | string | no | length 1..255 | The Amazon Resource Name (ARN) of the firewall domain list metadata. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the domain list. |
| `CreatorRequestId` | string | no | length 1..255 | A unique string defined by you to identify the request. This allows you to retry failed requests without the risk of running the operation twice. This can be any unique string, for example, a timestamp. |
| `ManagedOwnerName` | string | no | length 1..512 | The owner of the list, used only for lists that are not managed by you. For example, the managed domain list `AWSManagedDomainsMalwareDomainList` has the managed owner name `Route 53 Resolver DNS Firewall`. |
| `ManagedListType` | [DomainListType](shapes-1.md#domainlisttype) | no |  | The type of the managed domain list, for example `THREAT`. |
| `Category` | string | no | length 0..256 | The category of the domain list. |
| `FirewallRuleGroupId` | string | no | length 1..64 | For an AutoAllowlist domain list, the ID of the firewall rule group that contains the AutoAllowlist rule that owns this domain list. Present only when `ManagedListType` is `AUTOALLOWLIST`. |
| `FirewallThreatProtectionId` | string | no | length 1..64 | For an AutoAllowlist domain list, the threat protection ID of the AutoAllowlist rule that owns this domain list. Provide it to ListFirewallRuleDomains to review the observed, allowed, and denied domains. Present only when `ManagedListType` is `AUTOALLOWLIST`. |
| `Status` | [FirewallDomainListStatus](shapes-1.md#firewalldomainliststatus) | no |  | For an AutoAllowlist domain list, the status of the list: `IMPORTING` while domains are being copied from the source domain list specified at rule creation, `COMPLETE_IMPORT_FAILED` if that copy failed, `UPDATING` while a change made with UpdateFirewallDomains is being applied, `COMPLETE` otherwise, and `DELETING` while the owning rule is being deleted. You can't change the list's domains while its status is `IMPORTING`. The first change that you make after a failed copy replaces `COMPLETE_IMPORT_FAILED` with `UPDATING` and then `COMPLETE`. Present only when `ManagedListType` is `AUTOALLOWLIST`. Use GetFirewallDomainList for the status of other domain lists. |

### FirewallDomainListStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `COMPLETE_IMPORT_FAILED` |  |
| `IMPORTING` |  |
| `DELETING` |  |
| `UPDATING` |  |

### FirewallDomainRedirectionAction

- Kind: enum

| Value | Description |
|---|---|
| `INSPECT_REDIRECTION_DOMAIN` |  |
| `TRUST_REDIRECTION_DOMAIN` |  |

### FirewallDomainStatus

- Kind: enum

| Value | Description |
|---|---|
| `OBSERVED` |  |
| `ALLOWED` |  |
| `DENIED` |  |
| `UNKNOWN` |  |

### FirewallDomainStatusFilter

- Kind: enum

| Value | Description |
|---|---|
| `OBSERVED` |  |
| `ALLOWED` |  |
| `DENIED` |  |

### FirewallDomainUpdateOperation

- Kind: enum

| Value | Description |
|---|---|
| `ADD` |  |
| `REMOVE` |  |
| `REPLACE` |  |
| `DENY` |  |

### FirewallFailOpenStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `USE_LOCAL_RESOURCE_SETTING` |  |

### FirewallRule

- Kind: structure
- A single firewall rule in a rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupId` | string | no | length 1..64 | The unique identifier of the Firewall rule group of the rule. |
| `FirewallDomainListId` | string | no | length 1..64 | The ID of the domain list that's used in the rule. |
| `FirewallThreatProtectionId` | string | no | length 1..64 | ID of the DNS Firewall Advanced rule. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the rule. |
| `Priority` | integer | no |  | The priority of the rule in the rule group. This value must be unique within the rule group. DNS Firewall processes the rules in a rule group by order of priority, starting from the lowest setting. |
| `Action` | [Action](shapes-1.md#action) | no |  | The action that DNS Firewall should take on a DNS query when it matches one of the domains in the rule's domain list, or a threat in a DNS Firewall Advanced rule:<br>- `ALLOW` - Permit the request to go through. Not available for DNS Firewall Advanced rules.<br>- `ALERT` - Permit the request to go through but send an alert to the logs.<br>- `BLOCK` - Disallow the request. If this is specified, additional handling details are provided in the rule's `BlockResponse` setting. |
| `BlockResponse` | [BlockResponse](shapes-1.md#blockresponse) | no |  | The way that you want DNS Firewall to block the request. Used for the rule action setting `BLOCK`.<br>- `NODATA` - Respond indicating that the query was successful, but no response is available for it.<br>- `NXDOMAIN` - Respond indicating that the domain name that's in the query doesn't exist.<br>- `OVERRIDE` - Provide a custom override in the response. This option requires custom handling details in the rule's `BlockOverride*` settings. |
| `BlockOverrideDomain` | string | no | length 1..255 | The custom DNS record to send back in response to the query. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `BlockOverrideDnsType` | [BlockOverrideDnsType](shapes-1.md#blockoverridednstype) | no |  | The DNS record's type. This determines the format of the record value that you provided in `BlockOverrideDomain`. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `BlockOverrideTtl` | integer | no |  | The recommended amount of time, in seconds, for the DNS resolver or web browser to cache the provided override record. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `CreatorRequestId` | string | no | length 1..255 | A unique string defined by you to identify the request. This allows you to retry failed requests without the risk of executing the operation twice. This can be any unique string, for example, a timestamp. |
| `CreationTime` | string | no | length 20..40 | The date and time that the rule was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | string | no | length 20..40 | The date and time that the rule was last modified, in Unix time format and Coordinated Universal Time (UTC). |
| `FirewallDomainRedirectionAction` | [FirewallDomainRedirectionAction](shapes-1.md#firewalldomainredirectionaction) | no |  | How you want the the rule to evaluate DNS redirection in the DNS redirection chain, such as CNAME or DNAME.<br>`INSPECT_REDIRECTION_DOMAIN`: (Default) inspects all domains in the redirection chain. The individual domains in the redirection chain must be added to the domain list.<br>`TRUST_REDIRECTION_DOMAIN`: Inspects only the first domain in the redirection chain. You don't need to add the subsequent domains in the domain in the redirection list to the domain list. |
| `Qtype` | string | no | length 1..16 | The DNS query type you want the rule to evaluate. Allowed values are;<br>- A: Returns an IPv4 address.<br>- AAAA: Returns an Ipv6 address.<br>- CAA: Restricts CAs that can create SSL/TLS certifications for the domain.<br>- CNAME: Returns another domain name.<br>- DS: Record that identifies the DNSSEC signing key of a delegated zone.<br>- MX: Specifies mail servers.<br>- NAPTR: Regular-expression-based rewriting of domain names.<br>- NS: Authoritative name servers.<br>- PTR: Maps an IP address to a domain name.<br>- SOA: Start of authority record for the zone.<br>- SPF: Lists the servers authorized to send emails from a domain.<br>- SRV: Application specific values that identify servers.<br>- TXT: Verifies email senders and application-specific values.<br>- A query type you define by using the DNS type ID, for example 28 for AAAA. The values must be defined as TYPENUMBER, where the NUMBER can be 1-65534, for example, TYPE28. For more information, see [List of DNS record types](https://en.wikipedia.org/wiki/List_of_DNS_record_types). |
| `DnsThreatProtection` | [DnsThreatProtection](shapes-1.md#dnsthreatprotection) | no |  | The type of the DNS Firewall Advanced rule. Valid values are:<br>- `DGA`: Domain generation algorithms detection. DGAs are used by attackers to generate a large number of domains to launch malware attacks.<br>- `DNS_TUNNELING`: DNS tunneling detection. DNS tunneling is used by attackers to exfiltrate data from the client by using the DNS tunnel without making a network connection to the client.<br>- `DICTIONARY_DGA`: Dictionary-based domain generation algorithms detection. Dictionary DGAs use wordlists to generate domains that appear more legitimate, making them harder to detect than traditional DGAs. |
| `ConfidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | no |  | The confidence threshold for DNS Firewall Advanced. You must provide this value when you create a DNS Firewall Advanced rule. The confidence level values mean:<br>- `LOW`: Provides the highest detection rate for threats, but also increases false positives.<br>- `MEDIUM`: Provides a balance between detecting threats and false positives.<br>- `HIGH`: Detects only the most well corroborated threats with a low rate of false positives. |
| `FirewallRuleType` | [FirewallRuleType](shapes-1.md#firewallruletype) | no |  | The rule type configuration for the firewall rule. This is a tagged union — exactly one of its members will be populated. Possible members are:<br>- `FirewallAdvancedContentCategory` — an Amazon Web Services-managed content category (for example, `VIOLENCE_AND_HATE_SPEECH`).<br>- `FirewallAdvancedThreatCategory` — an Amazon Web Services-managed advanced threat category (for example, `PHISHING`).<br>- `DnsThreatProtection` — a built-in DNS Firewall Advanced threat detector (`DGA`, `DNS_TUNNELING`, or `DICTIONARY_DGA`).<br>- `PartnerThreatProtection` — a third-party threat feed delivered through Amazon Web Services Marketplace.<br>- `AutoAllowlist` — an AutoAllowlist rule, which allows the domains on its managed domain list. See AutoAllowlistConfig.<br>To enumerate the values supported in your account, call ListFirewallRuleTypes. |
| `Status` | string | no | length 0..32 | The lifecycle state of the firewall rule. Possible values:<br>- `CREATING` — DNS Firewall is provisioning the rule. Rules created with the `PartnerThreatProtection` rule type begin in this state while DNS Firewall verifies the calling account's Amazon Web Services Marketplace entitlement. Rules created with the `AutoAllowlist` rule type begin in this state while DNS Firewall reads the look-back window of each VPC that uses the rule group.<br>- `COMPLETE` — The rule is provisioned and enforcing matches.<br>- `CREATION_FAILED` — Provisioning failed. `StatusMessage` contains a human-readable reason. A rule in this state is immutable: UpdateFirewallRule rejects the request, and the rule must be removed with DeleteFirewallRule.<br>For rules that do not require asynchronous provisioning, this field may be absent. |
| `StatusMessage` | string | no | length 0..1024 | An additional message about the rule's lifecycle state. Populated when `Status` is `CREATION_FAILED` to describe why provisioning failed. |

### FirewallRuleDomain

- Kind: structure
- A domain that DNS Firewall observed for an AutoAllowlist rule, with its review status and request volume. Counts are aggregated across all VPCs that use the rule group, through a rule group association or through a Route 53 Profile that includes the rule group, including VPCs in other accounts. The domain isn't attributed to the VPC or account in which it was observed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no | length 1..255 | The domain name. |
| `DomainStatus` | [FirewallDomainStatus](shapes-1.md#firewalldomainstatus) | no |  | The review status of the domain:<br>- `OBSERVED` - DNS Firewall saw the domain in the VPCs' DNS traffic and listed it for your review. The look-back window seeds the initial observed domains. After that, a domain becomes observed when any DNS Firewall rule blocks a query for it from a VPC that uses the rule group, including rules in other rule groups, or when you remove it from the managed domain list with `REMOVE`. An observed domain can already be on the managed domain list, for example when a rule that is evaluated before the AutoAllowlist rule blocks it. An `ADD` request fails as a whole if any of its domains is already on the list, so check the list first by calling ListFirewallRuleDomains with `FirewallDomainListId`. The managed domain list returns each domain name with a trailing period (for example, `example.com.`), and the observed, allowed, and denied domains are returned without one (`example.com`), so remove the trailing period before you compare them. DNS Firewall keeps up to 10,000 domains in each status for a rule. While a status is full, a newly blocked domain might not be listed. Allowing or denying observed domains makes room, and so do observed domains that stop being queried. To find blocked domains that aren't listed, check your Resolver query logs. For more information, see [Considerations for Automated Allowlists](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/firewall-advanced-automated-allowlists.html#firewall-advanced-automated-allowlists-considerations) in the Amazon Route 53 Developer Guide. To keep observing new domains, place a rule that blocks the domains you haven't approved after the AutoAllowlist rule. Domains from the look-back period that keep being queried and aren't blocked move to `ALLOWED` about a day after DNS Firewall reads them from the look-back window. Observed domains can include domains that a threat protection rule blocked, and the response doesn't say which rule blocked a domain, so review them before you allow them. Place rules that block known threats before the AutoAllowlist rule in each VPC's rule evaluation order, so that an allowed domain can't bypass them.<br>- `ALLOWED` - DNS Firewall allowed queries for the domain, whether or not the domain is in the rule's managed domain list. A domain that you approve with the `ADD` operation of UpdateFirewallDomains is also listed as allowed. To get the domains in the managed domain list (the allowlist that the rule enforces), call ListFirewallRuleDomains with `FirewallDomainListId`. Names in the managed domain list end with a trailing period, and names returned for a status don't.<br>- `DENIED` - The domain was denied with the `DENY` operation of UpdateFirewallDomains, which also removes it from the managed domain list if it was there. A denied domain that is still queried and not blocked can move to `ALLOWED`. |
| `Last24HourRequests` | long | no |  | The number of DNS requests observed for this domain in the last 24 hours. |
| `TotalRequests` | long | no |  | The total number of DNS requests observed for this domain since it was first added, including the requests in the look-back window that seeded the rule. |
| `AddedTime` | string | no | length 20..40 | The date and time when the domain was first observed and added, in RFC 3339 format. |

### FirewallRuleDomainSortBy

- Kind: enum

| Value | Description |
|---|---|
| `TIME_ADDED` |  |
| `DAILY_TOTAL` |  |
| `TOTAL_REQUESTS` |  |

### FirewallRuleDomainSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### FirewallRuleGroup

- Kind: structure
- High-level information for a firewall rule group. A firewall rule group is a collection of rules that DNS Firewall uses to filter DNS network traffic for a VPC. To retrieve the rules for the rule group, call ListFirewallRules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID of the rule group. |
| `Arn` | string | no | length 1..255 | The ARN (Amazon Resource Name) of the rule group. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the rule group. |
| `RuleCount` | integer | no |  | The number of rules in the rule group. |
| `Status` | [FirewallRuleGroupStatus](shapes-1.md#firewallrulegroupstatus) | no |  | The status of the domain list. |
| `StatusMessage` | string | no | length 0..255 | Additional information about the status of the rule group, if available. |
| `OwnerId` | string | no | length 12..32 | The Amazon Web Services account ID for the account that created the rule group. When a rule group is shared with your account, this is the account that has shared the rule group with you. |
| `CreatorRequestId` | string | no | length 1..255 | A unique string defined by you to identify the request. This allows you to retry failed requests without the risk of running the operation twice. This can be any unique string, for example, a timestamp. |
| `ShareStatus` | [ShareStatus](shapes-1.md#sharestatus) | no |  | Whether the rule group is shared with other Amazon Web Services accounts, or was shared with the current account by another Amazon Web Services account. Sharing is configured through Resource Access Manager (RAM). |
| `CreationTime` | string | no | length 20..40 | The date and time that the rule group was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | string | no | length 20..40 | The date and time that the rule group was last modified, in Unix time format and Coordinated Universal Time (UTC). |

### FirewallRuleGroupAssociation

- Kind: structure
- An association between a firewall rule group and a VPC, which enables DNS filtering for the VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The identifier for the association. |
| `Arn` | string | no | length 1..255 | The Amazon Resource Name (ARN) of the firewall rule group association. |
| `FirewallRuleGroupId` | string | no | length 1..64 | The unique identifier of the firewall rule group. |
| `VpcId` | string | no | length 1..64 | The unique identifier of the VPC that is associated with the rule group. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the association. |
| `Priority` | integer | no |  | The setting that determines the processing order of the rule group among the rule groups that are associated with a single VPC. DNS Firewall filters VPC traffic starting from rule group with the lowest numeric priority setting. |
| `MutationProtection` | [MutationProtectionStatus](shapes-1.md#mutationprotectionstatus) | no |  | If enabled, this setting disallows modification or removal of the association, to help prevent against accidentally altering DNS firewall protections. |
| `ManagedOwnerName` | string | no | length 1..512 | The owner of the association, used only for associations that are not managed by you. If you use Firewall Manager to manage your DNS Firewalls, then this reports Firewall Manager as the managed owner. |
| `Status` | [FirewallRuleGroupAssociationStatus](shapes-1.md#firewallrulegroupassociationstatus) | no |  | The current status of the association. |
| `StatusMessage` | string | no | length 0..255 | Additional information about the status of the response, if available. |
| `CreatorRequestId` | string | no | length 1..255 | A unique string defined by you to identify the request. This allows you to retry failed requests without the risk of running the operation twice. This can be any unique string, for example, a timestamp. |
| `CreationTime` | string | no | length 20..40 | The date and time that the association was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | string | no | length 20..40 | The date and time that the association was last modified, in Unix time format and Coordinated Universal Time (UTC). |

### FirewallRuleGroupAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `DELETING` |  |
| `UPDATING` |  |

### FirewallRuleGroupMetadata

- Kind: structure
- Minimal high-level information for a firewall rule group. The action ListFirewallRuleGroups returns an array of these objects.<br>To retrieve full information for a firewall rule group, call GetFirewallRuleGroup and ListFirewallRules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID of the rule group. |
| `Arn` | string | no | length 1..255 | The ARN (Amazon Resource Name) of the rule group. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the rule group. |
| `OwnerId` | string | no | length 12..32 | The Amazon Web Services account ID for the account that created the rule group. When a rule group is shared with your account, this is the account that has shared the rule group with you. |
| `CreatorRequestId` | string | no | length 1..255 | A unique string defined by you to identify the request. This allows you to retry failed requests without the risk of running the operation twice. This can be any unique string, for example, a timestamp. |
| `ShareStatus` | [ShareStatus](shapes-1.md#sharestatus) | no |  | Whether the rule group is shared with other Amazon Web Services accounts, or was shared with the current account by another Amazon Web Services account. Sharing is configured through Resource Access Manager (RAM). |

### FirewallRuleGroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `DELETING` |  |
| `UPDATING` |  |

### FirewallRuleType

- Kind: structure
- The rule-type configuration for a DNS Firewall rule. `FirewallRuleType` is a tagged union — exactly one member must be set per rule, and the member determines what the rule matches against. This shape is mutually exclusive with the top-level `FirewallDomainListId` and `DnsThreatProtection` fields on CreateFirewallRule and UpdateFirewallRule.<br>Call ListFirewallRuleTypes to discover which rule-type variants and which values within each variant are available in your account and Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartnerThreatProtection` | [PartnerThreatProtectionConfig](shapes-1.md#partnerthreatprotectionconfig) | no |  | Configures the rule to match a third-party threat feed delivered through Amazon Web Services Marketplace. The calling account must hold an active subscription to the partner product named in `Partner`; if the subscription is missing or revoked, the rule is created with `Status` `CREATION_FAILED` and cannot be modified — only deleted. See PartnerThreatProtectionConfig. |
| `FirewallAdvancedContentCategory` | [FirewallAdvancedContentCategoryConfig](shapes-1.md#firewalladvancedcontentcategoryconfig) | no |  | Configures the rule to match an Amazon Web Services-managed content category (for example, `VIOLENCE_AND_HATE_SPEECH`). See FirewallAdvancedContentCategoryConfig. |
| `FirewallAdvancedThreatCategory` | [FirewallAdvancedThreatCategoryConfig](shapes-1.md#firewalladvancedthreatcategoryconfig) | no |  | Configures the rule to match an Amazon Web Services-managed advanced threat category (for example, `PHISHING`). See FirewallAdvancedThreatCategoryConfig. |
| `DnsThreatProtection` | [DnsThreatProtectionRuleTypeConfig](shapes-1.md#dnsthreatprotectionruletypeconfig) | no |  | Configures the rule to match a built-in DNS Firewall Advanced threat detector — `DGA`, `DNS_TUNNELING`, or `DICTIONARY_DGA`. See DnsThreatProtectionRuleTypeConfig. |
| `AutoAllowlist` | [AutoAllowlistConfig](shapes-1.md#autoallowlistconfig) | no |  | Configures the rule as an AutoAllowlist rule, which observes the DNS traffic of the VPCs that use the rule group, through a rule group association or a Route 53 Profile, so that you can review the domains and allow them. See AutoAllowlistConfig. |

### FirewallRuleTypeDefinition

- Kind: structure
- The definition of an available rule type that can be used in DNS Firewall rules. This is returned by ListFirewallRuleTypes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleType` | string | no | length 0..128 | The category or class of the rule type, such as `FirewallAdvancedContentCategory` or `FirewallAdvancedThreatCategory`. |
| `Value` | string | no | length 0..128 | The specific identifier within the rule type category, such as `VIOLENCE_AND_HATE_SPEECH` or `PHISHING`. |
| `DisplayName` | string | no | length 0..256 | The display name of the rule type. |
| `Description` | string | no | length 0..1024 | A description of the rule type. |
| `SubscriptionInfo` | [SubscriptionInfo](shapes-1.md#subscriptioninfo) | no |  | For rule types that require an external subscription (today, only the `PartnerThreatProtection` variant), describes the Amazon Web Services Marketplace product that backs the rule type. Absent for rule types that are managed by Amazon Web Services and do not require a separate subscription. See SubscriptionInfo. |

### InternalServiceErrorException

- Kind: structure (error, client)
- We encountered an unknown error. Try again in a few minutes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client)
- The value that you specified for `NextToken` in a `List` request isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client)
- One or more parameters in this request are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `FieldName` | string | no |  | For an `InvalidParameterException` error, the name of the parameter that's invalid. |

### InvalidPolicyDocument

- Kind: structure (error, client)
- The specified Resolver rule policy is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client)
- The request is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTagException

- Kind: structure (error, client)
- The specified tag is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IpAddressRequest

- Kind: structure
- In a [CreateResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_CreateResolverEndpoint.html) request, the IP address that DNS queries originate from (for outbound endpoints) or that you forward DNS queries to (for inbound endpoints). `IpAddressRequest` also includes the ID of the subnet that contains the IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | yes | length 1..32 | The ID of the subnet that contains the IP address.<br>We recommend using [VPC Resolver on Outposts](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/outpost-resolver-getting-started.html) to create endpoints on Outposts Racks.<br>Important:<br>Outposts subnets with [Local Network Interface (LNI)](https://docs.aws.amazon.com/outposts/latest/server-userguide/local-network-interface.html) enabled are not compatible with Route 53 Resolver endpoints. If you enable LNI on a subnet that contains Route 53 Resolver endpoint elastic network interfaces (ENIs), those ENIs will stop functioning. For more information, see [Subnet compatibility for Resolver endpoints](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/best-practices-resolver.html#best-practices-resolver-subnet-compatibility) in the Amazon Route 53 Developer Guide. |
| `Ip` | string | no | length 7..36 | The IPv4 address that you want to use for DNS queries. |
| `Ipv6` | string | no | length 7..39 | The IPv6 address that you want to use for DNS queries. |

### IpAddressResponse

- Kind: structure
- In the response to a [GetResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverEndpoint.html) request, information about the IP addresses that the Resolver endpoint uses for DNS queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpId` | string | no | length 1..64 | The ID of one IP address. |
| `SubnetId` | string | no | length 1..32 | The ID of one subnet. |
| `Ip` | string | no | length 7..36 | One IPv4 address that the Resolver endpoint uses for DNS queries. |
| `Ipv6` | string | no | length 7..39 | One IPv6 address that the Resolver endpoint uses for DNS queries. |
| `Status` | [IpAddressStatus](shapes-1.md#ipaddressstatus) | no |  | A status code that gives the current status of the request. |
| `StatusMessage` | string | no | length 0..255 | A message that provides additional information about the status of the request. |
| `CreationTime` | string | no | length 20..40 | The date and time that the IP address was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | string | no | length 20..40 | The date and time that the IP address was last modified, in Unix time format and Coordinated Universal Time (UTC). |

### IpAddressStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `FAILED_CREATION` |  |
| `FAILED_CREATION_INSUFFICIENT_EC2_CAPACITY_IN_OUTPOST` |  |
| `ATTACHING` |  |
| `ATTACHED` |  |
| `REMAP_DETACHING` |  |
| `REMAP_ATTACHING` |  |
| `DETACHING` |  |
| `FAILED_RESOURCE_GONE` |  |
| `DELETING` |  |
| `DELETE_FAILED_FAS_EXPIRED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `ISOLATED` |  |

### IpAddressUpdate

- Kind: structure
- In an [UpdateResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_UpdateResolverEndpoint.html) request, information about an IP address to update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpId` | string | no | length 1..64 | Only when removing an IP address from a Resolver endpoint: The ID of the IP address that you want to remove. To get this ID, use [GetResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverEndpoint.html). |
| `SubnetId` | string | no | length 1..32 | The ID of the subnet that includes the IP address that you want to update. To get this ID, use [GetResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverEndpoint.html).<br>We recommend using [VPC Resolver on Outposts](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/outpost-resolver-getting-started.html) to create endpoints on Outposts Racks.<br>Important:<br>Outposts subnets with [Local Network Interface (LNI)](https://docs.aws.amazon.com/outposts/latest/server-userguide/local-network-interface.html) enabled are not compatible with Route 53 Resolver endpoints. If you enable LNI on a subnet that contains Route 53 Resolver endpoint elastic network interfaces (ENIs), those ENIs will stop functioning. For more information, see [Subnet compatibility for Resolver endpoints](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/best-practices-resolver.html#best-practices-resolver-subnet-compatibility) in the Amazon Route 53 Developer Guide. |
| `Ip` | string | no | length 7..36 | The new IPv4 address. |
| `Ipv6` | string | no | length 7..39 | The new IPv6 address. |

### LimitExceededException

- Kind: structure (error, client)
- The request caused one or more limits to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | string | no |  | For a `LimitExceededException` error, the type of resource that exceeded the current limit. |

### ListFirewallRuleDomainsQueryOptions

- Kind: structure
- Optional filters and sort order for ListFirewallRuleDomains.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainStatus` | [FirewallDomainStatusFilter](shapes-1.md#firewalldomainstatusfilter) | no |  | Filters the returned domains by review status. Valid values:<br>- `OBSERVED` - DNS Firewall saw the domain in the VPCs' DNS traffic and listed it for your review. The look-back window seeds the initial observed domains. After that, a domain becomes observed when any DNS Firewall rule blocks a query for it from a VPC that uses the rule group, including rules in other rule groups, or when you remove it from the managed domain list with `REMOVE`. An observed domain can already be on the managed domain list, for example when a rule that is evaluated before the AutoAllowlist rule blocks it. An `ADD` request fails as a whole if any of its domains is already on the list, so check the list first by calling ListFirewallRuleDomains with `FirewallDomainListId`. The managed domain list returns each domain name with a trailing period (for example, `example.com.`), and the observed, allowed, and denied domains are returned without one (`example.com`), so remove the trailing period before you compare them. DNS Firewall keeps up to 10,000 domains in each status for a rule. While a status is full, a newly blocked domain might not be listed. Allowing or denying observed domains makes room, and so do observed domains that stop being queried. To find blocked domains that aren't listed, check your Resolver query logs. For more information, see [Considerations for Automated Allowlists](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/firewall-advanced-automated-allowlists.html#firewall-advanced-automated-allowlists-considerations) in the Amazon Route 53 Developer Guide. To keep observing new domains, place a rule that blocks the domains you haven't approved after the AutoAllowlist rule. Domains from the look-back period that keep being queried and aren't blocked move to `ALLOWED` about a day after DNS Firewall reads them from the look-back window. Observed domains can include domains that a threat protection rule blocked, and the response doesn't say which rule blocked a domain, so review them before you allow them. Place rules that block known threats before the AutoAllowlist rule in each VPC's rule evaluation order, so that an allowed domain can't bypass them.<br>- `ALLOWED` - DNS Firewall allowed queries for the domain, whether or not the domain is in the rule's managed domain list. A domain that you approve with the `ADD` operation of UpdateFirewallDomains is also listed as allowed. To get the domains in the managed domain list (the allowlist that the rule enforces), call ListFirewallRuleDomains with `FirewallDomainListId`. Names in the managed domain list end with a trailing period, and names returned for a status don't.<br>- `DENIED` - The domain was denied with the `DENY` operation of UpdateFirewallDomains, which also removes it from the managed domain list if it was there. A denied domain that is still queried and not blocked can move to `ALLOWED`.<br>If you don't specify a value, the operation returns `OBSERVED` domains. |
| `SortBy` | [FirewallRuleDomainSortBy](shapes-1.md#firewallruledomainsortby) | no |  | The attribute to sort the returned domains by. Valid values:<br>- `TIME_ADDED` - The `AddedTime` of the domain.<br>- `DAILY_TOTAL` - The `Last24HourRequests` count.<br>- `TOTAL_REQUESTS` - The `TotalRequests` count.<br>If you don't specify a value, the operation sorts by `TIME_ADDED`. |
| `SortOrder` | [FirewallRuleDomainSortOrder](shapes-1.md#firewallruledomainsortorder) | no |  | The sort direction: `ASC` for ascending or `DESC` for descending. If you don't specify a value, the operation sorts in descending order. |
| `DomainNameFilter` | string | no | length 1..255 | Returns only the domains whose name contains this substring. |

### MutationProtectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### OutpostResolver

- Kind: structure
- A complex type that contains settings for an existing Resolver on an Outpost.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..255 | The ARN (Amazon Resource Name) for the Resolver on an Outpost. |
| `CreationTime` | string | no | length 20..40 | The date and time that the Outpost Resolver was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | string | no | length 20..40 | The date and time that the Outpost Resolver was modified, in Unix time format and Coordinated Universal Time (UTC). |
| `CreatorRequestId` | string | no | length 1..255 | A unique string that identifies the request that created the Resolver endpoint. The `CreatorRequestId` allows failed requests to be retried without the risk of running the operation twice. |
| `Id` | string | no | length 1..64 | The ID of the Resolver on Outpost. |
| `InstanceCount` | integer | no |  | Amazon EC2 instance count for the Resolver on the Outpost. |
| `PreferredInstanceType` | string | no | length 1..255 | The Amazon EC2 instance type. |
| `Name` | string | no | length 1..255 | Name of the Resolver. |
| `Status` | [OutpostResolverStatus](shapes-1.md#outpostresolverstatus) | no |  | Status of the Resolver. |
| `StatusMessage` | string | no | length 0..4096 | A detailed description of the Resolver. |
| `OutpostArn` | string | no | length 1..255; pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | The ARN (Amazon Resource Name) for the Outpost. |

### OutpostResolverStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `OPERATIONAL` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `ACTION_NEEDED` |  |
| `FAILED_CREATION` |  |
| `FAILED_DELETION` |  |

### PartnerThreatProtectionConfig

- Kind: structure
- The configuration for a partner threat-protection rule. To enumerate the partners available in your account, call ListFirewallRuleTypes with `RuleType` set to `PartnerThreatProtection` — each returned FirewallRuleTypeDefinition includes a SubscriptionInfo identifying the Amazon Web Services Marketplace product that backs it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Partner` | string | yes | length 1..128 | The identifier of the partner threat-protection product, exactly as returned in the `Value` field of a FirewallRuleTypeDefinition with `RuleType` set to `PartnerThreatProtection`. The calling account must hold an active Amazon Web Services Marketplace subscription to this product. |

### Protocol

- Kind: enum

| Value | Description |
|---|---|
| `DoH` |  |
| `Do53` |  |
| `DoH-FIPS` |  |

### ResolverAutodefinedReverseStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `DISABLED` |  |
| `UPDATING_TO_USE_LOCAL_RESOURCE_SETTING` |  |
| `USE_LOCAL_RESOURCE_SETTING` |  |

### ResolverConfig

- Kind: structure
- A complex type that contains information about a Resolver configuration for a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | ID for the Resolver configuration. |
| `ResourceId` | string | no | length 1..64 | The ID of the Amazon Virtual Private Cloud VPC or a Route 53 Profile that you're configuring Resolver for. |
| `OwnerId` | string | no | length 12..32 | The owner account ID of the Amazon Virtual Private Cloud VPC. |
| `AutodefinedReverse` | [ResolverAutodefinedReverseStatus](shapes-1.md#resolverautodefinedreversestatus) | no |  | The status of whether or not the Resolver will create autodefined rules for reverse DNS lookups. This is enabled by default. The status can be one of following:<br>- ENABLING: Autodefined rules for reverse DNS lookups are being enabled but are not complete.<br>- ENABLED: Autodefined rules for reverse DNS lookups are enabled.<br>- DISABLING: Autodefined rules for reverse DNS lookups are being disabled but are not complete.<br>- DISABLED: Autodefined rules for reverse DNS lookups are disabled. |

### ResolverDNSSECValidationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `DISABLED` |  |
| `UPDATING_TO_USE_LOCAL_RESOURCE_SETTING` |  |
| `USE_LOCAL_RESOURCE_SETTING` |  |

### ResolverDnssecConfig

- Kind: structure
- A complex type that contains information about a configuration for DNSSEC validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID for a configuration for DNSSEC validation. |
| `OwnerId` | string | no | length 12..32 | The owner account ID of the virtual private cloud (VPC) for a configuration for DNSSEC validation. |
| `ResourceId` | string | no | length 1..64 | The ID of the virtual private cloud (VPC) that you're configuring the DNSSEC validation status for. |
| `ValidationStatus` | [ResolverDNSSECValidationStatus](shapes-1.md#resolverdnssecvalidationstatus) | no |  | The validation status for a DNSSEC configuration. The status can be one of the following:<br>- ENABLING: DNSSEC validation is being enabled but is not complete.<br>- ENABLED: DNSSEC validation is enabled.<br>- DISABLING: DNSSEC validation is being disabled but is not complete.<br>- DISABLED DNSSEC validation is disabled. |

### ResolverEndpoint

- Kind: structure
- In the response to a [CreateResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_CreateResolverEndpoint.html), [DeleteResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_DeleteResolverEndpoint.html), [GetResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverEndpoint.html), Updates the name, or ResolverEndpointType for an endpoint, or [UpdateResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_UpdateResolverEndpoint.html) request, a complex type that contains settings for an existing inbound or outbound Resolver endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID of the Resolver endpoint. |
| `CreatorRequestId` | string | no | length 1..255 | A unique string that identifies the request that created the Resolver endpoint. The `CreatorRequestId` allows failed requests to be retried without the risk of running the operation twice. |
| `Arn` | string | no | length 1..255 | The ARN (Amazon Resource Name) for the Resolver endpoint. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name that you assigned to the Resolver endpoint when you submitted a [CreateResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_CreateResolverEndpoint.html) request. |
| `SecurityGroupIds` | list<string> | no |  | The ID of one or more security groups that control access to this VPC. The security group must include one or more inbound rules (for inbound endpoints) or outbound rules (for outbound endpoints). Inbound and outbound rules must allow TCP and UDP access. For inbound access, open port 53. For outbound access, open the port that you're using for DNS queries on your network. |
| `Direction` | [ResolverEndpointDirection](shapes-1.md#resolverendpointdirection) | no |  | Indicates whether the Resolver endpoint allows inbound or outbound DNS queries:<br>- `INBOUND`: allows DNS queries to your VPC from your network<br>- `OUTBOUND`: allows DNS queries from your VPC to your network<br>- `INBOUND_DELEGATION`: Resolver delegates queries to Route 53 private hosted zones from your network. |
| `IpAddressCount` | integer | no |  | The number of IP addresses that the Resolver endpoint can use for DNS queries. |
| `HostVPCId` | string | no | length 1..64 | The ID of the VPC that you want to create the Resolver endpoint in. |
| `Status` | [ResolverEndpointStatus](shapes-1.md#resolverendpointstatus) | no |  | A code that specifies the current status of the Resolver endpoint. Valid values include the following:<br>- `CREATING`: Resolver is creating and configuring one or more Amazon VPC network interfaces for this endpoint.<br>- `OPERATIONAL`: The Amazon VPC network interfaces for this endpoint are correctly configured and able to pass inbound or outbound DNS queries between your network and Resolver.<br>- `UPDATING`: Resolver is associating or disassociating one or more network interfaces with this endpoint.<br>- `AUTO_RECOVERING`: Resolver is trying to recover one or more of the network interfaces that are associated with this endpoint. During the recovery process, the endpoint functions with limited capacity because of the limit on the number of DNS queries per IP address (per network interface). For the current limit, see [Limits on Route 53 Resolver](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html#limits-api-entities-resolver).<br>- `ACTION_NEEDED`: This endpoint is unhealthy, and Resolver can't automatically recover it. To resolve the problem, we recommend that you check each IP address that you associated with the endpoint. For each IP address that isn't available, add another IP address and then delete the IP address that isn't available. (An endpoint must always include at least two IP addresses.) A status of `ACTION_NEEDED` can have a variety of causes. Here are two common causes:<br>- One or more of the network interfaces that are associated with the endpoint were deleted using Amazon VPC.<br>- The network interface couldn't be created for some reason that's outside the control of Resolver.<br>- `DELETING`: Resolver is deleting this endpoint and the associated network interfaces. |
| `StatusMessage` | string | no | length 0..255 | A detailed description of the status of the Resolver endpoint. |
| `CreationTime` | string | no | length 20..40 | The date and time that the endpoint was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | string | no | length 20..40 | The date and time that the endpoint was last modified, in Unix time format and Coordinated Universal Time (UTC). |
| `OutpostArn` | string | no | length 1..255; pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | The ARN (Amazon Resource Name) for the Outpost. |
| `PreferredInstanceType` | string | no | length 1..255 | The Amazon EC2 instance type. |
| `ResolverEndpointType` | [ResolverEndpointType](shapes-1.md#resolverendpointtype) | no |  | The Resolver endpoint IP address type. |
| `Protocols` | list<[Protocol](shapes-1.md#protocol)> | no | length 1..2 | Protocols used for the endpoint. DoH-FIPS is applicable for a default inbound endpoints only.<br>For an inbound endpoint you can apply the protocols as follows:<br>- Do53 and DoH in combination.<br>- Do53 and DoH-FIPS in combination.<br>- Do53 alone.<br>- DoH alone.<br>- DoH-FIPS alone.<br>- None, which is treated as Do53.<br>For a delegation inbound endpoint you can use Do53 only.<br>For an outbound endpoint you can apply the protocols as follows:<br>- Do53 and DoH in combination.<br>- Do53 alone.<br>- DoH alone.<br>- None, which is treated as Do53. |
| `RniEnhancedMetricsEnabled` | boolean | no |  | Indicates whether RNI enhanced metrics are enabled for the Resolver endpoint. When enabled, one-minute granular metrics are published in CloudWatch for each RNI associated with this endpoint. When disabled, these metrics are not published. |
| `TargetNameServerMetricsEnabled` | boolean | no |  | Indicates whether target name server metrics are enabled for the outbound Resolver endpoint. When enabled, one-minute granular metrics are published in CloudWatch for each target name server associated with this endpoint. When disabled, these metrics are not published. This feature is not supported for inbound Resolver endpoint. |
| `Dns64Enabled` | boolean | no |  | Indicates whether DNS64 is enabled for the inbound Resolver endpoint. When `true`, Route 53 Resolver synthesizes AAAA (IPv6) records for IPv4-only services by prepending the `64:ff9b::/96` prefix to the IPv4 address. |
| `Ipv6InternetAccessEnabled` | boolean | no |  | Indicates whether IPv6 internet access is enabled for the outbound Resolver endpoint. When `true`, the endpoint elastic network interfaces (ENIs) can forward DNS queries to public IPv6 targets through an internet gateway. |

### ResolverEndpointDirection

- Kind: enum

| Value | Description |
|---|---|
| `INBOUND` |  |
| `OUTBOUND` |  |
| `INBOUND_DELEGATION` |  |

### ResolverEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `OPERATIONAL` |  |
| `UPDATING` |  |
| `AUTO_RECOVERING` |  |
| `ACTION_NEEDED` |  |
| `DELETING` |  |

### ResolverEndpointType

- Kind: enum

| Value | Description |
|---|---|
| `IPV6` |  |
| `IPV4` |  |
| `DUALSTACK` |  |

### ResolverQueryLogConfig

- Kind: structure
- In the response to a [CreateResolverQueryLogConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_CreateResolverQueryLogConfig.html), [DeleteResolverQueryLogConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_DeleteResolverQueryLogConfig.html), [GetResolverQueryLogConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverQueryLogConfig.html), or [ListResolverQueryLogConfigs](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverQueryLogConfigs.html) request, a complex type that contains settings for one query logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID for the query logging configuration. |
| `OwnerId` | string | no | length 12..32 | The Amazon Web Services account ID for the account that created the query logging configuration. |
| `Status` | [ResolverQueryLogConfigStatus](shapes-1.md#resolverquerylogconfigstatus) | no |  | The status of the specified query logging configuration. Valid values include the following:<br>- `CREATING`: Resolver is creating the query logging configuration.<br>- `CREATED`: The query logging configuration was successfully created. Resolver is logging queries that originate in the specified VPC.<br>- `DELETING`: Resolver is deleting this query logging configuration.<br>- `FAILED`: Resolver can't deliver logs to the location that is specified in the query logging configuration. Here are two common causes:<br>- The specified destination (for example, an Amazon S3 bucket) was deleted.<br>- Permissions don't allow sending logs to the destination. |
| `ShareStatus` | [ShareStatus](shapes-1.md#sharestatus) | no |  | An indication of whether the query logging configuration is shared with other Amazon Web Services accounts, or was shared with the current account by another Amazon Web Services account. Sharing is configured through Resource Access Manager (RAM). |
| `AssociationCount` | integer | no | model default `0` | The number of VPCs that are associated with the query logging configuration. |
| `Arn` | string | no | length 1..255 | The ARN for the query logging configuration. |
| `Name` | string | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the query logging configuration. |
| `DestinationArn` | string | no | length 1..600 | The ARN of the resource that you want Resolver to send query logs: an Amazon S3 bucket, a CloudWatch Logs log group, or a Kinesis Data Firehose delivery stream. |
| `CreatorRequestId` | string | no | length 1..255 | A unique string that identifies the request that created the query logging configuration. The `CreatorRequestId` allows failed requests to be retried without the risk of running the operation twice. |
| `CreationTime` | string | no | length 20..40 | The date and time that the query logging configuration was created, in Unix time format and Coordinated Universal Time (UTC). |

### ResolverQueryLogConfigAssociation

- Kind: structure
- In the response to an [AssociateResolverQueryLogConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_AssociateResolverQueryLogConfig.html), [DisassociateResolverQueryLogConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_DisassociateResolverQueryLogConfig.html), [GetResolverQueryLogConfigAssociation](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverQueryLogConfigAssociation.html), or [ListResolverQueryLogConfigAssociations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverQueryLogConfigAssociations.html), request, a complex type that contains settings for a specified association between an Amazon VPC and a query logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID of the query logging association. |
| `ResolverQueryLogConfigId` | string | no | length 1..64 | The ID of the query logging configuration that a VPC is associated with. |
| `ResourceId` | string | no | length 1..64 | The ID of the Amazon VPC that is associated with the query logging configuration. |
| `Status` | [ResolverQueryLogConfigAssociationStatus](shapes-1.md#resolverquerylogconfigassociationstatus) | no |  | The status of the specified query logging association. Valid values include the following:<br>- `CREATING`: Resolver is creating an association between an Amazon VPC and a query logging configuration.<br>- `ACTIVE`: The association between an Amazon VPC and a query logging configuration was successfully created. Resolver is logging queries that originate in the specified VPC.<br>- `DELETING`: Resolver is deleting this query logging association.<br>- `FAILED`: Resolver either couldn't create or couldn't delete the query logging association. |
| `Error` | [ResolverQueryLogConfigAssociationError](shapes-1.md#resolverquerylogconfigassociationerror) | no |  | If the value of `Status` is `FAILED`, the value of `Error` indicates the cause:<br>- `DESTINATION_NOT_FOUND`: The specified destination (for example, an Amazon S3 bucket) was deleted.<br>- `ACCESS_DENIED`: Permissions don't allow sending logs to the destination.<br>If the value of `Status` is a value other than `FAILED`, `Error` is null. |
| `ErrorMessage` | string | no |  | Contains additional information about the error. If the value or `Error` is null, the value of `ErrorMessage` also is null. |
| `CreationTime` | string | no | length 20..40 | The date and time that the VPC was associated with the query logging configuration, in Unix time format and Coordinated Universal Time (UTC). |

### ResolverQueryLogConfigAssociationError

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `DESTINATION_NOT_FOUND` |  |
| `ACCESS_DENIED` |  |
| `INTERNAL_SERVICE_ERROR` |  |

### ResolverQueryLogConfigAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `ACTION_NEEDED` |  |
| `DELETING` |  |
| `FAILED` |  |

### ResolverQueryLogConfigStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |
| `FAILED` |  |

### ResolverRule

- Kind: structure
- For queries that originate in your VPC, detailed information about a Resolver rule, which specifies how to route DNS queries out of the VPC. The `ResolverRule` parameter appears in the response to a [CreateResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_CreateResolverRule.html), [DeleteResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_DeleteResolverRule.html), [GetResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverRule.html), [ListResolverRules](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRules.html), or [UpdateResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_UpdateResolverRule.html) request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID that Resolver assigned to the Resolver rule when you created it. |
| `CreatorRequestId` | string | no | length 1..255 | A unique string that you specified when you created the Resolver rule. `CreatorRequestId` identifies the request and allows failed requests to be retried without the risk of running the operation twice. |
| `Arn` | string | no | length 1..255 | The ARN (Amazon Resource Name) for the Resolver rule specified by `Id`. |
| `DomainName` | string | no | length 1..256 | DNS queries for this domain name are forwarded to the IP addresses that are specified in `TargetIps`. If a query matches multiple Resolver rules (example.com and www.example.com), the query is routed using the Resolver rule that contains the most specific domain name (www.example.com). |
| `Status` | [ResolverRuleStatus](shapes-1.md#resolverrulestatus) | no |  | A code that specifies the current status of the Resolver rule. |
| `StatusMessage` | string | no | length 0..255 | A detailed description of the status of a Resolver rule. |
| `RuleType` | [RuleTypeOption](shapes-1.md#ruletypeoption) | no |  | When you want to forward DNS queries for specified domain name to resolvers on your network, specify `FORWARD` or `DELEGATE`. If a query matches multiple Resolver rules (example.com and www.example.com), outbound DNS queries are routed using the Resolver rule that contains the most specific domain name (www.example.com).<br>When you have a forwarding rule to forward DNS queries for a domain to your network and you want Resolver to process queries for a subdomain of that domain, specify `SYSTEM`.<br>For example, to forward DNS queries for example.com to resolvers on your network, you create a rule and specify `FORWARD` for `RuleType`. To then have Resolver process queries for apex.example.com, you create a rule and specify `SYSTEM` for `RuleType`.<br>Currently, only Resolver can create rules that have a value of `RECURSIVE` for `RuleType`. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name for the Resolver rule, which you specified when you created the Resolver rule.<br>The name can be up to 64 characters long and can contain letters (a-z, A-Z), numbers (0-9), hyphens (-), underscores (\_), and spaces. The name cannot consist of only numbers. |
| `TargetIps` | list<[TargetAddress](shapes-1.md#targetaddress)> | no | length 1.. | An array that contains the IP addresses and ports that an outbound endpoint forwards DNS queries to. Typically, these are the IP addresses of DNS resolvers on your network. |
| `ResolverEndpointId` | string | no | length 1..64 | The ID of the endpoint that the rule is associated with. |
| `OwnerId` | string | no | length 12..32 | When a rule is shared with another Amazon Web Services account, the account ID of the account that the rule is shared with. |
| `ShareStatus` | [ShareStatus](shapes-1.md#sharestatus) | no |  | Whether the rule is shared and, if so, whether the current account is sharing the rule with another account, or another account is sharing the rule with the current account. |
| `CreationTime` | string | no | length 20..40 | The date and time that the Resolver rule was created, in Unix time format and Coordinated Universal Time (UTC). |
| `ModificationTime` | string | no | length 20..40 | The date and time that the Resolver rule was last updated, in Unix time format and Coordinated Universal Time (UTC). |
| `DelegationRecord` | string | no | length 1..256 | DNS queries with delegation records that point to this domain name are forwarded to resolvers on your network. |

### ResolverRuleAssociation

- Kind: structure
- In the response to an [AssociateResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_AssociateResolverRule.html), [DisassociateResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_DisassociateResolverRule.html), or [ListResolverRuleAssociations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRuleAssociations.html) request, provides information about an association between a Resolver rule and a VPC. The association determines which DNS queries that originate in the VPC are forwarded to your network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..64 | The ID of the association between a Resolver rule and a VPC. Resolver assigns this value when you submit an [AssociateResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_AssociateResolverRule.html) request. |
| `ResolverRuleId` | string | no | length 1..64 | The ID of the Resolver rule that you associated with the VPC that is specified by `VPCId`. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of an association between a Resolver rule and a VPC.<br>The name can be up to 64 characters long and can contain letters (a-z, A-Z), numbers (0-9), hyphens (-), underscores (\_), and spaces. The name cannot consist of only numbers. |
| `VPCId` | string | no | length 1..64 | The ID of the VPC that you associated the Resolver rule with. |
| `Status` | [ResolverRuleAssociationStatus](shapes-1.md#resolverruleassociationstatus) | no |  | A code that specifies the current status of the association between a Resolver rule and a VPC. |
| `StatusMessage` | string | no | length 0..255 | A detailed description of the status of the association between a Resolver rule and a VPC. |

### ResolverRuleAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `COMPLETE` |  |
| `DELETING` |  |
| `FAILED` |  |
| `OVERRIDDEN` |  |

### ResolverRuleConfig

- Kind: structure
- In an [UpdateResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_UpdateResolverRule.html) request, information about the changes that you want to make.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The new name for the Resolver rule. The name that you specify appears in the Resolver dashboard in the Route 53 console.<br>The name can be up to 64 characters long and can contain letters (a-z, A-Z), numbers (0-9), hyphens (-), underscores (\_), and spaces. The name cannot consist of only numbers. |
| `TargetIps` | list<[TargetAddress](shapes-1.md#targetaddress)> | no | length 1.. | For DNS queries that originate in your VPC, the new IP addresses that you want to route outbound DNS queries to. |
| `ResolverEndpointId` | string | no | length 1..64 | The ID of the new outbound Resolver endpoint that you want to use to route DNS queries to the IP addresses that you specify in `TargetIps`. |

### ResolverRuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `DELETING` |  |
| `UPDATING` |  |
| `FAILED` |  |

### ResourceExistsException

- Kind: structure (error, client)
- The resource that you tried to create already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | string | no |  | For a `ResourceExistsException` error, the type of resource that the error applies to. |

### ResourceInUseException

- Kind: structure (error, client)
- The resource that you tried to update or delete is currently in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | string | no |  | For a `ResourceInUseException` error, the type of resource that is currently in use. |

### ResourceNotFoundException

- Kind: structure (error, client)
- The specified resource doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | string | no |  | For a `ResourceNotFoundException` error, the type of resource that doesn't exist. |

### ResourceUnavailableException

- Kind: structure (error, client)
- The specified resource isn't available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | string | no |  | For a `ResourceUnavailableException` error, the type of resource that isn't available. |

### RuleTypeOption

- Kind: enum

| Value | Description |
|---|---|
| `FORWARD` |  |
| `SYSTEM` |  |
| `RECURSIVE` |  |
| `DELEGATE` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client)
- Fulfilling the request would cause one or more quotas to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ShareStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_SHARED` |  |
| `SHARED_WITH_ME` |  |
| `SHARED_BY_ME` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### SubscriptionInfo

- Kind: structure
- Identifies the Amazon Web Services Marketplace product that backs a partner-managed rule type. Returned as part of FirewallRuleTypeDefinition when the rule type variant requires an active customer subscription to the named product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VendorName` | string | no | length 0..256 | The name of the Amazon Web Services Marketplace seller (vendor) that publishes the partner threat-protection product (for example, `Palo Alto Networks`). |
| `ProductId` | string | no | length 0..256 | The Amazon Web Services Marketplace product identifier of the partner threat-protection product. Use this value to verify or manage the calling account's subscription in Amazon Web Services Marketplace. |

### Tag

- Kind: structure
- One tag that you want to add to the specified resource. A tag consists of a `Key` (a name for the tag) and a `Value`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The name for the tag. For example, if you want to associate Resolver resources with the account IDs of your customers for billing purposes, the value of `Key` might be `account-id`. |
| `Value` | string | yes | length 0..256 | The value for the tag. For example, if `Key` is `account-id`, then `Value` might be the ID of the customer account that you're creating the resource for. |

### TargetAddress

- Kind: structure
- In a [CreateResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_CreateResolverRule.html) request, an array of the IPs that you want to forward DNS queries to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ip` | string | no | length 7..36 | One IPv4 address that you want to forward DNS queries to. |
| `Port` | integer | no | range 0..65535 | The port at `Ip` that you want to forward DNS queries to. |
| `Ipv6` | string | no | length 7..39 | One IPv6 address that you want to forward DNS queries to. |
| `Protocol` | [Protocol](shapes-1.md#protocol) | no |  | The protocols for the target address. The protocol you choose needs to be supported by the outbound endpoint of the Resolver rule. |
| `ServerNameIndication` | string | no | length 0..255 | The Server Name Indication of the DoH server that you want to forward queries to. This is only used if the Protocol of the `TargetAddress` is `DoH`. |

### ThrottlingException

- Kind: structure (error, client)
- The request was throttled. Try again in a few minutes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnknownResourceException

- Kind: structure (error, client)
- The specified resource doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UpdateFirewallRuleEntry

- Kind: structure
- The details for updating a single firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group for the rule. |
| `FirewallDomainListId` | string | no | length 1..64 | The ID of the domain list to use in the rule. This setting is mutually exclusive with `DnsThreatProtection` and `FirewallRuleType`. |
| `FirewallThreatProtectionId` | string | no | length 1..64 | The ID of the DNS Firewall Advanced rule. |
| `Priority` | integer | no |  | The setting that determines the processing order of the rule in the rule group. DNS Firewall processes the rules in a rule group by order of priority, starting from the lowest setting. |
| `Action` | [Action](shapes-1.md#action) | no |  | The action that DNS Firewall should take on a DNS query when it matches one of the domains in the rule's domain list, or a threat in a DNS Firewall Advanced rule:<br>- `ALLOW` - Permit the request to go through. Not available for DNS Firewall Advanced rules.<br>- `ALERT` - Permit the request and send metrics and logs to CloudWatch.<br>- `BLOCK` - Disallow the request. This option requires additional details in the rule's `BlockResponse`. |
| `BlockResponse` | [BlockResponse](shapes-1.md#blockresponse) | no |  | The way that you want DNS Firewall to block the request, used with the rule action setting `BLOCK`.<br>- `NODATA` - Respond indicating that the query was successful, but no response is available for it.<br>- `NXDOMAIN` - Respond indicating that the domain name that's in the query doesn't exist.<br>- `OVERRIDE` - Provide a custom override in the response. This option requires custom handling details in the rule's `BlockOverride*` settings. |
| `BlockOverrideDomain` | string | no | length 1..255 | The custom DNS record to send back in response to the query. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `BlockOverrideDnsType` | [BlockOverrideDnsType](shapes-1.md#blockoverridednstype) | no |  | The DNS record's type. This determines the format of the record value that you provided in `BlockOverrideDomain`. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `BlockOverrideTtl` | integer | no | range 0..604800 | The recommended amount of time, in seconds, for the DNS resolver or web browser to cache the provided override record. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`.<br>This setting is required if the `BlockResponse` setting is `OVERRIDE`. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the rule. |
| `FirewallDomainRedirectionAction` | [FirewallDomainRedirectionAction](shapes-1.md#firewalldomainredirectionaction) | no |  | How you want the rule to evaluate DNS redirection in the DNS redirection chain, such as CNAME or DNAME.<br>`INSPECT_REDIRECTION_DOMAIN`: (Default) inspects all domains in the redirection chain. The individual domains in the redirection chain must be added to the domain list.<br>`TRUST_REDIRECTION_DOMAIN`: Inspects only the first domain in the redirection chain. You don't need to add the subsequent domains in the redirection list to the domain list.<br>You can't set this value on an AutoAllowlist rule, which always inspects the redirection chain. |
| `Qtype` | string | no | length 1..16 | The DNS query type you want the rule to evaluate. Allowed values are:<br>- A: Returns an IPv4 address.<br>- AAAA: Returns an IPv6 address.<br>- CAA: Restricts CAs that can create SSL/TLS certifications for the domain.<br>- CNAME: Returns another domain name.<br>- DS: Record that identifies the DNSSEC signing key of a delegated zone.<br>- MX: Specifies mail servers.<br>- NAPTR: Regular-expression-based rewriting of domain names.<br>- NS: Authoritative name servers.<br>- PTR: Maps an IP address to a domain name.<br>- SOA: Start of authority record for the zone.<br>- SPF: Lists the servers authorized to send emails from a domain.<br>- SRV: Application specific values that identify servers.<br>- TXT: Verifies email senders and application-specific values.<br>- A query type you define by using the DNS type ID, for example 28 for AAAA. The values must be defined as TYPENUMBER, where the NUMBER can be 1-65534, for example, TYPE28. For more information, see [List of DNS record types](https://en.wikipedia.org/wiki/List_of_DNS_record_types).<br>You can't set `Qtype` on an AutoAllowlist rule, because the rule applies to all query types. |
| `DnsThreatProtection` | [DnsThreatProtection](shapes-1.md#dnsthreatprotection) | no |  | The type of the DNS Firewall Advanced rule. This setting is mutually exclusive with `FirewallDomainListId` and `FirewallRuleType`. Valid values are:<br>- `DGA`: Domain generation algorithms detection. DGAs are used by attackers to generate a large number of domains to launch malware attacks.<br>- `DNS_TUNNELING`: DNS tunneling detection. DNS tunneling is used by attackers to exfiltrate data from the client by using the DNS tunnel without making a network connection to the client.<br>- `DICTIONARY_DGA`: Dictionary-based domain generation algorithms detection. Dictionary DGAs use wordlists to generate domains that appear more legitimate, making them harder to detect than traditional DGAs. |
| `ConfidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | no |  | The confidence threshold for DNS Firewall Advanced. You must provide this value when you create or update a DNS Firewall Advanced rule. The confidence level values mean:<br>- `LOW`: Provides the highest detection rate for threats, but also increases false positives.<br>- `MEDIUM`: Provides a balance between detecting threats and false positives.<br>- `HIGH`: Detects only the most well corroborated threats with a low rate of false positives. |
| `FirewallRuleType` | [FirewallRuleType](shapes-1.md#firewallruletype) | no |  | The rule type configuration for the firewall rule. This is a tagged union — set exactly one of its members. This setting is mutually exclusive with the top-level `FirewallDomainListId` and `DnsThreatProtection` fields. Use one of:<br>- `FirewallAdvancedContentCategory` — match an Amazon Web Services-managed content category (for example, `VIOLENCE_AND_HATE_SPEECH`).<br>- `FirewallAdvancedThreatCategory` — match an Amazon Web Services-managed advanced threat category (for example, `PHISHING`).<br>- `DnsThreatProtection` — match a built-in DNS Firewall Advanced threat detector (`DGA`, `DNS_TUNNELING`, or `DICTIONARY_DGA`).<br>- `PartnerThreatProtection` — match a third-party threat feed delivered through Amazon Web Services Marketplace. The selected partner must be an active subscription on the calling account.<br>To enumerate the values supported in your account, call ListFirewallRuleTypes.<br>You can't specify `FirewallRuleType` when you update an AutoAllowlist rule, even with its current values. `InitialDataTimeframeHours` and `ImportFromFirewallDomainListId` can't be changed. To change them, delete the rule and create a new one. Deleting an AutoAllowlist rule also deletes its managed domain list and the domains that you allowed. |

### UpdateIpAddress

- Kind: structure
- Provides information about the IP address type in response to [UpdateResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_UpdateResolverEndpoint.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpId` | string | yes | length 1..64 | The ID of the IP address, specified by the `ResolverEndpointId`. |
| `Ipv6` | string | yes | length 7..39 | The IPv6 address that you want to use for DNS queries. |

### Validation

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE` |  |
| `DISABLE` |  |
| `USE_LOCAL_RESOURCE_SETTING` |  |

### ValidationException

- Kind: structure (error, client)
- You have provided an invalid command. If you ran the `UpdateFirewallDomains` request. supported values are `ADD`, `REMOVE`, or `REPLACE` a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route53resolver/service/2018-04-01/route53resolver-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
