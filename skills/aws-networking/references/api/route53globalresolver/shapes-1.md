---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53globalresolver/service/2022-09-27/route53globalresolver-2022-09-27.json
---

# Amazon Route 53 Global Resolver data types (route53globalresolver)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `route53globalresolver`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53globalresolver/service/2022-09-27/route53globalresolver-2022-09-27.json#L1340-L1350 (shape `BlockOverrideDnsQueryType`, lines 1340-1350 of the model file, verbatim):

```json
    "com.amazonaws.route53globalresolver#BlockOverrideDnsQueryType": {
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

- Kind: structure (error, client, HTTP 403)
- You don't have permission to perform this operation. Check your IAM permissions and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccessSourcesItem

- Kind: structure
- Summary information about an access source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the access source. |
| `cidr` | string | no | length 0..43; model default `""` | The CIDR block that defines the IP address range for the access source. |
| `coreNetworkEndpointId` | string | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the core network endpoint associated with this access source. |
| `createdAt` | timestamp | yes |  | The date and time when the access source was created. |
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the access source. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no | model default `"NONE"` | The IP address type of the access source. |
| `name` | string | no | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the access source. |
| `dnsViewId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view that the access source is associated with. |
| `protocol` | [DnsProtocol](shapes-1.md#dnsprotocol) | yes |  | The protocol used by the access source. |
| `segment` | string | no | length 1..256 | The name of the segment associated with this access source. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | yes |  | The current status of the access source. |
| `updatedAt` | timestamp | yes |  | The date and time when the access source was last updated. |

### AccessTokenItem

- Kind: structure
- Summary information about a token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the token. |
| `arn` | string | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the token. |
| `createdAt` | timestamp | yes |  | The date and time when the token was created. |
| `dnsViewId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view associated with the token. |
| `expiresAt` | timestamp | yes |  | The date and time when the token expires. |
| `globalResolverId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the global resolver associated with the token. |
| `name` | string | no | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the token. |
| `status` | [TokenStatus](shapes-1.md#tokenstatus) | yes |  | The current status of the token. |
| `updatedAt` | timestamp | yes |  | The date and time when the token was last updated. |

### BatchCreateFirewallRuleInputItem

- Kind: structure
- Information about a DNS Firewall rule to create in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | yes |  | The action to take when a DNS query matches the firewall rule. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | no |  | The DNS record type for the custom response when the action is BLOCK. |
| `blockOverrideDomain` | string | no | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom domain name for the BLOCK response. |
| `blockOverrideTtl` | integer | no | range 0..604800 | The TTL value for the custom response when the action is BLOCK. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | no |  | The type of block response to return when the action is BLOCK. |
| `clientToken` | string | yes | length 1..256 | A unique string that identifies the request and ensures idempotency. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | no |  | The confidence threshold for advanced threat detection. |
| `description` | string | no | length 1..256 | A description of the firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | no |  | Whether to enable advanced DNS threat protection for the firewall rule. |
| `firewallDomainListId` | string | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the firewall domain list to associate with the rule. |
| `name` | string | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | A name for the firewall rule. |
| `priority` | long | no | range 1..10000 | The priority of the firewall rule. |
| `dnsViewId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view to associate the firewall rule with. |
| `qType` | string | no | length 0..16 | The DNS query type that the firewall rule should match. |

### BatchCreateFirewallRuleOutputItem

- Kind: structure
- Information about the result of creating a DNS Firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `firewallRule` | [BatchCreateFirewallRuleResult](shapes-1.md#batchcreatefirewallruleresult) | yes |  | The firewall rule that was created in the batch operation. |
| `code` | integer | yes |  | The HTTP response code for the batch operation result. |
| `message` | string | no |  | A message describing the result of the batch operation, including error details if applicable. |

### BatchCreateFirewallRuleResult

- Kind: structure
- The result of creating a firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | yes |  | The action configured for the created firewall rule. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | no |  | The DNS record type configured for the created firewall rule's custom response. |
| `blockOverrideDomain` | string | no | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom domain name configured for the created firewall rule's BLOCK response. |
| `blockOverrideTtl` | integer | no | range 0..604800 | The TTL value configured for the created firewall rule's custom response. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | no |  | The type of block response configured for the created firewall rule. |
| `clientToken` | string | yes | length 1..256 | The unique string that identified the request and ensured idempotency. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | no |  | The confidence threshold configured for the created firewall rule's advanced threat detection. |
| `createdAt` | timestamp | no |  | The date and time when the firewall rule was created. |
| `description` | string | no | length 1..256 | The description of the created firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | no |  | Whether advanced DNS threat protection is enabled for the created firewall rule. |
| `firewallDomainListId` | string | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the firewall domain list associated with the created firewall rule. |
| `id` | string | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the created firewall rule. |
| `managedDomainListName` | string | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the managed domain list associated with the created firewall rule. |
| `name` | string | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the created firewall rule. |
| `priority` | long | no | range 1..10000 | The priority of the created firewall rule. |
| `dnsViewId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view associated with the created firewall rule. |
| `queryType` | string | no | length 0..16 | The DNS query type that the created firewall rule matches. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | no |  | The current status of the created firewall rule. |
| `updatedAt` | timestamp | no |  | The date and time when the firewall rule was last updated. |

### BatchDeleteFirewallRuleInputItem

- Kind: structure
- Information about a DNS Firewall rule to delete in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `firewallRuleId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS Firewall rule to delete. |

### BatchDeleteFirewallRuleOutputItem

- Kind: structure
- The result of deleting a firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `firewallRule` | [BatchDeleteFirewallRuleResult](shapes-1.md#batchdeletefirewallruleresult) | yes |  | The firewall rule that was deleted in the batch operation. |
| `code` | integer | yes |  | The response code for the delete operation. |
| `message` | string | no |  | The response message for the delete operation. |

### BatchDeleteFirewallRuleResult

- Kind: structure
- Information about a firewall rule that was deleted in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..256 | The unique string that identified the request and ensured idempotency. |
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the deleted firewall rule. |
| `name` | string | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the deleted firewall rule. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | no |  | The final status of the deleted firewall rule. |

### BatchUpdateFirewallRuleInputItem

- Kind: structure
- Information for updating a firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | no |  | The action to take when a DNS query matches the firewall rule. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | no |  | The DNS record type for the custom response when the action is BLOCK. |
| `blockOverrideDomain` | string | no | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom domain name for the BLOCK response. |
| `blockOverrideTtl` | integer | no | range 0..604800 | The TTL value for the custom response when the action is BLOCK. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | no |  | The type of block response to return when the action is BLOCK. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | no |  | The confidence threshold for advanced threat detection. |
| `description` | string | no | length 1..256 | A description of the firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | no |  | Whether to enable advanced DNS threat protection for the firewall rule. |
| `firewallRuleId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the firewall rule to update. |
| `name` | string | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | A name for the firewall rule. |
| `priority` | long | no | range 1..10000 | The priority of the firewall rule. |

### BatchUpdateFirewallRuleOutputItem

- Kind: structure
- The result of updating a firewall rule in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `firewallRule` | [BatchUpdateFirewallRuleResult](shapes-1.md#batchupdatefirewallruleresult) | yes |  | The firewall rule that was updated in the batch operation. |
| `code` | integer | yes |  | The response code for the update operation. |
| `message` | string | no |  | The response message for the update operation. |

### BatchUpdateFirewallRuleResult

- Kind: structure
- Information about a firewall rule that was updated in a batch operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | no |  | The action configured for the updated firewall rule. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | no |  | The DNS record type configured for the updated firewall rule's custom response. |
| `blockOverrideDomain` | string | no | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom domain name configured for the updated firewall rule's BLOCK response. |
| `blockOverrideTtl` | integer | no | range 0..604800 | The TTL value configured for the updated firewall rule's custom response. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | no |  | The type of block response configured for the updated firewall rule. |
| `clientToken` | string | no | length 1..256 | The unique string that identified the request and ensured idempotency. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | no |  | The confidence threshold configured for the updated firewall rule's advanced threat detection. |
| `createdAt` | timestamp | no |  | The date and time when the firewall rule was originally created. |
| `description` | string | no | length 1..256 | The description of the updated firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | no |  | Whether advanced DNS threat protection is enabled for the updated firewall rule. |
| `firewallDomainListId` | string | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the firewall domain list associated with the updated firewall rule. |
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the updated firewall rule. |
| `name` | string | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the updated firewall rule. |
| `priority` | long | no | range 1..10000 | The priority of the updated firewall rule. |
| `dnsViewId` | string | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view associated with the updated firewall rule. |
| `queryType` | string | no | length 0..16 | The DNS query type that the updated firewall rule matches. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | no |  | The current status of the updated firewall rule. |
| `updatedAt` | timestamp | no |  | The date and time when the firewall rule was last updated. |

### BlockOverrideDnsQueryType

- Kind: enum

| Value | Description |
|---|---|
| `CNAME` |  |

### CRResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `OPERATIONAL` |  |
| `UPDATING` |  |
| `DELETING` |  |

### ConfidenceThreshold

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. This can occur when trying to modify a resource that is not in a valid state for the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The ID of the conflicting resource. |
| `resourceType` | string | yes |  | The type of the conflicting resource. |

### CoreNetworkEndpointDnsIpInputItem

- Kind: structure
- A DNS IP address configuration that you provide when you create a core network endpoint. Each item specifies an IP address for the endpoint to receive DNS queries, along with its DNS label, and the scope and Amazon Web Services Regions in which the address applies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ipv4Address` | string | no | length 1..15; pattern `^((25[0-5]\|(2[0-4]\|1\d\|[1-9]\|)\d)\.?\b){4}$` | The IPv4 address for the core network endpoint to receive DNS queries. |
| `ipv6Address` | string | no | length 1..39; pattern `^(?:[A-Fa-f0-9]{0,4}:){2,7}[A-Fa-f0-9]{1,4}$` | The IPv6 address for the core network endpoint to receive DNS queries. |
| `dnsLabel` | string | yes | length 1..32 | The DNS label to associate with the IP address. |
| `regionScope` | [RegionScopeType](shapes-1.md#regionscopetype) | yes |  | Indicates whether the IP address applies to all Amazon Web Services Regions or only to the specific Regions that you identify. When the value is `REGIONAL`, the Regions are listed in the `regions` field. |
| `regions` | list<string> | no |  | The Amazon Web Services Regions in which the IP address applies when the region scope is `REGIONAL`. |

### CoreNetworkEndpointDnsIpItem

- Kind: structure
- A DNS IP address configuration returned for a core network endpoint. Each item describes an IP address that the endpoint uses to receive DNS queries, along with its DNS label and name, and the scope and Amazon Web Services Regions in which the address applies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ipv4Address` | string | no | length 1..15; pattern `^((25[0-5]\|(2[0-4]\|1\d\|[1-9]\|)\d)\.?\b){4}$` | The IPv4 address that the core network endpoint uses to receive DNS queries. |
| `ipv6Address` | string | no | length 1..39; pattern `^(?:[A-Fa-f0-9]{0,4}:){2,7}[A-Fa-f0-9]{1,4}$` | The IPv6 address that the core network endpoint uses to receive DNS queries. |
| `dnsLabel` | string | yes | length 1..32 | The DNS label associated with the IP address. |
| `dnsName` | string | no | length 1..256 | The fully qualified DNS name associated with the IP address. |
| `regionScope` | [RegionScopeType](shapes-1.md#regionscopetype) | yes |  | Indicates whether the IP address applies to all Amazon Web Services Regions or only to the specific Regions that you identify. When the value is `REGIONAL`, the Regions are listed in the `regions` field. |
| `regions` | list<string> | no |  | The Amazon Web Services Regions in which the IP address applies when the region scope is `REGIONAL`. |

### CoreNetworkEndpointsItem

- Kind: structure
- Summary information about a core network endpoint. Route 53 Global Resolver returns one of these items for each endpoint in the response to a `ListCoreNetworkEndpoints` request. Each item describes the endpoint's identifiers, the Global Resolver and Cloud WAN core network that it connects, its DNS IP addresses, and its current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the core network endpoint. |
| `availableRegions` | list<string> | yes |  | The Amazon Web Services Regions in which the core network endpoint is available. |
| `coreNetworkArn` | string | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Cloud WAN core network that the endpoint connects to. |
| `createdAt` | timestamp | yes |  | The date and time when the core network endpoint was created. |
| `globalResolverId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The identifier of the Route 53 Global Resolver that the core network endpoint is associated with. |
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the core network endpoint. |
| `ipAddresses` | list<[CoreNetworkEndpointDnsIpItem](shapes-1.md#corenetworkendpointdnsipitem)> | yes |  | The DNS IP addresses that the core network endpoint uses to receive DNS queries. |
| `name` | string | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the core network endpoint. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | yes |  | The current status of the core network endpoint. |
| `updatedAt` | timestamp | yes |  | The date and time when the core network endpoint was last updated. |

### DNSViewSummary

- Kind: structure
- Summary information about a DNS view.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the DNS view. |
| `arn` | string | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the DNS view. |
| `clientToken` | string | yes | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `dnssecValidation` | [DnsSecValidationType](shapes-1.md#dnssecvalidationtype) | yes |  | Whether DNSSEC validation is enabled for the DNS view. |
| `ednsClientSubnet` | [EdnsClientSubnetType](shapes-1.md#ednsclientsubnettype) | yes |  | Whether EDNS Client Subnet injection is enabled for the DNS view. |
| `firewallRulesFailOpen` | [FirewallRulesFailOpenType](shapes-1.md#firewallrulesfailopentype) | yes |  | Whether firewall rules fail open when they cannot be evaluated. |
| `name` | string | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the DNS view. |
| `description` | string | no | length 1..256 | A description of the DNS view. |
| `globalResolverId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the global resolver that the DNS view is associated with. |
| `createdAt` | timestamp | yes |  | The date and time when the DNS view was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the DNS view was last updated. |
| `status` | [ProfileResourceStatus](shapes-1.md#profileresourcestatus) | yes |  | The current status of the DNS view. |

### DnsAdvancedProtection

- Kind: enum

| Value | Description |
|---|---|
| `DGA` |  |
| `DNS_TUNNELING` |  |
| `DICTIONARY_DGA` |  |

### DnsProtocol

- Kind: enum

| Value | Description |
|---|---|
| `DO53` |  |
| `DOH` |  |
| `DOT` |  |

### DnsSecValidationType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### EdnsClientSubnetType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### FirewallBlockResponse

- Kind: enum

| Value | Description |
|---|---|
| `NODATA` |  |
| `NXDOMAIN` |  |
| `OVERRIDE` |  |

### FirewallDomainListsItem

- Kind: structure
- Summary information about a firewall domain list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the firewall domain list. |
| `globalResolverId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the global resolver that the firewall domain list is associated with. |
| `createdAt` | timestamp | yes |  | The date and time when the firewall domain list was created. |
| `description` | string | no | length 1..256 | A description of the firewall domain list. |
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the firewall domain list. |
| `name` | string | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the firewall domain list. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | yes |  | The current status of the firewall domain list. |
| `updatedAt` | timestamp | yes |  | The date and time when the firewall domain list was last updated. |

### FirewallRuleAction

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `ALERT` |  |
| `BLOCK` |  |

### FirewallRulesFailOpenType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### FirewallRulesItem

- Kind: structure
- Summary information about a firewall rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | yes |  | The action configured for the firewall rule. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | no |  | The DNS record type configured for the firewall rule's custom response. |
| `blockOverrideDomain` | string | no | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom domain name configured for the firewall rule's BLOCK response. |
| `blockOverrideTtl` | integer | no | range 0..604800 | The TTL value configured for the firewall rule's custom response. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | no |  | The type of block response configured for the firewall rule. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | no |  | The confidence threshold configured for the firewall rule's advanced threat detection. |
| `createdAt` | timestamp | yes |  | The date and time when the firewall rule was created. |
| `description` | string | no | length 1..256 | The description of the firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | no |  | Whether advanced DNS threat protection is enabled for the firewall rule. |
| `firewallDomainListId` | string | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the firewall domain list associated with the firewall rule. |
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the firewall rule. |
| `name` | string | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the firewall rule. |
| `priority` | long | yes | range 1..10000 | The priority of the firewall rule. |
| `dnsViewId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view associated with the firewall rule. |
| `queryType` | string | no | length 0..16 | The DNS query type that the firewall rule matches. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | yes |  | The current status of the firewall rule. |
| `updatedAt` | timestamp | yes |  | The date and time when the firewall rule was last updated. |

### GlobalResolverIpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUAL_STACK` |  |

### GlobalResolversItem

- Kind: structure
- Summary information about a global resolver.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the global resolver. |
| `arn` | string | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the global resolver. |
| `clientToken` | string | yes | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `dnsName` | string | yes | length 1..128 | The DNS name of the global resolver. |
| `observabilityRegion` | string | no | length 0..32 | The Amazon Web Services Region where observability data is collected for the global resolver. |
| `name` | string | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the global resolver. |
| `description` | string | no | length 1..256 | A description of the global resolver. |
| `regions` | list<string> | yes |  | The Amazon Web Services Regions where the global resolver is deployed. |
| `createdAt` | timestamp | yes |  | The date and time when the global resolver was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the global resolver was last updated. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | yes |  | The current status of the global resolver. |
| `ipv4Addresses` | list<string> | yes |  | The IPv4 addresses assigned to the global resolver. |
| `ipv6Addresses` | list<string> | no |  | The IPv6 addresses assigned to the global resolver. This field is only populated when ipAddressType is DUAL_STACK. |
| `ipAddressType` | [GlobalResolverIpAddressType](shapes-1.md#globalresolveripaddresstype) | no |  | The IP address type configured for the global resolver. |
| `publicIpStatus` | [PublicIpStatus](shapes-1.md#publicipstatus) | no |  | The public IP connectivity configured for the Route 53 Global Resolver. Public IP addresses let DNS clients send queries to the resolver over the internet. Valid values are the following:<br>- `ENABLED_RESERVED` - Public IP connectivity is enabled, and the global anycast public IP addresses are reserved for the Route 53 Global Resolver.<br>- `DISABLED_RESERVED` - Public IP connectivity is disabled, and the global anycast public IP addresses remain reserved for the Route 53 Global Resolver.<br>- `DISABLED_RELEASED` - Public IP connectivity is disabled, and the global anycast public IP addresses are released. |

### HostedZoneAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `OPERATIONAL` |  |
| `DELETING` |  |

### HostedZoneAssociationSummary

- Kind: structure
- Summary information about a hosted zone association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the hosted zone association. |
| `resourceArn` | string | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the resource associated with the hosted zone. |
| `hostedZoneId` | string | yes | length 1..32 | The ID of the hosted zone. |
| `hostedZoneName` | string | yes | length 1..1024 | The name of the hosted zone. |
| `name` | string | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the hosted zone association. |
| `createdAt` | timestamp | yes |  | The date and time when the hosted zone association was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the hosted zone association was last updated. |
| `status` | [HostedZoneAssociationStatus](shapes-1.md#hostedzoneassociationstatus) | yes |  | The current status of the hosted zone association. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | Number of seconds in which the caller can retry the request. |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |
| `NONE` |  |

### ManagedFirewallDomainListsItem

- Kind: structure
- Summary information about a managed firewall domain list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 1..256 | A description of the managed firewall domain list. |
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the managed firewall domain list. |
| `name` | string | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the managed firewall domain list. |
| `managedListType` | string | yes |  | The type of the managed firewall domain list. |

### ProfileResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `OPERATIONAL` |  |
| `UPDATING` |  |
| `ENABLING` |  |
| `DISABLING` |  |
| `DISABLED` |  |
| `DELETING` |  |

### PublicIpStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED_RESERVED` |  |
| `DISABLED_RESERVED` |  |
| `DISABLED_RELEASED` |  |

### RegionScopeType

- Kind: enum
- Indicates the scope of Amazon Web Services Regions that a DNS IP address of a core network endpoint applies to. Valid values are the following:<br>- `ALL` - The IP address applies to all Amazon Web Services Regions in which the core network endpoint is available.<br>- `REGIONAL` - The IP address applies only to the specific Amazon Web Services Regions that you identify in the `regions` field.

| Value | Description |
|---|---|
| `ALL` | The IP address applies to all Amazon Web Services Regions in which the core network endpoint is available. |
| `REGIONAL` | The IP address applies only to the specific Amazon Web Services Regions that you identify in the `regions` field. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found. Verify the resource ID and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The unique ID of the resource referenced in the failed request. |
| `resourceType` | string | yes |  | The resource type of the resource referenced in the failed request. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed one or more service quotas. Check your current usage and quotas, then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The unique ID of the resource referenced in the failed request. |
| `resourceType` | string | yes |  | The resource type of the resource referenced in the failed request. |
| `serviceCode` | string | no |  | The code for the Amazon Web Services service that owns the quota. |
| `quotaCode` | string | no |  | The quota code recognized by the Amazon Web Services Service Quotas service. |

### SharedDNSViewSummary

- Kind: structure
- Summary information about a DNS view that has been shared with your Amazon Web Services account through Amazon Web Services RAM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the DNS view. |
| `arn` | string | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the DNS view. |
| `clientToken` | string | yes | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `dnssecValidation` | [DnsSecValidationType](shapes-1.md#dnssecvalidationtype) | yes |  | Whether DNSSEC validation is enabled for the DNS view. |
| `ednsClientSubnet` | [EdnsClientSubnetType](shapes-1.md#ednsclientsubnettype) | yes |  | Whether EDNS Client Subnet injection is enabled for the DNS view. |
| `firewallRulesFailOpen` | [FirewallRulesFailOpenType](shapes-1.md#firewallrulesfailopentype) | yes |  | Whether firewall rules fail open when they cannot be evaluated. |
| `name` | string | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the DNS view. |
| `description` | string | no | length 1..256 | A description of the DNS view. |
| `globalResolverId` | string | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the global resolver that the DNS view is associated with. |
| `createdAt` | timestamp | yes |  | The date and time when the DNS view was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the DNS view was last updated. |
| `status` | [ProfileResourceStatus](shapes-1.md#profileresourcestatus) | yes |  | The current status of the DNS view. |
| `ownerAccountId` | string | yes | length 12..32; pattern `^[0-9]+$` | The ID of the Amazon Web Services account that owns the DNS view and shared it with your Amazon Web Services account. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled due to too many requests. Wait a moment and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | no |  | The code for the Amazon Web Services service that owns the quota. |
| `quotaCode` | string | no |  | The quota code recognized by the Amazon Web Services Service Quotas service. |
| `retryAfterSeconds` | integer | no |  | Number of seconds in which the caller can retry the request. |

### TokenStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `OPERATIONAL` |  |
| `DELETING` |  |

### UpdateIpAddressEntry

- Kind: structure
- A single change to apply to the DNS IP addresses of a core network endpoint when you update it. Each entry specifies the operation to perform and the IP address details that the operation acts on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operation` | [UpdateIpAddressOperation](shapes-1.md#updateipaddressoperation) | yes |  | The operation to perform on the IP address. Valid values are `ADD`, `REMOVE`, and `UPDATE`. |
| `ipv4Address` | string | no | length 1..15; pattern `^((25[0-5]\|(2[0-4]\|1\d\|[1-9]\|)\d)\.?\b){4}$` | The IPv4 address that the operation acts on. |
| `ipv6Address` | string | no | length 1..39; pattern `^(?:[A-Fa-f0-9]{0,4}:){2,7}[A-Fa-f0-9]{1,4}$` | The IPv6 address that the operation acts on. |
| `dnsLabel` | string | no | length 1..32 | The DNS label associated with the IP address. |
| `regionScope` | [RegionScopeType](shapes-1.md#regionscopetype) | no |  | Indicates whether the IP address applies to all Amazon Web Services Regions or only to the specific Regions that you identify. When the value is `REGIONAL`, the Regions are listed in the `regions` field. |
| `regions` | list<string> | no |  | The Amazon Web Services Regions in which the IP address applies when the region scope is `REGIONAL`. |

### UpdateIpAddressOperation

- Kind: enum
- The type of change to apply to a DNS IP address of a core network endpoint during an update. Valid values are the following:<br>- `ADD` - Adds a new DNS IP address to the core network endpoint.<br>- `REMOVE` - Removes an existing DNS IP address from the core network endpoint.<br>- `UPDATE` - Updates the configuration of an existing DNS IP address on the core network endpoint.

| Value | Description |
|---|---|
| `ADD` | Adds a new DNS IP address to the core network endpoint. |
| `REMOVE` | Removes an existing DNS IP address from the core network endpoint. |
| `UPDATE` | Updates the configuration of an existing DNS IP address on the core network endpoint. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input parameters are invalid. Check the parameter values and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | Reason the request failed validation. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The list of fields that aren't valid. |

### ValidationExceptionField

- Kind: structure
- Information about a field that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field that failed validation. |
| `message` | string | yes |  | The validation error message for the field. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN_OPERATION` |  |
| `CANNOT_PARSE` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `OTHER` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53globalresolver/service/2022-09-27/route53globalresolver-2022-09-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
