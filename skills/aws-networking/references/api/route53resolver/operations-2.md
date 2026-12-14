---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53resolver/service/2018-04-01/route53resolver-2018-04-01.json
---

# Amazon Route 53 Resolver operations (route53resolver) (part 2/2)

## Signature / Usage

Operations of `route53resolver` (sdkId `Route53Resolver`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `PutFirewallRuleGroupPolicy`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Route53Resolver.PutFirewallRuleGroupPolicy
```

## Options / Props

### `PutFirewallRuleGroupPolicy`

- Attaches an Identity and Access Management (Amazon Web Services IAM) policy for sharing the rule group. You can use the policy to share the rule group using Resource Access Manager (RAM).
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.PutFirewallRuleGroupPolicy`
- CLI: `aws route53resolver put-firewall-rule-group-policy`
- boto3: `put_firewall_rule_group_policy` (client `route53resolver`)
- IAM actions: `route53resolver:PutFirewallRuleGroupPolicy`

Request (`PutFirewallRuleGroupPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..255 | The ARN (Amazon Resource Name) for the rule group that you want to share. |
| `FirewallRuleGroupPolicy` | string | yes | length 0..30000 | The Identity and Access Management (Amazon Web Services IAM) policy to attach to the rule group. |

Response (`PutFirewallRuleGroupPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean | model default `false` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutResolverQueryLogConfigPolicy`

- Specifies an Amazon Web Services account that you want to share a query logging configuration with, the query logging configuration that you want to share, and the operations that you want the account to be able to perform on the configuration.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.PutResolverQueryLogConfigPolicy`
- CLI: `aws route53resolver put-resolver-query-log-config-policy`
- boto3: `put_resolver_query_log_config_policy` (client `route53resolver`)
- IAM actions: `route53resolver:PutResolverQueryLogConfigPolicy`

Request (`PutResolverQueryLogConfigPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..255 | The Amazon Resource Name (ARN) of the account that you want to share rules with. |
| `ResolverQueryLogConfigPolicy` | string | yes | length 0..30000 | An Identity and Access Management policy statement that lists the query logging configurations that you want to share with another Amazon Web Services account and the operations that you want the account to be able to perform. You can specify the following operations in the `Actions` section of the statement:<br>- `route53resolver:AssociateResolverQueryLogConfig`<br>- `route53resolver:DisassociateResolverQueryLogConfig`<br>- `route53resolver:ListResolverQueryLogConfigs`<br>In the `Resource` section of the statement, you specify the ARNs for the query logging configurations that you want to share with the account that you specified in `Arn`. |

Response (`PutResolverQueryLogConfigPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean | model default `false` | Whether the `PutResolverQueryLogConfigPolicy` request was successful. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPolicyDocument`](shapes-1.md#invalidpolicydocument), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `PutResolverRulePolicy`

- Specifies an Amazon Web Services rule that you want to share with another account, the account that you want to share the rule with, and the operations that you want the account to be able to perform on the rule.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.PutResolverRulePolicy`
- CLI: `aws route53resolver put-resolver-rule-policy`
- boto3: `put_resolver_rule_policy` (client `route53resolver`)
- IAM actions: `route53resolver:PutResolverRulePolicy`

Request (`PutResolverRulePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..255 | The Amazon Resource Name (ARN) of the rule that you want to share with another account. |
| `ResolverRulePolicy` | string | yes | length 0..30000 | An Identity and Access Management policy statement that lists the rules that you want to share with another Amazon Web Services account and the operations that you want the account to be able to perform. You can specify the following operations in the `Action` section of the statement:<br>- `route53resolver:GetResolverRule`<br>- `route53resolver:AssociateResolverRule`<br>- `route53resolver:DisassociateResolverRule`<br>- `route53resolver:ListResolverRules`<br>- `route53resolver:ListResolverRuleAssociations`<br>In the `Resource` section of the statement, specify the ARN for the rule that you want to share with another account. Specify the same ARN that you specified in `Arn`. |

Response (`PutResolverRulePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean | model default `false` | Whether the `PutResolverRulePolicy` request was successful. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPolicyDocument`](shapes-1.md#invalidpolicydocument), [`UnknownResourceException`](shapes-1.md#unknownresourceexception)

### `TagResource`

- Adds one or more tags to a specified resource.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.TagResource`
- CLI: `aws route53resolver tag-resource`
- boto3: `tag_resource` (client `route53resolver`)
- IAM actions: `route53resolver:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..255 | The Amazon Resource Name (ARN) for the resource that you want to add tags to. To get the ARN for a resource, use the applicable `Get` or `List` command:<br>- [GetResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverEndpoint.html)<br>- [GetResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverRule.html)<br>- [GetResolverRuleAssociation](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverRuleAssociation.html)<br>- [ListResolverEndpoints](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverEndpoints.html)<br>- [ListResolverRuleAssociations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRuleAssociations.html)<br>- [ListResolverRules](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRules.html) |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags that you want to add to the specified resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UntagResource`

- Removes one or more tags from a specified resource.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.UntagResource`
- CLI: `aws route53resolver untag-resource`
- boto3: `untag_resource` (client `route53resolver`)
- IAM actions: `route53resolver:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..255 | The Amazon Resource Name (ARN) for the resource that you want to remove tags from. To get the ARN for a resource, use the applicable `Get` or `List` command:<br>- [GetResolverEndpoint](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverEndpoint.html)<br>- [GetResolverRule](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverRule.html)<br>- [GetResolverRuleAssociation](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_GetResolverRuleAssociation.html)<br>- [ListResolverEndpoints](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverEndpoints.html)<br>- [ListResolverRuleAssociations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRuleAssociations.html)<br>- [ListResolverRules](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53resolver_ListResolverRules.html) |
| `TagKeys` | list<string> | yes | length 0..200 | The tags that you want to remove to the specified resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateFirewallConfig`

- Updates the configuration of the firewall behavior provided by DNS Firewall for a single VPC from Amazon Virtual Private Cloud (Amazon VPC).
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.UpdateFirewallConfig`
- CLI: `aws route53resolver update-firewall-config`
- boto3: `update_firewall_config` (client `route53resolver`)
- IAM actions: `route53resolver:UpdateFirewallConfig`

Request (`UpdateFirewallConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..64 | The ID of the VPC that the configuration is for. |
| `FirewallFailOpen` | [FirewallFailOpenStatus](shapes-1.md#firewallfailopenstatus) | yes |  | Determines how Route 53 Resolver handles queries during failures, for example when all traffic that is sent to DNS Firewall fails to receive a reply.<br>- By default, fail open is disabled, which means the failure mode is closed. This approach favors security over availability. DNS Firewall blocks queries that it is unable to evaluate properly.<br>- If you enable this option, the failure mode is open. This approach favors availability over security. DNS Firewall allows queries to proceed if it is unable to properly evaluate them.<br>This behavior is only enforced for VPCs that have at least one DNS Firewall rule group association. |

Response (`UpdateFirewallConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallConfig` | [FirewallConfig](shapes-1.md#firewallconfig) |  | Configuration of the firewall behavior provided by DNS Firewall for a single VPC. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateFirewallDomains`

- Updates the firewall domain list from an array of domain specifications.<br>For an AutoAllowlist rule's managed domain list, use `ADD` to approve observed domains, `REMOVE` to stop allowing domains, unless a wildcard entry that's still on the list matches them, and `DENY` to dismiss observed domains. `REPLACE` and ImportFirewallDomains aren't supported for these lists.<br>DNS Firewall throttles `UpdateFirewallDomains` requests based on both the request rate and the total number of domains across your requests.<br>Best Practice for Updating Domain Lists<br>If you only need to modify a subset of domains, use the `ADD` or `REMOVE` operations instead of `REPLACE`. With `REPLACE`, you send the complete list you want to end up with, and throttling counts every domain in that request, including domains that aren't changing, which can use up your available throttling capacity.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.UpdateFirewallDomains`
- CLI: `aws route53resolver update-firewall-domains`
- boto3: `update_firewall_domains` (client `route53resolver`)
- IAM actions: `route53resolver:UpdateFirewallDomains`

Request (`UpdateFirewallDomainsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallDomainListId` | string | yes | length 1..64 | The ID of the domain list whose domains you want to update. |
| `Operation` | [FirewallDomainUpdateOperation](shapes-1.md#firewalldomainupdateoperation) | yes |  | What you want DNS Firewall to do with the domains that you are providing:<br>- `ADD` - Add the domains to the ones that are already in the domain list. For an AutoAllowlist rule's managed domain list, this also marks the observed domains as allowed.<br>- `REMOVE` - Search the domain list for the domains and remove them from the list. For an AutoAllowlist rule's managed domain list, the rule no longer allows the removed domains, unless a wildcard entry that's still on the list matches them.<br>- `REPLACE` - Update the domain list to exactly match the list that you are providing. Not supported for an AutoAllowlist rule's managed domain list.<br>- `DENY` - For an AutoAllowlist rule's managed domain list only, mark the specified observed domains as denied so that they're no longer listed for review. If a domain is on the managed domain list, `DENY` also removes it from the list. Specify fully qualified domain names. Wildcards aren't accepted. |
| `Domains` | list<string> | yes |  | A list of domains to use in the update operation.<br>Important:<br>There is a limit of 1000 domains per request.<br>Each domain specification in your domain list must satisfy the following requirements:<br>- It can optionally start with `*` (asterisk).<br>- With the exception of the optional starting asterisk, it must only contain the following characters: `A-Z`, `a-z`, `0-9`, `-` (hyphen).<br>- It must be from 1-255 characters in length. |

Response (`UpdateFirewallDomainsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | length 1..64 | The ID of the firewall domain list that DNS Firewall just updated. |
| `Name` | string | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the domain list. |
| `Status` | [FirewallDomainListStatus](shapes-1.md#firewalldomainliststatus) |  | Status of the `UpdateFirewallDomains` request. |
| `StatusMessage` | string | length 0..255 | Additional information about the status of the list, if available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateFirewallRule`

- Updates the specified firewall rule. The rule's `FirewallRuleType`, `FirewallDomainListId`, and top-level `DnsThreatProtection` match source cannot be changed after creation. Rules whose `Status` is `CREATING` or `CREATION_FAILED` cannot be updated; remove a failed rule with DeleteFirewallRule.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.UpdateFirewallRule`
- CLI: `aws route53resolver update-firewall-rule`
- boto3: `update_firewall_rule` (client `route53resolver`)
- IAM actions: `route53resolver:UpdateFirewallRule`

Request (`UpdateFirewallRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupId` | string | yes | length 1..64 | The unique identifier of the firewall rule group for the rule. |
| `FirewallDomainListId` | string | no | length 1..64 | The ID of the domain list to use in the rule. |
| `FirewallThreatProtectionId` | string | no | length 1..64 | The DNS Firewall Advanced rule ID. |
| `Priority` | integer | no |  | The setting that determines the processing order of the rule in the rule group. DNS Firewall processes the rules in a rule group by order of priority, starting from the lowest setting.<br>You must specify a unique priority for each rule in a rule group. To make it easier to insert rules later, leave space between the numbers, for example, use 100, 200, and so on. You can change the priority setting for the rules in a rule group at any time. |
| `Action` | [Action](shapes-1.md#action) | no |  | The action that DNS Firewall should take on a DNS query when it matches one of the domains in the rule's domain list, or a threat in a DNS Firewall Advanced rule:<br>- `ALLOW` - Permit the request to go through. Not available for DNS Firewall Advanced rules.<br>- `ALERT` - Permit the request to go through but send an alert to the logs.<br>- `BLOCK` - Disallow the request. This option requires additional details in the rule's `BlockResponse`. |
| `BlockResponse` | [BlockResponse](shapes-1.md#blockresponse) | no |  | The way that you want DNS Firewall to block the request. Used for the rule action setting `BLOCK`.<br>- `NODATA` - Respond indicating that the query was successful, but no response is available for it.<br>- `NXDOMAIN` - Respond indicating that the domain name that's in the query doesn't exist.<br>- `OVERRIDE` - Provide a custom override in the response. This option requires custom handling details in the rule's `BlockOverride*` settings. |
| `BlockOverrideDomain` | string | no | length 1..255 | The custom DNS record to send back in response to the query. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `BlockOverrideDnsType` | [BlockOverrideDnsType](shapes-1.md#blockoverridednstype) | no |  | The DNS record's type. This determines the format of the record value that you provided in `BlockOverrideDomain`. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `BlockOverrideTtl` | integer | no | range 0..604800 | The recommended amount of time, in seconds, for the DNS resolver or web browser to cache the provided override record. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the rule. |
| `FirewallDomainRedirectionAction` | [FirewallDomainRedirectionAction](shapes-1.md#firewalldomainredirectionaction) | no |  | How you want the the rule to evaluate DNS redirection in the DNS redirection chain, such as CNAME or DNAME.<br>`INSPECT_REDIRECTION_DOMAIN`: (Default) inspects all domains in the redirection chain. The individual domains in the redirection chain must be added to the domain list.<br>`TRUST_REDIRECTION_DOMAIN`: Inspects only the first domain in the redirection chain. You don't need to add the subsequent domains in the domain in the redirection list to the domain list.<br>You can't set this value on an AutoAllowlist rule, which always inspects the redirection chain. |
| `Qtype` | string | no | length 1..16 | The DNS query type you want the rule to evaluate. Allowed values are;<br>- A: Returns an IPv4 address.<br>- AAAA: Returns an Ipv6 address.<br>- CAA: Restricts CAs that can create SSL/TLS certifications for the domain.<br>- CNAME: Returns another domain name.<br>- DS: Record that identifies the DNSSEC signing key of a delegated zone.<br>- MX: Specifies mail servers.<br>- NAPTR: Regular-expression-based rewriting of domain names.<br>- NS: Authoritative name servers.<br>- PTR: Maps an IP address to a domain name.<br>- SOA: Start of authority record for the zone.<br>- SPF: Lists the servers authorized to send emails from a domain.<br>- SRV: Application specific values that identify servers.<br>- TXT: Verifies email senders and application-specific values.<br>- A query type you define by using the DNS type ID, for example 28 for AAAA. The values must be defined as TYPENUMBER, where the NUMBER can be 1-65534, for example, TYPE28. For more information, see [List of DNS record types](https://en.wikipedia.org/wiki/List_of_DNS_record_types).<br>Note:<br>If you set up a firewall BLOCK rule with action NXDOMAIN on query type equals AAAA, this action will not be applied to synthetic IPv6 addresses generated when DNS64 is enabled.<br>You can't set `Qtype` on an AutoAllowlist rule, because the rule applies to all query types. |
| `DnsThreatProtection` | [DnsThreatProtection](shapes-1.md#dnsthreatprotection) | no |  | The type of the DNS Firewall Advanced rule. This setting is mutually exclusive with `FirewallDomainListId` and `FirewallRuleType`. Valid values are:<br>- `DGA`: Domain generation algorithms detection. DGAs are used by attackers to generate a large number of domains to launch malware attacks.<br>- `DNS_TUNNELING`: DNS tunneling detection. DNS tunneling is used by attackers to exfiltrate data from the client by using the DNS tunnel without making a network connection to the client.<br>- `DICTIONARY_DGA`: Dictionary-based domain generation algorithms detection. Dictionary DGAs use wordlists to generate domains that appear more legitimate, making them harder to detect than traditional DGAs. |
| `ConfidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | no |  | The confidence threshold for DNS Firewall Advanced. You must provide this value when you create a DNS Firewall Advanced rule. The confidence level values mean:<br>- `LOW`: Provides the highest detection rate for threats, but also increases false positives.<br>- `MEDIUM`: Provides a balance between detecting threats and false positives.<br>- `HIGH`: Detects only the most well corroborated threats with a low rate of false positives. |
| `FirewallRuleType` | [FirewallRuleType](shapes-1.md#firewallruletype) | no |  | The rule type configuration for the firewall rule. This is a tagged union — set exactly one of its members. This setting is mutually exclusive with the top-level `FirewallDomainListId` and `DnsThreatProtection` fields. Use one of:<br>- `FirewallAdvancedContentCategory` — match an Amazon Web Services-managed content category (for example, `VIOLENCE_AND_HATE_SPEECH`).<br>- `FirewallAdvancedThreatCategory` — match an Amazon Web Services-managed advanced threat category (for example, `PHISHING`).<br>- `DnsThreatProtection` — match a built-in DNS Firewall Advanced threat detector (`DGA`, `DNS_TUNNELING`, or `DICTIONARY_DGA`).<br>- `PartnerThreatProtection` — match a third-party threat feed delivered through Amazon Web Services Marketplace. The selected partner must be an active subscription on the calling account.<br>To enumerate the values supported in your account, call ListFirewallRuleTypes. It doesn't return `AutoAllowlist`.<br>You can't specify `FirewallRuleType` when you update an AutoAllowlist rule, even with its current values. `InitialDataTimeframeHours` and `ImportFromFirewallDomainListId` can't be changed. To change them, delete the rule and create a new one. Deleting an AutoAllowlist rule also deletes its managed domain list and the domains that you allowed. |

Response (`UpdateFirewallRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRule` | [FirewallRule](shapes-1.md#firewallrule) |  | The firewall rule that you just updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateFirewallRuleGroupAssociation`

- Changes the association of a FirewallRuleGroup with a VPC. The association enables DNS filtering for the VPC.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.UpdateFirewallRuleGroupAssociation`
- CLI: `aws route53resolver update-firewall-rule-group-association`
- boto3: `update_firewall_rule_group_association` (client `route53resolver`)
- IAM actions: `route53resolver:UpdateFirewallRuleGroupAssociation`

Request (`UpdateFirewallRuleGroupAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupAssociationId` | string | yes | length 1..64 | The identifier of the FirewallRuleGroupAssociation. |
| `Priority` | integer | no |  | The setting that determines the processing order of the rule group among the rule groups that you associate with the specified VPC. DNS Firewall filters VPC traffic starting from the rule group with the lowest numeric priority setting.<br>You must specify a unique priority for each rule group that you associate with a single VPC. To make it easier to insert rule groups later, leave space between the numbers, for example, use 100, 200, and so on. You can change the priority setting for a rule group association after you create it. |
| `MutationProtection` | [MutationProtectionStatus](shapes-1.md#mutationprotectionstatus) | no |  | If enabled, this setting disallows modification or removal of the association, to help prevent against accidentally altering DNS firewall protections. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the rule group association. |

Response (`UpdateFirewallRuleGroupAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FirewallRuleGroupAssociation` | [FirewallRuleGroupAssociation](shapes-1.md#firewallrulegroupassociation) |  | The association that you just updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateOutpostResolver`

- You can use `UpdateOutpostResolver` to update the instance count, type, or name of a Resolver on an Outpost.<br>Note:<br>This operation applies to first-generation Outposts only. On second-generation Outposts, Resolver is managed automatically by Amazon Web Services and can't be updated directly.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.UpdateOutpostResolver`
- CLI: `aws route53resolver update-outpost-resolver`
- boto3: `update_outpost_resolver` (client `route53resolver`)
- IAM actions: `route53resolver:UpdateOutpostResolver`

Request (`UpdateOutpostResolverRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64 | A unique string that identifies Resolver on an Outpost. |
| `Name` | string | no | length 1..255 | Name of the Resolver on the Outpost. |
| `InstanceCount` | integer | no |  | The Amazon EC2 instance count for a Resolver on the Outpost. |
| `PreferredInstanceType` | string | no | length 1..255 | Amazon EC2 instance type. |

Response (`UpdateOutpostResolverResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OutpostResolver` | [OutpostResolver](shapes-1.md#outpostresolver) |  | The response to an `UpdateOutpostResolver` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateResolverConfig`

- Updates the behavior configuration of Route 53 Resolver behavior for a single VPC from Amazon Virtual Private Cloud.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.UpdateResolverConfig`
- CLI: `aws route53resolver update-resolver-config`
- boto3: `update_resolver_config` (client `route53resolver`)
- IAM actions: `route53resolver:UpdateResolverConfig`

Request (`UpdateResolverConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..64 | The ID of the Amazon Virtual Private Cloud VPC or a Route 53 Profile that you're configuring Resolver for. |
| `AutodefinedReverseFlag` | [AutodefinedReverseFlag](shapes-1.md#autodefinedreverseflag) | yes |  | Indicates whether or not the Resolver will create autodefined rules for reverse DNS lookups. This is enabled by default. Disabling this option will also affect EC2-Classic instances using ClassicLink. For more information, see [ClassicLink](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/vpc-classiclink.html) in the Amazon EC2 guide.<br>Important:<br>We are retiring EC2-Classic on August 15, 2022. We recommend that you migrate from EC2-Classic to a VPC. For more information, see [Migrate from EC2-Classic to a VPC](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/vpc-migrate.html) in the Amazon EC2 guide and the blog [EC2-Classic Networking is Retiring – Here’s How to Prepare](http://aws.amazon.com/blogs/aws/ec2-classic-is-retiring-heres-how-to-prepare/).<br>Note:<br>It can take some time for the status change to be completed. |

Response (`UpdateResolverConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverConfig` | [ResolverConfig](shapes-1.md#resolverconfig) |  | An array that contains settings for the specified Resolver configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateResolverDnssecConfig`

- Updates an existing DNSSEC validation configuration. If there is no existing DNSSEC validation configuration, one is created.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.UpdateResolverDnssecConfig`
- CLI: `aws route53resolver update-resolver-dnssec-config`
- boto3: `update_resolver_dnssec_config` (client `route53resolver`)
- IAM actions: `route53resolver:UpdateResolverDnssecConfig`

Request (`UpdateResolverDnssecConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..64 | The ID of the virtual private cloud (VPC) that you're updating the DNSSEC validation status for. |
| `Validation` | [Validation](shapes-1.md#validation) | yes |  | The new value that you are specifying for DNSSEC validation for the VPC. The value can be `ENABLE` or `DISABLE`. Be aware that it can take time for a validation status change to be completed. |

Response (`UpdateResolverDnssecConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverDNSSECConfig` | [ResolverDnssecConfig](shapes-1.md#resolverdnssecconfig) |  | A complex type that contains settings for the specified DNSSEC configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateResolverEndpoint`

- Updates the name, or endpoint type for an inbound or an outbound Resolver endpoint. You can only update between IPV4 and DUALSTACK, IPV6 endpoint type can't be updated to other type.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.UpdateResolverEndpoint`
- CLI: `aws route53resolver update-resolver-endpoint`
- boto3: `update_resolver_endpoint` (client `route53resolver`)
- IAM actions: `route53resolver:UpdateResolverEndpoint`

Request (`UpdateResolverEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverEndpointId` | string | yes | length 1..64 | The ID of the Resolver endpoint that you want to update. |
| `Name` | string | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the Resolver endpoint that you want to update. |
| `ResolverEndpointType` | [ResolverEndpointType](shapes-1.md#resolverendpointtype) | no |  | Specifies the endpoint type for what type of IP address the endpoint uses to forward DNS queries.<br>Updating to `IPV6` type isn't currently supported. |
| `UpdateIpAddresses` | list<[UpdateIpAddress](shapes-1.md#updateipaddress)> | no | length 0..50 | Specifies the IPv6 address when you update the Resolver endpoint from IPv4 to dual-stack. If you don't specify an IPv6 address, one will be automatically chosen from your subnet. |
| `Protocols` | list<[Protocol](shapes-1.md#protocol)> | no | length 1..2 | The protocols you want to use for the endpoint. DoH-FIPS is applicable for default inbound endpoints only.<br>For a default inbound endpoint you can apply the protocols as follows:<br>- Do53 and DoH in combination.<br>- Do53 and DoH-FIPS in combination.<br>- Do53 alone.<br>- DoH alone.<br>- DoH-FIPS alone.<br>- None, which is treated as Do53.<br>For a delegation inbound endpoint you can use Do53 only.<br>For an outbound endpoint you can apply the protocols as follows:<br>- Do53 and DoH in combination.<br>- Do53 alone.<br>- DoH alone.<br>- None, which is treated as Do53.<br>Important:<br>You can't change the protocol of an inbound endpoint directly from only Do53 to only DoH, or DoH-FIPS. This is to prevent a sudden disruption to incoming traffic that relies on Do53. To change the protocol from Do53 to DoH, or DoH-FIPS, you must first enable both Do53 and DoH, or Do53 and DoH-FIPS, to make sure that all incoming traffic has transferred to using the DoH protocol, or DoH-FIPS, and then remove the Do53. |
| `RniEnhancedMetricsEnabled` | boolean | no |  | Updates whether RNI enhanced metrics are enabled for the Resolver endpoints. When set to true, one-minute granular metrics are published in CloudWatch for each RNI associated with this endpoint. When set to false, metrics are not published.<br>Note:<br>Standard CloudWatch pricing and charges are applied for using the Route 53 Resolver endpoint RNI enhanced metrics. For more information, see [Detailed metrics](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/monitoring-resolver-with-cloudwatch.html). |
| `TargetNameServerMetricsEnabled` | boolean | no |  | Updates whether target name server metrics are enabled for the outbound Resolver endpoints. When set to true, one-minute granular metrics are published in CloudWatch for each target name server associated with this endpoint. When set to false, metrics are not published. This setting is not supported for inbound Resolver endpoints.<br>Note:<br>Standard CloudWatch pricing and charges are applied for using the Route 53 Resolver endpoint target name server metrics. For more information, see [Detailed metrics](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/monitoring-resolver-with-cloudwatch.html). |
| `Dns64Enabled` | boolean | no |  | Specifies whether DNS64 is enabled for the inbound Resolver endpoint. When set to `true`, Route 53 Resolver synthesizes AAAA (IPv6) records for IPv4-only services by prepending the `64:ff9b::/96` prefix to the IPv4 address. This enables IPv6-only clients that send queries through the inbound endpoint to reach IPv4-only services. DNS64 works with NAT64 to provide complete IPv6-to-IPv4 translation. |
| `Ipv6InternetAccessEnabled` | boolean | no |  | Specifies whether IPv6 internet access is enabled for the outbound Resolver endpoint. When set to `true`, the endpoint elastic network interfaces (ENIs) can forward DNS queries to public IPv6 targets through an internet gateway.<br>Important:<br>When you enable IPv6 internet access, use network controls like security groups, NACLs, or egress-only internet gateways to protect the endpoint ENIs from unsolicited ingress traffic. Be aware that some network controls can affect DNS query throughput due to connection tracking. For more information, see [Amazon EC2 security group connection tracking](https://docs.aws.amazon.com/ec2/latest/userguide/security-group-connection-tracking.html) and [Resolver endpoint scaling](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/best-practices-resolver-endpoint-scaling.html). |

Response (`UpdateResolverEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverEndpoint` | [ResolverEndpoint](shapes-1.md#resolverendpoint) |  | The response to an `UpdateResolverEndpoint` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateResolverRule`

- Updates settings for a specified Resolver rule. `ResolverRuleId` is required, and all other parameters are optional. If you don't specify a parameter, it retains its current value.
- HTTP: `POST /` with `X-Amz-Target: Route53Resolver.UpdateResolverRule`
- CLI: `aws route53resolver update-resolver-rule`
- boto3: `update_resolver_rule` (client `route53resolver`)
- IAM actions: `route53resolver:UpdateResolverRule`

Request (`UpdateResolverRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolverRuleId` | string | yes | length 1..64 | The ID of the Resolver rule that you want to update. |
| `Config` | [ResolverRuleConfig](shapes-1.md#resolverruleconfig) | yes |  | The new settings for the Resolver rule. |

Response (`UpdateResolverRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResolverRule` | [ResolverRule](shapes-1.md#resolverrule) |  | The response to an `UpdateResolverRule` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53resolver/service/2018-04-01/route53resolver-2018-04-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53resolver.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/route53resolver/2018-04-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53resolver/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
