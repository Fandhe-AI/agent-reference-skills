---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53globalresolver/service/2022-09-27/route53globalresolver-2022-09-27.json
---

# Amazon Route 53 Global Resolver operations (route53globalresolver) (part 1/2)

## Signature / Usage

Operations of `route53globalresolver` (sdkId `Route53GlobalResolver`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateHostedZone`, built from the `smithy.api#http` trait; no values or body.

```http
POST /hosted-zone-associations/{hostedZoneId} HTTP/1.1
```

## Options / Props

### `AssociateHostedZone`

- Associates a Route 53 private hosted zone with a Route 53 Global Resolver resource. This allows the resolver to resolve DNS queries for the private hosted zone from anywhere globally.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /hosted-zone-associations/{hostedZoneId}` (success 200)
- CLI: `aws route53globalresolver associate-hosted-zone`
- boto3: `associate_hosted_zone` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:AssociateHostedZone`
- Idempotent

Request (`AssociateHostedZoneInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `hostedZoneId` | string | uri | yes | length 1..32 | The ID of the Route 53 private hosted zone to associate with the Route 53 Global Resolver resource. |
| `resourceArn` | string | body | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | An Amazon Resource Name (ARN) of the Route 53 Global Resolver the private hosted zone will be associated to. |
| `name` | string | body | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name for the private hosted zone association. |

Response (`AssociateHostedZoneOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the association. |
| `resourceArn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | An Amazon Resource Name (ARN) of the Route 53 Global Resolver the private hosted zone is associated to. |
| `hostedZoneId` | string | body | length 1..32 | ID of the private hosted zone. |
| `hostedZoneName` | string | body | length 1..1024 | Name of the hosted zone (also the domain associated with the hosted zone). |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name for the private hosted zone association. |
| `createdAt` | timestamp | body |  | The date and time the private hosted zone association was created. |
| `updatedAt` | timestamp | body |  | The date and time the private hosted zone association was modified. |
| `status` | [HostedZoneAssociationStatus](shapes-1.md#hostedzoneassociationstatus) | body |  | Aggregate status for all the Amazon Web Services Regions in which the Route 53 Global Resolver exists. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchCreateFirewallRule`

- Creates multiple DNS firewall rules in a single operation. This is more efficient than creating rules individually when you need to set up multiple rules at once.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /firewall-rules/batch-create` (success 200)
- CLI: `aws route53globalresolver batch-create-firewall-rule`
- boto3: `batch_create_firewall_rule` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:BatchCreateFirewallRule`
- Idempotent

Request (`BatchCreateFirewallRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `firewallRules` | list<[BatchCreateFirewallRuleInputItem](shapes-1.md#batchcreatefirewallruleinputitem)> | body | yes |  | The `BatchCreateFirewallRuleInputItem` objects contain the information for each Firewall rule. |

Response (`BatchCreateFirewallRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failures` | list<[BatchCreateFirewallRuleOutputItem](shapes-1.md#batchcreatefirewallruleoutputitem)> | body |  | High level information about the DNS Firewall rules that failed to create. |
| `successes` | list<[BatchCreateFirewallRuleOutputItem](shapes-1.md#batchcreatefirewallruleoutputitem)> | body |  | High level information about the DNS Firewall rules that were created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchDeleteFirewallRule`

- Deletes multiple DNS firewall rules in a single operation. This is more efficient than deleting rules individually.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /firewall-rules/batch-delete` (success 200)
- CLI: `aws route53globalresolver batch-delete-firewall-rule`
- boto3: `batch_delete_firewall_rule` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:BatchDeleteFirewallRule`
- Idempotent

Request (`BatchDeleteFirewallRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `firewallRules` | list<[BatchDeleteFirewallRuleInputItem](shapes-1.md#batchdeletefirewallruleinputitem)> | body | yes |  | An array of the DNS Firewall IDs to be deleted. |

Response (`BatchDeleteFirewallRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failures` | list<[BatchDeleteFirewallRuleOutputItem](shapes-1.md#batchdeletefirewallruleoutputitem)> | body |  | High level information about the DNS Firewall rules that failed to delete. |
| `successes` | list<[BatchDeleteFirewallRuleOutputItem](shapes-1.md#batchdeletefirewallruleoutputitem)> | body |  | High level information about the DNS Firewall rules that were deleted successfully. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchUpdateFirewallRule`

- Updates multiple DNS firewall rules in a single operation. This is more efficient than updating rules individually.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /firewall-rules/batch-update` (success 200)
- CLI: `aws route53globalresolver batch-update-firewall-rule`
- boto3: `batch_update_firewall_rule` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:BatchUpdateFirewallRule`
- Idempotent

Request (`BatchUpdateFirewallRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `firewallRules` | list<[BatchUpdateFirewallRuleInputItem](shapes-1.md#batchupdatefirewallruleinputitem)> | body | yes |  | The DNS Firewall rule IDs to be updated. |

Response (`BatchUpdateFirewallRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failures` | list<[BatchUpdateFirewallRuleOutputItem](shapes-1.md#batchupdatefirewallruleoutputitem)> | body |  | High level information about the DNS Firewall rules that failed to update. |
| `successes` | list<[BatchUpdateFirewallRuleOutputItem](shapes-1.md#batchupdatefirewallruleoutputitem)> | body |  | High level information about the DNS Firewall rules that were successfully updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAccessSource`

- Creates an access source for a DNS view. Access sources define IP addresses or CIDR ranges that are allowed to send DNS queries to the Route 53 Global Resolver, along with the permitted DNS protocols.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /access-sources` (success 200)
- CLI: `aws route53globalresolver create-access-source`
- boto3: `create_access_source` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:CreateAccessSource`, `route53globalresolver:TagResource`
- Idempotent

Request (`CreateAccessSourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `cidr` | string | body | no | length 0..43 | The IP address or CIDR range that is allowed to send DNS queries to the Route 53 Global Resolver. |
| `clientToken` | string | body | no | length 1..256 | A unique string that identifies the request and ensures idempotency. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | no | model default `"IPV4"` | The IP address type for this access source. Valid values are IPV4, IPV6, and NONE. If you provide a CIDR range, this defaults to IPV4; otherwise it defaults to NONE. |
| `name` | string | body | no | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | A descriptive name for the access source. |
| `coreNetworkEndpointId` | string | body | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the core network endpoint to associate with this access source. |
| `segment` | string | body | no | length 1..256 | The name of the segment to associate with this access source. |
| `dnsViewId` | string | body | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view to associate with this access source. |
| `protocol` | [DnsProtocol](shapes-1.md#dnsprotocol) | body | yes |  | The DNS protocol that is permitted for this access source. Valid values are Do53 (DNS over port 53), DoT (DNS over TLS), and DoH (DNS over HTTPS). |
| `tags` | map<string, string> | body | no | length ..50 | Tags to associate with the access source. |

Response (`CreateAccessSourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the access source. |
| `cidr` | string | body | length 0..43; model default `""` | The IP address or CIDR range that is allowed to send DNS queries to the Route 53 Global Resolver. |
| `createdAt` | timestamp | body |  | The date and time when the access source was created. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier for the access source. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | model default `"NONE"` | The IP address type for this access source. Valid values are IPV4, IPV6, and NONE. |
| `coreNetworkEndpointId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the core network endpoint associated with this access source. |
| `segment` | string | body | length 1..256 | The name of the segment associated with this access source. |
| `name` | string | body | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The descriptive name of the access source. |
| `dnsViewId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view associated with this access source. |
| `protocol` | [DnsProtocol](shapes-1.md#dnsprotocol) | body |  | The DNS protocol that is permitted for this access source (Do53, DoT, or DoH). |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The operational status of the access source. |
| `updatedAt` | timestamp | body |  | The date and time when the access source was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAccessToken`

- Creates an access token for a DNS view. Access tokens provide token-based authentication for DNS-over-HTTPS (DoH) and DNS-over-TLS (DoT) connections to the Route 53 Global Resolver.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /tokens/{dnsViewId}` (success 200)
- CLI: `aws route53globalresolver create-access-token`
- boto3: `create_access_token` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:CreateAccessToken`, `route53globalresolver:TagResource`
- Idempotent

Request (`CreateAccessTokenInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..256 | A unique, case-sensitive identifier to ensure idempotency. This means that making the same request multiple times with the same `clientToken` has the same result every time. |
| `dnsViewId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view to associate with this token. |
| `expiresAt` | timestamp | body | no |  | The date and time when the token expires. Tokens can have a minimum expiration of 30 days and maximum of 365 days from creation. |
| `name` | string | body | no | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | A descriptive name for the access token. |
| `tags` | map<string, string> | body | no | length ..50 | An array of user-defined keys and optional values. These tags can be used for categorization and organization. |

Response (`CreateAccessTokenOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier for the access token. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the access token. |
| `clientToken` | string | body | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `createdAt` | timestamp | body |  | The date and time when the access token was created. |
| `dnsViewId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view associated with this access token. |
| `expiresAt` | timestamp | body |  | The date and time when the access token expires. |
| `name` | string | body | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the access token. |
| `status` | [TokenStatus](shapes-1.md#tokenstatus) | body |  | The operational status of the access token. |
| `value` | string | body | length 0..100; sensitive | The access token value. This token should be included in DoH and DoT requests for authentication. Keep this value secure as it provides access to your Route 53 Global Resolver. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateCoreNetworkEndpoint`

- Creates a core network endpoint, which enables DNS resolution for Amazon Web Services Cloud WAN core network segments. The endpoint connects a Route 53 Global Resolver to an Amazon Web Services Cloud WAN core network so that resources attached to the core network can send DNS queries to the resolver.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions, but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /core-network-endpoints` (success 200)
- CLI: `aws route53globalresolver create-core-network-endpoint`
- boto3: `create_core_network_endpoint` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:CreateCoreNetworkEndpoint`, `route53globalresolver:TagResource`
- Idempotent

Request (`CreateCoreNetworkEndpointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..256 | A unique, case-sensitive identifier that ensures the request is idempotent. Making the same request multiple times with the same `clientToken` produces the same result every time. |
| `coreNetworkArn` | string | body | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Cloud WAN core network to connect to this endpoint. |
| `globalResolverId` | string | body | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver to associate with this core network endpoint. |
| `ipAddresses` | list<[CoreNetworkEndpointDnsIpInputItem](shapes-1.md#corenetworkendpointdnsipinputitem)> | body | yes |  | The IP addresses that the core network endpoint uses to resolve DNS queries within the Amazon Web Services Cloud WAN core network. |
| `name` | string | body | no | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | A descriptive name for the core network endpoint. |
| `tags` | map<string, string> | body | no | length ..50 | An array of user-defined keys and optional values that you can use to categorize and organize the core network endpoint. |

Response (`CreateCoreNetworkEndpointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the core network endpoint. |
| `availableRegions` | list<string> | body |  | The Amazon Web Services Regions in which the core network endpoint is available. |
| `coreNetworkArn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Cloud WAN core network connected to the endpoint. |
| `createdAt` | timestamp | body |  | The date and time when the core network endpoint was created. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver associated with the core network endpoint. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the core network endpoint. |
| `ipAddresses` | list<[CoreNetworkEndpointDnsIpItem](shapes-1.md#corenetworkendpointdnsipitem)> | body |  | The IP addresses that the core network endpoint uses to resolve DNS queries within the Amazon Web Services Cloud WAN core network. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the core network endpoint. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The current status of the core network endpoint. |
| `updatedAt` | timestamp | body |  | The date and time when the core network endpoint was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDNSView`

- Creates a DNS view within a Route 53 Global Resolver. A DNS view models end users, user groups, networks, and devices, and serves as a parent resource that holds configurations controlling access, authorization, DNS firewall rules, and forwarding rules.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /dns-views/{globalResolverId}` (success 200)
- CLI: `aws route53globalresolver create-dns-view`
- boto3: `create_dns_view` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:CreateDNSView`, `route53globalresolver:TagResource`
- Idempotent

Request (`CreateDNSViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `globalResolverId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver to associate with this DNS view. |
| `clientToken` | string | body | no | length 1..256 | A unique string that identifies the request and ensures idempotency. |
| `name` | string | body | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | A descriptive name for the DNS view. |
| `dnssecValidation` | [DnsSecValidationType](shapes-1.md#dnssecvalidationtype) | body | no | model default `"DISABLED"` | Whether to enable DNSSEC validation for DNS queries in this DNS view. When enabled, the resolver verifies the authenticity and integrity of DNS responses from public name servers for DNSSEC-signed domains. |
| `ednsClientSubnet` | [EdnsClientSubnetType](shapes-1.md#ednsclientsubnettype) | body | no | model default `"DISABLED"` | Whether to enable EDNS Client Subnet injection for DNS queries in this DNS view. When enabled, client subnet information is forwarded to provide more accurate geographic-based DNS responses. |
| `firewallRulesFailOpen` | [FirewallRulesFailOpenType](shapes-1.md#firewallrulesfailopentype) | body | no | model default `"DISABLED"` | Determines the behavior when Route 53 Global Resolver cannot apply DNS firewall rules due to service impairment. When enabled, DNS queries are allowed through; when disabled, queries are blocked. |
| `description` | string | body | no | length 1..256 | An optional description for the DNS view. |
| `tags` | map<string, string> | body | no | length ..50 | Tags to associate with the DNS view. |

Response (`CreateDNSViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier for the DNS view. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the DNS view. |
| `clientToken` | string | body | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `dnssecValidation` | [DnsSecValidationType](shapes-1.md#dnssecvalidationtype) | body |  | Whether DNSSEC validation is enabled for DNS queries in this DNS view. |
| `ednsClientSubnet` | [EdnsClientSubnetType](shapes-1.md#ednsclientsubnettype) | body |  | Whether EDNS Client Subnet injection is enabled for DNS queries in this DNS view. |
| `firewallRulesFailOpen` | [FirewallRulesFailOpenType](shapes-1.md#firewallrulesfailopentype) | body |  | The behavior when Route 53 Global Resolver cannot apply DNS firewall rules due to service impairment. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The descriptive name of the DNS view. |
| `description` | string | body | length 1..256 | The description of the DNS view. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver instance the DNS view is created for. |
| `createdAt` | timestamp | body |  | The date and time when the DNS view was created. |
| `updatedAt` | timestamp | body |  | The date and time when the DNS view was last updated. |
| `status` | [ProfileResourceStatus](shapes-1.md#profileresourcestatus) | body |  | The operational status of the DNS view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateFirewallDomainList`

- Creates a firewall domain list. Domain lists are reusable sets of domain specifications that you use in DNS firewall rules to allow, block, or alert on DNS queries to specific domains.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /firewall-domain-lists/{globalResolverId}` (success 200)
- CLI: `aws route53globalresolver create-firewall-domain-list`
- boto3: `create_firewall_domain_list` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:CreateFirewallDomainList`, `route53globalresolver:TagResource`
- Idempotent

Request (`CreateFirewallDomainListInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..256 | A unique, case-sensitive identifier to ensure idempotency. This means that making the same request multiple times with the same `clientToken` has the same result every time. |
| `globalResolverId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver that the domain list will be associated with. |
| `description` | string | body | no | length 1..256 | An optional description for the firewall domain list. |
| `name` | string | body | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | A descriptive name for the firewall domain list. |
| `tags` | map<string, string> | body | no | length ..50 | An array of user-defined keys and optional values. These tags can be used for categorization and organization. |

Response (`CreateFirewallDomainListOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | An Amazon Resource Name (ARN) for the domain list. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver that the domain list is associated with. |
| `createdAt` | timestamp | body |  | The time and date the domain list was created on. |
| `description` | string | body | length 1..256 | Description for the domain list. |
| `domainCount` | integer | body |  | Number of domains in the domain list. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the domain list. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name of the domain list. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | Creation status of the domain list. |
| `updatedAt` | timestamp | body |  | The time and date the domain list was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateFirewallRule`

- Creates a DNS firewall rule. Firewall rules define actions (ALLOW, BLOCK, or ALERT) to take on DNS queries that match specified domain lists, managed domain lists, or advanced threat protections.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /firewall-rules` (success 200)
- CLI: `aws route53globalresolver create-firewall-rule`
- boto3: `create_firewall_rule` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:CreateFirewallRule`
- Idempotent

Request (`CreateFirewallRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | body | yes |  | The action that DNS Firewall should take on a DNS query when it matches one of the domains in the rule's domain list:<br>- `ALLOW` - Permit the request to go through.<br>- `ALERT` - Permit the request and send metrics and logs to CloudWatch.<br>- `BLOCK` - Disallow the request. This option requires additional details in the rule's `BlockResponse`. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | body | no |  | The DNS record's type. This determines the format of the record value that you provided in `BlockOverrideDomain`. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`.<br>This setting is required if the `BlockResponse` setting is `OVERRIDE`. |
| `blockOverrideDomain` | string | body | no | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom DNS record to send back in response to the query. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`.<br>This setting is required if the `BlockResponse` setting is `OVERRIDE`. |
| `blockOverrideTtl` | integer | body | no | range 0..604800 | The recommended amount of time, in seconds, for the DNS resolver or web browser to cache the provided override record. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`.<br>This setting is required if the `BlockResponse` setting is `OVERRIDE`. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | body | no |  | The response to return when the action is BLOCK. Valid values are NXDOMAIN (domain does not exist), NODATA (domain exists but no records), or OVERRIDE (return custom response). |
| `clientToken` | string | body | no | length 1..256 | A unique, case-sensitive identifier to ensure idempotency. This means that making the same request multiple times with the same `clientToken` has the same result every time. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | body | no |  | The confidence threshold for advanced threat detection. Valid values are HIGH, MEDIUM, or LOW, indicating the accuracy level required for threat detection. |
| `description` | string | body | no | length 1..256 | An optional description for the firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | body | no |  | Whether to enable advanced DNS threat protection for this rule. Advanced protection can detect and block DNS tunneling and Domain Generation Algorithm (DGA) threats. |
| `firewallDomainListId` | string | body | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the firewall domain list to use in this rule. |
| `name` | string | body | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | A descriptive name for the firewall rule. |
| `priority` | long | body | no | range 1..10000 | The priority of this rule. Rules are evaluated in priority order, with lower numbers having higher priority. When a DNS query matches multiple rules, the rule with the highest priority (lowest number) is applied. |
| `dnsViewId` | string | body | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view to associate with this firewall rule. |
| `qType` | string | body | no | length 0..16 | The DNS query type to match for this rule. Examples include A (IPv4 address), AAAA (IPv6 address), MX (mail exchange), or TXT (text record). |

Response (`CreateFirewallRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | body |  | The action that DNS Firewall takes on DNS queries that match this rule. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | body |  | The DNS record type for the custom response when blockResponse is OVERRIDE. |
| `blockOverrideDomain` | string | body | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom domain to return when the action is BLOCK and blockResponse is OVERRIDE. |
| `blockOverrideTtl` | integer | body | range 0..604800 | The time-to-live (TTL) value for the custom response when blockResponse is OVERRIDE. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | body |  | The response to return when the action is BLOCK. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | body |  | The confidence threshold for advanced threat detection. |
| `createdAt` | timestamp | body |  | The date and time when the firewall rule was created. |
| `description` | string | body | length 1..256 | The description of the firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | body |  | Whether advanced DNS threat protection is enabled for this rule. |
| `firewallDomainListId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the firewall domain list used in this rule. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier for the firewall rule. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the firewall rule. |
| `priority` | long | body | range 1..10000 | The priority of the firewall rule. |
| `dnsViewId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view associated with this firewall rule. |
| `queryType` | string | body | length 0..16 | The DNS query type that this rule matches. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The operational status of the firewall rule. |
| `updatedAt` | timestamp | body |  | The date and time when the firewall rule was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateGlobalResolver`

- Creates a new Route 53 Global Resolver instance. A Route 53 Global Resolver is a global, internet-accessible DNS resolver that provides secure DNS resolution for both public and private domains through global anycast IP addresses.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /global-resolver` (success 200)
- CLI: `aws route53globalresolver create-global-resolver`
- boto3: `create_global_resolver` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:CreateGlobalResolver`, `route53globalresolver:TagResource`
- Idempotent

Request (`CreateGlobalResolverInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..256 | A unique string that identifies the request and ensures idempotency. If you make multiple requests with the same client token, only one Route 53 Global Resolver is created. |
| `description` | string | body | no | length 1..256 | An optional description for the Route 53 Global Resolver instance. Maximum length of 1024 characters. |
| `ipAddressType` | [GlobalResolverIpAddressType](shapes-1.md#globalresolveripaddresstype) | body | no |  | The IP address type for the Route 53 Global Resolver. Valid values are IPV4 (default) or DUAL_STACK for both IPv4 and IPv6 support. |
| `publicIpStatus` | [PublicIpStatus](shapes-1.md#publicipstatus) | body | no |  | Specifies the public IP connectivity to configure for the Route 53 Global Resolver. Public IP addresses let DNS clients send queries to the resolver over the internet. Valid values are the following:<br>- `ENABLED_RESERVED` - Public IP connectivity is enabled, and the global anycast public IP addresses are reserved for the Route 53 Global Resolver.<br>- `DISABLED_RESERVED` - Public IP connectivity is disabled, and the global anycast public IP addresses remain reserved for the Route 53 Global Resolver.<br>- `DISABLED_RELEASED` - Public IP connectivity is disabled, and the global anycast public IP addresses are released. |
| `name` | string | body | yes | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | A descriptive name for the Route 53 Global Resolver instance. Maximum length of 64 characters. |
| `observabilityRegion` | string | body | no | length 0..32 | The Amazon Web Services Region where query resolution logs and metrics will be aggregated and delivered. If not specified, logging is not enabled. |
| `regions` | list<string> | body | yes |  | List of Amazon Web Services Regions where the Route 53 Global Resolver will operate. The resolver will be distributed across these Regions to provide global availability and low-latency DNS resolution. |
| `tags` | map<string, string> | body | no | length ..50 | Tags to associate with the Route 53 Global Resolver. Tags are key-value pairs that help you organize and identify your resources. |

Response (`CreateGlobalResolverOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier for the Route 53 Global Resolver. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Route 53 Global Resolver. |
| `clientToken` | string | body | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `createdAt` | timestamp | body |  | The date and time when the Route 53 Global Resolver was created. |
| `description` | string | body | length 1..256 | The description of the Route 53 Global Resolver. |
| `dnsName` | string | body | length 1..128 | The hostname that DNS clients should use for TLS certificate validation when connecting to the Route 53 Global Resolver. This value resolves to the global anycast IP addresses for the resolver. |
| `ipAddressType` | [GlobalResolverIpAddressType](shapes-1.md#globalresolveripaddresstype) | body |  | The IP address type configured for the Route 53 Global Resolver (IPV4 or DUAL_STACK). |
| `publicIpStatus` | [PublicIpStatus](shapes-1.md#publicipstatus) | body |  | The public IP connectivity configured for the Route 53 Global Resolver. Public IP addresses let DNS clients send queries to the resolver over the internet. Valid values are the following:<br>- `ENABLED_RESERVED` - Public IP connectivity is enabled, and the global anycast public IP addresses are reserved for the Route 53 Global Resolver.<br>- `DISABLED_RESERVED` - Public IP connectivity is disabled, and the global anycast public IP addresses remain reserved for the Route 53 Global Resolver.<br>- `DISABLED_RELEASED` - Public IP connectivity is disabled, and the global anycast public IP addresses are released. |
| `ipv4Addresses` | list<string> | body |  | The global anycast IPv4 addresses associated with the Route 53 Global Resolver. DNS clients can send queries to these addresses from anywhere on the internet. |
| `ipv6Addresses` | list<string> | body |  | The global anycast IPv6 addresses associated with the Route 53 Global Resolver. This field is only populated when ipAddressType is DUAL_STACK. DNS clients can send queries to these addresses from anywhere on the internet. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the Route 53 Global Resolver. |
| `observabilityRegion` | string | body | length 0..32 | The Amazon Web Services Region where observability data for the Route 53 Global Resolver is stored. |
| `regions` | list<string> | body |  | The Amazon Web Services Regions where the Route 53 Global Resolver is deployed and operational. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The current status of the Route 53 Global Resolver. Possible values are CREATING (being provisioned), UPDATING (being modified), OPERATIONAL (ready to serve queries), or DELETING (being removed). |
| `updatedAt` | timestamp | body |  | The date and time when the Route 53 Global Resolver was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAccessSource`

- Deletes an access source. This operation cannot be undone.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `DELETE /access-sources/{accessSourceId}` (success 200)
- CLI: `aws route53globalresolver delete-access-source`
- boto3: `delete_access_source` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:DeleteAccessSource`
- Idempotent

Request (`DeleteAccessSourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessSourceId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the access source to delete. |

Response (`DeleteAccessSourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the deleted access source. |
| `cidr` | string | body | length 0..43; model default `""` | The IP address or CIDR range of the deleted access source. |
| `coreNetworkEndpointId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the core network endpoint associated with this access source. |
| `createdAt` | timestamp | body |  | The date and time when the access source was originally created. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the deleted access source. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | model default `"NONE"` | The IP address type of the deleted access source. Valid values are IPV4, IPV6, and NONE. |
| `name` | string | body | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the deleted access source. |
| `dnsViewId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view that was associated with the deleted access source. |
| `protocol` | [DnsProtocol](shapes-1.md#dnsprotocol) | body |  | The DNS protocol that was permitted for the deleted access source. |
| `segment` | string | body | length 1..256 | The name of the segment associated with this access source. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The final status of the deleted access source. |
| `updatedAt` | timestamp | body |  | The date and time when the access source was last updated before deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAccessToken`

- Deletes an access token. This operation cannot be undone.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `DELETE /tokens/{accessTokenId}` (success 200)
- CLI: `aws route53globalresolver delete-access-token`
- boto3: `delete_access_token` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:DeleteAccessToken`
- Idempotent

Request (`DeleteAccessTokenInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessTokenId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the access token to delete. |

Response (`DeleteAccessTokenOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the deleted access token. |
| `status` | [TokenStatus](shapes-1.md#tokenstatus) | body |  | The final status of the deleted access token. |
| `deletedAt` | timestamp | body |  | The date and time when the access token was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCoreNetworkEndpoint`

- Deletes a core network endpoint. This operation cannot be undone.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions, but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `DELETE /core-network-endpoints/{coreNetworkEndpointId}` (success 200)
- CLI: `aws route53globalresolver delete-core-network-endpoint`
- boto3: `delete_core_network_endpoint` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:DeleteCoreNetworkEndpoint`
- Idempotent

Request (`DeleteCoreNetworkEndpointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `coreNetworkEndpointId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the core network endpoint to delete. |

Response (`DeleteCoreNetworkEndpointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the deleted core network endpoint. |
| `availableRegions` | list<string> | body |  | The Amazon Web Services Regions in which the deleted core network endpoint was available. |
| `coreNetworkArn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Cloud WAN core network that was connected to the deleted endpoint. |
| `createdAt` | timestamp | body |  | The date and time when the core network endpoint was originally created. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver that was associated with the deleted core network endpoint. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the deleted core network endpoint. |
| `ipAddresses` | list<[CoreNetworkEndpointDnsIpItem](shapes-1.md#corenetworkendpointdnsipitem)> | body |  | The IP addresses that the deleted core network endpoint used to resolve DNS queries within the Amazon Web Services Cloud WAN core network. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the deleted core network endpoint. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The final status of the deleted core network endpoint. |
| `updatedAt` | timestamp | body |  | The date and time when the core network endpoint was last updated before deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDNSView`

- Deletes a DNS view. This operation cannot be undone.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `DELETE /dns-views/{dnsViewId}` (success 200)
- CLI: `aws route53globalresolver delete-dns-view`
- boto3: `delete_dns_view` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:DeleteDNSView`
- Idempotent

Request (`DeleteDNSViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `dnsViewId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the DNS view to delete. |

Response (`DeleteDNSViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the deleted DNS view. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the deleted DNS view. |
| `clientToken` | string | body | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `dnssecValidation` | [DnsSecValidationType](shapes-1.md#dnssecvalidationtype) | body |  | Whether DNSSEC validation was enabled for the deleted DNS view. |
| `ednsClientSubnet` | [EdnsClientSubnetType](shapes-1.md#ednsclientsubnettype) | body |  | Whether EDNS Client Subnet injection was enabled for the deleted DNS view. |
| `firewallRulesFailOpen` | [FirewallRulesFailOpenType](shapes-1.md#firewallrulesfailopentype) | body |  | The firewall rules fail-open behavior that was configured for the deleted DNS view. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the deleted DNS view. |
| `description` | string | body | length 1..256 | The description of the deleted DNS view. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver that the deleted DNS view was associated with. |
| `createdAt` | timestamp | body |  | The date and time when the DNS view was originally created. |
| `updatedAt` | timestamp | body |  | The date and time when the DNS view was last updated before deletion. |
| `status` | [ProfileResourceStatus](shapes-1.md#profileresourcestatus) | body |  | The final status of the deleted DNS view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteFirewallDomainList`

- Deletes a firewall domain list. This operation cannot be undone.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `DELETE /firewall-domain-lists/{firewallDomainListId}` (success 200)
- CLI: `aws route53globalresolver delete-firewall-domain-list`
- boto3: `delete_firewall_domain_list` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:DeleteFirewallDomainList`
- Idempotent

Request (`DeleteFirewallDomainListInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `firewallDomainListId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the firewall domain list to delete. |

Response (`DeleteFirewallDomainListOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the deleted firewall domain list. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the deleted firewall domain list. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the deleted firewall domain list. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The final status of the deleted firewall domain list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteFirewallRule`

- Deletes a DNS firewall rule. This operation cannot be undone.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `DELETE /firewall-rules/{firewallRuleId}` (success 200)
- CLI: `aws route53globalresolver delete-firewall-rule`
- boto3: `delete_firewall_rule` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:DeleteFirewallRule`
- Idempotent

Request (`DeleteFirewallRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `firewallRuleId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the firewall rule to delete. |

Response (`DeleteFirewallRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | body |  | The action that was configured for the deleted firewall rule. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | body |  | The DNS record type that was configured for the deleted firewall rule's custom response. |
| `blockOverrideDomain` | string | body | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom domain that was configured for the deleted firewall rule's BLOCK response. |
| `blockOverrideTtl` | integer | body | range 0..604800 | The TTL value that was configured for the deleted firewall rule's custom response. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | body |  | The block response type that was configured for the deleted firewall rule. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | body |  | The confidence threshold that was configured for the deleted firewall rule's advanced threat detection. |
| `createdAt` | timestamp | body |  | The date and time when the firewall rule was originally created. |
| `description` | string | body | length 1..256 | The description of the deleted firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | body |  | Whether advanced DNS threat protection was enabled for the deleted firewall rule. |
| `firewallDomainListId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the firewall domain list that was associated with the deleted firewall rule. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the deleted firewall rule. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the deleted firewall rule. |
| `priority` | long | body | range 1..10000 | The priority that was configured for the deleted firewall rule. |
| `dnsViewId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view that was associated with the deleted firewall rule. |
| `queryType` | string | body | length 0..16 | The DNS query type that the deleted firewall rule was configured to match. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The final status of the deleted firewall rule. |
| `updatedAt` | timestamp | body |  | The date and time when the firewall rule was last updated before deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteGlobalResolver`

- Deletes a Route 53 Global Resolver instance. This operation cannot be undone. All associated DNS views, access sources, tokens, and firewall rules are also deleted.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `DELETE /global-resolver/{globalResolverId}` (success 200)
- CLI: `aws route53globalresolver delete-global-resolver`
- boto3: `delete_global_resolver` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:DeleteGlobalResolver`
- Idempotent

Request (`DeleteGlobalResolverInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `globalResolverId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the Route 53 Global Resolver to delete. |

Response (`DeleteGlobalResolverOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the deleted Route 53 Global Resolver. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the deleted Route 53 Global Resolver. |
| `clientToken` | string | body | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `dnsName` | string | body | length 1..128 | The hostname that DNS clients used for TLS certificate validation when connecting to the deleted Route 53 Global Resolver. |
| `observabilityRegion` | string | body | length 0..32 | The Amazon Web Services Region where observability data for the deleted Route 53 Global Resolver was stored. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the deleted Route 53 Global Resolver. |
| `description` | string | body | length 1..256 | The description of the deleted Route 53 Global Resolver. |
| `regions` | list<string> | body |  | The Amazon Web Services Regions where the deleted Route 53 Global Resolver was deployed and operational. |
| `createdAt` | timestamp | body |  | The date and time when the Route 53 Global Resolver was originally created. |
| `updatedAt` | timestamp | body |  | The date and time when the Route 53 Global Resolver was last updated before deletion. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The final status of the deleted Route 53 Global Resolver. |
| `ipv4Addresses` | list<string> | body |  | The global anycast IPv4 addresses that were associated with the deleted Route 53 Global Resolver. |
| `ipv6Addresses` | list<string> | body |  | The global anycast IPv6 addresses that were associated with the deleted Route 53 Global Resolver. |
| `ipAddressType` | [GlobalResolverIpAddressType](shapes-1.md#globalresolveripaddresstype) | body |  | The IP address type that was configured for the deleted Route 53 Global Resolver. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisableDNSView`

- Disables a DNS view, preventing it from serving DNS queries.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /dns-views/{dnsViewId}/disable` (success 200)
- CLI: `aws route53globalresolver disable-dns-view`
- boto3: `disable_dns_view` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:DisableDNSView`
- Idempotent

Request (`DisableDNSViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `dnsViewId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the DNS view to disable. |

Response (`DisableDNSViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the disabled DNS view. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the disabled DNS view. |
| `clientToken` | string | body | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `dnssecValidation` | [DnsSecValidationType](shapes-1.md#dnssecvalidationtype) | body |  | Whether DNSSEC validation is enabled for the disabled DNS view. |
| `ednsClientSubnet` | [EdnsClientSubnetType](shapes-1.md#ednsclientsubnettype) | body |  | Whether EDNS Client Subnet injection is enabled for the disabled DNS view. |
| `firewallRulesFailOpen` | [FirewallRulesFailOpenType](shapes-1.md#firewallrulesfailopentype) | body |  | The firewall rules fail-open behavior configured for the disabled DNS view. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the disabled DNS view. |
| `description` | string | body | length 1..256 | The description of the disabled DNS view. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver that the disabled DNS view is associated with. |
| `createdAt` | timestamp | body |  | The date and time when the DNS view was originally created. |
| `updatedAt` | timestamp | body |  | The date and time when the DNS view was last updated. |
| `status` | [ProfileResourceStatus](shapes-1.md#profileresourcestatus) | body |  | The current status of the disabled DNS view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateHostedZone`

- Disassociates a Route 53 private hosted zone from a Route 53 Global Resolver resource.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `DELETE /hosted-zone-associations/hosted-zone/{hostedZoneId}/resource-arn/{resourceArn+}` (success 200)
- CLI: `aws route53globalresolver disassociate-hosted-zone`
- boto3: `disassociate_hosted_zone` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:DisassociateHostedZone`
- Idempotent

Request (`DisassociateHostedZoneInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `hostedZoneId` | string | uri | yes | length 1..32 | The ID of the Route 53 private hosted zone to disassociate. |
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Route 53 Global Resolver resource to disassociate the hosted zone from. |

Response (`DisassociateHostedZoneOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the disassociation. |
| `resourceArn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Route 53 Global Resolver resource that the hosted zone was disassociated from. |
| `hostedZoneId` | string | body | length 1..32 | The ID of the Route 53 private hosted zone that was disassociated. |
| `hostedZoneName` | string | body | length 1..1024 | The name of the Route 53 private hosted zone that was disassociated. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the association that was removed. |
| `createdAt` | timestamp | body |  | The date and time when the association was originally created. |
| `updatedAt` | timestamp | body |  | The date and time when the association was last updated before disassociation. |
| `status` | [HostedZoneAssociationStatus](shapes-1.md#hostedzoneassociationstatus) | body |  | The final status of the disassociation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `EnableDNSView`

- Enables a disabled DNS view, allowing it to serve DNS queries again.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /dns-views/{dnsViewId}/enable` (success 200)
- CLI: `aws route53globalresolver enable-dns-view`
- boto3: `enable_dns_view` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:EnableDNSView`
- Idempotent

Request (`EnableDNSViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `dnsViewId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the DNS view to enable. |

Response (`EnableDNSViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the enabled DNS view. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the enabled DNS view. |
| `clientToken` | string | body | length 1..256 | The unique string that identifies the request and ensures idempotency. |
| `dnssecValidation` | [DnsSecValidationType](shapes-1.md#dnssecvalidationtype) | body |  | Whether DNSSEC validation is enabled for the enabled DNS view. |
| `ednsClientSubnet` | [EdnsClientSubnetType](shapes-1.md#ednsclientsubnettype) | body |  | Whether EDNS Client Subnet injection is enabled for the enabled DNS view. |
| `firewallRulesFailOpen` | [FirewallRulesFailOpenType](shapes-1.md#firewallrulesfailopentype) | body |  | The firewall rules fail-open behavior configured for the enabled DNS view. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the enabled DNS view. |
| `description` | string | body | length 1..256 | The description of the enabled DNS view. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver that the enabled DNS view is associated with. |
| `createdAt` | timestamp | body |  | The date and time when the DNS view was originally created. |
| `updatedAt` | timestamp | body |  | The date and time when the DNS view was last updated. |
| `status` | [ProfileResourceStatus](shapes-1.md#profileresourcestatus) | body |  | The current status of the enabled DNS view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccessSource`

- Retrieves information about an access source.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /access-sources/{accessSourceId}` (success 200)
- CLI: `aws route53globalresolver get-access-source`
- boto3: `get_access_source` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:GetAccessSource`
- Read-only

Request (`GetAccessSourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessSourceId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the access source to retrieve. |

Response (`GetAccessSourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the access source. |
| `cidr` | string | body | length 0..43; model default `""` | The IP range for the rule's parameters in CIDR notation. |
| `coreNetworkEndpointId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the core network endpoint associated with this access source. |
| `createdAt` | timestamp | body |  | The time and date the rule was created. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID for the rule. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | model default `"NONE"` | The IP address type. |
| `name` | string | body | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name for the access source. |
| `dnsViewId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID for the DNS view that the rule is associated to. |
| `protocol` | [DnsProtocol](shapes-1.md#dnsprotocol) | body |  | The protocol determines how data is transmitted to a Global Resolver instance. |
| `segment` | string | body | length 1..256 | The name of the segment associated with this access source. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | Information about the status of the rule. |
| `updatedAt` | timestamp | body |  | The time and date the access source was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccessToken`

- Retrieves information about an access token.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /tokens/{accessTokenId}` (success 200)
- CLI: `aws route53globalresolver get-access-token`
- boto3: `get_access_token` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:GetAccessToken`
- Read-only

Request (`GetAccessTokenInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessTokenId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the token. |

Response (`GetAccessTokenOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the token. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the token. |
| `clientToken` | string | body | length 1..256 | A unique, case-sensitive identifier to ensure idempotency. This means that making the same request multiple times with the same `clientToken` has the same result every time. |
| `createdAt` | timestamp | body |  | The time and date the token was created. |
| `dnsViewId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the DNS view the token is associated to. |
| `expiresAt` | timestamp | body |  | The token's expiration time and date. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the Global Resolver. |
| `name` | string | body | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name of the token. |
| `status` | [TokenStatus](shapes-1.md#tokenstatus) | body |  | The operational status of the token. |
| `updatedAt` | timestamp | body |  | The time and date the token was created. |
| `value` | string | body | length 0..100; sensitive | The value of the token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCoreNetworkEndpoint`

- Retrieves information about a core network endpoint.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions, but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /core-network-endpoints/{coreNetworkEndpointId}` (success 200)
- CLI: `aws route53globalresolver get-core-network-endpoint`
- boto3: `get_core_network_endpoint` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:GetCoreNetworkEndpoint`
- Read-only

Request (`GetCoreNetworkEndpointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `coreNetworkEndpointId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the core network endpoint to retrieve information about. |

Response (`GetCoreNetworkEndpointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the core network endpoint. |
| `availableRegions` | list<string> | body |  | The Amazon Web Services Regions in which the core network endpoint is available. |
| `coreNetworkArn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Cloud WAN core network connected to the endpoint. |
| `createdAt` | timestamp | body |  | The date and time when the core network endpoint was created. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver associated with the core network endpoint. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the core network endpoint. |
| `ipAddresses` | list<[CoreNetworkEndpointDnsIpItem](shapes-1.md#corenetworkendpointdnsipitem)> | body |  | The IP addresses that the core network endpoint uses to resolve DNS queries within the Amazon Web Services Cloud WAN core network. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the core network endpoint. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The current status of the core network endpoint. |
| `updatedAt` | timestamp | body |  | The date and time when the core network endpoint was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDNSView`

- Retrieves information about a DNS view.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /dns-views/{dnsViewId}` (success 200)
- CLI: `aws route53globalresolver get-dns-view`
- boto3: `get_dns_view` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:GetDNSView`
- Read-only

Request (`GetDNSViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `dnsViewId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view to retrieve information about. |

Response (`GetDNSViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the DNS view. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | Amazon Resource Name (ARN) of the DNS view. |
| `clientToken` | string | body | length 1..256 | A unique, case-sensitive identifier to ensure idempotency. This means that making the same request multiple times with the same `clientToken` has the same result every time. |
| `dnssecValidation` | [DnsSecValidationType](shapes-1.md#dnssecvalidationtype) | body |  | Specifies whether DNSSEC is enabled or disabled for the DNS view. |
| `ednsClientSubnet` | [EdnsClientSubnetType](shapes-1.md#ednsclientsubnettype) | body |  | Specifies whether edns0 client subnet is enabled. |
| `firewallRulesFailOpen` | [FirewallRulesFailOpenType](shapes-1.md#firewallrulesfailopentype) | body |  | Specifies the DNS Firewall failure mode configuration. When enabled, the DNS Firewall allows DNS queries to proceed if it's unable to properly evaluate them. When disabled, the DNS Firewall blocks DNS queries it's unable to evaluate. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name of the DNS view. |
| `description` | string | body | length 1..256 | Description of the DNS view. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the Global Resolver the DNS view is associated to. |
| `createdAt` | timestamp | body |  | The time and date the DNS view was creates on. |
| `updatedAt` | timestamp | body |  | The time and date the DNS view was updated on. |
| `status` | [ProfileResourceStatus](shapes-1.md#profileresourcestatus) | body |  | Operational status of the DNS view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFirewallDomainList`

- Retrieves information about a firewall domain list.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /firewall-domain-lists/{firewallDomainListId}` (success 200)
- CLI: `aws route53globalresolver get-firewall-domain-list`
- boto3: `get_firewall_domain_list` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:GetFirewallDomainList`
- Read-only

Request (`GetFirewallDomainListInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `firewallDomainListId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the domain list. |

Response (`GetFirewallDomainListOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | Amazon Resource Name (ARN) of the domain list. |
| `globalResolverId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the Global Resolver that the domain list is associated to. |
| `clientToken` | string | body | length 1..256 | A unique, case-sensitive identifier to ensure idempotency. This means that making the same request multiple times with the same `clientToken` has the same result every time. |
| `createdAt` | timestamp | body |  | The time and date the domain list was created. |
| `description` | string | body | length 1..256 | The description of the domain list. |
| `domainCount` | integer | body |  | Number of domains in the domain list. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the domain list. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name of the domain list. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | Operational status of the domain list. |
| `statusMessage` | string | body |  | Additional information about the status of the domain list. |
| `updatedAt` | timestamp | body |  | The date and time the domain list was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFirewallRule`

- Retrieves information about a DNS firewall rule.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /firewall-rules/{firewallRuleId}` (success 200)
- CLI: `aws route53globalresolver get-firewall-rule`
- boto3: `get_firewall_rule` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:GetFirewallRule`
- Read-only

Request (`GetFirewallRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `firewallRuleId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the DNS Firewall rule. |

Response (`GetFirewallRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | body |  | The action that DNS Firewall should take on a DNS query when it matches one of the domains in the rule's domain list, or a threat in a DNS Firewall Advanced rule. |
| `blockOverrideDnsType` | [BlockOverrideDnsQueryType](shapes-1.md#blockoverridednsquerytype) | body |  | The DNS record's type. This determines the format of the record value that you provided in `BlockOverrideDomain`. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `blockOverrideDomain` | string | body | length 1..256; pattern `` ^\*?[a-zA-Z0-9!"#$%&'()*+,./:;<=>?@\[\\\]^_`{\|}~-]+$ `` | The custom DNS record to send back in response to the query. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `blockOverrideTtl` | integer | body | range 0..604800 | The recommended amount of time, in seconds, for the DNS resolver or web browser to cache the provided override record. Used for the rule action `BLOCK` with a `BlockResponse` setting of `OVERRIDE`. |
| `blockResponse` | [FirewallBlockResponse](shapes-1.md#firewallblockresponse) | body |  | The way that you want DNS Firewall to block the request. Used for the rule action setting `BLOCK`. |
| `confidenceThreshold` | [ConfidenceThreshold](shapes-1.md#confidencethreshold) | body |  | The confidence threshold for DNS Firewall Advanced. You must provide this value when you create a DNS Firewall Advanced rule. |
| `createdAt` | timestamp | body |  | The time and date the DNS Firewall rule was created. |
| `description` | string | body | length 1..256 | The description of the DNS Firewall rule. |
| `dnsAdvancedProtection` | [DnsAdvancedProtection](shapes-1.md#dnsadvancedprotection) | body |  | The type of the DNS Firewall Advanced rule. Valid values are DGA, DNS_TUNNELING, and DICTIONARY_DGA. |
| `firewallDomainListId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of a DNS Firewall domain list. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the DNS Firewall rule. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the DNS Firewall rule. |
| `priority` | long | body | range 1..10000 | The setting that determines the processing order of the rule in the rule group. DNS Firewall processes the rules in a rule group by order of priority, starting from the lowest setting. |
| `dnsViewId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The DNS view ID the DNS Firewall is associated with. |
| `queryType` | string | body | length 0..16 | The DNS query type you want the rule to evaluate. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The operational status of the DNS Firewall rule. |
| `updatedAt` | timestamp | body |  | The date and time the DNS Firewall rule was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetGlobalResolver`

- Retrieves information about a Route 53 Global Resolver instance.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /global-resolver/{globalResolverId}` (success 200)
- CLI: `aws route53globalresolver get-global-resolver`
- boto3: `get_global_resolver` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:GetGlobalResolver`
- Read-only

Request (`GetGlobalResolverInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `globalResolverId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Route 53 Global Resolver to retrieve information about. |

Response (`GetGlobalResolverOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Global Resolver. |
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Global Resolver. |
| `clientToken` | string | body | length 1..256 | A unique, case-sensitive identifier to ensure idempotency. This means that making the same request multiple times with the same `clientToken` has the same result every time. |
| `dnsName` | string | body | length 1..128 | The hostname used by the customers' DNS clients for certification validation. |
| `observabilityRegion` | string | body | length 0..32 | The Amazon Web Services Regions in which the users' Global Resolver query resolution logs will be propagated. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the Global Resolver. |
| `description` | string | body | length 1..256 | The description of the Global Resolver. |
| `regions` | list<string> | body |  | The Amazon Web Services Regions in which the Global Resolver operate. |
| `createdAt` | timestamp | body |  | The date and time the Global Resolver was created. |
| `updatedAt` | timestamp | body |  | The date and time the Global Resolver was updated. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The operational status of the Global Resolver. |
| `ipv4Addresses` | list<string> | body |  | List of anycast IPv4 addresses associated with the Global Resolver instance. |
| `ipv6Addresses` | list<string> | body |  | List of anycast IPv6 addresses associated with the Global Resolver instance. This field is only populated when ipAddressType is DUAL_STACK. |
| `ipAddressType` | [GlobalResolverIpAddressType](shapes-1.md#globalresolveripaddresstype) | body |  | The IP address type configured for the Global Resolver. |
| `publicIpStatus` | [PublicIpStatus](shapes-1.md#publicipstatus) | body |  | The public IP connectivity configured for the Route 53 Global Resolver. Public IP addresses let DNS clients send queries to the resolver over the internet. Valid values are the following:<br>- `ENABLED_RESERVED` - Public IP connectivity is enabled, and the global anycast public IP addresses are reserved for the Route 53 Global Resolver.<br>- `DISABLED_RESERVED` - Public IP connectivity is disabled, and the global anycast public IP addresses remain reserved for the Route 53 Global Resolver.<br>- `DISABLED_RELEASED` - Public IP connectivity is disabled, and the global anycast public IP addresses are released. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetHostedZoneAssociation`

- Retrieves information about a hosted zone association.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /hosted-zone-associations/{hostedZoneAssociationId}` (success 200)
- CLI: `aws route53globalresolver get-hosted-zone-association`
- boto3: `get_hosted_zone_association` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:GetHostedZoneAssociation`
- Read-only

Request (`GetHostedZoneAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `hostedZoneAssociationId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the private hosted zone association. |

Response (`GetHostedZoneAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the private hosted zone association. |
| `resourceArn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | Amazon Resource Name (ARN) of the DNS view the private hosted zone is associated to. |
| `hostedZoneId` | string | body | length 1..32 | ID of the hosted zone associated to the DNS view. |
| `hostedZoneName` | string | body | length 1..1024 | Name of the domain associated with the private hosted zone. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name of the private hosted zone association. |
| `createdAt` | timestamp | body |  | The time and date the private hosted zone association was created. |
| `updatedAt` | timestamp | body |  | The time and date the private hosted zone association was updated. |
| `status` | [HostedZoneAssociationStatus](shapes-1.md#hostedzoneassociationstatus) | body |  | The operational status of the private hosted zone association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetManagedFirewallDomainList`

- Retrieves information about an Amazon Web Services-managed firewall domain list. Managed domain lists contain domains associated with malicious activity, content categories, or specific threats.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /managed-firewall-domain-lists/{managedFirewallDomainListId}` (success 200)
- CLI: `aws route53globalresolver get-managed-firewall-domain-list`
- boto3: `get_managed_firewall_domain_list` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:GetManagedFirewallDomainList`
- Read-only

Request (`GetManagedFirewallDomainListInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `managedFirewallDomainListId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the Managed Domain List. |

Response (`GetManagedFirewallDomainListOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `description` | string | body | length 1..256 | Description of the Managed Domain List. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the Managed Domain List. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name of the Managed Domain List. |
| `managedListType` | string | body |  | Type of the managed category. This is either `THREAT` or `CONTENT`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ImportFirewallDomains`

- Imports a list of domains from an Amazon S3 file into a firewall domain list. The file should contain one domain per line.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /firewall-domain-lists/{firewallDomainListId}/domains/s3_file_url` (success 200)
- CLI: `aws route53globalresolver import-firewall-domains`
- boto3: `import_firewall_domains` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ImportFirewallDomains`

Request (`ImportFirewallDomainsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainFileUrl` | string | body | yes |  | The fully qualified URL of the file in Amazon S3 that contains the list of domains to import. The file should contain one domain per line. |
| `firewallDomainListId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the DNS Firewall domain list that you want to import the domain list to. |
| `operation` | string | body | yes |  | This value is `REPLACE`, and it updates the domain list to match the list of domains in the imported file. |

Response (`ImportFirewallDomainsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the DNS Firewall domain list that you imported the domain list to. |
| `name` | string | body | length 1..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | Name of the DNS Firewall domain list. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | Operational status of the DNS Firewall domain list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccessSources`

- Lists all access sources with pagination support.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /access-sources` (success 200)
- CLI: `aws route53globalresolver list-access-sources`
- boto3: `list_access_sources` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListAccessSources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `accessSources`
- Read-only

Request (`ListAccessSourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of results to retrieve in a single call. |
| `nextToken` | string | query `next_token` | no |  | A pagination token used for large sets of results that can't be returned in a single response. |
| `filters` | map<string, list<string>> | query `*` | no |  | Values to filter the results. |

Response (`ListAccessSourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `accessSources` | list<[AccessSourcesItem](shapes-1.md#accesssourcesitem)> | body |  | An array containing information about the access sources, such as the ID and CIDR. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccessTokens`

- Lists all access tokens for a DNS view with pagination support.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /tokens/dns-view/{dnsViewId}` (success 200)
- CLI: `aws route53globalresolver list-access-tokens`
- boto3: `list_access_tokens` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListAccessTokens`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `accessTokens`
- Read-only

Request (`ListAccessTokensInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of results to retrieve in a single call. |
| `nextToken` | string | query `next_token` | no |  | A pagination token used for large sets of results that can't be returned in a single response. |
| `dnsViewId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view to list the tokens for. |
| `filters` | map<string, list<string>> | query `*` | no |  | Filtering parameters. |

Response (`ListAccessTokensOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `accessTokens` | list<[AccessTokenItem](shapes-1.md#accesstokenitem)> | body |  | List of the tokens. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCoreNetworkEndpoints`

- Lists the core network endpoints in your Amazon Web Services account, with pagination support.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions, but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /core-network-endpoints` (success 200)
- CLI: `aws route53globalresolver list-core-network-endpoints`
- boto3: `list_core_network_endpoints` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListCoreNetworkEndpoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `coreNetworkEndpoints`
- Read-only

Request (`ListCoreNetworkEndpointsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of results to retrieve in a single call. |
| `nextToken` | string | query `next_token` | no |  | A pagination token used for large sets of results that can't be returned in a single response. |
| `filters` | map<string, list<string>> | query `*` | no |  | Values to filter the results. |

Response (`ListCoreNetworkEndpointsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `coreNetworkEndpoints` | list<[CoreNetworkEndpointsItem](shapes-1.md#corenetworkendpointsitem)> | body |  | An array of information about the core network endpoints. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDNSViews`

- Lists all DNS views for a Route 53 Global Resolver with pagination support.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /dns-views/resolver/{globalResolverId}` (success 200)
- CLI: `aws route53globalresolver list-dns-views`
- boto3: `list_dns_views` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListDNSViews`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dnsViews`
- Read-only

Request (`ListDNSViewsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of results to retrieve in a single call. |
| `nextToken` | string | query `next_token` | no |  | A pagination token used for large sets of results that can't be returned in a single response. |
| `globalResolverId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The Global Resolver ID. |

Response (`ListDNSViewsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `dnsViews` | list<[DNSViewSummary](shapes-1.md#dnsviewsummary)> | body |  | An array of information about the DNS views, such as whether DNSSEC is enabled and the creation time. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallDomainLists`

- Lists all firewall domain lists for a Route 53 Global Resolver with pagination support.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /firewall-domain-lists` (success 200)
- CLI: `aws route53globalresolver list-firewall-domain-lists`
- boto3: `list_firewall_domain_lists` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListFirewallDomainLists`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `firewallDomainLists`
- Read-only

Request (`ListFirewallDomainListsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of results to retrieve in a single call. |
| `nextToken` | string | query `next_token` | no |  | A pagination token used for large sets of results that can't be returned in a single response. |
| `globalResolverId` | string | query `global_resolver_id` | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the Global Resolver that contains the DNS view the domain lists are associated to. |

Response (`ListFirewallDomainListsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `firewallDomainLists` | list<[FirewallDomainListsItem](shapes-1.md#firewalldomainlistsitem)> | body |  | List of the DNS Firewall domain lists. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallDomains`

- Lists all the domains in DNS Firewall domain list you have created.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /firewall-domain-lists/{firewallDomainListId}/domains` (success 200)
- CLI: `aws route53globalresolver list-firewall-domains`
- boto3: `list_firewall_domains` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListFirewallDomains`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `domains`
- Read-only

Request (`ListFirewallDomainsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of results to retrieve in a single call. |
| `nextToken` | string | query `next_token` | no |  | A pagination token used for large sets of results that can't be returned in a single response. |
| `firewallDomainListId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the DNS Firewall domain list. |

Response (`ListFirewallDomainsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `domains` | list<string> | body |  | List of domains in the specified domain list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFirewallRules`

- Lists all DNS firewall rules for a DNS view with pagination support.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /firewall-rules` (success 200)
- CLI: `aws route53globalresolver list-firewall-rules`
- boto3: `list_firewall_rules` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListFirewallRules`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `firewallRules`
- Read-only

Request (`ListFirewallRulesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of results to retrieve in a single call. |
| `nextToken` | string | query `next_token` | no |  | A pagination token used for large sets of results that can't be returned in a single response. |
| `dnsViewId` | string | query `dnsview_id` | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | ID of the DNS view. |
| `filters` | map<string, list<string>> | query `*` | no |  | Values to filter the results. |

Response (`ListFirewallRulesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `firewallRules` | list<[FirewallRulesItem](shapes-1.md#firewallrulesitem)> | body |  | List of the firewall rules and information about them. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGlobalResolvers`

- Lists all Route 53 Global Resolver instances in your account with pagination support.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /global-resolver` (success 200)
- CLI: `aws route53globalresolver list-global-resolvers`
- boto3: `list_global_resolvers` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListGlobalResolvers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `globalResolvers`
- Read-only

Request (`ListGlobalResolversInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of Route 53 Global Resolver instances to return in the response. Valid range is 1-100. |
| `nextToken` | string | query `next_token` | no |  | The token for the next page of results. This value is returned in the response if there are more results to retrieve. |

Response (`ListGlobalResolversOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `globalResolvers` | list<[GlobalResolversItem](shapes-1.md#globalresolversitem)> | body |  | Paginated list of Global Resolvers. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListHostedZoneAssociations`

- Lists hosted zone associations with pagination support. Specify a DNS view through the `resourceArn` parameter to list the hosted zone associations for that DNS view, or omit it to list all hosted zone associations in your Amazon Web Services account.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /hosted-zone-associations` (success 200)
- CLI: `aws route53globalresolver list-hosted-zone-associations`
- boto3: `list_hosted_zone_associations` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListHostedZoneAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `hostedZoneAssociations`
- Read-only

Request (`ListHostedZoneAssociationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of results to retrieve in a single call. |
| `nextToken` | string | query `next_token` | no |  | A pagination token used for large sets of results that can't be returned in a single response. |
| `resourceArn` | string | query `resourceArn` | no | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the DNS view to list hosted zone associations for. This parameter is optional; if you omit it, all hosted zone associations in your Amazon Web Services account are returned. |

Response (`ListHostedZoneAssociationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `hostedZoneAssociations` | list<[HostedZoneAssociationSummary](shapes-1.md#hostedzoneassociationsummary)> | body |  | List of the private hosted zone associations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedFirewallDomainLists`

- Returns a paginated list of the Amazon Web Services Managed DNS Lists and the categories for DNS Firewall. The categories are either `THREAT` or `CONTENT`.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /list-managed-firewall-domain-lists/{managedFirewallDomainListType}` (success 200)
- CLI: `aws route53globalresolver list-managed-firewall-domain-lists`
- boto3: `list_managed_firewall_domain_lists` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListManagedFirewallDomainLists`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `managedFirewallDomainLists`
- Read-only

Request (`ListManagedFirewallDomainListsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of results to retrieve in a single call. |
| `nextToken` | string | query `next_token` | no |  | A pagination token used for large sets of results that can't be returned in a single response. |
| `managedFirewallDomainListType` | string | uri | yes |  | The category of the Manage DNS list either `THREAT` or `CONTENT`. |

Response (`ListManagedFirewallDomainListsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `managedFirewallDomainLists` | list<[ManagedFirewallDomainListsItem](shapes-1.md#managedfirewalldomainlistsitem)> | body |  | List of the Managed Domain Lists. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSharedDNSViews`

- Lists the DNS views that have been shared with your Amazon Web Services account through Amazon Web Services Resource Access Manager (Amazon Web Services RAM), with pagination support.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `GET /shared-dns-views` (success 200)
- CLI: `aws route53globalresolver list-shared-dns-views`
- boto3: `list_shared_dns_views` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListSharedDNSViews`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dnsViews`
- Read-only

Request (`ListSharedDNSViewsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max_results` | no |  | The maximum number of results to retrieve in a single call. |
| `nextToken` | string | query `next_token` | no |  | A pagination token used for large sets of results that can't be returned in a single response. |

Response (`ListSharedDNSViewsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call. |
| `dnsViews` | list<[SharedDNSViewSummary](shapes-1.md#shareddnsviewsummary)> | body |  | An array of information about the DNS views shared with your Amazon Web Services account, including the Amazon Web Services account that owns each DNS view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags associated with a Route 53 Global Resolver resource.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /get-all-tags` (success 200)
- CLI: `aws route53globalresolver list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | Amazon Resource Name (ARN) for the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length ..50 | An array of user-defined keys and optional values. These tags can be used for categorization and organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `TagResource`

- Adds or updates tags for a Route 53 Global Resolver resource. Tags are key-value pairs that help you organize and identify your resources.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /tag-resource` (success 200)
- CLI: `aws route53globalresolver tag-resource`
- boto3: `tag_resource` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | Amazon Resource Name (ARN) of the resource to be tagged. |
| `tags` | map<string, string> | body | yes | length ..50 | An array of user-defined keys and optional values. These tags can be used for categorization and organization. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a Route 53 Global Resolver resource.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `POST /untag-resource` (success 200)
- CLI: `aws route53globalresolver untag-resource`
- boto3: `untag_resource` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | body | yes |  | The tag keys associated with the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAccessSource`

- Updates the configuration of an access source.<br>Important:<br>Route 53 Global Resolver is a global service that supports resolvers in multiple Amazon Web Services Regions but you must specify the US East (Ohio) Region to create, update, or otherwise work with Route 53 Global Resolver resources. That is, for example, specify `--region us-east-2` on Amazon Web Services CLI commands.
- HTTP: `PATCH /access-sources/{accessSourceId}` (success 200)
- CLI: `aws route53globalresolver update-access-source`
- boto3: `update_access_source` (client `route53globalresolver`)
- IAM actions: `route53globalresolver:UpdateAccessSource`
- Idempotent

Request (`UpdateAccessSourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessSourceId` | string | uri | yes | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the access source to update. |
| `cidr` | string | body | no | length 0..43 | The CIDR block for the access source. |
| `dnsViewId` | string | body | no | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view to associate with this access source. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | no |  | The IP address type for the access source. |
| `name` | string | body | no | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the access source. |
| `protocol` | [DnsProtocol](shapes-1.md#dnsprotocol) | body | no |  | The protocol for the access source. |

Response (`UpdateAccessSourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..2048; pattern `^arn:[-.a-z0-9]{1,63}:[-.a-z0-9]{1,63}:[-.a-z0-9]{0,63}:[-.a-z0-9]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the updated access source. |
| `cidr` | string | body | length 0..43; model default `""` | The CIDR block of the updated access source. |
| `coreNetworkEndpointId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the core network endpoint associated with this access source. |
| `createdAt` | timestamp | body |  | The date and time when the access source was originally created. |
| `id` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The unique identifier of the updated access source. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | model default `"NONE"` | The IP address type of the updated access source. |
| `name` | string | body | length 1..32; pattern `^(?!^[0-9]+$)([a-zA-Z0-9-_/' ']+)$` | The name of the updated access source. |
| `dnsViewId` | string | body | length 1..64; pattern `^[-.a-zA-Z0-9]+$` | The ID of the DNS view associated with the updated access source. |
| `protocol` | [DnsProtocol](shapes-1.md#dnsprotocol) | body |  | The protocol of the updated access source. |
| `segment` | string | body | length 1..256 | The name of the segment associated with this access source. |
| `status` | [CRResourceStatus](shapes-1.md#crresourcestatus) | body |  | The current status of the updated access source. |
| `updatedAt` | timestamp | body |  | The date and time when the access source was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53globalresolver/service/2022-09-27/route53globalresolver-2022-09-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53globalresolver.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/route53globalresolver/2022-09-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53globalresolver/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
