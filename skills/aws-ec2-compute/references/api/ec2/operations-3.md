---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 3/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateInternetGateway`

- Creates an internet gateway for use with a VPC. After creating the internet gateway, you attach it to a VPC using AttachInternetGateway.<br>For more information, see [Internet gateways](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateInternetGateway`
- CLI: `aws ec2 create-internet-gateway`
- boto3: `create_internet_gateway` (client `ec2`)
- IAM actions: `ec2:CreateInternetGateway`, `ec2:CreateTags`

Request (`CreateInternetGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the internet gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateInternetGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InternetGateway` | [InternetGateway](shapes-11.md#internetgateway) |  | Information about the internet gateway. |

Example from the model (`smithy.api#examples` of `CreateInternetGateway`, lines 22866-22876 of the model file, verbatim): To create an Internet gateway

```json
          {
            "title": "To create an Internet gateway",
            "documentation": "This example creates an Internet gateway.",
            "output": {
              "InternetGateway": {
                "Tags": [],
                "InternetGatewayId": "igw-c0a643a9",
                "Attachments": []
              }
            }
          }
```

### `CreateInterruptibleCapacityReservationAllocation`

- Creates an interruptible Capacity Reservation by specifying the number of unused instances you want to allocate from your source reservation. This helps you make unused capacity available for other workloads within your account while maintaining control to reclaim it.
- HTTP: `POST /` with `Action=CreateInterruptibleCapacityReservationAllocation`
- CLI: `aws ec2 create-interruptible-capacity-reservation-allocation`
- boto3: `create_interruptible_capacity_reservation_allocation` (client `ec2`)
- IAM actions: `ec2:CreateInterruptibleCapacityReservationAllocation`, `ec2:CreateTags`

Request (`CreateInterruptibleCapacityReservationAllocationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | yes |  | The ID of the source Capacity Reservation from which to create the interruptible Capacity Reservation. Your Capacity Reservation must be in active state with no end date set and have available capacity for allocation. |
| `InstanceCount` | integer | yes |  | The number of instances to allocate from your source reservation. You can only allocate available instances (also called unused capacity). |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the interruptible Capacity Reservation during creation. |
| `ZeroSizePreference` | [ZeroSizePreference](shapes-15.md#zerosizepreference) | no |  | Specifies the behavior for the interruptible Capacity Reservation when you reduce its allocation to zero instances. Specify `retain` to keep the interruptible Capacity Reservation active at zero capacity so that you can allocate instances to it again later. Specify `default` to cancel the interruptible Capacity Reservation and return the capacity to your source Capacity Reservation. The default value is `default`. |

Response (`CreateInterruptibleCapacityReservationAllocationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceCapacityReservationId` | string |  | The ID of the source Capacity Reservation from which the interruptible Capacity Reservation was created. |
| `TargetInstanceCount` | integer |  | The number of instances allocated to the interruptible reservation. |
| `Status` | [InterruptibleCapacityReservationAllocationStatus](shapes-6.md#interruptiblecapacityreservationallocationstatus) |  | The current status of the allocation request (creating, active, updating). |
| `InterruptionType` | [InterruptionType](shapes-6.md#interruptiontype) |  | The type of interruption applied to the interruptible reservation. |

### `CreateIpam`

- Create an IPAM. Amazon VPC IP Address Manager (IPAM) is a VPC feature that you can use to automate your IP address management workflows including assigning, tracking, troubleshooting, and auditing IP addresses across Amazon Web Services Regions and accounts throughout your Amazon Web Services Organization.<br>For more information, see [Create an IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/create-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=CreateIpam`
- CLI: `aws ec2 create-ipam`
- boto3: `create_ipam` (client `ec2`)
- IAM actions: `ec2:CreateIpam`, `ec2:CreateTags`

Request (`CreateIpamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Description` | string | no |  | A description for the IPAM. |
| `OperatingRegions` | list<[AddIpamOperatingRegion](shapes-1.md#addipamoperatingregion)> | no | length 0..50 | The operating Regions for the IPAM. Operating Regions are Amazon Web Services Regions where the IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select as operating Regions.<br>For more information about operating Regions, see [Create an IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/create-ipam.html) in the Amazon VPC IPAM User Guide. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `Tier` | [IpamTier](shapes-6.md#ipamtier) | no |  | IPAM is offered in a Free Tier and an Advanced Tier. For more information about the features available in each tier and the costs associated with the tiers, see [Amazon VPC pricing > IPAM tab](http://aws.amazon.com/vpc/pricing/). |
| `EnablePrivateGua` | boolean | no |  | Enable this option to use your own GUA ranges as private IPv6 addresses. This option is disabled by default. |
| `MeteredAccount` | [IpamMeteredAccount](shapes-6.md#ipammeteredaccount) | no |  | A metered account is an Amazon Web Services account that is charged for active IP addresses managed in IPAM. For more information, see [Enable cost distribution](https://docs.aws.amazon.com/vpc/latest/ipam/ipam-enable-cost-distro.html) in the Amazon VPC IPAM User Guide.<br>Possible values:<br>- `ipam-owner` (default): The Amazon Web Services account which owns the IPAM is charged for all active IP addresses managed in IPAM.<br>- `resource-owner`: The Amazon Web Services account that owns the IP address is charged for the active IP address. |

Response (`CreateIpamResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Ipam` | [Ipam](shapes-11.md#ipam) |  | Information about the IPAM created. |

### `CreateIpamExternalResourceVerificationToken`

- Create a verification token.<br>A verification token is an Amazon Web Services-generated random value that you can use to prove ownership of an external resource. For example, you can use a verification token to validate that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).
- HTTP: `POST /` with `Action=CreateIpamExternalResourceVerificationToken`
- CLI: `aws ec2 create-ipam-external-resource-verification-token`
- boto3: `create_ipam_external_resource_verification_token` (client `ec2`)
- IAM actions: `ec2:CreateIpamExternalResourceVerificationToken`, `ec2:CreateTags`

Request (`CreateIpamExternalResourceVerificationTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamId` | string | yes |  | The ID of the IPAM that will create the token. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | Token tags. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`CreateIpamExternalResourceVerificationTokenResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamExternalResourceVerificationToken` | [IpamExternalResourceVerificationToken](shapes-12.md#ipamexternalresourceverificationtoken) |  | The verification token. |

### `CreateIpamInternetRegistryAssociation`

- Creates an association between an IPAM and a Regional Internet Registry (RIR) for Resource Public Key Infrastructure (RPKI) management. You can use this association to create Route Origin Authorizations (ROAs) for IP address prefixes registered with the internet registry. Your IPAM must be in the Advanced tier to use this feature.
- HTTP: `POST /` with `Action=CreateIpamInternetRegistryAssociation`
- CLI: `aws ec2 create-ipam-internet-registry-association`
- boto3: `create_ipam_internet_registry_association` (client `ec2`)
- IAM actions: `ec2:CreateIpamInternetRegistryAssociation`, `ec2:CreateTags`

Request (`CreateIpamInternetRegistryAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamId` | string | yes |  | The ID of the IPAM to associate with the internet registry. |
| `Rir` | [Rir](shapes-9.md#rir) | yes |  | The internet registry to associate with. Possible values:<br>- `ripe` - RIPE NCC (Europe, the Middle East, and Central Asia).<br>- `apnic` - APNIC (Asia Pacific).<br>- `arin` - ARIN (North America).<br>- `lacnic` - LACNIC (Latin America and the Caribbean).<br>- `nicbr` - NIC.br (Brazil). |
| `OrganizationHandle` | string | yes |  | The organization handle at the internet registry (for example, a RIPE NCC organization ID or ARIN Org ID). |
| `Description` | string | no |  | A description for the internet registry association. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the internet registry association. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the operation ignores the request, but does not return an error. |

Response (`CreateIpamInternetRegistryAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamInternetRegistryAssociation` | [IpamInternetRegistryAssociation](shapes-11.md#ipaminternetregistryassociation) |  | Information about the internet registry association. |

### `CreateIpamPolicy`

- Creates an IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations.<br>For more information, see [Define public IPv4 allocation strategy with IPAM policies](https://docs.aws.amazon.com/vpc/latest/ipam/define-public-ipv4-allocation-strategy-with-ipam-policies.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=CreateIpamPolicy`
- CLI: `aws ec2 create-ipam-policy`
- boto3: `create_ipam_policy` (client `ec2`)
- IAM actions: `ec2:CreateIpamPolicy`, `ec2:CreateTags`

Request (`CreateIpamPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the IPAM policy. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier to ensure the idempotency of the request. |
| `IpamId` | string | yes |  | The ID of the IPAM for which you're creating the policy. |

Response (`CreateIpamPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPolicy` | [IpamPolicy](shapes-11.md#ipampolicy) |  | Information about the created IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations. |

### `CreateIpamPool`

- Create an IP address pool for Amazon VPC IP Address Manager (IPAM). In IPAM, a pool is a collection of contiguous IP addresses CIDRs. Pools enable you to organize your IP addresses according to your routing and security needs. For example, if you have separate routing and security needs for development and production applications, you can create a pool for each.<br>For more information, see [Create a top-level pool](https://docs.aws.amazon.com/vpc/latest/ipam/create-top-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=CreateIpamPool`
- CLI: `aws ec2 create-ipam-pool`
- boto3: `create_ipam_pool` (client `ec2`)
- IAM actions: `ec2:CreateIpamPool`, `ec2:CreateTags`

Request (`CreateIpamPoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamScopeId` | string | yes |  | The ID of the scope in which you would like to create the IPAM pool. |
| `Locale` | string | no |  | The locale for the pool should be one of the following:<br>- An Amazon Web Services Region where you want this IPAM pool to be available for allocations.<br>- The network border group for an Amazon Web Services Local Zone where you want this IPAM pool to be available for allocations ([supported Local Zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html#byoip-zone-avail)). This option is only available for IPAM IPv4 pools in the public scope.<br>Possible values: Any Amazon Web Services Region or supported Amazon Web Services Local Zone. Default is `none` and means any locale. |
| `SourceIpamPoolId` | string | no |  | The ID of the source IPAM pool. Use this option to create a pool within an existing pool. Note that the CIDR you provision for the pool within the source pool must be available in the source pool's CIDR range. |
| `Description` | string | no |  | A description for the IPAM pool. |
| `AddressFamily` | [AddressFamily](shapes-1.md#addressfamily) | yes |  | The IP protocol assigned to this IPAM pool. You must choose either IPv4 or IPv6 protocol for a pool. |
| `AutoImport` | boolean | no |  | If selected, IPAM will continuously look for resources within the CIDR range of this pool and automatically import them as allocations into your IPAM. The CIDRs that will be allocated for these resources must not already be allocated to other resources in order for the import to succeed. IPAM will import a CIDR regardless of its compliance with the pool's allocation rules, so a resource might be imported and subsequently marked as noncompliant. If IPAM discovers multiple CIDRs that overlap, IPAM will import the largest CIDR only. If IPAM discovers multiple CIDRs with matching CIDRs, IPAM will randomly import one of them only.<br>A locale must be set on the pool for this feature to work. |
| `PubliclyAdvertisable` | boolean | no |  | Determines if the pool is publicly advertisable. The request can only contain `PubliclyAdvertisable` if `AddressFamily` is `ipv6` and `PublicIpSource` is `byoip`. |
| `AllocationMinNetmaskLength` | integer | no | range 0..128 | The minimum netmask length required for CIDR allocations in this IPAM pool to be compliant. The minimum netmask length must be less than the maximum netmask length. Possible netmask lengths for IPv4 addresses are 0 - 32. Possible netmask lengths for IPv6 addresses are 0 - 128. |
| `AllocationMaxNetmaskLength` | integer | no | range 0..128 | The maximum netmask length possible for CIDR allocations in this IPAM pool to be compliant. The maximum netmask length must be greater than the minimum netmask length. Possible netmask lengths for IPv4 addresses are 0 - 32. Possible netmask lengths for IPv6 addresses are 0 - 128. |
| `AllocationDefaultNetmaskLength` | integer | no | range 0..128 | The default netmask length for allocations added to this pool. If, for example, the CIDR assigned to this pool is 10.0.0.0/8 and you enter 16 here, new allocations will default to 10.0.0.0/16. |
| `AllocationResourceTags` | list<[RequestIpamResourceTag](shapes-9.md#requestipamresourcetag)> | no |  | Tags that are required for resources that use CIDRs from this IPAM pool. Resources that do not have these tags will not be allowed to allocate space from the pool. If the resources have their tags changed after they have allocated space or if the allocation tagging requirements are changed on the pool, the resource may be marked as noncompliant. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `AwsService` | [IpamPoolAwsService](shapes-6.md#ipampoolawsservice) | no |  | Limits which service in Amazon Web Services that the pool can be used in. "ec2", for example, allows users to use space for Elastic IP addresses and VPCs. |
| `PublicIpSource` | [IpamPoolPublicIpSource](shapes-6.md#ipampoolpublicipsource) | no |  | The IP address source for pools in the public scope. Only used for provisioning IP address CIDRs to pools in the public scope. Default is `byoip`. For more information, see [Create IPv6 pools](https://docs.aws.amazon.com/vpc/latest/ipam/intro-create-ipv6-pools.html) in the Amazon VPC IPAM User Guide. By default, you can add only one Amazon-provided IPv6 CIDR block to a top-level IPv6 pool if PublicIpSource is `amazon`. For information on increasing the default limit, see [Quotas for your IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/quotas-ipam.html) in the Amazon VPC IPAM User Guide. |
| `SourceResource` | [IpamPoolSourceResourceRequest](shapes-6.md#ipampoolsourceresourcerequest) | no |  | The resource used to provision CIDRs to a resource planning pool. |

Response (`CreateIpamPoolResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPool` | [IpamPool](shapes-11.md#ipampool) |  | Information about the IPAM pool created. |

### `CreateIpamPrefixListResolver`

- Creates an IPAM prefix list resolver.<br>An IPAM prefix list resolver is a component that manages the synchronization between IPAM's CIDR selection rules and customer-managed prefix lists. It automates connectivity configurations by selecting CIDRs from IPAM's database based on your business logic and synchronizing them with prefix lists used in resources such as VPC route tables and security groups.<br>For more information about IPAM prefix list resolver, see [Automate prefix list updates with IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/automate-prefix-list-updates.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=CreateIpamPrefixListResolver`
- CLI: `aws ec2 create-ipam-prefix-list-resolver`
- boto3: `create_ipam_prefix_list_resolver` (client `ec2`)
- IAM actions: `ec2:CreateIpamPrefixListResolver`, `ec2:CreateTags`

Request (`CreateIpamPrefixListResolverRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamId` | string | yes |  | The ID of the IPAM that will serve as the source of the IP address database for CIDR selection. The IPAM must be in the Advanced tier to use this feature. |
| `Description` | string | no |  | A description for the IPAM prefix list resolver to help you identify its purpose and configuration. |
| `AddressFamily` | [AddressFamily](shapes-1.md#addressfamily) | yes |  | The address family for the IPAM prefix list resolver. Valid values are `ipv4` and `ipv6`. You must create separate resolvers for IPv4 and IPv6 CIDRs as they cannot be mixed in the same resolver. |
| `Rules` | list<[IpamPrefixListResolverRuleRequest](shapes-9.md#ipamprefixlistresolverrulerequest)> | no |  | The CIDR selection rules for the resolver.<br>CIDR selection rules define the business logic for selecting CIDRs from IPAM. If a CIDR matches any of the rules, it will be included. If a rule has multiple conditions, the CIDR has to match every condition of that rule. You can create a prefix list resolver without any CIDR selection rules, but it will generate empty versions (containing no CIDRs) until you add rules. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the IPAM prefix list resolver during creation. Tags help you organize and manage your Amazon Web Services resources. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`CreateIpamPrefixListResolverResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPrefixListResolver` | [IpamPrefixListResolver](shapes-11.md#ipamprefixlistresolver) |  | Information about the IPAM prefix list resolver that was created. |

### `CreateIpamPrefixListResolverTarget`

- Creates an IPAM prefix list resolver target.<br>An IPAM prefix list resolver target is an association between a specific customer-managed prefix list and an IPAM prefix list resolver. The target enables the resolver to synchronize CIDRs selected by its rules into the specified prefix list, which can then be referenced in Amazon Web Services resources.<br>For more information about IPAM prefix list resolver, see [Automate prefix list updates with IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/automate-prefix-list-updates.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=CreateIpamPrefixListResolverTarget`
- CLI: `aws ec2 create-ipam-prefix-list-resolver-target`
- boto3: `create_ipam_prefix_list_resolver_target` (client `ec2`)
- IAM actions: `ec2:CreateIpamPrefixListResolverTarget`, `ec2:CreateTags`

Request (`CreateIpamPrefixListResolverTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPrefixListResolverId` | string | yes |  | The ID of the IPAM prefix list resolver that will manage the synchronization of CIDRs to the target prefix list. |
| `PrefixListId` | string | yes |  | The ID of the managed prefix list that will be synchronized with CIDRs selected by the IPAM prefix list resolver. This prefix list becomes an IPAM managed prefix list.<br>An IPAM-managed prefix list is a customer-managed prefix list that has been associated with an IPAM prefix list resolver target. When a prefix list becomes IPAM managed, its CIDRs are automatically synchronized based on the IPAM prefix list resolver's CIDR selection rules, and direct CIDR modifications are restricted. |
| `PrefixListRegion` | string | yes |  | The Amazon Web Services Region where the prefix list is located. This is required when referencing a prefix list in a different Region. |
| `DesiredVersion` | long | no |  | The specific version of the prefix list to target. If not specified, the resolver will target the latest version. |
| `TrackLatestVersion` | boolean | yes |  | Indicates whether the resolver target should automatically track the latest version of the prefix list. When enabled, the target will always synchronize with the most current version of the prefix list.<br>Choose this for automatic updates when you want your prefix lists to stay current with infrastructure changes without manual intervention. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the IPAM prefix list resolver target during creation. Tags help you organize and manage your Amazon Web Services resources. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`CreateIpamPrefixListResolverTargetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPrefixListResolverTarget` | [IpamPrefixListResolverTarget](shapes-11.md#ipamprefixlistresolvertarget) |  | Information about the IPAM prefix list resolver target that was created. |

### `CreateIpamResourceDiscovery`

- Creates an IPAM resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and monitor resources that belong to the owning account.
- HTTP: `POST /` with `Action=CreateIpamResourceDiscovery`
- CLI: `aws ec2 create-ipam-resource-discovery`
- boto3: `create_ipam_resource_discovery` (client `ec2`)
- IAM actions: `ec2:CreateIpamResourceDiscovery`, `ec2:CreateTags`

Request (`CreateIpamResourceDiscoveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Description` | string | no |  | A description for the IPAM resource discovery. |
| `OperatingRegions` | list<[AddIpamOperatingRegion](shapes-1.md#addipamoperatingregion)> | no | length 0..50 | Operating Regions for the IPAM resource discovery. Operating Regions are Amazon Web Services Regions where the IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select as operating Regions. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | Tag specifications for the IPAM resource discovery. |
| `ClientToken` | string | no |  | A client token for the IPAM resource discovery. |

Response (`CreateIpamResourceDiscoveryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamResourceDiscovery` | [IpamResourceDiscovery](shapes-11.md#ipamresourcediscovery) |  | An IPAM resource discovery. |

### `CreateIpamRoutingPolicyRegistration`

- Creates a routing policy registration and publishes Route Origin Authorizations (ROAs) to the RPKI for the specified CIDR prefix and ASNs.
- HTTP: `POST /` with `Action=CreateIpamRoutingPolicyRegistration`
- CLI: `aws ec2 create-ipam-routing-policy-registration`
- boto3: `create_ipam_routing_policy_registration` (client `ec2`)
- IAM actions: `ec2:CreateIpamRoutingPolicyRegistration`

Request (`CreateIpamRoutingPolicyRegistrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association. |
| `Cidr` | string | yes |  | The IP address prefix in CIDR notation to authorize in the ROA. |
| `Asns` | list<string> | yes |  | The Autonomous System Numbers (ASNs) authorized to originate the prefix. |
| `PermitMoreSpecificAnnouncements` | boolean | no |  | Specifies whether to permit more specific route announcements than the CIDR prefix. When enabled, ASNs can announce sub-prefixes of the authorized CIDR up to the specified maximum length. Default: `false`. |
| `MaxLength` | integer | no | range 0..48 | The maximum prefix length that the ASNs are authorized to announce. Must be greater than or equal to the prefix length of the CIDR. If not specified, defaults to the prefix length of the CIDR (exact match only). |
| `Description` | string | no |  | A description for the routing policy registration. |
| `Force` | boolean | no |  | Forces the creation of the routing policy registration even if it conflicts with an announced route. Default: `false`. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the operation ignores the request, but does not return an error. |

Response (`CreateIpamRoutingPolicyRegistrationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamRoutingPolicyRegistrationDelta` | [IpamRoutingPolicyRegistrationDelta](shapes-6.md#ipamroutingpolicyregistrationdelta) |  | Information about the routing policy registration delta created by this operation. |

### `CreateIpamScope`

- Create an IPAM scope. In IPAM, a scope is the highest-level container within IPAM. An IPAM contains two default scopes. Each scope represents the IP space for a single network. The private scope is intended for all private IP address space. The public scope is intended for all public IP address space. Scopes enable you to reuse IP addresses across multiple unconnected networks without causing IP address overlap or conflict.<br>For more information, see [Add a scope](https://docs.aws.amazon.com/vpc/latest/ipam/add-scope-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=CreateIpamScope`
- CLI: `aws ec2 create-ipam-scope`
- boto3: `create_ipam_scope` (client `ec2`)
- IAM actions: `ec2:CreateIpamScope`, `ec2:CreateTags`

Request (`CreateIpamScopeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamId` | string | yes |  | The ID of the IPAM for which you're creating this scope. |
| `Description` | string | no |  | A description for the scope you're creating. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `ExternalAuthorityConfiguration` | [ExternalAuthorityConfiguration](shapes-6.md#externalauthorityconfiguration) | no |  | The configuration that links an Amazon VPC IPAM scope to an external authority system. It specifies the type of external system and the external resource identifier that identifies your account or instance in that system.<br>In IPAM, an external authority is a third-party IP address management system that provides CIDR blocks when you provision address space for top-level IPAM pools. This allows you to use your existing IP management system to control which address ranges are allocated to Amazon Web Services while using Amazon VPC IPAM to manage subnets within those ranges. |

Response (`CreateIpamScopeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamScope` | [IpamScope](shapes-11.md#ipamscope) |  | Information about the created scope. |

### `CreateKeyPair`

- Creates an ED25519 or 2048-bit RSA key pair with the specified name and in the specified format. Amazon EC2 stores the public key and displays the private key for you to save to a file. The private key is returned as an unencrypted PEM encoded PKCS#1 private key or an unencrypted PPK formatted private key for use with PuTTY. If a key with the specified name already exists, Amazon EC2 returns an error.<br>The key pair returned to you is available only in the Amazon Web Services Region in which you create it. If you prefer, you can create your own key pair using a third-party tool and upload it to any Region using ImportKeyPair.<br>You can have up to 5,000 key pairs per Amazon Web Services Region.<br>For more information, see [Amazon EC2 key pairs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateKeyPair`
- CLI: `aws ec2 create-key-pair`
- boto3: `create_key_pair` (client `ec2`)
- IAM actions: `ec2:CreateKeyPair`, `ec2:CreateTags`

Request (`CreateKeyPairRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyName` | string | yes |  | A unique name for the key pair.<br>Constraints: Up to 255 ASCII characters |
| `KeyType` | [KeyType](shapes-6.md#keytype) | no |  | The type of key pair. Note that ED25519 keys are not supported for Windows instances.<br>Default: `rsa` |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the new key pair. |
| `KeyFormat` | [KeyFormat](shapes-6.md#keyformat) | no |  | The format of the key pair.<br>Default: `pem` |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`KeyPair`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyPairId` | string |  | The ID of the key pair. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | Any tags applied to the key pair. |
| `KeyName` | string |  | The name of the key pair. |
| `KeyFingerprint` | string |  | - For RSA key pairs, the key fingerprint is the SHA-1 digest of the DER encoded private key.<br>- For ED25519 key pairs, the key fingerprint is the base64-encoded SHA-256 digest, which is the default for OpenSSH, starting with OpenSSH 6.8. |
| `KeyMaterial` | string | sensitive | An unencrypted PEM encoded RSA or ED25519 private key. |

Example from the model (`smithy.api#examples` of `CreateKeyPair`, lines 23900-23906 of the model file, verbatim): To create a key pair

```json
          {
            "title": "To create a key pair",
            "documentation": "This example creates a key pair named my-key-pair.",
            "input": {
              "KeyName": "my-key-pair"
            }
          }
```

### `CreateLaunchTemplate`

- Creates a launch template.<br>A launch template contains the parameters to launch an instance. When you launch an instance using RunInstances, you can specify a launch template instead of providing the launch parameters in the request. For more information, see [Store instance launch parameters in Amazon EC2 launch templates](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html) in the Amazon EC2 User Guide.<br>To clone an existing launch template as the basis for a new launch template, use the Amazon EC2 console. The API, SDKs, and CLI do not support cloning a template. For more information, see [Create a launch template from an existing launch template](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-launch-template.html#create-launch-template-from-existing-launch-template) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateLaunchTemplate`
- CLI: `aws ec2 create-launch-template`
- boto3: `create_launch_template` (client `ec2`)
- IAM actions: `ec2:CreateLaunchTemplate`, `ec2:CreateTags`, `iam:PassRole`

Request (`CreateLaunchTemplateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If a client token isn't specified, a randomly generated token is used in the request to ensure idempotency.<br>For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html).<br>Constraint: Maximum 128 ASCII characters. |
| `LaunchTemplateName` | string | yes |  | A name for the launch template. |
| `VersionDescription` | string | no | length 0..255 | A description for the first version of the launch template. |
| `LaunchTemplateData` | [RequestLaunchTemplateData](shapes-14.md#requestlaunchtemplatedata) | yes |  | The information for the launch template. |
| `Operator` | [OperatorRequest](shapes-8.md#operatorrequest) | no |  | Reserved for internal use. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the launch template on creation. To tag the launch template, the resource type must be `launch-template`.<br>To specify the tags for the resources that are created when an instance is launched, you must use the `TagSpecifications` parameter in the [launch template data](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestLaunchTemplateData.html) structure. |

Response (`CreateLaunchTemplateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LaunchTemplate` | [LaunchTemplate](shapes-11.md#launchtemplate) |  | Information about the launch template. |
| `Warning` | [ValidationWarning](shapes-13.md#validationwarning) |  | If the launch template contains parameters or parameter combinations that are not valid, an error code and an error message are returned for each issue that's found. |

Example from the model (`smithy.api#examples` of `CreateLaunchTemplate`, lines 23964-24004 of the model file, verbatim): To create a launch template

```json
          {
            "title": "To create a launch template",
            "documentation": "This example creates a launch template that specifies the subnet in which to launch the instance, assigns a public IP address and an IPv6 address to the instance, and creates a tag for the instance.",
            "input": {
              "LaunchTemplateName": "my-template",
              "VersionDescription": "WebVersion1",
              "LaunchTemplateData": {
                "NetworkInterfaces": [
                  {
                    "AssociatePublicIpAddress": true,
                    "DeviceIndex": 0,
                    "Ipv6AddressCount": 1,
                    "SubnetId": "subnet-7b16de0c"
                  }
                ],
                "ImageId": "ami-8c1be5f6",
                "InstanceType": "t2.small",
                "TagSpecifications": [
                  {
                    "ResourceType": "instance",
                    "Tags": [
                      {
                        "Key": "Name",
                        "Value": "webserver"
                      }
                    ]
                  }
                ]
              }
            },
            "output": {
              "LaunchTemplate": {
                "LatestVersionNumber": 1,
                "LaunchTemplateId": "lt-01238c059e3466abc",
                "LaunchTemplateName": "my-template",
                "DefaultVersionNumber": 1,
                "CreatedBy": "arn:aws:iam::123456789012:root",
                "CreateTime": "2017-11-27T09:13:24.000Z"
              }
            }
          }
```

### `CreateLaunchTemplateVersion`

- Creates a new version of a launch template. You must specify an existing launch template, either by name or ID. You can determine whether the new version inherits parameters from a source version, and add or overwrite parameters as needed.<br>Launch template versions are numbered in the order in which they are created. You can't specify, change, or replace the numbering of launch template versions.<br>Launch templates are immutable; after you create a launch template, you can't modify it. Instead, you can create a new version of the launch template that includes the changes that you require.<br>For more information, see [Modify a launch template (manage launch template versions)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-launch-template-versions.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateLaunchTemplateVersion`
- CLI: `aws ec2 create-launch-template-version`
- boto3: `create_launch_template_version` (client `ec2`)
- IAM actions: `ec2:CreateLaunchTemplateVersion`, `iam:PassRole`

Request (`CreateLaunchTemplateVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If a client token isn't specified, a randomly generated token is used in the request to ensure idempotency.<br>For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html).<br>Constraint: Maximum 128 ASCII characters. |
| `LaunchTemplateId` | string | no |  | The ID of the launch template.<br>You must specify either the launch template ID or the launch template name, but not both. |
| `LaunchTemplateName` | string | no | length 3..128; pattern `^[a-zA-Z0-9\(\)\.\-/_]+$` | The name of the launch template.<br>You must specify either the launch template ID or the launch template name, but not both. |
| `SourceVersion` | string | no |  | The version of the launch template on which to base the new version. Snapshots applied to the block device mapping are ignored when creating a new version unless they are explicitly included.<br>If you specify this parameter, the new version inherits the launch parameters from the source version. If you specify additional launch parameters for the new version, they overwrite any corresponding launch parameters inherited from the source version.<br>If you omit this parameter, the new version contains only the launch parameters that you specify for the new version. |
| `VersionDescription` | string | no | length 0..255 | A description for the version of the launch template. |
| `LaunchTemplateData` | [RequestLaunchTemplateData](shapes-14.md#requestlaunchtemplatedata) | yes |  | The information for the launch template. |
| `ResolveAlias` | boolean | no |  | If `true`, and if a Systems Manager parameter is specified for `ImageId`, the AMI ID is displayed in the response for `imageID`. For more information, see [Use a Systems Manager parameter instead of an AMI ID](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-launch-template.html#use-an-ssm-parameter-instead-of-an-ami-id) in the Amazon EC2 User Guide.<br>Default: `false` |

Response (`CreateLaunchTemplateVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LaunchTemplateVersion` | [LaunchTemplateVersion](shapes-14.md#launchtemplateversion) |  | Information about the launch template version. |
| `Warning` | [ValidationWarning](shapes-13.md#validationwarning) |  | If the new version of the launch template contains parameters or parameter combinations that are not valid, an error code and an error message are returned for each issue that's found. |

Example from the model (`smithy.api#examples` of `CreateLaunchTemplateVersion`, lines 24099-24137 of the model file, verbatim): To create a launch template version

```json
          {
            "title": "To create a launch template version",
            "documentation": "This example creates a new launch template version based on version 1 of the specified launch template and specifies a different AMI ID.",
            "input": {
              "LaunchTemplateId": "lt-0abcd290751193123",
              "SourceVersion": "1",
              "VersionDescription": "WebVersion2",
              "LaunchTemplateData": {
                "ImageId": "ami-c998b6b2"
              }
            },
            "output": {
              "LaunchTemplateVersion": {
                "VersionDescription": "WebVersion2",
                "LaunchTemplateId": "lt-0abcd290751193123",
                "LaunchTemplateName": "my-template",
                "VersionNumber": 2,
                "CreatedBy": "arn:aws:iam::123456789012:root",
                "LaunchTemplateData": {
                  "ImageId": "ami-c998b6b2",
                  "InstanceType": "t2.micro",
                  "NetworkInterfaces": [
                    {
                      "Ipv6Addresses": [
                        {
                          "Ipv6Address": "2001:db8:1234:1a00::123"
                        }
                      ],
                      "DeviceIndex": 0,
                      "SubnetId": "subnet-7b16de0c",
                      "AssociatePublicIpAddress": true
                    }
                  ]
                },
                "DefaultVersion": false,
                "CreateTime": "2017-12-01T13:35:46.000Z"
              }
            }
          }
```

### `CreateLocalGatewayRoute`

- Creates a static route for the specified local gateway route table. You must specify one of the following targets:<br>- `LocalGatewayVirtualInterfaceGroupId`<br>- `NetworkInterfaceId`
- HTTP: `POST /` with `Action=CreateLocalGatewayRoute`
- CLI: `aws ec2 create-local-gateway-route`
- boto3: `create_local_gateway_route` (client `ec2`)
- IAM actions: `ec2:CreateLocalGatewayRoute`

Request (`CreateLocalGatewayRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | no |  | The CIDR range used for destination matches. Routing decisions are based on the most specific match. |
| `LocalGatewayRouteTableId` | string | yes |  | The ID of the local gateway route table. |
| `LocalGatewayVirtualInterfaceGroupId` | string | no |  | The ID of the virtual interface group. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `DestinationPrefixListId` | string | no |  | The ID of the prefix list. Use a prefix list in place of `DestinationCidrBlock`. You cannot use `DestinationPrefixListId` and `DestinationCidrBlock` in the same request. |

Response (`CreateLocalGatewayRouteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Route` | [LocalGatewayRoute](shapes-7.md#localgatewayroute) |  | Information about the route. |

### `CreateLocalGatewayRouteTable`

- Creates a local gateway route table.
- HTTP: `POST /` with `Action=CreateLocalGatewayRouteTable`
- CLI: `aws ec2 create-local-gateway-route-table`
- boto3: `create_local_gateway_route_table` (client `ec2`)
- IAM actions: `ec2:CreateLocalGatewayRouteTable`, `ec2:CreateTags`

Request (`CreateLocalGatewayRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayId` | string | yes |  | The ID of the local gateway. |
| `Mode` | [LocalGatewayRouteTableMode](shapes-7.md#localgatewayroutetablemode) | no |  | The mode of the local gateway route table. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags assigned to the local gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateLocalGatewayRouteTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayRouteTable` | [LocalGatewayRouteTable](shapes-11.md#localgatewayroutetable) |  | Information about the local gateway route table. |

### `CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation`

- Creates a local gateway route table virtual interface group association.
- HTTP: `POST /` with `Action=CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation`
- CLI: `aws ec2 create-local-gateway-route-table-virtual-interface-group-association`
- boto3: `create_local_gateway_route_table_virtual_interface_group_association` (client `ec2`)
- IAM actions: `ec2:CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation`, `ec2:CreateTags`

Request (`CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableId` | string | yes |  | The ID of the local gateway route table. |
| `LocalGatewayVirtualInterfaceGroupId` | string | yes |  | The ID of the local gateway route table virtual interface group association. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags assigned to the local gateway route table virtual interface group association. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayRouteTableVirtualInterfaceGroupAssociation` | [LocalGatewayRouteTableVirtualInterfaceGroupAssociation](shapes-11.md#localgatewayroutetablevirtualinterfacegroupassociation) |  | Information about the local gateway route table virtual interface group association. |

### `CreateLocalGatewayRouteTableVpcAssociation`

- Associates the specified VPC with the specified local gateway route table.
- HTTP: `POST /` with `Action=CreateLocalGatewayRouteTableVpcAssociation`
- CLI: `aws ec2 create-local-gateway-route-table-vpc-association`
- boto3: `create_local_gateway_route_table_vpc_association` (client `ec2`)
- IAM actions: `ec2:CreateLocalGatewayRouteTableVpcAssociation`, `ec2:CreateTags`

Request (`CreateLocalGatewayRouteTableVpcAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableId` | string | yes |  | The ID of the local gateway route table. |
| `VpcId` | string | yes |  | The ID of the VPC. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the local gateway route table VPC association. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateLocalGatewayRouteTableVpcAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayRouteTableVpcAssociation` | [LocalGatewayRouteTableVpcAssociation](shapes-11.md#localgatewayroutetablevpcassociation) |  | Information about the association. |

### `CreateLocalGatewayVirtualInterface`

- Create a virtual interface for a local gateway.
- HTTP: `POST /` with `Action=CreateLocalGatewayVirtualInterface`
- CLI: `aws ec2 create-local-gateway-virtual-interface`
- boto3: `create_local_gateway_virtual_interface` (client `ec2`)
- IAM actions: `ec2:CreateLocalGatewayVirtualInterface`, `ec2:CreateTags`

Request (`CreateLocalGatewayVirtualInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayVirtualInterfaceGroupId` | string | yes |  | The ID of the local gateway virtual interface group. |
| `OutpostLagId` | string | yes |  | References the Link Aggregation Group (LAG) that connects the Outpost to on-premises network devices. |
| `Vlan` | integer | yes |  | The virtual local area network (VLAN) used for the local gateway virtual interface. |
| `LocalAddress` | string | yes |  | The IP address assigned to the local gateway virtual interface on the Outpost side. Only IPv4 is supported. |
| `PeerAddress` | string | yes |  | The peer IP address for the local gateway virtual interface. Only IPv4 is supported. |
| `PeerBgpAsn` | integer | no |  | The Autonomous System Number (ASN) of the Border Gateway Protocol (BGP) peer. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to a resource when the local gateway virtual interface is being created. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PeerBgpAsnExtended` | long | no |  | The extended 32-bit ASN of the BGP peer for use with larger ASN values. |

Response (`CreateLocalGatewayVirtualInterfaceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayVirtualInterface` | [LocalGatewayVirtualInterface](shapes-11.md#localgatewayvirtualinterface) |  | Information about the local gateway virtual interface. |

### `CreateLocalGatewayVirtualInterfaceGroup`

- Create a local gateway virtual interface group.
- HTTP: `POST /` with `Action=CreateLocalGatewayVirtualInterfaceGroup`
- CLI: `aws ec2 create-local-gateway-virtual-interface-group`
- boto3: `create_local_gateway_virtual_interface_group` (client `ec2`)
- IAM actions: `ec2:CreateLocalGatewayVirtualInterfaceGroup`, `ec2:CreateTags`

Request (`CreateLocalGatewayVirtualInterfaceGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayId` | string | yes |  | The ID of the local gateway. |
| `LocalBgpAsn` | integer | no |  | The Autonomous System Number(ASN) for the local Border Gateway Protocol (BGP). |
| `LocalBgpAsnExtended` | long | no |  | The extended 32-bit ASN for the local BGP configuration. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the local gateway virtual interface group when the resource is being created. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateLocalGatewayVirtualInterfaceGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocalGatewayVirtualInterfaceGroup` | [LocalGatewayVirtualInterfaceGroup](shapes-11.md#localgatewayvirtualinterfacegroup) |  | Information about the created local gateway virtual interface group. |

### `CreateMacSystemIntegrityProtectionModificationTask`

- Creates a System Integrity Protection (SIP) modification task to configure the SIP settings for an x86 Mac instance or Apple silicon Mac instance. For more information, see [Configure SIP for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/mac-sip-settings.html#mac-sip-configure) in the Amazon EC2 User Guide.<br>When you configure the SIP settings for your instance, you can either enable or disable all SIP settings, or you can specify a custom SIP configuration that selectively enables or disables specific SIP settings.<br>Note:<br>If you implement a custom configuration, [connect to the instance and verify the settings](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/mac-sip-settings.html#mac-sip-check-settings) to ensure that your requirements are properly implemented and functioning as intended.<br>SIP configurations might change with macOS updates. We recommend that you review custom SIP settings after any macOS version upgrade to ensure continued compatibility and proper functionality of your security configurations.<br>To enable or disable all SIP settings, use the MacSystemIntegrityProtectionStatus parameter only. For example, to enable all SIP settings, specify the following:<br>- `MacSystemIntegrityProtectionStatus=enabled`<br>To specify a custom configuration that selectively enables or disables specific SIP settings, use the MacSystemIntegrityProtectionStatus parameter to enable or disable all SIP settings, and then use the MacSystemIntegrityProtectionConfiguration parameter to specify exceptions. In this case, the exceptions you specify for MacSystemIntegrityProtectionConfiguration override the value you specify for MacSystemIntegrityProtectionStatus. For example, to enable all SIP settings, except `NvramProtections`, specify the following:<br>- `MacSystemIntegrityProtectionStatus=enabled`<br>- `MacSystemIntegrityProtectionConfigurationRequest "NvramProtections=disabled"`
- HTTP: `POST /` with `Action=CreateMacSystemIntegrityProtectionModificationTask`
- CLI: `aws ec2 create-mac-system-integrity-protection-modification-task`
- boto3: `create_mac_system_integrity_protection_modification_task` (client `ec2`)
- IAM actions: `ec2:CreateMacSystemIntegrityProtectionModificationTask`, `ec2:CreateTags`

Request (`CreateMacSystemIntegrityProtectionModificationTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the Amazon EC2 Mac instance. |
| `MacCredentials` | string | no | sensitive | [Apple silicon Mac instances only] Specifies the following credentials:<br>- Internal disk administrative user<br>- Username - Only the default administrative user (`aws-managed-user`) is supported and it is used by default. You can't specify a different administrative user.<br>- Password - If you did not change the default password for `aws-managed-user`, specify the default password, which is blank. Otherwise, specify your password.<br>- Amazon EBS root volume administrative user<br>- Username - If you did not change the default administrative user, specify `ec2-user`. Otherwise, specify the username for your administrative user.<br>- Password - Specify the password for the administrative user.<br>The credentials must be specified in the following JSON format:<br>`{ "internalDiskPassword":"internal-disk-admin_password", "rootVolumeUsername":"root-volume-admin_username", "rootVolumepassword":"root-volume-admin_password" }` |
| `MacSystemIntegrityProtectionConfiguration` | [MacSystemIntegrityProtectionConfigurationRequest](shapes-7.md#macsystemintegrityprotectionconfigurationrequest) | no |  | Specifies the overrides to selectively enable or disable individual SIP settings. The individual settings you specify here override the overall SIP status you specify for MacSystemIntegrityProtectionStatus. |
| `MacSystemIntegrityProtectionStatus` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | yes |  | Specifies the overall SIP status for the instance. To enable all SIP settings, specify `enabled`. To disable all SIP settings, specify `disabled`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | Specifies tags to apply to the SIP modification task. |

Response (`CreateMacSystemIntegrityProtectionModificationTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MacModificationTask` | [MacModificationTask](shapes-11.md#macmodificationtask) |  | Information about the SIP modification task. |

### `CreateManagedPrefixList`

- Creates a managed prefix list. You can specify entries for the prefix list. Each entry consists of a CIDR block and an optional description.
- HTTP: `POST /` with `Action=CreateManagedPrefixList`
- CLI: `aws ec2 create-managed-prefix-list`
- boto3: `create_managed_prefix_list` (client `ec2`)
- IAM actions: `ec2:CreateManagedPrefixList`, `ec2:CreateTags`

Request (`CreateManagedPrefixListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PrefixListName` | string | yes |  | A name for the prefix list.<br>Constraints: Up to 255 characters in length. The name cannot start with `com.amazonaws`. |
| `Entries` | list<[AddPrefixListEntry](shapes-1.md#addprefixlistentry)> | no | length 0..100 | One or more entries for the prefix list. |
| `MaxEntries` | integer | yes |  | The maximum number of entries for the prefix list. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the prefix list during creation. |
| `AddressFamily` | string | yes |  | The IP address type.<br>Valid Values: `IPv4` \| `IPv6` |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).<br>Constraints: Up to 255 UTF-8 characters in length. |

Response (`CreateManagedPrefixListResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PrefixList` | [ManagedPrefixList](shapes-11.md#managedprefixlist) |  | Information about the prefix list. |

### `CreateMetricCategory`

- Creates a metric category. A metric category is a set of additional metrics that you can associate with an instance that has detailed monitoring enabled.<br>For more information, see [Use metric categories for additional metrics](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-detailed-monitoring.html#detailed-monitoring-metric-categories) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateMetricCategory`
- CLI: `aws ec2 create-metric-category`
- boto3: `create_metric_category` (client `ec2`)
- IAM actions: `ec2:CreateTags`

Request (`CreateMetricCategoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metrics` | list<string> | yes |  | The names of the metrics to include in the metric category.<br>Specify each metric by its Amazon CloudWatch metric name or its OpenTelemetry metric name. The two names for a measurement are separate entries, and you can include both.<br>In Regions where Amazon CloudWatch OpenTelemetry metrics aren't available, you can't specify OpenTelemetry metric names. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the metric category during creation. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateMetricCategoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MetricCategory` | [MetricCategory](shapes-11.md#metriccategory) |  | Information about the metric category. |

### `CreateNatGateway`

- Creates a NAT gateway in the specified subnet. This action creates a network interface in the specified subnet with a private IP address from the IP address range of the subnet. You can create either a public NAT gateway or a private NAT gateway.<br>With a public NAT gateway, internet-bound traffic from a private subnet can be routed to the NAT gateway, so that instances in a private subnet can connect to the internet.<br>With a private NAT gateway, private communication is routed across VPCs and on-premises networks through a transit gateway or virtual private gateway. Common use cases include running large workloads behind a small pool of allowlisted IPv4 addresses, preserving private IPv4 addresses, and communicating between overlapping networks.<br>For more information, see [NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html) in the Amazon VPC User Guide.<br>Important:<br>When you create a public NAT gateway and assign it an EIP or secondary EIPs, the network border group of the EIPs must match the network border group of the Availability Zone (AZ) that the public NAT gateway is in. If it's not the same, the NAT gateway will fail to launch. You can see the network border group for the subnet's AZ by viewing the details of the subnet. Similarly, you can view the network border group of an EIP by viewing the details of the EIP address. For more information about network border groups and EIPs, see [Allocate an Elastic IP address](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithEIPs.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateNatGateway`
- CLI: `aws ec2 create-nat-gateway`
- boto3: `create_nat_gateway` (client `ec2`)
- IAM actions: `ec2:CreateNatGateway`, `ec2:CreateTags`

Request (`CreateNatGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityMode` | [AvailabilityMode](shapes-1.md#availabilitymode) | no |  | Specifies whether to create a zonal (single-AZ) or regional (multi-AZ) NAT gateway. Defaults to `zonal`.<br>A zonal NAT gateway is a NAT Gateway that provides redundancy and scalability within a single availability zone. A regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy, scalability and availability across all the AZs in a Region.<br>For more information, see [Regional NAT gateways for automatic multi-AZ expansion](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html) in the Amazon VPC User Guide. |
| `AllocationId` | string | no |  | [Public NAT gateways only] The allocation ID of an Elastic IP address to associate with the NAT gateway. You cannot specify an Elastic IP address with a private NAT gateway. If the Elastic IP address is associated with another resource, you must first disassociate it. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).<br>Constraint: Maximum 64 ASCII characters. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SubnetId` | string | no |  | The ID of the subnet in which to create the NAT gateway. |
| `VpcId` | string | no |  | The ID of the VPC where you want to create a regional NAT gateway. |
| `AvailabilityZoneAddresses` | list<[AvailabilityZoneAddress](shapes-1.md#availabilityzoneaddress)> | no |  | For regional NAT gateways only: Specifies which Availability Zones you want the NAT gateway to support and the Elastic IP addresses (EIPs) to use in each AZ. The regional NAT gateway uses these EIPs to handle outbound NAT traffic from their respective AZs. If not specified, the NAT gateway will automatically expand to new AZs and associate EIPs upon detection of an elastic network interface. If you specify this parameter, auto-expansion is disabled and you must manually manage AZ coverage.<br>A regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy, scalability and availability across all the AZs in a Region.<br>For more information, see [Regional NAT gateways for automatic multi-AZ expansion](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html) in the Amazon VPC User Guide. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the NAT gateway. |
| `ConnectivityType` | [ConnectivityType](shapes-2.md#connectivitytype) | no |  | Indicates whether the NAT gateway supports public or private connectivity. The default is public connectivity. |
| `PrivateIpAddress` | string | no |  | The private IPv4 address to assign to the NAT gateway. If you don't provide an address, a private IPv4 address will be automatically assigned. |
| `SecondaryAllocationIds` | list<string> | no |  | Secondary EIP allocation IDs. For more information, see [Create a NAT gateway](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-working-with.html) in the Amazon VPC User Guide. |
| `SecondaryPrivateIpAddresses` | list<string> | no |  | Secondary private IPv4 addresses. For more information about secondary addresses, see [Create a NAT gateway](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-working-with.html) in the Amazon VPC User Guide. |
| `SecondaryPrivateIpAddressCount` | integer | no | range 1..31 | [Private NAT gateway only] The number of secondary private IPv4 addresses you want to assign to the NAT gateway. For more information about secondary addresses, see [Create a NAT gateway](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-working-with.html) in the Amazon VPC User Guide. |

Response (`CreateNatGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |
| `NatGateway` | [NatGateway](shapes-11.md#natgateway) |  | Information about the NAT gateway. |

Example from the model (`smithy.api#examples` of `CreateNatGateway`, lines 24908-24929 of the model file, verbatim): To create a NAT gateway

```json
          {
            "title": "To create a NAT gateway",
            "documentation": "This example creates a NAT gateway in subnet subnet-1a2b3c4d and associates an Elastic IP address with the allocation ID eipalloc-37fc1a52 with the NAT gateway.",
            "input": {
              "SubnetId": "subnet-1a2b3c4d",
              "AllocationId": "eipalloc-37fc1a52"
            },
            "output": {
              "NatGateway": {
                "NatGatewayAddresses": [
                  {
                    "AllocationId": "eipalloc-37fc1a52"
                  }
                ],
                "VpcId": "vpc-1122aabb",
                "State": "pending",
                "NatGatewayId": "nat-08d48af2a8e83edfd",
                "SubnetId": "subnet-1a2b3c4d",
                "CreateTime": "2015-12-17T12:45:26.732Z"
              }
            }
          }
```

### `CreateNetworkAcl`

- Creates a network ACL in a VPC. Network ACLs provide an optional layer of security (in addition to security groups) for the instances in your VPC.<br>For more information, see [Network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateNetworkAcl`
- CLI: `aws ec2 create-network-acl`
- boto3: `create_network_acl` (client `ec2`)
- IAM actions: `ec2:CreateNetworkAcl`, `ec2:CreateTags`

Request (`CreateNetworkAclRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the network ACL. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcId` | string | yes |  | The ID of the VPC. |

Response (`CreateNetworkAclResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkAcl` | [NetworkAcl](shapes-11.md#networkacl) |  | Information about the network ACL. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

Example from the model (`smithy.api#examples` of `CreateNetworkAcl`, lines 25059-25090 of the model file, verbatim): To create a network ACL

```json
          {
            "title": "To create a network ACL",
            "documentation": "This example creates a network ACL for the specified VPC.",
            "input": {
              "VpcId": "vpc-a01106c2"
            },
            "output": {
              "NetworkAcl": {
                "Associations": [],
                "NetworkAclId": "acl-5fb85d36",
                "VpcId": "vpc-a01106c2",
                "Tags": [],
                "Entries": [
                  {
                    "CidrBlock": "0.0.0.0/0",
                    "RuleNumber": 32767,
                    "Protocol": "-1",
                    "Egress": true,
                    "RuleAction": "deny"
                  },
                  {
                    "CidrBlock": "0.0.0.0/0",
                    "RuleNumber": 32767,
                    "Protocol": "-1",
                    "Egress": false,
                    "RuleAction": "deny"
                  }
                ],
                "IsDefault": false
              }
            }
          }
```

### `CreateNetworkAclEntry`

- Creates an entry (a rule) in a network ACL with the specified rule number. Each network ACL has a set of numbered ingress rules and a separate set of numbered egress rules. When determining whether a packet should be allowed in or out of a subnet associated with the ACL, we process the entries in the ACL according to the rule numbers, in ascending order. Each network ACL has a set of ingress rules and a separate set of egress rules.<br>We recommend that you leave room between the rule numbers (for example, 100, 110, 120, ...), and not number them one right after the other (for example, 101, 102, 103, ...). This makes it easier to add a rule between existing ones without having to renumber the rules.<br>After you add an entry, you can't modify it; you must either replace it, or create an entry and delete the old one.<br>For more information about network ACLs, see [Network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateNetworkAclEntry`
- CLI: `aws ec2 create-network-acl-entry`
- boto3: `create_network_acl_entry` (client `ec2`)
- IAM actions: `ec2:CreateNetworkAclEntry`

Request (`CreateNetworkAclEntryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `NetworkAclId` | string | yes |  | The ID of the network ACL. |
| `RuleNumber` | integer | yes |  | The rule number for the entry (for example, 100). ACL entries are processed in ascending order by rule number.<br>Constraints: Positive integer from 1 to 32766. The range 32767 to 65535 is reserved for internal use. |
| `Protocol` | string | yes |  | The protocol number. A value of "-1" means all protocols. If you specify "-1" or a protocol number other than "6" (TCP), "17" (UDP), or "1" (ICMP), traffic on all ports is allowed, regardless of any ports or ICMP types or codes that you specify. If you specify protocol "58" (ICMPv6) and specify an IPv4 CIDR block, traffic for all ICMP types and codes allowed, regardless of any that you specify. If you specify protocol "58" (ICMPv6) and specify an IPv6 CIDR block, you must specify an ICMP type and code. |
| `RuleAction` | [RuleAction](shapes-9.md#ruleaction) | yes |  | Indicates whether to allow or deny the traffic that matches the rule. |
| `Egress` | boolean | yes |  | Indicates whether this is an egress rule (rule is applied to traffic leaving the subnet). |
| `CidrBlock` | string | no |  | The IPv4 network range to allow or deny, in CIDR notation (for example `172.16.0.0/24`). We modify the specified CIDR block to its canonical form; for example, if you specify `100.68.0.18/18`, we modify it to `100.68.0.0/18`. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 network range to allow or deny, in CIDR notation (for example `2001:db8:1234:1a00::/64`). |
| `IcmpTypeCode` | [IcmpTypeCode](shapes-4.md#icmptypecode) | no |  | ICMP protocol: The ICMP or ICMPv6 type and code. Required if specifying protocol 1 (ICMP) or protocol 58 (ICMPv6) with an IPv6 CIDR block. |
| `PortRange` | [PortRange](shapes-8.md#portrange) | no |  | TCP or UDP protocols: The range of ports the rule applies to. Required if specifying protocol 6 (TCP) or 17 (UDP). |

Response: none

Example from the model (`smithy.api#examples` of `CreateNetworkAclEntry`, lines 25105-25120 of the model file, verbatim): To create a network ACL entry

```json
          {
            "title": "To create a network ACL entry",
            "documentation": "This example creates an entry for the specified network ACL. The rule allows ingress traffic from anywhere (0.0.0.0/0) on UDP port 53 (DNS) into any associated subnet.",
            "input": {
              "NetworkAclId": "acl-5fb85d36",
              "RuleNumber": 100,
              "Protocol": "17",
              "RuleAction": "allow",
              "Egress": false,
              "CidrBlock": "0.0.0.0/0",
              "PortRange": {
                "From": 53,
                "To": 53
              }
            }
          }
```

### `CreateNetworkInsightsAccessScope`

- Creates a Network Access Scope.<br>Amazon Web Services Network Access Analyzer enables cloud networking and cloud operations teams to verify that their networks on Amazon Web Services conform to their network security and governance objectives. For more information, see the [Amazon Web Services Network Access Analyzer Guide](https://docs.aws.amazon.com/vpc/latest/network-access-analyzer/).
- HTTP: `POST /` with `Action=CreateNetworkInsightsAccessScope`
- CLI: `aws ec2 create-network-insights-access-scope`
- boto3: `create_network_insights_access_scope` (client `ec2`)
- IAM actions: `ec2:CreateNetworkInsightsAccessScope`, `ec2:CreateTags`

Request (`CreateNetworkInsightsAccessScopeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchPaths` | list<[AccessScopePathRequest](shapes-12.md#accessscopepathrequest)> | no |  | The paths to match. |
| `ExcludePaths` | list<[AccessScopePathRequest](shapes-12.md#accessscopepathrequest)> | no |  | The paths to exclude. |
| `ClientToken` | string | yes |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateNetworkInsightsAccessScopeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsAccessScope` | [NetworkInsightsAccessScope](shapes-11.md#networkinsightsaccessscope) |  | The Network Access Scope. |
| `NetworkInsightsAccessScopeContent` | [NetworkInsightsAccessScopeContent](shapes-12.md#networkinsightsaccessscopecontent) |  | The Network Access Scope content. |

### `CreateNetworkInsightsPath`

- Creates a path to analyze for reachability.<br>Reachability Analyzer enables you to analyze and debug network reachability between two resources in your virtual private cloud (VPC). For more information, see the [Reachability Analyzer Guide](https://docs.aws.amazon.com/vpc/latest/reachability/).
- HTTP: `POST /` with `Action=CreateNetworkInsightsPath`
- CLI: `aws ec2 create-network-insights-path`
- boto3: `create_network_insights_path` (client `ec2`)
- IAM actions: `ec2:CreateNetworkInsightsPath`, `ec2:CreateTags`

Request (`CreateNetworkInsightsPathRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIp` | string | no | length 0..15; pattern `^([0-9]{1,3}.){3}[0-9]{1,3}$` | The IP address of the source. |
| `DestinationIp` | string | no | length 0..15; pattern `^([0-9]{1,3}.){3}[0-9]{1,3}$` | The IP address of the destination. |
| `Source` | string | yes |  | The ID or ARN of the source. If the resource is in another account, you must specify an ARN. |
| `Destination` | string | no |  | The ID or ARN of the destination. If the resource is in another account, you must specify an ARN. |
| `Protocol` | [Protocol](shapes-8.md#protocol) | yes |  | The protocol. |
| `DestinationPort` | integer | no | range 0..65535 | The destination port. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to add to the path. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | yes |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `FilterAtSource` | [PathRequestFilter](shapes-9.md#pathrequestfilter) | no |  | Scopes the analysis to network paths that match specific filters at the source. If you specify this parameter, you can't specify the parameters for the source IP address or the destination port. |
| `FilterAtDestination` | [PathRequestFilter](shapes-9.md#pathrequestfilter) | no |  | Scopes the analysis to network paths that match specific filters at the destination. If you specify this parameter, you can't specify the parameter for the destination IP address. |

Response (`CreateNetworkInsightsPathResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInsightsPath` | [NetworkInsightsPath](shapes-11.md#networkinsightspath) |  | Information about the path. |

### `CreateNetworkInterface`

- Creates a network interface in the specified subnet.<br>The number of IP addresses you can assign to a network interface varies by instance type.<br>For more information about network interfaces, see [Elastic network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateNetworkInterface`
- CLI: `aws ec2 create-network-interface`
- boto3: `create_network_interface` (client `ec2`)
- IAM actions: `ec2:CreateNetworkInterface`, `ec2:CreateTags`

Request (`CreateNetworkInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4Prefixes` | list<[Ipv4PrefixSpecificationRequest](shapes-6.md#ipv4prefixspecificationrequest)> | no |  | The IPv4 prefixes assigned to the network interface.<br>You can't specify IPv4 prefixes if you've specified one of the following: a count of IPv4 prefixes, specific private IPv4 addresses, or a count of private IPv4 addresses. |
| `Ipv4PrefixCount` | integer | no |  | The number of IPv4 prefixes that Amazon Web Services automatically assigns to the network interface.<br>You can't specify a count of IPv4 prefixes if you've specified one of the following: specific IPv4 prefixes, specific private IPv4 addresses, or a count of private IPv4 addresses. |
| `Ipv6Prefixes` | list<[Ipv6PrefixSpecificationRequest](shapes-6.md#ipv6prefixspecificationrequest)> | no |  | The IPv6 prefixes assigned to the network interface.<br>You can't specify IPv6 prefixes if you've specified one of the following: a count of IPv6 prefixes, specific IPv6 addresses, or a count of IPv6 addresses. |
| `Ipv6PrefixCount` | integer | no |  | The number of IPv6 prefixes that Amazon Web Services automatically assigns to the network interface.<br>You can't specify a count of IPv6 prefixes if you've specified one of the following: specific IPv6 prefixes, specific IPv6 addresses, or a count of IPv6 addresses. |
| `InterfaceType` | [NetworkInterfaceCreationType](shapes-7.md#networkinterfacecreationtype) | no |  | The type of network interface. The default is `interface`.<br>If you specify `efa-only`, do not assign any IP addresses to the network interface. EFA-only network interfaces do not support IP addresses.<br>The only supported values are `interface`, `efa`, `efa-only`, and `trunk`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the new network interface. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `EnablePrimaryIpv6` | boolean | no |  | If you’re creating a network interface in a dual-stack or IPv6-only subnet, you have the option to assign a primary IPv6 IP address. A primary IPv6 address is an IPv6 GUA address associated with an ENI that you have enabled to use a primary IPv6 address. Use this option if the instance that this ENI will be attached to relies on its IPv6 address not changing. Amazon Web Services will automatically assign an IPv6 address associated with the ENI attached to your instance to be the primary IPv6 address. Once you enable an IPv6 GUA address to be a primary IPv6, you cannot disable it. When you enable an IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is detached. If you have multiple IPv6 addresses associated with an ENI attached to your instance and you enable a primary IPv6 address, the first IPv6 GUA address associated with the ENI becomes the primary IPv6 address. |
| `ConnectionTrackingSpecification` | [ConnectionTrackingSpecificationRequest](shapes-2.md#connectiontrackingspecificationrequest) | no |  | A connection tracking specification for the network interface. |
| `Operator` | [OperatorRequest](shapes-8.md#operatorrequest) | no |  | Reserved for internal use. |
| `SubnetId` | string | yes |  | The ID of the subnet to associate with the network interface. |
| `Description` | string | no |  | A description for the network interface. |
| `PrivateIpAddress` | string | no |  | The primary private IPv4 address of the network interface. If you don't specify an IPv4 address, Amazon EC2 selects one for you from the subnet's IPv4 CIDR range. If you specify an IP address, you cannot indicate any IP addresses specified in `privateIpAddresses` as primary (only one IP address can be designated as primary). |
| `Groups` | list<string> | no |  | The IDs of the security groups. |
| `PrivateIpAddresses` | list<[PrivateIpAddressSpecification](shapes-8.md#privateipaddressspecification)> | no |  | The private IPv4 addresses.<br>You can't specify private IPv4 addresses if you've specified one of the following: a count of private IPv4 addresses, specific IPv4 prefixes, or a count of IPv4 prefixes. |
| `SecondaryPrivateIpAddressCount` | integer | no |  | The number of secondary private IPv4 addresses to assign to a network interface. When you specify a number of secondary IPv4 addresses, Amazon EC2 selects these IP addresses within the subnet's IPv4 CIDR range. You can't specify this option and specify more than one private IP address using `privateIpAddresses`.<br>You can't specify a count of private IPv4 addresses if you've specified one of the following: specific private IPv4 addresses, specific IPv4 prefixes, or a count of IPv4 prefixes. |
| `Ipv6Addresses` | list<[InstanceIpv6Address](shapes-4.md#instanceipv6address)> | no |  | The IPv6 addresses from the IPv6 CIDR block range of your subnet.<br>You can't specify IPv6 addresses using this parameter if you've specified one of the following: a count of IPv6 addresses, specific IPv6 prefixes, or a count of IPv6 prefixes. |
| `Ipv6AddressCount` | integer | no |  | The number of IPv6 addresses to assign to a network interface. Amazon EC2 automatically selects the IPv6 addresses from the subnet range.<br>You can't specify a count of IPv6 addresses using this parameter if you've specified one of the following: specific IPv6 addresses, specific IPv6 prefixes, or a count of IPv6 prefixes.<br>If your subnet has the `AssignIpv6AddressOnCreation` attribute set, you can override that setting by specifying 0 as the IPv6 address count. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateNetworkInterfaceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NetworkInterface` | [NetworkInterface](shapes-11.md#networkinterface) |  | Information about the network interface. |
| `ClientToken` | string |  | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

### `CreateNetworkInterfacePermission`

- Grants an Amazon Web Services-authorized account permission to attach the specified network interface to an instance in their account.<br>You can grant permission to a single Amazon Web Services account only, and only one account at a time.
- HTTP: `POST /` with `Action=CreateNetworkInterfacePermission`
- CLI: `aws ec2 create-network-interface-permission`
- boto3: `create_network_interface_permission` (client `ec2`)
- IAM actions: `ec2:CreateNetworkInterfacePermission`

Request (`CreateNetworkInterfacePermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfaceId` | string | yes |  | The ID of the network interface. |
| `AwsAccountId` | string | no |  | The Amazon Web Services account ID. |
| `AwsService` | string | no |  | The Amazon Web Services service. Currently not supported. |
| `Permission` | [InterfacePermissionType](shapes-6.md#interfacepermissiontype) | yes |  | The type of permission to grant. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateNetworkInterfacePermissionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InterfacePermission` | [NetworkInterfacePermission](shapes-7.md#networkinterfacepermission) |  | Information about the permission for the network interface. |

### `CreateNetworkingFlexCostAllocationPolicy`

- Creates a flex cost allocation policy for Networking Flexible Cost Allocation (FCA), a feature of Amazon Virtual Private Cloud (Amazon VPC). The policy allocates the charges of a shared networking resource at the reporting granularity that you specify. You can create a policy for one of the following resource types: NAT gateways, Amazon VPC peering connections, or EC2 instances. Policies can allocate data transfer charges for all three types, and data processing charges for NAT gateways.<br>You can have up to 100 policies per account in each Amazon Web Services Region, plus one additional policy per network resource type created by a declarative policy, for a maximum of 103 policies in an Amazon Web Services Region.
- HTTP: `POST /` with `Action=CreateNetworkingFlexCostAllocationPolicy`
- CLI: `aws ec2 create-networking-flex-cost-allocation-policy`
- boto3: `create_networking_flex_cost_allocation_policy` (client `ec2`)
- IAM actions: `ec2:CreateTags`

Request (`CreateNetworkingFlexCostAllocationPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkResourceType` | [FlexCostAllocationNetworkResourceType](shapes-3.md#flexcostallocationnetworkresourcetype) | yes |  | The type of network resource that the policy applies to. This parameter is required. Valid values are `natgw` (NAT gateway), `pcx` (Amazon VPC peering connection), and `ec2` (EC2 instance).<br>Specify the policy document that matches the resource type: `NatFcaPolicyDocument` for `natgw`, `InstanceFcaPolicyDocument` for `ec2`, or `PcxFcaPolicyDocument` for `pcx`. Don't specify a policy document for a different resource type. |
| `NatFcaPolicyDocument` | [NatFlexCostAllocationPolicyDocument](shapes-7.md#natflexcostallocationpolicydocument) | no |  | The policy document that defines cost allocation for NAT gateways. Provide this document when `NetworkResourceType` is `natgw`. |
| `InstanceFcaPolicyDocument` | [InstanceFlexCostAllocationPolicyDocument](shapes-4.md#instanceflexcostallocationpolicydocument) | no |  | The policy document that defines cost allocation for EC2 instances. Provide this document when `NetworkResourceType` is `ec2`. |
| `PcxFcaPolicyDocument` | [PcxFlexCostAllocationPolicyDocument](shapes-8.md#pcxflexcostallocationpolicydocument) | no |  | The policy document that defines cost allocation for Amazon VPC peering connections. Provide this document when `NetworkResourceType` is `pcx`. |
| `ShowBackEnabled` | boolean | no |  | Specifies whether showback reporting is enabled for the policy.<br>Default: `true` |
| `Description` | string | no |  | A description for the policy. The description can be up to 1024 characters long. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the policy. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateNetworkingFlexCostAllocationPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FcaPolicyId` | string | length 22..22; pattern `^fcap-[a-f0-9]{17}$` | The ID of the flex cost allocation policy. |
| `FcaPolicyArn` | string | length 1..1024 | The Amazon Resource Name (ARN) of the flex cost allocation policy. |
| `CreatedAt` | timestamp |  | The date and time when the policy was created. |
| `ExpectedEffectiveAt` | timestamp |  | The date and time when the policy is expected to apply to network traffic. |

### `CreatePlacementGroup`

- Creates a placement group in which to launch instances. The strategy of the placement group determines how the instances are organized within the group.<br>A `cluster` placement group is a logical grouping of instances within a single Availability Zone that benefit from low network latency, high network throughput. A `spread` placement group places instances on distinct hardware. A `partition` placement group places groups of instances in different partitions, where instances in one partition do not share the same hardware with instances in another partition. A `precision-time` placement group places instances on supported hardware with direct access to high-precision time sources in Amazon Web Services infrastructure.<br>For more information, see [Placement groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreatePlacementGroup`
- CLI: `aws ec2 create-placement-group`
- boto3: `create_placement_group` (client `ec2`)
- IAM actions: `ec2:CreatePlacementGroup`, `ec2:CreateTags`

Request (`CreatePlacementGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionCount` | integer | no |  | The number of partitions. Valid only when Strategy is set to `partition`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the new placement group. |
| `SpreadLevel` | [SpreadLevel](shapes-10.md#spreadlevel) | no |  | Determines how placement groups spread instances.<br>- Host – You can use `host` only with Outpost placement groups.<br>- Rack – No usage restrictions. |
| `LinkedGroupId` | string | no |  | Reserved for future use. |
| `Operator` | [OperatorRequest](shapes-8.md#operatorrequest) | no |  | Reserved for internal use. |
| `ParentGroupId` | string | no |  | The ID of a parent placement group. Valid only when Strategy is set to `cluster`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `GroupName` | string | no |  | A name for the placement group. Must be unique within the scope of your account for the Region.<br>Constraints: Up to 255 ASCII characters |
| `Strategy` | [PlacementStrategy](shapes-8.md#placementstrategy) | no |  | The placement strategy. |

Response (`CreatePlacementGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PlacementGroup` | [PlacementGroup](shapes-11.md#placementgroup) |  | Information about the placement group. |

Example from the model (`smithy.api#examples` of `CreatePlacementGroup`, lines 25876-25884 of the model file, verbatim): To create a placement group

```json
          {
            "title": "To create a placement group",
            "documentation": "This example creates a placement group with the specified name.",
            "input": {
              "GroupName": "my-cluster",
              "Strategy": "cluster"
            },
            "output": {}
          }
```

### `CreatePublicIpv4Pool`

- Creates a public IPv4 address pool. A public IPv4 pool is an EC2 IP address pool required for the public IPv4 CIDRs that you own and bring to Amazon Web Services to manage with IPAM. IPv6 addresses you bring to Amazon Web Services, however, use IPAM pools only. To monitor the status of pool creation, use [DescribePublicIpv4Pools](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribePublicIpv4Pools.html).
- HTTP: `POST /` with `Action=CreatePublicIpv4Pool`
- CLI: `aws ec2 create-public-ipv4-pool`
- boto3: `create_public_ipv4_pool` (client `ec2`)
- IAM actions: `ec2:CreatePublicIpv4Pool`, `ec2:CreateTags`

Request (`CreatePublicIpv4PoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |
| `NetworkBorderGroup` | string | no |  | The Availability Zone (AZ) or Local Zone (LZ) network border group that the resource that the IP address is assigned to is in. Defaults to an AZ network border group. For more information on available Local Zones, see [Local Zone availability](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html#byoip-zone-avail) in the Amazon EC2 User Guide. |

Response (`CreatePublicIpv4PoolResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PoolId` | string |  | The ID of the public IPv4 pool. |

### `CreateReplaceRootVolumeTask`

- Replaces the EBS-backed root volume for a `running` instance with a new volume that is restored to the original root volume's launch state, that is restored to a specific snapshot taken from the original root volume, that is restored from an AMI that has the same key characteristics as that of the instance, or that is replaced by a specified volume.<br>For more information, see [Replace a root volume](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/replace-root.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateReplaceRootVolumeTask`
- CLI: `aws ec2 create-replace-root-volume-task`
- boto3: `create_replace_root_volume_task` (client `ec2`)
- IAM actions: `ec2:CreateReplaceRootVolumeTask`, `ec2:CreateTags`

Request (`CreateReplaceRootVolumeTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance for which to replace the root volume. |
| `SnapshotId` | string | no |  | The ID of the snapshot from which to restore the replacement root volume. The specified snapshot must be a snapshot that you previously created from the original root volume.<br>If you want to restore the replacement root volume to the initial launch state, if you want to restore the replacement root volume from an AMI, or if you want to replace the root volume with a specified volume, omit this parameter. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the root volume replacement task. |
| `ImageId` | string | no |  | The ID of the AMI to use to restore the root volume. The specified AMI must have the same product code, billing information, architecture type, and virtualization type as that of the instance.<br>If you want to restore the replacement volume from a specific snapshot, if you want to restore it to its launch state, or if you want to replace the root volume with a specified volume, omit this parameter. |
| `DeleteReplacedRootVolume` | boolean | no |  | Indicates whether to automatically delete the original root volume after the root volume replacement task completes. To delete the original root volume, specify `true`. If you choose to keep the original root volume after the replacement task completes, you must manually delete it when you no longer need it. |
| `VolumeInitializationRate` | long | no |  | Specifies the Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate), in MiB/s, at which to download the snapshot blocks from Amazon S3 to the replacement root volume. This is also known as volume initialization. Specifying a volume initialization rate ensures that the volume is initialized at a predictable and consistent rate after creation.<br>Omit this parameter if:<br>- You want to create the volume using fast snapshot restore. You must specify a snapshot that is enabled for fast snapshot restore. In this case, the volume is fully initialized at creation.<br>Note:<br>If you specify a snapshot that is enabled for fast snapshot restore and a volume initialization rate, the volume will be initialized at the specified rate instead of fast snapshot restore.<br>- You want to create a volume that is initialized at the default rate.<br>For more information, see [Initialize Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html) in the Amazon EC2 User Guide.<br>Valid range: 100 - 300 MiB/s |
| `VolumeId` | string | no |  | The ID of the volume to use as the replacement root volume. The specified volume must be in the same Availability Zone as the instance, must be in the `available` state, and must not be attached to an instance. If the original root volume is encrypted, the specified volume must also be encrypted.<br>If you want to restore the replacement root volume from a specific snapshot, an AMI, or to its launch state, omit this parameter. |

Response (`CreateReplaceRootVolumeTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplaceRootVolumeTask` | [ReplaceRootVolumeTask](shapes-11.md#replacerootvolumetask) |  | Information about the root volume replacement task. |

### `CreateReservedInstancesListing`

- Creates a listing for Amazon EC2 Standard Reserved Instances to be sold in the Reserved Instance Marketplace. You can submit one Standard Reserved Instance listing at a time. To get a list of your Standard Reserved Instances, you can use the DescribeReservedInstances operation.<br>Note:<br>Only Standard Reserved Instances can be sold in the Reserved Instance Marketplace. Convertible Reserved Instances cannot be sold.<br>The Reserved Instance Marketplace matches sellers who want to resell Standard Reserved Instance capacity that they no longer need with buyers who want to purchase additional capacity. Reserved Instances bought and sold through the Reserved Instance Marketplace work like any other Reserved Instances.<br>To sell your Standard Reserved Instances, you must first register as a seller in the Reserved Instance Marketplace. After completing the registration process, you can create a Reserved Instance Marketplace listing of some or all of your Standard Reserved Instances, and specify the upfront price to receive for them. Your Standard Reserved Instance listings then become available for purchase. To view the details of your Standard Reserved Instance listing, you can use the DescribeReservedInstancesListings operation.<br>For more information, see [Sell in the Reserved Instance Marketplace](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateReservedInstancesListing`
- CLI: `aws ec2 create-reserved-instances-listing`
- boto3: `create_reserved_instances_listing` (client `ec2`)
- IAM actions: `ec2:CreateReservedInstancesListing`

Request (`CreateReservedInstancesListingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedInstancesId` | string | yes |  | The ID of the active Standard Reserved Instance. |
| `InstanceCount` | integer | yes |  | The number of instances that are a part of a Reserved Instance account to be listed in the Reserved Instance Marketplace. This number should be less than or equal to the instance count associated with the Reserved Instance ID specified in this call. |
| `PriceSchedules` | list<[PriceScheduleSpecification](shapes-8.md#priceschedulespecification)> | yes |  | A list specifying the price of the Standard Reserved Instance for each month remaining in the Reserved Instance term. |
| `ClientToken` | string | yes |  | Unique, case-sensitive identifier you provide to ensure idempotency of your listings. This helps avoid duplicate listings. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |

Response (`CreateReservedInstancesListingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedInstancesListings` | list<[ReservedInstancesListing](shapes-11.md#reservedinstanceslisting)> |  | Information about the Standard Reserved Instance listing. |

### `CreateRestoreImageTask`

- Starts a task that restores an AMI from an Amazon S3 object that was previously created by using [CreateStoreImageTask](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateStoreImageTask.html).<br>To use this API, you must have the required permissions. For more information, see [Permissions for storing and restoring AMIs using S3](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-ami-store-restore.html#ami-s3-permissions) in the Amazon EC2 User Guide.<br>For more information, see [Store and restore an AMI using S3](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-store-restore.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateRestoreImageTask`
- CLI: `aws ec2 create-restore-image-task`
- boto3: `create_restore_image_task` (client `ec2`)
- IAM actions: `ec2:CreateRestoreImageTask`, `ec2:CreateTags`

Request (`CreateRestoreImageTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes |  | The name of the Amazon S3 bucket that contains the stored AMI object. |
| `ObjectKey` | string | yes |  | The name of the stored AMI object in the bucket. |
| `Name` | string | no | length 3..128 | The name for the restored AMI. The name must be unique for AMIs in the Region for this account. If you do not provide a name, the new AMI gets the same name as the original AMI. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the AMI and snapshots on restoration. You can tag the AMI, the snapshots, or both.<br>- To tag the AMI, the value for `ResourceType` must be `image`.<br>- To tag the snapshots, the value for `ResourceType` must be `snapshot`. The same tag is applied to all of the snapshots that are created. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateRestoreImageTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageId` | string |  | The AMI ID. |

### `CreateRoute`

- Creates a route in a route table within a VPC.<br>You must specify either a destination CIDR block or a prefix list ID. You must also specify exactly one of the resources from the parameter list.<br>When determining how to route traffic, we use the route with the most specific match. For example, traffic is destined for the IPv4 address `192.0.2.3`, and the route table includes the following two IPv4 routes:<br>- `192.0.2.0/24` (goes to some target A)<br>- `192.0.2.0/28` (goes to some target B)<br>Both routes apply to the traffic destined for `192.0.2.3`. However, the second route in the list covers a smaller number of IP addresses and is therefore more specific, so we use that route to determine where to target the traffic.<br>For more information about route tables, see [Route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateRoute`
- CLI: `aws ec2 create-route`
- boto3: `create_route` (client `ec2`)
- IAM actions: `ec2:CreateRoute`

Request (`CreateRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationPrefixListId` | string | no |  | The ID of a prefix list used for the destination match. |
| `VpcEndpointId` | string | no |  | The ID of a VPC endpoint. Supported for Gateway Load Balancer endpoints only. |
| `TransitGatewayId` | string | no |  | The ID of a transit gateway. |
| `LocalGatewayId` | string | no |  | The ID of the local gateway. |
| `CarrierGatewayId` | string | no |  | The ID of the carrier gateway.<br>You can only use this option when the VPC contains a subnet which is associated with a Wavelength Zone. |
| `CoreNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the core network. |
| `OdbNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the ODB network. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `RouteTableId` | string | yes |  | The ID of the route table for the route. |
| `DestinationCidrBlock` | string | no |  | The IPv4 CIDR address block used for the destination match. Routing decisions are based on the most specific match. We modify the specified CIDR block to its canonical form; for example, if you specify `100.68.0.18/18`, we modify it to `100.68.0.0/18`. |
| `GatewayId` | string | no |  | The ID of an internet gateway or virtual private gateway attached to your VPC. |
| `DestinationIpv6CidrBlock` | string | no |  | The IPv6 CIDR block used for the destination match. Routing decisions are based on the most specific match. |
| `EgressOnlyInternetGatewayId` | string | no |  | [IPv6 traffic only] The ID of an egress-only internet gateway. |
| `InstanceId` | string | no |  | The ID of a NAT instance in your VPC. The operation fails if you specify an instance ID unless exactly one network interface is attached. |
| `NetworkInterfaceId` | string | no |  | The ID of a network interface. |
| `VpcPeeringConnectionId` | string | no |  | The ID of a VPC peering connection. |
| `NatGatewayId` | string | no |  | [IPv4 traffic only] The ID of a NAT gateway. |

Response (`CreateRouteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

Example from the model (`smithy.api#examples` of `CreateRoute`, lines 26282-26290 of the model file, verbatim): To create a route

```json
          {
            "title": "To create a route",
            "documentation": "This example creates a route for the specified route table. The route matches all traffic (0.0.0.0/0) and routes it to the specified Internet gateway.",
            "input": {
              "RouteTableId": "rtb-22574640",
              "DestinationCidrBlock": "0.0.0.0/0",
              "GatewayId": "igw-c0a643a9"
            }
          }
```

### `CreateRouteServer`

- Creates a new route server to manage dynamic routing in a VPC.<br>Amazon VPC Route Server simplifies routing for traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases the manageability of VPC routing and interoperability with third-party workloads.<br>Route server supports the follow route table types:<br>- VPC route tables not associated with subnets<br>- Subnet route tables<br>- Internet gateway route tables<br>Route server does not support route tables associated with virtual private gateways. To propagate routes into a transit gateway route table, use [Transit Gateway Connect](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-connect.html).<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateRouteServer`
- CLI: `aws ec2 create-route-server`
- boto3: `create_route_server` (client `ec2`)
- IAM actions: `ec2:CreateRouteServer`, `ec2:CreateTags`

Request (`CreateRouteServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmazonSideAsn` | long | yes |  | The private Autonomous System Number (ASN) for the Amazon side of the BGP session. Valid values are from 1 to 4294967295. We recommend using a private ASN in the 64512–65534 (16-bit ASN) or 4200000000–4294967294 (32-bit ASN) range. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier to ensure idempotency of the request. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PersistRoutes` | [RouteServerPersistRoutesAction](shapes-9.md#routeserverpersistroutesaction) | no |  | Indicates whether routes should be persisted after all BGP sessions are terminated. |
| `PersistRoutesDuration` | long | no |  | The number of minutes a route server will wait after BGP is re-established to unpersist the routes in the FIB and RIB. Value must be in the range of 1-5. Required if PersistRoutes is `enabled`.<br>If you set the duration to 1 minute, then when your network appliance re-establishes BGP with route server, it has 1 minute to relearn it's adjacent network and advertise those routes to route server before route server resumes normal functionality. In most cases, 1 minute is probably sufficient. If, however, you have concerns that your BGP network may not be capable of fully re-establishing and re-learning everything in 1 minute, you can increase the duration up to 5 minutes. |
| `SnsNotificationsEnabled` | boolean | no |  | Indicates whether SNS notifications should be enabled for route server events. Enabling SNS notifications persists BGP status changes to an SNS topic provisioned by Amazon Web Services. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the route server during creation. |

Response (`CreateRouteServerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServer` | [RouteServer](shapes-11.md#routeserver) |  | Information about the created route server. |

### `CreateRouteServerEndpoint`

- Creates a new endpoint for a route server in a specified subnet.<br>A route server endpoint is an Amazon Web Services-managed component inside a subnet that facilitates [BGP (Border Gateway Protocol)](https://en.wikipedia.org/wiki/Border_Gateway_Protocol) connections between your route server and your BGP peers.<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateRouteServerEndpoint`
- CLI: `aws ec2 create-route-server-endpoint`
- boto3: `create_route_server_endpoint` (client `ec2`)
- IAM actions: `ec2:CreateRouteServerEndpoint`, `ec2:CreateTags`

Request (`CreateRouteServerEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | yes |  | The ID of the route server for which to create an endpoint. |
| `SubnetId` | string | yes |  | The ID of the subnet in which to create the route server endpoint. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier to ensure idempotency of the request. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the route server endpoint during creation. |

Response (`CreateRouteServerEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerEndpoint` | [RouteServerEndpoint](shapes-11.md#routeserverendpoint) |  | Information about the created route server endpoint. |

### `CreateRouteServerPeer`

- Creates a new BGP peer for a specified route server endpoint.<br>A route server peer is a session between a route server endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other network security function running on an EC2 instance). The device must meet these requirements:<br>- Have an elastic network interface in the VPC<br>- Support BGP (Border Gateway Protocol)<br>- Can initiate BGP sessions<br>For more information see [Dynamic routing in your VPC with VPC Route Server](https://docs.aws.amazon.com/vpc/latest/userguide/dynamic-routing-route-server.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateRouteServerPeer`
- CLI: `aws ec2 create-route-server-peer`
- boto3: `create_route_server_peer` (client `ec2`)
- IAM actions: `ec2:CreateRouteServerPeer`, `ec2:CreateTags`

Request (`CreateRouteServerPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerEndpointId` | string | yes |  | The ID of the route server endpoint for which to create a peer. |
| `PeerAddress` | string | yes |  | The IPv4 address of the peer device. |
| `BgpOptions` | [RouteServerBgpOptionsRequest](shapes-9.md#routeserverbgpoptionsrequest) | yes |  | The BGP options for the peer, including ASN (Autonomous System Number) and BFD (Bidrectional Forwarding Detection) settings. |
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the route server peer during creation. |

Response (`CreateRouteServerPeerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteServerPeer` | [RouteServerPeer](shapes-11.md#routeserverpeer) |  | Information about the created route server peer. |

### `CreateRouteTable`

- Creates a route table for the specified VPC. After you create a route table, you can add routes and associate the table with a subnet.<br>For more information, see [Route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateRouteTable`
- CLI: `aws ec2 create-route-table`
- boto3: `create_route_table` (client `ec2`)
- IAM actions: `ec2:CreateRouteTable`, `ec2:CreateTags`

Request (`CreateRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the route table. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcId` | string | yes |  | The ID of the VPC. |

Response (`CreateRouteTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RouteTable` | [RouteTable](shapes-11.md#routetable) |  | Information about the route table. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

Example from the model (`smithy.api#examples` of `CreateRouteTable`, lines 26680-26702 of the model file, verbatim): To create a route table

```json
          {
            "title": "To create a route table",
            "documentation": "This example creates a route table for the specified VPC.",
            "input": {
              "VpcId": "vpc-a01106c2"
            },
            "output": {
              "RouteTable": {
                "Associations": [],
                "RouteTableId": "rtb-22574640",
                "VpcId": "vpc-a01106c2",
                "PropagatingVgws": [],
                "Tags": [],
                "Routes": [
                  {
                    "GatewayId": "local",
                    "DestinationCidrBlock": "10.0.0.0/16",
                    "State": "active"
                  }
                ]
              }
            }
          }
```

### `CreateSecondaryNetwork`

- Creates a secondary network.
- HTTP: `POST /` with `Action=CreateSecondaryNetwork`
- CLI: `aws ec2 create-secondary-network`
- boto3: `create_secondary_network` (client `ec2`)
- IAM actions: `ec2:CreateSecondaryNetwork`, `ec2:CreateTags`

Request (`CreateSecondaryNetworkRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Ipv4CidrBlock` | string | no |  | The IPv4 CIDR block for the secondary network. The allowed size for the CIDR block is between /28 netmask (16 IP addresses) and /12 netmask (1,048,576 IP addresses). Required for `rdma` secondary networks, and not supported for `virtual-edge` secondary networks. |
| `NetworkType` | [SecondaryNetworkType](shapes-10.md#secondarynetworktype) | yes |  | The type of secondary network. To create a virtual edge network, specify `virtual-edge`. |
| `VlanMode` | [SecondaryNetworkVlanMode](shapes-10.md#secondarynetworkvlanmode) | no |  | The VLAN mode of the secondary network. Required for `virtual-edge` secondary networks, and not supported for `rdma` secondary networks. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the secondary network. |
| `AvailabilityZone` | string | no |  | The Availability Zone or Local Zone where you run the secondary network. You must specify either `AvailabilityZone` or `AvailabilityZoneId`, but not both. Supported only for `virtual-edge` secondary networks. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone or Local Zone where you run the secondary network. You must specify either `AvailabilityZone` or `AvailabilityZoneId`, but not both. This option is preferred over `AvailabilityZone` because it provides a consistent identifier across Amazon Web Services accounts. Supported only for `virtual-edge` secondary networks. |
| `DefaultNativeVlan` | integer | no |  | The default native VLAN ID for the secondary network. Secondary subnets that you create in the secondary network use this VLAN. Valid values are from 1 to 4094. The default is 1. Supported only for `virtual-edge` secondary networks. |

Response (`CreateSecondaryNetworkResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetwork` | [SecondaryNetwork](shapes-11.md#secondarynetwork) |  | Information about the secondary network. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `CreateSecondaryNetworkAcl`

- Creates a secondary network ACL in a secondary network.<br>A secondary network ACL provides stateless filtering of inbound and outbound traffic for the secondary subnets that it is associated with.<br>A secondary network ACL doesn't filter traffic between instances in the same secondary subnet. Traffic that matches no entry is denied. This operation is supported only for `virtual-edge` secondary networks.
- HTTP: `POST /` with `Action=CreateSecondaryNetworkAcl`
- CLI: `aws ec2 create-secondary-network-acl`
- boto3: `create_secondary_network_acl` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateSecondaryNetworkAclRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressType` | [SecondaryNetworkAclAddressType](shapes-10.md#secondarynetworkacladdresstype) | no |  | The address family of the secondary network ACL. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SecondaryNetworkId` | string | yes |  | The ID of the secondary network in which to create the secondary network ACL. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the secondary network ACL. |

Response (`CreateSecondaryNetworkAclResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetworkAcl` | [SecondaryNetworkAcl](shapes-11.md#secondarynetworkacl) |  | Information about the secondary network ACL. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `CreateSecondaryNetworkAclAssociation`

- Associates a secondary network ACL with a secondary subnet. The secondary network ACL and the secondary subnet must belong to the same secondary network. The address family of the secondary network ACL must match the address family of the secondary subnet's CIDR block. This operation is supported only for secondary subnets in `virtual-edge` secondary networks.
- HTTP: `POST /` with `Action=CreateSecondaryNetworkAclAssociation`
- CLI: `aws ec2 create-secondary-network-acl-association`
- boto3: `create_secondary_network_acl_association` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateSecondaryNetworkAclAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SecondaryNetworkAclId` | string | yes |  | The ID of the secondary network ACL. |
| `SecondarySubnetId` | string | yes |  | The ID of the secondary subnet. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the secondary network ACL association. |

Response (`CreateSecondaryNetworkAclAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetworkAclAssociation` | [SecondaryNetworkAclAssociation](shapes-11.md#secondarynetworkaclassociation) |  | Information about the secondary network ACL association. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- 3 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
