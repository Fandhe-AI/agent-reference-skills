---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53globalresolver/service/2022-09-27/route53globalresolver-2022-09-27.json
---

# Amazon Route 53 Global Resolver operations (route53globalresolver) (part 2/2)

## Signature / Usage

Operations of `route53globalresolver` (sdkId `Route53GlobalResolver`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateAccessToken`, built from the `smithy.api#http` trait; no values or body.

```http
PATCH /tokens/{accessTokenId} HTTP/1.1
```

## Options / Props

### `UpdateAccessToken`

- Updates the configuration of an access token.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /tokens/{accessTokenId}` (success 200)
- CLI: `aws route53globalresolver update-access-token`
- boto3: `update_access_token` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:UpdateAccessToken`
- Idempotent

Request (`UpdateAccessTokenInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessTokenId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the token. |
| `name` | string | body | yes | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The new name of the token. |

Response (`UpdateAccessTokenOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the token. |
| `name` | string | body | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCoreNetworkEndpoint`

- Updates the configuration of a core network endpoint. You can change the name and modify the IP addresses that the endpoint uses for DNS resolution.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions, but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /core-network-endpoints/{coreNetworkEndpointId}` (success 200)
- CLI: `aws route53globalresolver update-core-network-endpoint`
- boto3: `update_core_network_endpoint` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:UpdateCoreNetworkEndpoint`
- Idempotent

Request (`UpdateCoreNetworkEndpointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `coreNetworkEndpointId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the core network endpoint to update. |
| `name` | string | body | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the core network endpoint. |
| `updateIpAddresses` | list<[UpdateIpAddressEntry](shapes-1.md#updateipaddressentry)> | body | no |  | The IP address changes to apply to the core network endpoint. Use this parameter to add or remove the IP addresses that the endpoint uses to resolve DNS queries within the Amazon Web Services Cloud WAN core network. |

Response (`UpdateCoreNetworkEndpointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the updated core network endpoint. |
| `availableRegions` | list<string> | body |  | The Amazon Web Services Regions in which the updated core network endpoint is available. |
| `coreNetworkArn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Cloud WAN core network connected to the updated endpoint. |
| `createdAt` | timestamp | body |  | The date and time when the core network endpoint was originally created. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver associated with the updated core network endpoint. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the updated core network endpoint. |
| `ipAddresses` | list<[CoreNetworkEndpointDnsIpItem](shapes-1.md#corenetworkendpointdnsipitem)> | body |  | The IP addresses that the updated core network endpoint uses to resolve DNS queries within the Amazon Web Services Cloud WAN core network. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the updated core network endpoint. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The current status of the updated core network endpoint. |
| `updatedAt` | timestamp | body |  | The date and time when the core network endpoint was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDNSView`

- Updates the configuration of a DNS view.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /dns-views/{dnsViewId}` (success 200)
- CLI: `aws route53globalresolver update-dns-view`
- boto3: `update_dns_view` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:UpdateDNSView`
- Idempotent

Request (`UpdateDNSViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `dnsViewId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the DNS view to update. |
| `name` | string | body | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the DNS view. |
| `description` | string | body | no | length 1..256 | A description of the DNS view. |
| `dnssecValidation` | [DnsSecValidationType](shapes-1.md#dnssecvalidationtype) | body | no |  | Whether to enable DNSSEC validation for the DNS view. |
| `ednsClientSubnet` | [EdnsClientSubnetType](shapes-1.md#ednsclientsubnettype) | body | no |  | Whether to enable EDNS Client Subnet injection for the DNS view. |
| `firewallRulesFailOpen` | [FirewallRulesFailOpenType](shapes-1.md#firewallrulesfailopentype) | body | no |  | Whether firewall rules should fail open when they cannot be evaluated. |

Response (`UpdateDNSViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the updated DNS view. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the updated DNS view. |
| `clientToken` | string | body | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `dnssecValidation` | [DnsSecValidationType](shapes-1.md#dnssecvalidationtype) | body |  | Whether DNSSEC validation is enabled for the updated DNS view. |
| `ednsClientSubnet` | [EdnsClientSubnetType](shapes-1.md#ednsclientsubnettype) | body |  | Whether EDNS Client Subnet injection is enabled for the updated DNS view. |
| `firewallRulesFailOpen` | [FirewallRulesFailOpenType](shapes-1.md#firewallrulesfailopentype) | body |  | Whether firewall rules fail open when they cannot be evaluated for the updated DNS view. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the updated DNS view. |
| `description` | string | body | length 1..256 | The description of the updated DNS view. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the global resolver associated with the updated DNS view. |
| `createdAt` | timestamp | body |  | The date and time when the DNS view was originally created. |
| `updatedAt` | timestamp | body |  | The date and time when the DNS view was last updated. |
| `status` | [ProfileResourceStatus](shapes-1.md#profileresourcestatus) | body |  | The current status of the updated DNS view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateFirewallDomains`

- Updates a DNS Firewall domain list from an array of specified domains.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /firewall-domain-lists/{firewallDomainListId}/domains` (success 200)
- CLI: `aws route53globalresolver update-firewall-domains`
- boto3: `update_firewall_domains` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:UpdateFirewallDomains`

Request (`UpdateFirewallDomainsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domains` | list<string> | body | yes |  | A list of the domains. You can add up to 1000 domains per request. |
| `firewallDomainListId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS Firewall domain list to which you want to add the domains. |
| `operation` | string | body | yes |  | The operation for updating the domain list. The allowed values are ADD, REMOVE, and REPLACE. |

Response (`UpdateFirewallDomainsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS Firewall domain list. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the domain list. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The operational status of the domain list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateFirewallRule`

- Updates the configuration of a DNS firewall rule.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /firewall-rules/{firewallRuleId}` (success 200)
- CLI: `aws route53globalresolver update-firewall-rule`
- boto3: `update_firewall_rule` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:UpdateFirewallRule`
- Idempotent

Request (`UpdateFirewallRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | body | no |  | The action that DNS Firewall should take on a DNS query when it matches one of the domains in the rule's domain list, or a threat in a DNS Firewall Advanced rule. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | body | no |  | The DNS record's type. This determines the format of the record value that you provided in `BlockOverrideDomain`. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `blockOverrideDomain` | string | body | no | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom DNS record to send back in response to the query. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `blockOverrideTtl` | integer | body | no | range 0..604800 | The recommended amount of time, in seconds, for the DNS resolver or web browser to cache the provided override record. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | body | no |  | The way that you want DNS Firewall to block the request. Used for the rule action setting `BLOCK`. |
| `clientToken` | string | body | yes | length 1..256 | A unique, case-sensitive identifier to ensure idempotency. This means that making the same request multiple times with the same `clientToken` has the same result every time. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | body | no |  | The confidence threshold for DNS Firewall Advanced. You must provide this value when you create a DNS Firewall Advanced rule. |
| `description` | string | body | no | length 1..256 | The description for the Firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | body | no |  | The type of the DNS Firewall Advanced rule. Valid values are DGA, DNS_TUNNELING, and DICTIONARY_DGA. |
| `firewallRuleId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS Firewall rule. |
| `name` | string | body | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the DNS Firewall rule. |
| `priority` | long | body | no | range 1..10000 | The setting that determines the processing order of the rule in the rule group. DNS Firewall processes the rules in a rule group by order of priority, starting from the lowest setting. |

Response (`UpdateFirewallRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | body |  | The action that DNS Firewall should take on a DNS query when it matches one of the domains in the rule's domain list, or a threat in a DNS Firewall Advanced rule. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | body |  | The DNS record's type. This determines the format of the record value that you provided in `BlockOverrideDomain`. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `blockOverrideDomain` | string | body | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom DNS record to send back in response to the query. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `blockOverrideTtl` | integer | body | range 0..604800 | The recommended amount of time, in seconds, for the DNS resolver or web browser to cache the provided override record. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | body |  | The way that you want DNS Firewall to block the request. Used for the rule action setting `BLOCK`. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | body |  | The confidence threshold for DNS Firewall Advanced. You must provide this value when you create a DNS Firewall Advanced rule. |
| `createdAt` | timestamp | body |  | The time and date the Firewall rule was created. |
| `description` | string | body | length 1..256 | The description of the Firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | body |  | The type of the DNS Firewall Advanced rule. Valid values are DGA, DNS_TUNNELING, and DICTIONARY_DGA. |
| `firewallDomainListId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the domain list associated with the Firewall rule. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Firewall rule. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the Firewall rule. |
| `priority` | long | body | range 1..10000 | The setting that determines the processing order of the rule in the rule group. DNS Firewall processes the rules in a rule group by order of priority, starting from the lowest setting. |
| `dnsViewId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view the Firewall rule is associated with. |
| `queryType` | string | body | length 0..16 | The DNS query type you want the rule to evaluate. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The operational status of the firewall rule. |
| `updatedAt` | timestamp | body |  | The time and date the rule was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateGlobalResolver`

- Updates the configuration of a Route 53 Global Resolver instance. You can modify the name, description, and observability Region.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /global-resolver/{globalResolverId}` (success 200)
- CLI: `aws route53globalresolver update-global-resolver`
- boto3: `update_global_resolver` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:UpdateGlobalResolver`
- Idempotent

Request (`UpdateGlobalResolverInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `globalResolverId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Global Resolver. |
| `name` | string | body | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the Global Resolver. |
| `observabilityRegion` | string | body | no | length 0..32 | The Amazon Web Services Regions in which the users' Global Resolver query resolution logs will be propagated. |
| `description` | string | body | no | length 1..256 | The description of the Global Resolver. |
| `ipAddressType` | [GlobalResolverIpAddressType](shapes-1.md#globalresolveripaddresstype) | body | no |  | The IP address type for the Global Resolver. Valid values are IPV4 or DUAL_STACK for both IPv4 and IPv6 support. |
| `publicIpStatus` | [PublicIpStatus](shapes-1.md#publicipstatus) | body | no |  | Specifies the public IP connectivity to configure for the Route 53 Global Resolver. Public IP addresses let DNS clients send queries to the resolver over the internet. Valid values are the following:<br>- `ENABLED_RESERVED` - Public IP connectivity is enabled, and the global anycast public IP addresses are reserved for the Route 53 Global Resolver.<br>- `DISABLED_RESERVED` - Public IP connectivity is disabled, and the global anycast public IP addresses remain reserved for the Route 53 Global Resolver.<br>- `DISABLED_RELEASED` - Public IP connectivity is disabled, and the global anycast public IP addresses are released. |
| `regions` | list<string> | body | no |  | The list of Amazon Web Services Regions where the Global Resolver will operate. The resolver will be distributed across these Regions to provide global availability and low-latency DNS resolution. |

Response (`UpdateGlobalResolverOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Global Resolver. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Global Resolver. |
| `clientToken` | string | body | length 1..256 | A unique, case-sensitive identifier to ensure idempotency. This means that making the same request multiple times with the same `clientToken` has the same result every time. |
| `dnsName` | string | body | length 1..128 | The hostname to be used by the customers' DNS clients for certification validation. |
| `observabilityRegion` | string | body | length 0..32 | The Amazon Web Services Regions in which the users' Global Resolver query resolution logs will be propagated. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name of the Global Resolver. |
| `description` | string | body | length 1..256 | Description of the Global Resolver. |
| `regions` | list<string> | body |  | The Amazon Web Services Regions in which the Global Resolver will operate. |
| `createdAt` | timestamp | body |  | The time and date the Global Resolverwas created. |
| `updatedAt` | timestamp | body |  | The time and date the Global Resolver was updated. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The operational status of the Global Resolver. |
| `ipv4Addresses` | list<string> | body |  | List of anycast IPv4 addresses associated with the Global Resolver instance. |
| `ipv6Addresses` | list<string> | body |  | List of anycast IPv6 addresses associated with the updated Global Resolver instance. This field is only populated when ipAddressType is DUAL_STACK. |
| `ipAddressType` | [GlobalResolverIpAddressType](shapes-1.md#globalresolveripaddresstype) | body |  | The IP address type configured for the updated Global Resolver. |
| `publicIpStatus` | [PublicIpStatus](shapes-1.md#publicipstatus) | body |  | The public IP connectivity configured for the Route 53 Global Resolver. Public IP addresses let DNS clients send queries to the resolver over the internet. Valid values are the following:<br>- `ENABLED_RESERVED` - Public IP connectivity is enabled, and the global anycast public IP addresses are reserved for the Route 53 Global Resolver.<br>- `DISABLED_RESERVED` - Public IP connectivity is disabled, and the global anycast public IP addresses remain reserved for the Route 53 Global Resolver.<br>- `DISABLED_RELEASED` - Public IP connectivity is disabled, and the global anycast public IP addresses are released. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateHostedZoneAssociation`

- Updates the configuration of a hosted zone association.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /hosted-zone-associations/{hostedZoneAssociationId}` (success 200)
- CLI: `aws route53globalresolver update-hosted-zone-association`
- boto3: `update_hosted_zone_association` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:UpdateHostedZoneAssociation`
- Idempotent

Request (`UpdateHostedZoneAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `hostedZoneAssociationId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the private hosted zone association. |
| `name` | string | body | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name you want to update the hosted zone association to. |

Response (`UpdateHostedZoneAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the private hosted zone association. |
| `resourceArn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the private hosted zone association. |
| `hostedZoneId` | string | body | length 1..32 | The ID of the private hosted zone. |
| `hostedZoneName` | string | body | length 1..1024 | The name of the domain associated with the private hosted zone. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the private hosted zone association. |
| `createdAt` | timestamp | body |  | The time and date the private hosted zone association was created. |
| `updatedAt` | timestamp | body |  | The time and date the private hosted zone association was updated. |
| `status` | [HostedZoneAssociationStatus](shapes-1.md#hostedzoneassociationstatus) | body |  | The operational status of the private hosted zone association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53globalresolver/service/2022-09-27/route53globalresolver-2022-09-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53globalresolver.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/route53globalresolver/2022-09-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53globalresolver/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
