---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route53resolver/service/2018-04-01/route53resolver-2018-04-01.json
---

# Amazon Route 53 Resolver operations (route53resolver) (part 1/2)

## Signature / Usage

Operations of `route53resolver` (sdkId `Route53Resolver`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateFirewallRuleGroup`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Route53Resolver.AssociateFirewallRuleGroup
```

## Options / Props

### `AssociateFirewallRuleGroup`

- Associates a FirewallRuleGroup with a VPC, to provide DNS filtering for the VPC.<br>If the rule group contains any rule configured with the `PartnerThreatProtection` rule type, the calling account must hold an active Amazon Web Services Marketplace subscription to the named partner. If the subscription is missing, the association request is rejected.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.AssociateFirewallRuleGroup`
- CLI: `aws route53resolver associate-firewall-rule-group`
- boto3: `associate_firewall_rule_group` (client `route53resolver`)
- IAM actions: `route53resolver:AssociateFirewallRuleGroup`, `route53resolver:TagResource`

Request (`AssociateFirewallRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatorRequestId` | string | yes | length 1..255 | A unique string that identifies the request and that allows failed requests to be retried without the risk of running the operation twice. `CreatorRequestId` can be any unique string, for example, a date/time stamp. |
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group. |
| `VpcId` | string | yes | length 1..64 | The unique identifier of the VPC that you want to associate with the rule group. |
| `Priority` | integer | yes |  | The setting that determines the processing order of the rule group among the rule groups that you associate with the specified VPC. DNS Firewall filters VPC traffic starting from the rule group with the lowest numeric priority setting.<br>You must specify a unique priority for each rule group that you associate with a single VPC. To make it easier to insert rule groups later, leave space between the numbers, for example, use 101, 200, and so on. You can change the priority setting for a rule group association after you create it.<br>The allowed values for `Priority` are between 100 and 9900. |
| `Name` | string | yes | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | A name that lets you identify the association, to manage and use it. |
| `MutationProtection` | [MutationProtectionStatus](shapes-1.md#mutationprotectionstatus) | no |  | If enabled, this setting disallows modification or removal of the association, to help prevent against accidentally altering DNS firewall protections. When you create the association, the default setting is `DISABLED`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of the tag keys and values that you want to associate with the rule group association. |

Response (`AssociateFirewallRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRuleGroupAssociation` | [FirewallRuleGroupAssociation](shapes-1.md#firewallrulegroupassociation) |  | The association that you just created. The association has an ID that you can use to identify it in other requests, like update and delete. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AssociateResolverEndpointIpAddress`

- Adds IP addresses to an inbound or an outbound Resolver endpoint. If you want to add more than one IP address, submit one `AssociateResolverEndpointIpAddress` request for each IP address.<br>To remove an IP address from an endpoint, see [DisassociateResolverEndpointIpAddress](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_DisassociateResolverEndpointIpAddress.html).
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.AssociateResolverEndpointIpAddress`
- CLI: `aws route53resolver associate-resolver-endpoint-ip-address`
- boto3: `associate_resolver_endpoint_ip_address` (client `route53resolver`)
- IAM actions: `route53resolver:AssociateResolverEndpointIpAddress`

Request (`AssociateResolverEndpointIpAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverEndpointId` | string | yes | length 1..64 | The ID of the Resolver endpoint that you want to associate IP addresses with. |
| `IpAddress` | [IpAddressUpdate](shapes-1.md#ipaddressupdate) | yes |  | Either the IPv4 address that you want to add to a Resolver endpoint or a subnet ID. If you specify a subnet ID, Resolver chooses an IP address for you from the available IPs in the specified subnet. |

Response (`AssociateResolverEndpointIpAddressResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverEndpoint` | [ResolverEndpoint](shapes-1.md#resolverendpoint) |  | The response to an `AssociateResolverEndpointIpAddress` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `AssociateResolverQueryLogConfig`

- Associates an Amazon VPC with a specified query logging configuration. Route 53 Resolver logs DNS queries that originate in all of the Amazon VPCs that are associated with a specified query logging configuration. To associate more than one VPC with a configuration, submit one `AssociateResolverQueryLogConfig` request for each VPC.<br>Note:<br>The VPCs that you associate with a query logging configuration must be in the same Region as the configuration.<br>To remove a VPC from a query logging configuration, see [DisassociateResolverQueryLogConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_DisassociateResolverQueryLogConfig.html).
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.AssociateResolverQueryLogConfig`
- CLI: `aws route53resolver associate-resolver-query-log-config`
- boto3: `associate_resolver_query_log_config` (client `route53resolver`)
- IAM actions: `route53resolver:AssociateResolverQueryLogConfig`

Request (`AssociateResolverQueryLogConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverQueryLogConfigId` | string | yes | length 1..64 | The ID of the query logging configuration that you want to associate a VPC with. |
| `ResourceId` | string | yes | length 1..64 | The ID of an Amazon VPC that you want this query logging configuration to log queries for.<br>Note:<br>The VPCs and the query logging configuration must be in the same Region. |

Response (`AssociateResolverQueryLogConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverQueryLogConfigAssociation` | [ResolverQueryLogConfigAssociation](shapes-1.md#resolverquerylogconfigassociation) |  | A complex type that contains settings for a specified association between an Amazon VPC and a query logging configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `AssociateResolverRule`

- Associates a Resolver rule with a VPC. When you associate a rule with a VPC, Resolver forwards all DNS queries for the domain name that is specified in the rule and that originate in the VPC. The queries are forwarded to the IP addresses for the DNS resolvers that are specified in the rule. For more information about rules, see [CreateResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_CreateResolverRule.html).
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.AssociateResolverRule`
- CLI: `aws route53resolver associate-resolver-rule`
- boto3: `associate_resolver_rule` (client `route53resolver`)
- IAM actions: `route53resolver:AssociateResolverRule`

Request (`AssociateResolverRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverRuleId` | string | yes | length 1..64 | The ID of the Resolver rule that you want to associate with the VPC. To list the existing Resolver rules, use [ListResolverRules](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRules.html). |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | A name for the association that you're creating between a Resolver rule and a VPC.<br>The name can be up to 64 characters long and can contain letters (a-z, A-Z), numbers (0-9), hyphens (-), underscores (\_), and spaces. The name cannot consist of only numbers. |
| `VPCId` | string | yes | length 1..64 | The ID of the VPC that you want to associate the Resolver rule with. |

Response (`AssociateResolverRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverRuleAssociation` | [ResolverRuleAssociation](shapes-1.md#resolverruleassociation) |  | Information about the `AssociateResolverRule` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `BatchCreateFirewallRule`

- Creates multiple DNS Firewall rules in the specified rule group.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.BatchCreateFirewallRule`
- CLI: `aws route53resolver batch-create-firewall-rule`
- boto3: `batch_create_firewall_rule` (client `route53resolver`)
- IAM actions: `route53resolver:CreateFirewallRule`

Request (`BatchCreateFirewallRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreateFirewallRuleEntries` | list<[CreateFirewallRuleEntry](shapes-1.md#createfirewallruleentry)> | yes |  | The list of firewall rules to create. |

Response (`BatchCreateFirewallRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CreatedFirewallRules` | list<[FirewallRule](shapes-1.md#firewallrule)> |  | The firewall rules that were successfully created by the request. |
| `CreateErrors` | list<[BatchCreateFirewallRuleError](shapes-1.md#batchcreatefirewallruleerror)> |  | A list of errors that occurred while creating the firewall rules. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchDeleteFirewallRule`

- Deletes multiple DNS Firewall rules from the specified rule group. Deleting an AutoAllowlist rule also deletes its managed domain list and the domains that you allowed.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.BatchDeleteFirewallRule`
- CLI: `aws route53resolver batch-delete-firewall-rule`
- boto3: `batch_delete_firewall_rule` (client `route53resolver`)
- IAM actions: `route53resolver:DeleteFirewallRule`

Request (`BatchDeleteFirewallRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteFirewallRuleEntries` | list<[DeleteFirewallRuleEntry](shapes-1.md#deletefirewallruleentry)> | yes |  | The list of firewall rules to delete. |

Response (`BatchDeleteFirewallRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeletedFirewallRules` | list<[FirewallRule](shapes-1.md#firewallrule)> |  | The firewall rules that were successfully deleted by the request. |
| `DeleteErrors` | list<[BatchDeleteFirewallRuleError](shapes-1.md#batchdeletefirewallruleerror)> |  | A list of errors that occurred while deleting the firewall rules. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchUpdateFirewallRule`

- Updates multiple DNS Firewall rules in the specified rule group.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.BatchUpdateFirewallRule`
- CLI: `aws route53resolver batch-update-firewall-rule`
- boto3: `batch_update_firewall_rule` (client `route53resolver`)
- IAM actions: `route53resolver:UpdateFirewallRule`

Request (`BatchUpdateFirewallRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdateFirewallRuleEntries` | list<[UpdateFirewallRuleEntry](shapes-1.md#updatefirewallruleentry)> | yes |  | The list of firewall rules to update. |

Response (`BatchUpdateFirewallRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdatedFirewallRules` | list<[FirewallRule](shapes-1.md#firewallrule)> |  | The firewall rules that were successfully updated by the request. |
| `UpdateErrors` | list<[BatchUpdateFirewallRuleError](shapes-1.md#batchupdatefirewallruleerror)> |  | A list of errors that occurred while updating the firewall rules. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateFirewallDomainList`

- Creates an empty firewall domain list for use in DNS Firewall rules. You can populate the domains for the new list with a file, using ImportFirewallDomains, or with domain strings, using UpdateFirewallDomains.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.CreateFirewallDomainList`
- CLI: `aws route53resolver create-firewall-domain-list`
- boto3: `create_firewall_domain_list` (client `route53resolver`)
- IAM actions: `route53resolver:CreateFirewallDomainList`, `route53resolver:TagResource`

Request (`CreateFirewallDomainListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatorRequestId` | string | yes | length 1..255 | A unique string that identifies the request and that allows you to retry failed requests without the risk of running the operation twice. `CreatorRequestId` can be any unique string, for example, a date/time stamp. |
| `Name` | string | yes | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | A name that lets you identify the domain list to manage and use it. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of the tag keys and values that you want to associate with the domain list. |

Response (`CreateFirewallDomainListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallDomainList` | [FirewallDomainList](shapes-1.md#firewalldomainlist) |  | The domain list that you just created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateFirewallRule`

- Creates a single DNS Firewall rule in the specified rule group. The rule can use any one of the following match sources, and the chosen source must be supplied through the matching request field — they are mutually exclusive:<br>- `FirewallDomainListId` — match a customer-managed or Amazon Web Services-managed domain list.<br>- `DnsThreatProtection` — match a built-in DNS Firewall Advanced threat detector (`DGA`, `DNS_TUNNELING`, or `DICTIONARY_DGA`).<br>- `FirewallRuleType` — match one of the rule-type variants: `FirewallAdvancedContentCategory`, `FirewallAdvancedThreatCategory`, `DnsThreatProtection`, `PartnerThreatProtection`, or `AutoAllowlist`. The `PartnerThreatProtection` variant requires an active Amazon Web Services Marketplace subscription to the named partner product.<br>For rules that require asynchronous provisioning (the `PartnerThreatProtection` and `AutoAllowlist` rule types), the rule's `Status` begins at `CREATING` and transitions to `COMPLETE` once the rule is provisioned: for `PartnerThreatProtection`, when the marketplace entitlement is verified, and for `AutoAllowlist`, when DNS Firewall has read the look-back window of every VPC that uses the rule group, which can take days for a rule group that thousands of VPCs use. If provisioning of a `PartnerThreatProtection` rule fails, `Status` becomes `CREATION_FAILED` and `StatusMessage` contains a human-readable reason; the rule is then immutable and must be removed with DeleteFirewallRule.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.CreateFirewallRule`
- CLI: `aws route53resolver create-firewall-rule`
- boto3: `create_firewall_rule` (client `route53resolver`)
- IAM actions: `route53resolver:CreateFirewallRule`

Request (`CreateFirewallRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatorRequestId` | string | yes | length 1..255 | A unique string that identifies the request and that allows you to retry failed requests without the risk of running the operation twice. `CreatorRequestId` can be any unique string, for example, a date/time stamp. |
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group where you want to create the rule. |
| `FirewallDomainListId` | string | no | length 1..64 | The ID of the domain list that you want to use in the rule. Can't be used together with `DnsThreatProtecton`. |
| `Priority` | integer | yes |  | The setting that determines the processing order of the rule in the rule group. DNS Firewall processes the rules in a rule group by order of priority, starting from the lowest setting.<br>You must specify a unique priority for each rule in a rule group. To make it easier to insert rules later, leave space between the numbers, for example, use 100, 200, and so on. You can change the priority setting for the rules in a rule group at any time. |
| `Action` | [Action](shapes-1.md#action) | yes |  | The action that DNS Firewall should take on a DNS query when it matches one of the domains in the rule's domain list, or a threat in a DNS Firewall Advanced rule:<br>- `ALLOW` - Permit the request to go through. Not available for DNS Firewall Advanced rules.<br>- `ALERT` - Permit the request and send metrics and logs to Cloud Watch.<br>- `BLOCK` - Disallow the request. This option requires additional details in the rule's `BlockResponse`. |
| `BlockResponse` | [BlockResponse](shapes-1.md#blockresponse) | no |  | The way that you want DNS Firewall to block the request, used with the rule action setting `BLOCK`.<br>- `NODATA` - Respond indicating that the query was successful, but no response is available for it.<br>- `NXDOMAIN` - Respond indicating that the domain name that's in the query doesn't exist.<br>- `OVERRIDE` - Provide a custom override in the response. This option requires custom handling details in the rule's `BlockOverride*` settings.<br>This setting is required if the rule action setting is `BLOCK`. |
| `BlockOverrideDomain` | string | no | length 1..255 | The custom DNS record to send back in response to the query. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`.<br>This setting is required if the `BlockResponse` setting is `OVERRIDE`. |
| `BlockOverrideDnsType` | [BlockOverrideDnsType](shapes-1.md#blockoverridednstype) | no |  | The DNS record's type. This determines the format of the record value that you provided in `BlockOverrideDomain`. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`.<br>This setting is required if the `BlockResponse` setting is `OVERRIDE`. |
| `BlockOverrideTtl` | integer | no | range 0..604800 | The recommended amount of time, in seconds, for the DNS resolver or web browser to cache the provided override record. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`.<br>This setting is required if the `BlockResponse` setting is `OVERRIDE`. |
| `Name` | string | yes | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | A name that lets you identify the rule in the rule group. |
| `FirewallDomainRedirectionAction` | [FirewallDomainRedirectionAction](shapes-1.md#firewalldomainredirectionaction) | no |  | How you want the the rule to evaluate DNS redirection in the DNS redirection chain, such as CNAME or DNAME.<br>`INSPECT_REDIRECTION_DOMAIN`: (Default) inspects all domains in the redirection chain. The individual domains in the redirection chain must be added to the domain list.<br>`TRUST_REDIRECTION_DOMAIN`: Inspects only the first domain in the redirection chain. You don't need to add the subsequent domains in the domain in the redirection list to the domain list.<br>You can't set this value on an AutoAllowlist rule, which always inspects the redirection chain. |
| `Qtype` | string | no | length 1..16 | The DNS query type you want the rule to evaluate. Allowed values are;<br>- A: Returns an IPv4 address.<br>- AAAA: Returns an Ipv6 address.<br>- CAA: Restricts CAs that can create SSL/TLS certifications for the domain.<br>- CNAME: Returns another domain name.<br>- DS: Record that identifies the DNSSEC signing key of a delegated zone.<br>- MX: Specifies mail servers.<br>- NAPTR: Regular-expression-based rewriting of domain names.<br>- NS: Authoritative name servers.<br>- PTR: Maps an IP address to a domain name.<br>- SOA: Start of authority record for the zone.<br>- SPF: Lists the servers authorized to send emails from a domain.<br>- SRV: Application specific values that identify servers.<br>- TXT: Verifies email senders and application-specific values.<br>- A query type you define by using the DNS type ID, for example 28 for AAAA. The values must be defined as TYPENUMBER, where the NUMBER can be 1-65534, for example, TYPE28. For more information, see [List of DNS record types](https://en.wikipedia.org/wiki/List_of_DNS_record_types).<br>You can't set `Qtype` on an AutoAllowlist rule, because the rule applies to all query types. |
| `DnsThreatProtection` | [DnsThreatProtection](shapes-1.md#dnsthreatprotection) | no |  | The type of the DNS Firewall Advanced rule. This setting is mutually exclusive with `FirewallDomainListId` and `FirewallRuleType`. Valid values are:<br>- `DGA`: Domain generation algorithms detection. DGAs are used by attackers to generate a large number of domains to launch malware attacks.<br>- `DNS_TUNNELING`: DNS tunneling detection. DNS tunneling is used by attackers to exfiltrate data from the client by using the DNS tunnel without making a network connection to the client.<br>- `DICTIONARY_DGA`: Dictionary-based domain generation algorithms detection. Dictionary DGAs use wordlists to generate domains that appear more legitimate, making them harder to detect than traditional DGAs. |
| `ConfidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | no |  | The confidence threshold for DNS Firewall Advanced. You must provide this value when you create a DNS Firewall Advanced rule. The confidence level values mean:<br>- `LOW`: Provides the highest detection rate for threats, but also increases false positives.<br>- `MEDIUM`: Provides a balance between detecting threats and false positives.<br>- `HIGH`: Detects only the most well corroborated threats with a low rate of false positives. |
| `FirewallRuleType` | [FirewallRuleType](shapes-1.md#firewallruletype) | no |  | The rule type configuration for the firewall rule. This is a tagged union — set exactly one of its members. This setting is mutually exclusive with the top-level `FirewallDomainListId` and `DnsThreatProtection` fields. Use one of:<br>- `FirewallAdvancedContentCategory` — match an Amazon Web Services-managed content category (for example, `VIOLENCE_AND_HATE_SPEECH`).<br>- `FirewallAdvancedThreatCategory` — match an Amazon Web Services-managed advanced threat category (for example, `PHISHING`).<br>- `DnsThreatProtection` — match a built-in DNS Firewall Advanced threat detector (`DGA`, `DNS_TUNNELING`, or `DICTIONARY_DGA`).<br>- `PartnerThreatProtection` — match a third-party threat feed delivered through Amazon Web Services Marketplace. The selected partner must be an active subscription on the calling account.<br>- `AutoAllowlist` — observe the DNS traffic of the VPCs that use the rule group, through a rule group association or a Route 53 Profile, and allow the domains that you approve. See AutoAllowlistConfig.<br>To enumerate the values supported in your account, call ListFirewallRuleTypes. |

Response (`CreateFirewallRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRule` | [FirewallRule](shapes-1.md#firewallrule) |  | The firewall rule that you just created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateFirewallRuleGroup`

- Creates an empty DNS Firewall rule group for filtering DNS network traffic in a VPC. You can add rules to the new rule group by calling CreateFirewallRule.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.CreateFirewallRuleGroup`
- CLI: `aws route53resolver create-firewall-rule-group`
- boto3: `create_firewall_rule_group` (client `route53resolver`)
- IAM actions: `route53resolver:CreateFirewallRuleGroup`, `route53resolver:TagResource`

Request (`CreateFirewallRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatorRequestId` | string | yes | length 1..255 | A unique string defined by you to identify the request. This allows you to retry failed requests without the risk of running the operation twice. This can be any unique string, for example, a timestamp. |
| `Name` | string | yes | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | A name that lets you identify the rule group, to manage and use it. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of the tag keys and values that you want to associate with the rule group. |

Response (`CreateFirewallRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRuleGroup` | [FirewallRuleGroup](shapes-1.md#firewallrulegroup) |  | A collection of rules used to filter DNS network traffic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateOutpostResolver`

- Creates a Route 53 Resolver on an Outpost.<br>Note:<br>This operation applies to first-generation Outposts only. By default, Amazon Web Services doesn't set up Resolver on second-generation Outposts. To use Resolver on a second-generation Outpost, contact Amazon Web Services Support. If your second-generation Outpost already has Resolver, it keeps it.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.CreateOutpostResolver`
- CLI: `aws route53resolver create-outpost-resolver`
- boto3: `create_outpost_resolver` (client `route53resolver`)
- IAM actions: `route53resolver:CreateOutpostResolver`, `route53resolver:TagResource`

Request (`CreateOutpostResolverRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatorRequestId` | string | yes | length 1..255 | A unique string that identifies the request and that allows failed requests to be retried without the risk of running the operation twice.<br>`CreatorRequestId` can be any unique string, for example, a date/time stamp. |
| `Name` | string | yes | length 1..255 | A friendly name that lets you easily find a configuration in the Resolver dashboard in the Route 53 console. |
| `InstanceCount` | integer | no |  | Number of Amazon EC2 instances for the Resolver on Outpost. The default and minimal value is 4. |
| `PreferredInstanceType` | string | yes | length 1..255 | The Amazon EC2 instance type. If you specify this, you must also specify a value for the `OutpostArn`. |
| `OutpostArn` | string | yes | length 1..255; pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | The Amazon Resource Name (ARN) of the Outpost. If you specify this, you must also specify a value for the `PreferredInstanceType`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A string that helps identify the Route 53 Resolvers on Outpost. |

Response (`CreateOutpostResolverResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OutpostResolver` | [OutpostResolver](shapes-1.md#outpostresolver) |  | Information about the `CreateOutpostResolver` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateResolverEndpoint`

- Creates a Resolver endpoint. There are two types of Resolver endpoints, inbound and outbound:<br>- An inbound Resolver endpoint forwards DNS queries to the DNS service for a VPC from your network.<br>- An outbound Resolver endpoint forwards DNS queries from the DNS service for a VPC to your network.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.CreateResolverEndpoint`
- CLI: `aws route53resolver create-resolver-endpoint`
- boto3: `create_resolver_endpoint` (client `route53resolver`)
- IAM actions: `route53resolver:CreateResolverEndpoint`, `route53resolver:TagResource`

Request (`CreateResolverEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatorRequestId` | string | yes | length 1..255 | A unique string that identifies the request and that allows failed requests to be retried without the risk of running the operation twice. `CreatorRequestId` can be any unique string, for example, a date/time stamp. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | A friendly name that lets you easily find a configuration in the Resolver dashboard in the Route 53 console. |
| `SecurityGroupIds` | list<string> | yes |  | The ID of one or more security groups that you want to use to control access to this VPC. The security group that you specify must include one or more inbound rules (for inbound Resolver endpoints) or outbound rules (for outbound Resolver endpoints). Inbound and outbound rules must allow TCP and UDP access. For inbound access, open port 53. For outbound access, open the port that you're using for DNS queries on your network.<br>Some security group rules will cause your connection to be tracked. For outbound resolver endpoint, it can potentially impact the maximum queries per second from outbound endpoint to your target name server. For inbound resolver endpoint, it can bring down the overall maximum queries per second per IP address to as low as 1500. To avoid connection tracking caused by security group, see [Untracked connections](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#untracked-connectionsl). |
| `Direction` | [ResolverEndpointDirection](shapes-1.md#resolverendpointdirection) | yes |  | Specify the applicable value:<br>- `INBOUND`: Resolver forwards DNS queries to the DNS service for a VPC from your network.<br>- `OUTBOUND`: Resolver forwards DNS queries from the DNS service for a VPC to your network.<br>- `INBOUND_DELEGATION`: Resolver delegates queries to Route 53 private hosted zones from your network. |
| `IpAddresses` | list<[IpAddressRequest](shapes-1.md#ipaddressrequest)> | yes | length 2..20 | The subnets and IP addresses in your VPC that DNS queries originate from (for outbound endpoints) or that you forward DNS queries to (for inbound endpoints). The subnet ID uniquely identifies a VPC.<br>Note:<br>Even though the minimum is 1, Route 53 requires that you create at least two.<br>We recommend using [VPC Resolver on Outposts](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/outpost-resolver-getting-started.html) to create endpoints on Outposts Racks.<br>Important:<br>Outposts subnets with [Local Network Interface (LNI)](https://docs.aws.amazon.com/outposts/latest/server-userguide/local-network-interface.html) enabled are not compatible with Route 53 Resolver endpoints. If you enable LNI on a subnet that contains Route 53 Resolver endpoint elastic network interfaces (ENIs), those ENIs will stop functioning. For more information, see [Subnet compatibility for Resolver endpoints](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/best-practices-resolver.html#best-practices-resolver-subnet-compatibility) in the Amazon Route 53 Developer Guide. |
| `OutpostArn` | string | no | length 1..255; pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | The Amazon Resource Name (ARN) of the Outpost. If you specify this, you must also specify a value for the `PreferredInstanceType`. |
| `PreferredInstanceType` | string | no | length 1..255 | The instance type. If you specify this, you must also specify a value for the `OutpostArn`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of the tag keys and values that you want to associate with the endpoint. |
| `ResolverEndpointType` | [ResolverEndpointType](shapes-1.md#resolverendpointtype) | no |  | For the endpoint type you can choose either IPv4, IPv6, or dual-stack. A dual-stack endpoint means that it will resolve via both IPv4 and IPv6. This endpoint type is applied to all IP addresses. |
| `Protocols` | list<[Protocol](shapes-1.md#protocol)> | no | length 1..2 | The protocols you want to use for the endpoint. DoH-FIPS is applicable for default inbound endpoints only.<br>For a default inbound endpoint you can apply the protocols as follows:<br>- Do53 and DoH in combination.<br>- Do53 and DoH-FIPS in combination.<br>- Do53 alone.<br>- DoH alone.<br>- DoH-FIPS alone.<br>- None, which is treated as Do53.<br>For a delegation inbound endpoint you can use Do53 only.<br>For an outbound endpoint you can apply the protocols as follows:<br>- Do53 and DoH in combination.<br>- Do53 alone.<br>- DoH alone.<br>- None, which is treated as Do53. |
| `RniEnhancedMetricsEnabled` | boolean | no |  | Specifies whether RNI enhanced metrics are enabled for the Resolver endpoints. When set to true, one-minute granular metrics are published in CloudWatch for each RNI associated with this endpoint. When set to false, metrics are not published. Default is false.<br>Note:<br>Standard CloudWatch pricing and charges are applied for using the Route 53 Resolver endpoint RNI enhanced metrics. For more information, see [Detailed metrics](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/monitoring-resolver-with-cloudwatch.html). |
| `TargetNameServerMetricsEnabled` | boolean | no |  | Specifies whether target name server metrics are enabled for the outbound Resolver endpoints. When set to true, one-minute granular metrics are published in CloudWatch for each target name server associated with this endpoint. When set to false, metrics are not published. Default is false. This is not supported for inbound Resolver endpoints.<br>Note:<br>Standard CloudWatch pricing and charges are applied for using the Route 53 Resolver endpoint target name server metrics. For more information, see [Detailed metrics](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/monitoring-resolver-with-cloudwatch.html). |
| `Dns64Enabled` | boolean | no |  | Specifies whether DNS64 is enabled for the inbound Resolver endpoint. When set to `true`, Route 53 Resolver synthesizes AAAA (IPv6) records for IPv4-only services by prepending the `64:ff9b::/96` prefix to the IPv4 address. This enables IPv6-only clients that send queries through the inbound endpoint to reach IPv4-only services. DNS64 works with NAT64 to provide complete IPv6-to-IPv4 translation. Default is false. |
| `Ipv6InternetAccessEnabled` | boolean | no |  | Specifies whether IPv6 internet access is enabled for the outbound Resolver endpoint. When set to `true`, the endpoint elastic network interfaces (ENIs) can forward DNS queries to public IPv6 targets through an internet gateway. Default is false.<br>Important:<br>When you enable IPv6 internet access, use network controls like security groups, NACLs, or egress-only internet gateways to protect the endpoint ENIs from unsolicited ingress traffic. Be aware that some network controls can affect DNS query throughput due to connection tracking. For more information, see [Amazon EC2 security group connection tracking](https://docs.aws.amazon.com/ec2/latest/userguide/security-group-connection-tracking.html) and [Resolver endpoint scaling](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/best-practices-resolver-endpoint-scaling.html). |

Response (`CreateResolverEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverEndpoint` | [ResolverEndpoint](shapes-1.md#resolverendpoint) |  | Information about the `CreateResolverEndpoint` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateResolverQueryLogConfig`

- Creates a Resolver query logging configuration, which defines where you want Resolver to save DNS query logs that originate in your VPCs. Resolver can log queries only for VPCs that are in the same Region as the query logging configuration.<br>To specify which VPCs you want to log queries for, you use `AssociateResolverQueryLogConfig`. For more information, see [AssociateResolverQueryLogConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_AssociateResolverQueryLogConfig.html).<br>You can optionally use Resource Access Manager (RAM) to share a query logging configuration with other Amazon Web Services accounts. The other accounts can then associate VPCs with the configuration. The query logs that Resolver creates for a configuration include all DNS queries that originate in all VPCs that are associated with the configuration.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.CreateResolverQueryLogConfig`
- CLI: `aws route53resolver create-resolver-query-log-config`
- boto3: `create_resolver_query_log_config` (client `route53resolver`)
- IAM actions: `route53resolver:CreateResolverQueryLogConfig`, `route53resolver:TagResource`

Request (`CreateResolverQueryLogConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name that you want to give the query logging configuration. |
| `DestinationArn` | string | yes | length 1..600 | The ARN of the resource that you want Resolver to send query logs. You can send query logs to an S3 bucket, a CloudWatch Logs log group, or a Kinesis Data Firehose delivery stream. Examples of valid values include the following:<br>- S3 bucket:<br>`arn:aws:s3:::amzn-s3-demo-bucket`<br>You can optionally append a file prefix to the end of the ARN.<br>`arn:aws:s3:::amzn-s3-demo-bucket/development/`<br>- CloudWatch Logs log group:<br>`arn:aws:logs:us-west-1:123456789012:log-group:/mystack-testgroup-12ABC1AB12A1:*`<br>- Kinesis Data Firehose delivery stream:<br>`arn:aws:kinesis:us-east-2:0123456789:stream/my_stream_name` |
| `CreatorRequestId` | string | yes | length 1..255 | A unique string that identifies the request and that allows failed requests to be retried without the risk of running the operation twice. `CreatorRequestId` can be any unique string, for example, a date/time stamp. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of the tag keys and values that you want to associate with the query logging configuration. |

Response (`CreateResolverQueryLogConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverQueryLogConfig` | [ResolverQueryLogConfig](shapes-1.md#resolverquerylogconfig) |  | Information about the `CreateResolverQueryLogConfig` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateResolverRule`

- For DNS queries that originate in your VPCs, specifies which Resolver endpoint the queries pass through, one domain name that you want to forward to your network, and the IP addresses of the DNS resolvers in your network.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.CreateResolverRule`
- CLI: `aws route53resolver create-resolver-rule`
- boto3: `create_resolver_rule` (client `route53resolver`)
- IAM actions: `route53resolver:CreateResolverRule`, `route53resolver:TagResource`

Request (`CreateResolverRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatorRequestId` | string | yes | length 1..255 | A unique string that identifies the request and that allows failed requests to be retried without the risk of running the operation twice. `CreatorRequestId` can be any unique string, for example, a date/time stamp. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | A friendly name that lets you easily find a rule in the Resolver dashboard in the Route 53 console.<br>The name can be up to 64 characters long and can contain letters (a-z, A-Z), numbers (0-9), hyphens (-), underscores (\_), and spaces. The name cannot consist of only numbers. |
| `RuleType` | [RuleTypeOption](shapes-1.md#ruletypeoption) | yes |  | When you want to forward DNS queries for specified domain name to resolvers on your network, specify `FORWARD` or `DELEGATE`.<br>When you have a forwarding rule to forward DNS queries for a domain to your network and you want Resolver to process queries for a subdomain of that domain, specify `SYSTEM`.<br>For example, to forward DNS queries for example.com to resolvers on your network, you create a rule and specify `FORWARD` for `RuleType`. To then have Resolver process queries for apex.example.com, you create a rule and specify `SYSTEM` for `RuleType`.<br>Currently, only Resolver can create rules that have a value of `RECURSIVE` for `RuleType`. |
| `DomainName` | string | no | length 1..256 | DNS queries for this domain name are forwarded to the IP addresses that you specify in `TargetIps`. If a query matches multiple Resolver rules (example.com and www.example.com), outbound DNS queries are routed using the Resolver rule that contains the most specific domain name (www.example.com). |
| `TargetIps` | list<[TargetAddress](shapes-1.md#targetaddress)> | no | length 1.. | The IPs that you want Resolver to forward DNS queries to. You can specify either Ipv4 or Ipv6 addresses but not both in the same rule. Separate IP addresses with a space.<br>`TargetIps` is available only when the value of `Rule type` is `FORWARD`. You should not provide TargetIps when the Rule type is `DELEGATE`.<br>Note:<br>when creating a DELEGATE rule, you must not provide the `TargetIps` parameter. If you provide the `TargetIps`, you may receive an ERROR message similar to "Delegate resolver rules need to specify a nameserver name". This error means you should not provide `TargetIps`. |
| `ResolverEndpointId` | string | no | length 1..64 | The ID of the outbound Resolver endpoint that you want to use to route DNS queries to the IP addresses that you specify in `TargetIps`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of the tag keys and values that you want to associate with the endpoint. |
| `DelegationRecord` | string | no | length 1..256 | DNS queries with the delegation records that match this domain name are forwarded to the resolvers on your network. |

Response (`CreateResolverRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverRule` | [ResolverRule](shapes-1.md#resolverrule) |  | Information about the `CreateResolverRule` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteFirewallDomainList`

- Deletes the specified domain list.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DeleteFirewallDomainList`
- CLI: `aws route53resolver delete-firewall-domain-list`
- boto3: `delete_firewall_domain_list` (client `route53resolver`)
- IAM actions: `route53resolver:DeleteFirewallDomainList`

Request (`DeleteFirewallDomainListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallDomainListId` | string | yes | length 1..64 | The ID of the domain list that you want to delete. |

Response (`DeleteFirewallDomainListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallDomainList` | [FirewallDomainList](shapes-1.md#firewalldomainlist) |  | The domain list that you just deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteFirewallRule`

- Deletes the specified firewall rule. Identify the rule using either `FirewallDomainListId` (for domain-list and DNS Firewall Advanced rules) or `FirewallThreatProtectionId` (for partner-managed and DNS Firewall Advanced rules) — together with `FirewallRuleGroupId`.<br>`DeleteFirewallRule` is the only operation that succeeds against a rule whose `Status` is `CREATION_FAILED`.<br>To delete an AutoAllowlist rule, identify it by `FirewallThreatProtectionId`. Deleting an AutoAllowlist rule also deletes its managed domain list and the domains that you allowed.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DeleteFirewallRule`
- CLI: `aws route53resolver delete-firewall-rule`
- boto3: `delete_firewall_rule` (client `route53resolver`)
- IAM actions: `route53resolver:DeleteFirewallRule`

Request (`DeleteFirewallRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group that you want to delete the rule from. |
| `FirewallDomainListId` | string | no | length 1..64 | The ID of the domain list that's used in the rule. |
| `FirewallThreatProtectionId` | string | no | length 1..64 | The ID that is created for a DNS Firewall Advanced rule. For an AutoAllowlist rule, use this ID to delete the rule. |
| `Qtype` | string | no | length 1..16 | The DNS query type that the rule you are deleting evaluates. Allowed values are;<br>- A: Returns an IPv4 address.<br>- AAAA: Returns an Ipv6 address.<br>- CAA: Restricts CAs that can create SSL/TLS certifications for the domain.<br>- CNAME: Returns another domain name.<br>- DS: Record that identifies the DNSSEC signing key of a delegated zone.<br>- MX: Specifies mail servers.<br>- NAPTR: Regular-expression-based rewriting of domain names.<br>- NS: Authoritative name servers.<br>- PTR: Maps an IP address to a domain name.<br>- SOA: Start of authority record for the zone.<br>- SPF: Lists the servers authorized to send emails from a domain.<br>- SRV: Application specific values that identify servers.<br>- TXT: Verifies email senders and application-specific values.<br>- A query type you define by using the DNS type ID, for example 28 for AAAA. The values must be defined as TYPENUMBER, where the NUMBER can be 1-65534, for example, TYPE28. For more information, see [List of DNS record types](https://en.wikipedia.org/wiki/List_of_DNS_record_types). |

Response (`DeleteFirewallRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRule` | [FirewallRule](shapes-1.md#firewallrule) |  | The specification for the firewall rule that you just deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteFirewallRuleGroup`

- Deletes the specified firewall rule group.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DeleteFirewallRuleGroup`
- CLI: `aws route53resolver delete-firewall-rule-group`
- boto3: `delete_firewall_rule_group` (client `route53resolver`)
- IAM actions: `route53resolver:DeleteFirewallRuleGroup`

Request (`DeleteFirewallRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group that you want to delete. |

Response (`DeleteFirewallRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRuleGroup` | [FirewallRuleGroup](shapes-1.md#firewallrulegroup) |  | A collection of rules used to filter DNS network traffic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteOutpostResolver`

- Deletes a Resolver on the Outpost.<br>Note:<br>This operation applies to first-generation Outposts only. On second-generation Outposts, Resolver is managed automatically by Amazon Web Services and can't be deleted directly. To opt out of Resolver on second-generation Outposts, contact Amazon Web Services Support.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DeleteOutpostResolver`
- CLI: `aws route53resolver delete-outpost-resolver`
- boto3: `delete_outpost_resolver` (client `route53resolver`)
- IAM actions: `route53resolver:DeleteOutpostResolver`

Request (`DeleteOutpostResolverRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64 | A unique string that identifies the Resolver on the Outpost. |

Response (`DeleteOutpostResolverResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OutpostResolver` | [OutpostResolver](shapes-1.md#outpostresolver) |  | Information about the `DeleteOutpostResolver` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResolverEndpoint`

- Deletes a Resolver endpoint. The effect of deleting a Resolver endpoint depends on whether it's an inbound or an outbound Resolver endpoint:<br>- Inbound: DNS queries from your network are no longer routed to the DNS service for the specified VPC.<br>- Outbound: DNS queries from a VPC are no longer routed to your network.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DeleteResolverEndpoint`
- CLI: `aws route53resolver delete-resolver-endpoint`
- boto3: `delete_resolver_endpoint` (client `route53resolver`)
- IAM actions: `route53resolver:DeleteResolverEndpoint`

Request (`DeleteResolverEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverEndpointId` | string | yes | length 1..64 | The ID of the Resolver endpoint that you want to delete. |

Response (`DeleteResolverEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverEndpoint` | [ResolverEndpoint](shapes-1.md#resolverendpoint) |  | Information about the `DeleteResolverEndpoint` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteResolverQueryLogConfig`

- Deletes a query logging configuration. When you delete a configuration, Resolver stops logging DNS queries for all of the Amazon VPCs that are associated with the configuration. This also applies if the query logging configuration is shared with other Amazon Web Services accounts, and the other accounts have associated VPCs with the shared configuration.<br>Before you can delete a query logging configuration, you must first disassociate all VPCs from the configuration. See [DisassociateResolverQueryLogConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_DisassociateResolverQueryLogConfig.html).<br>If you used Resource Access Manager (RAM) to share a query logging configuration with other accounts, you must stop sharing the configuration before you can delete a configuration. The accounts that you shared the configuration with can first disassociate VPCs that they associated with the configuration, but that's not necessary. If you stop sharing the configuration, those VPCs are automatically disassociated from the configuration.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DeleteResolverQueryLogConfig`
- CLI: `aws route53resolver delete-resolver-query-log-config`
- boto3: `delete_resolver_query_log_config` (client `route53resolver`)
- IAM actions: `route53resolver:DeleteResolverQueryLogConfig`

Request (`DeleteResolverQueryLogConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverQueryLogConfigId` | string | yes | length 1..64 | The ID of the query logging configuration that you want to delete. |

Response (`DeleteResolverQueryLogConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverQueryLogConfig` | [ResolverQueryLogConfig](shapes-1.md#resolverquerylogconfig) |  | Information about the query logging configuration that you deleted, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteResolverRule`

- Deletes a Resolver rule. Before you can delete a Resolver rule, you must disassociate it from all the VPCs that you associated the Resolver rule with. For more information, see [DisassociateResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_DisassociateResolverRule.html).
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DeleteResolverRule`
- CLI: `aws route53resolver delete-resolver-rule`
- boto3: `delete_resolver_rule` (client `route53resolver`)
- IAM actions: `route53resolver:DeleteResolverRule`

Request (`DeleteResolverRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverRuleId` | string | yes | length 1..64 | The ID of the Resolver rule that you want to delete. |

Response (`DeleteResolverRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverRule` | [ResolverRule](shapes-1.md#resolverrule) |  | Information about the `DeleteResolverRule` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DisassociateFirewallRuleGroup`

- Disassociates a FirewallRuleGroup from a VPC, to remove DNS filtering from the VPC.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DisassociateFirewallRuleGroup`
- CLI: `aws route53resolver disassociate-firewall-rule-group`
- boto3: `disassociate_firewall_rule_group` (client `route53resolver`)
- IAM actions: `route53resolver:DisassociateFirewallRuleGroup`

Request (`DisassociateFirewallRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupAssociationId` | string | yes | length 1..64 | The identifier of the FirewallRuleGroupAssociation. |

Response (`DisassociateFirewallRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRuleGroupAssociation` | [FirewallRuleGroupAssociation](shapes-1.md#firewallrulegroupassociation) |  | The firewall rule group association that you just removed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateResolverEndpointIpAddress`

- Removes IP addresses from an inbound or an outbound Resolver endpoint. If you want to remove more than one IP address, submit one `DisassociateResolverEndpointIpAddress` request for each IP address.<br>To add an IP address to an endpoint, see [AssociateResolverEndpointIpAddress](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_AssociateResolverEndpointIpAddress.html).
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DisassociateResolverEndpointIpAddress`
- CLI: `aws route53resolver disassociate-resolver-endpoint-ip-address`
- boto3: `disassociate_resolver_endpoint_ip_address` (client `route53resolver`)
- IAM actions: `route53resolver:DisassociateResolverEndpointIpAddress`

Request (`DisassociateResolverEndpointIpAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverEndpointId` | string | yes | length 1..64 | The ID of the Resolver endpoint that you want to disassociate an IP address from. |
| `IpAddress` | [IpAddressUpdate](shapes-1.md#ipaddressupdate) | yes |  | The IPv4 address that you want to remove from a Resolver endpoint. |

Response (`DisassociateResolverEndpointIpAddressResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverEndpoint` | [ResolverEndpoint](shapes-1.md#resolverendpoint) |  | The response to an `DisassociateResolverEndpointIpAddress` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DisassociateResolverQueryLogConfig`

- Disassociates a VPC from a query logging configuration.<br>Note:<br>Before you can delete a query logging configuration, you must first disassociate all VPCs from the configuration. If you used Resource Access Manager (RAM) to share a query logging configuration with other accounts, VPCs can be disassociated from the configuration in the following ways:<br>- The accounts that you shared the configuration with can disassociate VPCs from the configuration.<br>- You can stop sharing the configuration.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DisassociateResolverQueryLogConfig`
- CLI: `aws route53resolver disassociate-resolver-query-log-config`
- boto3: `disassociate_resolver_query_log_config` (client `route53resolver`)
- IAM actions: `route53resolver:DisassociateResolverQueryLogConfig`

Request (`DisassociateResolverQueryLogConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverQueryLogConfigId` | string | yes | length 1..64 | The ID of the query logging configuration that you want to disassociate a specified VPC from. |
| `ResourceId` | string | yes | length 1..64 | The ID of the Amazon VPC that you want to disassociate from a specified query logging configuration. |

Response (`DisassociateResolverQueryLogConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverQueryLogConfigAssociation` | [ResolverQueryLogConfigAssociation](shapes-1.md#resolverquerylogconfigassociation) |  | A complex type that contains settings for the association that you deleted between an Amazon VPC and a query logging configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DisassociateResolverRule`

- Removes the association between a specified Resolver rule and a specified VPC.<br>Important:<br>If you disassociate a Resolver rule from a VPC, Resolver stops forwarding DNS queries for the domain name that you specified in the Resolver rule.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.DisassociateResolverRule`
- CLI: `aws route53resolver disassociate-resolver-rule`
- boto3: `disassociate_resolver_rule` (client `route53resolver`)
- IAM actions: `route53resolver:DisassociateResolverRule`

Request (`DisassociateResolverRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VPCId` | string | yes | length 1..64 | The ID of the VPC that you want to disassociate the Resolver rule from. |
| `ResolverRuleId` | string | yes | length 1..64 | The ID of the Resolver rule that you want to disassociate from the specified VPC. |

Response (`DisassociateResolverRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverRuleAssociation` | [ResolverRuleAssociation](shapes-1.md#resolverruleassociation) |  | Information about the `DisassociateResolverRule` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetFirewallConfig`

- Retrieves the configuration of the firewall behavior provided by DNS Firewall for a single VPC from Amazon Virtual Private Cloud (Amazon VPC).
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetFirewallConfig`
- CLI: `aws route53resolver get-firewall-config`
- boto3: `get_firewall_config` (client `route53resolver`)
- IAM actions: `route53resolver:GetFirewallConfig`

Request (`GetFirewallConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..64 | The ID of the VPC from Amazon VPC that the configuration is for. |

Response (`GetFirewallConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallConfig` | [FirewallConfig](shapes-1.md#firewallconfig) |  | Configuration of the firewall behavior provided by DNS Firewall for a single VPC from AmazonVPC. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFirewallDomainList`

- Retrieves the specified firewall domain list.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetFirewallDomainList`
- CLI: `aws route53resolver get-firewall-domain-list`
- boto3: `get_firewall_domain_list` (client `route53resolver`)
- IAM actions: `route53resolver:GetFirewallDomainList`

Request (`GetFirewallDomainListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallDomainListId` | string | yes | length 1..64 | The ID of the domain list. |

Response (`GetFirewallDomainListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallDomainList` | [FirewallDomainList](shapes-1.md#firewalldomainlist) |  | The domain list that you requested. |
| `FirewallRuleGroupId` | string | length 1..64 | For an AutoAllowlist domain list, the ID of the firewall rule group that contains the AutoAllowlist rule that owns this domain list. Present only when `ManagedListType` is `AUTOALLOWLIST`. |
| `FirewallThreatProtectionId` | string | length 1..64 | For an AutoAllowlist domain list, the threat protection ID of the AutoAllowlist rule that owns this domain list. Provide it to ListFirewallRuleDomains to review the observed, allowed, and denied domains. Present only when `ManagedListType` is `AUTOALLOWLIST`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetFirewallRuleGroup`

- Retrieves the specified firewall rule group.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetFirewallRuleGroup`
- CLI: `aws route53resolver get-firewall-rule-group`
- boto3: `get_firewall_rule_group` (client `route53resolver`)
- IAM actions: `route53resolver:AssociateFirewallRuleGroupWithService`, `route53resolver:GetFirewallRuleGroup`

Request (`GetFirewallRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group. |

Response (`GetFirewallRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRuleGroup` | [FirewallRuleGroup](shapes-1.md#firewallrulegroup) |  | A collection of rules used to filter DNS network traffic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetFirewallRuleGroupAssociation`

- Retrieves a firewall rule group association, which enables DNS filtering for a VPC with one rule group. A VPC can have more than one firewall rule group association, and a rule group can be associated with more than one VPC.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetFirewallRuleGroupAssociation`
- CLI: `aws route53resolver get-firewall-rule-group-association`
- boto3: `get_firewall_rule_group_association` (client `route53resolver`)
- IAM actions: `route53resolver:GetFirewallRuleGroupAssociation`

Request (`GetFirewallRuleGroupAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupAssociationId` | string | yes | length 1..64 | The identifier of the FirewallRuleGroupAssociation. |

Response (`GetFirewallRuleGroupAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRuleGroupAssociation` | [FirewallRuleGroupAssociation](shapes-1.md#firewallrulegroupassociation) |  | The association that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetFirewallRuleGroupPolicy`

- Returns the Identity and Access Management (Amazon Web Services IAM) policy for sharing the specified rule group. You can use the policy to share the rule group using Resource Access Manager (RAM).
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetFirewallRuleGroupPolicy`
- CLI: `aws route53resolver get-firewall-rule-group-policy`
- boto3: `get_firewall_rule_group_policy` (client `route53resolver`)
- IAM actions: `route53resolver:GetFirewallRuleGroupPolicy`

Request (`GetFirewallRuleGroupPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..255 | The ARN (Amazon Resource Name) for the rule group. |

Response (`GetFirewallRuleGroupPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRuleGroupPolicy` | string | length 0..30000 | The Identity and Access Management (Amazon Web Services IAM) policy for sharing the specified rule group. You can use the policy to share the rule group using Resource Access Manager (RAM). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetOutpostResolver`

- Gets information about a specified Resolver on the Outpost, such as its instance count and type, name, and the current status of the Resolver.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetOutpostResolver`
- CLI: `aws route53resolver get-outpost-resolver`
- boto3: `get_outpost_resolver` (client `route53resolver`)
- IAM actions: `route53resolver:GetOutpostResolver`

Request (`GetOutpostResolverRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64 | The ID of the Resolver on the Outpost. |

Response (`GetOutpostResolverResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OutpostResolver` | [OutpostResolver](shapes-1.md#outpostresolver) |  | Information about the `GetOutpostResolver` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResolverConfig`

- Retrieves the behavior configuration of Route 53 Resolver behavior for a single VPC from Amazon Virtual Private Cloud.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetResolverConfig`
- CLI: `aws route53resolver get-resolver-config`
- boto3: `get_resolver_config` (client `route53resolver`)
- IAM actions: `route53resolver:GetResolverConfig`

Request (`GetResolverConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..64 | Resource ID of the Amazon VPC that you want to get information about. |

Response (`GetResolverConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverConfig` | [ResolverConfig](shapes-1.md#resolverconfig) |  | Information about the behavior configuration of Route 53 Resolver behavior for the VPC you specified in the `GetResolverConfig` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResolverDnssecConfig`

- Gets DNSSEC validation information for a specified resource.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetResolverDnssecConfig`
- CLI: `aws route53resolver get-resolver-dnssec-config`
- boto3: `get_resolver_dnssec_config` (client `route53resolver`)
- IAM actions: `route53resolver:GetResolverDnssecConfig`

Request (`GetResolverDnssecConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..64 | The ID of the virtual private cloud (VPC) for the DNSSEC validation status. |

Response (`GetResolverDnssecConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverDNSSECConfig` | [ResolverDnssecConfig](shapes-1.md#resolverdnssecconfig) |  | The information about a configuration for DNSSEC validation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetResolverEndpoint`

- Gets information about a specified Resolver endpoint, such as whether it's an inbound or an outbound Resolver endpoint, and the current status of the endpoint.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetResolverEndpoint`
- CLI: `aws route53resolver get-resolver-endpoint`
- boto3: `get_resolver_endpoint` (client `route53resolver`)
- IAM actions: `route53resolver:GetResolverEndpoint`

Request (`GetResolverEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverEndpointId` | string | yes | length 1..64 | The ID of the Resolver endpoint that you want to get information about. |

Response (`GetResolverEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverEndpoint` | [ResolverEndpoint](shapes-1.md#resolverendpoint) |  | Information about the Resolver endpoint that you specified in a `GetResolverEndpoint` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetResolverQueryLogConfig`

- Gets information about a specified Resolver query logging configuration, such as the number of VPCs that the configuration is logging queries for and the location that logs are sent to.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetResolverQueryLogConfig`
- CLI: `aws route53resolver get-resolver-query-log-config`
- boto3: `get_resolver_query_log_config` (client `route53resolver`)
- IAM actions: `route53resolver:GetResolverQueryLogConfig`

Request (`GetResolverQueryLogConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverQueryLogConfigId` | string | yes | length 1..64 | The ID of the Resolver query logging configuration that you want to get information about. |

Response (`GetResolverQueryLogConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverQueryLogConfig` | [ResolverQueryLogConfig](shapes-1.md#resolverquerylogconfig) |  | Information about the Resolver query logging configuration that you specified in a `GetQueryLogConfig` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetResolverQueryLogConfigAssociation`

- Gets information about a specified association between a Resolver query logging configuration and an Amazon VPC. When you associate a VPC with a query logging configuration, Resolver logs DNS queries that originate in that VPC.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetResolverQueryLogConfigAssociation`
- CLI: `aws route53resolver get-resolver-query-log-config-association`
- boto3: `get_resolver_query_log_config_association` (client `route53resolver`)
- IAM actions: `route53resolver:GetResolverQueryLogConfigAssociation`

Request (`GetResolverQueryLogConfigAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverQueryLogConfigAssociationId` | string | yes | length 1..64 | The ID of the Resolver query logging configuration association that you want to get information about. |

Response (`GetResolverQueryLogConfigAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverQueryLogConfigAssociation` | [ResolverQueryLogConfigAssociation](shapes-1.md#resolverquerylogconfigassociation) |  | Information about the Resolver query logging configuration association that you specified in a `GetQueryLogConfigAssociation` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetResolverQueryLogConfigPolicy`

- Gets information about a query logging policy. A query logging policy specifies the Resolver query logging operations and resources that you want to allow another Amazon Web Services account to be able to use.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetResolverQueryLogConfigPolicy`
- CLI: `aws route53resolver get-resolver-query-log-config-policy`
- boto3: `get_resolver_query_log_config_policy` (client `route53resolver`)
- IAM actions: `route53resolver:GetResolverQueryLogConfigPolicy`

Request (`GetResolverQueryLogConfigPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..255 | The ARN of the query logging configuration that you want to get the query logging policy for. |

Response (`GetResolverQueryLogConfigPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverQueryLogConfigPolicy` | string | length 0..30000 | Information about the query logging policy for the query logging configuration that you specified in a `GetResolverQueryLogConfigPolicy` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `GetResolverRule`

- Gets information about a specified Resolver rule, such as the domain name that the rule forwards DNS queries for and the ID of the outbound Resolver endpoint that the rule is associated with.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetResolverRule`
- CLI: `aws route53resolver get-resolver-rule`
- boto3: `get_resolver_rule` (client `route53resolver`)
- IAM actions: `route53resolver:GetResolverRule`

Request (`GetResolverRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverRuleId` | string | yes | length 1..64 | The ID of the Resolver rule that you want to get information about. |

Response (`GetResolverRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverRule` | [ResolverRule](shapes-1.md#resolverrule) |  | Information about the Resolver rule that you specified in a `GetResolverRule` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetResolverRuleAssociation`

- Gets information about an association between a specified Resolver rule and a VPC. You associate a Resolver rule and a VPC using [AssociateResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_AssociateResolverRule.html).
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetResolverRuleAssociation`
- CLI: `aws route53resolver get-resolver-rule-association`
- boto3: `get_resolver_rule_association` (client `route53resolver`)
- IAM actions: `route53resolver:GetResolverRuleAssociation`

Request (`GetResolverRuleAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverRuleAssociationId` | string | yes | length 1..64 | The ID of the Resolver rule association that you want to get information about. |

Response (`GetResolverRuleAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverRuleAssociation` | [ResolverRuleAssociation](shapes-1.md#resolverruleassociation) |  | Information about the Resolver rule association that you specified in a `GetResolverRuleAssociation` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetResolverRulePolicy`

- Gets information about the Resolver rule policy for a specified rule. A Resolver rule policy includes the rule that you want to share with another account, the account that you want to share the rule with, and the Resolver operations that you want to allow the account to use.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.GetResolverRulePolicy`
- CLI: `aws route53resolver get-resolver-rule-policy`
- boto3: `get_resolver_rule_policy` (client `route53resolver`)
- IAM actions: `route53resolver:GetResolverRulePolicy`

Request (`GetResolverRulePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..255 | The ID of the Resolver rule that you want to get the Resolver rule policy for. |

Response (`GetResolverRulePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverRulePolicy` | string | length 0..30000 | The Resolver rule policy for the rule that you specified in a `GetResolverRulePolicy` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `ImportFirewallDomains`

- Imports domain names from a file into a domain list, for use in a DNS firewall rule group.<br>You can't import into an AutoAllowlist rule's managed domain list. To seed such a list, specify `ImportFromFirewallDomainListId` when you create the rule.<br>Each domain specification in your domain list must satisfy the following requirements:<br>- It can optionally start with `*` (asterisk).<br>- With the exception of the optional starting asterisk, it must only contain the following characters: `A-Z`, `a-z`, `0-9`, `-` (hyphen).<br>- It must be from 1-255 characters in length.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ImportFirewallDomains`
- CLI: `aws route53resolver import-firewall-domains`
- boto3: `import_firewall_domains` (client `route53resolver`)
- IAM actions: `route53resolver:ImportFirewallDomains`

Request (`ImportFirewallDomainsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallDomainListId` | string | yes | length 1..64 | The ID of the domain list that you want to modify with the import operation. |
| `Operation` | [FirewallDomainImportOperation](shapes-1.md#firewalldomainimportoperation) | yes |  | What you want DNS Firewall to do with the domains that are listed in the file. This must be set to `REPLACE`, which updates the domain list to exactly match the list in the file. |
| `DomainFileUrl` | string | yes | length 1..1024 | The fully qualified URL or URI of the file stored in Amazon Simple Storage Service (Amazon S3) that contains the list of domains to import.<br>The file must be in an S3 bucket that's in the same Region as your DNS Firewall. The file must be a text file and must contain a single domain per line. |

Response (`ImportFirewallDomainsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..64 | The Id of the firewall domain list that DNS Firewall just updated. |
| `Name` | string | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the domain list. |
| `Status` | [FirewallDomainListStatus](shapes-1.md#firewalldomainliststatus) |  | Status of the import request. |
| `StatusMessage` | string | length 0..255 | Additional information about the status of the list, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallConfigs`

- Retrieves the firewall configurations that you have defined. DNS Firewall uses the configurations to manage firewall behavior for your VPCs.<br>A single call might return only a partial list of the configurations. For information, see `MaxResults`.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListFirewallConfigs`
- CLI: `aws route53resolver list-firewall-configs`
- boto3: `list_firewall_configs` (client `route53resolver`)
- IAM actions: `route53resolver:ListFirewallConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FirewallConfigs`, pageSize `MaxResults`

Request (`ListFirewallConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 5..10 | The maximum number of objects that you want Resolver to return for this request. If more objects are available, in the response, Resolver provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects.<br>If you don't specify a value for `MaxResults`, Resolver returns up to 100 objects. |
| `NextToken` | string | no |  | For the first call to this list request, omit this value.<br>When you request a list of objects, Resolver returns at most the number of objects specified in `MaxResults`. If more objects are available for retrieval, Resolver returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request. |

Response (`ListFirewallConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If objects are still available for retrieval, Resolver returns this token in the response. To retrieve the next batch of objects, provide this token in your next request. |
| `FirewallConfigs` | list<[FirewallConfig](shapes-1.md#firewallconfig)> |  | The configurations for the firewall behavior provided by DNS Firewall for VPCs from Amazon Virtual Private Cloud (Amazon VPC). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallDomainLists`

- Retrieves the firewall domain lists that you have defined. For each firewall domain list, you can retrieve the domains that are defined for a list by calling ListFirewallDomains.<br>A single call to this list operation might return only a partial list of the domain lists. For information, see `MaxResults`.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListFirewallDomainLists`
- CLI: `aws route53resolver list-firewall-domain-lists`
- boto3: `list_firewall_domain_lists` (client `route53resolver`)
- IAM actions: `route53resolver:ListFirewallDomainLists`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FirewallDomainLists`, pageSize `MaxResults`

Request (`ListFirewallDomainListsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Resolver to return for this request. If more objects are available, in the response, Resolver provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects.<br>If you don't specify a value for `MaxResults`, Resolver returns up to 100 objects. |
| `NextToken` | string | no |  | For the first call to this list request, omit this value.<br>When you request a list of objects, Resolver returns at most the number of objects specified in `MaxResults`. If more objects are available for retrieval, Resolver returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request. |

Response (`ListFirewallDomainListsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If objects are still available for retrieval, Resolver returns this token in the response. To retrieve the next batch of objects, provide this token in your next request. |
| `FirewallDomainLists` | list<[FirewallDomainListMetadata](shapes-1.md#firewalldomainlistmetadata)> |  | A list of the domain lists that you have defined.<br>This might be a partial list of the domain lists that you've defined. For information, see `MaxResults`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallDomains`

- Retrieves the domains that you have defined for the specified firewall domain list.<br>A single call might return only a partial list of the domains. For information, see `MaxResults`.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListFirewallDomains`
- CLI: `aws route53resolver list-firewall-domains`
- boto3: `list_firewall_domains` (client `route53resolver`)
- IAM actions: `route53resolver:ListFirewallDomains`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Domains`, pageSize `MaxResults`

Request (`ListFirewallDomainsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallDomainListId` | string | yes | length 1..64 | The ID of the domain list whose domains you want to retrieve. |
| `MaxResults` | integer | no | range 1..5000 | The maximum number of objects that you want Resolver to return for this request. If more objects are available, in the response, Resolver provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects.<br>If you don't specify a value for `MaxResults`, Resolver returns up to 100 objects. |
| `NextToken` | string | no |  | For the first call to this list request, omit this value.<br>When you request a list of objects, Resolver returns at most the number of objects specified in `MaxResults`. If more objects are available for retrieval, Resolver returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request. |

Response (`ListFirewallDomainsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If objects are still available for retrieval, Resolver returns this token in the response. To retrieve the next batch of objects, provide this token in your next request. |
| `Domains` | list<string> |  | A list of the domains in the firewall domain list.<br>This might be a partial list of the domains that you've defined in the domain list. For information, see `MaxResults`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallRuleDomains`

- Retrieves the domains of an AutoAllowlist firewall rule. Only the owner of the rule group can call this operation. Results are paginated. Use `MaxResults` and `NextToken` to retrieve additional domains.<br>Identify the rule by `FirewallThreatProtectionId` to get the domains that DNS Firewall observed in the VPCs that use the rule group, through a rule group association or through a Route 53 Profile that includes the rule group, including VPCs in other accounts. Each domain is returned with its `DomainStatus` and request counts. Use `QueryOptions` to filter and sort the results.<br>Identify the rule's managed domain list by `FirewallDomainListId` to get the domains that the rule currently allows. For any other domain list, use ListFirewallDomains.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListFirewallRuleDomains`
- CLI: `aws route53resolver list-firewall-rule-domains`
- boto3: `list_firewall_rule_domains` (client `route53resolver`)
- IAM actions: `route53resolver:ListFirewallRuleDomains`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Domains`, pageSize `MaxResults`

Request (`ListFirewallRuleDomainsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group that contains the rule. |
| `FirewallThreatProtectionId` | string | no | length 1..64 | The threat protection ID that identifies an AutoAllowlist rule. Provide this to list an AutoAllowlist rule's domains. Specify either `FirewallThreatProtectionId` or `FirewallDomainListId`, but not both. |
| `FirewallDomainListId` | string | no | length 1..64 | The ID of the AutoAllowlist rule's managed domain list. Provide this to list the domains that the rule currently allows. Only the AutoAllowlist rule's managed domain list is accepted. In this mode, each returned domain includes only `DomainName`, which ends with a trailing period (for example, `example.com.`), and you can't specify `QueryOptions`. Specify either `FirewallThreatProtectionId` or `FirewallDomainListId`, but not both. |
| `QueryOptions` | [ListFirewallRuleDomainsQueryOptions](shapes-1.md#listfirewallruledomainsqueryoptions) | no |  | Optional filters and sort order for the returned domains. If you don't specify this, the operation returns the `OBSERVED` domains sorted by `TIME_ADDED` in descending order. Valid only with `FirewallThreatProtectionId`. See ListFirewallRuleDomainsQueryOptions. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of domains that you want to return in a single call. If more domains remain than can be returned, the response includes a `NextToken` value that you can use in a subsequent call to get the next batch. The default is 100. |
| `NextToken` | string | no |  | For the first call to this operation, omit this value. If more domains remain than can be returned in a single call, the response includes a `NextToken` value. In your next call, specify that value to get the next batch of domains. |

Response (`ListFirewallRuleDomainsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Domains` | list<[FirewallRuleDomain](shapes-1.md#firewallruledomain)> |  | The domains for the rule. See FirewallRuleDomain. |
| `NextToken` | string |  | If more domains remain than were returned in this response, DNS Firewall provides a `NextToken` value that you can use in a subsequent call to get the next batch of domains. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallRuleGroupAssociations`

- Retrieves the firewall rule group associations that you have defined. Each association enables DNS filtering for a VPC with one rule group.<br>A single call might return only a partial list of the associations. For information, see `MaxResults`.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListFirewallRuleGroupAssociations`
- CLI: `aws route53resolver list-firewall-rule-group-associations`
- boto3: `list_firewall_rule_group_associations` (client `route53resolver`)
- IAM actions: `route53resolver:ListFirewallRuleGroupAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FirewallRuleGroupAssociations`, pageSize `MaxResults`

Request (`ListFirewallRuleGroupAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupId` | string | no | length 1..64 | The unique identifier of the firewall rule group that you want to retrieve the associations for. Leave this blank to retrieve associations for any rule group. |
| `VpcId` | string | no | length 1..64 | The unique identifier of the VPC that you want to retrieve the associations for. Leave this blank to retrieve associations for any VPC. |
| `Priority` | integer | no |  | The setting that determines the processing order of the rule group among the rule groups that are associated with a single VPC. DNS Firewall filters VPC traffic starting from the rule group with the lowest numeric priority setting. |
| `Status` | [FirewallRuleGroupAssociationStatus](shapes-1.md#firewallrulegroupassociationstatus) | no |  | The association `Status` setting that you want DNS Firewall to filter on for the list. If you don't specify this, then DNS Firewall returns all associations, regardless of status. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Resolver to return for this request. If more objects are available, in the response, Resolver provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects.<br>If you don't specify a value for `MaxResults`, Resolver returns up to 100 objects. |
| `NextToken` | string | no |  | For the first call to this list request, omit this value.<br>When you request a list of objects, Resolver returns at most the number of objects specified in `MaxResults`. If more objects are available for retrieval, Resolver returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request. |

Response (`ListFirewallRuleGroupAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If objects are still available for retrieval, Resolver returns this token in the response. To retrieve the next batch of objects, provide this token in your next request. |
| `FirewallRuleGroupAssociations` | list<[FirewallRuleGroupAssociation](shapes-1.md#firewallrulegroupassociation)> |  | A list of your firewall rule group associations.<br>This might be a partial list of the associations that you have defined. For information, see `MaxResults`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallRuleGroups`

- Retrieves the minimal high-level information for the rule groups that you have defined.<br>A single call might return only a partial list of the rule groups. For information, see `MaxResults`.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListFirewallRuleGroups`
- CLI: `aws route53resolver list-firewall-rule-groups`
- boto3: `list_firewall_rule_groups` (client `route53resolver`)
- IAM actions: `route53resolver:ListFirewallRuleGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FirewallRuleGroups`, pageSize `MaxResults`

Request (`ListFirewallRuleGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Resolver to return for this request. If more objects are available, in the response, Resolver provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects.<br>If you don't specify a value for `MaxResults`, Resolver returns up to 100 objects. |
| `NextToken` | string | no |  | For the first call to this list request, omit this value.<br>When you request a list of objects, Resolver returns at most the number of objects specified in `MaxResults`. If more objects are available for retrieval, Resolver returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request. |

Response (`ListFirewallRuleGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If objects are still available for retrieval, Resolver returns this token in the response. To retrieve the next batch of objects, provide this token in your next request. |
| `FirewallRuleGroups` | list<[FirewallRuleGroupMetadata](shapes-1.md#firewallrulegroupmetadata)> |  | A list of your firewall rule groups.<br>This might be a partial list of the rule groups that you have defined. For information, see `MaxResults`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallRuleTypes`

- Retrieves the rule-type variants that can be used in the `FirewallRuleType` field of CreateFirewallRule and UpdateFirewallRule. Each returned FirewallRuleTypeDefinition identifies one variant + value combination — for example, `FirewallAdvancedContentCategory` + `VIOLENCE_AND_HATE_SPEECH`, or `PartnerThreatProtection` + a partner-managed feed.<br>The supported `RuleType` filter values are `FirewallAdvancedContentCategory`, `FirewallAdvancedThreatCategory`, `DnsThreatProtection`, and `PartnerThreatProtection`. When a returned definition's variant requires an external subscription (currently only `PartnerThreatProtection`), the response also includes a SubscriptionInfo identifying the Amazon Web Services Marketplace product that backs it; absence of `SubscriptionInfo` means the variant is fully managed by Amazon Web Services and requires no separate subscription.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListFirewallRuleTypes`
- CLI: `aws route53resolver list-firewall-rule-types`
- boto3: `list_firewall_rule_types` (client `route53resolver`)
- IAM actions: `route53resolver:ListFirewallRuleTypes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FirewallRuleTypes`, pageSize `MaxResults`

Request (`ListFirewallRuleTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleType` | string | no | length 0..128 | An optional filter that restricts the response to a single FirewallRuleType variant. Supported values: `FirewallAdvancedContentCategory`, `FirewallAdvancedThreatCategory`, `DnsThreatProtection`, and `PartnerThreatProtection`. If omitted, definitions across all variants are returned. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Resolver to return for this request. If more objects are available, in the response, Resolver provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `NextToken` | string | no |  | For the first call to this list request, omit this value. When you request a list of objects, Resolver returns at most the number of objects specified in `MaxResults`. If more objects are available for retrieval, Resolver provides a `NextToken` value in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request. |

Response (`ListFirewallRuleTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRuleTypes` | list<[FirewallRuleTypeDefinition](shapes-1.md#firewallruletypedefinition)> |  | A list of the available rule type definitions. |
| `NextToken` | string |  | If objects are still available for retrieval, Resolver returns this token in the response. To retrieve the next batch of objects, provide this token in your next request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallRules`

- Retrieves the firewall rules that you have defined for the specified firewall rule group. DNS Firewall uses the rules in a rule group to filter DNS network traffic for a VPC.<br>A single call might return only a partial list of the rules. For information, see `MaxResults`.<br>For rules that require asynchronous provisioning, the response includes `Status` (see FirewallRule) and, on failure, `StatusMessage` with the reason.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListFirewallRules`
- CLI: `aws route53resolver list-firewall-rules`
- boto3: `list_firewall_rules` (client `route53resolver`)
- IAM actions: `route53resolver:ListFirewallRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FirewallRules`, pageSize `MaxResults`

Request (`ListFirewallRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group that you want to retrieve the rules for. |
| `Priority` | integer | no |  | Optional additional filter for the rules to retrieve.<br>The setting that determines the processing order of the rules in a rule group. DNS Firewall processes the rules in a rule group by order of priority, starting from the lowest setting. |
| `Action` | [Action](shapes-1.md#action) | no |  | Optional additional filter for the rules to retrieve.<br>The action that DNS Firewall should take on a DNS query when it matches one of the domains in the rule's domain list, or a threat in a DNS Firewall Advanced rule:<br>- `ALLOW` - Permit the request to go through. Not availabe for DNS Firewall Advanced rules.<br>- `ALERT` - Permit the request to go through but send an alert to the logs.<br>- `BLOCK` - Disallow the request. If this is specified, additional handling details are provided in the rule's `BlockResponse` setting. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of objects that you want Resolver to return for this request. If more objects are available, in the response, Resolver provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects.<br>If you don't specify a value for `MaxResults`, Resolver returns up to 100 objects. |
| `NextToken` | string | no |  | For the first call to this list request, omit this value.<br>When you request a list of objects, Resolver returns at most the number of objects specified in `MaxResults`. If more objects are available for retrieval, Resolver returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request. |

Response (`ListFirewallRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If objects are still available for retrieval, Resolver returns this token in the response. To retrieve the next batch of objects, provide this token in your next request. |
| `FirewallRules` | list<[FirewallRule](shapes-1.md#firewallrule)> |  | A list of the rules that you have defined.<br>This might be a partial list of the firewall rules that you've defined. For information, see `MaxResults`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListOutpostResolvers`

- Lists all the Resolvers on Outposts that were created using the current Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListOutpostResolvers`
- CLI: `aws route53resolver list-outpost-resolvers`
- boto3: `list_outpost_resolvers` (client `route53resolver`)
- IAM actions: `route53resolver:ListOutpostResolvers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OutpostResolvers`, pageSize `MaxResults`

Request (`ListOutpostResolversRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutpostArn` | string | no | length 1..255; pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | The Amazon Resource Name (ARN) of the Outpost. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of Resolvers on the Outpost that you want to return in the response to a `ListOutpostResolver` request. If you don't specify a value for `MaxResults`, the request returns up to 100 Resolvers. |
| `NextToken` | string | no |  | For the first `ListOutpostResolver` request, omit this value. |

Response (`ListOutpostResolversResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OutpostResolvers` | list<[OutpostResolver](shapes-1.md#outpostresolver)> |  | The Resolvers on Outposts that were created by using the current Amazon Web Services account, and that match the specified filters, if any. |
| `NextToken` | string |  | If more than `MaxResults` Resolvers match the specified criteria, you can submit another `ListOutpostResolver` request to get the next group of results. In the next request, specify the value of `NextToken` from the previous response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResolverConfigs`

- Retrieves the Resolver configurations that you have defined. Route 53 Resolver uses the configurations to manage DNS resolution behavior for your VPCs.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListResolverConfigs`
- CLI: `aws route53resolver list-resolver-configs`
- boto3: `list_resolver_configs` (client `route53resolver`)
- IAM actions: `route53resolver:ListResolverConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResolverConfigs`, pageSize `MaxResults`

Request (`ListResolverConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 5..100 | The maximum number of Resolver configurations that you want to return in the response to a `ListResolverConfigs` request. If you don't specify a value for `MaxResults`, up to 100 Resolver configurations are returned. |
| `NextToken` | string | no |  | (Optional) If the current Amazon Web Services account has more than `MaxResults` Resolver configurations, use `NextToken` to get the second and subsequent pages of results.<br>For the first `ListResolverConfigs` request, omit this value.<br>For the second and subsequent requests, get the value of `NextToken` from the previous response and specify that value for `NextToken` in the request. |

Response (`ListResolverConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If a response includes the last of the Resolver configurations that are associated with the current Amazon Web Services account, `NextToken` doesn't appear in the response.<br>If a response doesn't include the last of the configurations, you can get more configurations by submitting another `ListResolverConfigs` request. Get the value of `NextToken` that Amazon Route 53 returned in the previous response and include it in `NextToken` in the next request. |
| `ResolverConfigs` | list<[ResolverConfig](shapes-1.md#resolverconfig)> |  | An array that contains one `ResolverConfigs` element for each Resolver configuration that is associated with the current Amazon Web Services account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResolverDnssecConfigs`

- Lists the configurations for DNSSEC validation that are associated with the current Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListResolverDnssecConfigs`
- CLI: `aws route53resolver list-resolver-dnssec-configs`
- boto3: `list_resolver_dnssec_configs` (client `route53resolver`)
- IAM actions: `route53resolver:ListResolverDnssecConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResolverDnssecConfigs`, pageSize `MaxResults`

Request (`ListResolverDnssecConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | Optional: An integer that specifies the maximum number of DNSSEC configuration results that you want Amazon Route 53 to return. If you don't specify a value for `MaxResults`, Route 53 returns up to 100 configuration per page. |
| `NextToken` | string | no |  | (Optional) If the current Amazon Web Services account has more than `MaxResults` DNSSEC configurations, use `NextToken` to get the second and subsequent pages of results.<br>For the first `ListResolverDnssecConfigs` request, omit this value.<br>For the second and subsequent requests, get the value of `NextToken` from the previous response and specify that value for `NextToken` in the request. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An optional specification to return a subset of objects. |

Response (`ListResolverDnssecConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If a response includes the last of the DNSSEC configurations that are associated with the current Amazon Web Services account, `NextToken` doesn't appear in the response.<br>If a response doesn't include the last of the configurations, you can get more configurations by submitting another [ListResolverDnssecConfigs](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListResolverDnssecConfigs.html) request. Get the value of `NextToken` that Amazon Route 53 returned in the previous response and include it in `NextToken` in the next request. |
| `ResolverDnssecConfigs` | list<[ResolverDnssecConfig](shapes-1.md#resolverdnssecconfig)> |  | An array that contains one [ResolverDnssecConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ResolverDnssecConfig.html) element for each configuration for DNSSEC validation that is associated with the current Amazon Web Services account. It doesn't contain disabled DNSSEC configurations for the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListResolverEndpointIpAddresses`

- Gets the IP addresses for a specified Resolver endpoint.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListResolverEndpointIpAddresses`
- CLI: `aws route53resolver list-resolver-endpoint-ip-addresses`
- boto3: `list_resolver_endpoint_ip_addresses` (client `route53resolver`)
- IAM actions: `route53resolver:ListResolverEndpointIpAddresses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpAddresses`, pageSize `MaxResults`

Request (`ListResolverEndpointIpAddressesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverEndpointId` | string | yes | length 1..64 | The ID of the Resolver endpoint that you want to get IP addresses for. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of IP addresses that you want to return in the response to a `ListResolverEndpointIpAddresses` request. If you don't specify a value for `MaxResults`, Resolver returns up to 100 IP addresses. |
| `NextToken` | string | no |  | For the first `ListResolverEndpointIpAddresses` request, omit this value.<br>If the specified Resolver endpoint has more than `MaxResults` IP addresses, you can submit another `ListResolverEndpointIpAddresses` request to get the next group of IP addresses. In the next request, specify the value of `NextToken` from the previous response. |

Response (`ListResolverEndpointIpAddressesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If the specified endpoint has more than `MaxResults` IP addresses, you can submit another `ListResolverEndpointIpAddresses` request to get the next group of IP addresses. In the next request, specify the value of `NextToken` from the previous response. |
| `MaxResults` | integer | range 1..100 | The value that you specified for `MaxResults` in the request. |
| `IpAddresses` | list<[IpAddressResponse](shapes-1.md#ipaddressresponse)> |  | Information about the IP addresses in your VPC that DNS queries originate from (for outbound endpoints) or that you forward DNS queries to (for inbound endpoints). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListResolverEndpoints`

- Lists all the Resolver endpoints that were created using the current Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListResolverEndpoints`
- CLI: `aws route53resolver list-resolver-endpoints`
- boto3: `list_resolver_endpoints` (client `route53resolver`)
- IAM actions: `route53resolver:ListResolverEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResolverEndpoints`, pageSize `MaxResults`

Request (`ListResolverEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of Resolver endpoints that you want to return in the response to a `ListResolverEndpoints` request. If you don't specify a value for `MaxResults`, Resolver returns up to 100 Resolver endpoints. |
| `NextToken` | string | no |  | For the first `ListResolverEndpoints` request, omit this value.<br>If you have more than `MaxResults` Resolver endpoints, you can submit another `ListResolverEndpoints` request to get the next group of Resolver endpoints. In the next request, specify the value of `NextToken` from the previous response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An optional specification to return a subset of Resolver endpoints, such as all inbound Resolver endpoints.<br>Note:<br>If you submit a second or subsequent `ListResolverEndpoints` request and specify the `NextToken` parameter, you must use the same values for `Filters`, if any, as in the previous request. |

Response (`ListResolverEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If more than `MaxResults` IP addresses match the specified criteria, you can submit another `ListResolverEndpoint` request to get the next group of results. In the next request, specify the value of `NextToken` from the previous response. |
| `MaxResults` | integer | range 1..100 | The value that you specified for `MaxResults` in the request. |
| `ResolverEndpoints` | list<[ResolverEndpoint](shapes-1.md#resolverendpoint)> |  | The Resolver endpoints that were created by using the current Amazon Web Services account, and that match the specified filters, if any. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListResolverQueryLogConfigAssociations`

- Lists information about associations between Amazon VPCs and query logging configurations.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListResolverQueryLogConfigAssociations`
- CLI: `aws route53resolver list-resolver-query-log-config-associations`
- boto3: `list_resolver_query_log_config_associations` (client `route53resolver`)
- IAM actions: `route53resolver:ListResolverQueryLogConfigAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResolverQueryLogConfigAssociations`, pageSize `MaxResults`

Request (`ListResolverQueryLogConfigAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of query logging associations that you want to return in the response to a `ListResolverQueryLogConfigAssociations` request. If you don't specify a value for `MaxResults`, Resolver returns up to 100 query logging associations. |
| `NextToken` | string | no |  | For the first `ListResolverQueryLogConfigAssociations` request, omit this value.<br>If there are more than `MaxResults` query logging associations that match the values that you specify for `Filters`, you can submit another `ListResolverQueryLogConfigAssociations` request to get the next group of associations. In the next request, specify the value of `NextToken` from the previous response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An optional specification to return a subset of query logging associations.<br>Note:<br>If you submit a second or subsequent `ListResolverQueryLogConfigAssociations` request and specify the `NextToken` parameter, you must use the same values for `Filters`, if any, as in the previous request. |
| `SortBy` | string | no | length 1..64 | The element that you want Resolver to sort query logging associations by.<br>Note:<br>If you submit a second or subsequent `ListResolverQueryLogConfigAssociations` request and specify the `NextToken` parameter, you must use the same value for `SortBy`, if any, as in the previous request.<br>Valid values include the following elements:<br>- `CreationTime`: The ID of the query logging association.<br>- `Error`: If the value of `Status` is `FAILED`, the value of `Error` indicates the cause:<br>- `DESTINATION_NOT_FOUND`: The specified destination (for example, an Amazon S3 bucket) was deleted.<br>- `ACCESS_DENIED`: Permissions don't allow sending logs to the destination.<br>If `Status` is a value other than `FAILED`, `ERROR` is null.<br>- `Id`: The ID of the query logging association<br>- `ResolverQueryLogConfigId`: The ID of the query logging configuration<br>- `ResourceId`: The ID of the VPC that is associated with the query logging configuration<br>- `Status`: The current status of the configuration. Valid values include the following:<br>- `CREATING`: Resolver is creating an association between an Amazon VPC and a query logging configuration.<br>- `CREATED`: The association between an Amazon VPC and a query logging configuration was successfully created. Resolver is logging queries that originate in the specified VPC.<br>- `DELETING`: Resolver is deleting this query logging association.<br>- `FAILED`: Resolver either couldn't create or couldn't delete the query logging association. Here are two common causes:<br>- The specified destination (for example, an Amazon S3 bucket) was deleted.<br>- Permissions don't allow sending logs to the destination. |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | If you specified a value for `SortBy`, the order that you want query logging associations to be listed in, `ASCENDING` or `DESCENDING`.<br>Note:<br>If you submit a second or subsequent `ListResolverQueryLogConfigAssociations` request and specify the `NextToken` parameter, you must use the same value for `SortOrder`, if any, as in the previous request. |

Response (`ListResolverQueryLogConfigAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If there are more than `MaxResults` query logging associations, you can submit another `ListResolverQueryLogConfigAssociations` request to get the next group of associations. In the next request, specify the value of `NextToken` from the previous response. |
| `TotalCount` | integer | model default `0` | The total number of query logging associations that were created by the current account in the specified Region. This count can differ from the number of associations that are returned in a `ListResolverQueryLogConfigAssociations` response, depending on the values that you specify in the request. |
| `TotalFilteredCount` | integer | model default `0` | The total number of query logging associations that were created by the current account in the specified Region and that match the filters that were specified in the `ListResolverQueryLogConfigAssociations` request. For the total number of associations that were created by the current account in the specified Region, see `TotalCount`. |
| `ResolverQueryLogConfigAssociations` | list<[ResolverQueryLogConfigAssociation](shapes-1.md#resolverquerylogconfigassociation)> |  | A list that contains one `ResolverQueryLogConfigAssociations` element for each query logging association that matches the values that you specified for `Filter`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListResolverQueryLogConfigs`

- Lists information about the specified query logging configurations. Each configuration defines where you want Resolver to save DNS query logs and specifies the VPCs that you want to log queries for.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListResolverQueryLogConfigs`
- CLI: `aws route53resolver list-resolver-query-log-configs`
- boto3: `list_resolver_query_log_configs` (client `route53resolver`)
- IAM actions: `route53resolver:ListResolverQueryLogConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResolverQueryLogConfigs`, pageSize `MaxResults`

Request (`ListResolverQueryLogConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of query logging configurations that you want to return in the response to a `ListResolverQueryLogConfigs` request. If you don't specify a value for `MaxResults`, Resolver returns up to 100 query logging configurations. |
| `NextToken` | string | no |  | For the first `ListResolverQueryLogConfigs` request, omit this value.<br>If there are more than `MaxResults` query logging configurations that match the values that you specify for `Filters`, you can submit another `ListResolverQueryLogConfigs` request to get the next group of configurations. In the next request, specify the value of `NextToken` from the previous response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An optional specification to return a subset of query logging configurations.<br>Note:<br>If you submit a second or subsequent `ListResolverQueryLogConfigs` request and specify the `NextToken` parameter, you must use the same values for `Filters`, if any, as in the previous request. |
| `SortBy` | string | no | length 1..64 | The element that you want Resolver to sort query logging configurations by.<br>Note:<br>If you submit a second or subsequent `ListResolverQueryLogConfigs` request and specify the `NextToken` parameter, you must use the same value for `SortBy`, if any, as in the previous request.<br>Valid values include the following elements:<br>- `Arn`: The ARN of the query logging configuration<br>- `AssociationCount`: The number of VPCs that are associated with the specified configuration<br>- `CreationTime`: The date and time that Resolver returned when the configuration was created<br>- `CreatorRequestId`: The value that was specified for `CreatorRequestId` when the configuration was created<br>- `DestinationArn`: The location that logs are sent to<br>- `Id`: The ID of the configuration<br>- `Name`: The name of the configuration<br>- `OwnerId`: The Amazon Web Services account number of the account that created the configuration<br>- `ShareStatus`: Whether the configuration is shared with other Amazon Web Services accounts or shared with the current account by another Amazon Web Services account. Sharing is configured through Resource Access Manager (RAM).<br>- `Status`: The current status of the configuration. Valid values include the following:<br>- `CREATING`: Resolver is creating the query logging configuration.<br>- `CREATED`: The query logging configuration was successfully created. Resolver is logging queries that originate in the specified VPC.<br>- `DELETING`: Resolver is deleting this query logging configuration.<br>- `FAILED`: Resolver either couldn't create or couldn't delete the query logging configuration. Here are two common causes:<br>- The specified destination (for example, an Amazon S3 bucket) was deleted.<br>- Permissions don't allow sending logs to the destination. |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | If you specified a value for `SortBy`, the order that you want query logging configurations to be listed in, `ASCENDING` or `DESCENDING`.<br>Note:<br>If you submit a second or subsequent `ListResolverQueryLogConfigs` request and specify the `NextToken` parameter, you must use the same value for `SortOrder`, if any, as in the previous request. |

Response (`ListResolverQueryLogConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If there are more than `MaxResults` query logging configurations, you can submit another `ListResolverQueryLogConfigs` request to get the next group of configurations. In the next request, specify the value of `NextToken` from the previous response. |
| `TotalCount` | integer | model default `0` | The total number of query logging configurations that were created by the current account in the specified Region. This count can differ from the number of query logging configurations that are returned in a `ListResolverQueryLogConfigs` response, depending on the values that you specify in the request. |
| `TotalFilteredCount` | integer | model default `0` | The total number of query logging configurations that were created by the current account in the specified Region and that match the filters that were specified in the `ListResolverQueryLogConfigs` request. For the total number of query logging configurations that were created by the current account in the specified Region, see `TotalCount`. |
| `ResolverQueryLogConfigs` | list<[ResolverQueryLogConfig](shapes-1.md#resolverquerylogconfig)> |  | A list that contains one `ResolverQueryLogConfig` element for each query logging configuration that matches the values that you specified for `Filter`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListResolverRuleAssociations`

- Lists the associations that were created between Resolver rules and VPCs using the current Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListResolverRuleAssociations`
- CLI: `aws route53resolver list-resolver-rule-associations`
- boto3: `list_resolver_rule_associations` (client `route53resolver`)
- IAM actions: `route53resolver:ListResolverRuleAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResolverRuleAssociations`, pageSize `MaxResults`

Request (`ListResolverRuleAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of rule associations that you want to return in the response to a `ListResolverRuleAssociations` request. If you don't specify a value for `MaxResults`, Resolver returns up to 100 rule associations. |
| `NextToken` | string | no |  | For the first `ListResolverRuleAssociation` request, omit this value.<br>If you have more than `MaxResults` rule associations, you can submit another `ListResolverRuleAssociation` request to get the next group of rule associations. In the next request, specify the value of `NextToken` from the previous response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An optional specification to return a subset of Resolver rules, such as Resolver rules that are associated with the same VPC ID.<br>Note:<br>If you submit a second or subsequent `ListResolverRuleAssociations` request and specify the `NextToken` parameter, you must use the same values for `Filters`, if any, as in the previous request. |

Response (`ListResolverRuleAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If more than `MaxResults` rule associations match the specified criteria, you can submit another `ListResolverRuleAssociation` request to get the next group of results. In the next request, specify the value of `NextToken` from the previous response. |
| `MaxResults` | integer | range 1..100 | The value that you specified for `MaxResults` in the request. |
| `ResolverRuleAssociations` | list<[ResolverRuleAssociation](shapes-1.md#resolverruleassociation)> |  | The associations that were created between Resolver rules and VPCs using the current Amazon Web Services account, and that match the specified filters, if any. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListResolverRules`

- Lists the Resolver rules that were created using the current Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListResolverRules`
- CLI: `aws route53resolver list-resolver-rules`
- boto3: `list_resolver_rules` (client `route53resolver`)
- IAM actions: `route53resolver:ListResolverRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResolverRules`, pageSize `MaxResults`

Request (`ListResolverRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of Resolver rules that you want to return in the response to a `ListResolverRules` request. If you don't specify a value for `MaxResults`, Resolver returns up to 100 Resolver rules. |
| `NextToken` | string | no |  | For the first `ListResolverRules` request, omit this value.<br>If you have more than `MaxResults` Resolver rules, you can submit another `ListResolverRules` request to get the next group of Resolver rules. In the next request, specify the value of `NextToken` from the previous response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | An optional specification to return a subset of Resolver rules, such as all Resolver rules that are associated with the same Resolver endpoint.<br>Note:<br>If you submit a second or subsequent `ListResolverRules` request and specify the `NextToken` parameter, you must use the same values for `Filters`, if any, as in the previous request. |

Response (`ListResolverRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | If more than `MaxResults` Resolver rules match the specified criteria, you can submit another `ListResolverRules` request to get the next group of results. In the next request, specify the value of `NextToken` from the previous response. |
| `MaxResults` | integer | range 1..100 | The value that you specified for `MaxResults` in the request. |
| `ResolverRules` | list<[ResolverRule](shapes-1.md#resolverrule)> |  | The Resolver rules that were created using the current Amazon Web Services account and that match the specified filters, if any. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListTagsForResource`

- Lists the tags that you associated with the specified resource.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.ListTagsForResource`
- CLI: `aws route53resolver list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `route53resolver`)
- IAM actions: `route53resolver:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `MaxResults`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..255 | The Amazon Resource Name (ARN) for the resource that you want to list tags for. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of tags that you want to return in the response to a `ListTagsForResource` request. If you don't specify a value for `MaxResults`, Resolver returns up to 100 tags. |
| `NextToken` | string | no |  | For the first `ListTagsForResource` request, omit this value.<br>If you have more than `MaxResults` tags, you can submit another `ListTagsForResource` request to get the next group of tags for the resource. In the next request, specify the value of `NextToken` from the previous response. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The tags that are associated with the resource that you specified in the `ListTagsForResource` request. |
| `NextToken` | string |  | If more than `MaxResults` tags match the specified criteria, you can submit another `ListTagsForResource` request to get the next group of results. In the next request, specify the value of `NextToken` from the previous response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route53resolver/service/2018-04-01/route53resolver-2018-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53resolver.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/route53resolver/2018-04-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53resolver/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
