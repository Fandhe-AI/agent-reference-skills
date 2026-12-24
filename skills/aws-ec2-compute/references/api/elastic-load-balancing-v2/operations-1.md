---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json
---

# Elastic Load Balancing operations (elastic-load-balancing-v2) (part 1/2)

## Signature / Usage

Operations of `elastic-load-balancing-v2` (sdkId `Elastic Load Balancing v2`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddListenerCertificates`

- Adds the specified SSL server certificate to the certificate list for the specified HTTPS or TLS listener.<br>If the certificate in already in the certificate list, the call is successful but the certificate is not added again.<br>For more information, see [SSL certificates](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/https-listener-certificates.html) in the Application Load Balancers Guide or [Server certificates](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/tls-listener-certificates.html) in the Network Load Balancers Guide.
- HTTP: `POST /` with `Action=AddListenerCertificates`
- CLI: `aws elbv2 add-listener-certificates`
- boto3: `add_listener_certificates` (client `elbv2`)
- IAM actions: `elasticloadbalancing:AddListenerCertificates`

Request (`AddListenerCertificatesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes |  | The Amazon Resource Name (ARN) of the listener. |
| `Certificates` | list<[Certificate](shapes-1.md#certificate)> | yes |  | The certificate to add. You can specify one certificate per call. Set `CertificateArn` to the certificate ARN but do not set `IsDefault`. |

Response (`AddListenerCertificatesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificates` | list<[Certificate](shapes-1.md#certificate)> |  | Information about the certificates in the certificate list. |

Errors: [`CertificateNotFoundException`](shapes-1.md#certificatenotfoundexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`TooManyCertificatesException`](shapes-1.md#toomanycertificatesexception)

### `AddTags`

- Adds the specified tags to the specified Elastic Load Balancing resource. You can tag your Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups, trust stores, listeners, and rules.<br>Each tag consists of a key and an optional value. If a resource already has a tag with the same key, `AddTags` updates its value.
- HTTP: `POST /` with `Action=AddTags`
- CLI: `aws elbv2 add-tags`
- boto3: `add_tags` (client `elbv2`)
- IAM actions: `elasticloadbalancing:AddTags`

Request (`AddTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArns` | list<string> | yes |  | The Amazon Resource Name (ARN) of the resource. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1.. | The tags. |

Response (`AddTagsOutput`):

(no members)

Errors: [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception), [`RuleNotFoundException`](shapes-1.md#rulenotfoundexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

Example from the model (`smithy.api#examples` of `AddTags`, lines 264-282 of the model file, verbatim): To add tags to a load balancer

```json
          {
            "title": "To add tags to a load balancer",
            "documentation": "This example adds the specified tags to the specified load balancer.",
            "input": {
              "ResourceArns": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188"
              ],
              "Tags": [
                {
                  "Key": "project",
                  "Value": "lima"
                },
                {
                  "Key": "department",
                  "Value": "digital-media"
                }
              ]
            }
          }
```

### `AddTrustStoreRevocations`

- Adds the specified revocation file to the specified trust store.
- HTTP: `POST /` with `Action=AddTrustStoreRevocations`
- CLI: `aws elbv2 add-trust-store-revocations`
- boto3: `add_trust_store_revocations` (client `elbv2`)
- IAM actions: `elasticloadbalancing:AddTrustStoreRevocations`

Request (`AddTrustStoreRevocationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | yes |  | The Amazon Resource Name (ARN) of the trust store. |
| `RevocationContents` | list<[RevocationContent](shapes-1.md#revocationcontent)> | no |  | The revocation file to add. |

Response (`AddTrustStoreRevocationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustStoreRevocations` | list<[TrustStoreRevocation](shapes-1.md#truststorerevocation)> |  | Information about the revocation file added to the trust store. |

Errors: [`InvalidRevocationContentException`](shapes-1.md#invalidrevocationcontentexception), [`RevocationContentNotFoundException`](shapes-1.md#revocationcontentnotfoundexception), [`TooManyTrustStoreRevocationEntriesException`](shapes-1.md#toomanytruststorerevocationentriesexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

### `CreateListener`

- Creates a listener for the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer.<br>For more information, see the following:<br>- [Listeners for your Application Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-listeners.html)<br>- [Listeners for your Network Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-listeners.html)<br>- [Listeners for your Gateway Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/gateway-listeners.html)<br>This operation is idempotent, which means that it completes at most one time. If you attempt to create multiple listeners with the same settings, each call succeeds.
- HTTP: `POST /` with `Action=CreateListener`
- CLI: `aws elbv2 create-listener`
- boto3: `create_listener` (client `elbv2`)
- IAM actions: `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateListener`

Request (`CreateListenerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | yes |  | The Amazon Resource Name (ARN) of the load balancer. |
| `Protocol` | [ProtocolEnum](shapes-1.md#protocolenum) | no |  | The protocol for connections from clients to the load balancer. For Application Load Balancers, the supported protocols are HTTP and HTTPS. For Network Load Balancers, the supported protocols are TCP, TLS, UDP, TCP_UDP, QUIC, and TCP_QUIC. You can’t specify the UDP, TCP_UDP, QUIC, or TCP_QUIC protocol if dual-stack mode is enabled. You can't specify a protocol for a Gateway Load Balancer. |
| `Port` | integer | no | range 1..65535 | The port on which the load balancer is listening. You can't specify a port for a Gateway Load Balancer. |
| `SslPolicy` | string | no |  | [HTTPS and TLS listeners] The security policy that defines which protocols and ciphers are supported.<br>We recommend `ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09`, which supports TLS 1.3 and TLS 1.2 and offers hybrid post-quantum key exchange. For more information about post-quantum cryptography, see [Migrating to quantum-resistant cryptography](http://aws.amazon.com/security/post-quantum-cryptography/migrating-to-post-quantum-cryptography/) on the Amazon Web Services website.<br>- If you need a FIPS security policy, we recommend `ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09`.<br>- [Application Load Balancers] If you need a CNSA 2.0 security policy, we recommend `ELBSecurityPolicy-TLS13-1-2-CNSA2-INTEROP2-FIPS-PQ-2026-07`.<br>For more information, see [Security policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html) in the Application Load Balancers Guide and [Security policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/describe-ssl-policies.html) in the Network Load Balancers Guide. |
| `Certificates` | list<[Certificate](shapes-1.md#certificate)> | no |  | [HTTPS and TLS listeners] The default certificate for the listener. You must provide exactly one certificate. Set `CertificateArn` to the certificate ARN but do not set `IsDefault`. |
| `DefaultActions` | list<[Action](shapes-1.md#action)> | yes |  | The actions for the default rule. |
| `AlpnPolicy` | list<string> | no |  | [TLS listeners] The name of the Application-Layer Protocol Negotiation (ALPN) policy. You can specify one policy name. The following are the possible values:<br>- `HTTP1Only`<br>- `HTTP2Only`<br>- `HTTP2Optional`<br>- `HTTP2Preferred`<br>- `None`<br>For more information, see [ALPN policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-listeners.html#alpn-policies) in the Network Load Balancers Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags to assign to the listener. |
| `MutualAuthentication` | [MutualAuthenticationAttributes](shapes-1.md#mutualauthenticationattributes) | no |  | [HTTPS and TLS listeners] The mutual authentication configuration information. |

Response (`CreateListenerOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listeners` | list<[Listener](shapes-1.md#listener)> |  | Information about the listener. |

Errors: [`ALPNPolicyNotSupportedException`](shapes-1.md#alpnpolicynotsupportedexception), [`CertificateNotFoundException`](shapes-1.md#certificatenotfoundexception), [`DuplicateListenerException`](shapes-1.md#duplicatelistenerexception), [`IncompatibleProtocolsException`](shapes-1.md#incompatibleprotocolsexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`InvalidLoadBalancerActionException`](shapes-1.md#invalidloadbalanceractionexception), [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception), [`SSLPolicyNotFoundException`](shapes-1.md#sslpolicynotfoundexception), [`TargetGroupAssociationLimitException`](shapes-1.md#targetgroupassociationlimitexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception), [`TooManyActionsException`](shapes-1.md#toomanyactionsexception), [`TooManyCertificatesException`](shapes-1.md#toomanycertificatesexception), [`TooManyListenersException`](shapes-1.md#toomanylistenersexception), [`TooManyRegistrationsForTargetIdException`](shapes-1.md#toomanyregistrationsfortargetidexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`TooManyTargetsException`](shapes-1.md#toomanytargetsexception), [`TooManyUniqueTargetGroupsPerLoadBalancerException`](shapes-1.md#toomanyuniquetargetgroupsperloadbalancerexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception), [`TrustStoreNotReadyException`](shapes-1.md#truststorenotreadyexception), [`UnsupportedProtocolException`](shapes-2.md#unsupportedprotocolexception)

Example from the model (`smithy.api#examples` of `CreateListener`, lines 1229-1259 of the model file, verbatim): To create an HTTP listener

```json
          {
            "title": "To create an HTTP listener",
            "documentation": "This example creates an HTTP listener for the specified load balancer that forwards requests to the specified target group.",
            "input": {
              "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
              "Protocol": "HTTP",
              "Port": 80,
              "DefaultActions": [
                {
                  "Type": "forward",
                  "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
                }
              ]
            },
            "output": {
              "Listeners": [
                {
                  "Protocol": "HTTP",
                  "DefaultActions": [
                    {
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
                      "Type": "forward"
                    }
                  ],
                  "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
                  "Port": 80,
                  "ListenerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateListener`, lines 1260-1302 of the model file, verbatim): To create an HTTPS listener

```json
          {
            "title": "To create an HTTPS listener",
            "documentation": "This example creates an HTTPS listener for the specified load balancer that forwards requests to the specified target group. Note that you must specify an SSL certificate for an HTTPS listener. You can create and manage certificates using AWS Certificate Manager (ACM). Alternatively, you can create a certificate using SSL/TLS tools, get the certificate signed by a certificate authority (CA), and upload the certificate to AWS Identity and Access Management (IAM).",
            "input": {
              "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
              "Protocol": "HTTPS",
              "Port": 443,
              "SslPolicy": "ELBSecurityPolicy-2015-05",
              "Certificates": [
                {
                  "CertificateArn": "arn:aws:iam::123456789012:server-certificate/my-server-cert"
                }
              ],
              "DefaultActions": [
                {
                  "Type": "forward",
                  "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
                }
              ]
            },
            "output": {
              "Listeners": [
                {
                  "Protocol": "HTTPS",
                  "DefaultActions": [
                    {
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
                      "Type": "forward"
                    }
                  ],
                  "SslPolicy": "ELBSecurityPolicy-2015-05",
                  "Certificates": [
                    {
                      "CertificateArn": "arn:aws:iam::123456789012:server-certificate/my-server-cert"
                    }
                  ],
                  "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
                  "Port": 443,
                  "ListenerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2"
                }
              ]
            }
          }
```

### `CreateLoadBalancer`

- Creates an Application Load Balancer, Network Load Balancer, or Gateway Load Balancer.<br>For more information, see the following:<br>- [Application Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/application-load-balancers.html)<br>- [Network Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/network-load-balancers.html)<br>- [Gateway Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/gateway-load-balancers.html)<br>This operation is idempotent, which means that it completes at most one time. If you attempt to create multiple load balancers with the same settings, each call succeeds.
- HTTP: `POST /` with `Action=CreateLoadBalancer`
- CLI: `aws elbv2 create-load-balancer`
- boto3: `create_load_balancer` (client `elbv2`)
- IAM actions: `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateLoadBalancer`

Request (`CreateLoadBalancerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the load balancer.<br>This name must be unique per region per account, can have a maximum of 32 characters, must contain only alphanumeric characters or hyphens, must not begin or end with a hyphen, and must not begin with "internal-". |
| `Subnets` | list<string> | no |  | The IDs of the subnets. You can specify only one subnet per Availability Zone. You must specify either subnets or subnet mappings, but not both. To specify an Elastic IP address, specify subnet mappings instead of subnets.<br>[Application Load Balancers] You must specify subnets from at least two Availability Zones.<br>[Application Load Balancers on Outposts] You must specify one Outpost subnet.<br>[Application Load Balancers on Local Zones] You can specify subnets from one or more Local Zones.<br>[Network Load Balancers and Gateway Load Balancers] You can specify subnets from one or more Availability Zones. |
| `SubnetMappings` | list<[SubnetMapping](shapes-1.md#subnetmapping)> | no |  | The IDs of the subnets. You can specify only one subnet per Availability Zone. You must specify either subnets or subnet mappings, but not both.<br>[Application Load Balancers] You must specify subnets from at least two Availability Zones. You can't specify Elastic IP addresses for your subnets.<br>[Application Load Balancers on Outposts] You must specify one Outpost subnet.<br>[Application Load Balancers on Local Zones] You can specify subnets from one or more Local Zones.<br>[Network Load Balancers] You can specify subnets from one or more Availability Zones. You can specify one Elastic IP address per subnet if you need static IP addresses for your internet-facing load balancer. For internal load balancers, you can specify one private IP address per subnet from the IPv4 range of the subnet. For internet-facing load balancer, you can specify one IPv6 address per subnet.<br>[Gateway Load Balancers] You can specify subnets from one or more Availability Zones. You can't specify Elastic IP addresses for your subnets. |
| `SecurityGroups` | list<string> | no |  | [Application Load Balancers and Network Load Balancers] The IDs of the security groups for the load balancer. |
| `Scheme` | [LoadBalancerSchemeEnum](shapes-1.md#loadbalancerschemeenum) | no |  | The nodes of an Internet-facing load balancer have public IP addresses. The DNS name of an Internet-facing load balancer is publicly resolvable to the public IP addresses of the nodes. Therefore, Internet-facing load balancers can route requests from clients over the internet.<br>The nodes of an internal load balancer have only private IP addresses. The DNS name of an internal load balancer is publicly resolvable to the private IP addresses of the nodes. Therefore, internal load balancers can route requests only from clients with access to the VPC for the load balancer.<br>The default is an Internet-facing load balancer.<br>You can't specify a scheme for a Gateway Load Balancer. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags to assign to the load balancer. |
| `Type` | [LoadBalancerTypeEnum](shapes-1.md#loadbalancertypeenum) | no |  | The type of load balancer. The default is `application`. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type. Internal load balancers must use `ipv4`.<br>[Application Load Balancers] The possible values are `ipv4` (IPv4 addresses), `dualstack` (IPv4 and IPv6 addresses), and `dualstack-without-public-ipv4` (public IPv6 addresses and private IPv4 and IPv6 addresses).<br>[Network Load Balancers and Gateway Load Balancers] The possible values are `ipv4` (IPv4 addresses) and `dualstack` (IPv4 and IPv6 addresses). |
| `CustomerOwnedIpv4Pool` | string | no | length 0..256; pattern `^(ipv4pool-coip-)[a-zA-Z0-9]+$` | [Application Load Balancers on Outposts] The ID of the customer-owned address pool (CoIP pool). |
| `EnablePrefixForIpv6SourceNat` | [EnablePrefixForIpv6SourceNatEnum](shapes-1.md#enableprefixforipv6sourcenatenum) | no |  | [Network Load Balancers with UDP listeners] Indicates whether to use an IPv6 prefix from each subnet for source NAT. The IP address type must be `dualstack`. The default value is `off`. |
| `IpamPools` | [IpamPools](shapes-1.md#ipampools) | no |  | [Application Load Balancers] The IPAM pools to use with the load balancer. |

Response (`CreateLoadBalancerOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoadBalancers` | list<[LoadBalancer](shapes-1.md#loadbalancer)> |  | Information about the load balancer. |

Errors: [`AllocationIdNotFoundException`](shapes-1.md#allocationidnotfoundexception), [`AvailabilityZoneNotSupportedException`](shapes-1.md#availabilityzonenotsupportedexception), [`DuplicateLoadBalancerNameException`](shapes-1.md#duplicateloadbalancernameexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`InvalidSchemeException`](shapes-1.md#invalidschemeexception), [`InvalidSecurityGroupException`](shapes-1.md#invalidsecuritygroupexception), [`InvalidSubnetException`](shapes-1.md#invalidsubnetexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`SubnetNotFoundException`](shapes-1.md#subnetnotfoundexception), [`TooManyLoadBalancersException`](shapes-1.md#toomanyloadbalancersexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

Example from the model (`smithy.api#examples` of `CreateLoadBalancer`, lines 1438-1478 of the model file, verbatim): To create an Internet-facing load balancer

```json
          {
            "title": "To create an Internet-facing load balancer",
            "documentation": "This example creates an Internet-facing load balancer and enables the Availability Zones for the specified subnets.",
            "input": {
              "Name": "my-load-balancer",
              "Subnets": [
                "subnet-b7d581c0",
                "subnet-8360a9e7"
              ]
            },
            "output": {
              "LoadBalancers": [
                {
                  "VpcId": "vpc-3ac0fb5f",
                  "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
                  "State": {
                    "Code": "provisioning"
                  },
                  "DNSName": "my-load-balancer-424835706.us-west-2.elb.amazonaws.com",
                  "SecurityGroups": [
                    "sg-5943793c"
                  ],
                  "LoadBalancerName": "my-load-balancer",
                  "CreatedTime": "2016-03-25T21:26:12.920Z",
                  "Scheme": "internet-facing",
                  "Type": "application",
                  "CanonicalHostedZoneId": "Z2P70J7EXAMPLE",
                  "AvailabilityZones": [
                    {
                      "SubnetId": "subnet-8360a9e7",
                      "ZoneName": "us-west-2a"
                    },
                    {
                      "SubnetId": "subnet-b7d581c0",
                      "ZoneName": "us-west-2b"
                    }
                  ]
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateLoadBalancer`, lines 1479-1521 of the model file, verbatim): To create an internal load balancer

```json
          {
            "title": "To create an internal load balancer",
            "documentation": "This example creates an internal load balancer and enables the Availability Zones for the specified subnets.",
            "input": {
              "Name": "my-internal-load-balancer",
              "Subnets": [
                "subnet-b7d581c0",
                "subnet-8360a9e7"
              ],
              "SecurityGroups": [],
              "Scheme": "internal"
            },
            "output": {
              "LoadBalancers": [
                {
                  "VpcId": "vpc-3ac0fb5f",
                  "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-internal-load-balancer/5b49b8d4303115c2",
                  "State": {
                    "Code": "provisioning"
                  },
                  "DNSName": "internal-my-internal-load-balancer-1529930873.us-west-2.elb.amazonaws.com",
                  "SecurityGroups": [
                    "sg-5943793c"
                  ],
                  "LoadBalancerName": "my-internal-load-balancer",
                  "CreatedTime": "2016-03-25T21:29:48.850Z",
                  "Scheme": "internal",
                  "Type": "application",
                  "CanonicalHostedZoneId": "Z2P70J7EXAMPLE",
                  "AvailabilityZones": [
                    {
                      "SubnetId": "subnet-8360a9e7",
                      "ZoneName": "us-west-2a"
                    },
                    {
                      "SubnetId": "subnet-b7d581c0",
                      "ZoneName": "us-west-2b"
                    }
                  ]
                }
              ]
            }
          }
```

### `CreateRule`

- Creates a rule for the specified listener. The listener must be associated with an Application Load Balancer or a dual-stack Network Load Balancer.<br>Each rule consists of a priority, one or more actions, and one or more conditions. Rules are evaluated in priority order, from the lowest value to the highest value. When the conditions for a rule are met, its actions are performed. If the conditions for no rules are met, the actions for the default rule are performed. For more information, see [Listener rules](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-listeners.html#listener-rules) in the Application Load Balancers Guide or [Listener rules](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-listeners.html#listener-rules) in the Network Load Balancers Guide.
- HTTP: `POST /` with `Action=CreateRule`
- CLI: `aws elbv2 create-rule`
- boto3: `create_rule` (client `elbv2`)
- IAM actions: `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateRule`

Request (`CreateRuleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes |  | The Amazon Resource Name (ARN) of the listener. |
| `Conditions` | list<[RuleCondition](shapes-1.md#rulecondition)> | yes |  | The conditions. |
| `Priority` | integer | yes | range 1..50000 | The rule priority. A listener can't have multiple rules with the same priority. |
| `Actions` | list<[Action](shapes-1.md#action)> | yes |  | The actions. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags to assign to the rule. |
| `Transforms` | list<[RuleTransform](shapes-2.md#ruletransform)> | no |  | The transforms to apply to requests that match this rule. You can add one host header rewrite transform and one URL rewrite transform. |

Response (`CreateRuleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rules` | list<[Rule](shapes-2.md#rule)> |  | Information about the rule. |

Errors: [`IncompatibleProtocolsException`](shapes-1.md#incompatibleprotocolsexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`InvalidLoadBalancerActionException`](shapes-1.md#invalidloadbalanceractionexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`PriorityInUseException`](shapes-1.md#priorityinuseexception), [`TargetGroupAssociationLimitException`](shapes-1.md#targetgroupassociationlimitexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception), [`TooManyActionsException`](shapes-1.md#toomanyactionsexception), [`TooManyRegistrationsForTargetIdException`](shapes-1.md#toomanyregistrationsfortargetidexception), [`TooManyRulesException`](shapes-1.md#toomanyrulesexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`TooManyTargetGroupsException`](shapes-1.md#toomanytargetgroupsexception), [`TooManyTargetsException`](shapes-1.md#toomanytargetsexception), [`TooManyUniqueTargetGroupsPerLoadBalancerException`](shapes-1.md#toomanyuniquetargetgroupsperloadbalancerexception), [`UnsupportedProtocolException`](shapes-2.md#unsupportedprotocolexception)

Example from the model (`smithy.api#examples` of `CreateRule`, lines 1673-1717 of the model file, verbatim): To create a rule

```json
          {
            "title": "To create a rule",
            "documentation": "This example creates a rule that forwards requests to the specified target group if the URL contains the specified pattern (for example, /img/*).",
            "input": {
              "ListenerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2",
              "Conditions": [
                {
                  "Field": "path-pattern",
                  "Values": [
                    "/img/*"
                  ]
                }
              ],
              "Priority": 10,
              "Actions": [
                {
                  "Type": "forward",
                  "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
                }
              ]
            },
            "output": {
              "Rules": [
                {
                  "Priority": "10",
                  "Conditions": [
                    {
                      "Field": "path-pattern",
                      "Values": [
                        "/img/*"
                      ]
                    }
                  ],
                  "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2/9683b2d02a6cabee",
                  "IsDefault": false,
                  "Actions": [
                    {
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
                      "Type": "forward"
                    }
                  ]
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateRule`, lines 1718-1762 of the model file, verbatim): To create a listener rule that routes IPv4 traffic on a Network Load Balancer

```json
          {
            "title": "To create a listener rule that routes IPv4 traffic on a Network Load Balancer",
            "documentation": "This example creates a rule on a dual-stack Network Load Balancer that routes IPv4 source traffic to an IPv4 target group.",
            "input": {
              "ListenerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/net/my-nlb/1234567890abcdef/1234567890abcdef",
              "Conditions": [
                {
                  "Field": "source-ip",
                  "SourceIpConfig": {
                    "IpAddressType": "ipv4"
                  }
                }
              ],
              "Priority": 10,
              "Actions": [
                {
                  "Type": "forward",
                  "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-ipv4-targets/1234567890abcdef"
                }
              ]
            },
            "output": {
              "Rules": [
                {
                  "Priority": "10",
                  "Conditions": [
                    {
                      "Field": "source-ip",
                      "SourceIpConfig": {
                        "IpAddressType": "ipv4"
                      }
                    }
                  ],
                  "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/net/my-nlb/1234567890abcdef/1234567890abcdef/1234567890abcdef",
                  "IsDefault": false,
                  "Actions": [
                    {
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-ipv4-targets/1234567890abcdef",
                      "Type": "forward"
                    }
                  ]
                }
              ]
            }
          }
```

### `CreateTargetGroup`

- Creates a target group.<br>For more information, see the following:<br>- [Target groups for your Application Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-target-groups.html)<br>- [Target groups for your Network Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-target-groups.html)<br>- [Target groups for your Gateway Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/target-groups.html)<br>This operation is idempotent, which means that it completes at most one time. If you attempt to create multiple target groups with the same settings, each call succeeds.
- HTTP: `POST /` with `Action=CreateTargetGroup`
- CLI: `aws elbv2 create-target-group`
- boto3: `create_target_group` (client `elbv2`)
- IAM actions: `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateTargetGroup`

Request (`CreateTargetGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the target group.<br>This name must be unique per region per account, can have a maximum of 32 characters, must contain only alphanumeric characters or hyphens, and must not begin or end with a hyphen. |
| `Protocol` | [ProtocolEnum](shapes-1.md#protocolenum) | no |  | The protocol to use for routing traffic to the targets. For Application Load Balancers, the supported protocols are HTTP and HTTPS. For Network Load Balancers, the supported protocols are TCP, TLS, UDP, TCP_UDP, QUIC, or TCP_QUIC. For Gateway Load Balancers, the supported protocol is GENEVE. A TCP_UDP listener must be associated with a TCP_UDP target group. A TCP_QUIC listener must be associated with a TCP_QUIC target group. If the target is a Lambda function, this parameter does not apply. |
| `ProtocolVersion` | string | no |  | [HTTP/HTTPS protocol] The protocol version. Specify `GRPC` to send requests to targets using gRPC. Specify `HTTP2` to send requests to targets using HTTP/2. The default is `HTTP1`, which sends requests to targets using HTTP/1.1. |
| `Port` | integer | no | range 1..65535 | The port on which the targets receive traffic. This port is used unless you specify a port override when registering the target. If the target is a Lambda function, this parameter does not apply. If the protocol is GENEVE, the supported port is 6081. |
| `VpcId` | string | no |  | The identifier of the virtual private cloud (VPC). If the target is a Lambda function, this parameter does not apply. Otherwise, this parameter is required. |
| `HealthCheckProtocol` | [ProtocolEnum](shapes-1.md#protocolenum) | no |  | The protocol the load balancer uses when performing health checks on targets. For Application Load Balancers, the default is HTTP. For Network Load Balancers and Gateway Load Balancers, the default is TCP. The TCP protocol is not supported for health checks if the protocol of the target group is HTTP or HTTPS. The GENEVE, TLS, UDP, TCP_UDP, QUIC, and TCP_QUIC protocols are not supported for health checks. |
| `HealthCheckPort` | string | no |  | The port the load balancer uses when performing health checks on targets. If the protocol is HTTP, HTTPS, TCP, TLS, UDP, TCP_UDP, QUIC, or TCP_QUIC the default is `traffic-port`, which is the port on which each target receives traffic from the load balancer. If the protocol is GENEVE, the default is port 80. |
| `HealthCheckEnabled` | boolean | no |  | Indicates whether health checks are enabled. If the target type is `lambda`, health checks are disabled by default but can be enabled. If the target type is `instance`, `ip`, or `alb`, health checks are always enabled and can't be disabled. |
| `HealthCheckPath` | string | no | length 1..1024 | [HTTP/HTTPS health checks] The destination for health checks on the targets.<br>[HTTP1 or HTTP2 protocol version] The ping path. The default is /.<br>[GRPC protocol version] The path of a custom health check method with the format /package.service/method. The default is /Amazon Web Services.ALB/healthcheck. |
| `HealthCheckIntervalSeconds` | integer | no | range 5..300 | The approximate amount of time, in seconds, between health checks of an individual target. The range is 5-300. If the target group protocol is TCP, TLS, UDP, TCP_UDP, QUIC, TCP_QUIC, HTTP or HTTPS, the default is 30 seconds. If the target group protocol is GENEVE, the default is 10 seconds. If the target type is `lambda`, the default is 35 seconds. |
| `HealthCheckTimeoutSeconds` | integer | no | range 2..120 | The amount of time, in seconds, during which no response from a target means a failed health check. The range is 2–120 seconds. For target groups with a protocol of HTTP, the default is 6 seconds. For target groups with a protocol of TCP, TLS or HTTPS, the default is 10 seconds. For target groups with a protocol of GENEVE, the default is 5 seconds. If the target type is `lambda`, the default is 30 seconds. |
| `HealthyThresholdCount` | integer | no | range 2..10 | The number of consecutive health check successes required before considering a target healthy. The range is 2-10. If the target group protocol is TCP, TCP_UDP, UDP, TLS, HTTP or HTTPS, the default is 5. For target groups with a protocol of GENEVE, the default is 5. If the target type is `lambda`, the default is 5. |
| `UnhealthyThresholdCount` | integer | no | range 2..10 | The number of consecutive health check failures required before considering a target unhealthy. The range is 2-10. If the target group protocol is TCP, TCP_UDP, UDP, TLS, QUIC, TCP_QUIC, HTTP or HTTPS, the default is 2. For target groups with a protocol of GENEVE, the default is 2. If the target type is `lambda`, the default is 5. |
| `Matcher` | [Matcher](shapes-1.md#matcher) | no |  | [HTTP/HTTPS health checks] The HTTP or gRPC codes to use when checking for a successful response from a target. For target groups with a protocol of TCP, TCP_UDP, UDP, QUIC, TCP_QUIC, or TLS the range is 200-599. For target groups with a protocol of HTTP or HTTPS, the range is 200-499. For target groups with a protocol of GENEVE, the range is 200-399. |
| `TargetType` | [TargetTypeEnum](shapes-1.md#targettypeenum) | no |  | The type of target that you must specify when registering targets with this target group. You can't specify targets for a target group using more than one target type.<br>- `instance` - Register targets by instance ID. This is the default value.<br>- `ip` - Register targets by IP address. You can specify IP addresses from the subnets of the virtual private cloud (VPC) for the target group, the RFC 1918 range (10.0.0.0/8, 172.16.0.0/12, and 192.168.0.0/16), and the RFC 6598 range (100.64.0.0/10). You can't specify publicly routable IP addresses.<br>- `lambda` - Register a single Lambda function as a target.<br>- `alb` - Register a single Application Load Balancer as a target. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags to assign to the target group. |
| `IpAddressType` | [TargetGroupIpAddressTypeEnum](shapes-1.md#targetgroupipaddresstypeenum) | no |  | The IP address type. The default value is `ipv4`. |
| `TargetControlPort` | integer | no | range 1..65535 | The port on which the target control agent and application load balancer exchange management traffic for the target optimizer feature. |
| `QuicCidEncryptionEnabled` | boolean | no |  | Specifies whether to enable QUIC connection ID encryption for the target group. You can enable it only if the protocol is `QUIC` or `TCP_QUIC` and the IP address type is `ipv4`. The default is `false`.<br>If you enable it, Elastic Load Balancing creates a secret in your Amazon Web Services account that it manages for you in Amazon Web Services Secrets Manager (Secrets Manager), and rotates the encryption keys automatically. Your targets read their keys from the secret and use them to encrypt the server ID and the nonce in the connection IDs that they generate. You can't enable or disable QUIC connection ID encryption after you create the target group. For more information, see [Encrypt QUIC connection IDs for your Network Load Balancer target groups](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/quic-cid-encryption.html). |

Response (`CreateTargetGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetGroups` | list<[TargetGroup](shapes-1.md#targetgroup)> |  | Information about the target group. |

Errors: [`DuplicateTargetGroupNameException`](shapes-1.md#duplicatetargetgroupnameexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`TooManyTargetGroupsException`](shapes-1.md#toomanytargetgroupsexception)

Example from the model (`smithy.api#examples` of `CreateTargetGroup`, lines 1857-1887 of the model file, verbatim): To create a target group

```json
          {
            "title": "To create a target group",
            "documentation": "This example creates a target group that you can use to route traffic to targets using HTTP on port 80. This target group uses the default health check configuration.",
            "input": {
              "Name": "my-targets",
              "Protocol": "HTTP",
              "Port": 80,
              "VpcId": "vpc-3ac0fb5f"
            },
            "output": {
              "TargetGroups": [
                {
                  "HealthCheckPath": "/",
                  "HealthCheckIntervalSeconds": 30,
                  "VpcId": "vpc-3ac0fb5f",
                  "Protocol": "HTTP",
                  "HealthCheckTimeoutSeconds": 5,
                  "HealthCheckProtocol": "HTTP",
                  "UnhealthyThresholdCount": 2,
                  "HealthyThresholdCount": 5,
                  "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
                  "Matcher": {
                    "HttpCode": "200"
                  },
                  "HealthCheckPort": "traffic-port",
                  "Port": 80,
                  "TargetGroupName": "my-targets"
                }
              ]
            }
          }
```

### `CreateTrustStore`

- Creates a trust store.<br>For more information, see [Mutual TLS for Application Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/mutual-authentication.html) or [Mutual TLS for Network Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/mutual-authentication.html).
- HTTP: `POST /` with `Action=CreateTrustStore`
- CLI: `aws elbv2 create-trust-store`
- boto3: `create_trust_store` (client `elbv2`)
- IAM actions: `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateTrustStore`

Request (`CreateTrustStoreInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..32; pattern `^([a-zA-Z0-9]+-)*[a-zA-Z0-9]+$` | The name of the trust store.<br>This name must be unique per region and can't be changed after creation. |
| `CaCertificatesBundleS3Bucket` | string | yes |  | The Amazon S3 bucket for the ca certificates bundle. |
| `CaCertificatesBundleS3Key` | string | yes |  | The Amazon S3 path for the ca certificates bundle. |
| `CaCertificatesBundleS3ObjectVersion` | string | no |  | The Amazon S3 object version for the ca certificates bundle. If undefined the current version is used. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags to assign to the trust store. |

Response (`CreateTrustStoreOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustStores` | list<[TrustStore](shapes-2.md#truststore)> |  | Information about the trust store created. |

Errors: [`CaCertificatesBundleNotFoundException`](shapes-1.md#cacertificatesbundlenotfoundexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`DuplicateTrustStoreNameException`](shapes-1.md#duplicatetruststorenameexception), [`InvalidCaCertificatesBundleException`](shapes-1.md#invalidcacertificatesbundleexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`TooManyTrustStoresException`](shapes-1.md#toomanytruststoresexception)

### `DeleteListener`

- Deletes the specified listener.<br>Alternatively, your listener is deleted when you delete the load balancer to which it is attached.
- HTTP: `POST /` with `Action=DeleteListener`
- CLI: `aws elbv2 delete-listener`
- boto3: `delete_listener` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DeleteListener`

Request (`DeleteListenerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes |  | The Amazon Resource Name (ARN) of the listener. |

Response (`DeleteListenerOutput`):

(no members)

Errors: [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

Example from the model (`smithy.api#examples` of `DeleteListener`, lines 2177-2183 of the model file, verbatim): To delete a listener

```json
          {
            "title": "To delete a listener",
            "documentation": "This example deletes the specified listener.",
            "input": {
              "ListenerArn": "arn:aws:elasticloadbalancing:ua-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2"
            }
          }
```

### `DeleteLoadBalancer`

- Deletes the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. Deleting a load balancer also deletes its listeners.<br>You can't delete a load balancer if deletion protection is enabled. If the load balancer does not exist or has already been deleted, the call succeeds.<br>Deleting a load balancer does not affect its registered targets. For example, your EC2 instances continue to run and are still registered to their target groups. If you no longer need these EC2 instances, you can stop or terminate them.
- HTTP: `POST /` with `Action=DeleteLoadBalancer`
- CLI: `aws elbv2 delete-load-balancer`
- boto3: `delete_load_balancer` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DeleteLoadBalancer`

Request (`DeleteLoadBalancerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | yes |  | The Amazon Resource Name (ARN) of the load balancer. |

Response (`DeleteLoadBalancerOutput`):

(no members)

Errors: [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

Example from the model (`smithy.api#examples` of `DeleteLoadBalancer`, lines 2232-2238 of the model file, verbatim): To delete a load balancer

```json
          {
            "title": "To delete a load balancer",
            "documentation": "This example deletes the specified load balancer.",
            "input": {
              "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188"
            }
          }
```

### `DeleteRule`

- Deletes the specified rule.<br>You can't delete the default rule.
- HTTP: `POST /` with `Action=DeleteRule`
- CLI: `aws elbv2 delete-rule`
- boto3: `delete_rule` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DeleteRule`

Request (`DeleteRuleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | yes |  | The Amazon Resource Name (ARN) of the rule. |

Response (`DeleteRuleOutput`):

(no members)

Errors: [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`RuleNotFoundException`](shapes-1.md#rulenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteRule`, lines 2284-2290 of the model file, verbatim): To delete a rule

```json
          {
            "title": "To delete a rule",
            "documentation": "This example deletes the specified rule.",
            "input": {
              "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2/1291d13826f405c3"
            }
          }
```

### `DeleteSharedTrustStoreAssociation`

- Deletes a shared trust store association.
- HTTP: `POST /` with `Action=DeleteSharedTrustStoreAssociation`
- CLI: `aws elbv2 delete-shared-trust-store-association`
- boto3: `delete_shared_trust_store_association` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DeleteSharedTrustStoreAssociation`

Request (`DeleteSharedTrustStoreAssociationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | yes |  | The Amazon Resource Name (ARN) of the trust store. |
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource. |

Response (`DeleteSharedTrustStoreAssociationOutput`):

(no members)

Errors: [`DeleteAssociationSameAccountException`](shapes-1.md#deleteassociationsameaccountexception), [`TrustStoreAssociationNotFoundException`](shapes-1.md#truststoreassociationnotfoundexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteSharedTrustStoreAssociation`, lines 2339-2346 of the model file, verbatim): Delete a shared trust store association

```json
          {
            "title": "Delete a shared trust store association",
            "documentation": "This example deletes the association between the specified trust store and the specified load balancer.",
            "input": {
              "TrustStoreArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:truststore/my-trust-store/73e2d6bc24d8a063",
              "ResourceArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:loadbalancer/app/my-load-balancer/80233fa81d678c2c"
            }
          }
```

### `DeleteTargetGroup`

- Deletes the specified target group.<br>You can delete a target group if it is not referenced by any actions. Deleting a target group also deletes any associated health checks. Deleting a target group does not affect its registered targets. For example, any EC2 instances continue to run until you stop or terminate them.
- HTTP: `POST /` with `Action=DeleteTargetGroup`
- CLI: `aws elbv2 delete-target-group`
- boto3: `delete_target_group` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DeleteTargetGroup`

Request (`DeleteTargetGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroupArn` | string | yes |  | The Amazon Resource Name (ARN) of the target group. |

Response (`DeleteTargetGroupOutput`):

(no members)

Errors: [`ResourceInUseException`](shapes-1.md#resourceinuseexception)

Example from the model (`smithy.api#examples` of `DeleteTargetGroup`, lines 2397-2403 of the model file, verbatim): To delete a target group

```json
          {
            "title": "To delete a target group",
            "documentation": "This example deletes the specified target group.",
            "input": {
              "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
            }
          }
```

### `DeleteTrustStore`

- Deletes a trust store.
- HTTP: `POST /` with `Action=DeleteTrustStore`
- CLI: `aws elbv2 delete-trust-store`
- boto3: `delete_trust_store` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DeleteTrustStore`

Request (`DeleteTrustStoreInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | yes |  | The Amazon Resource Name (ARN) of the trust store. |

Response (`DeleteTrustStoreOutput`):

(no members)

Errors: [`TrustStoreInUseException`](shapes-1.md#truststoreinuseexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

### `DeregisterTargets`

- Deregisters the specified targets from the specified target group. After the targets are deregistered, they no longer receive traffic from the load balancer.<br>The load balancer stops sending requests to targets that are deregistering, but uses connection draining to ensure that in-flight traffic completes on the existing connections. This deregistration delay is configured by default but can be updated for each target group.<br>For more information, see the following:<br>- [Deregistration delay](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html#deregistration-delay) in the Application Load Balancers User Guide<br>- [Deregistration delay](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/edit-target-group-attributes.html#deregistration-delay) in the Network Load Balancers User Guide<br>- [Deregistration delay](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/edit-target-group-attributes.html#deregistration-delay) in the Gateway Load Balancers User Guide<br>Note: If the specified target does not exist, the action returns successfully.
- HTTP: `POST /` with `Action=DeregisterTargets`
- CLI: `aws elbv2 deregister-targets`
- boto3: `deregister_targets` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DeregisterTargets`

Request (`DeregisterTargetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroupArn` | string | yes |  | The Amazon Resource Name (ARN) of the target group. |
| `Targets` | list<[TargetDescription](shapes-1.md#targetdescription)> | yes |  | The targets. If you specified a port override when you registered a target, you must specify both the target ID and the port when you deregister it. |

Response (`DeregisterTargetsOutput`):

(no members)

Errors: [`InvalidTargetException`](shapes-1.md#invalidtargetexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception)

Example from the model (`smithy.api#examples` of `DeregisterTargets`, lines 2492-2503 of the model file, verbatim): To deregister a target from a target group

```json
          {
            "title": "To deregister a target from a target group",
            "documentation": "This example deregisters the specified instance from the specified target group.",
            "input": {
              "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
              "Targets": [
                {
                  "Id": "i-0f76fade"
                }
              ]
            }
          }
```

### `DescribeAccountLimits`

- Describes the current Elastic Load Balancing resource limits for your Amazon Web Services account.<br>For more information, see the following:<br>- [Quotas for your Application Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-limits.html)<br>- [Quotas for your Network Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-limits.html)<br>- [Quotas for your Gateway Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/quotas-limits.html)
- HTTP: `POST /` with `Action=DescribeAccountLimits`
- CLI: `aws elbv2 describe-account-limits`
- boto3: `describe_account_limits` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeAccountLimits`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Limits`

Request (`DescribeAccountLimitsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |

Response (`DescribeAccountLimitsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Limits` | list<[Limit](shapes-1.md#limit)> |  | Information about the limits. |
| `NextMarker` | string |  | If there are additional results, this is the marker for the next set of results. Otherwise, this is null. |

### `DescribeCapacityReservation`

- Describes the capacity reservation status for the specified load balancer.
- HTTP: `POST /` with `Action=DescribeCapacityReservation`
- CLI: `aws elbv2 describe-capacity-reservation`
- boto3: `describe_capacity_reservation` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeCapacityReservation`

Request (`DescribeCapacityReservationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | yes |  | The Amazon Resource Name (ARN) of the load balancer. |

Response (`DescribeCapacityReservationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LastModifiedTime` | timestamp |  | The last time the capacity reservation was modified. |
| `DecreaseRequestsRemaining` | integer |  | The amount of daily capacity decreases remaining. |
| `MinimumLoadBalancerCapacity` | [MinimumLoadBalancerCapacity](shapes-1.md#minimumloadbalancercapacity) |  | The requested minimum capacity reservation for the load balancer |
| `CapacityReservationState` | list<[ZonalCapacityReservationState](shapes-2.md#zonalcapacityreservationstate)> |  | The state of the capacity reservation. |

Errors: [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception)

### `DescribeListenerAttributes`

- Describes the attributes for the specified listener.
- HTTP: `POST /` with `Action=DescribeListenerAttributes`
- CLI: `aws elbv2 describe-listener-attributes`
- boto3: `describe_listener_attributes` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeListenerAttributes`

Request (`DescribeListenerAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes |  | The Amazon Resource Name (ARN) of the listener. |

Response (`DescribeListenerAttributesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | list<[ListenerAttribute](shapes-1.md#listenerattribute)> |  | Information about the listener attributes. |

Errors: [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeListenerAttributes`, lines 2676-2683 of the model file, verbatim): Describe listener attributes

```json
          {
            "title": "Describe listener attributes",
            "documentation": "This example describes the attributes of the specified listener.",
            "input": {
              "ListenerArn": "aws:elasticloadbalancing:us-east-1:123456789012:listener/net/my-listener/73e2d6bc24d8a067/d5dc06411fa5bcea"
            },
            "output": {}
          }
```

### `DescribeListenerCertificates`

- Describes the default certificate and the certificate list for the specified HTTPS or TLS listener.<br>If the default certificate is also in the certificate list, it appears twice in the results (once with `IsDefault` set to true and once with `IsDefault` set to false).<br>For more information, see [SSL certificates](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/https-listener-certificates.html) in the Application Load Balancers Guide or [Server certificates](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/tls-listener-certificates.html) in the Network Load Balancers Guide.
- HTTP: `POST /` with `Action=DescribeListenerCertificates`
- CLI: `aws elbv2 describe-listener-certificates`
- boto3: `describe_listener_certificates` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeListenerCertificates`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Certificates`

Request (`DescribeListenerCertificatesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | yes |  | The Amazon Resource Names (ARN) of the listener. |
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |

Response (`DescribeListenerCertificatesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificates` | list<[Certificate](shapes-1.md#certificate)> |  | Information about the certificates. |
| `NextMarker` | string |  | If there are additional results, this is the marker for the next set of results. Otherwise, this is null. |

Errors: [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception)

### `DescribeListeners`

- Describes the specified listeners or the listeners for the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. You must specify either a load balancer or one or more listeners.
- HTTP: `POST /` with `Action=DescribeListeners`
- CLI: `aws elbv2 describe-listeners`
- boto3: `describe_listeners` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeListeners`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Listeners`

Request (`DescribeListenersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | no |  | The Amazon Resource Name (ARN) of the load balancer. |
| `ListenerArns` | list<string> | no |  | The Amazon Resource Names (ARN) of the listeners. |
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |

Response (`DescribeListenersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Listeners` | list<[Listener](shapes-1.md#listener)> |  | Information about the listeners. |
| `NextMarker` | string |  | If there are additional results, this is the marker for the next set of results. Otherwise, this is null. |

Errors: [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception), [`UnsupportedProtocolException`](shapes-2.md#unsupportedprotocolexception)

Example from the model (`smithy.api#examples` of `DescribeListeners`, lines 2809-2833 of the model file, verbatim): To describe a listener

```json
          {
            "title": "To describe a listener",
            "documentation": "This example describes the specified listener.",
            "input": {
              "ListenerArns": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2"
              ]
            },
            "output": {
              "Listeners": [
                {
                  "Protocol": "HTTP",
                  "DefaultActions": [
                    {
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
                      "Type": "forward"
                    }
                  ],
                  "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
                  "Port": 80,
                  "ListenerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2"
                }
              ]
            }
          }
```

### `DescribeLoadBalancerAttributes`

- Describes the attributes for the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer.<br>For more information, see the following:<br>- [Load balancer attributes](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/application-load-balancers.html#load-balancer-attributes) in the Application Load Balancers Guide<br>- [Load balancer attributes](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/network-load-balancers.html#load-balancer-attributes) in the Network Load Balancers Guide<br>- [Load balancer attributes](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/gateway-load-balancers.html#load-balancer-attributes) in the Gateway Load Balancers Guide
- HTTP: `POST /` with `Action=DescribeLoadBalancerAttributes`
- CLI: `aws elbv2 describe-load-balancer-attributes`
- boto3: `describe_load_balancer_attributes` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeLoadBalancerAttributes`

Request (`DescribeLoadBalancerAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | yes |  | The Amazon Resource Name (ARN) of the load balancer. |

Response (`DescribeLoadBalancerAttributesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | list<[LoadBalancerAttribute](shapes-1.md#loadbalancerattribute)> | length 0..20 | Information about the load balancer attributes. |

Errors: [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeLoadBalancerAttributes`, lines 2910-2940 of the model file, verbatim): To describe load balancer attributes

```json
          {
            "title": "To describe load balancer attributes",
            "documentation": "This example describes the attributes of the specified load balancer.",
            "input": {
              "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188"
            },
            "output": {
              "Attributes": [
                {
                  "Value": "false",
                  "Key": "access_logs.s3.enabled"
                },
                {
                  "Value": "60",
                  "Key": "idle_timeout.timeout_seconds"
                },
                {
                  "Value": "",
                  "Key": "access_logs.s3.prefix"
                },
                {
                  "Value": "false",
                  "Key": "deletion_protection.enabled"
                },
                {
                  "Value": "",
                  "Key": "access_logs.s3.bucket"
                }
              ]
            }
          }
```

### `DescribeLoadBalancers`

- Describes the specified load balancers or all of your load balancers.
- HTTP: `POST /` with `Action=DescribeLoadBalancers`
- CLI: `aws elbv2 describe-load-balancers`
- boto3: `describe_load_balancers` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeLoadBalancers`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `LoadBalancers`

Request (`DescribeLoadBalancersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARN) of the load balancers. You can specify up to 20 load balancers in a single call. |
| `Names` | list<string> | no |  | The names of the load balancers. |
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |

Response (`DescribeLoadBalancersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoadBalancers` | list<[LoadBalancer](shapes-1.md#loadbalancer)> |  | Information about the load balancers. |
| `NextMarker` | string |  | If there are additional results, this is the marker for the next set of results. Otherwise, this is null. |

Errors: [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeLoadBalancers`, lines 2990-3028 of the model file, verbatim): To describe a load balancer

```json
          {
            "title": "To describe a load balancer",
            "documentation": "This example describes the specified load balancer.",
            "input": {
              "LoadBalancerArns": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188"
              ]
            },
            "output": {
              "LoadBalancers": [
                {
                  "VpcId": "vpc-3ac0fb5f",
                  "LoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
                  "State": {
                    "Code": "active"
                  },
                  "DNSName": "my-load-balancer-424835706.us-west-2.elb.amazonaws.com",
                  "SecurityGroups": [
                    "sg-5943793c"
                  ],
                  "LoadBalancerName": "my-load-balancer",
                  "CreatedTime": "2016-03-25T21:26:12.920Z",
                  "Scheme": "internet-facing",
                  "Type": "application",
                  "CanonicalHostedZoneId": "Z2P70J7EXAMPLE",
                  "AvailabilityZones": [
                    {
                      "SubnetId": "subnet-8360a9e7",
                      "ZoneName": "us-west-2a"
                    },
                    {
                      "SubnetId": "subnet-b7d581c0",
                      "ZoneName": "us-west-2b"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeRules`

- Describes the specified rules or the rules for the specified listener. You must specify either a listener or rules.
- HTTP: `POST /` with `Action=DescribeRules`
- CLI: `aws elbv2 describe-rules`
- boto3: `describe_rules` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeRules`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Rules`

Request (`DescribeRulesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | no |  | The Amazon Resource Name (ARN) of the listener. |
| `RuleArns` | list<string> | no |  | The Amazon Resource Names (ARN) of the rules. |
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |

Response (`DescribeRulesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rules` | list<[Rule](shapes-2.md#rule)> |  | Information about the rules. |
| `NextMarker` | string |  | If there are additional results, this is the marker for the next set of results. Otherwise, this is null. |

Errors: [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`RuleNotFoundException`](shapes-1.md#rulenotfoundexception), [`UnsupportedProtocolException`](shapes-2.md#unsupportedprotocolexception)

Example from the model (`smithy.api#examples` of `DescribeRules`, lines 3213-3244 of the model file, verbatim): To describe a rule

```json
          {
            "title": "To describe a rule",
            "documentation": "This example describes the specified rule.",
            "input": {
              "RuleArns": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2/9683b2d02a6cabee"
              ]
            },
            "output": {
              "Rules": [
                {
                  "Priority": "10",
                  "Conditions": [
                    {
                      "Field": "path-pattern",
                      "Values": [
                        "/img/*"
                      ]
                    }
                  ],
                  "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/app/my-load-balancer/50dc6c495c0c9188/f2f7dc8efc522ab2/9683b2d02a6cabee",
                  "IsDefault": false,
                  "Actions": [
                    {
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
                      "Type": "forward"
                    }
                  ]
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeRules`, lines 3245-3305 of the model file, verbatim): To describe rules for a Network Load Balancer listener

```json
          {
            "title": "To describe rules for a Network Load Balancer listener",
            "documentation": "This example describes the rules for the specified Network Load Balancer listener, including rules that route based on source IP address type.",
            "input": {
              "ListenerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener/net/my-nlb/1234567890abcdef/1234567890abcdef"
            },
            "output": {
              "Rules": [
                {
                  "Priority": "10",
                  "Conditions": [
                    {
                      "Field": "source-ip",
                      "SourceIpConfig": {
                        "IpAddressType": "ipv4"
                      }
                    }
                  ],
                  "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/net/my-nlb/1234567890abcdef/1234567890abcdef/aabbccdd11223344",
                  "IsDefault": false,
                  "Actions": [
                    {
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-ipv4-targets/1234567890abcdef",
                      "Type": "forward"
                    }
                  ]
                },
                {
                  "Priority": "20",
                  "Conditions": [
                    {
                      "Field": "source-ip",
                      "SourceIpConfig": {
                        "IpAddressType": "ipv6"
                      }
                    }
                  ],
                  "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/net/my-nlb/1234567890abcdef/1234567890abcdef/eeff00112233aabb",
                  "IsDefault": false,
                  "Actions": [
                    {
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-ipv6-targets/abcdef1234567890",
                      "Type": "forward"
                    }
                  ]
                },
                {
                  "Priority": "default",
                  "Conditions": [],
                  "RuleArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:listener-rule/net/my-nlb/1234567890abcdef/1234567890abcdef/default",
                  "IsDefault": true,
                  "Actions": [
                    {
                      "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-ipv4-targets/1234567890abcdef",
                      "Type": "forward"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeSSLPolicies`

- Describes the specified policies or all policies used for SSL negotiation.<br>For more information, see [Security policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html) in the Application Load Balancers Guide and [Security policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/describe-ssl-policies.html) in the Network Load Balancers Guide.
- HTTP: `POST /` with `Action=DescribeSSLPolicies`
- CLI: `aws elbv2 describe-ssl-policies`
- boto3: `describe_ssl_policies` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeSSLPolicies`

Request (`DescribeSSLPoliciesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | no |  | The names of the policies. |
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |
| `LoadBalancerType` | [LoadBalancerTypeEnum](shapes-1.md#loadbalancertypeenum) | no |  | The type of load balancer. The default lists the SSL policies for all load balancers. |

Response (`DescribeSSLPoliciesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SslPolicies` | list<[SslPolicy](shapes-1.md#sslpolicy)> |  | Information about the security policies. |
| `NextMarker` | string |  | If there are additional results, this is the marker for the next set of results. Otherwise, this is null. |

Errors: [`SSLPolicyNotFoundException`](shapes-1.md#sslpolicynotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeSSLPolicies`, lines 3382-3480 of the model file, verbatim): To describe a policy used for SSL negotiation

```json
          {
            "title": "To describe a policy used for SSL negotiation",
            "documentation": "This example describes the specified policy used for SSL negotiation.",
            "input": {
              "Names": [
                "ELBSecurityPolicy-2015-05"
              ]
            },
            "output": {
              "SslPolicies": [
                {
                  "SslProtocols": [
                    "TLSv1",
                    "TLSv1.1",
                    "TLSv1.2"
                  ],
                  "Ciphers": [
                    {
                      "Priority": 1,
                      "Name": "ECDHE-ECDSA-AES128-GCM-SHA256"
                    },
                    {
                      "Priority": 2,
                      "Name": "ECDHE-RSA-AES128-GCM-SHA256"
                    },
                    {
                      "Priority": 3,
                      "Name": "ECDHE-ECDSA-AES128-SHA256"
                    },
                    {
                      "Priority": 4,
                      "Name": "ECDHE-RSA-AES128-SHA256"
                    },
                    {
                      "Priority": 5,
                      "Name": "ECDHE-ECDSA-AES128-SHA"
                    },
                    {
                      "Priority": 6,
                      "Name": "ECDHE-RSA-AES128-SHA"
                    },
                    {
                      "Priority": 7,
                      "Name": "DHE-RSA-AES128-SHA"
                    },
                    {
                      "Priority": 8,
                      "Name": "ECDHE-ECDSA-AES256-GCM-SHA384"
                    },
                    {
                      "Priority": 9,
                      "Name": "ECDHE-RSA-AES256-GCM-SHA384"
                    },
                    {
                      "Priority": 10,
                      "Name": "ECDHE-ECDSA-AES256-SHA384"
                    },
                    {
                      "Priority": 11,
                      "Name": "ECDHE-RSA-AES256-SHA384"
                    },
                    {
                      "Priority": 12,
                      "Name": "ECDHE-RSA-AES256-SHA"
                    },
                    {
                      "Priority": 13,
                      "Name": "ECDHE-ECDSA-AES256-SHA"
                    },
                    {
                      "Priority": 14,
                      "Name": "AES128-GCM-SHA256"
                    },
                    {
                      "Priority": 15,
                      "Name": "AES128-SHA256"
                    },
                    {
                      "Priority": 16,
                      "Name": "AES128-SHA"
                    },
                    {
                      "Priority": 17,
                      "Name": "AES256-GCM-SHA384"
                    },
                    {
                      "Priority": 18,
                      "Name": "AES256-SHA256"
                    },
                    {
                      "Priority": 19,
                      "Name": "AES256-SHA"
                    }
                  ],
                  "Name": "ELBSecurityPolicy-2015-05"
                }
              ]
            }
          }
```

### `DescribeTags`

- Describes the tags for the specified Elastic Load Balancing resources. You can describe the tags for one or more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups, listeners, or rules.
- HTTP: `POST /` with `Action=DescribeTags`
- CLI: `aws elbv2 describe-tags`
- boto3: `describe_tags` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeTags`

Request (`DescribeTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArns` | list<string> | yes |  | The Amazon Resource Names (ARN) of the resources. You can specify up to 20 resources in a single call. |

Response (`DescribeTagsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagDescriptions` | list<[TagDescription](shapes-1.md#tagdescription)> |  | Information about the tags. |

Errors: [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`LoadBalancerNotFoundException`](shapes-1.md#loadbalancernotfoundexception), [`RuleNotFoundException`](shapes-1.md#rulenotfoundexception), [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception), [`TrustStoreNotFoundException`](shapes-1.md#truststorenotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeTags`, lines 3564-3589 of the model file, verbatim): To describe the tags assigned to a load balancer

```json
          {
            "title": "To describe the tags assigned to a load balancer",
            "documentation": "This example describes the tags assigned to the specified load balancer.",
            "input": {
              "ResourceArns": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188"
              ]
            },
            "output": {
              "TagDescriptions": [
                {
                  "ResourceArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188",
                  "Tags": [
                    {
                      "Key": "project",
                      "Value": "lima"
                    },
                    {
                      "Key": "department",
                      "Value": "digital-media"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeTargetGroupAttributes`

- Describes the attributes for the specified target group.<br>For more information, see the following:<br>- [Target group attributes](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-target-groups.html#target-group-attributes) in the Application Load Balancers Guide<br>- [Target group attributes](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-target-groups.html#target-group-attributes) in the Network Load Balancers Guide<br>- [Target group attributes](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/target-groups.html#target-group-attributes) in the Gateway Load Balancers Guide
- HTTP: `POST /` with `Action=DescribeTargetGroupAttributes`
- CLI: `aws elbv2 describe-target-group-attributes`
- boto3: `describe_target_group_attributes` (client `elbv2`)
- IAM actions: `elasticloadbalancing:DescribeTargetGroupAttributes`

Request (`DescribeTargetGroupAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroupArn` | string | yes |  | The Amazon Resource Name (ARN) of the target group. |

Response (`DescribeTargetGroupAttributesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | list<[TargetGroupAttribute](shapes-1.md#targetgroupattribute)> |  | Information about the target group attributes |

Errors: [`TargetGroupNotFoundException`](shapes-1.md#targetgroupnotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeTargetGroupAttributes`, lines 3639-3665 of the model file, verbatim): To describe target group attributes

```json
          {
            "title": "To describe target group attributes",
            "documentation": "This example describes the attributes of the specified target group.",
            "input": {
              "TargetGroupArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
            },
            "output": {
              "Attributes": [
                {
                  "Value": "false",
                  "Key": "stickiness.enabled"
                },
                {
                  "Value": "300",
                  "Key": "deregistration_delay.timeout_seconds"
                },
                {
                  "Value": "lb_cookie",
                  "Key": "stickiness.type"
                },
                {
                  "Value": "86400",
                  "Key": "stickiness.lb_cookie.duration_seconds"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/elbv2/2015-12-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elbv2/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
